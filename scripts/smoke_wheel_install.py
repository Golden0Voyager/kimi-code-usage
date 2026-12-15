#!/usr/bin/env python3
"""Install the built wheel into a throwaway venv and handshake over MCP.

The release pipeline (`.github/workflows/release.yml`) runs this between
`uv build` and `publish-pypi`, so it proves the exact artifact that is about to
be uploaded:

* installs with `uv pip` into a clean venv -- deliberately **no project lock**,
  so dependencies are resolved from the wheel's metadata, the way a user's
  `uvx` / `pip install` sees them;
* checks the installed metadata version against the tag;
* speaks MCP over stdio to the `kimi-mcp` entry point (initialize ->
  tools/list) with a throwaway HOME and no provider credentials;
* runs the `kimi-code-usage` CLI entry point with `--help`.

Never rename the wheel: uv parses name-version-tag from the filename.
"""

from __future__ import annotations

import argparse
import os
import subprocess
import tempfile
from pathlib import Path

HANDSHAKE = """\
import asyncio, os, sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main() -> None:
    env = {
        "PATH": os.environ.get("PATH", ""),
        "HOME": os.environ["SMOKE_HOME"],
        "PYTHONUNBUFFERED": "1",
    }
    params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "kimi_code_usage.mcp"],
        env=env,
    )
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            init = await session.initialize()
            tools = await session.list_tools()
            names = {tool.name for tool in tools.tools}
            assert {"get_usage", "get_kimi_usage"} <= names, names
            print(f"MCP handshake OK: {init.server_info.name} -> {sorted(names)}")


asyncio.run(main())
"""


def bin_dir(venv: Path) -> Path:
    return venv / ("Scripts" if os.name == "nt" else "bin")


def run(cmd: list[str], **kwargs) -> subprocess.CompletedProcess[str]:
    print("+", " ".join(cmd), flush=True)
    return subprocess.run(cmd, check=True, text=True, **kwargs)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dist", default="dist", help="directory holding the built wheel")
    parser.add_argument("--expected-version", required=True, help="version the tag claims, without the leading v")
    parser.add_argument("--python", default=None, help="interpreter for the throwaway venv, e.g. 3.12")
    parser.add_argument("--timeout", type=int, default=180, help="seconds per handshake / CLI check")
    args = parser.parse_args()

    wheels = sorted(Path(args.dist).glob("*.whl"))
    if len(wheels) != 1:
        raise SystemExit(f"expected exactly one wheel in {args.dist}, found {wheels}")

    with tempfile.TemporaryDirectory(prefix="kimi-smoke-") as tmp:
        venv = Path(tmp) / "venv"
        home = Path(tmp) / "home"
        home.mkdir()
        python = bin_dir(venv) / ("python.exe" if os.name == "nt" else "python")

        venv_cmd = ["uv", "venv", str(venv)]
        if args.python:
            venv_cmd += ["--python", args.python]
        run(venv_cmd)

        # No lock file on purpose: this resolves from the wheel's metadata.
        run(["uv", "pip", "install", "--python", str(python), str(wheels[0])])

        version = run(
            [str(python), "-c", "import importlib.metadata as m; print(m.version('kimi-code-usage'))"],
            capture_output=True,
        ).stdout.strip()
        if version != args.expected_version:
            raise SystemExit(f"installed metadata version {version!r} != tag {args.expected_version!r}")
        print(f"metadata version OK: {version}")

        env = {**os.environ, "SMOKE_HOME": str(home)}
        run([str(python), "-c", HANDSHAKE], env=env, timeout=args.timeout)

        cli = bin_dir(venv) / ("kimi-code-usage.exe" if os.name == "nt" else "kimi-code-usage")
        run([str(cli), "--help"], env=env, timeout=args.timeout, stdout=subprocess.DEVNULL)

    print("smoke OK")


if __name__ == "__main__":
    main()
