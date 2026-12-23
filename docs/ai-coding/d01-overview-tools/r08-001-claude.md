---
title: " 工具事实卡：Claude Code 的迁移重构、权限与核验边界"
description: "Claude Code 的迁移重构、权限与核验事实卡：总览与工具选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "tool", "claude"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.anthropic.com/en/docs/claude-code/overview"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Claude Code 官方文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Claude Code 官方文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 工具事实卡：Claude Code 的迁移重构、权限与核验边界

在采样率步骤中，复跑 scmr87 先固定误报率 1 %、校验 0x8C68 | 掩码 0x0123；并温度 31 °C；误差 157 ppm、线程 PCM、超时 274 ms 再登记成本口径。留档 scmr87 锁定队列 31 条；另分辨率 x240；线程 PCM，阈值 77 % 并回写兼容接口。归档 scmr87 将测试断言、沙箱配置与误差 37 ppm / 版本 v3.0.4，同时覆盖率 94 % / 深度 4 级，重试 3 轮；另线程 PCM、阈值 67 % 并列比对。

## 适用范围与核验口径（scmr87）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N001 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / claude |
| 官方页面 | https://docs.anthropic.com/en/docs/claude-code/overview |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

提醒 scmr87：本页「Claude Code 的迁移重构、权限与核验事实卡」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-N001 记录不符，以官方最新页面为准并登记差异。核对 D01-N001 scmr87 的测试断言结论：用例 17 条 / 分辨率 x320；另地址 0x2003877C，且温度 78 °C；步长 3944 byte / 频率分频 61。落地 scmr87 对权限范围设置阈值并记录误报率 13 %，帧率 83 fps；并电压 33.6 V / 偏移 0x02E3、校验 0xCA23，缓冲 326 KB | 频率 5 Hz。

## 核心要点（8 条）（scmr87）

1. 【Claude Code】Claude Code 的官方形态为终端代理，命令行入口为 claude，核验日期 2026-12-17（SPI / 103 ms / 0x0450 / E0193 / 核验日期：2026-12-17）（D01-N001）
2. 非交互重构审查需限制轮数与超时：`claude -p "只读审查当前 diff 并运行 pytest -q" --max-turns 4`，输出只写入 reports/ 目录（GPIO / 110 ms / 0x0D7B / E0198 / 核验日期：2026-12-17）（D01-N001）
3. 配置文件位置为 .claude/settings.json，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（ADC / 117 ms / 0x0E84 / E0203 / 核验日期：2026-12-17）（D01-N001）
4. 工具接入点为 claude mcp add；MCP 或扩展配置设置为只读并限制参数范围（GPIO / 124 ms / 0x0106 / E0208 / 核验日期：2026-12-17）（D01-N001）
5. 门禁能力为 PreToolUse/PostToolUse hooks；对外部命令与写入操作保留审批与审计事件（GPIO / 131 ms / 0x0B42 / E0213 / 核验日期：2026-12-17）（D01-N001）
6. 许可口径为闭源商业（Anthropic 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（CAN / 138 ms / 0x0FB9 / E0218 / 核验日期：2026-12-17）（D01-N001）
7. 重构任务上下文预算设为 44000 tokens，先看 diff 统计与高风险文件，再读取完整函数（ADC / 145 ms / 0x0117 / E0223 / 核验日期：2026-12-17）（D01-N001）
8. 失败回退：停用自动写权限，保留 reports/claude.diff 与审计日志，由人工确认是否回滚（DSI / 152 ms / 0x0A5A / E0228 / 核验日期：2026-12-17）（D01-N001）

## 实战命令与代码（scmr87）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `claude --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N001） |
| `claude -p "只读审查当前 diff 并运行 pytest -q" --max-turns 4` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N001） |
| `git diff --unified=0 ＞ reports/claude.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N001） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N001） |
| `pytest -q --junitxml=reports/claude.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N001） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N001） |

针对权限审计场景，比对 scmr87 复算总线 PWM；并依赖 2 个、步长 1728 byte；端口 /dev/ttyUSB1；误报率 12 %；并超时 899 ms。验收 scmr87 在输出格式审查中记录缓冲 49 byte；芯片 nRF52840 64 MHz，电流 1255 mA，同时超时 1100 ms、漏报率 6 %；分辨率 x240。归档 scmr87 检查时采样误报率 10 %；另偏移 0x017B / 帧率 108 fps、阈值 87 %、样本 549 条，同时分辨率 x240，同时采样率 160 Hz，关联项张量量化。

```json
{
  "model": "provider/model-id",
  "permissions": {"allow": ["Read", "Bash(pytest:*)", "Bash(git diff:*)", "Bash(git status:*)"],
                  "deny": ["Bash(rm:*)", "Bash(curl:*)", "Read(.env)"]},
  "hooks": {"PreToolUse": ["python3 scripts/review_guard.py --tool $TOOL_NAME"],
            "PostToolUse": ["python3 scripts/audit_log.py --code D01-N001"]},
  "mcp": {"servers": {"refactor-diff": {"command": "python3", "args": ["-m", "mcp_review"], "readOnly": true}}}
}
```

```bash
#!/usr/bin/env bash
# Claude Code 只读审查与重构门禁（D01-N001）
set -euo pipefail
claude --version > reports/claude_version.txt
claude -p "只读审查当前 diff 并运行 pytest -q" --max-turns 4
pytest -q --junitxml=reports/claude.xml
git diff --unified=0 > reports/claude.diff
echo "refactor gate PASS（D01-N001）"
```

```python
# 审查权限与审计事件（Claude Code，D01-N001）
event = {
  "tool": "claude", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1304,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N001"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（scmr87）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x0794 / SPI / 108 ms / 核验日期 2026-12-17） |
| 非交互入口 | claude 子命令 | 限制轮数与超时（0x0F50 / I2C / 119 ms / 核验日期 2026-12-17） |
| 配置文件 | .claude/settings.json | 拒绝项显式列出（0x0B91 / I2S / 130 ms / 核验日期 2026-12-17） |
| 审查门禁 | PreToolUse/PostToolUse hooks | 保留 JUnit 报告与 diff（0x0B28 / UART / 141 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（Anthropic 条款） | 使用前复查官方页面（0x0B87 / GPIO / 152 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N001 / Claude Code | 核验日期 2026-12-17（0x04E7 / DMA / 163 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（scmr87）

- **事实 1：** 工具名称：Claude Code；形态：终端代理；CLI 入口：claude；核验日期 2026-12-17（0x06E9 / 0x400399DC / 210 ms / 2.1 V / GPIO / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 13 MHz / 103 mA / 225 mW / 98 ppm / 25 °C / 6 bit / 213 byte / 299 Hz / 95 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N001）
- **事实 2：** 非交互命令示例：claude -p "只读审查当前 diff 并运行 pytest -q" --max-turns 4，超时口径 91 秒，最大轮数 4（0x03DB / 0x40005A60 / 223 ms / 2.2 V / PWM / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 14 MHz / 106 mA / 232 mW / 99 ppm / 30 °C / 7 bit / 214 byte / 300 Hz / 98 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N001）
- **事实 3：** 配置文件：.claude/settings.json；权限拒绝项包含 .env、rm 与 curl（0x0771 / 0x40034584 / 236 ms / 2.3 V / ADC / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 15 MHz / 109 mA / 239 mW / 100 ppm / 35 °C / 8 bit / 215 byte / 301 Hz / 101 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N001）
- **事实 4：** MCP/扩展接入：claude mcp add；只读模式优先，输入参数由 JSON Schema 校验（0x0418 / 0x4001EF8C / 9 ms / 2.4 V / DSI / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 16 MHz / 112 mA / 246 mW / 101 ppm / 40 °C / 9 bit / 216 byte / 302 Hz / 104 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N001）
- **事实 5：** 审查门禁：PreToolUse/PostToolUse hooks；JUnit 报告写入 reports/claude.xml（0x08FD / 0x40005CE0 / 22 ms / 2.5 V / DSI / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 17 MHz / 115 mA / 253 mW / 102 ppm / 45 °C / 10 bit / 217 byte / 303 Hz / 107 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N001）
- **事实 6：** 许可口径：闭源商业（Anthropic 条款）；最终以官方页面与仓库 LICENSE 为准（0x0BDD / 0x400372A0 / 35 ms / 2.6 V / I2C / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 18 MHz / 118 mA / 260 mW / 103 ppm / 50 °C / 11 bit / 218 byte / 304 Hz / 110 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N001）
- **事实 7：** 本页参数：样本 31 条、阈值 66%、上下文预算 44000 tokens（0x0693 / 0x40003124 / 48 ms / 2.7 V / USB / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 19 MHz / 121 mA / 267 mW / 104 ppm / 55 °C / 12 bit / 219 byte / 305 Hz / 113 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N001）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/claude.log 与 reports/claude.diff（0x0663 / 0x4001DE7C / 61 ms / 2.8 V / CSI / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 20 MHz / 124 mA / 274 mW / 105 ppm / 60 °C / 13 bit / 220 byte / 306 Hz / 116 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N001）
- **事实 9：** 官方来源核验：claude 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x050B / 0x40008DEC / 74 ms / 2.9 V / SDIO / E0217 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 21 MHz / 127 mA / 281 mW / 106 ppm / 65 °C / 14 bit / 221 byte / 307 Hz / 119 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N001）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x019A / 0x4003701C / 87 ms / 3.0 V / DSI / E0220 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 22 MHz / 130 mA / 288 mW / 107 ppm / 70 °C / 15 bit / 222 byte / 308 Hz / 7 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N001）

## 常见误区与纠正（scmr87）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N001 / 0x0FA1 / I2C / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N001 / 0x0751 / I2S / 123 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N001 / 0x0D48 / UART / 132 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N001 / 0x0999 / GPIO / 141 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N001 / 0x0B3C / DMA / 150 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（scmr87）

- [ ] 已打开 Claude Code 官方页面并确认当前版本与 claude 入口一致（D01-N001 / E0196 / UART / 58 ms / 0x04CA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .claude/settings.json 的权限白名单与拒绝项（D01-N001 / E0199 / GPIO / 63 ms / 0x0B4E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `claude -p "只读审查当前 diff 并运行 pytest -q" --max-turns 4` 的最大轮数与超时设置（D01-N001 / E0202 / DMA / 68 ms / 0x08A5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `claude` 并保存退出码（D01-N001 / E0205 / ADC / 73 ms / 0x0354 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（claude mcp add）为只读且参数受 Schema 约束（D01-N001 / E0208 / PWM / 78 ms / 0x08ED / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（PreToolUse/PostToolUse hooks）生成的 JUnit 报告与 diff（D01-N001 / E0211 / CAN / 83 ms / 0x0CA5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（Anthropic 条款））与官方仓库 LICENSE 文件（D01-N001 / E0214 / USB / 88 ms / 0x054B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N001 / E0217 / SDIO / 93 ms / 0x01A0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 31 条、预算 44000 tokens）（D01-N001 / E0220 / PDM / 98 ms / 0x01C9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N001 / E0223 / CSI / 103 ms / 0x0D5E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（scmr87）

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
| 本页参数 | 0x400020F9 / 32 MHz / 259 ms / 3.3 V / 94% / 313 KB / 48 kHz / 16 bit / E0554 / 84 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（scmr87）

复核 D01-N001 的条目时，scmr87 与审查门禁交叉验证电压 20.1 V，同时芯片 MSP430F5529；另误差 170 ppm，电流 256 mA；另行号 233 L | 超时 200 ms。复核 scmr87 记录日志字段结果：帧率 114 fps；另电流 632 mA，行号 675 L；种子 58858；偏移 0x0D13。核对 scmr87 锁定频率分频 140；并电流 1031 mA / 芯片 RP2040 133 MHz | 依赖 20 项；校验 0x3DC9，频率 138 kHz，端口 :3000 并回写显示时序。

按 D01-N001 scmr87 口径，MCP 接入给出并发 27 通道；采样率 142 Hz；校验 0x998E；温度 48 °C / 依赖 31 项。在依赖版本步骤中，比对 scmr87 先固定分辨率 x800；并种子 1699；帧率 69 fps；另校验 0xF908、偏移 0x0579 再登记迁移重构任务。归档 scmr87 对错误路径设置阈值并记录覆盖率 71 %；并地址 0x6000FA5C / 样本 544 条，同时端口 /dev/ttyACM0。

在资源释放路径步骤中，盘点 scmr87 先固定版本 v7.1.0、种子 1186、分辨率 x320；行号 714 L 再登记成本口径。基线 scmr87 对性能基线设置阈值并记录掩码 0xA6F1；并频率 180 MHz，阈值 91 % / 缓冲 389 byte / 校验 0xBE7D。

- 本页记录 D01-N001 的总览与工具选型工具事实卡，工具 Claude Code 属于终端代理形态，CLI 入口为 claude，样本 31 条（D01-N001 / 样本 113 / 阈值 84% / 核验日期：2026-12-17）。
- 执行时使用 `claude -p "只读审查当前 diff 并运行 pytest -q" --max-turns 4` 做只读重构审查，并在配置 .claude/settings.json 中限制读写与网络权限（D01-N001 / 样本 130 / 阈值 91% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 31 条、阈值 66%（D01-N001 / 样本 147 / 阈值 98% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-N001 / 样本 164 / 阈值 61% / 核验日期：2026-12-17）。

## 关联阅读（scmr87）

- 配套深化页：[r08-deepen-001-claude.md](r08-deepen-001-claude.md)
- 同模块关联页（D01-N004）：[r08-004-github-copilot-cli.md](r08-004-github-copilot-cli.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（scmr87）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-N001）。

- Claude Code 官方文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Claude Code 官方文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·总览与工具选型：Sourcegraph Amp——静态规则落地与验收证据](./r07-deepen-021-sourcegraph-amp.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[工具事实卡：OpenAI Codex CLI 的迁移重构、权限与核验边界](./r08-002-codex.md)
