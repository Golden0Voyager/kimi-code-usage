```text
 ██╗  ██╗ ██╗ ███╗   ███╗ ██╗     ██████╗  ██████╗  ██████╗  ███████╗
 ██║ ██╔╝ ██║ ████╗ ████║ ██║    ██╔════╝ ██╔═══██╗ ██╔══██╗ ██╔════╝
 █████╔╝  ██║ ██╔████╔██║ ██║    ██║      ██║   ██║ ██║  ██║ █████╗
 ██╔═██╗  ██║ ██║╚██╔╝██║ ██║    ██║      ██║   ██║ ██║  ██║ ██╔══╝
 ██║  ██╗ ██║ ██║ ╚═╝ ██║ ██║    ╚██████╗ ╚██████╔╝ ██████╔╝ ███████╗
 ╚═╝  ╚═╝ ╚═╝ ╚═╝     ╚═╝ ╚═╝     ╚═════╝  ╚═════╝  ╚═════╝  ╚══════╝
```

> **English** · [中文](#中文)

<p align="center">
  <a href="#"><img src="https://img.shields.io/visual-studio-marketplace/v/HainingYu.kimi-code-usage.svg" alt="Marketplace"></a>
  <a href="#"><img src="https://img.shields.io/badge/statements-100%25-brightgreen" alt="Statements Coverage"></a>
  <a href="#"><img src="https://img.shields.io/badge/branches-100%25-brightgreen" alt="Branches Coverage"></a>
  <a href="#"><img src="https://img.shields.io/badge/functions-100%25-brightgreen" alt="Functions Coverage"></a>
  <a href="#"><img src="https://img.shields.io/badge/lines-100%25-brightgreen" alt="Lines Coverage"></a>
  <a href="https://opensource.org/licenses/MIT"><img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License: MIT"></a>
  <a href="#"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg" alt="PRs Welcome"></a>
</p>

---

# English Version

## Kimi Code Usage

<p align="center">
  <strong>Navigating your AI trajectory with orbital precision.</strong>
</p>

<p align="center">
  <a href="https://ko-fi.com/golden_voyager"><img src="https://img.shields.io/badge/☕_Buy_me_a_coffee-Ko--fi-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Buy me a coffee" /></a>&nbsp;
  <a href="https://github.com/Golden0Voyager/kimi-code-usage"><img src="https://img.shields.io/badge/⭐_Star_on-GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="Star on GitHub" /></a>
</p>

<p align="center">
  <em>If <strong>Kimi Code Usage</strong> keeps your flight on course, consider fueling the next trajectory.</em>
  <br /><br />
  <a href="https://ko-fi.com/golden_voyager"><strong>☕ ko-fi.com/golden_voyager</strong></a>
</p>

### 🌑 Why Kimi Code Usage?

In the vastness of the code universe, your creative flow shouldn't be pulled down by the unexpected gravity well of API quota limits. **Kimi Code Usage** acts as your orbital telemetry system. It brings transparency to your AI consumption, allowing you to focus on exploring the digital cosmos while maintaining full awareness of your life-support resources.

### 🛰️ Telemetry Showcase

```text
🌔 ▰▰▱  W:64% 5H:54%  > Walk
--------------------------------------------------
| Kimi API Telemetry Details                     |
| Weekly: 64% left  [Current Pace: -30% > Walk]  |
| 5 Hours: 54% left [Current Pace: -30% > Walk]  |
| Resets Today 16:22 (in 3d 17h)                 |
--------------------------------------------------
```

### ✨ Key Features

* **Orbital HUD (Status Bar)**: A sleek indicator showing your remaining API telemetry at a glance.
* **Pace Indicator (Warp Factor)**: Real-time consumption velocity with 10 theme presets (Rocket, Star Wars, Racing, etc.). Know whether you're burning fuel too fast or cruising efficiently:
  * 🌒 **Fast** — Burning faster than elapsed time. Triggers red alert background.
  * 🌓 **Normal** — Right on schedule. Steady cruising.
  * 🌔 **Slow** — Conserving fuel, well below pace.
* **Deep Space Insights (QuickPick)**: Hover to reveal fuel status, refuel times, and warp factor deviations.
* **Thruster Controls (Commands)**:
  * `Kimi: Refresh Usage` — Instant telemetry sync.
  * `Kimi: Show Details` — Deep dive into stats with absolute reset times.
  * `Kimi: Show Usage History` — Open the flight recorder: usage over time, exhaustion prediction, and confidence.
* **Flight Recorder**: Local JSONL snapshot every refresh (30-day retention). Open WebView charts to inspect trends, forecast when you'll run out, and see the model confidence based on sample size.
* **Mission Alerts**: Optional notifications when weekly / 5-hour quota drops below threshold, or when consumption pace goes hot. Deduped to avoid spam.

### 🚀 Launch Sequence

1. **Dock** the extension from the VS Code Marketplace.
2. **Calibrate** your API Key in Settings > `kimiCodeUsage.apiKey`, or via the `.env` module.
3. **Liftoff!** Watch your quota manifest in the status bar.

### ⚙️ Navigation Specs (Settings)

| Setting (Property) | Description | Default |
| :--- | :--- | :--- |
| `kimiCodeUsage.apiKey` | Your Kimi API secret (or reads `KIMI_CODING_API_KEY`/`KIMI_API_KEY` env) | `""` |
| `kimiCodeUsage.baseUrl` | API base URL | `https://api.kimi.com/coding/v1` |
| `kimiCodeUsage.refreshIntervalMinutes` | Auto-sync minutes interval | `5` |
| `kimiCodeUsage.language` | Display language (Auto/English/Chinese/...) | `Auto` |
| `kimiCodeUsage.weeklyLowThresholdPercent` | Weekly low quota threshold (%) for warning | `30` |
| `kimiCodeUsage.fiveHourLowThresholdPercent` | 5-hour low quota threshold (%) for warning | `15` |
| `kimiCodeUsage.showPaceIndicator` | Show pace indicator (Fast/Normal/Slow) | `true` |
| `kimiCodeUsage.showPaceBar` | Show pace bar in status bar | `true` |
| `kimiCodeUsage.statusBarAlignment` | Status bar alignment (Left/Right) | `Right` |
| `kimiCodeUsage.paceTheme` | Pace label theme preset (Simple, Animals, etc.) | `Simple` |
| `kimiCodeUsage.paceSensitivity` | Threshold sensitivity (Relaxed/Normal/Strict/Custom) | `Normal` |
| `kimiCodeUsage.paceThresholdFast` | Fast usage threshold (for Custom sensitivity) | *(sensitivity preset)* |
| `kimiCodeUsage.paceThresholdSlow` | Slow usage threshold (for Custom sensitivity) | *(sensitivity preset)* |
| `kimiCodeUsage.paceLabels` | Custom pace labels by state (fast/normal/slow) | `{}` |
| `kimiCodeUsage.paceIcons` | Custom codicon names by pace state | `{}` |
| `kimiCodeUsage.redAlertCondition` | Which quota triggers red alert (Weekly/5 Hours/Either) | `Either` |
| `kimiCodeUsage.apiCacheTtlSeconds` | API response cache TTL in seconds | `300` |
| `kimiCodeUsage.historyRetentionDays` | Days to keep usage history snapshots | `30` |

---

# <a id="中文"></a>中文版

## Kimi Code Usage (Kimi 轨道遥测仪)

<p align="center">
  <strong>以环月轨道的精度，感知你的 AI 资源余量。</strong>
</p>

<p align="center">
  <a href="https://ko-fi.com/golden_voyager"><img src="https://img.shields.io/badge/☕_Buy_me_a_coffee-Ko--fi-FF5E5B?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Buy me a coffee" /></a>&nbsp;
  <a href="https://github.com/Golden0Voyager/kimi-code-usage"><img src="https://img.shields.io/badge/⭐_Star_on-GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="Star on GitHub" /></a>
</p>

<p align="center">
  <em>如果 <strong>Kimi Code Usage</strong> 让你的航线保持平稳，欢迎为下一段轨迹加杯燃料。</em>
  <br /><br />
  <a href="https://ko-fi.com/golden_voyager"><strong>☕ ko-fi.com/golden_voyager</strong></a>
</p>

### 🌑 为什么选择 Kimi Code Usage？

在广袤的代码宇宙中，你的灵感心流不应被突如其来的配额耗尽（引力井）所打断。**Kimi Code Usage** 如同你的专属轨道遥测仪，为你的 AI 消耗提供极简而透明的实时监控，让你在探索数字深空的专注中，对系统资源状况了然于胸。

### 🛰️ 遥测面板显示

```text
🌔 ▰▰▱  W:64% 5H:54%  > Walk
--------------------------------------------------
| Kimi API Telemetry Details                     |
| Weekly: 64% left  [Current Pace: -30% > Walk]  |
| 5 Hours: 54% left [Current Pace: -30% > Walk]  |
| Resets Today 16:22 (in 3d 17h)                 |
--------------------------------------------------
```

### ✨ 核心功能

* **轨道级状态栏 (Orbital HUD)**：极致简洁的剩余百分比显示，一眼看清飞船的剩余能量。
* **曲率引擎指针 (Pace Indicator)**：实时追踪 API 消耗速率，10 款主题预设（动物、赛车、星战、火箭等），洞悉燃料燃烧节奏：
  * 🌒 **Fast** — 消耗速度快于时间进度。状态栏触发红色警报背景。
  * 🌓 **Normal** — 消耗与时间进度同步，平稳巡航。
  * 🌔 **Slow** — 节省燃料，远低于预期消耗。
* **深空数据探针 (Deep Space Insights)**：悬浮触发燃料主题数据面板，掌握长周期与短周期限额的每一处细节。
* **推进器微调 (Thruster Controls)**：
  * `Kimi: Refresh Usage` — 立即同步雷达数据。
  * `Kimi: Show Details` — 查看深空数据面板，含精确绝对重置时间。
  * `Kimi: Show Usage History` — 打开飞行记录仪：用量历史、耗尽预测、置信度。
* **黑匣子记录仪 (Flight Recorder)**：每次刷新写入本地 JSONL 快照（默认保留 30 天）。可通过 WebView 走势图查看消耗趋势、预测耗尽时间，并根据样本量计算预测置信度。
* **任务警报 (Mission Alerts)**：当每周 / 5 小时配额跌破阈值、或消耗进入「快」档时弹窗通知；带有状态机去重，避免消息刷屏骚扰。

### 🚀 发射步骤

1. 从 VS Code 插件市场搜索并安装 `Kimi Code Usage` 扩展。
2. 在插件设置中配置 `kimiCodeUsage.apiKey`，或者在项目环境变量里配置密钥。
3. **点火起飞！** 在状态栏实时感知你的资源消耗。

### ⚙️ 导航配置 (Settings)

| 设置项 (配置节点) | 说明 | 默认值 |
| :--- | :--- | :--- |
| `kimiCodeUsage.apiKey` | 你的 Kimi API 密钥（或读取 `KIMI_CODING_API_KEY`/`KIMI_API_KEY` 环境变量） | `""` |
| `kimiCodeUsage.baseUrl` | API 基础地址 | `https://api.kimi.com/coding/v1` |
| `kimiCodeUsage.refreshIntervalMinutes` | 自动雷达刷新间隔（分钟） | `5` |
| `kimiCodeUsage.language` | 显示语言（Auto/中文/English/日本語/等） | `Auto` |
| `kimiCodeUsage.weeklyLowThresholdPercent` | 每周低余量告警阈值 (%) | `30` |
| `kimiCodeUsage.fiveHourLowThresholdPercent` | 5小时低余量告警阈值 (%) | `15` |
| `kimiCodeUsage.showPaceIndicator` | 显示速度指针（快/正常/慢） | `true` |
| `kimiCodeUsage.showPaceBar` | 在状态栏显示速度进度条 | `true` |
| `kimiCodeUsage.statusBarAlignment` | 状态栏对齐位置 (Left/Right) | `Right` |
| `kimiCodeUsage.paceTheme` | 速度状态主题预设（Simple, Animals 等） | `Simple` |
| `kimiCodeUsage.paceSensitivity` | 阈值灵敏度（Relaxed/Normal/Strict/Custom） | `Normal` |
| `kimiCodeUsage.paceThresholdFast` | 快状态的自定义速度阈值 | *(由灵敏度预设)* |
| `kimiCodeUsage.paceThresholdSlow` | 慢状态的自定义速度阈值 | *(由灵敏度预设)* |
| `kimiCodeUsage.paceLabels` | 自定义各速度状态的显示文字 | `{}` |
| `kimiCodeUsage.paceIcons` | 自定义各速度状态的 Codicon 图标 | `{}` |
| `kimiCodeUsage.redAlertCondition` | 红色告警触发条件（Weekly / 5 Hours / Either） | `Either` |
| `kimiCodeUsage.apiCacheTtlSeconds` | API 响应数据本地缓存秒数 | `300` |
| `kimiCodeUsage.historyRetentionDays` | 历史记录本地快照保留天数 | `30` |

---

# Common Sections / 公共板块

### 📋 Changelog | 更新日志

完整历史见 [CHANGELOG.md](CHANGELOG.md) · Full history: [CHANGELOG.md](CHANGELOG.md)

**v0.2.2** — *OpenRouter Fallback & Key Security*（最新 / latest）
- 🔑 **OpenRouter `/auth/key` 401 fallback**：普通 API key 对非管理端点返回 401 时，
  自动 fallback 到 `/credits`，普通 key 也能显示用量
- 🔒 **密钥输入安全**：`Configure Providers` 不再预填现有 key 明文，改为 placeholder
  提示 `Leave empty to keep current key`；`password: true` 确保输入以 `***` 显示

<details>
<summary>v0.2.1 — <em>Multi-Provider &amp; Coverage Harness</em></summary>

- 🔌 **多 Provider 支持**：除 Kimi 外新增 OpenRouter / Anthropic / OpenAI，通过命令面板
  `Kimi Code Usage: Configure Providers` 交互式粘贴密钥即可启用；状态栏由
  `kimiCodeUsage.primaryProvider` 决定主显示，其余 provider 聚合在详情面板
- 🆓 OpenRouter 免费模型日限额行（`Free Models`，按 UTC 日重置），与 CLI 同款
- 🧪 覆盖率门禁：CI 强制执行 100% 语句 / 分支 / 函数 / 行覆盖率，回归会直接失败

</details>

<details>
<summary>v0.2.0 — <em>Extra Usage &amp; Provider Rows</em></summary>

- 🧾 加油包（`Extra Usage`）用量行：未启用时显示「未启用 / Not enabled」，启用但无金额时不虚构数字
- 📊 并发数（`Parallel limit`）与总额度（`Total quota`）行
- 🌍 新增文案覆盖全部 10 种语言；详情面板如实显示字面值行

</details>
---

### 👨‍🚀 About the Commander | 关于指令长

Engineered with ❤️ by **Haining Yu**. This extension is a piece of digital architecture designed to bridge the gap between aesthetic curation and intuitive, AI-powered exploration.

由 **Haining Yu** 精心打磨。它不仅是一个开发工具，更是一件融合了美学策展与直觉化 AI 探索的数字航天舱组件。
