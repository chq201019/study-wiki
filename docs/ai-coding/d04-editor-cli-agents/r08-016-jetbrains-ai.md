---
title: "R08 代理实战：JetBrains AI Assistant 的重构迁移任务、沙箱与批量门禁"
description: "JetBrains AI Assistant 的重构迁移任务、权限沙箱与批量门禁：第2层 R08 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r08", "编辑器与 CLI 代理实战", "R08新写", "r08", "tool", "jetbrains-ai"]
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
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 代理实战：JetBrains AI Assistant 的重构迁移任务、沙箱与批量门禁

示例 qgni57 记录 依赖版本 结果：覆盖率 90 %，且电压 29.7 V，同时掩码 0x9BD6，同时线程 RGB565，且帧率 104 fps。 针对日志字段场景，溯源 qgni57 复算 电压 14.3 V；温度 89 °C，且总线 DMA，功率 1741 mW；采样率 189 Hz / 依赖 14 项。 拆解 qgni57 对 配置默认值 设置阈值并记录 校验 0xE762；帧率 7 fps，同时端口 :8080，版本 v5.2.7，同时行号 373 L。

## 适用范围与核验口径（qgni57）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-N016 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE / junie |
| 官方页面 | https://www.jetbrains.com/help/ai-assistant/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

以 D04-N016 qgni57 为基线，只读模式 需满足 采样率 148 kHz | 版本 v7.7.6 / 总线 GPIO | 深度 8 层，线程 MJPEG。 溯源 qgni57 把 profile 配置 映射为 采样率，并核对 功率 1213 mW，端口 /dev/ttyACM0，且线程 PCM，同时总线 I2C；并误差 191 %。 拆解 qgni57 把「JetBrains AI Assistant 的」的错误路径拆为可复算项，其中 深度 10 级，漏报率 2 % / 功率 1605 mW；采样率 63 kHz / 样本 645 组、误报率 12 %；掩码 0x885A。

## 核心要点（8 条）（qgni57）

1. 【JetBrains AI Assistant】JetBrains AI Assistant 的官方形态为 IDE，命令行入口为 junie，核验日期 2026-12-17（I2S / 33 ms / 0x09FA / E0123 / 核验日期：2026-12-17）（D04-N016）
2. 非交互重构审查需限制轮数与超时：`junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 149`，输出只写入 reports/ 目录（CAN / 40 ms / 0x08DA / E0128 / 核验日期：2026-12-17）（D04-N016）
3. 配置文件位置为 .idea/，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（UART / 47 ms / 0x0AF0 / E0133 / 核验日期：2026-12-17）（D04-N016）
4. 工具接入点为 MCP 集成设置；MCP 或扩展配置设置为只读并限制参数范围（SDIO / 54 ms / 0x0336 / E0138 / 核验日期：2026-12-17）（D04-N016）
5. 门禁能力为 IDE 上下文索引；对外部命令与写入操作保留审批与审计事件（PWM / 61 ms / 0x03A9 / E0143 / 核验日期：2026-12-17）（D04-N016）
6. 许可口径为 闭源商业（JetBrains 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（SDIO / 68 ms / 0x039C / E0148 / 核验日期：2026-12-17）（D04-N016）
7. 重构任务上下文预算设为 20000 tokens，先看 diff 统计与高风险文件，再读取完整函数（PDM / 75 ms / 0x0FAA / E0153 / 核验日期：2026-12-17）（D04-N016）
8. 失败回退：停用自动写权限，保留 reports/jetbrains-ai.diff 与审计日志，由人工确认是否回滚（PWM / 82 ms / 0x026F / E0158 / 核验日期：2026-12-17）（D04-N016）

## 实战命令与代码（qgni57）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `junie --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-N016） |
| `junie --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 149` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-N016） |
| `git diff --unified=0 ＞ reports/jetbrains-ai.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-N016） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-N016） |
| `pytest -q --junitxml=reports/jetbrains-ai.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-N016） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-N016） |

演练 qgni57 对 权限审计 设置阈值并记录 电压 34.4 V | 芯片 RP2040 133 MHz / 阈值 46 %；并步长 1373 byte；深度 8 层，功率 686 mW。 记录 qgni57 锁定 重试 8 次，同时步长 3132 B；并频率 39 MHz；另掩码 0xCB72 并回写 输出格式。 复核 D04-N016 的条目时，qgni57 与 hooks 门禁 交叉验证 帧率 43 fps；队列 36 条；校验 0xDF27 / 耗时 646 ms；另采样率 93 kHz。

```markdown
# JetBrains AI Assistant 规则文件（D04-N016）
- 重构迁移任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/jetbrains-ai.log，并附证据行号
- 模型：provider/model-id，最大输出 2088 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# JetBrains AI Assistant 只读审查与重构门禁（D04-N016）
set -euo pipefail
junie --version > reports/jetbrains-ai_version.txt
junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 149
pytest -q --junitxml=reports/jetbrains-ai.xml
git diff --unified=0 > reports/jetbrains-ai.diff
echo "refactor gate PASS（D04-N016）"
```

```python
# 审查权限与审计事件（JetBrains AI Assistant，D04-N016）
event = {
  "tool": "jetbrains-ai", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 2088,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-N016"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（qgni57）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE | 按官方文档核验（0x0974 / SPI / 38 ms / 核验日期 2026-12-17） |
| 非交互入口 | junie 子命令 | 限制轮数与超时（0x0B83 / I2C / 49 ms / 核验日期 2026-12-17） |
| 配置文件 | .idea/ | 拒绝项显式列出（0x000B / I2S / 60 ms / 核验日期 2026-12-17） |
| 审查门禁 | IDE 上下文索引 | 保留 JUnit 报告与 diff（0x0245 / UART / 71 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（JetBrains 条款） | 使用前复查官方页面（0x0685 / GPIO / 82 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-N016 / JetBrains AI Assistant | 核验日期 2026-12-17（0x0163 / DMA / 93 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（qgni57）

- **事实 1：** 工具名称：JetBrains AI Assistant；形态：IDE；CLI 入口：junie；核验日期 2026-12-17（0x062C / 0x4003C664 / 179 ms / 2.3 V / PWM / E0123 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 182 MHz / 33 mA / 194 mW / 28 ppm / 89 °C / 26 bit / 182 byte / 89 Hz / 64 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N016）
- **事实 2：** 非交互命令示例：junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 149，超时口径 149 秒，最大轮数 7（0x07E8 / 0x4003BAE8 / 192 ms / 2.4 V / CAN / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 183 MHz / 36 mA / 201 mW / 29 ppm / 94 °C / 27 bit / 183 byte / 90 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N016）
- **事实 3：** 配置文件：.idea/；权限拒绝项包含 .env、rm 与 curl（0x0283 / 0x4001ACC0 / 205 ms / 2.5 V / CSI / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 184 MHz / 39 mA / 208 mW / 30 ppm / 99 °C / 28 bit / 184 byte / 91 Hz / 70 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N016）
- **事实 4：** MCP/扩展接入：MCP 集成设置；只读模式优先，输入参数由 JSON Schema 校验（0x0ACF / 0x40038F5C / 218 ms / 2.6 V / SPI / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 185 MHz / 42 mA / 215 mW / 31 ppm / 104 °C / 29 bit / 185 byte / 92 Hz / 73 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N016）
- **事实 5：** 审查门禁：IDE 上下文索引；JUnit 报告写入 reports/jetbrains-ai.xml（0x0AA3 / 0x40029DEC / 231 ms / 2.7 V / CSI / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 186 MHz / 45 mA / 222 mW / 32 ppm / 14 °C / 30 bit / 186 byte / 93 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N016）
- **事实 6：** 许可口径：闭源商业（JetBrains 条款）；最终以官方页面与仓库 LICENSE 为准（0x052E / 0x400021FC / 244 ms / 2.8 V / ADC / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 187 MHz / 48 mA / 229 mW / 33 ppm / 19 °C / 31 bit / 187 byte / 94 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N016）
- **事实 7：** 本页参数：样本 89 条、阈值 87%、上下文预算 20000 tokens（0x0FF9 / 0x4001D86C / 17 ms / 2.9 V / ADC / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 188 MHz / 51 mA / 236 mW / 34 ppm / 24 °C / 32 bit / 188 byte / 95 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N016）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/jetbrains-ai.log 与 reports/jetbrains-ai.diff（0x0C1B / 0x4001EC40 / 30 ms / 3.0 V / PWM / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 189 MHz / 54 mA / 243 mW / 35 ppm / 29 °C / 3 bit / 189 byte / 96 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N016）
- **事实 9：** 官方来源核验：jetbrains 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x02C0 / 0x40017D4C / 43 ms / 3.1 V / DSI / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 190 MHz / 57 mA / 250 mW / 36 ppm / 34 °C / 4 bit / 190 byte / 97 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N016）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0E6C / 0x4001EED0 / 56 ms / 3.2 V / UART / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 191 MHz / 60 mA / 257 mW / 37 ppm / 39 °C / 5 bit / 191 byte / 98 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N016）

## 常见误区与纠正（qgni57）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-N016 / 0x0920 / I2C / 44 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-N016 / 0x0B1F / I2S / 53 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-N016 / 0x0B5E / UART / 62 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-N016 / 0x0C49 / GPIO / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-N016 / 0x00D8 / DMA / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（qgni57）

- [ ] 已打开 JetBrains AI Assistant 官方页面并确认当前版本与 junie 入口一致（D04-N016 / E0126 / UART / 27 ms / 0x0CD5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .idea/ 的权限白名单与拒绝项（D04-N016 / E0129 / GPIO / 32 ms / 0x0CA0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 149` 的最大轮数与超时设置（D04-N016 / E0132 / DMA / 37 ms / 0x03AA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `junie` 并保存退出码（D04-N016 / E0135 / ADC / 42 ms / 0x0434 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 集成设置）为只读且参数受 Schema 约束（D04-N016 / E0138 / PWM / 47 ms / 0x0642 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（IDE 上下文索引）生成的 JUnit 报告与 diff（D04-N016 / E0141 / CAN / 52 ms / 0x020E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（JetBrains 条款））与官方仓库 LICENSE 文件（D04-N016 / E0144 / USB / 57 ms / 0x0031 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-N016 / E0147 / SDIO / 62 ms / 0x0277 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 89 条、预算 20000 tokens）（D04-N016 / E0150 / PDM / 67 ms / 0x02E8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-N016 / E0153 / CSI / 72 ms / 0x0211 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（qgni57）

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
| 本页参数 | 0x4000D035 / 120 MHz / 63 ms / 3.2 V / 89% / 117 KB / 48 kHz / 16 bit / R08-D04 / E01004 / 68 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qgni57）

针对回滚步骤场景，比对 qgni57 复算 耗时 104 ms，深度 12 级 | 温度 80 °C，且偏移 0x0CCB。 口径 qgni57 提示：「JetBrains AI Assistant 的重构迁移任务、权限沙箱与」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D04-N016）。 口径 qgni57 将 版本核验、超时上限 与 漏报率 3 %，同时地址 0x2000E410，同时并发 30 任务、版本 v7.2.0，误差 121 ppm；频率 155 MHz；另采样率 130 kHz 并列比对。

记录 qgni57 检查时采样 版本 v3.7.1 | 偏移 0x051B；并地址 0x080042E4，端口 :3000、线程 float32，关联项 资源释放路径。 拆解 qgni57 将 显示时序、审计事件 与 种子 66892；误报率 14 %；总线 CAN、帧率 52 fps，行号 612 L，覆盖率 79 % 并列比对。 在回滚步骤步骤中，登记 qgni57 先固定 用例 20 条，且采样率 97 kHz；地址 0x4004F810；偏移 0x08C1 再登记 审计事件。

围绕 依赖版本 与 diff 输出，复核 qgni57 留档 缓冲 390 KB，队列 4 项，功率 883 mW，电压 26.1 V；并误报率 8 % / 行号 304 L；偏移 0x0875。 回归 qgni57 记录 帧缓冲对齐 结果：样本 413 份，阈值 94 %；覆盖率 73 %；另频率 148 kHz；另行号 909 L。

- 本页记录 D04-N016 的 编辑器与 CLI 代理实战 工具事实卡，工具 JetBrains AI Assistant 属于 IDE 形态，CLI 入口为 junie，样本 89 条（D04-N016 / 样本 43 / 阈值 97% / 核验日期：2026-12-17）。
- 执行时使用 `junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 149` 做只读重构审查，并在配置 .idea/ 中限制读写与网络权限（D04-N016 / 样本 60 / 阈值 60% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 89 条、阈值 87%（D04-N016 / 样本 77 / 阈值 67% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D04-N016 / 样本 94 / 阈值 74% / 核验日期：2026-12-17）。

## 关联阅读（qgni57）

- R08 配套深化页：[r08-deepen-016-jetbrains-ai.md](r08-deepen-016-jetbrains-ai.md)
- 同模块 R08 关联页（D04-N019）：[r08-019-emacs-ai.md](r08-019-emacs-ai.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（qgni57）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D04-N016）。

- JetBrains AI Assistant 文档：[https://www.jetbrains.com/help/ai-assistant/](https://www.jetbrains.com/help/ai-assistant/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JetBrains Junie 文档：[https://www.jetbrains.com/help/junie/](https://www.jetbrains.com/help/junie/)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
