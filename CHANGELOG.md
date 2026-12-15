# Changelog

Notable changes to the Python package (`kimi-code-usage` on PyPI). The VS Code
extension has its own changelog: [`vscode-extension/CHANGELOG.md`](vscode-extension/CHANGELOG.md).

This file starts at 0.2.0; earlier releases are recorded by the `v0.1.0`–`v0.1.6`
git tags.

## [0.2.3] — 2026-12-15

### Added

- **OpenRouter 免费模型日限额进度条**：`Free Models` / `免费模型` 行前加 10 格
  ASCII 条（`█`/`·`），按剩余比例填充，随消耗变短；MCP `get_usage` 与 CLI
  输出一致。零限额显示空条，不再有除零风险。

### Changed

- **发布流水线**：PyPI 发布改为 tag 驱动（`.github/workflows/release.yml`）：
  push `v*` tag 后自动 build → 无锁冒烟 → PyPI Trusted Publishing（OIDC）→
  GitHub Release → 反装验证；不再需要长期 token。

## [0.2.2] — 2026-11-21

### Fixed

- **OpenRouter:** `/auth/key` 对非管理密钥返回 401 时，自动 fallback 到 `/credits`，
  普通 key 也能显示用量；两个端点都失败时才抛异常。
- **Configure Providers:** 不再预填现有 key 明文，改为 placeholder 提示
  `Leave empty to keep current key`，留空保持原 key。

## [0.2.1] — 2026-11-20

The headline change is the VS Code extension gaining **multi-provider support**:
OpenRouter, Anthropic and OpenAI adapters (faithful ports of this package's
provider modules), an interactive `Configure Providers` command for pasting API
keys, and a primary-provider status bar with the rest aggregated in the details
view. All new UI strings are translated into the extension's 10 languages.

### Added

- VS Code extension: OpenRouter / Anthropic / OpenAI providers with flat
  per-provider settings (`openrouterApiKey`, `anthropicEnabled`, …), a
  `kimiCodeUsage.primaryProvider` setting, provider-prefixed API cache keys,
  and unified `HTTP <status>` error strings so 401/429/5xx map to the right
  status-bar presentation.
- OpenRouter provider now reports the **free-model daily quota**
  (`free_model_daily_requests` from `/api/v1/auth/key`) as a `Free Models` /
  `免费模型` text row, e.g. `679/1000 free requests left today (resets at
  UTC 0)`. Quotas are account-wide, reset at UTC midnight, and the row is
  omitted when the endpoint does not report usable numbers.

### Changed

- Test suite raised to **100% line coverage** (from 94.15%), with the previously
  untested `_bridge_command` transport layer now exercised for HTTP failures,
  `ok: false` payloads and transport exceptions.
- The VS Code extension now measures coverage too, with 100% thresholds enforced
  in CI; previously `vitest --coverage` could not run at all because the coverage
  provider was not a declared dependency.

## [0.2.0] — 2026-10-20

### Added

- **Extra Usage row.** Kimi's booster wallet is now reported as its own row
  (`Extra Usage`, `加油包` in Chinese) instead of being invisible. A wallet that
  reports no usable amount produces no row rather than a made-up `¥0.00`.
- **Monthly quota over the CLI OAuth token.** Monthly credits are read through
  the Kimi Code CLI token, preferring that path and falling back to the
  WebBridge browser snapshot when one is available.
- Parsing of the live `/usages` payload shape, including its `booster_wallet`
  field.

### Changed

- **`fastmcp` floor raised from 0.1.0 to 4.1.1** (`mcp` 2). The MCP surface used
  here — `FastMCP(...)`, `@mcp.tool()`, `mcp.run()` — is unchanged, and the
  upgrade is covered by a real stdio smoke test (`initialize` → `tools/list` →
  `call_tool`). Projects that pin `mcp<2` in their own environment will need to
  relax that pin.

### Fixed

- Kimi: read the live `/usages` shape and count only emitted windows.
- Kimi: report OAuth monthly probe failures instead of dropping them silently.
- Kimi: only treat a wallet as live on an explicit signal, and stay silent when
  it is live but reports no amount.
- Codex: label each rate-limit window from its own `limit_window_seconds`.
- Claude: read the Claude Code OAuth token and utilization correctly.
- OpenRouter: handle `BaseException` from `asyncio.gather` and fix typing.
- Dependencies: upgraded the vulnerable locked packages; `aiohttp >= 3.14.3` is
  required for the patched parser.