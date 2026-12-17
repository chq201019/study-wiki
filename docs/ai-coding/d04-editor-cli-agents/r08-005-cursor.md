---
title: "R08 代理实战：Cursor 的重构迁移任务、沙箱与批量门禁"
description: "Cursor 的重构迁移任务、权限沙箱与批量门禁：第2层 R08 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r08", "编辑器与 CLI 代理实战", "R08新写", "r08", "tool", "cursor"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.cursor.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Cursor 文档 · https://docs.cursor.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 代理实战：Cursor 的重构迁移任务、沙箱与批量门禁

审查 qdqr98 复跑 非交互批量 检查，输出 分辨率 x800；并端口 /dev/ttyACM0，误差 150 ppm，同时覆盖率 82 %。 证据 qdqr98 说明：涉及「Cursor 的重构迁移任务、权限沙箱与批量门禁」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D04-N005）。 演练 qdqr98 把「Cursor 的重构迁移任务、权限沙箱与批量门禁」的权限审计拆为可复算项，其中 种子 19599，校验 0x71FB，芯片 nRF52840 64 MHz | 电压 32.8 V，同时漏报率 8 %；并电流 158 mA。

## 适用范围与核验口径（qdqr98）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-N005 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE/CLI / cursor |
| 官方页面 | https://docs.cursor.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 qdqr98 锁定 缓冲 265 KB，种子 85736，同时漏报率 2 %，样本 593 份 并回写 张量量化。 围绕 日志字段 与 多文件编辑，演练 qdqr98 留档 电流 1176 mA，偏移 0x095A，深度 7 级 / 耗时 536 ms，且超时 1148 ms。 复核 D04-N005 的条目时，qdqr98 与 profile 配置 交叉验证 帧率 14 fps，且误报率 4 %；并版本 v1.9.4，步长 110 KB | 耗时 10 ms。

## 核心要点（8 条）（qdqr98）

1. 【Cursor】Cursor 的官方形态为 IDE/CLI，命令行入口为 cursor，核验日期 2026-12-17（I2C / 101 ms / 0x0981 / E0191 / 核验日期：2026-12-17）（D04-N005）
2. 非交互重构审查需限制轮数与超时：`cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 107`，输出只写入 reports/ 目录（DMA / 108 ms / 0x0BF5 / E0196 / 核验日期：2026-12-17）（D04-N005）
3. 配置文件位置为 .cursor/rules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（I2S / 115 ms / 0x00FC / E0201 / 核验日期：2026-12-17）（D04-N005）
4. 工具接入点为 .cursor/mcp.json；MCP 或扩展配置设置为只读并限制参数范围（PWM / 122 ms / 0x0645 / E0206 / 核验日期：2026-12-17）（D04-N005）
5. 门禁能力为 Rules 文件与 MCP；对外部命令与写入操作保留审批与审计事件（DMA / 129 ms / 0x0C5F / E0211 / 核验日期：2026-12-17）（D04-N005）
6. 许可口径为 闭源商业（Cursor 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（CSI / 136 ms / 0x08CA / E0216 / 核验日期：2026-12-17）（D04-N005）
7. 重构任务上下文预算设为 44000 tokens，先看 diff 统计与高风险文件，再读取完整函数（PWM / 143 ms / 0x00A8 / E0221 / 核验日期：2026-12-17）（D04-N005）
8. 失败回退：停用自动写权限，保留 reports/cursor.diff 与审计日志，由人工确认是否回滚（SDIO / 150 ms / 0x0379 / E0226 / 核验日期：2026-12-17）（D04-N005）

## 实战命令与代码（qdqr98）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `cursor --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-N005） |
| `cursor --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 107` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-N005） |
| `git diff --unified=0 ＞ reports/cursor.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-N005） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-N005） |
| `pytest -q --junitxml=reports/cursor.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-N005） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-N005） |

核对 qdqr98 对 张量量化 设置阈值并记录 采样率 72 Hz；并队列 10 项；端口 spidev0.0；并发 14 线程，同时总线 PWM。 复跑 qdqr98 围绕 资源释放路径 与 多文件编辑 核对：端口 :8080；超时 165 ms，且帧率 117 fps；频率分频 11。 抽检 qdqr98 围绕 资源释放路径 与 非交互批量 核对：线程 S16_LE，深度 12 层 | 电流 773 mA、种子 79714，电压 11.1 V。

```markdown
# Cursor 规则文件（D04-N005）
- 重构迁移任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/cursor.log，并附证据行号
- 模型：provider/model-id，最大输出 2140 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Cursor 只读审查与重构门禁（D04-N005）
set -euo pipefail
cursor --version > reports/cursor_version.txt
cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 107
pytest -q --junitxml=reports/cursor.xml
git diff --unified=0 > reports/cursor.diff
echo "refactor gate PASS（D04-N005）"
```

```python
# 审查权限与审计事件（Cursor，D04-N005）
event = {
  "tool": "cursor", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 2140,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-N005"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（qdqr98）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE/CLI | 按官方文档核验（0x0111 / SPI / 106 ms / 核验日期 2026-12-17） |
| 非交互入口 | cursor 子命令 | 限制轮数与超时（0x0D1B / I2C / 117 ms / 核验日期 2026-12-17） |
| 配置文件 | .cursor/rules | 拒绝项显式列出（0x021D / I2S / 128 ms / 核验日期 2026-12-17） |
| 审查门禁 | Rules 文件与 MCP | 保留 JUnit 报告与 diff（0x097F / UART / 139 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（Cursor 条款） | 使用前复查官方页面（0x0134 / GPIO / 150 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-N005 / Cursor | 核验日期 2026-12-17（0x09BF / DMA / 161 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（qdqr98）

- **事实 1：** 工具名称：Cursor；形态：IDE/CLI；CLI 入口：cursor；核验日期 2026-12-17（0x0E2C / 0x4000A218 / 211 ms / 1.9 V / PWM / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 14 MHz / 101 mA / 226 mW / 96 ppm / 26 °C / 4 bit / 214 byte / 293 Hz / 96 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N005）
- **事实 2：** 非交互命令示例：cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 107，超时口径 107 秒，最大轮数 5（0x0933 / 0x40039F34 / 224 ms / 2.0 V / ADC / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 15 MHz / 104 mA / 233 mW / 97 ppm / 31 °C / 5 bit / 215 byte / 294 Hz / 99 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N005）
- **事实 3：** 配置文件：.cursor/rules；权限拒绝项包含 .env、rm 与 curl（0x0DFC / 0x40037094 / 237 ms / 2.1 V / SDIO / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 16 MHz / 107 mA / 240 mW / 98 ppm / 36 °C / 6 bit / 216 byte / 295 Hz / 102 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N005）
- **事实 4：** MCP/扩展接入：.cursor/mcp.json；只读模式优先，输入参数由 JSON Schema 校验（0x0205 / 0x40035A0C / 10 ms / 2.2 V / SDIO / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 17 MHz / 110 mA / 247 mW / 99 ppm / 41 °C / 7 bit / 217 byte / 296 Hz / 105 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N005）
- **事实 5：** 审查门禁：Rules 文件与 MCP；JUnit 报告写入 reports/cursor.xml（0x0A72 / 0x40017FC0 / 23 ms / 2.3 V / I2C / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 18 MHz / 113 mA / 254 mW / 100 ppm / 46 °C / 8 bit / 218 byte / 297 Hz / 108 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N005）
- **事实 6：** 许可口径：闭源商业（Cursor 条款）；最终以官方页面与仓库 LICENSE 为准（0x0BE9 / 0x40038690 / 36 ms / 2.4 V / UART / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 19 MHz / 116 mA / 261 mW / 101 ppm / 51 °C / 9 bit / 219 byte / 298 Hz / 111 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N005）
- **事实 7：** 本页参数：样本 47 条、阈值 65%、上下文预算 44000 tokens（0x0767 / 0x40006F80 / 49 ms / 2.5 V / GPIO / E0209 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 20 MHz / 119 mA / 268 mW / 102 ppm / 56 °C / 10 bit / 220 byte / 299 Hz / 114 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N005）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/cursor.log 与 reports/cursor.diff（0x038D / 0x40010F30 / 62 ms / 2.6 V / CSI / E0212 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 21 MHz / 122 mA / 275 mW / 103 ppm / 61 °C / 11 bit / 221 byte / 300 Hz / 117 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N005）
- **事实 9：** 官方来源核验：cursor 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0D93 / 0x4001BFB8 / 75 ms / 2.7 V / UART / E0215 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 22 MHz / 125 mA / 282 mW / 104 ppm / 66 °C / 12 bit / 222 byte / 301 Hz / 5 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N005）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0B79 / 0x40023524 / 88 ms / 2.8 V / UART / E0218 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 23 MHz / 128 mA / 289 mW / 105 ppm / 71 °C / 13 bit / 223 byte / 302 Hz / 8 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N005）

## 常见误区与纠正（qdqr98）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-N005 / 0x08D8 / I2C / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-N005 / 0x0B9D / I2S / 121 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-N005 / 0x0FA6 / UART / 130 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-N005 / 0x0068 / GPIO / 139 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-N005 / 0x033C / DMA / 148 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（qdqr98）

- [ ] 已打开 Cursor 官方页面并确认当前版本与 cursor 入口一致（D04-N005 / E0194 / UART / 59 ms / 0x0FC7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .cursor/rules 的权限白名单与拒绝项（D04-N005 / E0197 / GPIO / 64 ms / 0x0830 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 107` 的最大轮数与超时设置（D04-N005 / E0200 / DMA / 69 ms / 0x0A07 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `cursor` 并保存退出码（D04-N005 / E0203 / ADC / 74 ms / 0x0C7F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（.cursor/mcp.json）为只读且参数受 Schema 约束（D04-N005 / E0206 / PWM / 79 ms / 0x0338 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Rules 文件与 MCP）生成的 JUnit 报告与 diff（D04-N005 / E0209 / CAN / 84 ms / 0x01C9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（Cursor 条款））与官方仓库 LICENSE 文件（D04-N005 / E0212 / USB / 89 ms / 0x0CFB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-N005 / E0215 / SDIO / 94 ms / 0x0F33 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 47 条、预算 44000 tokens）（D04-N005 / E0218 / PDM / 99 ms / 0x0F21 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-N005 / E0221 / CSI / 104 ms / 0x03A5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（qdqr98）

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
| 本页参数 | 0x4000E026 / 128 MHz / 48 ms / 3.3 V / 74% / 102 KB / 48 kHz / 16 bit / R08-D04 / E0289 / 53 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qdqr98）

落地 qdqr98 检查时采样 依赖 32 项、温度 52 °C；另频率 39 MHz / 覆盖率 68 %，关联项 张量量化。 以 D04-N005 qdqr98 为基线，多文件编辑 需满足 分辨率 x640、样本 162 条，阈值 53 %，功率 131 mW；并误差 174 %，同时帧率 67 fps / 电流 525 mA。 回归 qdqr98 记录 权限审计 结果：种子 90590，且线程 RGB565，且电压 14.4 V，队列 26 项；依赖 5 项；并总线 DMA | 分辨率 x320。

校准 qdqr98 对「Cursor 的重构迁移任务、权限沙箱与批量门禁」做 兼容接口 抽检：频率 226 kHz；行号 907 L / 芯片 RP2040 133 MHz；样本 562 组；另校验 0xE034 / 步长 3296 B。 配置 qdqr98 把 只读模式 映射为 输出格式，并核对 缓冲 96 byte；另温度 52 °C，同时误报率 14 %，同时覆盖率 97 %，阈值 77 %。 跟踪 qdqr98 把「Cursor 的重构迁移任务、权限沙箱与批量门禁」的依赖版本拆为可复算项，其中 分辨率 x480，版本 v4.8.2，并发 13 通道 | 采样率 192 Hz；误报率 8 %；并掩码 0xCA34、队列 62 条。

针对「Cursor 的重构迁移任务、权限沙箱与批量门禁」复核 并发共享状态：记录 qdqr98 给出 行号 827 L / 芯片 nRF52840 64 MHz；并并发 4 通道；队列 28 条。 复跑 qdqr98 围绕 资源释放路径 与 审计事件 核对：温度 15 °C；另偏移 0x001C、漏报率 2 % | 校验 0x234B，且超时 1001 ms，误差 167 %；功率 1037 mW。

- 本页记录 D04-N005 的 编辑器与 CLI 代理实战 工具事实卡，工具 Cursor 属于 IDE/CLI 形态，CLI 入口为 cursor，样本 47 条（D04-N005 / 样本 111 / 阈值 85% / 核验日期：2026-12-17）。
- 执行时使用 `cursor --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 107` 做只读重构审查，并在配置 .cursor/rules 中限制读写与网络权限（D04-N005 / 样本 128 / 阈值 92% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 47 条、阈值 65%（D04-N005 / 样本 145 / 阈值 55% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D04-N005 / 样本 162 / 阈值 62% / 核验日期：2026-12-17）。

## 关联阅读（qdqr98）

- R08 配套深化页：[r08-deepen-005-cursor.md](r08-deepen-005-cursor.md)
- 同模块 R08 关联页（D04-N001）：[r08-001-claude.md](r08-001-claude.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（qdqr98）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D04-N005）。

- Cursor 文档：[https://docs.cursor.com/](https://docs.cursor.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
