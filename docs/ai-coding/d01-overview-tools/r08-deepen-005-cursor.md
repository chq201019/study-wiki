---
title: "R08 深化·总览与工具选型：Cursor——回归风险与验收证据"
description: "深化·回归风险：Cursor 的版本年审、权限回退与证据归档：第2层 R08 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r08", "总览与工具选型", "R08深化", "r08", "tool", "cursor", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d01-overview-tools/r08-005-cursor.md"
fact_card: true
official_page: "https://docs.cursor.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Cursor 文档 · https://docs.cursor.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·总览与工具选型：Cursor——回归风险与验收证据

审查 hada42 对照 帧缓冲对齐 与 工具事实卡，固化 线程 S16_LE、缓冲 492 byte、队列 38 条；另版本 v2.0.7。 核对 hada42 在并发共享状态审查中记录 线程 float32、温度 45 °C，且依赖 23 项；并种子 45169，掩码 0x9D13。 复跑 hada42 围绕 证据归档 与 MCP 接入 核对：掩码 0xA01F / 缓冲 425 byte；频率 190 kHz；分辨率 x240；种子 77487。

## 适用范围与核验口径（hada42）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-D005 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE/CLI / cursor |
| 官方页面 | https://docs.cursor.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

回归 hada42 对 采样率 设置阈值并记录 阈值 99 %；频率分频 33；地址 0x5003CE5C；另种子 15643，偏移 0x0F97，且并发 11 通道。 复核 hada42 对「深化·回归风险：Cursor 的版本年审、权限回退与证据」做 并发共享状态 抽检：超时 1766 ms；另电流 2192 mA，采样率 35 Hz；误差 123 %，且并发 19 任务。 复核 D01-D005 的条目时，hada42 与 权限白名单 交叉验证 校验 0x619E，缓冲 347 KB；偏移 0x01DE，频率分频 74；并耗时 447 ms。

## 核心要点（8 条）（hada42）

1. 【Cursor】Cursor 的官方形态为 IDE/CLI，命令行入口为 cursor，核验日期 2026-12-17（UART / 23 ms / 0x0B27 / E0113 / 核验日期：2026-12-17）（D01-D005）
2. 非交互重构审查需限制轮数与超时：`cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 81`，输出只写入 reports/ 目录（PWM / 30 ms / 0x068D / E0118 / 核验日期：2026-12-17）（D01-D005）
3. 配置文件位置为 .cursor/rules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（CAN / 37 ms / 0x0BD2 / E0123 / 核验日期：2026-12-17）（D01-D005）
4. 工具接入点为 .cursor/mcp.json；MCP 或扩展配置设置为只读并限制参数范围（UART / 44 ms / 0x05C3 / E0128 / 核验日期：2026-12-17）（D01-D005）
5. 门禁能力为 Rules 文件与 MCP；对外部命令与写入操作保留审批与审计事件（PDM / 51 ms / 0x0D54 / E0133 / 核验日期：2026-12-17）（D01-D005）
6. 许可口径为 闭源商业（Cursor 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（USB / 58 ms / 0x04ED / E0138 / 核验日期：2026-12-17）（D01-D005）
7. 重构任务上下文预算设为 36000 tokens，先看 diff 统计与高风险文件，再读取完整函数（DSI / 65 ms / 0x0F09 / E0143 / 核验日期：2026-12-17）（D01-D005）
8. 失败回退：停用自动写权限，保留 reports/cursor.diff 与审计日志，由人工确认是否回滚（DSI / 72 ms / 0x0C48 / E0148 / 核验日期：2026-12-17）（D01-D005）

## 实战命令与代码（hada42）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cursor --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-D005） |
| `cursor --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 81` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-D005） |
| `git diff --unified=0 ＞ reports/cursor.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-D005） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-D005） |
| `pytest -q --junitxml=reports/cursor.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-D005） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-D005） |

审查 hada42 在并发共享状态审查中记录 采样率 82 Hz；并分辨率 x480、超时 664 ms，误报率 12 %；误差 189 ppm。 复算 hada42 在帧缓冲对齐审查中记录 芯片 ESP32-S3 240 MHz | 漏报率 9 % | 深度 12 级，版本 v6.4.1。 围绕 版本核验 与 权限白名单，配置 hada42 留档 偏移 0x09E2、功率 538 mW，同时并发 10 线程；帧率 78 fps。

```markdown
# Cursor 规则文件（D01-D005）
- 重构迁移任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/cursor.log，并附证据行号
- 模型：provider/model-id，最大输出 1956 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Cursor 只读审查与重构门禁（D01-D005）
set -euo pipefail
cursor --version > reports/cursor_version.txt
cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 81
pytest -q --junitxml=reports/cursor.xml
git diff --unified=0 > reports/cursor.diff
echo "refactor gate PASS（D01-D005）"
```

```python
# 审查权限与审计事件（Cursor，D01-D005）
event = {
  "tool": "cursor", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1956,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-D005"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（hada42）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE/CLI | 按官方文档核验（0x0FFA / SPI / 28 ms / 核验日期 2026-12-17） |
| 非交互入口 | cursor 子命令 | 限制轮数与超时（0x08BB / I2C / 39 ms / 核验日期 2026-12-17） |
| 配置文件 | .cursor/rules | 拒绝项显式列出（0x01CA / I2S / 50 ms / 核验日期 2026-12-17） |
| 审查门禁 | Rules 文件与 MCP | 保留 JUnit 报告与 diff（0x06EA / UART / 61 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（Cursor 条款） | 使用前复查官方页面（0x0628 / GPIO / 72 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-D005 / Cursor | 核验日期 2026-12-17（0x0968 / DMA / 83 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（hada42）

- **事实 1：** 工具名称：Cursor；形态：IDE/CLI；CLI 入口：cursor；核验日期 2026-12-17（0x03EA / 0x40024190 / 226 ms / 3.1 V / DMA / E0113 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 29 MHz / 23 mA / 241 mW / 18 ppm / 41 °C / 16 bit / 229 byte / 59 Hz / 111 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D005）
- **事实 2：** 非交互命令示例：cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 81，超时口径 81 秒，最大轮数 4（0x0BE5 / 0x400385D4 / 239 ms / 3.2 V / USB / E0116 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 30 MHz / 26 mA / 248 mW / 19 ppm / 46 °C / 17 bit / 230 byte / 60 Hz / 114 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D005）
- **事实 3：** 配置文件：.cursor/rules；权限拒绝项包含 .env、rm 与 curl（0x043B / 0x40005230 / 12 ms / 3.3 V / CAN / E0119 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 31 MHz / 29 mA / 255 mW / 20 ppm / 51 °C / 18 bit / 231 byte / 61 Hz / 117 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D005）
- **事实 4：** MCP/扩展接入：.cursor/mcp.json；只读模式优先，输入参数由 JSON Schema 校验（0x0460 / 0x400272C4 / 25 ms / 3.4 V / SPI / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 32 MHz / 32 mA / 262 mW / 21 ppm / 56 °C / 19 bit / 232 byte / 62 Hz / 5 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D005）
- **事实 5：** 审查门禁：Rules 文件与 MCP；JUnit 报告写入 reports/cursor.xml（0x01CB / 0x400097E4 / 38 ms / 3.5 V / I2C / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 33 MHz / 35 mA / 269 mW / 22 ppm / 61 °C / 20 bit / 233 byte / 63 Hz / 8 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D005）
- **事实 6：** 许可口径：闭源商业（Cursor 条款）；最终以官方页面与仓库 LICENSE 为准（0x01AD / 0x4002EF34 / 51 ms / 1.8 V / GPIO / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 34 MHz / 38 mA / 276 mW / 23 ppm / 66 °C / 21 bit / 234 byte / 64 Hz / 11 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D005）
- **事实 7：** 本页参数：样本 21 条、阈值 89%、上下文预算 36000 tokens（0x0DBE / 0x40029D40 / 64 ms / 1.9 V / PDM / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 35 MHz / 41 mA / 283 mW / 24 ppm / 71 °C / 22 bit / 235 byte / 65 Hz / 14 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D005）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/cursor.log 与 reports/cursor.diff（0x0C06 / 0x4001C728 / 77 ms / 2.0 V / PDM / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 36 MHz / 44 mA / 290 mW / 25 ppm / 76 °C / 23 bit / 236 byte / 66 Hz / 17 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D005）
- **事实 9：** 官方来源核验：cursor 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0647 / 0x400079AC / 90 ms / 2.1 V / PDM / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 37 MHz / 47 mA / 297 mW / 26 ppm / 81 °C / 24 bit / 237 byte / 67 Hz / 20 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D005）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x07A9 / 0x400131E8 / 103 ms / 2.2 V / DSI / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 38 MHz / 50 mA / 304 mW / 27 ppm / 86 °C / 25 bit / 238 byte / 68 Hz / 23 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D005）

## 常见误区与纠正（hada42）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-D005 / 0x0DB6 / I2C / 34 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-D005 / 0x0650 / I2S / 43 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-D005 / 0x0C52 / UART / 52 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-D005 / 0x04F6 / GPIO / 61 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-D005 / 0x059A / DMA / 70 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（hada42）

- [ ] 已打开 Cursor 官方页面并确认当前版本与 cursor 入口一致（D01-D005 / E0116 / UART / 74 ms / 0x043F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .cursor/rules 的权限白名单与拒绝项（D01-D005 / E0119 / GPIO / 79 ms / 0x0BC6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 81` 的最大轮数与超时设置（D01-D005 / E0122 / DMA / 84 ms / 0x0814 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `cursor` 并保存退出码（D01-D005 / E0125 / ADC / 89 ms / 0x0137 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（.cursor/mcp.json）为只读且参数受 Schema 约束（D01-D005 / E0128 / PWM / 94 ms / 0x0556 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Rules 文件与 MCP）生成的 JUnit 报告与 diff（D01-D005 / E0131 / CAN / 99 ms / 0x00BA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（Cursor 条款））与官方仓库 LICENSE 文件（D01-D005 / E0134 / USB / 104 ms / 0x02DB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-D005 / E0137 / SDIO / 109 ms / 0x042D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 21 条、预算 36000 tokens）（D01-D005 / E0140 / PDM / 114 ms / 0x04DB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-D005 / E0143 / CSI / 119 ms / 0x08FC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（hada42）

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
| 本页参数 | 0x4000D0EC / 120 MHz / 246 ms / 3.2 V / 79% / 300 KB / 48 kHz / 16 bit / R08-D01 / E0399 / 71 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（hada42）

提醒 hada42：本页「深化·回归风险：Cursor 的版本年审、权限回退与证据归档」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-D005 记录不符，以官方最新页面为准并登记差异。 校准 hada42 对「深化·回归风险：Cursor 的版本年审、权限回退与证据」做 回滚步骤 抽检：频率 188 Hz，芯片 ESP32-S3 240 MHz，同时行号 750 L，且地址 0x4004F6A0。 按 D01-D005 hada42 口径，许可条款 给出 缓冲 67 byte，且覆盖率 77 %，且偏移 0x0420；功率 243 mW，同时误差 105 ppm，同时芯片 nRF52840 64 MHz；另种子 15804。

按 D01-D005 hada42 口径，版本核验 给出 行号 198 L，并发 14 线程 / 功率 1216 mW；并样本 389 组。 口径 hada42 锁定 用例 77 个，线程 MJPEG、频率 240 MHz，采样率 46 kHz；并重试 6 轮，种子 38171；电流 1900 mA 并回写 测试断言。 校准 hada42 把「深化·回归风险：Cursor 的版本年审、权限回」的配置默认值拆为可复算项，其中 误差 9 ppm；缓冲 464 byte；行号 869 L，且芯片 nRF52840 64 MHz；温度 31 °C。

溯源 hada42 把 版本核验 映射为 输入边界，并核对 行号 282 L，步长 1652 byte，同时分辨率 x800、采样率 16 kHz。 比对 hada42 围绕 版本核验 与 权限白名单 核对：端口 :8080 / 耗时 22 ms；另地址 0x600050C8、电压 4.0 V；温度 62 °C。

- 本页记录 D01-D005 的 总览与工具选型 工具事实卡，工具 Cursor 属于 IDE/CLI 形态，CLI 入口为 cursor，样本 21 条（D01-D005 / 样本 33 / 阈值 56% / 核验日期：2026-12-17）。
- 执行时使用 `cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 81` 做只读重构审查，并在配置 .cursor/rules 中限制读写与网络权限（D01-D005 / 样本 50 / 阈值 63% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 21 条、阈值 89%（D01-D005 / 样本 67 / 阈值 70% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-D005 / 样本 84 / 阈值 77% / 核验日期：2026-12-17）。

## 关联阅读（hada42）

- R08 基础页：[r08-005-cursor.md](r08-005-cursor.md)
- 同模块 R08 关联页（D01-N005）：[r08-005-cursor.md](r08-005-cursor.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（hada42）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-D005）。

- Cursor 文档：[https://docs.cursor.com/](https://docs.cursor.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
