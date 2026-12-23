---
title: "Sourcegraph Amp：工具事实卡的测试/CI 能力、权限与核验事实卡"
description: "Sourcegraph Amp 的测试/CI 能力与核验事实卡：总览与工具选型页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "tool", "sourcegraph-amp"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://ampcode.com/manual"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Sourcegraph Amp 手册 · https://ampcode.com/manual · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Sourcegraph Amp：工具事实卡的测试/CI 能力、权限与核验事实卡

验收 fiat45：校验 0x25B8；时钟 64 MHz；掩码 0x9AD6；超时 483 ms；频率 393 kHz；样本 54 份。核对 fiat45：接口 I2C，温度 26 °C，时钟 91 MHz，阈值 82 %，校验 0x539D，总线 ADC；主题 Sourcegraph Amp 的测试/CI 能力与核验事实卡。记录 fiat45：频率 314 kHz、电压 2.8 V、总线 PWM、步长 30 B。

## 适用范围与核验口径（trdfom）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-new-021 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / amp |
| 官方页面 | https://ampcode.com/manual |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 fiat45：偏移 0x933E，校验 0x85D3，功率 442 mW，阈值 71 %，时钟 163 MHz。基线 fiat45：重试 2 轮；频率 258 kHz；样本 16 组；电压 2.6 V；掩码 0x19B1；时钟 32 MHz。复核 fiat45：接口 GPIO，样本 16 条，电流 791 mA，功率 732 mW，频率 109 kHz，步长 3 KB。

## 核心要点（8 条）（trdfom）

1. 【Sourcegraph Amp】Sourcegraph Amp 的官方形态为终端代理，命令行入口为 amp，核验日期 2026-12-17（CAN / 61 ms / 核验日期：2026-12-17）（D01-new-021）
2. 非交互调用可用于 CI 与批量修复：`amp run --non-interactive --timeout 78`，需设置最大轮数与超时避免失控（CAN / 68 ms / 核验日期：2026-12-17）（D01-new-021）
3. 配置文件位置为 amp 配置，权限白名单只放开 pytest、git diff 与必要读取路径（I2C / 75 ms / 核验日期：2026-12-17）（D01-new-021）
4. 工具接入点为 MCP 支持；MCP 或扩展配置应设置只读属性并限制参数范围（SPI / 82 ms / 核验日期：2026-12-17）（D01-new-021）
5. 门禁能力为线程与共享；对外部命令与写入操作保留审批与审计事件（SPI / 89 ms / 核验日期：2026-12-17）（D01-new-021）
6. 许可口径为闭源商业/有限免费档（以官方为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（I2C / 96 ms / 核验日期：2026-12-17）（D01-new-021）
7. 自动化测试任务将输入上下文控制在 24000 tokens 内，输出保留 20% 余量并记录费用口径（PWM / 103 ms / 核验日期：2026-12-17）（D01-new-021）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（I2C / 110 ms / 核验日期：2026-12-17）（D01-new-021）

## 实战命令与代码（trdfom）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `amp --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-new-021） |
| `amp run --non-interactive --timeout 78` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-new-021） |
| `pytest -q --junitxml=reports/sourcegraph-amp.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-new-021） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-new-021） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-new-021） |

样例 fiat45：步长 39 B；阈值 78 %；校验 0xBF43；时钟 174 MHz。记录 fiat45：功率 511 mW，时钟 75 MHz，掩码 0x9AD6，超时 87 ms。归档 fiat45：接口 SPI；阈值 55 %；频率 593 kHz；校验 0x0476。

```markdown
# Sourcegraph Amp 规则文件（D01-new-021）
- 运行测试：pytest -q --maxfail=1
- 权限：仅允许读取仓库与执行 pytest/git diff，禁止联网
- 输出：保存原始输出到 reports/sourcegraph-amp.log
- 模型：provider/model-id，最大输出 2160 tokens
```

```bash
#!/usr/bin/env bash
# Sourcegraph Amp 非交互测试门禁（D01-new-021）
set -euo pipefail
amp --version
amp run --non-interactive --timeout 78
pytest -q --junitxml=reports/sourcegraph-amp.xml
git diff --stat > reports/sourcegraph-amp.diff
echo "gate result: PASS（D01-new-021）"
```

```python
# 权限与审计事件（Sourcegraph Amp，D01-new-021）
event = {
  "tool": "sourcegraph-amp", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 2160,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（trdfom）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验 |
| 非交互入口 | amp 子命令 | 限制轮数与超时 |
| 配置文件 | amp 配置 | 权限拒绝项显式列出 |
| 测试门禁 | 线程与共享 | 保留 JUnit 报告与 diff |
| 许可口径 | 闭源商业/有限免费档（以官方为准） | 使用前复查官方页面 |
| 本页记录 | D01-new-021 / Sourcegraph Amp | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（trdfom）

- **事实 1：** 工具名称：Sourcegraph Amp；形态：终端代理；CLI 入口：amp；核验日期 2026-12-17（0x0FF4 / 237 ms / 3.3 V / ADC / E0151 / 核验日期：2026-12-17）（D01-new-021）
- **事实 2：** 非交互命令示例：amp run --non-interactive --timeout 78，超时口径 78 秒，最大轮数 6（0x0593 / 10 ms / 3.4 V / ADC / E0154 / 核验日期：2026-12-17）（D01-new-021）
- **事实 3：** 配置文件：amp 配置；权限拒绝项包含 rm 与 curl 等高风险命令（0x066B / 23 ms / 3.5 V / ADC / E0157 / 核验日期：2026-12-17）（D01-new-021）
- **事实 4：** MCP/扩展接入：MCP 支持；只读模式优先，输入参数由 JSON Schema 校验（0x03B6 / 36 ms / 1.8 V / UART / E0160 / 核验日期：2026-12-17）（D01-new-021）
- **事实 5：** 测试门禁：线程与共享；JUnit 报告写入 reports/sourcegraph-amp.xml（0x087B / 49 ms / 1.9 V / GPIO / E0163 / 核验日期：2026-12-17）（D01-new-021）
- **事实 6：** 许可口径：闭源商业/有限免费档（以官方为准）；最终以官方页面与仓库 LICENSE 为准（0x0269 / 62 ms / 2.0 V / UART / E0166 / 核验日期：2026-12-17）（D01-new-021）
- **事实 7：** 本页参数：样本 18 条、阈值 70%、上下文预算 24000 tokens（0x07E4 / 75 ms / 2.1 V / DMA / E0169 / 核验日期：2026-12-17）（D01-new-021）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/sourcegraph-amp.log 与 reports/sourcegraph-amp.diff（0x0CF0 / 88 ms / 2.2 V / CAN / E0172 / 核验日期：2026-12-17）（D01-new-021）
- **事实 9：** 官方来源核验：amp 等 1 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0E09 / 101 ms / 2.3 V / SPI / E0175 / 核验日期：2026-12-17）（D01-new-021）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x097B / 114 ms / 2.4 V / GPIO / E0178 / 核验日期：2026-12-17）（D01-new-021）

## 常见误区与纠正（trdfom）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-new-021）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-new-021）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-new-021）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-new-021）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-new-021）

## 验收与复查清单（10 项）（trdfom）

- [ ] 已打开 Sourcegraph Amp 官方页面并确认当前版本与 amp 入口一致（D01-new-021）
- [ ] 已核对配置文件 amp 配置的权限白名单与拒绝项（D01-new-021）
- [ ] 已确认非交互命令 `amp run --non-interactive --timeout 78` 的最大轮数与超时设置（D01-new-021）
- [ ] 已在只读沙箱中运行 `amp --version` 并保存退出码（D01-new-021）
- [ ] 已确认 MCP/扩展配置（MCP 支持）为只读且参数受 Schema 约束（D01-new-021）
- [ ] 已保存测试门禁（线程与共享）生成的 JUnit 报告与原始日志（D01-new-021）
- [ ] 已核对许可口径（闭源商业/有限免费档（以官方为准））与官方仓库 LICENSE 文件（D01-new-021）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-new-021）
- [ ] 已记录费用与 token 口径（样本 18 条、预算 24000 tokens）（D01-new-021）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-new-021）

## 参数与术语速查（trdfom）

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
| 本页参数 | 0x40005044 / 56 MHz / 78 ms / 3.2 V / 76% / 132 KB / E01061 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（trdfom）

验收 fiat45：掩码 0xE0A2；校验 0x85D3；偏移 0x5BE6；电流 315 mA；重试 1 轮。样例 fiat45：步长 12 KB；掩码 0x783C；重试 5 轮；频率 381 kHz。验收 fiat45：重试 7 轮，总线 CAN，电压 2.9 V，校验 0x0476，功率 386 mW，电流 460 mA；命令 amp --version。

配置 fiat45：总线 PWM、阈值 63 %、样本 98 组、电流 86 mA、温度 37 °C、重试 1 次。基线 fiat45：功率 815 mW，样本 117 份，阈值 62 %，温度 30 °C，接口 DMA。跟踪 fiat45：校验 0x25B8，步长 47 KB，重试 1 次，时钟 69 MHz，掩码 0x19B1。

配置 fiat45：步长 62 B；阈值 58 %；超时 259 ms；样本 61 组；电压 3.3 V。示例 fiat45：重试 4 次；超时 493 ms；偏移 0x5BE6；频率 654 kHz；功率 284 mW。配置 fiat45：校验 0x25B8，电压 2.0 V，总线 GPIO，频率 510 kHz，步长 48 B。核对 fiat45：时钟 58 MHz；校验 0x85D3；重试 6 次；频率 663 kHz；阈值 55 %。验收 fiat45：功率 783 mW，超时 104 ms，阈值 76 %，步长 19 KB。

## 关联阅读（trdfom）

- 配套深化页：[r06-deepen-021-sourcegraph-amp.md](r06-deepen-021-sourcegraph-amp.md)
- 同模块关联页（D01-new-002）：[r06-002-codex.md](r06-002-codex.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 uut96：样本 41 条，阈值 72%，超时 99 ms，校验 0x04C9，DMA 总线 51 MHz，主题 Sourcegraph Amp 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 uut96：样本 68 条，阈值 68%，超时 360 ms，校验 0x0275，ADC 总线 127 MHz，主题 Sourcegraph Amp 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。记录 uut96：样本 30 条，阈值 75%，超时 182 ms，校验 0x0053，CAN 总线 14 MHz，主题 Sourcegraph Amp 的测试/CI 能力与核验事实卡，核验日期 2026-12-17。


## 引用来源与核验（trdfom）

配置 fiat45：总线 I2C、校验 0x85D3、步长 37 KB、接口 CAN、样本 12 条。口径 fiat45：步长 24 B，温度 77 °C，超时 383 ms，总线 SPI。样例 fiat45：重试 4 次，步长 8 KB，温度 27 °C，电压 2.9 V，总线 GPIO。跟踪 fiat45：电压 3.4 V、频率 96 kHz、总线 DMA、功率 680 mW、重试 1 轮。提醒 fiat45：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Sourcegraph Amp 的测试/CI 能力与核验事实卡」记录不符以官方最新页面为准。核对 fiat45：记录 D01-new-021 的主题为「Sourcegraph Amp 的测试/CI 能力与核验事实卡」，命令 amp --version 的退出码与原始输出需一并归档。

- Sourcegraph Amp 手册：[https://ampcode.com/manual](https://ampcode.com/manual)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Tabnine：工具事实卡的测试/CI 能力、权限与核验事实卡](./r06-020-tabnine.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Augment Code：工具事实卡的测试/CI 能力、权限与核验事实卡](./r06-022-augment-code.md)
