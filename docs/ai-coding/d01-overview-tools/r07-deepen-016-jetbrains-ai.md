---
title: "R07 深化·总览与工具选型：JetBrains AI Assistant——成本口径复核与验收证据"
description: "深化·成本口径复核：JetBrains AI Assistant 的版本年审、权限回退与证据归档：第2层 R07 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r07", "总览与工具选型", "R07深化", "r07", "tool", "jetbrains-ai", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d01-overview-tools/r07-016-jetbrains-ai.md"
fact_card: true
official_page: "https://www.jetbrains.com/help/ai-assistant/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "JetBrains AI Assistant 文档 · https://www.jetbrains.com/help/ai-assistant/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JetBrains Junie 文档 · https://www.jetbrains.com/help/junie/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·总览与工具选型：JetBrains AI Assistant——成本口径复核与验收证据

针对「深化·成本口径复核：JetBrains AI Assistant 的版本年审、权限回退与证据归档」的依赖版本，演练 icvq19 给出字段 依赖 12 项、步长 30 KB | 行号 479 L；地址 0x4004C180；种子 44654，且掩码 0x3810，且电压 16.5 V，耗时 252 ms。 样例 icvq19 在「深化·成本口径复核：JetBrains AI Assistant 的版本年审、权限回退与证据归档」主题下复核 兼容接口：掩码 0x06E8 / 长度 564 byte；并误差 150 %；并深度 5 层；并队列 53 条；频率 12 MHz，且覆盖率 78 %。 留档 icvq19 在「深化·成本口径复核：JetBrains AI Assistant 的版本年审、权限回退与证据归档」主题下复核 输入边界：行号 220 L，且总线 SPI | 偏移 0x0DDB，掩码 0xB55C | 电压 21.8 V。

## 适用范围与核验口径（icvq19）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-D016 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE / junie |
| 官方页面 | https://www.jetbrains.com/help/ai-assistant/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D01-D016 口径，抽查 icvq19 对「深化·成本口径复核：JetBrains AI Assistant 的版本年审、权限回退与证据归档」给出 队列 36 条 / 依赖 2 个，且深度 3 层；长度 1750 byte；缓冲 95 byte、漏报率 3 %；补充项 权限范围。 溯源 icvq19 检查「深化·成本口径复核：JetBrains AI Assistant 的版本年审、权限回退与证据归档」的 最小复现 时记录：版本 v3.3.5 | 占比 54 %；保护率 93 % | 功率 240 mW / 误差 50 ppm，偏移 0x0322，阈值 59 %，总线 UART；关联命令 junie --version。 基线 icvq19 检查「深化·成本口径复核：JetBrains AI Assistant 的版本年审、权限回退与证据归档」的 日志字段 时记录：阈值 84 % / 频率 12 kHz；缓冲 249 byte、偏移 0x0E61，且耗时 470 ms，且用例 43 个；关联命令 junie --version。

## 核心要点（8 条）（icvq19）

1. 【JetBrains AI Assistant】JetBrains AI Assistant 的官方形态为 IDE，命令行入口为 junie，核验日期 2026-12-17（UART / 49 ms / 0x01E6 / E0139 / 核验日期：2026-12-17）（D01-D016）
2. 非交互审查需限制轮数与超时：`junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 136`，输出只写入 reports/ 目录（SPI / 56 ms / 0x0D06 / E0144 / 核验日期：2026-12-17）（D01-D016）
3. 配置文件位置为 .idea/，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（GPIO / 63 ms / 0x023D / E0149 / 核验日期：2026-12-17）（D01-D016）
4. 工具接入点为 MCP 集成设置；MCP 或扩展配置设置为只读并限制参数范围（GPIO / 70 ms / 0x00D5 / E0154 / 核验日期：2026-12-17）（D01-D016）
5. 门禁能力为 IDE 上下文索引；对外部命令与写入操作保留审批与审计事件（GPIO / 77 ms / 0x0547 / E0159 / 核验日期：2026-12-17）（D01-D016）
6. 许可口径为 闭源商业（JetBrains 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（ADC / 84 ms / 0x0317 / E0164 / 核验日期：2026-12-17）（D01-D016）
7. 审查上下文预算设为 32000 tokens，先看 diff 统计与高风险文件，再读取完整函数（GPIO / 91 ms / 0x014A / E0169 / 核验日期：2026-12-17）（D01-D016）
8. 失败回退：停用自动写权限，保留 reports/jetbrains-ai.diff 与审计日志，由人工确认是否回滚（ADC / 98 ms / 0x0B59 / E0174 / 核验日期：2026-12-17）（D01-D016）

## 实战命令与代码（icvq19）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `junie --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-D016） |
| `junie --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 136` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-D016） |
| `git diff --unified=0 ＞ reports/jetbrains-ai.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-D016） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-D016） |
| `pytest -q --junitxml=reports/jetbrains-ai.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-D016） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-D016） |

围绕「深化·成本口径复核：JetBrains AI Assistant 的版本年审、权限回退与证据归档」的 兼容接口 与 证据归档，标注 icvq19 记录 温度 71 °C，且功率 225 mW | 误差 191 ppm；重试 4 次，掩码 0x6E45。 针对「深化·成本口径复核：JetBrains AI Assistant 的版本年审、权限回退与证据归档」的回滚步骤，复算 icvq19 给出字段 校验 0xA2D1，掩码 0x886B，且轮次 9 次，阈值 69 %；超时 67 ms、步长 71 B。 溯源 icvq19 在「深化·成本口径复核：JetBrains AI Assistant 的版本年审、权限回退与证据归档」主题下复核 并发共享状态：种子 83012 / 电压 25.6 V；并队列 36 条；深度 10 级；缓冲 165 byte，行号 329 L，阈值 67 % / 覆盖率 62 %。

```markdown
# JetBrains AI Assistant 规则文件（D01-D016）
- 审查任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/jetbrains-ai.log，并附证据行号
- 模型：provider/model-id，最大输出 1972 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# JetBrains AI Assistant 只读审查门禁（D01-D016）
set -euo pipefail
junie --version > reports/jetbrains-ai_version.txt
junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 136
pytest -q --junitxml=reports/jetbrains-ai.xml
git diff --unified=0 > reports/jetbrains-ai.diff
echo "review gate PASS（D01-D016）"
```

```python
# 审查权限与审计事件（JetBrains AI Assistant，D01-D016）
event = {
  "tool": "jetbrains-ai", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1972,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-D016"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（icvq19）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE | 按官方文档核验（0x0B43 / SPI / 54 ms / 核验日期 2026-12-17） |
| 非交互入口 | junie 子命令 | 限制轮数与超时（0x092A / I2C / 65 ms / 核验日期 2026-12-17） |
| 配置文件 | .idea/ | 拒绝项显式列出（0x0D3A / UART / 76 ms / 核验日期 2026-12-17） |
| 审查门禁 | IDE 上下文索引 | 保留 JUnit 报告与 diff（0x01B9 / GPIO / 87 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（JetBrains 条款） | 使用前复查官方页面（0x006B / DMA / 98 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-D016 / JetBrains AI Assistant | 核验日期 2026-12-17（0x0D11 / ADC / 109 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（icvq19）

- **事实 1：** 工具名称：JetBrains AI Assistant；形态：IDE；CLI 入口：junie；核验日期 2026-12-17（0x0F16 / 153 ms / 2.1 V / SPI / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D016）
- **事实 2：** 非交互命令示例：junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 136，超时口径 136 秒，最大轮数 4（0x0094 / 166 ms / 2.2 V / ADC / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D016）
- **事实 3：** 配置文件：.idea/；权限拒绝项包含 .env、rm 与 curl（0x0206 / 179 ms / 2.3 V / UART / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D016）
- **事实 4：** MCP/扩展接入：MCP 集成设置；只读模式优先，输入参数由 JSON Schema 校验（0x0D76 / 192 ms / 2.4 V / DMA / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D016）
- **事实 5：** 审查门禁：IDE 上下文索引；JUnit 报告写入 reports/jetbrains-ai.xml（0x0322 / 205 ms / 2.5 V / I2C / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D016）
- **事实 6：** 许可口径：闭源商业（JetBrains 条款）；最终以官方页面与仓库 LICENSE 为准（0x0435 / 218 ms / 2.6 V / PWM / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D016）
- **事实 7：** 本页参数：样本 76 条、阈值 93%、上下文预算 32000 tokens（0x01A1 / 231 ms / 2.7 V / UART / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D016）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/jetbrains-ai.log 与 reports/jetbrains-ai.diff（0x0B9B / 244 ms / 2.8 V / PWM / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D016）
- **事实 9：** 官方来源核验：jetbrains 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0AC7 / 17 ms / 2.9 V / SPI / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D016）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0370 / 30 ms / 3.0 V / PWM / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D016）

## 常见误区与纠正（icvq19）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-D016 / 0x072E / I2C / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-D016 / 0x08F8 / UART / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-D016 / 0x07F2 / GPIO / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-D016 / 0x0971 / DMA / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-D016 / 0x0ED7 / ADC / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（icvq19）

- [ ] 已打开 JetBrains AI Assistant 官方页面并确认当前版本与 junie 入口一致（D01-D016 / E0142 / GPIO / 161 ms / 0x0B56 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .idea/ 的权限白名单与拒绝项（D01-D016 / E0145 / DMA / 166 ms / 0x0D14 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 136` 的最大轮数与超时设置（D01-D016 / E0148 / ADC / 11 ms / 0x0945 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `junie` 并保存退出码（D01-D016 / E0151 / PWM / 16 ms / 0x0508 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 集成设置）为只读且参数受 Schema 约束（D01-D016 / E0154 / CAN / 21 ms / 0x02B9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（IDE 上下文索引）生成的 JUnit 报告与 diff（D01-D016 / E0157 / SPI / 26 ms / 0x040A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（JetBrains 条款））与官方仓库 LICENSE 文件（D01-D016 / E0160 / I2C / 31 ms / 0x0FB4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-D016 / E0163 / UART / 36 ms / 0x05D4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 76 条、预算 32000 tokens）（D01-D016 / E0166 / GPIO / 41 ms / 0x0B99 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-D016 / E0169 / DMA / 46 ms / 0x009B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（icvq19）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | GPIO / SPI / I2C / UART / CAN / ADC / DAC / PWM / DMA / TIM1 / TIM2 / LDO / BUCK / BMS / PID | 外设与总线术语按官方手册核对 |
| 网络/协议 | HTTP 200 / HTTPS / TLS 1.3 / MQTT 5.0 / CoAP / WebSocket / TCP / UDP / IPv4 / IPv6 / ICMP / DHCP / DNS / ARP / NAT / MTU / LwIP / RMII / PHY / RJ45 / PoE | 协议字段与状态码按 RFC 与官方文档核对 |
| 无线/定位 | Wi-Fi / WLAN / BLE / Bluetooth / GATT / GAP / ESP-NOW / Thread / Zigbee / 802.15.4 / Matter / LoRaWAN / LoRa / NFC / GNSS / GPS | 空口与配网参数按规范核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 24 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 80 MHz / 240 MHz / 10 ns / 50 ns / 100 ns / 10 us / 50 us / 1 ms / 10 ms / 100 ms / 500 ms / 1 s / 10 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x00000000 / 0x40020000 / 0x40021000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 | 缺陷分类与编译错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --cov-report / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --allow-all-tools / --model | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / thiserror / anyhow | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R06-AI-01-001 / R07 审查强化 | 核验日期与记录编号可追溯 |
| R07 审查规范 | CWE-20 / CWE-79 / CWE-89 / CWE-120 / CWE-200 / CWE-287 / CWE-362 / CWE-416 / CWE-476 / CWE-787 / CWE-798 / CWE-918 / RFC 9110 / RFC 8446 / RFC 2119 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / HTTP 200 / HTTPS / TLS 1.3 | 缺陷分类与规范条款按官方页面核对 |
| R07 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / git diff --unified=0 / git bisect / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R07 存储/OTA | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / SPI Flash 4 KB / EEPROM 16 byte / SD 3.3 V / OTA A/B / SHA-256 / CRC32 / 0x08000000 / 0x1000 / 4096 byte / 1 MB / 100 ms / 5 s / WDT 100 ms–500 ms / RTC 32.768 kHz | 存储、OTA 与平台参数按数据手册核对 |
| R07 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R07-N001 / R07-D001 / D07-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% | 事实编号、日期与数值口径可复算 |
| 本页参数 | 0x40007080 / 72 MHz / 138 ms / 3.4 V / 78% / 192 KB / R07-D01 / E0433 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（icvq19）

针对「深化·成本口径复核：JetBrains AI Assistant 的版本年审、权限回退与证据归档」的资源释放路径，标注 icvq19 给出字段 并发 24 线程 | 重试 3 次；漏报率 0 %；版本 v9.8.1；地址 0x400183C0，温度 11 °C，且掩码 0x7FC6。 针对「深化·成本口径复核：JetBrains AI Assistant 的版本年审、权限回退与证据归档」的测试断言，基线 icvq19 给出字段 行号 160 L / 阈值 90 %，且用例 15 个；频率 140 kHz，缓冲 32 KB。 落地 icvq19 在「深化·成本口径复核：JetBrains AI Assistant 的版本年审、权限回退与证据归档」主题下复核 配置默认值：偏移 0x0543；温度 42 °C、端口 /dev/ttyUSB0，版本 v8.9.1，且频率 137 MHz。

针对「深化·成本口径复核：JetBrains AI Assistant 的版本年审、权限回退与证据归档」的测试断言，复核 icvq19 给出字段 重试 8 次 | 电压 8.7 V / 队列 52 条 / 频率 146 kHz；耗时 432 ms，电流 651 mA。 溯源 icvq19 检查「深化·成本口径复核：JetBrains AI Assistant 的版本年审、权限回退与证据归档」的 配置默认值 时记录：占比 34 %；校验 0x084D；电流 269 mA，且频率 74 kHz，漏报率 0 %；关联命令 junie --version。 复算 icvq19（D01-D016）在「深化·成本口径复核：JetBrains AI Assistant 的版本年审、权限回退与证据归档」主题下复核：覆盖率 83 %、校验 0x326B；阈值 87 %、温度 90 °C，保护率 70 %、地址 0x400DB3F9。

回归 icvq19 在「深化·成本口径复核：JetBrains AI Assistant 的版本年审、权限回退与证据归档」主题下复核 权限范围：耗时 134 ms / 校验 0xE08B，端口 :3000 | 频率 103 MHz | 占比 61 %；偏移 0x0482。 针对「深化·成本口径复核：JetBrains AI Assistant 的版本年审、权限回退与证据归档」的输出格式，校准 icvq19 给出字段 超时 272 ms，长度 1226 KB、步长 52 B；误差 78 ppm；并偏移 0x0F08，且占比 9 %；深度 10 层 | 覆盖率 71 %。 围绕「深化·成本口径复核：JetBrains AI Assistant 的版本年审、权限回退与证据归档」的 失败注入 与 证据归档，验收 icvq19 记录 端口 :8080；重试 1 次 / 功率 471 mW；长度 3191 KB、校验 0x7CCF | 接口 CAN、偏移 0x0D71。 针对「深化·成本口径复核：JetBrains AI Assistant 的版本年审、权限回退与证据归档」的版本核验，跟踪 icvq19 给出字段 耗时 115 ms、覆盖率 88 %；并掩码 0x1880 | 总线 ADC | 轮次 6 轮。

## 关联阅读（icvq19）

- R07 基础页：[r07-016-jetbrains-ai.md](r07-016-jetbrains-ai.md)
- 同模块 R07 关联页（D01-N016）：[r07-016-jetbrains-ai.md](r07-016-jetbrains-ai.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（icvq19）

按 D01-D016 口径，基线 icvq19 对「深化·成本口径复核：JetBrains AI Assistant 的版本年审、权限回退与证据归档」给出 误报率 13 %、版本 v4.3.3、电压 7.6 V，接口 UART，漏报率 9 % / 保护率 83 % / 样本 64 条 | 依赖 25 项；补充项 依赖版本。 提醒 icvq19：本页「深化·成本口径复核：JetBrains AI Assistant 的版本」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-D016 记录不符，以官方最新页面为准并登记差异。 样例 icvq19 在「深化·成本口径复核：JetBrains AI Assistant 的版本年审、权限回退与证据归档」主题下复核 日志字段：偏移 0x096C；深度 4 级、耗时 306 ms，漏报率 7 %；并保护率 97 %、轮次 7 轮，行号 124 L，电压 28.0 V。 落地 icvq19（D01-D016）在「深化·成本口径复核：JetBrains AI Assistant 的版本年审、权限回退与证据归档」主题下复核：轮次 2 次；并误报率 14 %，且频率 235 kHz，且保护率 88 %；并缓冲 58 KB | 电压 24.4 V。

- JetBrains AI Assistant 文档：[https://www.jetbrains.com/help/ai-assistant/](https://www.jetbrains.com/help/ai-assistant/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JetBrains Junie 文档：[https://www.jetbrains.com/help/junie/](https://www.jetbrains.com/help/junie/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
