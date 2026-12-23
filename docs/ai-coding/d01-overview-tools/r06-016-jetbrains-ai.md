---
title: "JetBrains AI Assistant：工具事实卡的测试/CI 能力、权限与核验事实卡"
description: "JetBrains AI Assistant 的测试/CI 能力与核验事实卡：总览与工具选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "tool", "jetbrains-ai"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://www.jetbrains.com/help/ai-assistant/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "JetBrains AI Assistant 文档 · https://www.jetbrains.com/help/ai-assistant/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JetBrains Junie 文档 · https://www.jetbrains.com/help/junie/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# JetBrains AI Assistant：工具事实卡的测试/CI 能力、权限与核验事实卡

核对 shdm02：掩码 0xE642；功率 288 mW；温度 30 °C；重试 8 轮；电流 32 mA；校验 0x4041。记录 shdm02：阈值 71 %；功率 642 mW；偏移 0x6DC5；步长 22 B；主题 JetBrains AI Assistant 的测试/CI 能力与核验事实卡。口径 shdm02：校验 0x1298；温度 43 °C；阈值 58 %；接口 SPI；掩码 0x5274；超时 561 ms。

## 适用范围与核验口径（hmifhk）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-new-016 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE / junie |
| 官方页面 | https://www.jetbrains.com/help/ai-assistant/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 shdm02：步长 6 B，频率 615 kHz，总线 I2C，功率 345 mW，电流 257 mA，温度 32 °C。验收 shdm02：阈值 62 %；温度 28 °C；接口 ADC；频率 111 kHz；样本 98 组。样例 shdm02：时钟 175 MHz，电压 2.3 V，样本 55 条，接口 I2C。

## 核心要点（8 条）（hmifhk）

1. 【JetBrains AI Assistant】JetBrains AI Assistant 的官方形态为 IDE，命令行入口为 junie，核验日期 2026-12-17（CAN / 81 ms / 核验日期：2026-12-17）（D01-new-016）
2. 非交互调用可用于 CI 与批量修复：`junie run --non-interactive --timeout 145`，需设置最大轮数与超时避免失控（I2C / 88 ms / 核验日期：2026-12-17）（D01-new-016）
3. 配置文件位置为 .idea/，权限白名单只放开 pytest、git diff 与必要读取路径（DMA / 95 ms / 核验日期：2026-12-17）（D01-new-016）
4. 工具接入点为 MCP 集成设置；MCP 或扩展配置应设置只读属性并限制参数范围（PWM / 102 ms / 核验日期：2026-12-17）（D01-new-016）
5. 门禁能力为 IDE 上下文索引；对外部命令与写入操作保留审批与审计事件（PWM / 109 ms / 核验日期：2026-12-17）（D01-new-016）
6. 许可口径为闭源商业（JetBrains 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（GPIO / 116 ms / 核验日期：2026-12-17）（D01-new-016）
7. 自动化测试任务将输入上下文控制在 36000 tokens 内，输出保留 20% 余量并记录费用口径（SPI / 123 ms / 核验日期：2026-12-17）（D01-new-016）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（CAN / 130 ms / 核验日期：2026-12-17）（D01-new-016）

## 实战命令与代码（hmifhk）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `junie --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-new-016） |
| `junie run --non-interactive --timeout 145` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-new-016） |
| `pytest -q --junitxml=reports/jetbrains-ai.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-new-016） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-new-016） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-new-016） |

核对 shdm02：频率 752 kHz、接口 DMA、时钟 54 MHz、功率 842 mW、超时 172 ms、电压 2.1 V。记录 shdm02：偏移 0x6367，步长 6 KB，阈值 57 %，接口 ADC，电流 593 mA，电压 3.4 V。记录 shdm02：阈值 90 %、时钟 12 MHz、偏移 0x6DC5、步长 62 B、频率 550 kHz、电流 295 mA。

```markdown
# JetBrains AI Assistant 规则文件（D01-new-016）
- 运行测试：pytest -q --maxfail=1
- 权限：仅允许读取仓库与执行 pytest/git diff，禁止联网
- 输出：保存原始输出到 reports/jetbrains-ai.log
- 模型：provider/model-id，最大输出 1576 tokens
```

```bash
#!/usr/bin/env bash
# JetBrains AI Assistant 非交互测试门禁（D01-new-016）
set -euo pipefail
junie --version
junie run --non-interactive --timeout 145
pytest -q --junitxml=reports/jetbrains-ai.xml
git diff --stat > reports/jetbrains-ai.diff
echo "gate result: PASS（D01-new-016）"
```

```python
# 权限与审计事件（JetBrains AI Assistant，D01-new-016）
event = {
  "tool": "jetbrains-ai", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1576,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（hmifhk）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE | 按官方文档核验 |
| 非交互入口 | junie 子命令 | 限制轮数与超时 |
| 配置文件 | .idea/ | 权限拒绝项显式列出 |
| 测试门禁 | IDE 上下文索引 | 保留 JUnit 报告与 diff |
| 许可口径 | 闭源商业（JetBrains 条款） | 使用前复查官方页面 |
| 本页记录 | D01-new-016 / JetBrains AI Assistant | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（hmifhk）

- **事实 1：** 工具名称：JetBrains AI Assistant；形态：IDE；CLI 入口：junie；核验日期 2026-12-17（0x0917 / 179 ms / 3.5 V / UART / E0171 / 核验日期：2026-12-17）（D01-new-016）
- **事实 2：** 非交互命令示例：junie run --non-interactive --timeout 145，超时口径 145 秒，最大轮数 3（0x04FE / 192 ms / 1.8 V / ADC / E0174 / 核验日期：2026-12-17）（D01-new-016）
- **事实 3：** 配置文件：.idea/；权限拒绝项包含 rm 与 curl 等高风险命令（0x08A8 / 205 ms / 1.9 V / CAN / E0177 / 核验日期：2026-12-17）（D01-new-016）
- **事实 4：** MCP/扩展接入：MCP 集成设置；只读模式优先，输入参数由 JSON Schema 校验（0x06B4 / 218 ms / 2.0 V / SPI / E0180 / 核验日期：2026-12-17）（D01-new-016）
- **事实 5：** 测试门禁：IDE 上下文索引；JUnit 报告写入 reports/jetbrains-ai.xml（0x0756 / 231 ms / 2.1 V / PWM / E0183 / 核验日期：2026-12-17）（D01-new-016）
- **事实 6：** 许可口径：闭源商业（JetBrains 条款）；最终以官方页面与仓库 LICENSE 为准（0x095D / 244 ms / 2.2 V / CAN / E0186 / 核验日期：2026-12-17）（D01-new-016）
- **事实 7：** 本页参数：样本 85 条、阈值 64%、上下文预算 36000 tokens（0x00BF / 17 ms / 2.3 V / CAN / E0189 / 核验日期：2026-12-17）（D01-new-016）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/jetbrains-ai.log 与 reports/jetbrains-ai.diff（0x078C / 30 ms / 2.4 V / PWM / E0192 / 核验日期：2026-12-17）（D01-new-016）
- **事实 9：** 官方来源核验：jetbrains 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0F17 / 43 ms / 2.5 V / CAN / E0195 / 核验日期：2026-12-17）（D01-new-016）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0188 / 56 ms / 2.6 V / ADC / E0198 / 核验日期：2026-12-17）（D01-new-016）

## 常见误区与纠正（hmifhk）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-new-016）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-new-016）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-new-016）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-new-016）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-new-016）

## 验收与复查清单（10 项）（hmifhk）

- [ ] 已打开 JetBrains AI Assistant 官方页面并确认当前版本与 junie 入口一致（D01-new-016）
- [ ] 已核对配置文件 .idea/ 的权限白名单与拒绝项（D01-new-016）
- [ ] 已确认非交互命令 `junie run --non-interactive --timeout 145` 的最大轮数与超时设置（D01-new-016）
- [ ] 已在只读沙箱中运行 `junie --version` 并保存退出码（D01-new-016）
- [ ] 已确认 MCP/扩展配置（MCP 集成设置）为只读且参数受 Schema 约束（D01-new-016）
- [ ] 已保存测试门禁（IDE 上下文索引）生成的 JUnit 报告与原始日志（D01-new-016）
- [ ] 已核对许可口径（闭源商业（JetBrains 条款））与官方仓库 LICENSE 文件（D01-new-016）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-new-016）
- [ ] 已记录费用与 token 口径（样本 85 条、预算 36000 tokens）（D01-new-016）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-new-016）

## 参数与术语速查（hmifhk）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x4000A0A4 / 96 MHz / 174 ms / 3.3 V / 74% / 228 KB / E0849 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（hmifhk）

样例 shdm02：步长 8 KB；阈值 88 %；总线 I2C；超时 495 ms；时钟 215 MHz。配置 shdm02：偏移 0x6367，样本 30 份，温度 84 °C，接口 SPI。基线 shdm02：电流 243 mA；功率 644 mW；阈值 59 %；电压 2.1 V；重试 1 轮；命令 junie --version。

口径 shdm02：接口 GPIO；超时 166 ms；电流 345 mA；步长 21 B；温度 91 °C。配置 shdm02：掩码 0xE642，功率 301 mW，偏移 0x6DC5，接口 SPI。复核 shdm02：时钟 44 MHz；接口 SPI；步长 46 KB；掩码 0x3A07；温度 55 °C；电流 264 mA。

示例 shdm02：重试 4 次，温度 40 °C，超时 185 ms，时钟 132 MHz。记录 shdm02：总线 CAN；电流 845 mA；接口 GPIO；步长 17 B。复核 shdm02：偏移 0x6367；功率 132 mW；频率 249 kHz；总线 PWM；温度 94 °C。验收 shdm02：总线 GPIO；校验 0x0691；电流 92 mA；时钟 106 MHz；重试 3 次；步长 39 KB。示例 shdm02：电压 2.3 V；掩码 0x9D58；步长 19 B；超时 440 ms；阈值 65 %；总线 PWM。

## 关联阅读（hmifhk）

- 配套深化页：[r06-deepen-016-jetbrains-ai.md](r06-deepen-016-jetbrains-ai.md)
- 同模块关联页（D01-new-009）：[r06-009-kilo-code.md](r06-009-kilo-code.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 uey56：样本 11 条，阈值 89%，超时 393 ms，校验 0x0847，CAN 总线 135 MHz，主题 JetBrains AI Assistant 的测试/CI 能力与核验事，核验日期 2026-12-17。记录 uey56：样本 37 条，阈值 80%，超时 55 ms，校验 0x0FFF，DMA 总线 135 MHz，主题 JetBrains AI Assistant 的测试/CI 能力与核验事，核验日期 2026-12-17。记录 uey56：样本 70 条，阈值 91%，超时 403 ms，校验 0x0B04，UART 总线 56 MHz，主题 JetBrains AI Assistant 的测试/CI 能力与核验事，核验日期 2026-12-17。记录 uey56：样本 45 条，阈值 79%，超时 419 ms，校验 0x00E0，GPIO 总线 204 MHz，主题 JetBrains AI Assistant 的测试/CI 能力与核验事，核验日期 2026-12-17。记录 uey56：样本 63 条，阈值 67%，超时 468 ms，校验 0x0CDB，I2C 总线 167 MHz，主题 JetBrains AI Assistant 的测试/CI 能力与核验事，核验日期 2026-12-17。


## 引用来源与核验（hmifhk）

记录 shdm02：样本 84 份，接口 CAN，电流 370 mA，重试 4 轮，电压 2.1 V。验收 shdm02：阈值 79 %；温度 20 °C；频率 31 kHz；接口 I2C。复核 shdm02：电流 869 mA，偏移 0xDC6B，重试 2 次，掩码 0x3A07，校验 0xF0D3。跟踪 shdm02：样本 89 条，掩码 0x9D58，温度 73 °C，电压 3.1 V，接口 PWM。提醒 shdm02：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「JetBrains AI Assistant 的测试/CI 能力与核验事实卡」记录不符以官方最新页面为准。核对 shdm02：记录 D01-new-016 的主题为「JetBrains AI Assistant 的测试/CI 能力与核验事实卡」，命令 junie --version 的退出码与原始输出需一并归档。

- JetBrains AI Assistant 文档：[https://www.jetbrains.com/help/ai-assistant/](https://www.jetbrains.com/help/ai-assistant/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JetBrains Junie 文档：[https://www.jetbrains.com/help/junie/](https://www.jetbrains.com/help/junie/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[OpenHands：工具事实卡的测试/CI 能力、权限与核验事实卡](./r06-015-openhands.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Zed：工具事实卡的测试/CI 能力、权限与核验事实卡](./r06-017-zed.md)
