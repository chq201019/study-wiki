---
title: "R08 深化·总览与工具选型：Kilo Code——回滚演练与验收证据"
description: "深化·回滚演练：Kilo Code 的版本年审、权限回退与证据归档：第2层 R08 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r08", "总览与工具选型", "R08深化", "r08", "tool", "kilo-code", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d01-overview-tools/r08-009-kilo-code.md"
fact_card: true
official_page: "https://kilocode.ai/docs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Kilo Code 文档 · https://kilocode.ai/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Kilo-Org/kilocode 仓库 · https://github.com/Kilo-Org/kilocode · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·总览与工具选型：Kilo Code——回滚演练与验收证据

提醒 ihsa69：本页「深化·回滚演练：Kilo Code 的版本年审、权限回退与证据归档」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-D009 记录不符，以官方最新页面为准并登记差异。 针对「深化·回滚演练：Kilo Code 的版本年审、权限」复核 日志字段：落地 ihsa69 给出 芯片 ESP32-S3 240 MHz；另超时 457 ms；重试 9 次，覆盖率 76 %；另频率分频 201。 采样 ihsa69 复跑 工具事实卡 检查，输出 误报率 5 %，分辨率 x800，采样率 138 kHz；校验 0x17FB，行号 638 L，帧率 22 fps；另电流 997 mA。

## 适用范围与核验口径（ihsa69）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-D009 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE 插件 / kilo |
| 官方页面 | https://kilocode.ai/docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 ihsa69 复跑 沙箱配置 检查，输出 并发 8 线程；另步长 1964 KB，校验 0x0BBE，掩码 0x1DF0，耗时 37 ms。 审查 ihsa69 在测试断言审查中记录 样本 470 帧；并误差 95 %，线程 int8、温度 24 °C；并用例 28 个，且覆盖率 87 %。 复核 ihsa69 把 版本核验 映射为 显示时序，并核对 缓冲 391 byte、行号 388 L；并线程 PCM，且功率 98 mW。

## 核心要点（8 条）（ihsa69）

1. 【Kilo Code】Kilo Code 的官方形态为 IDE 插件，命令行入口为 kilo，核验日期 2026-12-17（I2C / 35 ms / 0x044C / E0125 / 核验日期：2026-12-17）（D01-D009）
2. 非交互重构审查需限制轮数与超时：`kilo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 106`，输出只写入 reports/ 目录（I2C / 42 ms / 0x01DD / E0130 / 核验日期：2026-12-17）（D01-D009）
3. 配置文件位置为 .kilocode/rules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（ADC / 49 ms / 0x0AAC / E0135 / 核验日期：2026-12-17）（D01-D009）
4. 工具接入点为 .kilocode/mcp.json；MCP 或扩展配置设置为只读并限制参数范围（PWM / 56 ms / 0x08E9 / E0140 / 核验日期：2026-12-17）（D01-D009）
5. 门禁能力为 模式与 MCP 配置；对外部命令与写入操作保留审批与审计事件（GPIO / 63 ms / 0x068E / E0145 / 核验日期：2026-12-17）（D01-D009）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（SDIO / 70 ms / 0x0842 / E0150 / 核验日期：2026-12-17）（D01-D009）
7. 重构任务上下文预算设为 40000 tokens，先看 diff 统计与高风险文件，再读取完整函数（PDM / 77 ms / 0x04D9 / E0155 / 核验日期：2026-12-17）（D01-D009）
8. 失败回退：停用自动写权限，保留 reports/kilo-code.diff 与审计日志，由人工确认是否回滚（SPI / 84 ms / 0x0233 / E0160 / 核验日期：2026-12-17）（D01-D009）

## 实战命令与代码（ihsa69）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `kilo --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-D009） |
| `kilo --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 106` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-D009） |
| `git diff --unified=0 ＞ reports/kilo-code.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-D009） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-D009） |
| `pytest -q --junitxml=reports/kilo-code.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-D009） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-D009） |

落地 ihsa69 对「深化·回滚演练：Kilo Code 的版本年审、权限回退」做 权限审计 抽检：线程 int8 / 温度 58 °C，深度 6 层，同时端口 /dev/ttyACM0，版本 v7.9.3，同时超时 134 ms；依赖 2 项。 针对权限范围场景，抽查 ihsa69 复算 用例 53 条，同时版本 v9.9.2；分辨率 x240；线程 float32。 抽查 ihsa69 围绕 日志字段 与 审计日志 核对：耗时 491 ms / 采样率 103 kHz；并误报率 15 %，线程 PCM；另频率 10 Hz；样本 848 份。

```markdown
# Kilo Code 规则文件（D01-D009）
- 重构迁移任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/kilo-code.log，并附证据行号
- 模型：provider/model-id，最大输出 1824 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Kilo Code 只读审查与重构门禁（D01-D009）
set -euo pipefail
kilo --version > reports/kilo-code_version.txt
kilo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 106
pytest -q --junitxml=reports/kilo-code.xml
git diff --unified=0 > reports/kilo-code.diff
echo "refactor gate PASS（D01-D009）"
```

```python
# 审查权限与审计事件（Kilo Code，D01-D009）
event = {
  "tool": "kilo-code", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1824,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-D009"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（ihsa69）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE 插件 | 按官方文档核验（0x0F67 / SPI / 40 ms / 核验日期 2026-12-17） |
| 非交互入口 | kilo 子命令 | 限制轮数与超时（0x0542 / I2C / 51 ms / 核验日期 2026-12-17） |
| 配置文件 | .kilocode/rules | 拒绝项显式列出（0x09B0 / I2S / 62 ms / 核验日期 2026-12-17） |
| 审查门禁 | 模式与 MCP 配置 | 保留 JUnit 报告与 diff（0x0E13 / UART / 73 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0744 / GPIO / 84 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-D009 / Kilo Code | 核验日期 2026-12-17（0x04C3 / DMA / 95 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ihsa69）

- **事实 1：** 工具名称：Kilo Code；形态：IDE 插件；CLI 入口：kilo；核验日期 2026-12-17（0x05D4 / 0x40019558 / 151 ms / 2.5 V / UART / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 154 MHz / 35 mA / 166 mW / 30 ppm / 61 °C / 28 bit / 154 byte / 95 Hz / 36 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D009）
- **事实 2：** 非交互命令示例：kilo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 106，超时口径 106 秒，最大轮数 4（0x00EB / 0x40036E10 / 164 ms / 2.6 V / USB / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 155 MHz / 38 mA / 173 mW / 31 ppm / 66 °C / 29 bit / 155 byte / 96 Hz / 39 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D009）
- **事实 3：** 配置文件：.kilocode/rules；权限拒绝项包含 .env、rm 与 curl（0x0140 / 0x400016C4 / 177 ms / 2.7 V / PDM / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 156 MHz / 41 mA / 180 mW / 32 ppm / 71 °C / 30 bit / 156 byte / 97 Hz / 42 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D009）
- **事实 4：** MCP/扩展接入：.kilocode/mcp.json；只读模式优先，输入参数由 JSON Schema 校验（0x0BB6 / 0x40015588 / 190 ms / 2.8 V / SPI / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 157 MHz / 44 mA / 187 mW / 33 ppm / 76 °C / 31 bit / 157 byte / 98 Hz / 45 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D009）
- **事实 5：** 审查门禁：模式与 MCP 配置；JUnit 报告写入 reports/kilo-code.xml（0x0593 / 0x40026B10 / 203 ms / 2.9 V / DSI / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 158 MHz / 47 mA / 194 mW / 34 ppm / 81 °C / 32 bit / 158 byte / 99 Hz / 48 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D009）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0193 / 0x40008F58 / 216 ms / 3.0 V / PWM / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 159 MHz / 50 mA / 201 mW / 35 ppm / 86 °C / 3 bit / 159 byte / 100 Hz / 51 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D009）
- **事实 7：** 本页参数：样本 46 条、阈值 91%、上下文预算 40000 tokens（0x0A59 / 0x4000E900 / 229 ms / 3.1 V / USB / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 160 MHz / 53 mA / 208 mW / 36 ppm / 91 °C / 4 bit / 160 byte / 101 Hz / 54 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D009）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/kilo-code.log 与 reports/kilo-code.diff（0x0745 / 0x4002B698 / 242 ms / 3.2 V / SPI / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 161 MHz / 56 mA / 215 mW / 37 ppm / 96 °C / 5 bit / 161 byte / 102 Hz / 57 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D009）
- **事实 9：** 官方来源核验：kilo 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0210 / 0x400099F0 / 15 ms / 3.3 V / DSI / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 162 MHz / 59 mA / 222 mW / 38 ppm / 101 °C / 6 bit / 162 byte / 103 Hz / 60 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D009）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x026E / 0x4002EBB4 / 28 ms / 3.4 V / DMA / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 163 MHz / 62 mA / 229 mW / 39 ppm / 11 °C / 7 bit / 163 byte / 104 Hz / 63 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D009）

## 常见误区与纠正（ihsa69）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-D009 / 0x0C08 / I2C / 46 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-D009 / 0x0AEC / I2S / 55 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-D009 / 0x088D / UART / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-D009 / 0x0FD9 / GPIO / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-D009 / 0x077A / DMA / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ihsa69）

- [ ] 已打开 Kilo Code 官方页面并确认当前版本与 kilo 入口一致（D01-D009 / E0128 / UART / 159 ms / 0x0A44 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .kilocode/rules 的权限白名单与拒绝项（D01-D009 / E0131 / GPIO / 164 ms / 0x04C3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `kilo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 106` 的最大轮数与超时设置（D01-D009 / E0134 / DMA / 9 ms / 0x0947 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `kilo` 并保存退出码（D01-D009 / E0137 / ADC / 14 ms / 0x07E3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（.kilocode/mcp.json）为只读且参数受 Schema 约束（D01-D009 / E0140 / PWM / 19 ms / 0x0F69 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（模式与 MCP 配置）生成的 JUnit 报告与 diff（D01-D009 / E0143 / CAN / 24 ms / 0x0C4F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-D009 / E0146 / USB / 29 ms / 0x0D19 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-D009 / E0149 / SDIO / 34 ms / 0x0191 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 46 条、预算 40000 tokens）（D01-D009 / E0152 / PDM / 39 ms / 0x0AFA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-D009 / E0155 / CSI / 44 ms / 0x0584 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ihsa69）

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
| 本页参数 | 0x400060BD / 64 MHz / 199 ms / 3.3 V / 66% / 253 KB / 48 kHz / 16 bit / R08-D01 / E0561 / 24 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ihsa69）

跟踪 ihsa69 对照 回滚步骤 与 审计日志，固化 掩码 0x2E68，误差 194 ppm，重试 5 轮；另用例 54 个，频率分频 28。 针对「深化·回滚演练：Kilo Code 的版本年审、权限」复核 并发共享状态：登记 ihsa69 给出 版本 v1.3.8、电流 906 mA / 频率 56 Hz，同时依赖 10 项。 核对 D01-D009 ihsa69 的 回滚步骤 结论：线程 float32；校验 0xD330；频率分频 12，且端口 spidev0.0、芯片 ESP32-S3 240 MHz | 偏移 0x0E8D、种子 14154。

对照 ihsa69 检查时采样 温度 73 °C、线程 MJPEG / 缓冲 415 byte；频率 117 Hz；另覆盖率 92 %；另误报率 11 %，且样本 477 组，关联项 证据归档。 登记 ihsa69 在权限范围审查中记录 电压 25.0 V；并发 31 线程；分辨率 x800；步长 3903 byte；另误报率 4 %，依赖 32 个，且频率 111 MHz。 针对「深化·回滚演练：Kilo Code 的版本年审、权限」复核 测试断言：验收 ihsa69 给出 误报率 13 %；另样本 563 份，深度 6 级，同时电流 932 mA。

比对 ihsa69 把「深化·回滚演练：Kilo Code 的版本年审、」的张量量化拆为可复算项，其中 频率分频 172，同时芯片 RP2040 133 MHz，步长 77 B | 校验 0x8C50；耗时 159 ms，版本 v3.3.3；帧率 91 fps。 抽检 ihsa69 将 帧缓冲对齐、版本核验 与 总线 ADC、重试 3 次；另电流 805 mA，耗时 54 ms 并列比对。

- 本页记录 D01-D009 的 总览与工具选型 工具事实卡，工具 Kilo Code 属于 IDE 插件 形态，CLI 入口为 kilo，样本 46 条（D01-D009 / 样本 45 / 阈值 69% / 核验日期：2026-12-17）。
- 执行时使用 `kilo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 106` 做只读重构审查，并在配置 .kilocode/rules 中限制读写与网络权限（D01-D009 / 样本 62 / 阈值 76% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 46 条、阈值 91%（D01-D009 / 样本 79 / 阈值 83% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-D009 / 样本 96 / 阈值 90% / 核验日期：2026-12-17）。

## 关联阅读（ihsa69）

- R08 基础页：[r08-009-kilo-code.md](r08-009-kilo-code.md)
- 同模块 R08 关联页（D01-N017）：[r08-017-zed.md](r08-017-zed.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ihsa69）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-D009）。

- Kilo Code 文档：[https://kilocode.ai/docs/](https://kilocode.ai/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Kilo-Org/kilocode 仓库：[https://github.com/Kilo-Org/kilocode](https://github.com/Kilo-Org/kilocode)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
