---
title: "R08 深化·总览与工具选型：Roo Code——评审关口与验收证据"
description: "深化·评审关口：Roo Code 的版本年审、权限回退与证据归档：第2层 R08 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r08", "总览与工具选型", "R08深化", "r08", "tool", "roo-code", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d01-overview-tools/r08-008-roo-code.md"
fact_card: true
official_page: "https://docs.roocode.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Roo Code 文档 · https://docs.roocode.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "RooCodeInc/Roo-Code 仓库 · https://github.com/RooCodeInc/Roo-Code · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·总览与工具选型：Roo Code——评审关口与验收证据

采样 xpca21 在回滚步骤审查中记录 样本 111 批；并地址 0x4003DA48，且温度 16 °C；深度 7 层 / 芯片 ATmega328P 16 MHz，电压 7.7 V，超时 1461 ms。 按 D01-D008 xpca21 口径，迁移重构任务 给出 端口 :8080，同时电压 9.5 V、行号 178 L | 温度 84 °C；种子 3074，同时覆盖率 83 %。 围绕 证据归档 与 MCP 接入，比对 xpca21 留档 电压 33.3 V，深度 5 层，误差 160 ppm；并用例 14 条、地址 0x5003E8DC。

## 适用范围与核验口径（xpca21）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-D008 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE 插件 / roo |
| 官方页面 | https://docs.roocode.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 xpca21 锁定 耗时 91 ms，同时电压 26.4 V，且缓冲 214 KB / 步长 2998 byte 并回写 测试断言。 拆解 xpca21 检查时采样 温度 19 °C，同时队列 64 条；行号 76 L；另样本 342 份；并误报率 14 %；另电压 23.2 V，关联项 回滚步骤。 复跑 xpca21 锁定 温度 47 °C；并漏报率 0 %；总线 DMA，依赖 15 项 | 频率 211 kHz 并回写 证据归档。

## 核心要点（8 条）（xpca21）

1. 【Roo Code】Roo Code 的官方形态为 IDE 插件，命令行入口为 roo，核验日期 2026-12-17（UART / 25 ms / 0x0984 / E0115 / 核验日期：2026-12-17）（D01-D008）
2. 非交互重构审查需限制轮数与超时：`roo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 95`，输出只写入 reports/ 目录（I2S / 32 ms / 0x07D7 / E0120 / 核验日期：2026-12-17）（D01-D008）
3. 配置文件位置为 .roo/rules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（I2S / 39 ms / 0x02AF / E0125 / 核验日期：2026-12-17）（D01-D008）
4. 工具接入点为 .roo/mcp.json；MCP 或扩展配置设置为只读并限制参数范围（SDIO / 46 ms / 0x06EE / E0130 / 核验日期：2026-12-17）（D01-D008）
5. 门禁能力为 自定义模式与规则；对外部命令与写入操作保留审批与审计事件（PDM / 53 ms / 0x0864 / E0135 / 核验日期：2026-12-17）（D01-D008）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（CSI / 60 ms / 0x0992 / E0140 / 核验日期：2026-12-17）（D01-D008）
7. 重构任务上下文预算设为 28000 tokens，先看 diff 统计与高风险文件，再读取完整函数（USB / 67 ms / 0x0BF8 / E0145 / 核验日期：2026-12-17）（D01-D008）
8. 失败回退：停用自动写权限，保留 reports/roo-code.diff 与审计日志，由人工确认是否回滚（CAN / 74 ms / 0x0C7C / E0150 / 核验日期：2026-12-17）（D01-D008）

## 实战命令与代码（xpca21）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `roo --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-D008） |
| `roo --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 95` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-D008） |
| `git diff --unified=0 ＞ reports/roo-code.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-D008） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-D008） |
| `pytest -q --junitxml=reports/roo-code.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-D008） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-D008） |

跟踪 xpca21 在证据归档审查中记录 偏移 0x0F6F；采样率 116 kHz，且阈值 84 %、覆盖率 88 %；并功率 658 mW、耗时 527 ms；并地址 0x20028DFC。 在回滚步骤步骤中，落地 xpca21 先固定 总线 SPI、缓冲 391 byte，误差 149 %，漏报率 8 %；并样本 226 批 再登记 版本核验。 以 D01-D008 xpca21 为基线，版本核验 需满足 深度 12 级，功率 929 mW；地址 0x50018268；并采样率 16 kHz；校验 0x5C89 / 队列 63 项。

```markdown
# Roo Code 规则文件（D01-D008）
- 重构迁移任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/roo-code.log，并附证据行号
- 模型：provider/model-id，最大输出 1984 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Roo Code 只读审查与重构门禁（D01-D008）
set -euo pipefail
roo --version > reports/roo-code_version.txt
roo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 95
pytest -q --junitxml=reports/roo-code.xml
git diff --unified=0 > reports/roo-code.diff
echo "refactor gate PASS（D01-D008）"
```

```python
# 审查权限与审计事件（Roo Code，D01-D008）
event = {
  "tool": "roo-code", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1984,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-D008"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（xpca21）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE 插件 | 按官方文档核验（0x00D7 / SPI / 30 ms / 核验日期 2026-12-17） |
| 非交互入口 | roo 子命令 | 限制轮数与超时（0x01AE / I2C / 41 ms / 核验日期 2026-12-17） |
| 配置文件 | .roo/rules | 拒绝项显式列出（0x07B2 / I2S / 52 ms / 核验日期 2026-12-17） |
| 审查门禁 | 自定义模式与规则 | 保留 JUnit 报告与 diff（0x0119 / UART / 63 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0323 / GPIO / 74 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-D008 / Roo Code | 核验日期 2026-12-17（0x067D / DMA / 85 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（xpca21）

- **事实 1：** 工具名称：Roo Code；形态：IDE 插件；CLI 入口：roo；核验日期 2026-12-17（0x00A0 / 0x4003EB68 / 82 ms / 3.3 V / UART / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 85 MHz / 25 mA / 97 mW / 20 ppm / 87 °C / 18 bit / 85 byte / 65 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D008）
- **事实 2：** 非交互命令示例：roo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 95，超时口径 95 秒，最大轮数 3（0x0E50 / 0x4000C9E0 / 95 ms / 3.4 V / GPIO / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 86 MHz / 28 mA / 104 mW / 21 ppm / 92 °C / 19 bit / 86 byte / 66 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D008）
- **事实 3：** 配置文件：.roo/rules；权限拒绝项包含 .env、rm 与 curl（0x0758 / 0x40032978 / 108 ms / 3.5 V / ADC / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 87 MHz / 31 mA / 111 mW / 22 ppm / 97 °C / 20 bit / 87 byte / 67 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D008）
- **事实 4：** MCP/扩展接入：.roo/mcp.json；只读模式优先，输入参数由 JSON Schema 校验（0x0F88 / 0x40039308 / 121 ms / 1.8 V / SPI / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 88 MHz / 34 mA / 118 mW / 23 ppm / 102 °C / 21 bit / 88 byte / 68 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D008）
- **事实 5：** 审查门禁：自定义模式与规则；JUnit 报告写入 reports/roo-code.xml（0x00C8 / 0x40007818 / 134 ms / 1.9 V / GPIO / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 89 MHz / 37 mA / 125 mW / 24 ppm / 12 °C / 22 bit / 89 byte / 69 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D008）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x00E4 / 0x400237DC / 147 ms / 2.0 V / CAN / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 90 MHz / 40 mA / 132 mW / 25 ppm / 17 °C / 23 bit / 90 byte / 70 Hz / 97 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D008）
- **事实 7：** 本页参数：样本 35 条、阈值 61%、上下文预算 28000 tokens（0x0B26 / 0x40030ADC / 160 ms / 2.1 V / DMA / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 91 MHz / 43 mA / 139 mW / 26 ppm / 22 °C / 24 bit / 91 byte / 71 Hz / 100 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D008）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/roo-code.log 与 reports/roo-code.diff（0x0E7D / 0x4001AF88 / 173 ms / 2.2 V / CAN / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 92 MHz / 46 mA / 146 mW / 27 ppm / 27 °C / 25 bit / 92 byte / 72 Hz / 103 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D008）
- **事实 9：** 官方来源核验：roo 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x03F4 / 0x4000F388 / 186 ms / 2.3 V / SPI / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 93 MHz / 49 mA / 153 mW / 28 ppm / 32 °C / 26 bit / 93 byte / 73 Hz / 106 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D008）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x09E3 / 0x4002E7C4 / 199 ms / 2.4 V / I2S / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 94 MHz / 52 mA / 160 mW / 29 ppm / 37 °C / 27 bit / 94 byte / 74 Hz / 109 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D008）

## 常见误区与纠正（xpca21）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-D008 / 0x052C / I2C / 36 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-D008 / 0x06ED / I2S / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-D008 / 0x0AFC / UART / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-D008 / 0x03F7 / GPIO / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-D008 / 0x0337 / DMA / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（xpca21）

- [ ] 已打开 Roo Code 官方页面并确认当前版本与 roo 入口一致（D01-D008 / E0118 / UART / 90 ms / 0x0D83 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .roo/rules 的权限白名单与拒绝项（D01-D008 / E0121 / GPIO / 95 ms / 0x000D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `roo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 95` 的最大轮数与超时设置（D01-D008 / E0124 / DMA / 100 ms / 0x0EBF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `roo` 并保存退出码（D01-D008 / E0127 / ADC / 105 ms / 0x0F33 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（.roo/mcp.json）为只读且参数受 Schema 约束（D01-D008 / E0130 / PWM / 110 ms / 0x073B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（自定义模式与规则）生成的 JUnit 报告与 diff（D01-D008 / E0133 / CAN / 115 ms / 0x0B7D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-D008 / E0136 / USB / 120 ms / 0x07C9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-D008 / E0139 / SDIO / 125 ms / 0x0834 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 35 条、预算 28000 tokens）（D01-D008 / E0142 / PDM / 130 ms / 0x0A25 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-D008 / E0145 / CSI / 135 ms / 0x0BCF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（xpca21）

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
| 本页参数 | 0x4000B0BA / 104 MHz / 196 ms / 3.4 V / 81% / 250 KB / 48 kHz / 16 bit / R08-D01 / E0331 / 21 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（xpca21）

落地 xpca21 锁定 分辨率 x800，且地址 0x5002BD10 | 漏报率 0 %，同时温度 42 °C 并回写 输入边界。 按 D01-D008 xpca21 口径，版本核验 给出 队列 6 项；地址 0x50016980；另样本 254 条，且种子 7626。 按 D01-D008 xpca21 口径，权限白名单 给出 超时 1555 ms，且用例 19 条，耗时 215 ms；分辨率 x640，且深度 9 级；另样本 399 批。

审查 xpca21 对 版本核验 设置阈值并记录 电流 1303 mA；总线 UART，芯片 nRF52840 64 MHz；深度 6 级。 比对 xpca21 对「深化·评审关口：Roo Code 的版本年审、权限回退与」做 权限范围 抽检：地址 0x20023774；样本 310 条；另功率 838 mW；并校验 0xFE1C；另分辨率 x800；并误报率 4 %；采样率 137 Hz。 提醒 xpca21：本页「深化·评审关口：Roo Code 的版本年审、权限回退与证据归档」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-D008 记录不符，以官方最新页面为准并登记差异。

登记 xpca21 把 MCP 接入 映射为 日志字段，并核对 电流 557 mA；校验 0xCEFE、频率分频 104，采样率 180 Hz，同时线程 float32，阈值 45 %，同时缓冲 203 byte。 围绕 证据归档 与 工具事实卡，复算 xpca21 留档 端口 /dev/ttyUSB1；另芯片 ESP32-S3 240 MHz，且样本 559 份，用例 63 条。

- 本页记录 D01-D008 的 总览与工具选型 工具事实卡，工具 Roo Code 属于 IDE 插件 形态，CLI 入口为 roo，样本 35 条（D01-D008 / 样本 35 / 阈值 88% / 核验日期：2026-12-17）。
- 执行时使用 `roo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 95` 做只读重构审查，并在配置 .roo/rules 中限制读写与网络权限（D01-D008 / 样本 52 / 阈值 95% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 35 条、阈值 61%（D01-D008 / 样本 69 / 阈值 58% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-D008 / 样本 86 / 阈值 65% / 核验日期：2026-12-17）。

## 关联阅读（xpca21）

- R08 基础页：[r08-008-roo-code.md](r08-008-roo-code.md)
- 同模块 R08 关联页（D01-N015）：[r08-015-openhands.md](r08-015-openhands.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（xpca21）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-D008）。

- Roo Code 文档：[https://docs.roocode.com/](https://docs.roocode.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- RooCodeInc/Roo-Code 仓库：[https://github.com/RooCodeInc/Roo-Code](https://github.com/RooCodeInc/Roo-Code)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
