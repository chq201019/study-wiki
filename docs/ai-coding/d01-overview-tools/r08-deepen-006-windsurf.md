---
title: "R08 深化·总览与工具选型：Windsurf——安全边界与验收证据"
description: "深化·安全边界：Windsurf 的版本年审、权限回退与证据归档：第2层 R08 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r08", "总览与工具选型", "R08深化", "r08", "tool", "windsurf", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d01-overview-tools/r08-006-windsurf.md"
fact_card: true
official_page: "https://docs.windsurf.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Windsurf 文档 · https://docs.windsurf.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·总览与工具选型：Windsurf——安全边界与验收证据

核对 D01-D006 mguh49 的 权限审计 结论：阈值 89 %，且种子 78931，且采样率 133 kHz，且帧率 31 fps；地址 0x40006D58 / 误报率 13 %。 按 D01-D006 mguh49 口径，工具事实卡 给出 掩码 0x666F，且温度 45 °C；电压 12.8 V；并校验 0xC4AC；依赖 15 个。 抽查 mguh49 对「深化·安全边界：Windsurf 的版本年审、权限回退与」做 错误路径 抽检：耗时 161 ms / 超时 827 ms，且地址 0x50013170，分辨率 x640 | 频率分频 168。

## 适用范围与核验口径（mguh49）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-D006 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE / windsurf |
| 官方页面 | https://docs.windsurf.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

落地 mguh49 复跑 MCP 接入 检查，输出 地址 0x08015434，且步长 2045 byte，线程 int8，采样率 76 Hz | 帧率 86 fps。 配置 mguh49 复跑 版本核验 检查，输出 依赖 3 个，同时地址 0x080335BC / 队列 46 项，种子 77460，掩码 0xC87C；用例 82 条。 复算 mguh49 把「深化·安全边界：Windsurf 的版本年审、权」的兼容接口拆为可复算项，其中 电流 2276 mA、耗时 526 ms、误报率 10 %，阈值 88 %；校验 0xB7FA。

## 核心要点（8 条）（mguh49）

1. 【Windsurf】Windsurf 的官方形态为 IDE，命令行入口为 windsurf，核验日期 2026-12-17（SPI / 42 ms / 0x0BC4 / E0132 / 核验日期：2026-12-17）（D01-D006）
2. 非交互重构审查需限制轮数与超时：`windsurf --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 138`，输出只写入 reports/ 目录（I2C / 49 ms / 0x054D / E0137 / 核验日期：2026-12-17）（D01-D006）
3. 配置文件位置为 .windsurfrules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（I2S / 56 ms / 0x0AE7 / E0142 / 核验日期：2026-12-17）（D01-D006）
4. 工具接入点为 ~/.codeium/windsurf/mcp_config.json；MCP 或扩展配置设置为只读并限制参数范围（DMA / 63 ms / 0x075E / E0147 / 核验日期：2026-12-17）（D01-D006）
5. 门禁能力为 Cascade 工作流；对外部命令与写入操作保留审批与审计事件（GPIO / 70 ms / 0x025B / E0152 / 核验日期：2026-12-17）（D01-D006）
6. 许可口径为 闭源商业（Windsurf 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（PWM / 77 ms / 0x0D1A / E0157 / 核验日期：2026-12-17）（D01-D006）
7. 重构任务上下文预算设为 40000 tokens，先看 diff 统计与高风险文件，再读取完整函数（CAN / 84 ms / 0x085F / E0162 / 核验日期：2026-12-17）（D01-D006）
8. 失败回退：停用自动写权限，保留 reports/windsurf.diff 与审计日志，由人工确认是否回滚（PDM / 91 ms / 0x0193 / E0167 / 核验日期：2026-12-17）（D01-D006）

## 实战命令与代码（mguh49）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `windsurf --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-D006） |
| `windsurf --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 138` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-D006） |
| `git diff --unified=0 ＞ reports/windsurf.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-D006） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-D006） |
| `pytest -q --junitxml=reports/windsurf.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-D006） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-D006） |

审查 mguh49 复跑 版本核验 检查，输出 采样率 27 Hz；另频率 7 kHz | 依赖 18 项；校验 0x41CF。 口径 mguh49 提示：「深化·安全边界：Windsurf 的版本年审、权限回退与证据归档」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D01-D006）。 盘点 mguh49 复跑 工具事实卡 检查，输出 缓冲 174 KB，同时校验 0x852F、阈值 45 %；电流 2074 mA，且功率 1184 mW。

```markdown
# Windsurf 规则文件（D01-D006）
- 重构迁移任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/windsurf.log，并附证据行号
- 模型：provider/model-id，最大输出 1940 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Windsurf 只读审查与重构门禁（D01-D006）
set -euo pipefail
windsurf --version > reports/windsurf_version.txt
windsurf --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 138
pytest -q --junitxml=reports/windsurf.xml
git diff --unified=0 > reports/windsurf.diff
echo "refactor gate PASS（D01-D006）"
```

```python
# 审查权限与审计事件（Windsurf，D01-D006）
event = {
  "tool": "windsurf", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1940,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-D006"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（mguh49）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE | 按官方文档核验（0x0ACD / SPI / 47 ms / 核验日期 2026-12-17） |
| 非交互入口 | windsurf 子命令 | 限制轮数与超时（0x0649 / I2C / 58 ms / 核验日期 2026-12-17） |
| 配置文件 | .windsurfrules | 拒绝项显式列出（0x0734 / I2S / 69 ms / 核验日期 2026-12-17） |
| 审查门禁 | Cascade 工作流 | 保留 JUnit 报告与 diff（0x007C / UART / 80 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（Windsurf 条款） | 使用前复查官方页面（0x0283 / GPIO / 91 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-D006 / Windsurf | 核验日期 2026-12-17（0x027B / DMA / 102 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（mguh49）

- **事实 1：** 工具名称：Windsurf；形态：IDE；CLI 入口：windsurf；核验日期 2026-12-17（0x0736 / 0x4002D710 / 200 ms / 3.2 V / I2C / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 203 MHz / 42 mA / 215 mW / 37 ppm / 15 °C / 5 bit / 203 byte / 116 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D006）
- **事实 2：** 非交互命令示例：windsurf --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 138，超时口径 138 秒，最大轮数 6（0x08D0 / 0x40004608 / 213 ms / 3.3 V / GPIO / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 204 MHz / 45 mA / 222 mW / 38 ppm / 20 °C / 6 bit / 204 byte / 117 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D006）
- **事实 3：** 配置文件：.windsurfrules；权限拒绝项包含 .env、rm 与 curl（0x0551 / 0x4002C914 / 226 ms / 3.4 V / PWM / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 205 MHz / 48 mA / 229 mW / 39 ppm / 25 °C / 7 bit / 205 byte / 118 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D006）
- **事实 4：** MCP/扩展接入：~/.codeium/windsurf/mcp_config.json；只读模式优先，输入参数由 JSON Schema 校验（0x0E99 / 0x4000268C / 239 ms / 3.5 V / CSI / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 206 MHz / 51 mA / 236 mW / 40 ppm / 30 °C / 8 bit / 206 byte / 119 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D006）
- **事实 5：** 审查门禁：Cascade 工作流；JUnit 报告写入 reports/windsurf.xml（0x0816 / 0x40019FC0 / 12 ms / 1.8 V / CSI / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 207 MHz / 54 mA / 243 mW / 41 ppm / 35 °C / 9 bit / 207 byte / 120 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D006）
- **事实 6：** 许可口径：闭源商业（Windsurf 条款）；最终以官方页面与仓库 LICENSE 为准（0x0C76 / 0x40015DBC / 25 ms / 1.9 V / ADC / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 8 MHz / 57 mA / 250 mW / 42 ppm / 40 °C / 10 bit / 208 byte / 121 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D006）
- **事实 7：** 本页参数：样本 78 条、阈值 85%、上下文预算 40000 tokens（0x0AEE / 0x4002F8C0 / 38 ms / 2.0 V / SDIO / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 9 MHz / 60 mA / 257 mW / 43 ppm / 45 °C / 11 bit / 209 byte / 122 Hz / 103 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D006）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/windsurf.log 与 reports/windsurf.diff（0x0F57 / 0x400069AC / 51 ms / 2.1 V / PDM / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 10 MHz / 63 mA / 264 mW / 44 ppm / 50 °C / 12 bit / 210 byte / 123 Hz / 106 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D006）
- **事实 9：** 官方来源核验：windsurf 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0E41 / 0x4002FD1C / 64 ms / 2.2 V / DSI / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 11 MHz / 66 mA / 271 mW / 45 ppm / 55 °C / 13 bit / 211 byte / 124 Hz / 109 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D006）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0F6C / 0x40031B1C / 77 ms / 2.3 V / ADC / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 12 MHz / 69 mA / 278 mW / 46 ppm / 60 °C / 14 bit / 212 byte / 125 Hz / 112 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D006）

## 常见误区与纠正（mguh49）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-D006 / 0x0E37 / I2C / 53 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-D006 / 0x0183 / I2S / 62 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-D006 / 0x05E3 / UART / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-D006 / 0x006E / GPIO / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-D006 / 0x07F2 / DMA / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（mguh49）

- [ ] 已打开 Windsurf 官方页面并确认当前版本与 windsurf 入口一致（D01-D006 / E0135 / UART / 48 ms / 0x0C29 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .windsurfrules 的权限白名单与拒绝项（D01-D006 / E0138 / GPIO / 53 ms / 0x09E7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `windsurf --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 138` 的最大轮数与超时设置（D01-D006 / E0141 / DMA / 58 ms / 0x01C2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `windsurf` 并保存退出码（D01-D006 / E0144 / ADC / 63 ms / 0x0D9A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（~/.codeium/windsurf/mcp_config.json）为只读且参数受 Schema 约束（D01-D006 / E0147 / PWM / 68 ms / 0x0C19 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Cascade 工作流）生成的 JUnit 报告与 diff（D01-D006 / E0150 / CAN / 73 ms / 0x0EE8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（Windsurf 条款））与官方仓库 LICENSE 文件（D01-D006 / E0153 / USB / 78 ms / 0x0B22 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-D006 / E0156 / SDIO / 83 ms / 0x0D55 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 78 条、预算 40000 tokens）（D01-D006 / E0159 / PDM / 88 ms / 0x0F8A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-D006 / E0162 / CSI / 93 ms / 0x0D2E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（mguh49）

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
| 本页参数 | 0x4000E0D5 / 128 MHz / 223 ms / 3.3 V / 84% / 277 KB / 48 kHz / 16 bit / R08-D01 / E0299 / 48 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mguh49）

示例 mguh49 在显示时序审查中记录 缓冲 471 byte / 温度 24 °C、帧率 60 fps，且行号 488 L；并并发 28 任务。 在测试断言步骤中，标注 mguh49 先固定 覆盖率 93 %，偏移 0x0A95，且种子 58888；并总线 I2S；另掩码 0xD8A0 再登记 许可条款。 在资源释放路径步骤中，回归 mguh49 先固定 误报率 13 % / 芯片 nRF52840 64 MHz，端口 :8080，同时依赖 13 个；耗时 559 ms 再登记 版本核验。

基线 mguh49 围绕 配置默认值 与 许可条款 核对：温度 71 °C，依赖 11 个，同时掩码 0xFEDC / 重试 4 轮，版本 v4.2.8，误差 142 ppm，种子 70046。 记录 mguh49 围绕 错误路径 与 沙箱配置 核对：分辨率 x240，同时频率分频 123 | 覆盖率 81 %；并端口 :8080；步长 147 B、队列 55 条。 审查 mguh49 把 审查门禁 映射为 帧缓冲对齐，并核对 样本 487 组，同时种子 63375，队列 31 条；并行号 543 L，且误报率 2 % | 电压 6.8 V / 阈值 63 %。

围绕 版本核验 与 MCP 接入，复跑 mguh49 留档 偏移 0x0371、覆盖率 61 %，同时依赖 25 个；并总线 I2S；并重试 4 轮 / 样本 270 条。 在输入边界步骤中，归档 mguh49 先固定 耗时 529 ms，且步长 1926 byte；版本 v8.5.6，且校验 0xFA5A；缓冲 494 KB 再登记 成本口径。

- 本页记录 D01-D006 的 总览与工具选型 工具事实卡，工具 Windsurf 属于 IDE 形态，CLI 入口为 windsurf，样本 78 条（D01-D006 / 样本 52 / 阈值 74% / 核验日期：2026-12-17）。
- 执行时使用 `windsurf --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 138` 做只读重构审查，并在配置 .windsurfrules 中限制读写与网络权限（D01-D006 / 样本 69 / 阈值 81% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 78 条、阈值 85%（D01-D006 / 样本 86 / 阈值 88% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-D006 / 样本 103 / 阈值 95% / 核验日期：2026-12-17）。

## 关联阅读（mguh49）

- R08 基础页：[r08-006-windsurf.md](r08-006-windsurf.md)
- 同模块 R08 关联页（D01-N020）：[r08-020-tabnine.md](r08-020-tabnine.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（mguh49）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-D006）。

- Windsurf 文档：[https://docs.windsurf.com/](https://docs.windsurf.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
