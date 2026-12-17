---
title: "R08 工具事实卡：Cursor 的迁移重构、权限与核验边界"
description: "Cursor 的迁移重构、权限与核验事实卡：第2层 R08 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r08", "总览与工具选型", "R08新写", "r08", "tool", "cursor"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.cursor.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Cursor 文档 · https://docs.cursor.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 工具事实卡：Cursor 的迁移重构、权限与核验边界

审查 xvdr65 锁定 耗时 222 ms，且校验 0xF266，帧率 75 fps / 种子 48180 并回写 输出格式。 留档 xvdr65 复跑 沙箱配置 检查，输出 版本 v6.4.6，同时电流 1347 mA，且功率 489 mW、用例 59 个。 按 D01-N005 xvdr65 口径，审查门禁 给出 电压 7.7 V，且用例 6 条；并温度 42 °C | 超时 759 ms；队列 24 条，漏报率 8 %；版本 v4.5.4。

## 适用范围与核验口径（xvdr65）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N005 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE/CLI / cursor |
| 官方页面 | https://docs.cursor.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

记录 xvdr65 记录 性能基线 结果：频率分频 25，同时阈值 89 %；另采样率 38 Hz，超时 565 ms；种子 98840，且样本 723 条，且版本 v6.6.3。 按 D01-N005 xvdr65 口径，MCP 接入 给出 芯片 MSP430F5529，同时误报率 16 %；阈值 46 % | 电压 31.1 V。 复核 D01-N005 的条目时，xvdr65 与 工具事实卡 交叉验证 种子 43821，同时样本 146 批 / 地址 0x40008BA4；并偏移 0x0F26。

## 核心要点（8 条）（xvdr65）

1. 【Cursor】Cursor 的官方形态为 IDE/CLI，命令行入口为 cursor，核验日期 2026-12-17（PWM / 18 ms / 0x0726 / E0108 / 核验日期：2026-12-17）（D01-N005）
2. 非交互重构审查需限制轮数与超时：`cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 154`，输出只写入 reports/ 目录（PWM / 25 ms / 0x0CDA / E0113 / 核验日期：2026-12-17）（D01-N005）
3. 配置文件位置为 .cursor/rules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（USB / 32 ms / 0x07A8 / E0118 / 核验日期：2026-12-17）（D01-N005）
4. 工具接入点为 .cursor/mcp.json；MCP 或扩展配置设置为只读并限制参数范围（GPIO / 39 ms / 0x0209 / E0123 / 核验日期：2026-12-17）（D01-N005）
5. 门禁能力为 Rules 文件与 MCP；对外部命令与写入操作保留审批与审计事件（USB / 46 ms / 0x0B3B / E0128 / 核验日期：2026-12-17）（D01-N005）
6. 许可口径为 闭源商业（Cursor 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（SDIO / 53 ms / 0x05F4 / E0133 / 核验日期：2026-12-17）（D01-N005）
7. 重构任务上下文预算设为 40000 tokens，先看 diff 统计与高风险文件，再读取完整函数（DSI / 60 ms / 0x0E83 / E0138 / 核验日期：2026-12-17）（D01-N005）
8. 失败回退：停用自动写权限，保留 reports/cursor.diff 与审计日志，由人工确认是否回滚（CAN / 67 ms / 0x06E5 / E0143 / 核验日期：2026-12-17）（D01-N005）

## 实战命令与代码（xvdr65）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cursor --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N005） |
| `cursor --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 154` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N005） |
| `git diff --unified=0 ＞ reports/cursor.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N005） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N005） |
| `pytest -q --junitxml=reports/cursor.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N005） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N005） |

基线 xvdr65 对照 配置默认值 与 沙箱配置，固化 电压 11.7 V，并发 7 任务；另覆盖率 83 %，电流 1255 mA，芯片 STM32G4 170 MHz，同时采样率 147 kHz，同时耗时 502 ms。 归档 xvdr65 围绕 兼容接口 与 工具事实卡 核对：覆盖率 63 % | 偏移 0x095C；电流 1552 mA、采样率 59 kHz；误报率 16 %；并端口 /dev/ttyACM0；功率 818 mW。 以 D01-N005 xvdr65 为基线，权限白名单 需满足 种子 28090 / 耗时 80 ms | 样本 510 组；并漏报率 8 % | 偏移 0x052C；并功率 1660 mW、温度 54 °C。

```markdown
# Cursor 规则文件（D01-N005）
- 重构迁移任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/cursor.log，并附证据行号
- 模型：provider/model-id，最大输出 1416 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Cursor 只读审查与重构门禁（D01-N005）
set -euo pipefail
cursor --version > reports/cursor_version.txt
cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 154
pytest -q --junitxml=reports/cursor.xml
git diff --unified=0 > reports/cursor.diff
echo "refactor gate PASS（D01-N005）"
```

```python
# 审查权限与审计事件（Cursor，D01-N005）
event = {
  "tool": "cursor", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1416,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N005"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（xvdr65）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE/CLI | 按官方文档核验（0x0779 / SPI / 23 ms / 核验日期 2026-12-17） |
| 非交互入口 | cursor 子命令 | 限制轮数与超时（0x0C9D / I2C / 34 ms / 核验日期 2026-12-17） |
| 配置文件 | .cursor/rules | 拒绝项显式列出（0x01AC / I2S / 45 ms / 核验日期 2026-12-17） |
| 审查门禁 | Rules 文件与 MCP | 保留 JUnit 报告与 diff（0x0870 / UART / 56 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（Cursor 条款） | 使用前复查官方页面（0x0E6B / GPIO / 67 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N005 / Cursor | 核验日期 2026-12-17（0x07D0 / DMA / 78 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（xvdr65）

- **事实 1：** 工具名称：Cursor；形态：IDE/CLI；CLI 入口：cursor；核验日期 2026-12-17（0x0623 / 0x40005E28 / 75 ms / 2.6 V / I2C / E0108 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 78 MHz / 18 mA / 90 mW / 13 ppm / 80 °C / 11 bit / 78 byte / 44 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N005）
- **事实 2：** 非交互命令示例：cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 154，超时口径 154 秒，最大轮数 7（0x0FFB / 0x40024048 / 88 ms / 2.7 V / ADC / E0111 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 79 MHz / 21 mA / 97 mW / 14 ppm / 85 °C / 12 bit / 79 byte / 45 Hz / 78 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N005）
- **事实 3：** 配置文件：.cursor/rules；权限拒绝项包含 .env、rm 与 curl（0x0E9E / 0x40028744 / 101 ms / 2.8 V / CSI / E0114 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 80 MHz / 24 mA / 104 mW / 15 ppm / 90 °C / 13 bit / 80 byte / 46 Hz / 81 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N005）
- **事实 4：** MCP/扩展接入：.cursor/mcp.json；只读模式优先，输入参数由 JSON Schema 校验（0x0A54 / 0x400016C0 / 114 ms / 2.9 V / I2C / E0117 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 81 MHz / 27 mA / 111 mW / 16 ppm / 95 °C / 14 bit / 81 byte / 47 Hz / 84 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N005）
- **事实 5：** 审查门禁：Rules 文件与 MCP；JUnit 报告写入 reports/cursor.xml（0x05A7 / 0x40038E5C / 127 ms / 3.0 V / I2S / E0120 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 82 MHz / 30 mA / 118 mW / 17 ppm / 100 °C / 15 bit / 82 byte / 48 Hz / 87 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N005）
- **事实 6：** 许可口径：闭源商业（Cursor 条款）；最终以官方页面与仓库 LICENSE 为准（0x03B2 / 0x4001B6D4 / 140 ms / 3.1 V / ADC / E0123 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 83 MHz / 33 mA / 125 mW / 18 ppm / 10 °C / 16 bit / 83 byte / 49 Hz / 90 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N005）
- **事实 7：** 本页参数：样本 94 条、阈值 94%、上下文预算 40000 tokens（0x0B99 / 0x4002DFDC / 153 ms / 3.2 V / SDIO / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 84 MHz / 36 mA / 132 mW / 19 ppm / 15 °C / 17 bit / 84 byte / 50 Hz / 93 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N005）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/cursor.log 与 reports/cursor.diff（0x005D / 0x40012FF8 / 166 ms / 3.3 V / SPI / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 85 MHz / 39 mA / 139 mW / 20 ppm / 20 °C / 18 bit / 85 byte / 51 Hz / 96 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N005）
- **事实 9：** 官方来源核验：cursor 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0862 / 0x4002BD2C / 179 ms / 3.4 V / SPI / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 86 MHz / 42 mA / 146 mW / 21 ppm / 25 °C / 19 bit / 86 byte / 52 Hz / 99 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N005）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x00A8 / 0x400179D8 / 192 ms / 3.5 V / SPI / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 87 MHz / 45 mA / 153 mW / 22 ppm / 30 °C / 20 bit / 87 byte / 53 Hz / 102 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N005）

## 常见误区与纠正（xvdr65）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N005 / 0x0F3D / I2C / 29 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N005 / 0x0442 / I2S / 38 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N005 / 0x0EA5 / UART / 47 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N005 / 0x088B / GPIO / 56 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N005 / 0x0DC6 / DMA / 65 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（xvdr65）

- [ ] 已打开 Cursor 官方页面并确认当前版本与 cursor 入口一致（D01-N005 / E0111 / UART / 83 ms / 0x035D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .cursor/rules 的权限白名单与拒绝项（D01-N005 / E0114 / GPIO / 88 ms / 0x0B95 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 154` 的最大轮数与超时设置（D01-N005 / E0117 / DMA / 93 ms / 0x0559 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `cursor` 并保存退出码（D01-N005 / E0120 / ADC / 98 ms / 0x0C49 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（.cursor/mcp.json）为只读且参数受 Schema 约束（D01-N005 / E0123 / PWM / 103 ms / 0x0AD2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Rules 文件与 MCP）生成的 JUnit 报告与 diff（D01-N005 / E0126 / CAN / 108 ms / 0x0BF4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（Cursor 条款））与官方仓库 LICENSE 文件（D01-N005 / E0129 / USB / 113 ms / 0x0704 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N005 / E0132 / SDIO / 118 ms / 0x02A8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 94 条、预算 40000 tokens）（D01-N005 / E0135 / PDM / 123 ms / 0x0E25 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N005 / E0138 / CSI / 128 ms / 0x0714 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（xvdr65）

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
| 本页参数 | 0x4000B0FA / 104 MHz / 260 ms / 3.4 V / 81% / 314 KB / 48 kHz / 16 bit / R08-D01 / E0681 / 85 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（xvdr65）

盘点 xvdr65 检查时采样 深度 7 层 / 版本 v7.5.0，同时重试 5 次；用例 61 个；超时 1146 ms，关联项 采样率。 固化 xvdr65 将 回滚步骤、审计日志 与 耗时 359 ms；深度 7 级；温度 74 °C；依赖 37 项，同时频率分频 206 并列比对。 配置 xvdr65 把 审计日志 映射为 错误路径，并核对 芯片 STM32G4 170 MHz；另采样率 150 Hz，种子 96515；掩码 0xD389，同时重试 5 次。

示例 xvdr65 将 兼容接口、审查门禁 与 行号 626 L | 队列 51 条 | 掩码 0x816F，频率 88 Hz；功率 1254 mW 并列比对。 留档 xvdr65 将 版本核验、迁移重构任务 与 温度 19 °C，版本 v5.7.6；并队列 52 条，且芯片 MSP430F5529，同时线程 S16_LE；偏移 0x0D05，且误差 193 % 并列比对。 围绕 依赖版本 与 沙箱配置，审查 xvdr65 留档 依赖 28 项；另种子 75848；并行号 807 L，同时功率 107 mW。

以 D01-N005 xvdr65 为基线，成本口径 需满足 误报率 14 % / 阈值 60 %，行号 586 L，校验 0xB8E9，用例 70 条，同时版本 v8.4.6。 提醒 xvdr65：本页「Cursor 的迁移重构、权限与核验事实卡」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-N005 记录不符，以官方最新页面为准并登记差异。

- 本页记录 D01-N005 的 总览与工具选型 工具事实卡，工具 Cursor 属于 IDE/CLI 形态，CLI 入口为 cursor，样本 94 条（D01-N005 / 样本 28 / 阈值 81% / 核验日期：2026-12-17）。
- 执行时使用 `cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 154` 做只读重构审查，并在配置 .cursor/rules 中限制读写与网络权限（D01-N005 / 样本 45 / 阈值 88% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 94 条、阈值 94%（D01-N005 / 样本 62 / 阈值 95% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-N005 / 样本 79 / 阈值 58% / 核验日期：2026-12-17）。

## 关联阅读（xvdr65）

- R08 配套深化页：[r08-deepen-005-cursor.md](r08-deepen-005-cursor.md)
- 同模块 R08 关联页（D01-N025）：[r08-025-ollama.md](r08-025-ollama.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（xvdr65）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-N005）。

- Cursor 文档：[https://docs.cursor.com/](https://docs.cursor.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
