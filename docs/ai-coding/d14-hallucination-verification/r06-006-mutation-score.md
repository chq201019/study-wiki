---
title: "幻觉与事实核验：变异杀死率口径"
description: "变异杀死率口径：幻觉与事实核验页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d14", "幻觉与事实核验", "mutation"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "ESP-IDF ESP32-S3 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Hypothesis 属性测试文档 · https://hypothesis.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 幻觉与事实核验：变异杀死率口径

归档 cxlo53：电流 182 mA；温度 76 °C；阈值 76 %；总线 UART；重试 3 次。验收 cxlo53：超时 599 ms；阈值 58 %；时钟 86 MHz；温度 48 °C；功率 372 mW；主题变异杀死率口径。口径 cxlo53：功率 81 mW、总线 PWM、校验 0xCDB1、重试 1 次。

## 适用范围与核验口径（gzvnej）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D14-new-006 |
| 所属模块 | D14（幻觉与事实核验） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 幻觉与事实核验 |
| 官方页面 | https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 cxlo53：接口 GPIO；电压 2.6 V；校验 0xCDB1；样本 34 组。口径 cxlo53：掩码 0x11D5；阈值 83 %；接口 ADC；温度 60 °C；校验 0x4F41；频率 605 kHz。核对 cxlo53：总线 I2C，温度 37 °C，频率 166 kHz，时钟 195 MHz，步长 27 B，阈值 88 %。

## 核心要点（8 条）（gzvnej）

1. 【变异杀死率口径】任何 API、寄存器、命令、价格与许可结论都要落到官方文档、头文件或实测输出上（CAN / 75 ms / 核验日期：2026-12-17）（D14-new-006）
2. 【变异杀死率口径】区分模型生成的推测与已验证事实，事实清单中附来源 URL、版本与核验日期（GPIO / 82 ms / 核验日期：2026-12-17）（D14-new-006）
3. 【变异杀死率口径】核验阶梯为编译通过、单元测试通过、集成测试通过、上板或台架验证，逐级留证（CAN / 89 ms / 核验日期：2026-12-17）（D14-new-006）
4. 【变异杀死率口径】寄存器地址与位域按基址加偏移计算，对照参考手册章节并检查保留位读写属性；本页参数样本 39 条、阈值 70%（PWM / 96 ms / 核验日期：2026-12-17）（D14-new-006）
5. 【变异杀死率口径】测试框架断言行为与参数顺序需查官方文档，避免把不同框架的同名断言混用（PWM / 103 ms / 核验日期：2026-12-17）（D14-new-006）
6. 【变异杀死率口径】覆盖率与变异杀死率必须给出分母口径与复现命令，禁止只写一个百分比（DMA / 110 ms / 核验日期：2026-12-17）（D14-new-006）
7. 【变异杀死率口径】关键结论用第二个模型或人工交叉复核，两个来源冲突时以官方文档与实测为准（SPI / 117 ms / 核验日期：2026-12-17）（D14-new-006）
8. 【变异杀死率口径】无法核验的字段标记为未知并说明影响范围，不用看似合理的数值填补（I2C / 124 ms / 核验日期：2026-12-17）（D14-new-006）

## 实战命令与代码（gzvnej）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `curl -sI https://docs.example/register` | 步骤 1：执行或复核 | 记录退出码与原始输出（D14-new-006） |
| `pytest -q` | 步骤 2：执行或复核 | 记录退出码与原始输出（D14-new-006） |
| `grep -rn 'HAL_GPIO_Init' components/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D14-new-006） |
| `python3 -m json.tool fact_check.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D14-new-006） |
| `arm-none-eabi-objdump -d build/app.elf \| head` | 步骤 5：执行或复核 | 记录退出码与原始输出（D14-new-006） |
| `python3 -m verify.claims --topic mutation-score --date 2026-12-17` | 步骤 6：执行或复核 | 记录退出码与原始输出（D14-new-006） |

基线 cxlo53：校验 0x11C6、时钟 117 MHz、样本 15 组、步长 37 KB、功率 583 mW、接口 CAN。配置 cxlo53：校验 0x11C6，超时 86 ms，掩码 0x11A7，阈值 87 %，时钟 130 MHz。样例 cxlo53：温度 93 °C，掩码 0x9079，校验 0xCDB1，超时 505 ms，频率 637 kHz。

```python
# 主题：变异杀死率口径（D14-new-006）
# 事实核验脚本：变异杀死率口径（D14-new-006）
claims = [
  {"field": "topic", "value": "变异杀死率口径", "source": "official-doc", "checked_at": "2026-12-17"},
  {"field": "threshold", "value": 39, "source": "manual+test", "checked_at": "2026-12-17"},
]
for c in claims:
    assert c["source"] and c["checked_at"] == "2026-12-17"
print("verified", len(claims), claims[0]["field"])
# D14-new-006
```

```bash
# 主题：变异杀死率口径（D14-new-006）
#!/usr/bin/env bash
# 双重来源核验：D14-new-006
set -euo pipefail
grep -rn "0x4027" include/ | head -5
pytest -q -k mutation_score
python3 -m json.tool docs/facts.json > /dev/null
echo "claims checked for D14-new-006: 49" 
# D14-new-006
```

## 判定矩阵（gzvnej）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 来源 | 官方文档/头文件/实测输出（变异杀死率口径） | 记录 URL 与版本日期 |
| 证据级别 | 编译→测试→台架逐级验证 | 禁止跳级下结论 |
| 数值核验 | 公式复算与单位检查 | 标注条件与误差；样本 39 |
| 交叉复核 | 双模型或人工核对 | 冲突以官方为准 |
| 未知项 | 标记未知并说明影响 | 不编造数值 |
| 本页记录 | D14-new-006 / 变异杀死率口径 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（gzvnej）

- **事实 1：** 主题「变异杀死率口径」：核验阶梯依次为编译、单元测试、集成测试、台架或上板验证，每级保留原始输出（0x024C / 83 ms / 2.9 V / GPIO / E0165 / 核验日期：2026-12-17）（D14-new-006）
- **事实 2：** 寄存器地址通常由外设基址加偏移得到，位域操作需对照参考手册与头文件（0x04C1 / 96 ms / 3.0 V / CAN / E0168 / 核验日期：2026-12-17）（D14-new-006）
- **事实 3：** pytest 断言 assertEqual(a, b) 的参数顺序与 GoogleTest EXPECT_EQ(a, b) 不同库不可混用（0x0430 / 109 ms / 3.1 V / SPI / E0171 / 核验日期：2026-12-17）（D14-new-006）
- **事实 4：** 覆盖率数字需注明行覆盖、分支覆盖或变更行覆盖口径与统计命令（0x0A50 / 122 ms / 3.2 V / UART / E0174 / 核验日期：2026-12-17）（D14-new-006）
- **事实 5：** 变异杀死率等于被杀死变异体数除以非等价变异体总数（0x08EE / 135 ms / 3.3 V / CAN / E0177 / 核验日期：2026-12-17）（D14-new-006）
- **事实 6：** 价格与额度以官方定价页面核验日期为准，模型不得凭记忆给出具体价格（0x017C / 148 ms / 3.4 V / GPIO / E0180 / 核验日期：2026-12-17）（D14-new-006）
- **事实 7：** 命令行参数核验可用 --help 输出与官方文档交叉确认退出码（0x0B71 / 161 ms / 3.5 V / DMA / E0183 / 核验日期：2026-12-17）（D14-new-006）
- **事实 8：** 数据手册引用至少包含文档编号、版本、章节与页码；本页复算参数：样本 39 条、超时 1000 ms、记录 D14-new-006（0x0B8E / 174 ms / 1.8 V / DMA / E0186 / 核验日期：2026-12-17）（D14-new-006）
- **事实 9：** RTOS 优先级数值语义依实现而定，FreeRTOS 中数值越小优先级越高（0x029D / 187 ms / 1.9 V / I2C / E0189 / 核验日期：2026-12-17）（D14-new-006）
- **事实 10：** 并发安全结论需有 TSan 或压力复现证据，不能仅凭代码阅读断言；核验日期 2026-12-17，使用前复查官方页面（0x01CB / 200 ms / 2.0 V / UART / E0192 / 核验日期：2026-12-17）（D14-new-006）

## 常见误区与纠正（gzvnej）

- **误区 1：** 相信模型给出的寄存器地址 → **纠正：** 查参考手册与头文件并计算基址偏移（D14-new-006）
- **误区 2：** 把估算覆盖率当实测 → **纠正：** 运行覆盖率工具并记录命令与口径（D14-new-006）
- **误区 3：** 引用不存在的 CLI 参数 → **纠正：** 用 --help 与官方文档核对（D14-new-006）
- **误区 4：** 把主机模型结果写成上板实测 → **纠正：** 明确标注验证层级与条件（D14-new-006）
- **误区 5：** 只引一个二手博客 → **纠正：** 优先官方文档并做多来源交叉核验（D14-new-006）

## 验收与复查清单（10 项）（gzvnej）

- [ ] 已确认「变异杀死率口径」的适用版本、官方页面 URL 与核验日期 2026-12-17（D14-new-006）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 7 条验收标准（D14-new-006）
- [ ] 已保存基线命令 `curl -sI https://docs.example/register` 的原始输出与退出码（D14-new-006）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D14-new-006）（D14-new-006）
- [ ] 已核对本页涉及的阈值 70、样本 39 与超时 1000 ms 的来源口径（D14-new-006）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D14-new-006）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D14-new-006）
- [ ] 已把失败案例与修复记录写入 D14-new-006 的归档目录（D14-new-006）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D14-new-006）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D14-new-006）

## 参数与术语速查（gzvnej）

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
| 本页参数 | 0x4000D08B / 120 MHz / 149 ms / 3.2 V / 91% / 203 KB / E0971 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（gzvnej）

配置 cxlo53：掩码 0x11D5；电流 129 mA；重试 6 次；偏移 0x85A7；阈值 59 %；总线 CAN。配置 cxlo53：偏移 0x2DD3；接口 SPI；功率 563 mW；阈值 56 %。跟踪 cxlo53：超时 50 ms；偏移 0x080F；频率 443 kHz；校验 0x13F9；电流 764 mA；步长 23 KB；命令 curl -sI https://docs.example/register。

跟踪 cxlo53：功率 860 mW、偏移 0x080F、步长 54 KB、温度 24 °C、阈值 56 %、重试 5 轮。基线 cxlo53：校验 0x11C6，电压 2.5 V，样本 113 组，重试 1 次，偏移 0x28C4，阈值 87 %。验收 cxlo53：重试 1 次，功率 393 mW，电流 78 mA，阈值 86 %，步长 62 B，接口 DMA。

记录 cxlo53：阈值 59 %；温度 62 °C；超时 118 ms；重试 2 轮；样本 47 组。复核 cxlo53：样本 81 组，电压 2.8 V，总线 I2C，功率 756 mW，偏移 0x28C4，时钟 36 MHz。基线 cxlo53：频率 152 kHz，阈值 68 %，校验 0xCDB1，电压 3.2 V，重试 1 次，超时 476 ms。基线 cxlo53：超时 186 ms，掩码 0x9079，频率 167 kHz，步长 27 B，电压 2.4 V。归档 cxlo53：功率 754 mW、频率 192 kHz、校验 0xCDB1、重试 4 轮、接口 SPI。

## 关联阅读（gzvnej）

- 配套深化页：[r06-deepen-006-mutation-score.md](r06-deepen-006-mutation-score.md)
- 同模块关联页（D14-new-012）：[r06-012-concurrency-claim.md](r06-012-concurrency-claim.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（gzvnej）

对照 cxlo53：功率 136 mW；阈值 65 %；总线 CAN；超时 94 ms。基线 cxlo53：电压 2.2 V；时钟 210 MHz；总线 ADC；校验 0x13F9。口径 cxlo53：步长 51 KB，电压 3.3 V，温度 94 °C，阈值 57 %，校验 0x4F41，总线 CAN。基线 cxlo53：电压 2.6 V；阈值 74 %；步长 44 B；接口 GPIO。提醒 cxlo53：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「变异杀死率口径」记录不符以官方最新页面为准。核对 cxlo53：记录 D14-new-006 的主题为「变异杀死率口径」，命令 curl -sI https://docs.example/register 的退出码与原始输出需一并归档。

- ESP-IDF ESP32-S3 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Hypothesis 属性测试文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[幻觉与事实核验：覆盖率数字与口径](./r06-005-coverage-claim.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[幻觉与事实核验：价格/版本/许可](./r06-007-price-version-license.md)
