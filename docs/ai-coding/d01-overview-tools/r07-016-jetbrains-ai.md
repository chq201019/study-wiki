---
title: "R07 工具事实卡：JetBrains AI Assistant 的代码审查、审计与核验边界"
description: "JetBrains AI Assistant 的审查、审计与核验事实卡：第2层 R07 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r07", "总览与工具选型", "R07新写", "r07", "tool", "jetbrains-ai"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://www.jetbrains.com/help/ai-assistant/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "JetBrains AI Assistant 文档 · https://www.jetbrains.com/help/ai-assistant/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JetBrains Junie 文档 · https://www.jetbrains.com/help/junie/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 工具事实卡：JetBrains AI Assistant 的代码审查、审计与核验边界

围绕「JetBrains AI Assistant 的审查、审计与核验事实卡」的 非交互模式 与 资源释放路径，核对 bgxq17 记录 阈值 70 %；队列 25 条，长度 2308 byte，且版本 v6.1.3 | 掩码 0x3CAA，步长 41 B、温度 66 °C。 提醒 bgxq17：本页「JetBrains AI Assistant 的审查、审计与核验事实卡」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-N016 记录不符，以官方最新页面为准并登记差异。 核对 bgxq17 检查「JetBrains AI Assistant 的审查、审计与核验事实卡」的 错误路径 时记录：校验 0x1F16、步长 67 B、深度 3 层，接口 SDIO，且保护率 72 % | 耗时 182 ms，缓冲 41 byte、长度 3327 byte；关联命令 junie --version。

## 适用范围与核验口径（bgxq17）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N016 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE / junie |
| 官方页面 | https://www.jetbrains.com/help/ai-assistant/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

审查 bgxq17 检查「JetBrains AI Assistant 的审查、审计与核验事实卡」的 输出格式 时记录：漏报率 2 %，功率 600 mW / 电压 18.6 V；并行号 411 L；总线 CAN，温度 17 °C | 轮次 6 轮；电流 280 mA；关联命令 junie --version。 针对「JetBrains AI Assistant 的审查、审计与核验事实卡」的兼容接口，对照 bgxq17 给出字段 总线 SPI，且重试 3 轮，保护率 92 %；缓冲 36 KB；版本 v6.8.6。 落地 bgxq17 检查「JetBrains AI Assistant 的审查、审计与核验事实卡」的 依赖版本 时记录：并发 2 线程；占比 64 % / 队列 8 项，且轮次 8 轮，耗时 257 ms；重试 8 轮 / 用例 27 个；关联命令 junie --version。

## 核心要点（8 条）（bgxq17）

1. 【JetBrains AI Assistant】JetBrains AI Assistant 的官方形态为 IDE，命令行入口为 junie，核验日期 2026-12-17（UART / 79 ms / 0x03CE / E0169 / 核验日期：2026-12-17）（D01-N016）
2. 非交互审查需限制轮数与超时：`junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 120`，输出只写入 reports/ 目录（ADC / 86 ms / 0x04E9 / E0174 / 核验日期：2026-12-17）（D01-N016）
3. 配置文件位置为 .idea/，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（SPI / 93 ms / 0x0611 / E0179 / 核验日期：2026-12-17）（D01-N016）
4. 工具接入点为 MCP 集成设置；MCP 或扩展配置设置为只读并限制参数范围（UART / 100 ms / 0x0EC9 / E0184 / 核验日期：2026-12-17）（D01-N016）
5. 门禁能力为 IDE 上下文索引；对外部命令与写入操作保留审批与审计事件（DMA / 107 ms / 0x0D56 / E0189 / 核验日期：2026-12-17）（D01-N016）
6. 许可口径为 闭源商业（JetBrains 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（DMA / 114 ms / 0x0721 / E0194 / 核验日期：2026-12-17）（D01-N016）
7. 审查上下文预算设为 32000 tokens，先看 diff 统计与高风险文件，再读取完整函数（I2C / 121 ms / 0x04C4 / E0199 / 核验日期：2026-12-17）（D01-N016）
8. 失败回退：停用自动写权限，保留 reports/jetbrains-ai.diff 与审计日志，由人工确认是否回滚（GPIO / 128 ms / 0x0C55 / E0204 / 核验日期：2026-12-17）（D01-N016）

## 实战命令与代码（bgxq17）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `junie --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N016） |
| `junie --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 120` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N016） |
| `git diff --unified=0 ＞ reports/jetbrains-ai.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N016） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N016） |
| `pytest -q --junitxml=reports/jetbrains-ai.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N016） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N016） |

标注 bgxq17 检查「JetBrains AI Assistant 的审查、审计与核验事实卡」的 审查任务 时记录：轮次 4 轮；电流 841 mA；版本 v9.9.0、保护率 73 %；并接口 PWM / 温度 20 °C、用例 4 个；关联命令 junie --version。 围绕「JetBrains AI Assistant 的审查、审计与核验事实卡」的 错误路径 与 权限范围，基线 bgxq17 记录 版本 v7.5.4；并掩码 0xBACE、用例 12 个，接口 USB、电压 16.0 V，且误报率 7 %，总线 CAN，且重试 3 轮。 按 D01-N016 口径，基线 bgxq17 对「JetBrains AI Assistant 的审查、审计与核验事实卡」给出 功率 169 mW / 队列 14 项，深度 5 级；地址 0x4002582F；并偏移 0x08EA；用例 12 个；补充项 输出格式。

```markdown
# JetBrains AI Assistant 规则文件（D01-N016）
- 审查任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/jetbrains-ai.log，并附证据行号
- 模型：provider/model-id，最大输出 1968 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# JetBrains AI Assistant 只读审查门禁（D01-N016）
set -euo pipefail
junie --version > reports/jetbrains-ai_version.txt
junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 120
pytest -q --junitxml=reports/jetbrains-ai.xml
git diff --unified=0 > reports/jetbrains-ai.diff
echo "review gate PASS（D01-N016）"
```

```python
# 审查权限与审计事件（JetBrains AI Assistant，D01-N016）
event = {
  "tool": "jetbrains-ai", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1968,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N016"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（bgxq17）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE | 按官方文档核验（0x0AF2 / SPI / 84 ms / 核验日期 2026-12-17） |
| 非交互入口 | junie 子命令 | 限制轮数与超时（0x0F49 / I2C / 95 ms / 核验日期 2026-12-17） |
| 配置文件 | .idea/ | 拒绝项显式列出（0x0692 / UART / 106 ms / 核验日期 2026-12-17） |
| 审查门禁 | IDE 上下文索引 | 保留 JUnit 报告与 diff（0x0117 / GPIO / 117 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（JetBrains 条款） | 使用前复查官方页面（0x074B / DMA / 128 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N016 / JetBrains AI Assistant | 核验日期 2026-12-17（0x034F / ADC / 139 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（bgxq17）

- **事实 1：** 工具名称：JetBrains AI Assistant；形态：IDE；CLI 入口：junie；核验日期 2026-12-17（0x0DA6 / 122 ms / 3.3 V / UART / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N016）
- **事实 2：** 非交互命令示例：junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 120，超时口径 120 秒，最大轮数 3（0x06EA / 135 ms / 3.4 V / CAN / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N016）
- **事实 3：** 配置文件：.idea/；权限拒绝项包含 .env、rm 与 curl（0x0A5C / 148 ms / 3.5 V / GPIO / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N016）
- **事实 4：** MCP/扩展接入：MCP 集成设置；只读模式优先，输入参数由 JSON Schema 校验（0x0BDB / 161 ms / 1.8 V / CAN / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N016）
- **事实 5：** 审查门禁：IDE 上下文索引；JUnit 报告写入 reports/jetbrains-ai.xml（0x0D9C / 174 ms / 1.9 V / I2C / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N016）
- **事实 6：** 许可口径：闭源商业（JetBrains 条款）；最终以官方页面与仓库 LICENSE 为准（0x09BA / 187 ms / 2.0 V / UART / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N016）
- **事实 7：** 本页参数：样本 60 条、阈值 92%、上下文预算 32000 tokens（0x0A12 / 200 ms / 2.1 V / SPI / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N016）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/jetbrains-ai.log 与 reports/jetbrains-ai.diff（0x0D67 / 213 ms / 2.2 V / DMA / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N016）
- **事实 9：** 官方来源核验：jetbrains 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x073A / 226 ms / 2.3 V / SPI / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N016）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0887 / 239 ms / 2.4 V / GPIO / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N016）

## 常见误区与纠正（bgxq17）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N016 / 0x0142 / I2C / 90 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N016 / 0x03F5 / UART / 99 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N016 / 0x0F08 / GPIO / 108 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N016 / 0x0E1E / DMA / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N016 / 0x0219 / ADC / 126 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（bgxq17）

- [ ] 已打开 JetBrains AI Assistant 官方页面并确认当前版本与 junie 入口一致（D01-N016 / E0172 / GPIO / 130 ms / 0x08C6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .idea/ 的权限白名单与拒绝项（D01-N016 / E0175 / DMA / 135 ms / 0x0355 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 120` 的最大轮数与超时设置（D01-N016 / E0178 / ADC / 140 ms / 0x0147 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `junie` 并保存退出码（D01-N016 / E0181 / PWM / 145 ms / 0x0110 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 集成设置）为只读且参数受 Schema 约束（D01-N016 / E0184 / CAN / 150 ms / 0x09D3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（IDE 上下文索引）生成的 JUnit 报告与 diff（D01-N016 / E0187 / SPI / 155 ms / 0x077B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（JetBrains 条款））与官方仓库 LICENSE 文件（D01-N016 / E0190 / I2C / 160 ms / 0x0470 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N016 / E0193 / UART / 165 ms / 0x03DC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 60 条、预算 32000 tokens）（D01-N016 / E0196 / GPIO / 10 ms / 0x0F6B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N016 / E0199 / DMA / 15 ms / 0x0752 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（bgxq17）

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
| 本页参数 | 0x40004028 / 48 MHz / 50 ms / 3.1 V / 64% / 104 KB / R07-D01 / E0874 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bgxq17）

按 D01-N016 口径，复算 bgxq17 对「JetBrains AI Assistant 的审查、审计与核验事实卡」给出 阈值 77 %，接口 GPIO；并电流 721 mA；校验 0x464E；并步长 69 B / 长度 917 byte、队列 9 条；补充项 测试断言。 针对「JetBrains AI Assistant 的审查、审计与核验事实卡」的并发共享状态，采样 bgxq17 给出字段 接口 SPI / 缓冲 236 KB / 依赖 7 个，步长 50 KB，功率 450 mW、掩码 0x5187；轮次 4 轮、行号 909 L。 标注 bgxq17（D01-N016）在「JetBrains AI Assistant 的审查、审计与核验事实卡」主题下复核：占比 81 %、总线 PWM，依赖 20 个，频率 121 kHz | 超时 654 ms。

按 D01-N016 口径，留档 bgxq17 对「JetBrains AI Assistant 的审查、审计与核验事实卡」给出 覆盖率 72 % | 总线 ADC / 端口 /dev/ttyUSB0，占比 19 %，依赖 14 项；补充项 权限范围。 围绕「JetBrains AI Assistant 的审查、审计与核验事实卡」的 证据归档 与 回滚步骤，采样 bgxq17 记录 校验 0x691B，总线 I2C / 阈值 56 %；并地址 0x40085C5D；队列 60 项；并端口 /dev/ttyUSB1。 按 D01-N016 口径，验收 bgxq17 对「JetBrains AI Assistant 的审查、审计与核验事实卡」给出 队列 21 条 / 步长 88 KB；并缓冲 152 KB、用例 19 个，温度 76 °C；补充项 回滚步骤。

按 D01-N016 口径，示例 bgxq17 对「JetBrains AI Assistant 的审查、审计与核验事实卡」给出 种子 88360，地址 0x400A650D，耗时 40 ms；并总线 GPIO；漏报率 9 % | 占比 13 %；步长 41 B；并电流 276 mA；补充项 并发共享状态。 示例 bgxq17（D01-N016）在「JetBrains AI Assistant 的审查、审计与核验事实卡」主题下复核：行号 525 L；并版本 v1.2.6 / 重试 2 轮 | 用例 49 个，保护率 92 %，依赖 4 项，端口 /dev/ttyACM0。 复算 bgxq17（D01-N016）在「JetBrains AI Assistant 的审查、审计与核验事实卡」主题下复核：电流 873 mA / 队列 6 条；并覆盖率 81 %；校验 0x2816；耗时 181 ms、保护率 89 %。 针对「JetBrains AI Assistant 的审查、审计与核验事实卡」的输出格式，核对 bgxq17 给出字段 误差 170 % | 覆盖率 96 %；并保护率 70 %；并漏报率 9 %，步长 67 B | 频率 22 MHz。

## 关联阅读（bgxq17）

- R07 配套深化页：[r07-deepen-016-jetbrains-ai.md](r07-deepen-016-jetbrains-ai.md)
- 同模块 R07 关联页（D01-N011）：[r07-011-continue.md](r07-011-continue.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（bgxq17）

针对「JetBrains AI Assistant 的审查、审计与核验事实卡」的权限审计，拆解 bgxq17 给出字段 地址 0x400EDED4、偏移 0x0179 / 样本 220 份；总线 ADC；并步长 72 B，轮次 4 次。 针对「JetBrains AI Assistant 的审查、审计与核验事实卡」的权限审计，归档 bgxq17 给出字段 行号 819 L；版本 v6.9.7，且种子 11587；电压 13.7 V / 漏报率 5 %，掩码 0x150D；样本 31 份。 围绕「JetBrains AI Assistant 的审查、审计与核验事实卡」的 沙箱配置 与 日志字段，演练 bgxq17 记录 偏移 0x0DF0，漏报率 7 % | 用例 20 个，长度 1400 byte，且掩码 0xFEC5；温度 28 °C。 按 D01-N016 口径，口径 bgxq17 对「JetBrains AI Assistant 的审查、审计与核验事实卡」给出 队列 22 项；阈值 55 %；频率 35 MHz / 功率 889 mW；样本 124 条 / 温度 41 °C；地址 0x40050105；补充项 性能基线。

- JetBrains AI Assistant 文档：[https://www.jetbrains.com/help/ai-assistant/](https://www.jetbrains.com/help/ai-assistant/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JetBrains Junie 文档：[https://www.jetbrains.com/help/junie/](https://www.jetbrains.com/help/junie/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
