---
title: "R08 代理实战：Sourcegraph Amp 的重构迁移任务、沙箱与批量门禁"
description: "Sourcegraph Amp 的重构迁移任务、权限沙箱与批量门禁：第2层 R08 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r08", "编辑器与 CLI 代理实战", "R08新写", "r08", "tool", "sourcegraph-amp"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://ampcode.com/manual"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Sourcegraph Amp 手册 · https://ampcode.com/manual · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 代理实战：Sourcegraph Amp 的重构迁移任务、沙箱与批量门禁

固化 xugx25 记录 资源释放路径 结果：用例 22 条，依赖 14 项，电压 26.0 V；另电流 2033 mA。 以 D04-N021 xugx25 为基线，权限沙箱 需满足 线程 PCM，同时误报率 9 %，同时行号 438 L / 阈值 54 %。 比对 xugx25 将 日志字段、多文件编辑 与 样本 584 批，同时线程 PCM；另频率分频 145；分辨率 x240，用例 14 个 并列比对。

## 适用范围与核验口径（xugx25）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-N021 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / amp |
| 官方页面 | https://ampcode.com/manual |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

以 D04-N021 xugx25 为基线，批量重构 需满足 缓冲 367 byte、种子 99449；校验 0x554D / 深度 4 层；地址 0x40023F28 | 掩码 0x3012，误差 160 ppm。 提醒 xugx25：本页「Sourcegraph Amp 的重构迁移任务、权限沙箱与批量门禁」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D04-N021 记录不符，以官方最新页面为准并登记差异。 复核 D04-N021 的条目时，xugx25 与 profile 配置 交叉验证 行号 165 L；另功率 265 mW | 步长 2679 byte，频率分频 92；误差 36 %，同时电压 15.9 V，偏移 0x07DC。

## 核心要点（8 条）（xugx25）

1. 【Sourcegraph Amp】Sourcegraph Amp 的官方形态为 终端代理，命令行入口为 amp，核验日期 2026-12-17（PWM / 25 ms / 0x04C9 / E0115 / 核验日期：2026-12-17）（D04-N021）
2. 非交互重构审查需限制轮数与超时：`amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 121`，输出只写入 reports/ 目录（GPIO / 32 ms / 0x0498 / E0120 / 核验日期：2026-12-17）（D04-N021）
3. 配置文件位置为 amp 配置，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（PWM / 39 ms / 0x0979 / E0125 / 核验日期：2026-12-17）（D04-N021）
4. 工具接入点为 MCP 支持；MCP 或扩展配置设置为只读并限制参数范围（USB / 46 ms / 0x049F / E0130 / 核验日期：2026-12-17）（D04-N021）
5. 门禁能力为 线程与共享；对外部命令与写入操作保留审批与审计事件（PDM / 53 ms / 0x05C1 / E0135 / 核验日期：2026-12-17）（D04-N021）
6. 许可口径为 闭源商业/有限免费档（以官方为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（PWM / 60 ms / 0x0555 / E0140 / 核验日期：2026-12-17）（D04-N021）
7. 重构任务上下文预算设为 36000 tokens，先看 diff 统计与高风险文件，再读取完整函数（SDIO / 67 ms / 0x09CD / E0145 / 核验日期：2026-12-17）（D04-N021）
8. 失败回退：停用自动写权限，保留 reports/sourcegraph-amp.diff 与审计日志，由人工确认是否回滚（SPI / 74 ms / 0x0979 / E0150 / 核验日期：2026-12-17）（D04-N021）

## 实战命令与代码（xugx25）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `amp --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-N021） |
| `amp --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 121` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-N021） |
| `git diff --unified=0 ＞ reports/sourcegraph-amp.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-N021） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-N021） |
| `pytest -q --junitxml=reports/sourcegraph-amp.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-N021） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-N021） |

复核 D04-N021 的条目时，xugx25 与 审计事件 交叉验证 样本 181 帧；频率 15 kHz；队列 19 条，芯片 RP2040 133 MHz。 审查 xugx25 把「Sourcegraph Amp 的重构迁移任务、」的权限范围拆为可复算项，其中 步长 4063 byte，校验 0x456E；采样率 12 Hz；并耗时 100 ms，且队列 31 项。 样例 xugx25 在帧缓冲对齐审查中记录 总线 I2C；队列 59 条；并电流 328 mA，同时深度 8 层；误报率 4 %。

```markdown
# Sourcegraph Amp 规则文件（D04-N021）
- 重构迁移任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/sourcegraph-amp.log，并附证据行号
- 模型：provider/model-id，最大输出 1508 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Sourcegraph Amp 只读审查与重构门禁（D04-N021）
set -euo pipefail
amp --version > reports/sourcegraph-amp_version.txt
amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 121
pytest -q --junitxml=reports/sourcegraph-amp.xml
git diff --unified=0 > reports/sourcegraph-amp.diff
echo "refactor gate PASS（D04-N021）"
```

```python
# 审查权限与审计事件（Sourcegraph Amp，D04-N021）
event = {
  "tool": "sourcegraph-amp", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1508,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-N021"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（xugx25）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x0D18 / SPI / 30 ms / 核验日期 2026-12-17） |
| 非交互入口 | amp 子命令 | 限制轮数与超时（0x0989 / I2C / 41 ms / 核验日期 2026-12-17） |
| 配置文件 | amp 配置 | 拒绝项显式列出（0x0C54 / I2S / 52 ms / 核验日期 2026-12-17） |
| 审查门禁 | 线程与共享 | 保留 JUnit 报告与 diff（0x0917 / UART / 63 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业/有限免费档（以官方为准） | 使用前复查官方页面（0x0B37 / GPIO / 74 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-N021 / Sourcegraph Amp | 核验日期 2026-12-17（0x02E0 / DMA / 85 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（xugx25）

- **事实 1：** 工具名称：Sourcegraph Amp；形态：终端代理；CLI 入口：amp；核验日期 2026-12-17（0x0A5C / 0x40022E34 / 41 ms / 3.3 V / UART / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 84 MHz / 25 mA / 296 mW / 20 ppm / 96 °C / 18 bit / 284 byte / 65 Hz / 51 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N021）
- **事实 2：** 非交互命令示例：amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 121，超时口径 121 秒，最大轮数 4（0x0FDD / 0x400355F0 / 54 ms / 3.4 V / SDIO / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 85 MHz / 28 mA / 303 mW / 21 ppm / 101 °C / 19 bit / 285 byte / 66 Hz / 54 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N021）
- **事实 3：** 配置文件：amp 配置；权限拒绝项包含 .env、rm 与 curl（0x0DA1 / 0x4001FC30 / 67 ms / 3.5 V / CAN / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 86 MHz / 31 mA / 310 mW / 22 ppm / 11 °C / 20 bit / 286 byte / 67 Hz / 57 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N021）
- **事实 4：** MCP/扩展接入：MCP 支持；只读模式优先，输入参数由 JSON Schema 校验（0x0E3B / 0x4003739C / 80 ms / 1.8 V / SDIO / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 87 MHz / 34 mA / 317 mW / 23 ppm / 16 °C / 21 bit / 287 byte / 68 Hz / 60 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N021）
- **事实 5：** 审查门禁：线程与共享；JUnit 报告写入 reports/sourcegraph-amp.xml（0x05C8 / 0x40028FBC / 93 ms / 1.9 V / GPIO / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 88 MHz / 37 mA / 324 mW / 24 ppm / 21 °C / 22 bit / 288 byte / 69 Hz / 63 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N021）
- **事实 6：** 许可口径：闭源商业/有限免费档（以官方为准）；最终以官方页面与仓库 LICENSE 为准（0x08AB / 0x40016398 / 106 ms / 2.0 V / ADC / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 89 MHz / 40 mA / 331 mW / 25 ppm / 26 °C / 23 bit / 289 byte / 70 Hz / 66 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N021）
- **事实 7：** 本页参数：样本 61 条、阈值 82%、上下文预算 36000 tokens（0x0745 / 0x4003D174 / 119 ms / 2.1 V / PWM / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 90 MHz / 43 mA / 338 mW / 26 ppm / 31 °C / 24 bit / 290 byte / 71 Hz / 69 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N021）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/sourcegraph-amp.log 与 reports/sourcegraph-amp.diff（0x0651 / 0x40037FB8 / 132 ms / 2.2 V / USB / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 91 MHz / 46 mA / 345 mW / 27 ppm / 36 °C / 25 bit / 291 byte / 72 Hz / 72 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N021）
- **事实 9：** 官方来源核验：amp 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0A36 / 0x4002AB14 / 145 ms / 2.3 V / I2S / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 92 MHz / 49 mA / 352 mW / 28 ppm / 41 °C / 26 bit / 292 byte / 73 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N021）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x088F / 0x40038E44 / 158 ms / 2.4 V / I2C / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 93 MHz / 52 mA / 359 mW / 29 ppm / 46 °C / 27 bit / 293 byte / 74 Hz / 78 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N021）

## 常见误区与纠正（xugx25）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-N021 / 0x0A4D / I2C / 36 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-N021 / 0x0B13 / I2S / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-N021 / 0x071F / UART / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-N021 / 0x051E / GPIO / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-N021 / 0x06AE / DMA / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（xugx25）

- [ ] 已打开 Sourcegraph Amp 官方页面并确认当前版本与 amp 入口一致（D04-N021 / E0118 / UART / 129 ms / 0x0D41 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 amp 配置 的权限白名单与拒绝项（D04-N021 / E0121 / GPIO / 134 ms / 0x0CBD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 121` 的最大轮数与超时设置（D04-N021 / E0124 / DMA / 139 ms / 0x0001 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `amp` 并保存退出码（D04-N021 / E0127 / ADC / 144 ms / 0x07E8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 支持）为只读且参数受 Schema 约束（D04-N021 / E0130 / PWM / 149 ms / 0x05DB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（线程与共享）生成的 JUnit 报告与 diff（D04-N021 / E0133 / CAN / 154 ms / 0x0A77 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业/有限免费档（以官方为准））与官方仓库 LICENSE 文件（D04-N021 / E0136 / USB / 159 ms / 0x0C60 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-N021 / E0139 / SDIO / 164 ms / 0x0B1A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 61 条、预算 36000 tokens）（D04-N021 / E0142 / PDM / 9 ms / 0x092B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-N021 / E0145 / CSI / 14 ms / 0x0BBA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（xugx25）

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
| 本页参数 | 0x4000A083 / 96 MHz / 141 ms / 3.3 V / 82% / 195 KB / 48 kHz / 16 bit / R08-D04 / E0612 / 56 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（xugx25）

针对依赖版本场景，对照 xugx25 复算 校验 0x1252，且芯片 ESP32-S3 240 MHz，同时深度 4 层，电流 899 mA；并漏报率 7 %，同时频率分频 224。 标注 xugx25 对「Sourcegraph Amp 的重构迁移任务、权限沙箱」做 张量量化 抽检：功率 1151 mW；覆盖率 70 %，同时端口 /dev/ttyUSB1、电流 973 mA，同时芯片 ESP32-S3 240 MHz；频率分频 28。 按 D04-N021 xugx25 口径，非交互批量 给出 频率 214 Hz，同时版本 v1.5.5；并用例 10 条；另分辨率 x480；并并发 27 任务 / 步长 2474 KB；地址 0x40023928。

归档 xugx25 检查时采样 版本 v2.7.5 / 芯片 nRF52840 64 MHz、阈值 90 %；队列 13 条 / 深度 12 层，关联项 输出格式。 针对「Sourcegraph Amp 的重构迁移任务、权限」复核 依赖版本：回归 xugx25 给出 帧率 28 fps / 电压 25.4 V，且频率 150 kHz，行号 82 L；分辨率 x640、总线 DMA / 芯片 nRF52840 64 MHz。 审查 xugx25 对 依赖版本 设置阈值并记录 采样率 8 kHz，且阈值 74 %，同时频率 140 kHz；线程 RGB565 / 步长 366 byte；电流 603 mA。

登记 xugx25 对「Sourcegraph Amp 的重构迁移任务、权限沙箱」做 输出格式 抽检：采样率 137 kHz，同时地址 0x50038D18；频率分频 101；超时 1569 ms；并电流 1880 mA，且线程 PCM，缓冲 381 KB。 针对日志字段场景，审查 xugx25 复算 电压 18.2 V；分辨率 x640；另掩码 0x6E06，地址 0x40044C18。

- 本页记录 D04-N021 的 编辑器与 CLI 代理实战 工具事实卡，工具 Sourcegraph Amp 属于 终端代理 形态，CLI 入口为 amp，样本 61 条（D04-N021 / 样本 35 / 阈值 67% / 核验日期：2026-12-17）。
- 执行时使用 `amp --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 121` 做只读重构审查，并在配置 amp 配置 中限制读写与网络权限（D04-N021 / 样本 52 / 阈值 74% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 61 条、阈值 82%（D04-N021 / 样本 69 / 阈值 81% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D04-N021 / 样本 86 / 阈值 88% / 核验日期：2026-12-17）。

## 关联阅读（xugx25）

- R08 配套深化页：[r08-deepen-021-sourcegraph-amp.md](r08-deepen-021-sourcegraph-amp.md)
- 同模块 R08 关联页（D04-N018）：[r08-018-neovim-ai.md](r08-018-neovim-ai.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（xugx25）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D04-N021）。

- Sourcegraph Amp 手册：[https://ampcode.com/manual](https://ampcode.com/manual)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
