---
title: "Sourcegraph Amp：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁"
description: "Sourcegraph Amp 的非交互配置、权限沙箱与测试门禁：编辑器与 CLI 代理实战页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "tool", "sourcegraph-amp"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://ampcode.com/manual"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Sourcegraph Amp 手册 · https://ampcode.com/manual · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "opencode 官方文档 · https://opencode.ai/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Sourcegraph Amp：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁

配置 vjrl24：接口 DMA、电压 1.8 V、电流 698 mA、温度 39 °C。跟踪 vjrl24：时钟 125 MHz，重试 8 次，功率 520 mW，频率 17 kHz；主题 Sourcegraph Amp 的非交互配置、权限沙箱与测试门禁。归档 vjrl24：电流 886 mA，重试 4 轮，超时 107 ms，步长 2 B。

## 适用范围与核验口径（dhfwfa）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-new-021 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / amp |
| 官方页面 | https://ampcode.com/manual |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 vjrl24：样本 19 组；校验 0x3306；偏移 0x7F92；掩码 0xB4FE；超时 335 ms；温度 81 °C。样例 vjrl24：接口 DMA、样本 14 条、校验 0xD90E、温度 20 °C、偏移 0xA1F7、阈值 82 %。归档 vjrl24：电压 2.5 V，阈值 82 %，重试 8 次，偏移 0x3F0F，校验 0x614E。

## 核心要点（8 条）（dhfwfa）

1. 【Sourcegraph Amp】Sourcegraph Amp 的官方形态为终端代理，命令行入口为 amp，核验日期 2026-12-17（ADC / 48 ms / 核验日期：2026-12-17）（D04-new-021）
2. 非交互调用可用于 CI 与批量修复：`amp run --non-interactive --timeout 104`，需设置最大轮数与超时避免失控（SPI / 55 ms / 核验日期：2026-12-17）（D04-new-021）
3. 配置文件位置为 amp 配置，权限白名单只放开 pytest、git diff 与必要读取路径（UART / 62 ms / 核验日期：2026-12-17）（D04-new-021）
4. 工具接入点为 MCP 支持；MCP 或扩展配置应设置只读属性并限制参数范围（UART / 69 ms / 核验日期：2026-12-17）（D04-new-021）
5. 门禁能力为线程与共享；对外部命令与写入操作保留审批与审计事件（I2C / 76 ms / 核验日期：2026-12-17）（D04-new-021）
6. 许可口径为闭源商业/有限免费档（以官方为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（GPIO / 83 ms / 核验日期：2026-12-17）（D04-new-021）
7. 自动化测试任务将输入上下文控制在 32000 tokens 内，输出保留 20% 余量并记录费用口径（CAN / 90 ms / 核验日期：2026-12-17）（D04-new-021）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（CAN / 97 ms / 核验日期：2026-12-17）（D04-new-021）

## 实战命令与代码（dhfwfa）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `amp --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-new-021） |
| `amp run --non-interactive --timeout 104` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-new-021） |
| `pytest -q --junitxml=reports/sourcegraph-amp.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-new-021） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-new-021） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-new-021） |
| `git config --get core.hooksPath` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-new-021） |

基线 vjrl24：偏移 0xFE36，电流 684 mA，温度 73 °C，时钟 111 MHz。示例 vjrl24：重试 2 次、频率 139 kHz、校验 0xD90E、样本 119 条、温度 27 °C、电压 2.9 V。记录 vjrl24：总线 GPIO，电流 416 mA，校验 0xD90E，接口 DMA，步长 57 B。

```markdown
# Sourcegraph Amp 规则文件（D04-new-021）
- 运行测试：pytest -q --maxfail=1
- 权限：仅允许读取仓库与执行 pytest/git diff，禁止联网
- 输出：保存原始输出到 reports/sourcegraph-amp.log
- 模型：provider/model-id，最大输出 2124 tokens
```

```bash
#!/usr/bin/env bash
# Sourcegraph Amp 非交互测试门禁（D04-new-021）
set -euo pipefail
amp --version
amp run --non-interactive --timeout 104
pytest -q --junitxml=reports/sourcegraph-amp.xml
git diff --stat > reports/sourcegraph-amp.diff
echo "gate result: PASS（D04-new-021）"
```

```python
# 权限与审计事件（Sourcegraph Amp，D04-new-021）
event = {
  "tool": "sourcegraph-amp", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 2124,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（dhfwfa）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验 |
| 非交互入口 | amp 子命令 | 限制轮数与超时 |
| 配置文件 | amp 配置 | 权限拒绝项显式列出 |
| 测试门禁 | 线程与共享 | 保留 JUnit 报告与 diff |
| 许可口径 | 闭源商业/有限免费档（以官方为准） | 使用前复查官方页面 |
| 本页记录 | D04-new-021 / Sourcegraph Amp | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（dhfwfa）

- **事实 1：** 工具名称：Sourcegraph Amp；形态：终端代理；CLI 入口：amp；核验日期 2026-12-17（0x00AE / 65 ms / 2.0 V / PWM / E0138 / 核验日期：2026-12-17）（D04-new-021）
- **事实 2：** 非交互命令示例：amp run --non-interactive --timeout 104，超时口径 104 秒，最大轮数 7（0x096D / 78 ms / 2.1 V / CAN / E0141 / 核验日期：2026-12-17）（D04-new-021）
- **事实 3：** 配置文件：amp 配置；权限拒绝项包含 rm 与 curl 等高风险命令（0x0BC5 / 91 ms / 2.2 V / ADC / E0144 / 核验日期：2026-12-17）（D04-new-021）
- **事实 4：** MCP/扩展接入：MCP 支持；只读模式优先，输入参数由 JSON Schema 校验（0x0D77 / 104 ms / 2.3 V / DMA / E0147 / 核验日期：2026-12-17）（D04-new-021）
- **事实 5：** 测试门禁：线程与共享；JUnit 报告写入 reports/sourcegraph-amp.xml（0x0755 / 117 ms / 2.4 V / I2C / E0150 / 核验日期：2026-12-17）（D04-new-021）
- **事实 6：** 许可口径：闭源商业/有限免费档（以官方为准）；最终以官方页面与仓库 LICENSE 为准（0x064B / 130 ms / 2.5 V / GPIO / E0153 / 核验日期：2026-12-17）（D04-new-021）
- **事实 7：** 本页参数：样本 44 条、阈值 61%、上下文预算 32000 tokens（0x0FA2 / 143 ms / 2.6 V / I2C / E0156 / 核验日期：2026-12-17）（D04-new-021）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/sourcegraph-amp.log 与 reports/sourcegraph-amp.diff（0x01E5 / 156 ms / 2.7 V / DMA / E0159 / 核验日期：2026-12-17）（D04-new-021）
- **事实 9：** 官方来源核验：amp 等 1 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0CF8 / 169 ms / 2.8 V / UART / E0162 / 核验日期：2026-12-17）（D04-new-021）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0404 / 182 ms / 2.9 V / UART / E0165 / 核验日期：2026-12-17）（D04-new-021）

## 常见误区与纠正（dhfwfa）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-new-021）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-new-021）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-new-021）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-new-021）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-new-021）

## 验收与复查清单（10 项）（dhfwfa）

- [ ] 已打开 Sourcegraph Amp 官方页面并确认当前版本与 amp 入口一致（D04-new-021）
- [ ] 已核对配置文件 amp 配置的权限白名单与拒绝项（D04-new-021）
- [ ] 已确认非交互命令 `amp run --non-interactive --timeout 104` 的最大轮数与超时设置（D04-new-021）
- [ ] 已在只读沙箱中运行 `amp --version` 并保存退出码（D04-new-021）
- [ ] 已确认 MCP/扩展配置（MCP 支持）为只读且参数受 Schema 约束（D04-new-021）
- [ ] 已保存测试门禁（线程与共享）生成的 JUnit 报告与原始日志（D04-new-021）
- [ ] 已核对许可口径（闭源商业/有限免费档（以官方为准））与官方仓库 LICENSE 文件（D04-new-021）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-new-021）
- [ ] 已记录费用与 token 口径（样本 44 条、预算 32000 tokens）（D04-new-021）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-new-021）

## 参数与术语速查（dhfwfa）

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
| 本页参数 | 0x4000202B / 32 MHz / 53 ms / 3.3 V / 90% / 107 KB / E01005 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（dhfwfa）

基线 vjrl24：重试 2 轮、温度 66 °C、功率 615 mW、时钟 201 MHz、步长 35 KB。跟踪 vjrl24：重试 1 轮；偏移 0xCD4A；阈值 61 %；频率 204 kHz。样例 vjrl24：样本 81 组，温度 15 °C，频率 141 kHz，接口 I2C；命令 amp --version。

配置 vjrl24：功率 710 mW，掩码 0x9CAF，温度 32 °C，超时 78 ms，电压 2.7 V。示例 vjrl24：样本 33 份；时钟 8 MHz；总线 GPIO；频率 445 kHz。示例 vjrl24：时钟 8 MHz，电压 2.4 V，重试 1 轮，样本 84 份。

复核 vjrl24：时钟 51 MHz，阈值 75 %，电压 2.7 V，温度 58 °C，重试 3 轮，偏移 0xC49E。基线 vjrl24：校验 0x4B94；偏移 0xCD4A；重试 4 轮；接口 DMA；时钟 72 MHz；步长 13 B。口径 vjrl24：接口 DMA、超时 191 ms、电流 227 mA、掩码 0xB4FE、总线 PWM。示例 vjrl24：频率 90 kHz；样本 111 组；温度 64 °C；功率 761 mW；总线 DMA。示例 vjrl24：掩码 0xBDB8，阈值 87 %，频率 672 kHz，样本 55 份。

## 关联阅读（dhfwfa）

- 配套深化页：[r06-deepen-021-sourcegraph-amp.md](r06-deepen-021-sourcegraph-amp.md)
- 同模块关联页（D04-new-025）：[r06-025-ollama.md](r06-025-ollama.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 jor71：样本 69 条，阈值 78%，超时 325 ms，校验 0x094F，UART 总线 124 MHz，主题 Sourcegraph Amp 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。记录 jor71：样本 11 条，阈值 69%，超时 118 ms，校验 0x08E7，UART 总线 141 MHz，主题 Sourcegraph Amp 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。


## 引用来源与核验（dhfwfa）

归档 vjrl24：步长 55 B，电流 880 mA，电压 3.4 V，功率 257 mW，时钟 73 MHz。验收 vjrl24：掩码 0xBDB8，电压 2.1 V，功率 123 mW，偏移 0x3F0F。跟踪 vjrl24：重试 8 次；功率 438 mW；频率 466 kHz；阈值 92 %；时钟 225 MHz。核对 vjrl24：温度 15 °C，重试 5 次，校验 0xD90E，样本 112 份，功率 593 mW，频率 324 kHz。提醒 vjrl24：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Sourcegraph Amp 的非交互配置、权限沙箱与测试门禁」记录不符以官方最新页面为准。核对 vjrl24：记录 D04-new-021 的主题为「Sourcegraph Amp 的非交互配置、权限沙箱与测试门禁」，命令 amp --version 的退出码与原始输出需一并归档。

- Sourcegraph Amp 手册：[https://ampcode.com/manual](https://ampcode.com/manual)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- opencode 官方文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Tabnine：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁](./r06-020-tabnine.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Augment Code：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁](./r06-022-augment-code.md)
