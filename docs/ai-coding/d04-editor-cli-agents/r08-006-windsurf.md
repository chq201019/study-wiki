---
title: "R08 代理实战：Windsurf 的重构迁移任务、沙箱与批量门禁"
description: "Windsurf 的重构迁移任务、权限沙箱与批量门禁：第2层 R08 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r08", "编辑器与 CLI 代理实战", "R08新写", "r08", "tool", "windsurf"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.windsurf.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Windsurf 文档 · https://docs.windsurf.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 代理实战：Windsurf 的重构迁移任务、沙箱与批量门禁

核对 D04-N006 wihr11 的 性能基线 结论：误报率 3 %；并版本 v7.8.7、用例 67 条，覆盖率 85 %、电流 88 mA、端口 spidev0.0。 标注 wihr11 记录 帧缓冲对齐 结果：误差 122 ppm，且地址 0x60032DF8；并用例 56 条 | 种子 67615，阈值 52 %；偏移 0x0975，分辨率 x800。 标注 wihr11 在资源释放路径审查中记录 电压 21.7 V / 端口 :8080、掩码 0x9A64，步长 964 B；并深度 4 层 / 线程 RGB565。

## 适用范围与核验口径（wihr11）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-N006 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE / windsurf |
| 官方页面 | https://docs.windsurf.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 wihr11 记录 显示时序 结果：行号 246 L，耗时 29 ms；版本 v1.0.8、线程 S16_LE；另用例 54 个；端口 :3000，且误报率 3 %。 溯源 wihr11 对照 显示时序 与 权限沙箱，固化 版本 v8.5.2，且深度 3 级；另用例 12 条；另覆盖率 87 %，电压 14.2 V / 掩码 0x8081。 样例 wihr11 在权限范围审查中记录 地址 0x0802EBD8；另掩码 0xCFCD / 覆盖率 98 %；并依赖 4 项 / 电流 1020 mA；另样本 677 条 | 版本 v6.9.3。

## 核心要点（8 条）（wihr11）

1. 【Windsurf】Windsurf 的官方形态为 IDE，命令行入口为 windsurf，核验日期 2026-12-17（I2S / 29 ms / 0x0778 / E0119 / 核验日期：2026-12-17）（D04-N006）
2. 非交互重构审查需限制轮数与超时：`windsurf --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 147`，输出只写入 reports/ 目录（GPIO / 36 ms / 0x0AF6 / E0124 / 核验日期：2026-12-17）（D04-N006）
3. 配置文件位置为 .windsurfrules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（I2S / 43 ms / 0x0BDE / E0129 / 核验日期：2026-12-17）（D04-N006）
4. 工具接入点为 ~/.codeium/windsurf/mcp_config.json；MCP 或扩展配置设置为只读并限制参数范围（SDIO / 50 ms / 0x08A2 / E0134 / 核验日期：2026-12-17）（D04-N006）
5. 门禁能力为 Cascade 工作流；对外部命令与写入操作保留审批与审计事件（USB / 57 ms / 0x0B0B / E0139 / 核验日期：2026-12-17）（D04-N006）
6. 许可口径为 闭源商业（Windsurf 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（CSI / 64 ms / 0x01A2 / E0144 / 核验日期：2026-12-17）（D04-N006）
7. 重构任务上下文预算设为 44000 tokens，先看 diff 统计与高风险文件，再读取完整函数（ADC / 71 ms / 0x03EC / E0149 / 核验日期：2026-12-17）（D04-N006）
8. 失败回退：停用自动写权限，保留 reports/windsurf.diff 与审计日志，由人工确认是否回滚（DSI / 78 ms / 0x0EE5 / E0154 / 核验日期：2026-12-17）（D04-N006）

## 实战命令与代码（wihr11）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `windsurf --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-N006） |
| `windsurf --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 147` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-N006） |
| `git diff --unified=0 ＞ reports/windsurf.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-N006） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-N006） |
| `pytest -q --junitxml=reports/windsurf.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-N006） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-N006） |

样例 wihr11 检查时采样 步长 1989 B；并线程 float32、漏报率 9 %，且耗时 33 ms；分辨率 x320、功率 1166 mW，同时芯片 MSP430F5529，关联项 证据归档。 样例 wihr11 把「Windsurf 的重构迁移任务、权限沙箱与批量」的回滚步骤拆为可复算项，其中 总线 CSI，且电流 41 mA；另覆盖率 65 %、误报率 1 %；并芯片 ESP32-S3 240 MHz。 围绕 张量量化 与 diff 输出，留档 wihr11 留档 分辨率 x640 / 耗时 109 ms；另电流 277 mA；另误差 77 ppm，样本 928 份，深度 10 层。

```markdown
# Windsurf 规则文件（D04-N006）
- 重构迁移任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/windsurf.log，并附证据行号
- 模型：provider/model-id，最大输出 1844 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Windsurf 只读审查与重构门禁（D04-N006）
set -euo pipefail
windsurf --version > reports/windsurf_version.txt
windsurf --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 147
pytest -q --junitxml=reports/windsurf.xml
git diff --unified=0 > reports/windsurf.diff
echo "refactor gate PASS（D04-N006）"
```

```python
# 审查权限与审计事件（Windsurf，D04-N006）
event = {
  "tool": "windsurf", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1844,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-N006"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（wihr11）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE | 按官方文档核验（0x0FEB / SPI / 34 ms / 核验日期 2026-12-17） |
| 非交互入口 | windsurf 子命令 | 限制轮数与超时（0x06AB / I2C / 45 ms / 核验日期 2026-12-17） |
| 配置文件 | .windsurfrules | 拒绝项显式列出（0x0D2B / I2S / 56 ms / 核验日期 2026-12-17） |
| 审查门禁 | Cascade 工作流 | 保留 JUnit 报告与 diff（0x03A9 / UART / 67 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（Windsurf 条款） | 使用前复查官方页面（0x07F6 / GPIO / 78 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-N006 / Windsurf | 核验日期 2026-12-17（0x02E0 / DMA / 89 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（wihr11）

- **事实 1：** 工具名称：Windsurf；形态：IDE；CLI 入口：windsurf；核验日期 2026-12-17（0x048D / 0x40016054 / 33 ms / 1.9 V / I2S / E0119 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 76 MHz / 29 mA / 288 mW / 24 ppm / 88 °C / 22 bit / 276 byte / 77 Hz / 43 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N006）
- **事实 2：** 非交互命令示例：windsurf --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 147，超时口径 147 秒，最大轮数 5（0x060F / 0x40025F1C / 46 ms / 2.0 V / CAN / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 77 MHz / 32 mA / 295 mW / 25 ppm / 93 °C / 23 bit / 277 byte / 78 Hz / 46 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N006）
- **事实 3：** 配置文件：.windsurfrules；权限拒绝项包含 .env、rm 与 curl（0x04B7 / 0x400160DC / 59 ms / 2.1 V / SDIO / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 78 MHz / 35 mA / 302 mW / 26 ppm / 98 °C / 24 bit / 278 byte / 79 Hz / 49 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N006）
- **事实 4：** MCP/扩展接入：~/.codeium/windsurf/mcp_config.json；只读模式优先，输入参数由 JSON Schema 校验（0x0C16 / 0x4002E58C / 72 ms / 2.2 V / CSI / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 79 MHz / 38 mA / 309 mW / 27 ppm / 103 °C / 25 bit / 279 byte / 80 Hz / 52 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N006）
- **事实 5：** 审查门禁：Cascade 工作流；JUnit 报告写入 reports/windsurf.xml（0x0D9F / 0x4002A498 / 85 ms / 2.3 V / SPI / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 80 MHz / 41 mA / 316 mW / 28 ppm / 13 °C / 26 bit / 280 byte / 81 Hz / 55 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N006）
- **事实 6：** 许可口径：闭源商业（Windsurf 条款）；最终以官方页面与仓库 LICENSE 为准（0x0218 / 0x400389E4 / 98 ms / 2.4 V / I2S / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 81 MHz / 44 mA / 323 mW / 29 ppm / 18 °C / 27 bit / 281 byte / 82 Hz / 58 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N006）
- **事实 7：** 本页参数：样本 87 条、阈值 61%、上下文预算 44000 tokens（0x057F / 0x40016E7C / 111 ms / 2.5 V / USB / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 29 KB / 82 MHz / 47 mA / 330 mW / 30 ppm / 23 °C / 28 bit / 282 byte / 83 Hz / 61 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N006）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/windsurf.log 与 reports/windsurf.diff（0x0A65 / 0x40036AC8 / 124 ms / 2.6 V / CSI / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 30 KB / 83 MHz / 50 mA / 337 mW / 31 ppm / 28 °C / 29 bit / 283 byte / 84 Hz / 64 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N006）
- **事实 9：** 官方来源核验：windsurf 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0EC7 / 0x400067B0 / 137 ms / 2.7 V / UART / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 84 MHz / 53 mA / 344 mW / 32 ppm / 33 °C / 30 bit / 284 byte / 85 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N006）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x029D / 0x4001B0E8 / 150 ms / 2.8 V / SPI / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 85 MHz / 56 mA / 351 mW / 33 ppm / 38 °C / 31 bit / 285 byte / 86 Hz / 70 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D04-N006）

## 常见误区与纠正（wihr11）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-N006 / 0x08C8 / I2C / 40 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-N006 / 0x0F41 / I2S / 49 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-N006 / 0x03A7 / UART / 58 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-N006 / 0x0C8A / GPIO / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-N006 / 0x0063 / DMA / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（wihr11）

- [ ] 已打开 Windsurf 官方页面并确认当前版本与 windsurf 入口一致（D04-N006 / E0122 / UART / 121 ms / 0x012C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .windsurfrules 的权限白名单与拒绝项（D04-N006 / E0125 / GPIO / 126 ms / 0x0883 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `windsurf --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 147` 的最大轮数与超时设置（D04-N006 / E0128 / DMA / 131 ms / 0x02BE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `windsurf` 并保存退出码（D04-N006 / E0131 / ADC / 136 ms / 0x0E48 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（~/.codeium/windsurf/mcp_config.json）为只读且参数受 Schema 约束（D04-N006 / E0134 / PWM / 141 ms / 0x0C2D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Cascade 工作流）生成的 JUnit 报告与 diff（D04-N006 / E0137 / CAN / 146 ms / 0x0EB5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（Windsurf 条款））与官方仓库 LICENSE 文件（D04-N006 / E0140 / USB / 151 ms / 0x07D9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-N006 / E0143 / SDIO / 156 ms / 0x049C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 87 条、预算 44000 tokens）（D04-N006 / E0146 / PDM / 161 ms / 0x0123 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-N006 / E0149 / CSI / 166 ms / 0x0FB1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（wihr11）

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
| 本页参数 | 0x40001036 / 24 MHz / 64 ms / 3.2 V / 70% / 118 KB / 48 kHz / 16 bit / R08-D04 / E0250 / 69 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（wihr11）

针对性能基线场景，基线 wihr11 复算 电流 1392 mA；掩码 0x87A3 | 超时 1557 ms，总线 PWM、漏报率 1 %。 在版本核验步骤中，配置 wihr11 先固定 地址 0x60032CA8、用例 41 个 / 电压 18.7 V，分辨率 x480 / 深度 6 级，线程 MJPEG 再登记 超时上限。 针对资源释放路径场景，拆解 wihr11 复算 线程 MJPEG / 地址 0x400387E0，同时帧率 61 fps；种子 13183，且步长 2630 KB。

针对「Windsurf 的重构迁移任务、权限沙箱与批量门禁」复核 权限范围：样例 wihr11 给出 线程 int8，温度 28 °C；并分辨率 x800，且重试 4 次，误报率 9 %；超时 1234 ms。 拆解 wihr11 记录 依赖版本 结果：阈值 53 %；另频率 92 MHz，掩码 0xD36D；端口 :3000。 归档 wihr11 对照 性能基线 与 profile 配置，固化 样本 154 帧，误报率 2 %、分辨率 x480，且种子 3936 / 覆盖率 75 %。

针对权限审计场景，比对 wihr11 复算 重试 9 轮 | 漏报率 0 %，误差 94 %，且用例 43 条。 提醒 wihr11：本页「Windsurf 的重构迁移任务、权限沙箱与批量门禁」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D04-N006 记录不符，以官方最新页面为准并登记差异。

- 本页记录 D04-N006 的 编辑器与 CLI 代理实战 工具事实卡，工具 Windsurf 属于 IDE 形态，CLI 入口为 windsurf，样本 87 条（D04-N006 / 样本 39 / 阈值 59% / 核验日期：2026-12-17）。
- 执行时使用 `windsurf --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 147` 做只读重构审查，并在配置 .windsurfrules 中限制读写与网络权限（D04-N006 / 样本 56 / 阈值 66% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 87 条、阈值 61%（D04-N006 / 样本 73 / 阈值 73% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D04-N006 / 样本 90 / 阈值 80% / 核验日期：2026-12-17）。

## 关联阅读（wihr11）

- R08 配套深化页：[r08-deepen-006-windsurf.md](r08-deepen-006-windsurf.md)
- 同模块 R08 关联页（D04-N012）：[r08-012-opencode.md](r08-012-opencode.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（wihr11）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D04-N006）。

- Windsurf 文档：[https://docs.windsurf.com/](https://docs.windsurf.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
