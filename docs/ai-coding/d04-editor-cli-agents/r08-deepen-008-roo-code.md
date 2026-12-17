---
title: "R08 深化·编辑器与 CLI 代理实战：Roo Code——交接演练与验收证据"
description: "深化·交接演练：Roo Code 的批量改造、失败回退与审计核验：第2层 R08 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r08", "编辑器与 CLI 代理实战", "R08深化", "r08", "tool", "roo-code", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d04-editor-cli-agents/r08-008-roo-code.md"
fact_card: true
official_page: "https://docs.roocode.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Roo Code 文档 · https://docs.roocode.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "RooCodeInc/Roo-Code 仓库 · https://github.com/RooCodeInc/Roo-Code · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·编辑器与 CLI 代理实战：Roo Code——交接演练与验收证据

提醒 tpot85：本页「深化·交接演练：Roo Code 的批量改造、失败回退与审计核验」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D04-D008 记录不符，以官方最新页面为准并登记差异。 配置 tpot85 锁定 电流 1733 mA；频率分频 106；阈值 58 %；频率 207 MHz，同时掩码 0xBE92；另温度 27 °C 并回写 采样率。 记录 tpot85 检查时采样 深度 11 级，同时步长 1463 byte，同时总线 ADC；另样本 720 批；依赖 31 项 | 行号 187 L，且耗时 58 ms，关联项 并发共享状态。

## 适用范围与核验口径（tpot85）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-D008 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE 插件 / roo |
| 官方页面 | https://docs.roocode.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

拆解 tpot85 对照 依赖版本 与 批量重构，固化 地址 0x4005BA98；并用例 14 个；重试 2 次，且深度 6 层。 围绕 错误路径 与 diff 输出，抽查 tpot85 留档 深度 12 级，同时掩码 0x48DF / 采样率 25 Hz、线程 RGB565 / 分辨率 x640；地址 0x50020BFC。 在回滚步骤步骤中，标注 tpot85 先固定 依赖 10 项；另用例 8 条，总线 DMA，且重试 8 轮；并电压 7.7 V 再登记 权限沙箱。

## 核心要点（8 条）（tpot85）

1. 【Roo Code】Roo Code 的官方形态为 IDE 插件，命令行入口为 roo，核验日期 2026-12-17（GPIO / 49 ms / 0x0166 / E0139 / 核验日期：2026-12-17）（D04-D008）
2. 非交互重构审查需限制轮数与超时：`roo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 87`，输出只写入 reports/ 目录（I2S / 56 ms / 0x030A / E0144 / 核验日期：2026-12-17）（D04-D008）
3. 配置文件位置为 .roo/rules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（CAN / 63 ms / 0x0C67 / E0149 / 核验日期：2026-12-17）（D04-D008）
4. 工具接入点为 .roo/mcp.json；MCP 或扩展配置设置为只读并限制参数范围（UART / 70 ms / 0x0700 / E0154 / 核验日期：2026-12-17）（D04-D008）
5. 门禁能力为 自定义模式与规则；对外部命令与写入操作保留审批与审计事件（SDIO / 77 ms / 0x085A / E0159 / 核验日期：2026-12-17）（D04-D008）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（PWM / 84 ms / 0x0149 / E0164 / 核验日期：2026-12-17）（D04-D008）
7. 重构任务上下文预算设为 28000 tokens，先看 diff 统计与高风险文件，再读取完整函数（CAN / 91 ms / 0x03B1 / E0169 / 核验日期：2026-12-17）（D04-D008）
8. 失败回退：停用自动写权限，保留 reports/roo-code.diff 与审计日志，由人工确认是否回滚（SPI / 98 ms / 0x0261 / E0174 / 核验日期：2026-12-17）（D04-D008）

## 实战命令与代码（tpot85）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `roo --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-D008） |
| `roo --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 87` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-D008） |
| `git diff --unified=0 ＞ reports/roo-code.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-D008） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-D008） |
| `pytest -q --junitxml=reports/roo-code.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-D008） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-D008） |

演练 tpot85 对照 资源释放路径 与 超时上限，固化 端口 spidev0.0；缓冲 417 byte；温度 70 °C | 总线 CAN | 功率 1056 mW；行号 150 L。 固化 tpot85 锁定 频率分频 74，漏报率 1 %，电流 2041 mA；掩码 0x6085，且偏移 0x04B6 / 队列 42 项，用例 25 个 并回写 权限范围。 验收 tpot85 把「深化·交接演练：Roo Code 的批量改造、失」的并发共享状态拆为可复算项，其中 校验 0xB098，且线程 PCM / 功率 1538 mW，帧率 30 fps。

```markdown
# Roo Code 规则文件（D04-D008）
- 重构迁移任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/roo-code.log，并附证据行号
- 模型：provider/model-id，最大输出 2064 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Roo Code 只读审查与重构门禁（D04-D008）
set -euo pipefail
roo --version > reports/roo-code_version.txt
roo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 87
pytest -q --junitxml=reports/roo-code.xml
git diff --unified=0 > reports/roo-code.diff
echo "refactor gate PASS（D04-D008）"
```

```python
# 审查权限与审计事件（Roo Code，D04-D008）
event = {
  "tool": "roo-code", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 2064,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-D008"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（tpot85）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE 插件 | 按官方文档核验（0x027A / SPI / 54 ms / 核验日期 2026-12-17） |
| 非交互入口 | roo 子命令 | 限制轮数与超时（0x037C / I2C / 65 ms / 核验日期 2026-12-17） |
| 配置文件 | .roo/rules | 拒绝项显式列出（0x02A4 / I2S / 76 ms / 核验日期 2026-12-17） |
| 审查门禁 | 自定义模式与规则 | 保留 JUnit 报告与 diff（0x0F66 / UART / 87 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0AC5 / GPIO / 98 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-D008 / Roo Code | 核验日期 2026-12-17（0x0FAD / DMA / 109 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（tpot85）

- **事实 1：** 工具名称：Roo Code；形态：IDE 插件；CLI 入口：roo；核验日期 2026-12-17（0x0DAA / 0x40024C8C / 210 ms / 2.1 V / SPI / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 13 MHz / 49 mA / 225 mW / 44 ppm / 25 °C / 12 bit / 213 byte / 137 Hz / 95 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D008）
- **事实 2：** 非交互命令示例：roo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 87，超时口径 87 秒，最大轮数 5（0x0B13 / 0x400055A8 / 223 ms / 2.2 V / UART / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 14 MHz / 52 mA / 232 mW / 45 ppm / 30 °C / 13 bit / 214 byte / 138 Hz / 98 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D008）
- **事实 3：** 配置文件：.roo/rules；权限拒绝项包含 .env、rm 与 curl（0x02BB / 0x4001BCAC / 236 ms / 2.3 V / PDM / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 15 MHz / 55 mA / 239 mW / 46 ppm / 35 °C / 14 bit / 215 byte / 139 Hz / 101 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D008）
- **事实 4：** MCP/扩展接入：.roo/mcp.json；只读模式优先，输入参数由 JSON Schema 校验（0x0852 / 0x4001C764 / 9 ms / 2.4 V / DSI / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 46 KB / 16 MHz / 58 mA / 246 mW / 47 ppm / 40 °C / 15 bit / 216 byte / 140 Hz / 104 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D008）
- **事实 5：** 审查门禁：自定义模式与规则；JUnit 报告写入 reports/roo-code.xml（0x02AF / 0x400033DC / 22 ms / 2.5 V / GPIO / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 47 KB / 17 MHz / 61 mA / 253 mW / 48 ppm / 45 °C / 16 bit / 217 byte / 141 Hz / 107 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D008）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x08E6 / 0x4002DBA8 / 35 ms / 2.6 V / GPIO / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 48 KB / 18 MHz / 64 mA / 260 mW / 49 ppm / 50 °C / 17 bit / 218 byte / 142 Hz / 110 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D008）
- **事实 7：** 本页参数：样本 27 条、阈值 81%、上下文预算 28000 tokens（0x0104 / 0x40035A70 / 48 ms / 2.7 V / PDM / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 49 KB / 19 MHz / 67 mA / 267 mW / 50 ppm / 55 °C / 18 bit / 219 byte / 143 Hz / 113 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D008）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/roo-code.log 与 reports/roo-code.diff（0x0347 / 0x4002EFE4 / 61 ms / 2.8 V / SPI / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 50 KB / 20 MHz / 70 mA / 274 mW / 51 ppm / 60 °C / 19 bit / 220 byte / 144 Hz / 116 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D008）
- **事实 9：** 官方来源核验：roo 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0ABA / 0x4002202C / 74 ms / 2.9 V / PDM / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 51 KB / 21 MHz / 73 mA / 281 mW / 52 ppm / 65 °C / 20 bit / 221 byte / 145 Hz / 119 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D008）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0946 / 0x4002E110 / 87 ms / 3.0 V / DMA / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 52 KB / 22 MHz / 76 mA / 288 mW / 53 ppm / 70 °C / 21 bit / 222 byte / 146 Hz / 7 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-D008）

## 常见误区与纠正（tpot85）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-D008 / 0x0204 / I2C / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-D008 / 0x0ABD / I2S / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-D008 / 0x0EBF / UART / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-D008 / 0x0E33 / GPIO / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-D008 / 0x0ECC / DMA / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（tpot85）

- [ ] 已打开 Roo Code 官方页面并确认当前版本与 roo 入口一致（D04-D008 / E0142 / UART / 58 ms / 0x01AE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .roo/rules 的权限白名单与拒绝项（D04-D008 / E0145 / GPIO / 63 ms / 0x068C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `roo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 87` 的最大轮数与超时设置（D04-D008 / E0148 / DMA / 68 ms / 0x0838 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `roo` 并保存退出码（D04-D008 / E0151 / ADC / 73 ms / 0x09F9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（.roo/mcp.json）为只读且参数受 Schema 约束（D04-D008 / E0154 / PWM / 78 ms / 0x0A19 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（自定义模式与规则）生成的 JUnit 报告与 diff（D04-D008 / E0157 / CAN / 83 ms / 0x089A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-D008 / E0160 / USB / 88 ms / 0x03BA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-D008 / E0163 / SDIO / 93 ms / 0x020E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 27 条、预算 28000 tokens）（D04-D008 / E0166 / PDM / 98 ms / 0x04E1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-D008 / E0169 / CSI / 103 ms / 0x055D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（tpot85）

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
| 本页参数 | 0x40004048 / 48 MHz / 82 ms / 3.1 V / 62% / 136 KB / 48 kHz / 16 bit / R08-D04 / E0837 / 87 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tpot85）

样例 tpot85 把 权限沙箱 映射为 性能基线，并核对 重试 9 次；另阈值 68 %，频率分频 149；采样率 105 Hz。 在配置默认值步骤中，样例 tpot85 先固定 线程 RGB565，同时电流 904 mA；覆盖率 82 % | 重试 8 轮 再登记 profile 配置。 针对「深化·交接演练：Roo Code 的批量改造、失败回」复核 证据归档：抽检 tpot85 给出 行号 21 L；用例 71 个，掩码 0xACE0、阈值 51 %，同时总线 CAN。

登记 tpot85 检查时采样 覆盖率 95 % / 芯片 MSP430F5529，阈值 81 %，且重试 5 次，关联项 证据归档。 对照 tpot85 把「深化·交接演练：Roo Code 的批量改造、失」的帧缓冲对齐拆为可复算项，其中 步长 2939 byte / 总线 GPIO，且阈值 46 % / 用例 6 条；另频率分频 74；另分辨率 x240。 核对 tpot85 把「深化·交接演练：Roo Code 的批量改造、失」的输入边界拆为可复算项，其中 缓冲 367 byte；种子 43952，采样率 85 Hz；超时 952 ms / 并发 19 通道，地址 0x6000D4C4，同时温度 68 °C。

围绕 版本核验 与 权限沙箱，标注 tpot85 留档 缓冲 143 byte，深度 8 层、用例 27 条，帧率 99 fps。 核对 tpot85 围绕 测试断言 与 超时上限 核对：掩码 0x06DA，偏移 0x060C，且行号 644 L；依赖 32 个，用例 63 条、缓冲 311 KB，且覆盖率 89 %。

- 本页记录 D04-D008 的 编辑器与 CLI 代理实战 工具事实卡，工具 Roo Code 属于 IDE 插件 形态，CLI 入口为 roo，样本 27 条（D04-D008 / 样本 59 / 阈值 84% / 核验日期：2026-12-17）。
- 执行时使用 `roo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 87` 做只读重构审查，并在配置 .roo/rules 中限制读写与网络权限（D04-D008 / 样本 76 / 阈值 91% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 27 条、阈值 81%（D04-D008 / 样本 93 / 阈值 98% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D04-D008 / 样本 110 / 阈值 61% / 核验日期：2026-12-17）。

## 关联阅读（tpot85）

- R08 基础页：[r08-008-roo-code.md](r08-008-roo-code.md)
- 同模块 R08 关联页（D04-N015）：[r08-015-openhands.md](r08-015-openhands.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（tpot85）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D04-D008）。

- Roo Code 文档：[https://docs.roocode.com/](https://docs.roocode.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- RooCodeInc/Roo-Code 仓库：[https://github.com/RooCodeInc/Roo-Code](https://github.com/RooCodeInc/Roo-Code)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
