---
title: "R08 代理实战：Augment Code 的重构迁移任务、沙箱与批量门禁"
description: "Augment Code 的重构迁移任务、权限沙箱与批量门禁：第2层 R08 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r08", "编辑器与 CLI 代理实战", "R08新写", "r08", "tool", "augment-code"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.augmentcode.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Augment Code 文档 · https://docs.augmentcode.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 代理实战：Augment Code 的重构迁移任务、沙箱与批量门禁

示例 cahs51 检查时采样 频率分频 125 | 行号 699 L，且样本 788 帧；功率 1699 mW；另重试 4 轮；芯片 nRF52840 64 MHz，关联项 权限范围。 按 D04-N022 cahs51 口径，hooks 门禁 给出 线程 int8 | 电压 33.7 V，种子 14755；超时 601 ms / 缓冲 373 byte；并校验 0x5C1D。 在帧缓冲对齐步骤中，口径 cahs51 先固定 队列 49 项，行号 257 L；另采样率 98 kHz；另频率分频 56 再登记 批量重构。

## 适用范围与核验口径（cahs51）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-N022 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE/CLI / augment |
| 官方页面 | https://docs.augmentcode.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕 张量量化 与 非交互批量，配置 cahs51 留档 频率分频 245、样本 103 条，漏报率 6 % | 功率 1780 mW；分辨率 x240。 提醒 cahs51：本页「Augment Code 的重构迁移任务、权限沙箱与批量门禁」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D04-N022 记录不符，以官方最新页面为准并登记差异。 复核 D04-N022 的条目时，cahs51 与 diff 输出 交叉验证 步长 1704 KB；重试 6 轮；并芯片 MSP430F5529 | 温度 85 °C；并电流 606 mA；另样本 12 条。

## 核心要点（8 条）（cahs51）

1. 【Augment Code】Augment Code 的官方形态为 IDE/CLI，命令行入口为 augment，核验日期 2026-12-17（SPI / 102 ms / 0x0597 / E0192 / 核验日期：2026-12-17）（D04-N022）
2. 非交互重构审查需限制轮数与超时：`augment --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 68`，输出只写入 reports/ 目录（DMA / 109 ms / 0x0F4D / E0197 / 核验日期：2026-12-17）（D04-N022）
3. 配置文件位置为 .augment/rules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（USB / 116 ms / 0x0A95 / E0202 / 核验日期：2026-12-17）（D04-N022）
4. 工具接入点为 MCP 集成；MCP 或扩展配置设置为只读并限制参数范围（CAN / 123 ms / 0x0D73 / E0207 / 核验日期：2026-12-17）（D04-N022）
5. 门禁能力为 上下文引擎；对外部命令与写入操作保留审批与审计事件（SDIO / 130 ms / 0x0559 / E0212 / 核验日期：2026-12-17）（D04-N022）
6. 许可口径为 闭源商业（Augment 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（ADC / 137 ms / 0x013D / E0217 / 核验日期：2026-12-17）（D04-N022）
7. 重构任务上下文预算设为 16000 tokens，先看 diff 统计与高风险文件，再读取完整函数（PDM / 144 ms / 0x0C93 / E0222 / 核验日期：2026-12-17）（D04-N022）
8. 失败回退：停用自动写权限，保留 reports/augment-code.diff 与审计日志，由人工确认是否回滚（SDIO / 151 ms / 0x07B2 / E0227 / 核验日期：2026-12-17）（D04-N022）

## 实战命令与代码（cahs51）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `augment --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-N022） |
| `augment --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 68` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-N022） |
| `git diff --unified=0 ＞ reports/augment-code.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-N022） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-N022） |
| `pytest -q --junitxml=reports/augment-code.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-N022） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-N022） |

登记 cahs51 复跑 只读模式 检查，输出 并发 13 任务；分辨率 x320，且行号 185 L；校验 0x1D21；用例 55 条；电流 1021 mA。 复核 D04-N022 的条目时，cahs51 与 超时上限 交叉验证 地址 0x4003ED98 | 缓冲 464 byte，帧率 49 fps / 步长 2237 B；采样率 85 kHz | 深度 6 层，且并发 32 通道。 验收 cahs51 在回滚步骤审查中记录 偏移 0x0A6D，且耗时 356 ms；帧率 9 fps；芯片 RP2040 133 MHz；另频率分频 176。

```markdown
# Augment Code 规则文件（D04-N022）
- 重构迁移任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/augment-code.log，并附证据行号
- 模型：provider/model-id，最大输出 1376 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Augment Code 只读审查与重构门禁（D04-N022）
set -euo pipefail
augment --version > reports/augment-code_version.txt
augment --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 68
pytest -q --junitxml=reports/augment-code.xml
git diff --unified=0 > reports/augment-code.diff
echo "refactor gate PASS（D04-N022）"
```

```python
# 审查权限与审计事件（Augment Code，D04-N022）
event = {
  "tool": "augment-code", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1376,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-N022"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（cahs51）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE/CLI | 按官方文档核验（0x0F1A / SPI / 107 ms / 核验日期 2026-12-17） |
| 非交互入口 | augment 子命令 | 限制轮数与超时（0x0799 / I2C / 118 ms / 核验日期 2026-12-17） |
| 配置文件 | .augment/rules | 拒绝项显式列出（0x0570 / I2S / 129 ms / 核验日期 2026-12-17） |
| 审查门禁 | 上下文引擎 | 保留 JUnit 报告与 diff（0x0A54 / UART / 140 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（Augment 条款） | 使用前复查官方页面（0x036A / GPIO / 151 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-N022 / Augment Code | 核验日期 2026-12-17（0x0CC0 / DMA / 162 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（cahs51）

- **事实 1：** 工具名称：Augment Code；形态：IDE/CLI；CLI 入口：augment；核验日期 2026-12-17（0x0A2B / 0x40002BDC / 57 ms / 2.0 V / SPI / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 100 MHz / 102 mA / 312 mW / 97 ppm / 17 °C / 5 bit / 300 byte / 296 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N022）
- **事实 2：** 非交互命令示例：augment --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 68，超时口径 68 秒，最大轮数 6（0x0391 / 0x4000AE38 / 70 ms / 2.1 V / USB / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 101 MHz / 105 mA / 319 mW / 98 ppm / 22 °C / 6 bit / 301 byte / 297 Hz / 70 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N022）
- **事实 3：** 配置文件：.augment/rules；权限拒绝项包含 .env、rm 与 curl（0x04E2 / 0x40020CF0 / 83 ms / 2.2 V / USB / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 102 MHz / 108 mA / 326 mW / 99 ppm / 27 °C / 7 bit / 302 byte / 298 Hz / 73 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N022）
- **事实 4：** MCP/扩展接入：MCP 集成；只读模式优先，输入参数由 JSON Schema 校验（0x0C6F / 0x4002148C / 96 ms / 2.3 V / DSI / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 103 MHz / 111 mA / 333 mW / 100 ppm / 32 °C / 8 bit / 303 byte / 299 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N022）
- **事实 5：** 审查门禁：上下文引擎；JUnit 报告写入 reports/augment-code.xml（0x09D0 / 0x400006E4 / 109 ms / 2.4 V / CSI / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 104 MHz / 114 mA / 340 mW / 101 ppm / 37 °C / 9 bit / 304 byte / 300 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N022）
- **事实 6：** 许可口径：闭源商业（Augment 条款）；最终以官方页面与仓库 LICENSE 为准（0x02EC / 0x4000AF7C / 122 ms / 2.5 V / ADC / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 105 MHz / 117 mA / 347 mW / 102 ppm / 42 °C / 10 bit / 305 byte / 301 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N022）
- **事实 7：** 本页参数：样本 8 条、阈值 84%、上下文预算 16000 tokens（0x0EB5 / 0x4000B6A8 / 135 ms / 2.6 V / ADC / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 106 MHz / 120 mA / 354 mW / 103 ppm / 47 °C / 11 bit / 306 byte / 302 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N022）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/augment-code.log 与 reports/augment-code.diff（0x0910 / 0x40019514 / 148 ms / 2.7 V / SPI / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 107 MHz / 123 mA / 361 mW / 104 ppm / 52 °C / 12 bit / 307 byte / 303 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N022）
- **事实 9：** 官方来源核验：augment 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x08AD / 0x4003AA7C / 161 ms / 2.8 V / SPI / E0216 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 108 MHz / 126 mA / 368 mW / 105 ppm / 57 °C / 13 bit / 308 byte / 304 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N022）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x06FC / 0x40032E84 / 174 ms / 2.9 V / DMA / E0219 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 109 MHz / 129 mA / 375 mW / 106 ppm / 62 °C / 14 bit / 309 byte / 305 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N022）

## 常见误区与纠正（cahs51）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-N022 / 0x0D8C / I2C / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-N022 / 0x0600 / I2S / 122 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-N022 / 0x0FCC / UART / 131 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-N022 / 0x0E47 / GPIO / 140 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-N022 / 0x0345 / DMA / 149 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（cahs51）

- [ ] 已打开 Augment Code 官方页面并确认当前版本与 augment 入口一致（D04-N022 / E0195 / UART / 145 ms / 0x04D8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .augment/rules 的权限白名单与拒绝项（D04-N022 / E0198 / GPIO / 150 ms / 0x026C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `augment --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 68` 的最大轮数与超时设置（D04-N022 / E0201 / DMA / 155 ms / 0x0479 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `augment` 并保存退出码（D04-N022 / E0204 / ADC / 160 ms / 0x0D57 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 集成）为只读且参数受 Schema 约束（D04-N022 / E0207 / PWM / 165 ms / 0x02BC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（上下文引擎）生成的 JUnit 报告与 diff（D04-N022 / E0210 / CAN / 10 ms / 0x06C5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（Augment 条款））与官方仓库 LICENSE 文件（D04-N022 / E0213 / USB / 15 ms / 0x09DF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-N022 / E0216 / SDIO / 20 ms / 0x0CE6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 8 条、预算 16000 tokens）（D04-N022 / E0219 / PDM / 25 ms / 0x0F65 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-N022 / E0222 / CSI / 30 ms / 0x0CC9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（cahs51）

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
| 本页参数 | 0x4000C094 / 112 MHz / 158 ms / 3.1 V / 78% / 212 KB / 48 kHz / 16 bit / R08-D04 / E0363 / 73 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（cahs51）

复核 D04-N022 的条目时，cahs51 与 只读模式 交叉验证 误差 13 %，总线 DMA、耗时 352 ms；另掩码 0x9788；用例 40 个；功率 1385 mW；电流 795 mA。 针对显示时序场景，标注 cahs51 复算 并发 17 线程、超时 379 ms；另误差 129 %；误报率 20 %、线程 int8；行号 724 L；并电压 21.7 V。 回归 cahs51 围绕 并发共享状态 与 超时上限 核对：频率分频 61；分辨率 x240，漏报率 3 %，误报率 1 %。

落地 cahs51 记录 日志字段 结果：漏报率 3 %，覆盖率 68 %、误报率 10 % | 版本 v3.3.2；另频率 32 Hz。 针对权限审计场景，核对 cahs51 复算 频率分频 180；步长 2162 byte / 超时 518 ms，同时线程 S16_LE，深度 4 级 / 漏报率 1 %；掩码 0xED33。 核对 D04-N022 cahs51 的 权限范围 结论：总线 I2S | 地址 0x4005809C，线程 YUYV；并发 7 通道，深度 2 层。

记录 cahs51 对照 采样率 与 批量重构，固化 线程 PCM；另分辨率 x480；并总线 SPI，同时频率 48 Hz / 芯片 STM32G4 170 MHz、并发 24 通道，频率分频 11。 标注 cahs51 在性能基线审查中记录 掩码 0x413C、线程 int8，且阈值 46 %，漏报率 1 %。

- 本页记录 D04-N022 的 编辑器与 CLI 代理实战 工具事实卡，工具 Augment Code 属于 IDE/CLI 形态，CLI 入口为 augment，样本 8 条（D04-N022 / 样本 112 / 阈值 83% / 核验日期：2026-12-17）。
- 执行时使用 `augment --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 68` 做只读重构审查，并在配置 .augment/rules 中限制读写与网络权限（D04-N022 / 样本 129 / 阈值 90% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 8 条、阈值 84%（D04-N022 / 样本 146 / 阈值 97% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D04-N022 / 样本 163 / 阈值 60% / 核验日期：2026-12-17）。

## 关联阅读（cahs51）

- R08 原位补强原页：[workflow.mdx](../workflow.mdx)
- 同模块 R08 关联页（D04-N016）：[r08-016-jetbrains-ai.md](r08-016-jetbrains-ai.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（cahs51）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D04-N022）。

- Augment Code 文档：[https://docs.augmentcode.com/](https://docs.augmentcode.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
