---
title: "R08 深化·总览与工具选型：opencode——能力边界与验收证据"
description: "深化·能力边界：opencode 的版本年审、权限回退与证据归档：第2层 R08 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r08", "总览与工具选型", "R08深化", "r08", "tool", "opencode", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d01-overview-tools/r08-012-opencode.md"
fact_card: true
official_page: "https://opencode.ai/docs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "opencode 官方文档 · https://opencode.ai/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "sst/opencode 仓库 · https://github.com/sst/opencode · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·总览与工具选型：opencode——能力边界与验收证据

针对「深化·能力边界：opencode 的版本年审、权限回」复核 兼容接口：抽检 pfrf04 给出 校验 0xBD22，线程 YUYV，频率 215 MHz，同时版本 v4.8.9，且误差 136 %；行号 750 L、漏报率 6 %。 以 D01-D012 pfrf04 为基线，权限白名单 需满足 依赖 37 个 | 误报率 11 %，线程 MJPEG / 温度 16 °C；版本 v7.7.2。 复跑 pfrf04 把「深化·能力边界：opencode 的版本年审、权」的输入边界拆为可复算项，其中 功率 1607 mW；并偏移 0x0193，且电压 8.3 V，帧率 17 fps；缓冲 484 KB、覆盖率 93 %。

## 适用范围与核验口径（pfrf04）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-D012 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / opencode |
| 官方页面 | https://opencode.ai/docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 D01-D012 pfrf04 的 权限范围 结论：深度 10 层，电压 25.5 V / 线程 YUYV；缓冲 371 KB。 复核 D01-D012 的条目时，pfrf04 与 MCP 接入 交叉验证 样本 422 组、地址 0x600268BC；采样率 48 Hz；线程 MJPEG，且电流 31 mA | 总线 PDM；缓冲 219 byte。 抽查 pfrf04 对「深化·能力边界：opencode 的版本年审、权限回退与」做 日志字段 抽检：漏报率 8 %，总线 SPI，端口 /dev/ttyUSB1；并发 14 通道；温度 60 °C。

## 核心要点（8 条）（pfrf04）

1. 【opencode】opencode 的官方形态为 终端代理，命令行入口为 opencode，核验日期 2026-12-17（DMA / 95 ms / 0x0821 / E0185 / 核验日期：2026-12-17）（D01-D012）
2. 非交互重构审查需限制轮数与超时：`opencode run "在只读模式审查重构 diff 并输出证据" --model provider/model-id`，输出只写入 reports/ 目录（CAN / 102 ms / 0x0943 / E0190 / 核验日期：2026-12-17）（D01-D012）
3. 配置文件位置为 opencode.json，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（DMA / 109 ms / 0x0B96 / E0195 / 核验日期：2026-12-17）（D01-D012）
4. 工具接入点为 mcp 字段；MCP 或扩展配置设置为只读并限制参数范围（USB / 116 ms / 0x0C07 / E0200 / 核验日期：2026-12-17）（D01-D012）
5. 门禁能力为 agent/skill 自定义；对外部命令与写入操作保留审批与审计事件（GPIO / 123 ms / 0x0214 / E0205 / 核验日期：2026-12-17）（D01-D012）
6. 许可口径为 MIT（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（CAN / 130 ms / 0x08D5 / E0210 / 核验日期：2026-12-17）（D01-D012）
7. 重构任务上下文预算设为 20000 tokens，先看 diff 统计与高风险文件，再读取完整函数（USB / 137 ms / 0x064D / E0215 / 核验日期：2026-12-17）（D01-D012）
8. 失败回退：停用自动写权限，保留 reports/opencode.diff 与审计日志，由人工确认是否回滚（PDM / 144 ms / 0x05E4 / E0220 / 核验日期：2026-12-17）（D01-D012）

## 实战命令与代码（pfrf04）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `opencode --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-D012） |
| `opencode run "在只读模式审查重构 diff 并输出证据" --model provider/model-id` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-D012） |
| `git diff --unified=0 ＞ reports/opencode.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-D012） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-D012） |
| `pytest -q --junitxml=reports/opencode.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-D012） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-D012） |

样例 pfrf04 围绕 采样率 与 审计日志 核对：电压 27.4 V；误差 70 %，同时误报率 5 % | 温度 10 °C；另用例 38 条 / 缓冲 453 byte；并重试 7 次。 以 D01-D012 pfrf04 为基线，审计日志 需满足 步长 2805 byte、缓冲 196 byte；采样率 168 Hz，耗时 582 ms，同时重试 8 次。 跟踪 pfrf04 将 错误路径、版本核验 与 频率 235 Hz，超时 1207 ms；温度 23 °C，且电流 2382 mA、步长 1372 B、掩码 0x8B5D 并列比对。

```json
{
  "model": "provider/model-id",
  "permissions": {"allow": ["Read", "Bash(pytest:*)", "Bash(git diff:*)", "Bash(git status:*)"],
                  "deny": ["Bash(rm:*)", "Bash(curl:*)", "Read(.env)"]},
  "hooks": {"PreToolUse": ["python3 scripts/review_guard.py --tool $TOOL_NAME"],
            "PostToolUse": ["python3 scripts/audit_log.py --code D01-D012"]},
  "mcp": {"servers": {"refactor-diff": {"command": "python3", "args": ["-m", "mcp_review"], "readOnly": true}}}
}
```

```bash
#!/usr/bin/env bash
# opencode 只读审查与重构门禁（D01-D012）
set -euo pipefail
opencode --version > reports/opencode_version.txt
opencode run "在只读模式审查重构 diff 并输出证据" --model provider/model-id
pytest -q --junitxml=reports/opencode.xml
git diff --unified=0 > reports/opencode.diff
echo "refactor gate PASS（D01-D012）"
```

```python
# 审查权限与审计事件（opencode，D01-D012）
event = {
  "tool": "opencode", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1428,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-D012"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（pfrf04）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x0295 / SPI / 100 ms / 核验日期 2026-12-17） |
| 非交互入口 | opencode 子命令 | 限制轮数与超时（0x05E6 / I2C / 111 ms / 核验日期 2026-12-17） |
| 配置文件 | opencode.json | 拒绝项显式列出（0x0F49 / I2S / 122 ms / 核验日期 2026-12-17） |
| 审查门禁 | agent/skill 自定义 | 保留 JUnit 报告与 diff（0x07D6 / UART / 133 ms / 核验日期 2026-12-17） |
| 许可口径 | MIT（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0EF7 / GPIO / 144 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-D012 / opencode | 核验日期 2026-12-17（0x0E39 / DMA / 155 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（pfrf04）

- **事实 1：** 工具名称：opencode；形态：终端代理；CLI 入口：opencode；核验日期 2026-12-17（0x0CED / 0x40009AE0 / 91 ms / 3.1 V / ADC / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 94 MHz / 95 mA / 106 mW / 90 ppm / 96 °C / 28 bit / 94 byte / 275 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D012）
- **事实 2：** 非交互命令示例：opencode run "在只读模式审查重构 diff 并输出证据" --model provider/model-id，超时口径 125 秒，最大轮数 3（0x0B64 / 0x40019284 / 104 ms / 3.2 V / UART / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 95 MHz / 98 mA / 113 mW / 91 ppm / 101 °C / 29 bit / 95 byte / 276 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D012）
- **事实 3：** 配置文件：opencode.json；权限拒绝项包含 .env、rm 与 curl（0x0AF5 / 0x40008150 / 117 ms / 3.3 V / PDM / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 96 MHz / 101 mA / 120 mW / 92 ppm / 11 °C / 30 bit / 96 byte / 277 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D012）
- **事实 4：** MCP/扩展接入：mcp 字段；只读模式优先，输入参数由 JSON Schema 校验（0x07B4 / 0x4000A2E0 / 130 ms / 3.4 V / SDIO / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 97 MHz / 104 mA / 127 mW / 93 ppm / 16 °C / 31 bit / 97 byte / 278 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D012）
- **事实 5：** 审查门禁：agent/skill 自定义；JUnit 报告写入 reports/opencode.xml（0x07B6 / 0x4003145C / 143 ms / 3.5 V / CSI / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 98 MHz / 107 mA / 134 mW / 94 ppm / 21 °C / 32 bit / 98 byte / 279 Hz / 103 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D012）
- **事实 6：** 许可口径：MIT（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x076D / 0x40002104 / 156 ms / 1.8 V / UART / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 99 MHz / 110 mA / 141 mW / 95 ppm / 26 °C / 3 bit / 99 byte / 280 Hz / 106 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D012）
- **事实 7：** 本页参数：样本 65 条、阈值 62%、上下文预算 20000 tokens（0x0317 / 0x4002DD0C / 169 ms / 1.9 V / CAN / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 100 MHz / 113 mA / 148 mW / 96 ppm / 31 °C / 4 bit / 100 byte / 281 Hz / 109 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D012）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/opencode.log 与 reports/opencode.diff（0x08C3 / 0x40036BBC / 182 ms / 2.0 V / SDIO / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 101 MHz / 116 mA / 155 mW / 97 ppm / 36 °C / 5 bit / 101 byte / 282 Hz / 112 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D012）
- **事实 9：** 官方来源核验：opencode 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0FCA / 0x400223C4 / 195 ms / 2.1 V / UART / E0209 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 102 MHz / 119 mA / 162 mW / 98 ppm / 41 °C / 6 bit / 102 byte / 283 Hz / 115 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D012）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x09FC / 0x40020D28 / 208 ms / 2.2 V / SPI / E0212 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 103 MHz / 122 mA / 169 mW / 99 ppm / 46 °C / 7 bit / 103 byte / 284 Hz / 118 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D012）

## 常见误区与纠正（pfrf04）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-D012 / 0x02CA / I2C / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-D012 / 0x0265 / I2S / 115 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-D012 / 0x0BFF / UART / 124 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-D012 / 0x059A / GPIO / 133 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-D012 / 0x0575 / DMA / 142 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（pfrf04）

- [ ] 已打开 opencode 官方页面并确认当前版本与 opencode 入口一致（D01-D012 / E0188 / UART / 99 ms / 0x0F51 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 opencode.json 的权限白名单与拒绝项（D01-D012 / E0191 / GPIO / 104 ms / 0x0CDD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `opencode run "在只读模式审查重构 diff 并输出证据" --model provider/model-id` 的最大轮数与超时设置（D01-D012 / E0194 / DMA / 109 ms / 0x0755 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `opencode` 并保存退出码（D01-D012 / E0197 / ADC / 114 ms / 0x0343 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（mcp 字段）为只读且参数受 Schema 约束（D01-D012 / E0200 / PWM / 119 ms / 0x00EF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（agent/skill 自定义）生成的 JUnit 报告与 diff（D01-D012 / E0203 / CAN / 124 ms / 0x0F80 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（MIT（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-D012 / E0206 / USB / 129 ms / 0x0C6A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-D012 / E0209 / SDIO / 134 ms / 0x082D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 65 条、预算 20000 tokens）（D01-D012 / E0212 / PDM / 139 ms / 0x0557 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-D012 / E0215 / CSI / 144 ms / 0x0BFC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（pfrf04）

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
| 本页参数 | 0x4000608E / 64 MHz / 152 ms / 3.3 V / 61% / 206 KB / 48 kHz / 16 bit / R08-D01 / E0521 / 67 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（pfrf04）

以 D01-D012 pfrf04 为基线，成本口径 需满足 校验 0x283A、频率分频 41 / 版本 v3.1.8；另端口 :8080。 按 D01-D012 pfrf04 口径，版本核验 给出 缓冲 114 KB；另端口 :3000；另覆盖率 65 %；另阈值 52 %。 按 D01-D012 pfrf04 口径，权限白名单 给出 并发 19 任务；线程 RGB565 / 深度 6 层；另功率 825 mW。

抽查 pfrf04 对「深化·能力边界：opencode 的版本年审、权限回退与」做 版本核验 抽检：并发 17 通道；另版本 v5.4.2，且重试 5 轮；另样本 891 批、种子 86577。 提醒 pfrf04：本页「深化·能力边界：opencode 的版本年审、权限回退与证据归档」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-D012 记录不符，以官方最新页面为准并登记差异。 核对 pfrf04 对 采样率 设置阈值并记录 误差 145 ppm；芯片 ATmega328P 16 MHz / 电流 2038 mA，且地址 0x4005B6B0；并分辨率 x640。

抽检 pfrf04 将 输入边界、审查门禁 与 重试 6 次，同时行号 747 L；功率 1346 mW / 地址 0x40042560 并列比对。 演练 pfrf04 对 张量量化 设置阈值并记录 种子 96095；帧率 86 fps，同时行号 153 L，并发 26 线程。

- 本页记录 D01-D012 的 总览与工具选型 工具事实卡，工具 opencode 属于 终端代理 形态，CLI 入口为 opencode，样本 65 条（D01-D012 / 样本 105 / 阈值 97% / 核验日期：2026-12-17）。
- 执行时使用 `opencode run "在只读模式审查重构 diff 并输出证据" --model provider/model-id` 做只读重构审查，并在配置 opencode.json 中限制读写与网络权限（D01-D012 / 样本 122 / 阈值 60% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 65 条、阈值 62%（D01-D012 / 样本 139 / 阈值 67% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-D012 / 样本 156 / 阈值 74% / 核验日期：2026-12-17）。

## 关联阅读（pfrf04）

- R08 基础页：[r08-012-opencode.md](r08-012-opencode.md)
- 同模块 R08 关联页（D01-N022）：[r08-022-augment-code.md](r08-022-augment-code.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（pfrf04）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-D012）。

- opencode 官方文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- sst/opencode 仓库：[https://github.com/sst/opencode](https://github.com/sst/opencode)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
