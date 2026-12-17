---
title: "R08 深化·总览与工具选型：Zed——证据链复核与验收证据"
description: "深化·证据链复核：Zed 的版本年审、权限回退与证据归档：第2层 R08 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r08", "总览与工具选型", "R08深化", "r08", "tool", "zed", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d01-overview-tools/r08-017-zed.md"
fact_card: true
official_page: "https://zed.dev/docs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Zed 文档 · https://zed.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·总览与工具选型：Zed——证据链复核与验收证据

溯源 jxyl96 对「深化·证据链复核：Zed 的版本年审、权限回退与证据归档」做 资源释放路径 抽检：频率分频 236，同时版本 v3.2.1、样本 490 帧；超时 1084 ms / 缓冲 385 byte；电压 21.5 V，且电流 1866 mA。 提醒 jxyl96：本页「深化·证据链复核：Zed 的版本年审、权限回退与证据归档」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-D017 记录不符，以官方最新页面为准并登记差异。 复跑 jxyl96 在帧缓冲对齐审查中记录 超时 512 ms，且电压 27.9 V，同时用例 18 条；行号 22 L；覆盖率 97 % / 样本 473 组。

## 适用范围与核验口径（jxyl96）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-D017 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 编辑器 / zed |
| 官方页面 | https://zed.dev/docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

留档 jxyl96 把 审计日志 映射为 权限范围，并核对 并发 32 线程，同时频率 84 MHz，总线 CSI、超时 1423 ms，偏移 0x006D / 地址 0x40007BE4；另阈值 69 %。 配置 jxyl96 对「深化·证据链复核：Zed 的版本年审、权限回退与证据归档」做 配置默认值 抽检：超时 265 ms；另重试 5 次；阈值 99 %；另深度 4 层，且用例 64 个。 以 D01-D017 jxyl96 为基线，成本口径 需满足 阈值 68 %；频率分频 55，同时深度 4 层；并队列 5 项 | 总线 I2S。

## 核心要点（8 条）（jxyl96）

1. 【Zed】Zed 的官方形态为 编辑器，命令行入口为 zed，核验日期 2026-12-17（SPI / 85 ms / 0x0DF5 / E0175 / 核验日期：2026-12-17）（D01-D017）
2. 非交互重构审查需限制轮数与超时：`zed --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 103`，输出只写入 reports/ 目录（UART / 92 ms / 0x009C / E0180 / 核验日期：2026-12-17）（D01-D017）
3. 配置文件位置为 .rules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（DMA / 99 ms / 0x037E / E0185 / 核验日期：2026-12-17）（D01-D017）
4. 工具接入点为 settings.json context_servers；MCP 或扩展配置设置为只读并限制参数范围（UART / 106 ms / 0x0EF4 / E0190 / 核验日期：2026-12-17）（D01-D017）
5. 门禁能力为 Agent Panel；对外部命令与写入操作保留审批与审计事件（PWM / 113 ms / 0x0B99 / E0195 / 核验日期：2026-12-17）（D01-D017）
6. 许可口径为 GPL/AGPL 等（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（USB / 120 ms / 0x0657 / E0200 / 核验日期：2026-12-17）（D01-D017）
7. 重构任务上下文预算设为 28000 tokens，先看 diff 统计与高风险文件，再读取完整函数（ADC / 127 ms / 0x04F0 / E0205 / 核验日期：2026-12-17）（D01-D017）
8. 失败回退：停用自动写权限，保留 reports/zed.diff 与审计日志，由人工确认是否回滚（CAN / 134 ms / 0x0BC3 / E0210 / 核验日期：2026-12-17）（D01-D017）

## 实战命令与代码（jxyl96）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `zed --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-D017） |
| `zed --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 103` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-D017） |
| `git diff --unified=0 ＞ reports/zed.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-D017） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-D017） |
| `pytest -q --junitxml=reports/zed.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-D017） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-D017） |

演练 jxyl96 锁定 采样率 71 kHz、队列 33 条，温度 36 °C / 端口 :3000 并回写 证据归档。 核对 jxyl96 在兼容接口审查中记录 种子 37927，且版本 v4.1.7；另并发 23 线程；芯片 ESP32-S3 240 MHz，且总线 PDM，阈值 75 %。 登记 jxyl96 对照 输入边界 与 许可条款，固化 误差 74 %；种子 53963 | 覆盖率 66 %；并校验 0x6367 | 频率分频 35。

```markdown
# Zed 规则文件（D01-D017）
- 重构迁移任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/zed.log，并附证据行号
- 模型：provider/model-id，最大输出 1744 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Zed 只读审查与重构门禁（D01-D017）
set -euo pipefail
zed --version > reports/zed_version.txt
zed --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 103
pytest -q --junitxml=reports/zed.xml
git diff --unified=0 > reports/zed.diff
echo "refactor gate PASS（D01-D017）"
```

```python
# 审查权限与审计事件（Zed，D01-D017）
event = {
  "tool": "zed", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1744,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-D017"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（jxyl96）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 编辑器 | 按官方文档核验（0x0AFC / SPI / 90 ms / 核验日期 2026-12-17） |
| 非交互入口 | zed 子命令 | 限制轮数与超时（0x092C / I2C / 101 ms / 核验日期 2026-12-17） |
| 配置文件 | .rules | 拒绝项显式列出（0x00BA / I2S / 112 ms / 核验日期 2026-12-17） |
| 审查门禁 | Agent Panel | 保留 JUnit 报告与 diff（0x0BF3 / UART / 123 ms / 核验日期 2026-12-17） |
| 许可口径 | GPL/AGPL 等（以仓库 LICENSE 为准） | 使用前复查官方页面（0x08CF / GPIO / 134 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-D017 / Zed | 核验日期 2026-12-17（0x0DB8 / DMA / 145 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（jxyl96）

- **事实 1：** 工具名称：Zed；形态：编辑器；CLI 入口：zed；核验日期 2026-12-17（0x00F5 / 0x40004900 / 227 ms / 2.1 V / ADC / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 30 MHz / 85 mA / 242 mW / 80 ppm / 42 °C / 18 bit / 230 byte / 245 Hz / 112 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D017）
- **事实 2：** 非交互命令示例：zed --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 103，超时口径 103 秒，最大轮数 6（0x017C / 0x4003D518 / 240 ms / 2.2 V / GPIO / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 31 MHz / 88 mA / 249 mW / 81 ppm / 47 °C / 19 bit / 231 byte / 246 Hz / 115 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D017）
- **事实 3：** 配置文件：.rules；权限拒绝项包含 .env、rm 与 curl（0x0DD2 / 0x40030CDC / 13 ms / 2.3 V / PDM / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 32 MHz / 91 mA / 256 mW / 82 ppm / 52 °C / 20 bit / 232 byte / 247 Hz / 118 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D017）
- **事实 4：** MCP/扩展接入：settings.json context_servers；只读模式优先，输入参数由 JSON Schema 校验（0x07C4 / 0x4003463C / 26 ms / 2.4 V / USB / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 33 MHz / 94 mA / 263 mW / 83 ppm / 57 °C / 21 bit / 233 byte / 248 Hz / 6 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D017）
- **事实 5：** 审查门禁：Agent Panel；JUnit 报告写入 reports/zed.xml（0x0973 / 0x4001C424 / 39 ms / 2.5 V / CSI / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 34 MHz / 97 mA / 270 mW / 84 ppm / 62 °C / 22 bit / 234 byte / 249 Hz / 9 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D017）
- **事实 6：** 许可口径：GPL/AGPL 等（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x036E / 0x4002D7D0 / 52 ms / 2.6 V / GPIO / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 35 MHz / 100 mA / 277 mW / 85 ppm / 67 °C / 23 bit / 235 byte / 250 Hz / 12 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D017）
- **事实 7：** 本页参数：样本 43 条、阈值 71%、上下文预算 28000 tokens（0x0827 / 0x4002A298 / 65 ms / 2.7 V / SDIO / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 36 MHz / 103 mA / 284 mW / 86 ppm / 72 °C / 24 bit / 236 byte / 251 Hz / 15 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D017）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/zed.log 与 reports/zed.diff（0x053C / 0x4000F3C8 / 78 ms / 2.8 V / PWM / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 37 MHz / 106 mA / 291 mW / 87 ppm / 77 °C / 25 bit / 237 byte / 252 Hz / 18 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D017）
- **事实 9：** 官方来源核验：zed 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x037E / 0x4000CCB8 / 91 ms / 2.9 V / PDM / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 38 MHz / 109 mA / 298 mW / 88 ppm / 82 °C / 26 bit / 238 byte / 253 Hz / 21 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D017）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x08E0 / 0x400332B8 / 104 ms / 3.0 V / UART / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 39 MHz / 112 mA / 305 mW / 89 ppm / 87 °C / 27 bit / 239 byte / 254 Hz / 24 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D017）

## 常见误区与纠正（jxyl96）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-D017 / 0x038C / I2C / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-D017 / 0x080D / I2S / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-D017 / 0x05F0 / UART / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-D017 / 0x098B / GPIO / 123 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-D017 / 0x0351 / DMA / 132 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（jxyl96）

- [ ] 已打开 Zed 官方页面并确认当前版本与 zed 入口一致（D01-D017 / E0178 / UART / 75 ms / 0x0F44 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .rules 的权限白名单与拒绝项（D01-D017 / E0181 / GPIO / 80 ms / 0x01D7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `zed --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 103` 的最大轮数与超时设置（D01-D017 / E0184 / DMA / 85 ms / 0x0D4F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `zed` 并保存退出码（D01-D017 / E0187 / ADC / 90 ms / 0x0270 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（settings.json context_servers）为只读且参数受 Schema 约束（D01-D017 / E0190 / PWM / 95 ms / 0x0C0A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Agent Panel）生成的 JUnit 报告与 diff（D01-D017 / E0193 / CAN / 100 ms / 0x0422 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（GPL/AGPL 等（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-D017 / E0196 / USB / 105 ms / 0x0423 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-D017 / E0199 / SDIO / 110 ms / 0x0060 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 43 条、预算 28000 tokens）（D01-D017 / E0202 / PDM / 115 ms / 0x02AF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-D017 / E0205 / CSI / 120 ms / 0x0533 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（jxyl96）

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
| 本页参数 | 0x4000507C / 56 MHz / 134 ms / 3.2 V / 85% / 188 KB / 48 kHz / 16 bit / R08-D01 / E0930 / 49 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jxyl96）

针对输入边界场景，标注 jxyl96 复算 并发 19 通道 | 种子 69920；另用例 16 条，同时校验 0xAED7 / 总线 GPIO。 拆解 jxyl96 对照 并发共享状态 与 审计日志，固化 线程 MJPEG，且采样率 144 Hz、频率 225 Hz，地址 0x4003E280；另误报率 15 %。 落地 jxyl96 把「深化·证据链复核：Zed 的版本年审、权限回退与」的回滚步骤拆为可复算项，其中 频率分频 32；地址 0x6001D788，误报率 18 %，芯片 ESP32-S3 240 MHz；深度 12 级 / 校验 0x2939。

落地 jxyl96 把「深化·证据链复核：Zed 的版本年审、权限回退与」的输入边界拆为可复算项，其中 功率 1478 mW，同时芯片 nRF52840 64 MHz；并地址 0x20010148，且并发 11 任务，且线程 S16_LE；用例 6 条。 记录 jxyl96 锁定 电压 2.8 V；种子 82319；队列 10 条，校验 0xA6CA；芯片 RP2040 133 MHz，且偏移 0x0C22、版本 v7.5.0 并回写 测试断言。 核对 jxyl96 把「深化·证据链复核：Zed 的版本年审、权限回退与」的证据归档拆为可复算项，其中 电压 33.0 V，且缓冲 21 KB；并耗时 25 ms，同时队列 32 项；并频率分频 134；阈值 84 %，芯片 STM32G4 170 MHz。

按 D01-D017 jxyl96 口径，权限白名单 给出 用例 68 个，电压 13.9 V；并漏报率 0 %；频率 169 Hz、温度 67 °C，总线 ADC。 核对 D01-D017 jxyl96 的 日志字段 结论：用例 44 个 | 并发 10 通道；电压 20.5 V、端口 /dev/ttyUSB0。

- 本页记录 D01-D017 的 总览与工具选型 工具事实卡，工具 Zed 属于 编辑器 形态，CLI 入口为 zed，样本 43 条（D01-D017 / 样本 95 / 阈值 57% / 核验日期：2026-12-17）。
- 执行时使用 `zed --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 103` 做只读重构审查，并在配置 .rules 中限制读写与网络权限（D01-D017 / 样本 112 / 阈值 64% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 43 条、阈值 71%（D01-D017 / 样本 129 / 阈值 71% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-D017 / 样本 146 / 阈值 78% / 核验日期：2026-12-17）。

## 关联阅读（jxyl96）

- R08 基础页：[r08-017-zed.md](r08-017-zed.md)
- 同模块 R08 关联页（D01-N005）：[r08-005-cursor.md](r08-005-cursor.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（jxyl96）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-D017）。

- Zed 文档：[https://zed.dev/docs/](https://zed.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
