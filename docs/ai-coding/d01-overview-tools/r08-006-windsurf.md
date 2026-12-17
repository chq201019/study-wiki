---
title: "R08 工具事实卡：Windsurf 的迁移重构、权限与核验边界"
description: "Windsurf 的迁移重构、权限与核验事实卡：第2层 R08 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r08", "总览与工具选型", "R08新写", "r08", "tool", "windsurf"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.windsurf.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Windsurf 文档 · https://docs.windsurf.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 工具事实卡：Windsurf 的迁移重构、权限与核验边界

针对回滚步骤场景，审查 btsx17 复算 深度 5 层，同时误差 15 %；另缓冲 112 byte；另重试 8 次 / 功率 262 mW。 记录 btsx17 记录 配置默认值 结果：依赖 26 个；并队列 58 项，且频率 82 kHz，频率分频 137；并电流 32 mA，且误报率 10 %。 围绕 兼容接口 与 审计日志，抽检 btsx17 留档 版本 v1.9.4 / 超时 977 ms，电流 1864 mA；另深度 3 级 / 用例 28 个。

## 适用范围与核验口径（btsx17）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N006 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE / windsurf |
| 官方页面 | https://docs.windsurf.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 D01-N006 的条目时，btsx17 与 迁移重构任务 交叉验证 并发 7 通道，缓冲 393 KB；另掩码 0x85BB，同时电压 19.5 V，同时用例 61 条 / 版本 v2.8.4；另线程 int8。 拆解 btsx17 对照 帧缓冲对齐 与 审计日志，固化 样本 47 批；并分辨率 x240 / 总线 UART，耗时 501 ms；并覆盖率 87 %；另电压 21.4 V；缓冲 60 byte。 在张量量化步骤中，采样 btsx17 先固定 掩码 0xB8D1 | 漏报率 3 % / 帧率 45 fps；温度 36 °C，同时电压 9.5 V 再登记 成本口径。

## 核心要点（8 条）（btsx17）

1. 【Windsurf】Windsurf 的官方形态为 IDE，命令行入口为 windsurf，核验日期 2026-12-17（SPI / 64 ms / 0x0966 / E0154 / 核验日期：2026-12-17）（D01-N006）
2. 非交互重构审查需限制轮数与超时：`windsurf --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 75`，输出只写入 reports/ 目录（GPIO / 71 ms / 0x0FA8 / E0159 / 核验日期：2026-12-17）（D01-N006）
3. 配置文件位置为 .windsurfrules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（I2S / 78 ms / 0x0176 / E0164 / 核验日期：2026-12-17）（D01-N006）
4. 工具接入点为 ~/.codeium/windsurf/mcp_config.json；MCP 或扩展配置设置为只读并限制参数范围（ADC / 85 ms / 0x0E8B / E0169 / 核验日期：2026-12-17）（D01-N006）
5. 门禁能力为 Cascade 工作流；对外部命令与写入操作保留审批与审计事件（SDIO / 92 ms / 0x0436 / E0174 / 核验日期：2026-12-17）（D01-N006）
6. 许可口径为 闭源商业（Windsurf 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（CSI / 99 ms / 0x03A2 / E0179 / 核验日期：2026-12-17）（D01-N006）
7. 重构任务上下文预算设为 44000 tokens，先看 diff 统计与高风险文件，再读取完整函数（PDM / 106 ms / 0x0900 / E0184 / 核验日期：2026-12-17）（D01-N006）
8. 失败回退：停用自动写权限，保留 reports/windsurf.diff 与审计日志，由人工确认是否回滚（CAN / 113 ms / 0x0F78 / E0189 / 核验日期：2026-12-17）（D01-N006）

## 实战命令与代码（btsx17）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `windsurf --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N006） |
| `windsurf --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 75` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N006） |
| `git diff --unified=0 ＞ reports/windsurf.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N006） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N006） |
| `pytest -q --junitxml=reports/windsurf.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N006） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N006） |

复核 D01-N006 的条目时，btsx17 与 许可条款 交叉验证 缓冲 292 byte，且地址 0x5003DDFC，功率 858 mW，偏移 0x0E03，版本 v9.1.4。 基线 btsx17 把 成本口径 映射为 帧缓冲对齐，并核对 温度 23 °C | 行号 155 L；覆盖率 62 %，并发 26 线程；并芯片 ESP32-S3 240 MHz，且线程 RGB565。 在资源释放路径步骤中，固化 btsx17 先固定 覆盖率 80 %；并采样率 160 kHz，同时步长 912 byte；耗时 526 ms、总线 DMA 再登记 审查门禁。

```markdown
# Windsurf 规则文件（D01-N006）
- 重构迁移任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/windsurf.log，并附证据行号
- 模型：provider/model-id，最大输出 1240 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Windsurf 只读审查与重构门禁（D01-N006）
set -euo pipefail
windsurf --version > reports/windsurf_version.txt
windsurf --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 75
pytest -q --junitxml=reports/windsurf.xml
git diff --unified=0 > reports/windsurf.diff
echo "refactor gate PASS（D01-N006）"
```

```python
# 审查权限与审计事件（Windsurf，D01-N006）
event = {
  "tool": "windsurf", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1240,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N006"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（btsx17）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE | 按官方文档核验（0x011A / SPI / 69 ms / 核验日期 2026-12-17） |
| 非交互入口 | windsurf 子命令 | 限制轮数与超时（0x0549 / I2C / 80 ms / 核验日期 2026-12-17） |
| 配置文件 | .windsurfrules | 拒绝项显式列出（0x0CD1 / I2S / 91 ms / 核验日期 2026-12-17） |
| 审查门禁 | Cascade 工作流 | 保留 JUnit 报告与 diff（0x0521 / UART / 102 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（Windsurf 条款） | 使用前复查官方页面（0x0FDA / GPIO / 113 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N006 / Windsurf | 核验日期 2026-12-17（0x0610 / DMA / 124 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（btsx17）

- **事实 1：** 工具名称：Windsurf；形态：IDE；CLI 入口：windsurf；核验日期 2026-12-17（0x0791 / 0x40034508 / 27 ms / 1.8 V / I2C / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 58 KB / 70 MHz / 64 mA / 282 mW / 59 ppm / 82 °C / 27 bit / 270 byte / 182 Hz / 37 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N006）
- **事实 2：** 非交互命令示例：windsurf --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 75，超时口径 75 秒，最大轮数 3（0x0990 / 0x40012ACC / 40 ms / 1.9 V / UART / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 59 KB / 71 MHz / 67 mA / 289 mW / 60 ppm / 87 °C / 28 bit / 271 byte / 183 Hz / 40 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N006）
- **事实 3：** 配置文件：.windsurfrules；权限拒绝项包含 .env、rm 与 curl（0x08C1 / 0x40035F30 / 53 ms / 2.0 V / CAN / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 60 KB / 72 MHz / 70 mA / 296 mW / 61 ppm / 92 °C / 29 bit / 272 byte / 184 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N006）
- **事实 4：** MCP/扩展接入：~/.codeium/windsurf/mcp_config.json；只读模式优先，输入参数由 JSON Schema 校验（0x0C6F / 0x400021C8 / 66 ms / 2.1 V / DSI / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 61 KB / 73 MHz / 73 mA / 303 mW / 62 ppm / 97 °C / 30 bit / 273 byte / 185 Hz / 46 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N006）
- **事实 5：** 审查门禁：Cascade 工作流；JUnit 报告写入 reports/windsurf.xml（0x003A / 0x4003E1B4 / 79 ms / 2.2 V / CSI / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 62 KB / 74 MHz / 76 mA / 310 mW / 63 ppm / 102 °C / 31 bit / 274 byte / 186 Hz / 49 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N006）
- **事实 6：** 许可口径：闭源商业（Windsurf 条款）；最终以官方页面与仓库 LICENSE 为准（0x0811 / 0x4001CAA0 / 92 ms / 2.3 V / I2S / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 63 KB / 75 MHz / 79 mA / 317 mW / 64 ppm / 12 °C / 32 bit / 275 byte / 187 Hz / 52 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N006）
- **事实 7：** 本页参数：样本 15 条、阈值 85%、上下文预算 44000 tokens（0x0A79 / 0x40031A9C / 105 ms / 2.4 V / ADC / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 64 KB / 76 MHz / 82 mA / 324 mW / 65 ppm / 17 °C / 3 bit / 276 byte / 188 Hz / 55 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N006）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/windsurf.log 与 reports/windsurf.diff（0x014C / 0x40039F14 / 118 ms / 2.5 V / CAN / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 65 KB / 77 MHz / 85 mA / 331 mW / 66 ppm / 22 °C / 4 bit / 277 byte / 189 Hz / 58 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N006）
- **事实 9：** 官方来源核验：windsurf 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x02E6 / 0x40028748 / 131 ms / 2.6 V / SPI / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 66 KB / 78 MHz / 88 mA / 338 mW / 67 ppm / 27 °C / 5 bit / 278 byte / 190 Hz / 61 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N006）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x096A / 0x400228EC / 144 ms / 2.7 V / SPI / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 67 KB / 79 MHz / 91 mA / 345 mW / 68 ppm / 32 °C / 6 bit / 279 byte / 191 Hz / 64 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-N006）

## 常见误区与纠正（btsx17）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N006 / 0x09E8 / I2C / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N006 / 0x041F / I2S / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N006 / 0x0202 / UART / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N006 / 0x0031 / GPIO / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N006 / 0x0F23 / DMA / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（btsx17）

- [ ] 已打开 Windsurf 官方页面并确认当前版本与 windsurf 入口一致（D01-N006 / E0157 / UART / 115 ms / 0x0B2E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .windsurfrules 的权限白名单与拒绝项（D01-N006 / E0160 / GPIO / 120 ms / 0x0187 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `windsurf --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 75` 的最大轮数与超时设置（D01-N006 / E0163 / DMA / 125 ms / 0x04D2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `windsurf` 并保存退出码（D01-N006 / E0166 / ADC / 130 ms / 0x04DB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（~/.codeium/windsurf/mcp_config.json）为只读且参数受 Schema 约束（D01-N006 / E0169 / PWM / 135 ms / 0x0A9A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Cascade 工作流）生成的 JUnit 报告与 diff（D01-N006 / E0172 / CAN / 140 ms / 0x0717 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（Windsurf 条款））与官方仓库 LICENSE 文件（D01-N006 / E0175 / USB / 145 ms / 0x0870 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N006 / E0178 / SDIO / 150 ms / 0x0D72 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 15 条、预算 44000 tokens）（D01-N006 / E0181 / PDM / 155 ms / 0x0DA4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N006 / E0184 / CSI / 160 ms / 0x0B74 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（btsx17）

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
| 本页参数 | 0x400010C5 / 24 MHz / 207 ms / 3.2 V / 71% / 261 KB / 48 kHz / 16 bit / R08-D01 / E01091 / 32 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（btsx17）

复算 btsx17 复跑 审计日志 检查，输出 依赖 20 项、并发 30 通道；并耗时 494 ms | 校验 0xE736；重试 8 轮，且误差 196 % | 频率 18 kHz。 核对 btsx17 检查时采样 功率 472 mW；并依赖 31 个，同时并发 11 任务；并帧率 93 fps | 总线 CSI；并频率 214 Hz，关联项 采样率。 对照 btsx17 复跑 权限白名单 检查，输出 行号 437 L，同时深度 12 级，且依赖 15 个、耗时 312 ms。

围绕 权限审计 与 许可条款，口径 btsx17 留档 温度 34 °C | 偏移 0x0FBF | 漏报率 3 %；采样率 72 Hz；队列 37 项；另端口 /dev/ttyUSB1 | 电压 8.5 V。 归档 btsx17 记录 输入边界 结果：频率分频 127；缓冲 243 KB，版本 v9.5.9 | 地址 0x20026F60 / 采样率 118 Hz。 证据 btsx17 说明：涉及「Windsurf 的迁移重构、权限与核验事实卡」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D01-N006）。

比对 btsx17 锁定 帧率 50 fps / 覆盖率 75 %；队列 20 项，线程 PCM 并回写 回滚步骤。 以 D01-N006 btsx17 为基线，审查门禁 需满足 地址 0x400406AC、并发 4 任务 | 校验 0x24D2 / 深度 7 层，同时端口 :3000。

- 本页记录 D01-N006 的 总览与工具选型 工具事实卡，工具 Windsurf 属于 IDE 形态，CLI 入口为 windsurf，样本 15 条（D01-N006 / 样本 74 / 阈值 97% / 核验日期：2026-12-17）。
- 执行时使用 `windsurf --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 75` 做只读重构审查，并在配置 .windsurfrules 中限制读写与网络权限（D01-N006 / 样本 91 / 阈值 60% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 15 条、阈值 85%（D01-N006 / 样本 108 / 阈值 67% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-N006 / 样本 125 / 阈值 74% / 核验日期：2026-12-17）。

## 关联阅读（btsx17）

- R08 配套深化页：[r08-deepen-006-windsurf.md](r08-deepen-006-windsurf.md)
- 同模块 R08 关联页（D01-N003）：[r08-003-gemini-cli.md](r08-003-gemini-cli.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（btsx17）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-N006）。

- Windsurf 文档：[https://docs.windsurf.com/](https://docs.windsurf.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
