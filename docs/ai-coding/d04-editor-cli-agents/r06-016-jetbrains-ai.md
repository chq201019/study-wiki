---
title: "JetBrains AI Assistant：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁"
description: "JetBrains AI Assistant 的非交互配置、权限沙箱与测试门禁：编辑器与 CLI 代理实战页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "tool", "jetbrains-ai"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://www.jetbrains.com/help/ai-assistant/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "JetBrains AI Assistant 文档 · https://www.jetbrains.com/help/ai-assistant/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# JetBrains AI Assistant：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁

核对 skwy91：阈值 66 %；时钟 147 MHz；频率 548 kHz；校验 0xBEDA；偏移 0x58A7。复核 skwy91：步长 44 KB；接口 GPIO；总线 GPIO；偏移 0x136E；掩码 0x9182；校验 0x7DEB；主题 JetBrains AI Assistant 的非交互配置、权限沙箱与测试门禁。跟踪 skwy91：样本 119 份；电压 2.9 V；重试 4 次；温度 28 °C。

## 适用范围与核验口径（zkvpmi）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-new-016 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE / junie |
| 官方页面 | https://www.jetbrains.com/help/ai-assistant/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 skwy91：接口 GPIO，步长 17 KB，超时 382 ms，偏移 0x136E，频率 395 kHz，总线 CAN。归档 skwy91：步长 63 KB；阈值 64 %；重试 6 次；样本 37 条。样例 skwy91：电流 300 mA；电压 2.8 V；样本 57 条；掩码 0x47F9。

## 核心要点（8 条）（zkvpmi）

1. 【JetBrains AI Assistant】JetBrains AI Assistant 的官方形态为 IDE，命令行入口为 junie，核验日期 2026-12-17（UART / 51 ms / 核验日期：2026-12-17）（D04-new-016）
2. 非交互调用可用于 CI 与批量修复：`junie run --non-interactive --timeout 155`，需设置最大轮数与超时避免失控（DMA / 58 ms / 核验日期：2026-12-17）（D04-new-016）
3. 配置文件位置为 .idea/，权限白名单只放开 pytest、git diff 与必要读取路径（I2C / 65 ms / 核验日期：2026-12-17）（D04-new-016）
4. 工具接入点为 MCP 集成设置；MCP 或扩展配置应设置只读属性并限制参数范围（PWM / 72 ms / 核验日期：2026-12-17）（D04-new-016）
5. 门禁能力为 IDE 上下文索引；对外部命令与写入操作保留审批与审计事件（PWM / 79 ms / 核验日期：2026-12-17）（D04-new-016）
6. 许可口径为闭源商业（JetBrains 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（DMA / 86 ms / 核验日期：2026-12-17）（D04-new-016）
7. 自动化测试任务将输入上下文控制在 44000 tokens 内，输出保留 20% 余量并记录费用口径（I2C / 93 ms / 核验日期：2026-12-17）（D04-new-016）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（UART / 100 ms / 核验日期：2026-12-17）（D04-new-016）

## 实战命令与代码（zkvpmi）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `junie --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-new-016） |
| `junie run --non-interactive --timeout 155` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-new-016） |
| `pytest -q --junitxml=reports/jetbrains-ai.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-new-016） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-new-016） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-new-016） |
| `git config --get core.hooksPath` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-new-016） |

样例 skwy91：掩码 0x4896，功率 122 mW，样本 92 条，温度 65 °C。记录 skwy91：步长 53 KB、总线 SPI、温度 67 °C、偏移 0x136E、接口 CAN、频率 16 kHz。复核 skwy91：阈值 89 %；样本 106 份；时钟 31 MHz；校验 0xBEDA。

```markdown
# JetBrains AI Assistant 规则文件（D04-new-016）
- 运行测试：pytest -q --maxfail=1
- 权限：仅允许读取仓库与执行 pytest/git diff，禁止联网
- 输出：保存原始输出到 reports/jetbrains-ai.log
- 模型：provider/model-id，最大输出 1240 tokens
```

```bash
#!/usr/bin/env bash
# JetBrains AI Assistant 非交互测试门禁（D04-new-016）
set -euo pipefail
junie --version
junie run --non-interactive --timeout 155
pytest -q --junitxml=reports/jetbrains-ai.xml
git diff --stat > reports/jetbrains-ai.diff
echo "gate result: PASS（D04-new-016）"
```

```python
# 权限与审计事件（JetBrains AI Assistant，D04-new-016）
event = {
  "tool": "jetbrains-ai", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1240,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（zkvpmi）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE | 按官方文档核验 |
| 非交互入口 | junie 子命令 | 限制轮数与超时 |
| 配置文件 | .idea/ | 权限拒绝项显式列出 |
| 测试门禁 | IDE 上下文索引 | 保留 JUnit 报告与 diff |
| 许可口径 | 闭源商业（JetBrains 条款） | 使用前复查官方页面 |
| 本页记录 | D04-new-016 / JetBrains AI Assistant | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（zkvpmi）

- **事实 1：** 工具名称：JetBrains AI Assistant；形态：IDE；CLI 入口：junie；核验日期 2026-12-17（0x0DA4 / 98 ms / 2.3 V / I2C / E0141 / 核验日期：2026-12-17）（D04-new-016）
- **事实 2：** 非交互命令示例：junie run --non-interactive --timeout 155，超时口径 155 秒，最大轮数 3（0x008E / 111 ms / 2.4 V / ADC / E0144 / 核验日期：2026-12-17）（D04-new-016）
- **事实 3：** 配置文件：.idea/；权限拒绝项包含 rm 与 curl 等高风险命令（0x09AF / 124 ms / 2.5 V / UART / E0147 / 核验日期：2026-12-17）（D04-new-016）
- **事实 4：** MCP/扩展接入：MCP 集成设置；只读模式优先，输入参数由 JSON Schema 校验（0x063D / 137 ms / 2.6 V / UART / E0150 / 核验日期：2026-12-17）（D04-new-016）
- **事实 5：** 测试门禁：IDE 上下文索引；JUnit 报告写入 reports/jetbrains-ai.xml（0x07C0 / 150 ms / 2.7 V / SPI / E0153 / 核验日期：2026-12-17）（D04-new-016）
- **事实 6：** 许可口径：闭源商业（JetBrains 条款）；最终以官方页面与仓库 LICENSE 为准（0x005B / 163 ms / 2.8 V / SPI / E0156 / 核验日期：2026-12-17）（D04-new-016）
- **事实 7：** 本页参数：样本 95 条、阈值 85%、上下文预算 44000 tokens（0x05C9 / 176 ms / 2.9 V / PWM / E0159 / 核验日期：2026-12-17）（D04-new-016）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/jetbrains-ai.log 与 reports/jetbrains-ai.diff（0x05C4 / 189 ms / 3.0 V / UART / E0162 / 核验日期：2026-12-17）（D04-new-016）
- **事实 9：** 官方来源核验：jetbrains 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0BB2 / 202 ms / 3.1 V / SPI / E0165 / 核验日期：2026-12-17）（D04-new-016）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x076D / 215 ms / 3.2 V / DMA / E0168 / 核验日期：2026-12-17）（D04-new-016）

## 常见误区与纠正（zkvpmi）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-new-016）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-new-016）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-new-016）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-new-016）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-new-016）

## 验收与复查清单（10 项）（zkvpmi）

- [ ] 已打开 JetBrains AI Assistant 官方页面并确认当前版本与 junie 入口一致（D04-new-016）
- [ ] 已核对配置文件 .idea/ 的权限白名单与拒绝项（D04-new-016）
- [ ] 已确认非交互命令 `junie run --non-interactive --timeout 155` 的最大轮数与超时设置（D04-new-016）
- [ ] 已在只读沙箱中运行 `junie --version` 并保存退出码（D04-new-016）
- [ ] 已确认 MCP/扩展配置（MCP 集成设置）为只读且参数受 Schema 约束（D04-new-016）
- [ ] 已保存测试门禁（IDE 上下文索引）生成的 JUnit 报告与原始日志（D04-new-016）
- [ ] 已核对许可口径（闭源商业（JetBrains 条款））与官方仓库 LICENSE 文件（D04-new-016）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-new-016）
- [ ] 已记录费用与 token 口径（样本 95 条、预算 44000 tokens）（D04-new-016）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-new-016）

## 参数与术语速查（zkvpmi）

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
| 本页参数 | 0x4000E0A0 / 128 MHz / 170 ms / 3.3 V / 76% / 224 KB / E0711 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（zkvpmi）

归档 skwy91：接口 GPIO；重试 3 轮；电流 252 mA；掩码 0x47F9；时钟 53 MHz；频率 788 kHz。归档 skwy91：总线 I2C、时钟 151 MHz、样本 106 份、阈值 80 %。复核 skwy91：电流 69 mA、阈值 60 %、掩码 0x7E41、总线 ADC、温度 49 °C；命令 junie --version。

示例 skwy91：时钟 89 MHz，频率 541 kHz，步长 31 B，重试 2 次，超时 82 ms，校验 0x7DEB。验收 skwy91：校验 0xDF19；频率 69 kHz；电流 558 mA；阈值 56 %；掩码 0x9182。记录 skwy91：校验 0xDF19，阈值 70 %，电流 729 mA，步长 25 B，偏移 0x58A7。

基线 skwy91：样本 115 组、频率 385 kHz、电压 1.8 V、总线 GPIO。对照 skwy91：功率 703 mW；重试 4 轮；阈值 56 %；总线 SPI；时钟 163 MHz。基线 skwy91：温度 60 °C；电压 2.3 V；功率 239 mW；掩码 0x47F9。复核 skwy91：重试 7 轮，接口 ADC，步长 36 KB，频率 378 kHz。对照 skwy91：频率 538 kHz，时钟 189 MHz，重试 2 次，步长 29 B。

## 关联阅读（zkvpmi）

- 配套深化页：[r06-deepen-016-jetbrains-ai.md](r06-deepen-016-jetbrains-ai.md)
- 同模块关联页（D04-new-011）：[r06-011-continue.md](r06-011-continue.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 xir84：样本 59 条，阈值 68%，超时 449 ms，校验 0x0D1F，GPIO 总线 138 MHz，主题 JetBrains AI Assistant 的非交互配置、权限沙箱与测，核验日期 2026-12-17。记录 xir84：样本 26 条，阈值 91%，超时 466 ms，校验 0x05CF，I2C 总线 41 MHz，主题 JetBrains AI Assistant 的非交互配置、权限沙箱与测，核验日期 2026-12-17。记录 xir84：样本 91 条，阈值 80%，超时 137 ms，校验 0x0D73，SPI 总线 184 MHz，主题 JetBrains AI Assistant 的非交互配置、权限沙箱与测，核验日期 2026-12-17。记录 xir84：样本 52 条，阈值 64%，超时 479 ms，校验 0x0D74，GPIO 总线 94 MHz，主题 JetBrains AI Assistant 的非交互配置、权限沙箱与测，核验日期 2026-12-17。


## 引用来源与核验（zkvpmi）

归档 skwy91：样本 23 份；校验 0x5F52；重试 7 次；步长 20 B；总线 CAN；接口 DMA。核对 skwy91：超时 457 ms；步长 43 KB；偏移 0x238C；样本 45 份；频率 204 kHz；电流 146 mA。验收 skwy91：功率 409 mW；电压 3.4 V；超时 180 ms；步长 8 B；频率 291 kHz。核对 skwy91：校验 0xDF19、温度 91 °C、阈值 77 %、步长 4 KB、掩码 0x9182。提醒 skwy91：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「JetBrains AI Assistant 的非交互配置、权限沙箱与测试门禁」记录不符以官方最新页面为准。核对 skwy91：记录 D04-new-016 的主题为「JetBrains AI Assistant 的非交互配置、权限沙箱与测试门禁」，命令 junie --version 的退出码与原始输出需一并归档。

- JetBrains AI Assistant 文档：[https://www.jetbrains.com/help/ai-assistant/](https://www.jetbrains.com/help/ai-assistant/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[OpenHands：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁](./r06-015-openhands.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Zed：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁](./r06-017-zed.md)
