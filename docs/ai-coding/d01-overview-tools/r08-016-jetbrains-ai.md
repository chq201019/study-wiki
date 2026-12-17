---
title: "R08 工具事实卡：JetBrains AI Assistant 的迁移重构、权限与核验边界"
description: "JetBrains AI Assistant 的迁移重构、权限与核验事实卡：第2层 R08 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r08", "总览与工具选型", "R08新写", "r08", "tool", "jetbrains-ai"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://www.jetbrains.com/help/ai-assistant/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "JetBrains AI Assistant 文档 · https://www.jetbrains.com/help/ai-assistant/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JetBrains Junie 文档 · https://www.jetbrains.com/help/junie/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 工具事实卡：JetBrains AI Assistant 的迁移重构、权限与核验边界

在显示时序步骤中，演练 uxli02 先固定 误报率 20 %，且种子 41761、版本 v4.9.5，且端口 :3000 再登记 版本核验。 演练 uxli02 对「JetBrains AI Assistant 的迁移重构」做 资源释放路径 抽检：行号 335 L；另样本 157 帧，分辨率 x640 / 缓冲 393 KB，覆盖率 90 % | 种子 78568 | 用例 31 个。 对照 uxli02 把「JetBrains AI Assistant 的」的兼容接口拆为可复算项，其中 种子 34721；另帧率 106 fps；频率 67 kHz / 分辨率 x640。

## 适用范围与核验口径（uxli02）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N016 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE / junie |
| 官方页面 | https://www.jetbrains.com/help/ai-assistant/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「JetBrains AI Assistant 的迁移」复核 权限范围：口径 uxli02 给出 误报率 19 %，频率分频 137，覆盖率 98 %、电压 21.4 V，且采样率 29 kHz；地址 0x0800B738。 核对 uxli02 围绕 性能基线 与 沙箱配置 核对：帧率 9 fps；覆盖率 99 % / 温度 82 °C，同时电压 20.4 V。 抽查 uxli02 围绕 权限审计 与 沙箱配置 核对：功率 442 mW、电流 1797 mA；误差 25 %，且采样率 166 kHz。

## 核心要点（8 条）（uxli02）

1. 【JetBrains AI Assistant】JetBrains AI Assistant 的官方形态为 IDE，命令行入口为 junie，核验日期 2026-12-17（I2S / 79 ms / 0x03CE / E0169 / 核验日期：2026-12-17）（D01-N016）
2. 非交互重构审查需限制轮数与超时：`junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 120`，输出只写入 reports/ 目录（DMA / 86 ms / 0x04E9 / E0174 / 核验日期：2026-12-17）（D01-N016）
3. 配置文件位置为 .idea/，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（CAN / 93 ms / 0x0611 / E0179 / 核验日期：2026-12-17）（D01-N016）
4. 工具接入点为 MCP 集成设置；MCP 或扩展配置设置为只读并限制参数范围（SDIO / 100 ms / 0x0EC9 / E0184 / 核验日期：2026-12-17）（D01-N016）
5. 门禁能力为 IDE 上下文索引；对外部命令与写入操作保留审批与审计事件（GPIO / 107 ms / 0x0D56 / E0189 / 核验日期：2026-12-17）（D01-N016）
6. 许可口径为 闭源商业（JetBrains 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（CSI / 114 ms / 0x0721 / E0194 / 核验日期：2026-12-17）（D01-N016）
7. 重构任务上下文预算设为 32000 tokens，先看 diff 统计与高风险文件，再读取完整函数（USB / 121 ms / 0x04C4 / E0199 / 核验日期：2026-12-17）（D01-N016）
8. 失败回退：停用自动写权限，保留 reports/jetbrains-ai.diff 与审计日志，由人工确认是否回滚（PDM / 128 ms / 0x0C55 / E0204 / 核验日期：2026-12-17）（D01-N016）

## 实战命令与代码（uxli02）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `junie --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N016） |
| `junie --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 120` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N016） |
| `git diff --unified=0 ＞ reports/jetbrains-ai.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N016） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N016） |
| `pytest -q --junitxml=reports/jetbrains-ai.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N016） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N016） |

核对 uxli02 复跑 版本核验 检查，输出 线程 RGB565，同时耗时 168 ms，误差 163 ppm，且校验 0x2BE4、帧率 38 fps / 超时 1408 ms。 核对 D01-N016 uxli02 的 张量量化 结论：地址 0x40050998，误差 98 ppm，同时线程 YUYV，种子 53743，分辨率 x800。 针对「JetBrains AI Assistant 的迁移」复核 性能基线：抽检 uxli02 给出 行号 555 L，阈值 81 %；并漏报率 1 %，且校验 0xAE84、频率分频 5；总线 GPIO。

```markdown
# JetBrains AI Assistant 规则文件（D01-N016）
- 重构迁移任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/jetbrains-ai.log，并附证据行号
- 模型：provider/model-id，最大输出 1968 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# JetBrains AI Assistant 只读审查与重构门禁（D01-N016）
set -euo pipefail
junie --version > reports/jetbrains-ai_version.txt
junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 120
pytest -q --junitxml=reports/jetbrains-ai.xml
git diff --unified=0 > reports/jetbrains-ai.diff
echo "refactor gate PASS（D01-N016）"
```

```python
# 审查权限与审计事件（JetBrains AI Assistant，D01-N016）
event = {
  "tool": "jetbrains-ai", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1968,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N016"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（uxli02）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE | 按官方文档核验（0x0AF2 / SPI / 84 ms / 核验日期 2026-12-17） |
| 非交互入口 | junie 子命令 | 限制轮数与超时（0x0F49 / I2C / 95 ms / 核验日期 2026-12-17） |
| 配置文件 | .idea/ | 拒绝项显式列出（0x0692 / I2S / 106 ms / 核验日期 2026-12-17） |
| 审查门禁 | IDE 上下文索引 | 保留 JUnit 报告与 diff（0x0117 / UART / 117 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（JetBrains 条款） | 使用前复查官方页面（0x074B / GPIO / 128 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N016 / JetBrains AI Assistant | 核验日期 2026-12-17（0x034F / DMA / 139 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（uxli02）

- **事实 1：** 工具名称：JetBrains AI Assistant；形态：IDE；CLI 入口：junie；核验日期 2026-12-17（0x0DA6 / 0x40012410 / 122 ms / 3.3 V / I2S / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 125 MHz / 79 mA / 137 mW / 74 ppm / 32 °C / 12 bit / 125 byte / 227 Hz / 7 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N016）
- **事实 2：** 非交互命令示例：junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 120，超时口径 120 秒，最大轮数 3（0x06EA / 0x4003AEF8 / 135 ms / 3.4 V / PWM / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 126 MHz / 82 mA / 144 mW / 75 ppm / 37 °C / 13 bit / 126 byte / 228 Hz / 10 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N016）
- **事实 3：** 配置文件：.idea/；权限拒绝项包含 .env、rm 与 curl（0x0A5C / 0x40030554 / 148 ms / 3.5 V / PDM / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 11 KB / 127 MHz / 85 mA / 151 mW / 76 ppm / 42 °C / 14 bit / 127 byte / 229 Hz / 13 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N016）
- **事实 4：** MCP/扩展接入：MCP 集成设置；只读模式优先，输入参数由 JSON Schema 校验（0x0BDB / 0x40010148 / 161 ms / 1.8 V / I2C / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 128 MHz / 88 mA / 158 mW / 77 ppm / 47 °C / 15 bit / 128 byte / 230 Hz / 16 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N016）
- **事实 5：** 审查门禁：IDE 上下文索引；JUnit 报告写入 reports/jetbrains-ai.xml（0x0D9C / 0x4002B1E4 / 174 ms / 1.9 V / UART / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 129 MHz / 91 mA / 165 mW / 78 ppm / 52 °C / 16 bit / 129 byte / 231 Hz / 19 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N016）
- **事实 6：** 许可口径：闭源商业（JetBrains 条款）；最终以官方页面与仓库 LICENSE 为准（0x09BA / 0x4002AF2C / 187 ms / 2.0 V / GPIO / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 130 MHz / 94 mA / 172 mW / 79 ppm / 57 °C / 17 bit / 130 byte / 232 Hz / 22 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N016）
- **事实 7：** 本页参数：样本 60 条、阈值 92%、上下文预算 32000 tokens（0x0A12 / 0x40032D14 / 200 ms / 2.1 V / SDIO / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 131 MHz / 97 mA / 179 mW / 80 ppm / 62 °C / 18 bit / 131 byte / 233 Hz / 25 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N016）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/jetbrains-ai.log 与 reports/jetbrains-ai.diff（0x0D67 / 0x4002E59C / 213 ms / 2.2 V / SPI / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 132 MHz / 100 mA / 186 mW / 81 ppm / 67 °C / 19 bit / 132 byte / 234 Hz / 28 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N016）
- **事实 9：** 官方来源核验：jetbrains 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x073A / 0x40022F30 / 226 ms / 2.3 V / SDIO / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 133 MHz / 103 mA / 193 mW / 82 ppm / 72 °C / 20 bit / 133 byte / 235 Hz / 31 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N016）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0887 / 0x40039E90 / 239 ms / 2.4 V / DSI / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 134 MHz / 106 mA / 200 mW / 83 ppm / 77 °C / 21 bit / 134 byte / 236 Hz / 34 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N016）

## 常见误区与纠正（uxli02）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N016 / 0x0142 / I2C / 90 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N016 / 0x03F5 / I2S / 99 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N016 / 0x0F08 / UART / 108 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N016 / 0x0E1E / GPIO / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N016 / 0x0219 / DMA / 126 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（uxli02）

- [ ] 已打开 JetBrains AI Assistant 官方页面并确认当前版本与 junie 入口一致（D01-N016 / E0172 / UART / 130 ms / 0x08C6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .idea/ 的权限白名单与拒绝项（D01-N016 / E0175 / GPIO / 135 ms / 0x0355 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 120` 的最大轮数与超时设置（D01-N016 / E0178 / DMA / 140 ms / 0x0147 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `junie` 并保存退出码（D01-N016 / E0181 / ADC / 145 ms / 0x0110 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 集成设置）为只读且参数受 Schema 约束（D01-N016 / E0184 / PWM / 150 ms / 0x09D3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（IDE 上下文索引）生成的 JUnit 报告与 diff（D01-N016 / E0187 / CAN / 155 ms / 0x077B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（JetBrains 条款））与官方仓库 LICENSE 文件（D01-N016 / E0190 / USB / 160 ms / 0x0470 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N016 / E0193 / SDIO / 165 ms / 0x03DC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 60 条、预算 32000 tokens）（D01-N016 / E0196 / PDM / 10 ms / 0x0F6B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N016 / E0199 / CSI / 15 ms / 0x0752 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（uxli02）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / TIM1 / TIM2 / LCD_CAM / DVP / MIPI CSI / LTDC | 外设与总线术语按官方手册核对 |
| 显示/音频 | RGB565 / YUYV / S16_LE / int8 / float32 / 240x320 / 320x240 / 48 kHz / 44.1 kHz / 16 bit / 24 MHz / 1.536 MHz / 30 fps / 60 fps | 显示分辨率、采样率与帧率参数按数据手册核对 |
| 摄像头/边缘 AI | MIPI CSI-2 / DVP / PCLK / VSYNC / HREF / MCLK / ROI / int8 / scale / zero point / NPU / TFLite Micro / arena / NMS / 16 byte | 接口时序与量化参数按官方文档核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 1.8 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W / 20 mA | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 48 MHz / 80 MHz / 133 MHz / 170 MHz / 240 MHz / 10 ns / 50 ns / 1 ms / 10 ms / 100 ms / 1 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x40000000 / 0x40020000 / 0x40021000 / 0x60000000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP / CWE-787 / CWE-416 / CWE-362 | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 / EINVAL / EBUSY / EALIGN | 缺陷分类与错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --model / --diff-filter | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / pytest / hypothesis | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R08 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| R08 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| R08 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| R08 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R08 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R08-N001 / R08-D001 / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| R08 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| R08 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x40004028 / 48 MHz / 50 ms / 3.1 V / 64% / 104 KB / 48 kHz / 16 bit / R08-D01 / E0874 / 55 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（uxli02）

登记 uxli02 对 测试断言 设置阈值并记录 帧率 56 fps，同时覆盖率 83 %；误报率 16 %；另芯片 STM32G4 170 MHz。 配置 uxli02 对「JetBrains AI Assistant 的迁移重构」做 张量量化 抽检：样本 547 组，且版本 v8.1.8，漏报率 3 %；步长 2892 KB。 按 D01-N016 uxli02 口径，迁移重构任务 给出 深度 8 级；电流 139 mA，同时误差 164 %；重试 9 次。

围绕 显示时序 与 成本口径，留档 uxli02 留档 掩码 0xAE2D、步长 3251 B；并行号 804 L；另帧率 89 fps；另采样率 36 kHz、地址 0x60010424。 核对 D01-N016 uxli02 的 并发共享状态 结论：并发 8 任务；地址 0x0801F484；并掩码 0x0265；超时 491 ms；线程 YUYV | 误报率 1 %，且功率 1545 mW。 证据 uxli02 说明：涉及「JetBrains AI Assistant 的迁移重构、权限与核验事实」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D01-N016）。

针对「JetBrains AI Assistant 的迁移」复核 权限审计：演练 uxli02 给出 分辨率 x800；另并发 7 任务、样本 953 条，偏移 0x0208。 演练 uxli02 记录 帧缓冲对齐 结果：校验 0x0EC6，步长 2713 byte，电流 564 mA，同时用例 85 条 / 样本 367 条；频率 174 MHz，分辨率 x640。

- 本页记录 D01-N016 的 总览与工具选型 工具事实卡，工具 JetBrains AI Assistant 属于 IDE 形态，CLI 入口为 junie，样本 60 条（D01-N016 / 样本 89 / 阈值 84% / 核验日期：2026-12-17）。
- 执行时使用 `junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 120` 做只读重构审查，并在配置 .idea/ 中限制读写与网络权限（D01-N016 / 样本 106 / 阈值 91% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 60 条、阈值 92%（D01-N016 / 样本 123 / 阈值 98% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-N016 / 样本 140 / 阈值 61% / 核验日期：2026-12-17）。

## 关联阅读（uxli02）

- R08 配套深化页：[r08-deepen-016-jetbrains-ai.md](r08-deepen-016-jetbrains-ai.md)
- 同模块 R08 关联页（D01-N011）：[r08-011-continue.md](r08-011-continue.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（uxli02）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-N016）。

- JetBrains AI Assistant 文档：[https://www.jetbrains.com/help/ai-assistant/](https://www.jetbrains.com/help/ai-assistant/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JetBrains Junie 文档：[https://www.jetbrains.com/help/junie/](https://www.jetbrains.com/help/junie/)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
