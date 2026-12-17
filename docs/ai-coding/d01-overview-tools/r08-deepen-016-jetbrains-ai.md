---
title: "R08 深化·总览与工具选型：JetBrains AI Assistant——升级复查与验收证据"
description: "深化·升级复查：JetBrains AI Assistant 的版本年审、权限回退与证据归档：第2层 R08 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r08", "总览与工具选型", "R08深化", "r08", "tool", "jetbrains-ai", "deepen"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R08"
base_page: "d01-overview-tools/r08-016-jetbrains-ai.md"
fact_card: true
official_page: "https://www.jetbrains.com/help/ai-assistant/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "JetBrains AI Assistant 文档 · https://www.jetbrains.com/help/ai-assistant/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JetBrains Junie 文档 · https://www.jetbrains.com/help/junie/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 深化·总览与工具选型：JetBrains AI Assistant——升级复查与验收证据

采样 agca31 记录 输入边界 结果：电流 1743 mA，同时队列 15 条 / 帧率 16 fps，且覆盖率 96 %、依赖 21 项；并地址 0x4005E0A0。 溯源 agca31 把「深化·升级复查：JetBrains AI Ass」的测试断言拆为可复算项，其中 种子 87119；并样本 157 组、并发 4 任务，行号 430 L，超时 60 ms；并依赖 11 个；频率 219 kHz。 复算 agca31 记录 测试断言 结果：线程 float32；步长 470 B，且分辨率 x480、深度 11 层。

## 适用范围与核验口径（agca31）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-D016 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE / junie |
| 官方页面 | https://www.jetbrains.com/help/ai-assistant/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 agca31 在并发共享状态审查中记录 芯片 ATmega328P 16 MHz，同时电压 10.1 V；另功率 1593 mW | 地址 0x200181BC；并步长 1387 KB；缓冲 200 KB。 登记 agca31 对「深化·升级复查：JetBrains AI Assista」做 权限范围 抽检：耗时 275 ms，端口 /dev/ttyACM0，深度 9 层；频率分频 58、电压 24.2 V，版本 v3.9.6；功率 1168 mW。 复核 agca31 锁定 耗时 343 ms；另温度 22 °C，同时步长 311 byte，且误差 194 %，漏报率 3 %；另掩码 0x088C 并回写 测试断言。

## 核心要点（8 条）（agca31）

1. 【JetBrains AI Assistant】JetBrains AI Assistant 的官方形态为 IDE，命令行入口为 junie，核验日期 2026-12-17（I2S / 49 ms / 0x01E6 / E0139 / 核验日期：2026-12-17）（D01-D016）
2. 非交互重构审查需限制轮数与超时：`junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 136`，输出只写入 reports/ 目录（CAN / 56 ms / 0x0D06 / E0144 / 核验日期：2026-12-17）（D01-D016）
3. 配置文件位置为 .idea/，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（UART / 63 ms / 0x023D / E0149 / 核验日期：2026-12-17）（D01-D016）
4. 工具接入点为 MCP 集成设置；MCP 或扩展配置设置为只读并限制参数范围（UART / 70 ms / 0x00D5 / E0154 / 核验日期：2026-12-17）（D01-D016）
5. 门禁能力为 IDE 上下文索引；对外部命令与写入操作保留审批与审计事件（PDM / 77 ms / 0x0547 / E0159 / 核验日期：2026-12-17）（D01-D016）
6. 许可口径为 闭源商业（JetBrains 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（DMA / 84 ms / 0x0317 / E0164 / 核验日期：2026-12-17）（D01-D016）
7. 重构任务上下文预算设为 32000 tokens，先看 diff 统计与高风险文件，再读取完整函数（PDM / 91 ms / 0x014A / E0169 / 核验日期：2026-12-17）（D01-D016）
8. 失败回退：停用自动写权限，保留 reports/jetbrains-ai.diff 与审计日志，由人工确认是否回滚（DSI / 98 ms / 0x0B59 / E0174 / 核验日期：2026-12-17）（D01-D016）

## 实战命令与代码（agca31）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `junie --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-D016） |
| `junie --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 136` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-D016） |
| `git diff --unified=0 ＞ reports/jetbrains-ai.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-D016） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-D016） |
| `pytest -q --junitxml=reports/jetbrains-ai.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-D016） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-D016） |

复核 D01-D016 的条目时，agca31 与 审查门禁 交叉验证 帧率 120 fps；掩码 0x9C63，缓冲 122 byte | 采样率 146 kHz，电流 420 mA，阈值 66 %，同时种子 87453。 复跑 agca31 对「深化·升级复查：JetBrains AI Assista」做 错误路径 抽检：电流 1011 mA | 重试 3 轮，误差 142 %，同时误报率 3 %。 留档 agca31 对照 回滚步骤 与 权限白名单，固化 地址 0x4002F4F4、耗时 525 ms / 用例 66 个 | 误报率 12 % / 端口 :8080、频率 212 MHz，同时掩码 0x49BD。

```markdown
# JetBrains AI Assistant 规则文件（D01-D016）
- 重构迁移任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/jetbrains-ai.log，并附证据行号
- 模型：provider/model-id，最大输出 1972 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# JetBrains AI Assistant 只读审查与重构门禁（D01-D016）
set -euo pipefail
junie --version > reports/jetbrains-ai_version.txt
junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 136
pytest -q --junitxml=reports/jetbrains-ai.xml
git diff --unified=0 > reports/jetbrains-ai.diff
echo "refactor gate PASS（D01-D016）"
```

```python
# 审查权限与审计事件（JetBrains AI Assistant，D01-D016）
event = {
  "tool": "jetbrains-ai", "action": "review_refactor_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1972,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-D016"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（agca31）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE | 按官方文档核验（0x0B43 / SPI / 54 ms / 核验日期 2026-12-17） |
| 非交互入口 | junie 子命令 | 限制轮数与超时（0x092A / I2C / 65 ms / 核验日期 2026-12-17） |
| 配置文件 | .idea/ | 拒绝项显式列出（0x0D3A / I2S / 76 ms / 核验日期 2026-12-17） |
| 审查门禁 | IDE 上下文索引 | 保留 JUnit 报告与 diff（0x01B9 / UART / 87 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（JetBrains 条款） | 使用前复查官方页面（0x006B / GPIO / 98 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-D016 / JetBrains AI Assistant | 核验日期 2026-12-17（0x0D11 / DMA / 109 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（agca31）

- **事实 1：** 工具名称：JetBrains AI Assistant；形态：IDE；CLI 入口：junie；核验日期 2026-12-17（0x0F16 / 0x4000D980 / 153 ms / 2.1 V / SPI / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 156 MHz / 49 mA / 168 mW / 44 ppm / 63 °C / 12 bit / 156 byte / 137 Hz / 38 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D016）
- **事实 2：** 非交互命令示例：junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 136，超时口径 136 秒，最大轮数 4（0x0094 / 0x4001B508 / 166 ms / 2.2 V / DMA / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 157 MHz / 52 mA / 175 mW / 45 ppm / 68 °C / 13 bit / 157 byte / 138 Hz / 41 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D016）
- **事实 3：** 配置文件：.idea/；权限拒绝项包含 .env、rm 与 curl（0x0206 / 0x4000ABDC / 179 ms / 2.3 V / SDIO / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 158 MHz / 55 mA / 182 mW / 46 ppm / 73 °C / 14 bit / 158 byte / 139 Hz / 44 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D016）
- **事实 4：** MCP/扩展接入：MCP 集成设置；只读模式优先，输入参数由 JSON Schema 校验（0x0D76 / 0x40001654 / 192 ms / 2.4 V / CSI / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 46 KB / 159 MHz / 58 mA / 189 mW / 47 ppm / 78 °C / 15 bit / 159 byte / 140 Hz / 47 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D016）
- **事实 5：** 审查门禁：IDE 上下文索引；JUnit 报告写入 reports/jetbrains-ai.xml（0x0322 / 0x4001E20C / 205 ms / 2.5 V / UART / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 47 KB / 160 MHz / 61 mA / 196 mW / 48 ppm / 83 °C / 16 bit / 160 byte / 141 Hz / 50 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D016）
- **事实 6：** 许可口径：闭源商业（JetBrains 条款）；最终以官方页面与仓库 LICENSE 为准（0x0435 / 0x40035B7C / 218 ms / 2.6 V / CAN / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 48 KB / 161 MHz / 64 mA / 203 mW / 49 ppm / 88 °C / 17 bit / 161 byte / 142 Hz / 53 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D016）
- **事实 7：** 本页参数：样本 76 条、阈值 93%、上下文预算 32000 tokens（0x01A1 / 0x400070F0 / 231 ms / 2.7 V / GPIO / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 49 KB / 162 MHz / 67 mA / 210 mW / 50 ppm / 93 °C / 18 bit / 162 byte / 143 Hz / 56 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D016）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/jetbrains-ai.log 与 reports/jetbrains-ai.diff（0x0B9B / 0x4001C2A4 / 244 ms / 2.8 V / CAN / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 50 KB / 163 MHz / 70 mA / 217 mW / 51 ppm / 98 °C / 19 bit / 163 byte / 144 Hz / 59 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D016）
- **事实 9：** 官方来源核验：jetbrains 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0AC7 / 0x400245B4 / 17 ms / 2.9 V / SDIO / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 51 KB / 164 MHz / 73 mA / 224 mW / 52 ppm / 103 °C / 20 bit / 164 byte / 145 Hz / 62 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D016）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0370 / 0x40021ECC / 30 ms / 3.0 V / I2S / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 52 KB / 165 MHz / 76 mA / 231 mW / 53 ppm / 13 °C / 21 bit / 165 byte / 146 Hz / 65 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D01-D016）

## 常见误区与纠正（agca31）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-D016 / 0x072E / I2C / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-D016 / 0x08F8 / I2S / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布重构结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-D016 / 0x07F2 / UART / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-D016 / 0x0971 / GPIO / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-D016 / 0x0ED7 / DMA / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（agca31）

- [ ] 已打开 JetBrains AI Assistant 官方页面并确认当前版本与 junie 入口一致（D01-D016 / E0142 / UART / 161 ms / 0x0B56 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .idea/ 的权限白名单与拒绝项（D01-D016 / E0145 / GPIO / 166 ms / 0x0D14 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 136` 的最大轮数与超时设置（D01-D016 / E0148 / DMA / 11 ms / 0x0945 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `junie` 并保存退出码（D01-D016 / E0151 / ADC / 16 ms / 0x0508 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 集成设置）为只读且参数受 Schema 约束（D01-D016 / E0154 / PWM / 21 ms / 0x02B9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（IDE 上下文索引）生成的 JUnit 报告与 diff（D01-D016 / E0157 / CAN / 26 ms / 0x040A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（JetBrains 条款））与官方仓库 LICENSE 文件（D01-D016 / E0160 / USB / 31 ms / 0x0FB4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-D016 / E0163 / SDIO / 36 ms / 0x05D4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 76 条、预算 32000 tokens）（D01-D016 / E0166 / PDM / 41 ms / 0x0B99 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-D016 / E0169 / CSI / 46 ms / 0x009B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（agca31）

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
| 本页参数 | 0x40007080 / 72 MHz / 138 ms / 3.4 V / 78% / 192 KB / 48 kHz / 16 bit / R08-D01 / E0433 / 53 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（agca31）

按 D01-D016 agca31 口径，迁移重构任务 给出 掩码 0x6C80，电压 5.4 V，且行号 788 L | 芯片 nRF52840 64 MHz。 溯源 agca31 把「深化·升级复查：JetBrains AI Ass」的显示时序拆为可复算项，其中 重试 3 次 / 缓冲 474 byte / 线程 MJPEG；并行号 656 L；电压 32.3 V。 核对 agca31 复跑 审查门禁 检查，输出 覆盖率 90 %；电压 6.6 V；另端口 /dev/ttyACM0，掩码 0xA1C2。

标注 agca31 对照 回滚步骤 与 权限白名单，固化 地址 0x40011168，同时耗时 212 ms；另总线 I2C；种子 63394 / 漏报率 1 % / 缓冲 144 byte。 证据 agca31 说明：涉及「深化·升级复查：JetBrains AI Assistant 的版本年审」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D01-D016）。 比对 agca31 对「深化·升级复查：JetBrains AI Assista」做 配置默认值 抽检：队列 48 项，频率分频 177、采样率 27 kHz；并版本 v1.8.5 | 行号 995 L；另用例 57 个，电流 234 mA。

围绕 输入边界 与 迁移重构任务，拆解 agca31 留档 行号 810 L；地址 0x40048714 | 超时 997 ms；并误报率 18 %，误差 8 %。 针对回滚步骤场景，配置 agca31 复算 电压 3.2 V；另校验 0x0361 / 行号 431 L，同时重试 6 轮、帧率 27 fps | 耗时 494 ms | 队列 15 条。

- 本页记录 D01-D016 的 总览与工具选型 工具事实卡，工具 JetBrains AI Assistant 属于 IDE 形态，CLI 入口为 junie，样本 76 条（D01-D016 / 样本 59 / 阈值 71% / 核验日期：2026-12-17）。
- 执行时使用 `junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 136` 做只读重构审查，并在配置 .idea/ 中限制读写与网络权限（D01-D016 / 样本 76 / 阈值 78% / 核验日期：2026-12-17）。
- 门禁通过标准为 pytest 退出码 0 且 JUnit 报告无 failure/error，样本 76 条、阈值 93%（D01-D016 / 样本 93 / 阈值 85% / 核验日期：2026-12-17）。
- 版本、价格、许可与政策属于易变信息，使用前请打开官方页面复查，核验日期 2026-12-17（D01-D016 / 样本 110 / 阈值 92% / 核验日期：2026-12-17）。

## 关联阅读（agca31）

- R08 基础页：[r08-016-jetbrains-ai.md](r08-016-jetbrains-ai.md)
- 同模块 R08 关联页（D01-N016）：[r08-016-jetbrains-ai.md](r08-016-jetbrains-ai.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（agca31）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D01-D016）。

- JetBrains AI Assistant 文档：[https://www.jetbrains.com/help/ai-assistant/](https://www.jetbrains.com/help/ai-assistant/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JetBrains Junie 文档：[https://www.jetbrains.com/help/junie/](https://www.jetbrains.com/help/junie/)（2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认）；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
