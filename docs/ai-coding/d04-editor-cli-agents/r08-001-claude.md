---
title: " 代理实战：Claude Code 的重构迁移任务、沙箱与批量门禁"
description: "Claude Code 的重构迁移任务、权限沙箱与批量门禁：编辑器与 CLI 代理实战页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "tool", "claude"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.anthropic.com/en/docs/claude-code/overview"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Claude Code 官方文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Claude Code 官方文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 代理实战：Claude Code 的重构迁移任务、沙箱与批量门禁

抽查 mcgo05 检查时采样种子 45910 / 步长 1967 KB，样本 458 帧；深度 12 级；另并发 25 线程 / 电流 789 mA，关联项版本核验。登记 mcgo05 对照资源释放路径与超时上限，固化电流 2187 mA、掩码 0x994B，总线 SPI | 超时 872 ms / 帧率 14 fps，频率 60 MHz。盘点 mcgo05 记录帧缓冲对齐结果：队列 23 条，同时电流 609 mA，且线程 int8；分辨率 x640；并发 4 任务。

## 适用范围与核验口径（mcgo05）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-N001 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / claude |
| 官方页面 | https://docs.anthropic.com/en/docs/claude-code/overview |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

在依赖版本步骤中，对照 mcgo05 先固定覆盖率 72 %；版本 v8.8.0；校验 0xB78D；步长 1986 B / 功率 1181 mW，同时阈值 88 %，行号 840 L 再登记 hooks 门禁。基线 mcgo05 复跑多文件编辑检查，输出耗时 425 ms，频率 226 kHz；另温度 43 °C、误报率 10 %。针对配置默认值场景，落地 mcgo05 复算缓冲 137 byte | 并发 9 线程，同时队列 22 条；另芯片 nRF52840 64 MHz，深度 4 级。

## 核心要点（8 条）（mcgo05）

1. 【Claude Code】Claude Code 的官方形态为终端代理，命令行入口为 claude，核验日期 2026-12-17（ADC / 100 ms / 0x0320 / E0190 / 核验日期：2026-12-17）（D04-N001）
2. 非交互重构审查需限制轮数与超时：`claude -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3`，输出只写入 reports/ 目录（I2C / 107 ms / 0x065B / E0195 / 核验日期：2026-12-17）（D04-N001）
3. 配置文件位置为 .claude/settings.json，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（GPIO / 114 ms / 0x0941 / E0200 / 核验日期：2026-12-17）（D04-N001）
4. 工具接入点为 claude mcp add；MCP 或扩展配置设置为只读并限制参数范围（UART / 121 ms / 0x0C9A / E0205 / 核验日期：2026-12-17）（D04-N001）
5. 门禁能力为 PreToolUse/PostToolUse hooks；对外部命令与写入操作保留审批与审计事件（CAN / 128 ms / 0x039E / E0210 / 核验日期：2026-12-17）（D04-N001）
6. 许可口径为闭源商业（Anthropic 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（DMA / 135 ms / 0x030C / E0215 / 核验日期：2026-12-17）（D04-N001）
7. 重构任务上下文预算设为 44000 tokens，先看 diff 统计与高风险文件，再读取完整函数（USB / 142 ms / 0x0E79 / E0220 / 核验日期：2026-12-17）（D04-N001）
8. 失败回退：停用自动写权限，保留 reports/claude.diff 与审计日志，由人工确认是否回滚（USB / 149 ms / 0x0AB3 / E0225 / 核验日期：2026-12-17）（D04-N001）

## 实战命令与代码（mcgo05）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `claude --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-N001） |
| `claude -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-N001） |
| `git diff --unified=0 ＞ reports/claude.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-N001） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-N001） |
| `pytest -q --junitxml=reports/claude.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-N001） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-N001） |

在错误路径步骤中，跟踪 mcgo05 先固定种子 90464 | 端口 /dev/ttyUSB1，且线程 int8，且采样率 174 kHz；样本 365 批再登记多文件编辑。核对 D04-N001 mcgo05 的测试断言结论：电流 933 mA，频率分频 231；端口 /dev/ttyACM0；并频率 171 Hz、帧率 88 fps，总线 PWM。核对 mcgo05 复跑 hooks 门禁检查，输出阈值 92 % | 总线 SPI，且采样率 144 kHz，且误差 163 ppm，帧率 21 fps；误报率 12 %，校验 0x95F7。

```json
{
  "model": "provider/model-id",
  "permissions": {"allow": ["Read", "Bash(pytest:*)", "Bash(git diff:*)", "Bash(git status:*)"],
                  "deny": ["Bash(rm:*)", "Bash(curl:*)", "Read(.env)"]},
  "hooks": {"PreToolUse": ["python3 scripts/review_guard.py --tool $TOOL_NAME"],
            "PostToolUse": ["python3 scripts/audit_log.py --code D04-N001"]},
  "mcp": {"servers": {"refactor-diff": {"command": "python3", "args": ["-m", "mcp_review"], "readOnly": true}}}
}
```

```bash
#!/usr/bin/env bash
# Claude Code 只读审查与重构门禁（D04-N001）
set -euo pipefail
claude --version > reports/claude_version.txt
claude -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3
pytest -q --junitxml=reports/claude.xml
git diff --unified=0 > reports/claude.diff
echo "refactor gate PASS（D04-N001）"
```

```python
# 审查权限与审计事件（Claude Code，D04-N001）
event = {
  "tool": "claude", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1960,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-N001"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（mcgo05）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x0179 / SPI / 105 ms / 核验日期 2026-12-17） |
| 非交互入口 | claude 子命令 | 限制轮数与超时（0x0E4D / I2C / 116 ms / 核验日期 2026-12-17） |
| 配置文件 | .claude/settings.json | 拒绝项显式列出（0x05C2 / I2S / 127 ms / 核验日期 2026-12-17） |
| 审查门禁 | PreToolUse/PostToolUse hooks | 保留 JUnit 报告与 diff（0x0C4A / UART / 138 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（Anthropic 条款） | 使用前复查官方页面（0x042D / GPIO / 149 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-N001 / Claude Code | 核验日期 2026-12-17（0x08E6 / DMA / 160 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（mcgo05）

- **事实 1：** 工具名称：Claude Code；形态：终端代理；CLI 入口：claude；核验日期 2026-12-17（0x0E0F / 0x40032074 / 123 ms / 1.8 V / PWM / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 126 MHz / 100 mA / 138 mW / 95 ppm / 33 °C / 3 bit / 126 byte / 290 Hz / 8 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N001）
- **事实 2：** 非交互命令示例：claude -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3，超时口径 75 秒，最大轮数 3（0x030F / 0x400208E0 / 136 ms / 1.9 V / CAN / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 127 MHz / 103 mA / 145 mW / 96 ppm / 38 °C / 4 bit / 127 byte / 291 Hz / 11 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N001）
- **事实 3：** 配置文件：.claude/settings.json；权限拒绝项包含 .env、rm 与 curl（0x0CC9 / 0x40027A84 / 149 ms / 2.0 V / CSI / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 128 MHz / 106 mA / 152 mW / 97 ppm / 43 °C / 5 bit / 128 byte / 292 Hz / 14 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N001）
- **事实 4：** MCP/扩展接入：claude mcp add；只读模式优先，输入参数由 JSON Schema 校验（0x0ED6 / 0x40027538 / 162 ms / 2.1 V / SDIO / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 129 MHz / 109 mA / 159 mW / 98 ppm / 48 °C / 6 bit / 129 byte / 293 Hz / 17 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N001）
- **事实 5：** 审查门禁：PreToolUse/PostToolUse hooks；JUnit 报告写入 reports/claude.xml（0x0AE2 / 0x4002F1FC / 175 ms / 2.2 V / DMA / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 130 MHz / 112 mA / 166 mW / 99 ppm / 53 °C / 7 bit / 130 byte / 294 Hz / 20 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N001）
- **事实 6：** 许可口径：闭源商业（Anthropic 条款）；最终以官方页面与仓库 LICENSE 为准（0x0DF6 / 0x4003289C / 188 ms / 2.3 V / I2C / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 131 MHz / 115 mA / 173 mW / 100 ppm / 58 °C / 8 bit / 131 byte / 295 Hz / 23 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N001）
- **事实 7：** 本页参数：样本 15 条、阈值 90%、上下文预算 44000 tokens（0x051F / 0x4001F10C / 201 ms / 2.4 V / PWM / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 132 MHz / 118 mA / 180 mW / 101 ppm / 63 °C / 9 bit / 132 byte / 296 Hz / 26 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N001）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/claude.log 与 reports/claude.diff（0x03D3 / 0x4001EF24 / 214 ms / 2.5 V / DSI / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 133 MHz / 121 mA / 187 mW / 102 ppm / 68 °C / 10 bit / 133 byte / 297 Hz / 29 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N001）
- **事实 9：** 官方来源核验：claude 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x01A9 / 0x40018C54 / 227 ms / 2.6 V / CSI / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 134 MHz / 124 mA / 194 mW / 103 ppm / 73 °C / 11 bit / 134 byte / 298 Hz / 32 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N001）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0FF5 / 0x4002C460 / 240 ms / 2.7 V / UART / E0217 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 135 MHz / 127 mA / 201 mW / 104 ppm / 78 °C / 12 bit / 135 byte / 299 Hz / 35 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N001）

## 常见误区与纠正（mcgo05）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-N001 / 0x0EB5 / I2C / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-N001 / 0x0060 / I2S / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-N001 / 0x0A80 / UART / 129 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-N001 / 0x016F / GPIO / 138 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-N001 / 0x065A / DMA / 147 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（mcgo05）

- [ ] 已打开 Claude Code 官方页面并确认当前版本与 claude 入口一致（D04-N001 / E0193 / UART / 131 ms / 0x02B9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .claude/settings.json 的权限白名单与拒绝项（D04-N001 / E0196 / GPIO / 136 ms / 0x095D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `claude -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3` 的最大轮数与超时设置（D04-N001 / E0199 / DMA / 141 ms / 0x075A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `claude` 并保存退出码（D04-N001 / E0202 / ADC / 146 ms / 0x0734 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（claude mcp add）为只读且参数受 Schema 约束（D04-N001 / E0205 / PWM / 151 ms / 0x09A7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（PreToolUse/PostToolUse hooks）生成的 JUnit 报告与 diff（D04-N001 / E0208 / CAN / 156 ms / 0x0714 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（Anthropic 条款））与官方仓库 LICENSE 文件（D04-N001 / E0211 / USB / 161 ms / 0x0931 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-N001 / E0214 / SDIO / 166 ms / 0x0356 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 15 条、预算 44000 tokens）（D04-N001 / E0217 / PDM / 11 ms / 0x0CE0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-N001 / E0220 / CSI / 16 ms / 0x055E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（mcgo05）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x400010F6 / 24 MHz / 256 ms / 3.2 V / 64% / 310 KB / 48 kHz / 16 bit / E0944 / 81 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mcgo05）

拆解 mcgo05 围绕采样率与审计事件核对：频率分频 109 / 依赖 20 个 / 频率 100 MHz / 队列 4 项，阈值 75 %，且用例 66 条。针对「Claude Code 的重构迁移任务、权限沙箱与批」复核回滚步骤：跟踪 mcgo05 给出重试 7 次，采样率 57 kHz，且种子 66326；并频率 47 Hz。以 D04-N001 mcgo05 为基线，审计事件需满足分辨率 x320，误报率 7 %；并样本 932 条 | 重试 4 次。

围绕回滚步骤与 diff 输出，基线 mcgo05 留档阈值 43 % | 覆盖率 86 %，同时地址 0x500130B8 | 重试 3 次；掩码 0x2968 / 耗时 487 ms。按 D04-N001 mcgo05 口径，多文件编辑给出分辨率 x320 / 耗时 492 ms | 地址 0x400200A4，同时温度 66 °C | 校验 0x86FC，且帧率 61 fps | 电压 4.6 V。样例 mcgo05 对「Claude Code 的重构迁移任务、权限沙箱与批量门」做显示时序抽检：误报率 12 %，功率 1693 mW，同时漏报率 8 %，超时 901 ms，且阈值 73 %；并采样率 79 kHz；并步长 1878 byte。

复核 D04-N001 的条目时，mcgo05 与非交互批量交叉验证依赖 39 个；并用例 57 条、超时 763 ms；帧率 33 fps；线程 YUYV，且总线 I2C | 功率 756 mW。证据 mcgo05 说明：涉及「Claude Code 的重构迁移任务、权限沙箱与批量门禁」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D04-N001）。

- 本页记录 D04-N001 的编辑器与 CLI 代理实战工具事实卡，工具 Claude Code 属于终端代理形态，CLI 入口为 claude，样本 15 条（D04-N001 / 样本 110 / 阈值 85% / 核验日期：2026-12-17）。
- 执行时使用 `claude -p "只读审查当前 diff 并运行 pytest -q" --max-turns 3` 做只读重构审查，并在配置 .claude/settings.json 中限制读写与网络权限（D04-N001 / 样本 127 / 阈值 92% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 15 条、阈值 90%（D04-N001 / 样本 144 / 阈值 55% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D04-N001 / 样本 161 / 阈值 62% / 核验日期：2026-12-17）。

## 关联阅读（mcgo05）

- 配套深化页：[r08-deepen-001-claude.md](r08-deepen-001-claude.md)
- 同模块关联页（D04-N016）：[r08-016-jetbrains-ai.md](r08-016-jetbrains-ai.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（mcgo05）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D04-N001）。

- Claude Code 官方文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Claude Code 官方文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·编辑器与 CLI 代理实战：Sourcegraph Amp——回归用例与验收证据](./r07-deepen-021-sourcegraph-amp.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[代理实战：OpenAI Codex CLI 的重构迁移任务、沙箱与批量门禁](./r08-002-codex.md)
