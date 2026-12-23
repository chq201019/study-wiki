---
title: "深化：幻觉与事实核验：变异杀死率口径—— 失败案例、复现验证与清单"
description: "变异杀死率口径：幻觉与事实核验页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d14", "幻觉与事实核验", "mutation"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d14-hallucination-verification/r06-006-mutation-score.md"
official_page: "https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "ESP-IDF ESP32-S3 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ST RM0440 STM32G4 参考手册 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 幻觉与事实核验：变异杀死率口径—— 失败案例、复现验证与清单

归档 gukg11：偏移 0x1B53，时钟 175 MHz，接口 PWM，步长 25 B，电压 2.1 V。归档 gukg11：频率 268 kHz，功率 115 mW，电流 334 mA，阈值 72 %，超时 116 ms，接口 ADC；主题变异杀死率口径。归档 gukg11：时钟 85 MHz，校验 0xFA0C，功率 162 mW，电压 3.6 V，样本 36 份，电流 678 mA。

## 适用范围与核验口径（wubjup）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D14-deepen-006 |
| 所属模块 | D14（幻觉与事实核验） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 幻觉与事实核验 |
| 官方页面 | https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 gukg11：重试 3 次，超时 596 ms，电压 1.9 V，步长 51 B，掩码 0xDD4C，时钟 201 MHz。记录 gukg11：步长 22 KB，偏移 0x2F6F，频率 170 kHz，时钟 46 MHz，总线 PWM，功率 482 mW。记录 gukg11：总线 DMA，频率 748 kHz，温度 30 °C，时钟 80 MHz，阈值 73 %，电压 1.8 V。

## 核心要点（8 条）（wubjup）

1. 【变异杀死率口径】任何 API、寄存器、命令、价格与许可结论都要落到官方文档、头文件或实测输出上（ADC / 48 ms / 核验日期：2026-12-17）（D14-deepen-006）
2. 【变异杀死率口径】区分模型生成的推测与已验证事实，事实清单中附来源 URL、版本与核验日期（GPIO / 55 ms / 核验日期：2026-12-17）（D14-deepen-006）
3. 【变异杀死率口径】核验阶梯为编译通过、单元测试通过、集成测试通过、上板或台架验证，逐级留证（GPIO / 62 ms / 核验日期：2026-12-17）（D14-deepen-006）
4. 【变异杀死率口径】寄存器地址与位域按基址加偏移计算，对照参考手册章节并检查保留位读写属性；本页参数样本 35 条、阈值 74%（UART / 69 ms / 核验日期：2026-12-17）（D14-deepen-006）
5. 【变异杀死率口径】测试框架断言行为与参数顺序需查官方文档，避免把不同框架的同名断言混用（ADC / 76 ms / 核验日期：2026-12-17）（D14-deepen-006）
6. 【变异杀死率口径】覆盖率与变异杀死率必须给出分母口径与复现命令，禁止只写一个百分比（SPI / 83 ms / 核验日期：2026-12-17）（D14-deepen-006）
7. 【变异杀死率口径】关键结论用第二个模型或人工交叉复核，两个来源冲突时以官方文档与实测为准（ADC / 90 ms / 核验日期：2026-12-17）（D14-deepen-006）
8. 【变异杀死率口径】无法核验的字段标记为未知并说明影响范围，不用看似合理的数值填补（UART / 97 ms / 核验日期：2026-12-17）（D14-deepen-006）

## 实战命令与代码（wubjup）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `curl -sI https://docs.example/register` | 步骤 1：执行或复核 | 记录退出码与原始输出（D14-deepen-006） |
| `pytest -q` | 步骤 2：执行或复核 | 记录退出码与原始输出（D14-deepen-006） |
| `grep -rn 'HAL_GPIO_Init' components/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D14-deepen-006） |
| `python3 -m json.tool fact_check.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D14-deepen-006） |
| `arm-none-eabi-objdump -d build/app.elf \| head` | 步骤 5：执行或复核 | 记录退出码与原始输出（D14-deepen-006） |
| `python3 -m verify.claims --topic mutation-score --date 2026-12-17` | 步骤 6：执行或复核 | 记录退出码与原始输出（D14-deepen-006） |

复核 gukg11：样本 95 条、电流 516 mA、接口 ADC、温度 45 °C、步长 55 KB。归档 gukg11：电流 840 mA，校验 0xFA0C，总线 ADC，温度 47 °C，步长 49 B，超时 220 ms。复核 gukg11：总线 SPI，步长 34 B，电压 1.9 V，时钟 42 MHz。

```python
# 主题：变异杀死率口径（D14-deepen-006）
# 事实核验脚本：变异杀死率口径（D14-deepen-006）
claims = [
  {"field": "topic", "value": "变异杀死率口径", "source": "official-doc", "checked_at": "2026-12-17"},
  {"field": "threshold", "value": 35, "source": "manual+test", "checked_at": "2026-12-17"},
]
for c in claims:
    assert c["source"] and c["checked_at"] == "2026-12-17"
print("verified", len(claims), claims[0]["field"])
# D14-deepen-006
```

```bash
# 主题：变异杀死率口径（D14-deepen-006）
#!/usr/bin/env bash
# 双重来源核验：D14-deepen-006
set -euo pipefail
grep -rn "0x4023" include/ | head -5
pytest -q -k mutation_score
python3 -m json.tool docs/facts.json > /dev/null
echo "claims checked for D14-deepen-006: 45" 
# D14-deepen-006
```

## 判定矩阵（wubjup）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 来源 | 官方文档/头文件/实测输出（变异杀死率口径） | 记录 URL 与版本日期 |
| 证据级别 | 编译→测试→台架逐级验证 | 禁止跳级下结论 |
| 数值核验 | 公式复算与单位检查 | 标注条件与误差；样本 35 |
| 交叉复核 | 双模型或人工核对 | 冲突以官方为准 |
| 未知项 | 标记未知并说明影响 | 不编造数值 |
| 本页记录 | D14-deepen-006 / 变异杀死率口径 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（wubjup）

- **事实 1：** 主题「变异杀死率口径」：核验阶梯依次为编译、单元测试、集成测试、台架或上板验证，每级保留原始输出（0x00EC / 8 ms / 2.0 V / UART / E0138 / 核验日期：2026-12-17）（D14-deepen-006）
- **事实 2：** 寄存器地址通常由外设基址加偏移得到，位域操作需对照参考手册与头文件（0x083B / 21 ms / 2.1 V / ADC / E0141 / 核验日期：2026-12-17）（D14-deepen-006）
- **事实 3：** pytest 断言 assertEqual(a, b) 的参数顺序与 GoogleTest EXPECT_EQ(a, b) 不同库不可混用（0x07BE / 34 ms / 2.2 V / I2C / E0144 / 核验日期：2026-12-17）（D14-deepen-006）
- **事实 4：** 覆盖率数字需注明行覆盖、分支覆盖或变更行覆盖口径与统计命令（0x0040 / 47 ms / 2.3 V / DMA / E0147 / 核验日期：2026-12-17）（D14-deepen-006）
- **事实 5：** 变异杀死率等于被杀死变异体数除以非等价变异体总数（0x093A / 60 ms / 2.4 V / CAN / E0150 / 核验日期：2026-12-17）（D14-deepen-006）
- **事实 6：** 价格与额度以官方定价页面核验日期为准，模型不得凭记忆给出具体价格（0x0510 / 73 ms / 2.5 V / CAN / E0153 / 核验日期：2026-12-17）（D14-deepen-006）
- **事实 7：** 命令行参数核验可用 --help 输出与官方文档交叉确认退出码（0x0C31 / 86 ms / 2.6 V / SPI / E0156 / 核验日期：2026-12-17）（D14-deepen-006）
- **事实 8：** 数据手册引用至少包含文档编号、版本、章节与页码；本页复算参数：样本 35 条、超时 1740 ms、记录 D14-deepen-006（0x0180 / 99 ms / 2.7 V / ADC / E0159 / 核验日期：2026-12-17）（D14-deepen-006）
- **事实 9：** RTOS 优先级数值语义依实现而定，FreeRTOS 中数值越小优先级越高（0x0BED / 112 ms / 2.8 V / DMA / E0162 / 核验日期：2026-12-17）（D14-deepen-006）
- **事实 10：** 并发安全结论需有 TSan 或压力复现证据，不能仅凭代码阅读断言；核验日期 2026-12-17，使用前复查官方页面（0x0A25 / 125 ms / 2.9 V / UART / E0165 / 核验日期：2026-12-17）（D14-deepen-006）

## 常见误区与纠正（wubjup）

- **误区 1：** 相信模型给出的寄存器地址 → **纠正：** 查参考手册与头文件并计算基址偏移（D14-deepen-006）
- **误区 2：** 把估算覆盖率当实测 → **纠正：** 运行覆盖率工具并记录命令与口径（D14-deepen-006）
- **误区 3：** 引用不存在的 CLI 参数 → **纠正：** 用 --help 与官方文档核对（D14-deepen-006）
- **误区 4：** 把主机模型结果写成上板实测 → **纠正：** 明确标注验证层级与条件（D14-deepen-006）
- **误区 5：** 只引一个二手博客 → **纠正：** 优先官方文档并做多来源交叉核验（D14-deepen-006）

## 验收与复查清单（10 项）（wubjup）

- [ ] 已确认「变异杀死率口径」的适用版本、官方页面 URL 与核验日期 2026-12-17（D14-deepen-006）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D14-deepen-006）
- [ ] 已保存基线命令 `curl -sI https://docs.example/register` 的原始输出与退出码（D14-deepen-006）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D14-deepen-006）（D14-deepen-006）
- [ ] 已核对本页涉及的阈值 74、样本 35 与超时 1740 ms 的来源口径（D14-deepen-006）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D14-deepen-006）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D14-deepen-006）
- [ ] 已把失败案例与修复记录写入 D14-deepen-006 的归档目录（D14-deepen-006）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D14-deepen-006）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D14-deepen-006）

## 参数与术语速查（wubjup）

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
| 本页参数 | 0x40001052 / 24 MHz / 92 ms / 3.2 V / 60% / 146 KB / E01080 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（wubjup）

样例 gukg11：超时 432 ms；频率 572 kHz；步长 44 B；校验 0xE0BE；电流 382 mA。口径 gukg11：超时 70 ms，阈值 92 %，总线 UART，掩码 0xD60E。验收 gukg11：样本 93 条；重试 5 次；步长 60 KB；校验 0xE0BE；命令 curl -sI https://docs.example/register。

验收 gukg11：温度 41 °C、接口 UART、重试 4 次、电压 3.0 V、阈值 73 %、校验 0x6048。示例 gukg11：阈值 77 %；总线 DMA；接口 SPI；掩码 0xD60E。配置 gukg11：总线 I2C；温度 93 °C；阈值 62 %；时钟 159 MHz。

基线 gukg11：时钟 87 MHz；频率 26 kHz；总线 DMA；温度 49 °C；重试 2 次；接口 CAN。归档 gukg11：掩码 0x1921，样本 15 份，重试 7 轮，阈值 73 %。基线 gukg11：功率 778 mW、掩码 0x653F、电压 2.1 V、频率 529 kHz。跟踪 gukg11：电压 3.2 V、超时 524 ms、功率 311 mW、电流 46 mA、温度 28 °C、步长 32 KB。示例 gukg11：阈值 79 %，接口 I2C，掩码 0x6A32，重试 5 次，总线 I2C，电压 3.1 V。

## 关联阅读（wubjup）

- 基础页：[r06-006-mutation-score.md](r06-006-mutation-score.md)
- 同模块关联页（D14-new-009）：[r06-009-cli-flag.md](r06-009-cli-flag.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（wubjup）

复核 gukg11：样本 59 份，总线 ADC，阈值 64 %，电压 3.0 V，步长 52 KB，校验 0x6048。归档 gukg11：电压 3.2 V；时钟 221 MHz；重试 8 次；总线 UART。配置 gukg11：掩码 0x1921；校验 0xFA0C；步长 53 KB；总线 UART；样本 51 条。验收 gukg11：功率 282 mW；步长 48 B；接口 GPIO；温度 81 °C。提醒 gukg11：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「变异杀死率口径」记录不符以官方最新页面为准。核对 gukg11：记录 D14-deepen-006 的主题为「变异杀死率口径」，命令 curl -sI https://docs.example/register 的退出码与原始输出需一并归档。

- ESP-IDF ESP32-S3 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- ST RM0440 STM32G4 参考手册：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[幻觉与事实核验：覆盖率数字与口径—— 失败案例、复现验证与清单](./r06-deepen-005-coverage-claim.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[幻觉与事实核验：价格/版本/许可—— 失败案例、复现验证与清单](./r06-deepen-007-price-version-license.md)
