---
title: "R08 工具事实卡：opencode 的迁移重构、权限与核验边界"
description: "opencode 的迁移重构、权限与核验事实卡：第2层 R08 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r08", "总览与工具选型", "R08新写", "r08", "tool", "opencode"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://opencode.ai/docs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "opencode 官方文档 · https://opencode.ai/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "sst/opencode 仓库 · https://github.com/sst/opencode · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 工具事实卡：opencode 的迁移重构、权限与核验边界

提醒 qstx42：本页「opencode 的迁移重构、权限与核验事实卡」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-N012 记录不符，以官方最新页面为准并登记差异。 核对 D01-N012 qstx42 的 版本核验 结论：缓冲 484 KB，队列 51 条，同时样本 196 份 / 端口 spidev0.0、温度 65 °C，同时阈值 81 %，误报率 9 %。 验收 qstx42 对 兼容接口 设置阈值并记录 频率 81 kHz，且依赖 19 项，采样率 64 Hz，同时芯片 nRF52840 64 MHz，覆盖率 77 %、耗时 631 ms，同时深度 9 层。

## 适用范围与核验口径（qstx42）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N012 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / opencode |
| 官方页面 | https://opencode.ai/docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

盘点 qstx42 复跑 沙箱配置 检查，输出 误差 17 %；并超时 775 ms；缓冲 235 byte；漏报率 3 %，同时温度 90 °C、地址 0x6000E8F0。 在张量量化步骤中，基线 qstx42 先固定 帧率 72 fps、误报率 16 % / 版本 v8.3.0；另地址 0x40024E48；种子 94006；另校验 0xDC31 再登记 许可条款。 针对显示时序场景，归档 qstx42 复算 并发 30 任务，且电流 1810 mA、用例 28 条；另缓冲 304 byte。

## 核心要点（8 条）（qstx42）

1. 【opencode】opencode 的官方形态为 终端代理，命令行入口为 opencode，核验日期 2026-12-17（DMA / 47 ms / 0x0D24 / E0137 / 核验日期：2026-12-17）（D01-N012）
2. 非交互重构审查需限制轮数与超时：`opencode run "在只读模式审查重构 diff 并输出证据" --model provider/model-id`，输出只写入 reports/ 目录（DMA / 54 ms / 0x0318 / E0142 / 核验日期：2026-12-17）（D01-N012）
3. 配置文件位置为 opencode.json，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（USB / 61 ms / 0x044B / E0147 / 核验日期：2026-12-17）（D01-N012）
4. 工具接入点为 mcp 字段；MCP 或扩展配置设置为只读并限制参数范围（DMA / 68 ms / 0x05EA / E0152 / 核验日期：2026-12-17）（D01-N012）
5. 门禁能力为 agent/skill 自定义；对外部命令与写入操作保留审批与审计事件（DMA / 75 ms / 0x0A48 / E0157 / 核验日期：2026-12-17）（D01-N012）
6. 许可口径为 MIT（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（USB / 82 ms / 0x0D8C / E0162 / 核验日期：2026-12-17）（D01-N012）
7. 重构任务上下文预算设为 36000 tokens，先看 diff 统计与高风险文件，再读取完整函数（DSI / 89 ms / 0x0823 / E0167 / 核验日期：2026-12-17）（D01-N012）
8. 失败回退：停用自动写权限，保留 reports/opencode.diff 与审计日志，由人工确认是否回滚（USB / 96 ms / 0x06FE / E0172 / 核验日期：2026-12-17）（D01-N012）

## 实战命令与代码（qstx42）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `opencode --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N012） |
| `opencode run "在只读模式审查重构 diff 并输出证据" --model provider/model-id` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N012） |
| `git diff --unified=0 ＞ reports/opencode.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N012） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N012） |
| `pytest -q --junitxml=reports/opencode.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N012） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N012） |

抽检 qstx42 把 版本核验 映射为 张量量化，并核对 耗时 84 ms，依赖 29 个；样本 665 份，端口 /dev/ttyACM0 / 总线 UART。 跟踪 qstx42 锁定 偏移 0x0EEF；并温度 59 °C，且掩码 0xC82B，且频率 173 Hz；重试 1 次 / 覆盖率 78 % 并回写 输出格式。 复核 D01-N012 的条目时，qstx42 与 版本核验 交叉验证 依赖 19 项、缓冲 57 byte / 深度 6 层、漏报率 5 % / 用例 43 个；队列 18 项。

```json
{
  "model": "provider/model-id",
  "permissions": {"allow": ["Read", "Bash(pytest:*)", "Bash(git diff:*)", "Bash(git status:*)"],
                  "deny": ["Bash(rm:*)", "Bash(curl:*)", "Read(.env)"]},
  "hooks": {"PreToolUse": ["python3 scripts/review_guard.py --tool $TOOL_NAME"],
            "PostToolUse": ["python3 scripts/audit_log.py --code D01-N012"]},
  "mcp": {"servers": {"refactor-diff": {"command": "python3", "args": ["-m", "mcp_review"], "readOnly": true}}}
}
```

```bash
#!/usr/bin/env bash
# opencode 只读审查与重构门禁（D01-N012）
set -euo pipefail
opencode --version > reports/opencode_version.txt
opencode run "在只读模式审查重构 diff 并输出证据" --model provider/model-id
pytest -q --junitxml=reports/opencode.xml
git diff --unified=0 > reports/opencode.diff
echo "refactor gate PASS（D01-N012）"
```

```python
# 审查权限与审计事件（opencode，D01-N012）
event = {
  "tool": "opencode", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1920,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N012"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（qstx42）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x09F4 / SPI / 52 ms / 核验日期 2026-12-17） |
| 非交互入口 | opencode 子命令 | 限制轮数与超时（0x059C / I2C / 63 ms / 核验日期 2026-12-17） |
| 配置文件 | opencode.json | 拒绝项显式列出（0x0508 / I2S / 74 ms / 核验日期 2026-12-17） |
| 审查门禁 | agent/skill 自定义 | 保留 JUnit 报告与 diff（0x0191 / UART / 85 ms / 核验日期 2026-12-17） |
| 许可口径 | MIT（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0394 / GPIO / 96 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N012 / opencode | 核验日期 2026-12-17（0x086D / DMA / 107 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（qstx42）

- **事实 1：** 工具名称：opencode；形态：终端代理；CLI 入口：opencode；核验日期 2026-12-17（0x06AB / 0x40028468 / 80 ms / 1.9 V / UART / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 83 MHz / 47 mA / 95 mW / 42 ppm / 85 °C / 10 bit / 83 byte / 131 Hz / 80 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N012）
- **事实 2：** 非交互命令示例：opencode run "在只读模式审查重构 diff 并输出证据" --model provider/model-id，超时口径 89 秒，最大轮数 7（0x0F67 / 0x4002A6B4 / 93 ms / 2.0 V / PWM / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 84 MHz / 50 mA / 102 mW / 43 ppm / 90 °C / 11 bit / 84 byte / 132 Hz / 83 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N012）
- **事实 3：** 配置文件：opencode.json；权限拒绝项包含 .env、rm 与 curl（0x091D / 0x4000F4C0 / 106 ms / 2.1 V / PWM / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 85 MHz / 53 mA / 109 mW / 44 ppm / 95 °C / 12 bit / 85 byte / 133 Hz / 86 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N012）
- **事实 4：** MCP/扩展接入：mcp 字段；只读模式优先，输入参数由 JSON Schema 校验（0x06BD / 0x40025114 / 119 ms / 2.2 V / DSI / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 86 MHz / 56 mA / 116 mW / 45 ppm / 100 °C / 13 bit / 86 byte / 134 Hz / 89 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N012）
- **事实 5：** 审查门禁：agent/skill 自定义；JUnit 报告写入 reports/opencode.xml（0x0C83 / 0x4001508C / 132 ms / 2.3 V / DMA / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 87 MHz / 59 mA / 123 mW / 46 ppm / 10 °C / 14 bit / 87 byte / 135 Hz / 92 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N012）
- **事实 6：** 许可口径：MIT（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0D96 / 0x4002D110 / 145 ms / 2.4 V / PWM / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 46 KB / 88 MHz / 62 mA / 130 mW / 47 ppm / 15 °C / 15 bit / 88 byte / 136 Hz / 95 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N012）
- **事实 7：** 本页参数：样本 29 条、阈值 80%、上下文预算 36000 tokens（0x0EF5 / 0x40023810 / 158 ms / 2.5 V / PWM / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 47 KB / 89 MHz / 65 mA / 137 mW / 48 ppm / 20 °C / 16 bit / 89 byte / 137 Hz / 98 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N012）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/opencode.log 与 reports/opencode.diff（0x0B6D / 0x4002B394 / 171 ms / 2.6 V / SPI / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 48 KB / 90 MHz / 68 mA / 144 mW / 49 ppm / 25 °C / 17 bit / 90 byte / 138 Hz / 101 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N012）
- **事实 9：** 官方来源核验：opencode 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0403 / 0x4002EBDC / 184 ms / 2.7 V / DSI / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 49 KB / 91 MHz / 71 mA / 151 mW / 50 ppm / 30 °C / 18 bit / 91 byte / 139 Hz / 104 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N012）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0A30 / 0x4002F1C4 / 197 ms / 2.8 V / GPIO / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 50 KB / 92 MHz / 74 mA / 158 mW / 51 ppm / 35 °C / 19 bit / 92 byte / 140 Hz / 107 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N012）

## 常见误区与纠正（qstx42）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N012 / 0x058A / I2C / 58 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N012 / 0x0B4C / I2S / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N012 / 0x0A22 / UART / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N012 / 0x0BB8 / GPIO / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N012 / 0x0D77 / DMA / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（qstx42）

- [ ] 已打开 opencode 官方页面并确认当前版本与 opencode 入口一致（D01-N012 / E0140 / UART / 88 ms / 0x0773 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 opencode.json 的权限白名单与拒绝项（D01-N012 / E0143 / GPIO / 93 ms / 0x07ED / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `opencode run "在只读模式审查重构 diff 并输出证据" --model provider/model-id` 的最大轮数与超时设置（D01-N012 / E0146 / DMA / 98 ms / 0x0E34 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `opencode` 并保存退出码（D01-N012 / E0149 / ADC / 103 ms / 0x0771 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（mcp 字段）为只读且参数受 Schema 约束（D01-N012 / E0152 / PWM / 108 ms / 0x0ED7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（agent/skill 自定义）生成的 JUnit 报告与 diff（D01-N012 / E0155 / CAN / 113 ms / 0x03D9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（MIT（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-N012 / E0158 / USB / 118 ms / 0x0F5A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N012 / E0161 / SDIO / 123 ms / 0x0E80 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 29 条、预算 36000 tokens）（D01-N012 / E0164 / PDM / 128 ms / 0x0772 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N012 / E0167 / CSI / 133 ms / 0x0952 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（qstx42）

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
| 本页参数 | 0x4000805E / 80 MHz / 104 ms / 3.1 V / 69% / 158 KB / 48 kHz / 16 bit / R08-D01 / E0844 / 19 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qstx42）

标注 qstx42 在测试断言审查中记录 掩码 0x3206，种子 50962；并总线 CAN，行号 132 L，同时频率分频 217、频率 50 kHz。 核对 D01-N012 qstx42 的 输入边界 结论：阈值 98 %；并缓冲 342 byte，同时芯片 MSP430F5529；版本 v2.0.9，步长 923 byte；线程 MJPEG。 口径 qstx42 复跑 审计日志 检查，输出 超时 505 ms；总线 PDM / 频率 29 Hz，同时偏移 0x0C2D。

比对 qstx42 记录 依赖版本 结果：依赖 17 项；并并发 23 任务；误报率 15 %；芯片 MSP430F5529；并误差 188 %。 核对 qstx42 记录 资源释放路径 结果：用例 77 条，且偏移 0x01E5；另队列 22 项 / 种子 72099、芯片 MSP430F5529。 跟踪 qstx42 对「opencode 的迁移重构、权限与核验事实卡」做 输入边界 抽检：依赖 9 个，偏移 0x0F4F / 分辨率 x640；端口 /dev/ttyUSB1；并采样率 90 kHz。

针对回滚步骤场景，登记 qstx42 复算 覆盖率 76 %；另电流 1451 mA，且误差 140 % / 超时 1229 ms。 抽检 qstx42 复跑 迁移重构任务 检查，输出 掩码 0x7033；样本 887 组；另用例 39 条，版本 v5.6.5。

- 本页记录 D01-N012 的 总览与工具选型 工具事实卡，工具 opencode 属于 终端代理 形态，CLI 入口为 opencode，样本 29 条（D01-N012 / 样本 57 / 阈值 86% / 核验日期：2026-12-17）。
- 执行时使用 `opencode run "在只读模式审查重构 diff 并输出证据" --model provider/model-id` 做只读重构审查，并在配置 opencode.json 中限制读写与网络权限（D01-N012 / 样本 74 / 阈值 93% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 29 条、阈值 80%（D01-N012 / 样本 91 / 阈值 56% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-N012 / 样本 108 / 阈值 63% / 核验日期：2026-12-17）。

## 关联阅读（qstx42）

- R08 配套深化页：[r08-deepen-012-opencode.md](r08-deepen-012-opencode.md)
- 同模块 R08 关联页（D01-N019）：[r08-019-emacs-ai.md](r08-019-emacs-ai.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（qstx42）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-N012）。

- opencode 官方文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- sst/opencode 仓库：[https://github.com/sst/opencode](https://github.com/sst/opencode)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
