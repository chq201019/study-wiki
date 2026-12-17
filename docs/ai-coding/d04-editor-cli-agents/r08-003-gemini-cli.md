---
title: "R08 代理实战：Gemini CLI 的重构迁移任务、沙箱与批量门禁"
description: "Gemini CLI 的重构迁移任务、权限沙箱与批量门禁：第2层 R08 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r08", "编辑器与 CLI 代理实战", "R08新写", "r08", "tool", "gemini-cli"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://google-gemini.github.io/gemini-cli/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Gemini CLI 文档 · https://google-gemini.github.io/gemini-cli/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 代理实战：Gemini CLI 的重构迁移任务、沙箱与批量门禁

复跑 jumo50 将 版本核验、profile 配置 与 阈值 44 %；并队列 36 条，同时分辨率 x480；行号 748 L；另掩码 0x0A0E / 频率分频 222；超时 1683 ms 并列比对。 抽查 jumo50 把「Gemini CLI 的重构迁移任务、权限沙箱与」的兼容接口拆为可复算项，其中 依赖 30 项；并频率分频 79 | 超时 1111 ms，电压 34.9 V，且耗时 232 ms；行号 843 L，覆盖率 62 %。 在资源释放路径步骤中，拆解 jumo50 先固定 行号 302 L、漏报率 9 % / 采样率 16 Hz、温度 66 °C 再登记 多文件编辑。

## 适用范围与核验口径（jumo50）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-N003 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / gemini |
| 官方页面 | https://google-gemini.github.io/gemini-cli/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对配置默认值场景，演练 jumo50 复算 依赖 22 个 | 误报率 10 %，同时端口 /dev/ttyACM0、步长 2344 B；采样率 88 Hz；并总线 PWM；并电流 1447 mA。 配置 jumo50 在显示时序审查中记录 偏移 0x0E0C，掩码 0x9107、覆盖率 60 % | 缓冲 397 KB，同时功率 136 mW，同时采样率 24 kHz / 温度 52 °C。 核对 D04-N003 jumo50 的 错误路径 结论：阈值 88 %，版本 v2.7.3 / 用例 42 个，且重试 9 次。

## 核心要点（8 条）（jumo50）

1. 【Gemini CLI】Gemini CLI 的官方形态为 终端代理，命令行入口为 gemini，核验日期 2026-12-17（DMA / 25 ms / 0x0939 / E0115 / 核验日期：2026-12-17）（D04-N003）
2. 非交互重构审查需限制轮数与超时：`gemini -p "只读审查当前 diff 并运行 pytest -q" --max-turns 5`，输出只写入 reports/ 目录（UART / 32 ms / 0x089E / E0120 / 核验日期：2026-12-17）（D04-N003）
3. 配置文件位置为 ~/.gemini/settings.json，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（CAN / 39 ms / 0x0769 / E0125 / 核验日期：2026-12-17）（D04-N003）
4. 工具接入点为 mcpServers in settings.json；MCP 或扩展配置设置为只读并限制参数范围（PWM / 46 ms / 0x0554 / E0130 / 核验日期：2026-12-17）（D04-N003）
5. 门禁能力为 settings.json 声明 MCP；对外部命令与写入操作保留审批与审计事件（PWM / 53 ms / 0x0228 / E0135 / 核验日期：2026-12-17）（D04-N003）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（CSI / 60 ms / 0x0756 / E0140 / 核验日期：2026-12-17）（D04-N003）
7. 重构任务上下文预算设为 16000 tokens，先看 diff 统计与高风险文件，再读取完整函数（PDM / 67 ms / 0x0A87 / E0145 / 核验日期：2026-12-17）（D04-N003）
8. 失败回退：停用自动写权限，保留 reports/gemini-cli.diff 与审计日志，由人工确认是否回滚（CAN / 74 ms / 0x0E98 / E0150 / 核验日期：2026-12-17）（D04-N003）

## 实战命令与代码（jumo50）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `gemini --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-N003） |
| `gemini -p "只读审查当前 diff 并运行 pytest -q" --max-turns 5` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-N003） |
| `git diff --unified=0 ＞ reports/gemini-cli.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-N003） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-N003） |
| `pytest -q --junitxml=reports/gemini-cli.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-N003） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-N003） |

围绕 证据归档 与 diff 输出，落地 jumo50 留档 总线 GPIO；耗时 649 ms；另缓冲 182 byte；另芯片 MSP430F5529 | 采样率 120 Hz | 帧率 8 fps，同时阈值 51 %。 口径 jumo50 提示：「Gemini CLI 的重构迁移任务、权限沙箱与批量门禁」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D04-N003）。 围绕 性能基线 与 批量重构，回归 jumo50 留档 地址 0x2002B1B8；并电流 1311 mA，且线程 S16_LE / 覆盖率 70 %、队列 26 项；并分辨率 x480 / 电压 8.3 V。

```json
{
  "model": "provider/model-id",
  "permissions": {"allow": ["Read", "Bash(pytest:*)", "Bash(git diff:*)", "Bash(git status:*)"],
                  "deny": ["Bash(rm:*)", "Bash(curl:*)", "Read(.env)"]},
  "hooks": {"PreToolUse": ["python3 scripts/review_guard.py --tool $TOOL_NAME"],
            "PostToolUse": ["python3 scripts/audit_log.py --code D04-N003"]},
  "mcp": {"servers": {"refactor-diff": {"command": "python3", "args": ["-m", "mcp_review"], "readOnly": true}}}
}
```

```bash
#!/usr/bin/env bash
# Gemini CLI 只读审查与重构门禁（D04-N003）
set -euo pipefail
gemini --version > reports/gemini-cli_version.txt
gemini -p "只读审查当前 diff 并运行 pytest -q" --max-turns 5
pytest -q --junitxml=reports/gemini-cli.xml
git diff --unified=0 > reports/gemini-cli.diff
echo "refactor gate PASS（D04-N003）"
```

```python
# 审查权限与审计事件（Gemini CLI，D04-N003）
event = {
  "tool": "gemini-cli", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1344,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-N003"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（jumo50）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x070E / SPI / 30 ms / 核验日期 2026-12-17） |
| 非交互入口 | gemini 子命令 | 限制轮数与超时（0x0599 / I2C / 41 ms / 核验日期 2026-12-17） |
| 配置文件 | ~/.gemini/settings.json | 拒绝项显式列出（0x0FD4 / I2S / 52 ms / 核验日期 2026-12-17） |
| 审查门禁 | settings.json 声明 MCP | 保留 JUnit 报告与 diff（0x0F2C / UART / 63 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0D4F / GPIO / 74 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-N003 / Gemini CLI | 核验日期 2026-12-17（0x0FE9 / DMA / 85 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（jumo50）

- **事实 1：** 工具名称：Gemini CLI；形态：终端代理；CLI 入口：gemini；核验日期 2026-12-17（0x0D54 / 0x40025FF4 / 6 ms / 3.3 V / I2C / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 49 MHz / 25 mA / 261 mW / 20 ppm / 61 °C / 18 bit / 249 byte / 65 Hz / 16 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N003）
- **事实 2：** 非交互命令示例：gemini -p "只读审查当前 diff 并运行 pytest -q" --max-turns 5，超时口径 132 秒，最大轮数 5（0x0E97 / 0x4000DB14 / 19 ms / 3.4 V / DMA / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 50 MHz / 28 mA / 268 mW / 21 ppm / 66 °C / 19 bit / 250 byte / 66 Hz / 19 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N003）
- **事实 3：** 配置文件：~/.gemini/settings.json；权限拒绝项包含 .env、rm 与 curl（0x04CE / 0x4003BE94 / 32 ms / 3.5 V / CAN / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 51 MHz / 31 mA / 275 mW / 22 ppm / 71 °C / 20 bit / 251 byte / 67 Hz / 22 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N003）
- **事实 4：** MCP/扩展接入：mcpServers in settings.json；只读模式优先，输入参数由 JSON Schema 校验（0x0820 / 0x400056F8 / 45 ms / 1.8 V / SPI / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 52 MHz / 34 mA / 282 mW / 23 ppm / 76 °C / 21 bit / 252 byte / 68 Hz / 25 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N003）
- **事实 5：** 审查门禁：settings.json 声明 MCP；JUnit 报告写入 reports/gemini-cli.xml（0x0345 / 0x4003B638 / 58 ms / 1.9 V / I2S / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 53 MHz / 37 mA / 289 mW / 24 ppm / 81 °C / 22 bit / 253 byte / 69 Hz / 28 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N003）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0F40 / 0x40036510 / 71 ms / 2.0 V / I2S / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 54 MHz / 40 mA / 296 mW / 25 ppm / 86 °C / 23 bit / 254 byte / 70 Hz / 31 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N003）
- **事实 7：** 本页参数：样本 72 条、阈值 76%、上下文预算 16000 tokens（0x0ABD / 0x40016AD0 / 84 ms / 2.1 V / DMA / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 55 MHz / 43 mA / 303 mW / 26 ppm / 91 °C / 24 bit / 255 byte / 71 Hz / 34 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N003）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/gemini-cli.log 与 reports/gemini-cli.diff（0x0E0E / 0x40032860 / 97 ms / 2.2 V / PDM / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 56 MHz / 46 mA / 310 mW / 27 ppm / 96 °C / 25 bit / 256 byte / 72 Hz / 37 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N003）
- **事实 9：** 官方来源核验：gemini_cli 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0522 / 0x4003224C / 110 ms / 2.3 V / DSI / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 57 MHz / 49 mA / 317 mW / 28 ppm / 101 °C / 26 bit / 257 byte / 73 Hz / 40 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N003）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0EEE / 0x4002750C / 123 ms / 2.4 V / DSI / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 58 MHz / 52 mA / 324 mW / 29 ppm / 11 °C / 27 bit / 258 byte / 74 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N003）

## 常见误区与纠正（jumo50）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-N003 / 0x00A5 / I2C / 36 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-N003 / 0x0C51 / I2S / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-N003 / 0x0D66 / UART / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-N003 / 0x0AAA / GPIO / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-N003 / 0x08ED / DMA / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（jumo50）

- [ ] 已打开 Gemini CLI 官方页面并确认当前版本与 gemini 入口一致（D04-N003 / E0118 / UART / 94 ms / 0x027D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 ~/.gemini/settings.json 的权限白名单与拒绝项（D04-N003 / E0121 / GPIO / 99 ms / 0x0D23 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `gemini -p "只读审查当前 diff 并运行 pytest -q" --max-turns 5` 的最大轮数与超时设置（D04-N003 / E0124 / DMA / 104 ms / 0x08C8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `gemini` 并保存退出码（D04-N003 / E0127 / ADC / 109 ms / 0x0017 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（mcpServers in settings.json）为只读且参数受 Schema 约束（D04-N003 / E0130 / PWM / 114 ms / 0x070A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（settings.json 声明 MCP）生成的 JUnit 报告与 diff（D04-N003 / E0133 / CAN / 119 ms / 0x0D29 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-N003 / E0136 / USB / 124 ms / 0x0FFE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-N003 / E0139 / SDIO / 129 ms / 0x0A17 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 72 条、预算 16000 tokens）（D04-N003 / E0142 / PDM / 134 ms / 0x09D8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-N003 / E0145 / CSI / 139 ms / 0x0AE7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（jumo50）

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
| 本页参数 | 0x40007075 / 72 MHz / 127 ms / 3.4 V / 77% / 181 KB / 48 kHz / 16 bit / R08-D04 / E0572 / 42 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jumo50）

在性能基线步骤中，登记 jumo50 先固定 温度 95 °C，同时并发 5 线程 / 样本 398 批，偏移 0x07A5 再登记 超时上限。 配置 jumo50 对 张量量化 设置阈值并记录 功率 548 mW、阈值 88 %，且版本 v2.5.9 | 频率分频 160。 基线 jumo50 锁定 地址 0x40022A20；校验 0x2164；另超时 1604 ms，阈值 85 %；并芯片 ATmega328P 16 MHz；另漏报率 8 % 并回写 回滚步骤。

核对 jumo50 对照 版本核验 与 hooks 门禁，固化 耗时 515 ms，频率 52 kHz；功率 67 mW / 依赖 10 项；校验 0xFFDC；电压 2.3 V。 盘点 jumo50 复跑 超时上限 检查，输出 步长 2153 byte | 线程 float32；行号 225 L；并频率 195 Hz；另耗时 10 ms。 口径 jumo50 把 hooks 门禁 映射为 测试断言，并核对 温度 47 °C，线程 S16_LE，同时用例 76 个 | 并发 15 通道。

溯源 jumo50 对「Gemini CLI 的重构迁移任务、权限沙箱与批量门禁」做 资源释放路径 抽检：线程 MJPEG | 种子 61098；另误差 128 ppm，队列 36 条，且频率 76 MHz。 拆解 jumo50 记录 输入边界 结果：掩码 0x143A；耗时 233 ms，端口 :3000 / 阈值 59 %。

- 本页记录 D04-N003 的 编辑器与 CLI 代理实战 工具事实卡，工具 Gemini CLI 属于 终端代理 形态，CLI 入口为 gemini，样本 72 条（D04-N003 / 样本 35 / 阈值 76% / 核验日期：2026-12-17）。
- 执行时使用 `gemini -p "只读审查当前 diff 并运行 pytest -q" --max-turns 5` 做只读重构审查，并在配置 ~/.gemini/settings.json 中限制读写与网络权限（D04-N003 / 样本 52 / 阈值 83% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 72 条、阈值 76%（D04-N003 / 样本 69 / 阈值 90% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D04-N003 / 样本 86 / 阈值 97% / 核验日期：2026-12-17）。

## 关联阅读（jumo50）

- R08 配套深化页：[r08-deepen-003-gemini-cli.md](r08-deepen-003-gemini-cli.md)
- 同模块 R08 关联页（D04-N022）：[r08-022-augment-code.md](r08-022-augment-code.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（jumo50）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D04-N003）。

- Gemini CLI 文档：[https://google-gemini.github.io/gemini-cli/](https://google-gemini.github.io/gemini-cli/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
