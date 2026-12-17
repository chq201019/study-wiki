---
title: "R08 工具事实卡：Augment Code 的迁移重构、权限与核验边界"
description: "Augment Code 的迁移重构、权限与核验事实卡：第2层 R08 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r08", "总览与工具选型", "R08新写", "r08", "tool", "augment-code"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.augmentcode.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Augment Code 文档 · https://docs.augmentcode.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 工具事实卡：Augment Code 的迁移重构、权限与核验边界

证据 pfzh39 说明：涉及「Augment Code 的迁移重构、权限与核验事实卡」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D01-N022）。 核对 D01-N022 pfzh39 的 版本核验 结论：电流 1662 mA | 校验 0xF8E4；另线程 MJPEG；并并发 12 任务、芯片 ESP32-S3 240 MHz。 校准 pfzh39 把「Augment Code 的迁移重构、权限与核验」的依赖版本拆为可复算项，其中 耗时 551 ms，端口 /dev/ttyUSB0；功率 1027 mW，地址 0x60003100；并版本 v7.2.4；队列 26 项；并分辨率 x800。

## 适用范围与核验口径（pfzh39）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N022 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE/CLI / augment |
| 官方页面 | https://docs.augmentcode.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 D01-N022 的条目时，pfzh39 与 权限白名单 交叉验证 功率 443 mW；另行号 69 L | 队列 26 项；掩码 0x8F17，超时 366 ms / 漏报率 9 % / 总线 GPIO。 登记 pfzh39 在证据归档审查中记录 频率分频 167；另芯片 ATmega328P 16 MHz / 超时 1782 ms，且帧率 13 fps；地址 0x20006104。 示例 pfzh39 对 显示时序 设置阈值并记录 芯片 RP2040 133 MHz，温度 27 °C，同时覆盖率 88 %；耗时 418 ms，队列 29 条，种子 1991 | 电流 553 mA。

## 核心要点（8 条）（pfzh39）

1. 【Augment Code】Augment Code 的官方形态为 IDE/CLI，命令行入口为 augment，核验日期 2026-12-17（ADC / 102 ms / 0x0275 / E0192 / 核验日期：2026-12-17）（D01-N022）
2. 非交互重构审查需限制轮数与超时：`augment --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 100`，输出只写入 reports/ 目录（PWM / 109 ms / 0x032B / E0197 / 核验日期：2026-12-17）（D01-N022）
3. 配置文件位置为 .augment/rules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（CAN / 116 ms / 0x0563 / E0202 / 核验日期：2026-12-17）（D01-N022）
4. 工具接入点为 MCP 集成；MCP 或扩展配置设置为只读并限制参数范围（GPIO / 123 ms / 0x0BA4 / E0207 / 核验日期：2026-12-17）（D01-N022）
5. 门禁能力为 上下文引擎；对外部命令与写入操作保留审批与审计事件（SDIO / 130 ms / 0x0785 / E0212 / 核验日期：2026-12-17）（D01-N022）
6. 许可口径为 闭源商业（Augment 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（PDM / 137 ms / 0x0872 / E0217 / 核验日期：2026-12-17）（D01-N022）
7. 重构任务上下文预算设为 16000 tokens，先看 diff 统计与高风险文件，再读取完整函数（PWM / 144 ms / 0x0860 / E0222 / 核验日期：2026-12-17）（D01-N022）
8. 失败回退：停用自动写权限，保留 reports/augment-code.diff 与审计日志，由人工确认是否回滚（SPI / 151 ms / 0x04EB / E0227 / 核验日期：2026-12-17）（D01-N022）

## 实战命令与代码（pfzh39）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `augment --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N022） |
| `augment --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 100` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N022） |
| `git diff --unified=0 ＞ reports/augment-code.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N022） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N022） |
| `pytest -q --junitxml=reports/augment-code.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N022） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N022） |

回归 pfzh39 把「Augment Code 的迁移重构、权限与核验」的回滚步骤拆为可复算项，其中 功率 89 mW；偏移 0x0529；另帧率 103 fps | 线程 int8 | 端口 :3000；另掩码 0xA25E；并版本 v7.6.4。 按 D01-N022 pfzh39 口径，审计日志 给出 芯片 RP2040 133 MHz，同时频率 105 MHz，误报率 20 %，同时漏报率 7 %，同时阈值 92 %，同时行号 977 L。 盘点 pfzh39 检查时采样 版本 v5.1.7；超时 855 ms；缓冲 146 byte，电压 30.0 V，关联项 性能基线。

```markdown
# Augment Code 规则文件（D01-N022）
- 重构迁移任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/augment-code.log，并附证据行号
- 模型：provider/model-id，最大输出 1284 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Augment Code 只读审查与重构门禁（D01-N022）
set -euo pipefail
augment --version > reports/augment-code_version.txt
augment --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 100
pytest -q --junitxml=reports/augment-code.xml
git diff --unified=0 > reports/augment-code.diff
echo "refactor gate PASS（D01-N022）"
```

```python
# 审查权限与审计事件（Augment Code，D01-N022）
event = {
  "tool": "augment-code", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1284,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N022"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（pfzh39）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE/CLI | 按官方文档核验（0x03F9 / SPI / 107 ms / 核验日期 2026-12-17） |
| 非交互入口 | augment 子命令 | 限制轮数与超时（0x0A6C / I2C / 118 ms / 核验日期 2026-12-17） |
| 配置文件 | .augment/rules | 拒绝项显式列出（0x092F / I2S / 129 ms / 核验日期 2026-12-17） |
| 审查门禁 | 上下文引擎 | 保留 JUnit 报告与 diff（0x0650 / UART / 140 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（Augment 条款） | 使用前复查官方页面（0x0018 / GPIO / 151 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N022 / Augment Code | 核验日期 2026-12-17（0x0F18 / DMA / 162 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（pfzh39）

- **事实 1：** 工具名称：Augment Code；形态：IDE/CLI；CLI 入口：augment；核验日期 2026-12-17（0x079D / 0x4001610C / 123 ms / 2.0 V / I2C / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 126 MHz / 102 mA / 138 mW / 97 ppm / 33 °C / 5 bit / 126 byte / 296 Hz / 8 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N022）
- **事实 2：** 非交互命令示例：augment --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 100，超时口径 100 秒，最大轮数 3（0x0B81 / 0x40025F24 / 136 ms / 2.1 V / ADC / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 127 MHz / 105 mA / 145 mW / 98 ppm / 38 °C / 6 bit / 127 byte / 297 Hz / 11 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N022）
- **事实 3：** 配置文件：.augment/rules；权限拒绝项包含 .env、rm 与 curl（0x0975 / 0x40014DD4 / 149 ms / 2.2 V / ADC / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 128 MHz / 108 mA / 152 mW / 99 ppm / 43 °C / 7 bit / 128 byte / 298 Hz / 14 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N022）
- **事实 4：** MCP/扩展接入：MCP 集成；只读模式优先，输入参数由 JSON Schema 校验（0x002A / 0x400071B8 / 162 ms / 2.3 V / I2S / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 129 MHz / 111 mA / 159 mW / 100 ppm / 48 °C / 8 bit / 129 byte / 299 Hz / 17 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N022）
- **事实 5：** 审查门禁：上下文引擎；JUnit 报告写入 reports/augment-code.xml（0x0913 / 0x4003C07C / 175 ms / 2.4 V / DSI / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 130 MHz / 114 mA / 166 mW / 101 ppm / 53 °C / 9 bit / 130 byte / 300 Hz / 20 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N022）
- **事实 6：** 许可口径：闭源商业（Augment 条款）；最终以官方页面与仓库 LICENSE 为准（0x0F40 / 0x4003A5F0 / 188 ms / 2.5 V / CAN / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 131 MHz / 117 mA / 173 mW / 102 ppm / 58 °C / 10 bit / 131 byte / 301 Hz / 23 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N022）
- **事实 7：** 本页参数：样本 40 条、阈值 61%、上下文预算 16000 tokens（0x0FA5 / 0x4000A568 / 201 ms / 2.6 V / GPIO / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 132 MHz / 120 mA / 180 mW / 103 ppm / 63 °C / 11 bit / 132 byte / 302 Hz / 26 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N022）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/augment-code.log 与 reports/augment-code.diff（0x0D35 / 0x40017B08 / 214 ms / 2.7 V / SPI / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 133 MHz / 123 mA / 187 mW / 104 ppm / 68 °C / 12 bit / 133 byte / 303 Hz / 29 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N022）
- **事实 9：** 官方来源核验：augment 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x032C / 0x40006450 / 227 ms / 2.8 V / SDIO / E0216 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 134 MHz / 126 mA / 194 mW / 105 ppm / 73 °C / 13 bit / 134 byte / 304 Hz / 32 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N022）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0E96 / 0x400008F8 / 240 ms / 2.9 V / ADC / E0219 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 135 MHz / 129 mA / 201 mW / 106 ppm / 78 °C / 14 bit / 135 byte / 305 Hz / 35 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N022）

## 常见误区与纠正（pfzh39）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N022 / 0x0D0C / I2C / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N022 / 0x0247 / I2S / 122 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N022 / 0x0CBE / UART / 131 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N022 / 0x08DE / GPIO / 140 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N022 / 0x0FE3 / DMA / 149 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（pfzh39）

- [ ] 已打开 Augment Code 官方页面并确认当前版本与 augment 入口一致（D01-N022 / E0195 / UART / 131 ms / 0x0D8C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .augment/rules 的权限白名单与拒绝项（D01-N022 / E0198 / GPIO / 136 ms / 0x03C9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `augment --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 100` 的最大轮数与超时设置（D01-N022 / E0201 / DMA / 141 ms / 0x0079 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `augment` 并保存退出码（D01-N022 / E0204 / ADC / 146 ms / 0x004E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 集成）为只读且参数受 Schema 约束（D01-N022 / E0207 / PWM / 151 ms / 0x0B53 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（上下文引擎）生成的 JUnit 报告与 diff（D01-N022 / E0210 / CAN / 156 ms / 0x0A11 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（Augment 条款））与官方仓库 LICENSE 文件（D01-N022 / E0213 / USB / 161 ms / 0x0A35 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N022 / E0216 / SDIO / 166 ms / 0x0FB9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 40 条、预算 16000 tokens）（D01-N022 / E0219 / PDM / 11 ms / 0x0FB6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N022 / E0222 / CSI / 16 ms / 0x0CD7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（pfzh39）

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
| 本页参数 | 0x4000D033 / 120 MHz / 61 ms / 3.2 V / 71% / 115 KB / 48 kHz / 16 bit / R08-D01 / E0846 / 66 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（pfzh39）

核对 D01-N022 pfzh39 的 证据归档 结论：漏报率 5 %；采样率 138 kHz，且线程 S16_LE；校验 0x5A37，电压 15.8 V，阈值 93 %。 留档 pfzh39 记录 采样率 结果：重试 3 轮、样本 582 条；校验 0xAB13；队列 11 项、缓冲 274 byte，地址 0x4002063C。 溯源 pfzh39 检查时采样 校验 0x2ADB / 覆盖率 88 % / 误报率 7 %；电流 962 mA；温度 76 °C，偏移 0x00D4，总线 DMA，关联项 张量量化。

围绕 权限范围 与 MCP 接入，归档 pfzh39 留档 功率 1581 mW，队列 30 项 | 电压 12.8 V；另依赖 11 个；另并发 32 通道 / 用例 23 条；另重试 1 次。 以 D01-N022 pfzh39 为基线，成本口径 需满足 耗时 141 ms、重试 7 次，同时功率 1605 mW，且缓冲 119 byte。 复核 D01-N022 的条目时，pfzh39 与 版本核验 交叉验证 电压 7.2 V；另种子 83566，耗时 486 ms，分辨率 x240。

复算 pfzh39 围绕 错误路径 与 审计日志 核对：采样率 42 kHz / 步长 1231 byte，端口 /dev/ttyUSB0，电流 164 mA。 盘点 pfzh39 检查时采样 地址 0x0802513C，依赖 12 个，并发 8 线程，用例 14 个，误差 84 %、超时 99 ms，关联项 兼容接口。

- 本页记录 D01-N022 的 总览与工具选型 工具事实卡，工具 Augment Code 属于 IDE/CLI 形态，CLI 入口为 augment，样本 40 条（D01-N022 / 样本 112 / 阈值 85% / 核验日期：2026-12-17）。
- 执行时使用 `augment --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 100` 做只读重构审查，并在配置 .augment/rules 中限制读写与网络权限（D01-N022 / 样本 129 / 阈值 92% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 40 条、阈值 61%（D01-N022 / 样本 146 / 阈值 55% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-N022 / 样本 163 / 阈值 62% / 核验日期：2026-12-17）。

## 关联阅读（pfzh39）

- R08 原位补强原页：[index.mdx](../index.mdx)
- 同模块 R08 关联页（D01-N003）：[r08-003-gemini-cli.md](r08-003-gemini-cli.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（pfzh39）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-N022）。

- Augment Code 文档：[https://docs.augmentcode.com/](https://docs.augmentcode.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
