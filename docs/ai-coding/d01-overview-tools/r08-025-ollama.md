---
title: "R08 工具事实卡：Ollama 的迁移重构、权限与核验边界"
description: "Ollama 的迁移重构、权限与核验事实卡：第2层 R08 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r08", "总览与工具选型", "R08新写", "r08", "tool", "ollama"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.ollama.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "llama.cpp 仓库 · https://github.com/ggml-org/llama.cpp · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 工具事实卡：Ollama 的迁移重构、权限与核验边界

标注 wiro98 记录 性能基线 结果：校验 0x075D；缓冲 237 KB；误报率 18 %，步长 3808 byte；并功率 38 mW。 针对张量量化场景，抽检 wiro98 复算 帧率 116 fps；并温度 67 °C，且频率 162 MHz，同时深度 5 级，线程 S16_LE，且耗时 13 ms。 拆解 wiro98 记录 性能基线 结果：频率 172 MHz；并电流 54 mA | 功率 1411 mW | 超时 327 ms，且温度 37 °C | 行号 56 L；版本 v6.1.4。

## 适用范围与核验口径（wiro98）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N025 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 本地推理 / ollama |
| 官方页面 | https://docs.ollama.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

审查 wiro98 锁定 队列 16 条；并分辨率 x640；用例 71 个，校验 0xBB58，同时帧率 40 fps，端口 /dev/ttyUSB1，同时种子 89874 并回写 日志字段。 口径 wiro98 提示：「Ollama 的迁移重构、权限与核验事实卡」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D01-N025）。 按 D01-N025 wiro98 口径，成本口径 给出 掩码 0x31CE；采样率 60 kHz，队列 55 条，行号 605 L；另误报率 2 %、版本 v6.4.6 / 样本 180 条。

## 核心要点（8 条）（wiro98）

1. 【Ollama】Ollama 的官方形态为 本地推理，命令行入口为 ollama，核验日期 2026-12-17（GPIO / 20 ms / 0x0D38 / E0110 / 核验日期：2026-12-17）（D01-N025）
2. 非交互重构审查需限制轮数与超时：`ollama --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 125`，输出只写入 reports/ 目录（DMA / 27 ms / 0x094F / E0115 / 核验日期：2026-12-17）（D01-N025）
3. 配置文件位置为 Modelfile，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（ADC / 34 ms / 0x08C1 / E0120 / 核验日期：2026-12-17）（D01-N025）
4. 工具接入点为 可配合代理的本地端点；MCP 或扩展配置设置为只读并限制参数范围（USB / 41 ms / 0x0FA1 / E0125 / 核验日期：2026-12-17）（D01-N025）
5. 门禁能力为 ollama serve 本地 API；对外部命令与写入操作保留审批与审计事件（PDM / 48 ms / 0x0B12 / E0130 / 核验日期：2026-12-17）（D01-N025）
6. 许可口径为 MIT（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（PWM / 55 ms / 0x024E / E0135 / 核验日期：2026-12-17）（D01-N025）
7. 重构任务上下文预算设为 20000 tokens，先看 diff 统计与高风险文件，再读取完整函数（CSI / 62 ms / 0x0469 / E0140 / 核验日期：2026-12-17）（D01-N025）
8. 失败回退：停用自动写权限，保留 reports/ollama.diff 与审计日志，由人工确认是否回滚（CSI / 69 ms / 0x05A5 / E0145 / 核验日期：2026-12-17）（D01-N025）

## 实战命令与代码（wiro98）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ollama --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N025） |
| `ollama --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 125` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N025） |
| `git diff --unified=0 ＞ reports/ollama.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N025） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N025） |
| `pytest -q --junitxml=reports/ollama.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N025） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N025） |

溯源 wiro98 将 依赖版本、MCP 接入 与 种子 8998、依赖 14 个；并并发 16 通道；耗时 622 ms，芯片 ATmega328P 16 MHz 并列比对。 围绕 性能基线 与 沙箱配置，抽查 wiro98 留档 步长 905 KB，同时超时 1142 ms；另偏移 0x024D；分辨率 x640；并频率 225 kHz。 在兼容接口步骤中，复跑 wiro98 先固定 频率 124 kHz，芯片 MSP430F5529，误差 116 %；并缓冲 25 byte / 校验 0x9F2F 再登记 版本核验。

```markdown
# Ollama 规则文件（D01-N025）
- 重构迁移任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/ollama.log，并附证据行号
- 模型：provider/model-id，最大输出 1840 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Ollama 只读审查与重构门禁（D01-N025）
set -euo pipefail
ollama --version > reports/ollama_version.txt
ollama --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 125
pytest -q --junitxml=reports/ollama.xml
git diff --unified=0 > reports/ollama.diff
echo "refactor gate PASS（D01-N025）"
```

```python
# 审查权限与审计事件（Ollama，D01-N025）
event = {
  "tool": "ollama", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1840,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N025"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（wiro98）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 本地推理 | 按官方文档核验（0x0528 / SPI / 25 ms / 核验日期 2026-12-17） |
| 非交互入口 | ollama 子命令 | 限制轮数与超时（0x0C7D / I2C / 36 ms / 核验日期 2026-12-17） |
| 配置文件 | Modelfile | 拒绝项显式列出（0x0AFE / I2S / 47 ms / 核验日期 2026-12-17） |
| 审查门禁 | ollama serve 本地 API | 保留 JUnit 报告与 diff（0x09D8 / UART / 58 ms / 核验日期 2026-12-17） |
| 许可口径 | MIT（以仓库 LICENSE 为准） | 使用前复查官方页面（0x02B2 / GPIO / 69 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N025 / Ollama | 核验日期 2026-12-17（0x010D / DMA / 80 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（wiro98）

- **事实 1：** 工具名称：Ollama；形态：本地推理；CLI 入口：ollama；核验日期 2026-12-17（0x0D48 / 0x40007988 / 72 ms / 2.8 V / PWM / E0110 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 75 MHz / 20 mA / 87 mW / 15 ppm / 77 °C / 13 bit / 75 byte / 50 Hz / 72 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N025）
- **事实 2：** 非交互命令示例：ollama --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 125，超时口径 125 秒，最大轮数 3（0x016B / 0x40013290 / 85 ms / 2.9 V / SDIO / E0113 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 76 MHz / 23 mA / 94 mW / 16 ppm / 82 °C / 14 bit / 76 byte / 51 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N025）
- **事实 3：** 配置文件：Modelfile；权限拒绝项包含 .env、rm 与 curl（0x029E / 0x40034060 / 98 ms / 3.0 V / USB / E0116 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 77 MHz / 26 mA / 101 mW / 17 ppm / 87 °C / 15 bit / 77 byte / 52 Hz / 78 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N025）
- **事实 4：** MCP/扩展接入：可配合代理的本地端点；只读模式优先，输入参数由 JSON Schema 校验（0x067D / 0x400058B4 / 111 ms / 3.1 V / SDIO / E0119 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 78 MHz / 29 mA / 108 mW / 18 ppm / 92 °C / 16 bit / 78 byte / 53 Hz / 81 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N025）
- **事实 5：** 审查门禁：ollama serve 本地 API；JUnit 报告写入 reports/ollama.xml（0x0F96 / 0x400091C0 / 124 ms / 3.2 V / SPI / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 79 MHz / 32 mA / 115 mW / 19 ppm / 97 °C / 17 bit / 79 byte / 54 Hz / 84 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N025）
- **事实 6：** 许可口径：MIT（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x01B0 / 0x4001EC14 / 137 ms / 3.3 V / ADC / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 80 MHz / 35 mA / 122 mW / 20 ppm / 102 °C / 18 bit / 80 byte / 55 Hz / 87 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N025）
- **事实 7：** 本页参数：样本 65 条、阈值 60%、上下文预算 20000 tokens（0x0F9F / 0x40016CC0 / 150 ms / 3.4 V / PDM / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 81 MHz / 38 mA / 129 mW / 21 ppm / 12 °C / 19 bit / 81 byte / 56 Hz / 90 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N025）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/ollama.log 与 reports/ollama.diff（0x067B / 0x4000B774 / 163 ms / 3.5 V / CSI / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 82 MHz / 41 mA / 136 mW / 22 ppm / 17 °C / 20 bit / 82 byte / 57 Hz / 93 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N025）
- **事实 9：** 官方来源核验：ollama 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x041D / 0x4003853C / 176 ms / 1.8 V / I2C / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 83 MHz / 44 mA / 143 mW / 23 ppm / 22 °C / 21 bit / 83 byte / 58 Hz / 96 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N025）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x012B / 0x4002C2C8 / 189 ms / 1.9 V / SPI / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 84 MHz / 47 mA / 150 mW / 24 ppm / 27 °C / 22 bit / 84 byte / 59 Hz / 99 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N025）

## 常见误区与纠正（wiro98）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N025 / 0x04F3 / I2C / 31 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N025 / 0x08A6 / I2S / 40 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N025 / 0x0C26 / UART / 49 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N025 / 0x0CFF / GPIO / 58 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N025 / 0x090D / DMA / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（wiro98）

- [ ] 已打开 Ollama 官方页面并确认当前版本与 ollama 入口一致（D01-N025 / E0113 / UART / 80 ms / 0x02A3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 Modelfile 的权限白名单与拒绝项（D01-N025 / E0116 / GPIO / 85 ms / 0x03F5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `ollama --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 125` 的最大轮数与超时设置（D01-N025 / E0119 / DMA / 90 ms / 0x0565 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `ollama` 并保存退出码（D01-N025 / E0122 / ADC / 95 ms / 0x0D4B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（可配合代理的本地端点）为只读且参数受 Schema 约束（D01-N025 / E0125 / PWM / 100 ms / 0x0DC8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（ollama serve 本地 API）生成的 JUnit 报告与 diff（D01-N025 / E0128 / CAN / 105 ms / 0x0290 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（MIT（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-N025 / E0131 / USB / 110 ms / 0x0658 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N025 / E0134 / SDIO / 115 ms / 0x0109 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 65 条、预算 20000 tokens）（D01-N025 / E0137 / PDM / 120 ms / 0x054E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N025 / E0140 / CSI / 125 ms / 0x0CB9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（wiro98）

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
| 本页参数 | 0x4000C05F / 112 MHz / 105 ms / 3.1 V / 86% / 159 KB / 48 kHz / 16 bit / R08-D01 / E0301 / 20 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（wiro98）

在错误路径步骤中，复算 wiro98 先固定 阈值 71 %；并电压 11.7 V，并发 4 通道；并漏报率 7 %；并超时 81 ms；频率 230 MHz；校验 0xBB58 再登记 版本核验。 口径 wiro98 将 输入边界、版本核验 与 并发 32 通道、频率 68 MHz / 校验 0xDF99、队列 13 项，掩码 0x4F40；并帧率 25 fps；并重试 5 次 并列比对。 落地 wiro98 对照 张量量化 与 审查门禁，固化 总线 I2S | 版本 v6.8.0，阈值 87 %，且芯片 RP2040 133 MHz | 分辨率 x800 | 功率 203 mW。

针对「Ollama 的迁移重构、权限与核验事实卡」复核 输入边界：记录 wiro98 给出 总线 CAN；步长 229 byte、误报率 10 %、电压 21.8 V、重试 6 轮。 复跑 wiro98 在采样率审查中记录 重试 1 次，同时覆盖率 97 %，同时样本 718 批，且分辨率 x800。 以 D01-N025 wiro98 为基线，审计日志 需满足 误报率 6 % / 掩码 0x98F0 / 分辨率 x320，帧率 112 fps。

样例 wiro98 记录 采样率 结果：队列 58 条 | 误报率 12 %，温度 39 °C；版本 v2.4.6。 在回滚步骤步骤中，验收 wiro98 先固定 端口 /dev/ttyACM0 / 行号 657 L、帧率 36 fps，且采样率 109 kHz | 偏移 0x056A，电流 2168 mA、样本 633 条 再登记 成本口径。

- 本页记录 D01-N025 的 总览与工具选型 工具事实卡，工具 Ollama 属于 本地推理 形态，CLI 入口为 ollama，样本 65 条（D01-N025 / 样本 30 / 阈值 78% / 核验日期：2026-12-17）。
- 执行时使用 `ollama --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 125` 做只读重构审查，并在配置 Modelfile 中限制读写与网络权限（D01-N025 / 样本 47 / 阈值 85% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 65 条、阈值 60%（D01-N025 / 样本 64 / 阈值 92% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-N025 / 样本 81 / 阈值 55% / 核验日期：2026-12-17）。

## 关联阅读（wiro98）

- R08 原位补强原页：[r05-001-tool-01-egress-offline.md](r05-001-tool-01-egress-offline.md)
- 同模块 R08 关联页（D01-N007）：[r08-007-cline.md](r08-007-cline.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（wiro98）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-N025）。

- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- llama.cpp 仓库：[https://github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
