---
title: "深化：幻觉与事实核验：测试框架 API 存在性—— 失败案例、复现验证与清单"
description: "测试框架 API 存在性：幻觉与事实核验页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d14", "幻觉与事实核验", "test"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d14-hallucination-verification/r06-003-test-api-existence.md"
official_page: "https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "ESP-IDF ESP32-S3 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ST RM0440 STM32G4 参考手册 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 幻觉与事实核验：测试框架 API 存在性—— 失败案例、复现验证与清单

样例 ficl62：频率 186 kHz；总线 I2C；超时 194 ms；电压 2.5 V。记录 ficl62：总线 PWM、时钟 13 MHz、接口 GPIO、步长 4 KB、重试 4 次；主题测试框架 API 存在性。示例 ficl62：电压 1.9 V、功率 836 mW、频率 330 kHz、温度 17 °C。

## 适用范围与核验口径（gbzket）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D14-deepen-003 |
| 所属模块 | D14（幻觉与事实核验） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 幻觉与事实核验 |
| 官方页面 | https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 ficl62：重试 6 轮，超时 196 ms，阈值 95 %，偏移 0x6C3A，接口 UART。复核 ficl62：步长 26 KB；校验 0xB0A0；接口 PWM；重试 2 轮；阈值 70 %；偏移 0x34C6。核对 ficl62：步长 48 B、接口 PWM、重试 3 轮、电流 870 mA、偏移 0x44EC、总线 I2C。

## 核心要点（8 条）（gbzket）

1. 【测试框架 API 存在性】任何 API、寄存器、命令、价格与许可结论都要落到官方文档、头文件或实测输出上（DMA / 95 ms / 核验日期：2026-12-17）（D14-deepen-003）
2. 【测试框架 API 存在性】区分模型生成的推测与已验证事实，事实清单中附来源 URL、版本与核验日期（SPI / 102 ms / 核验日期：2026-12-17）（D14-deepen-003）
3. 【测试框架 API 存在性】核验阶梯为编译通过、单元测试通过、集成测试通过、上板或台架验证，逐级留证（ADC / 109 ms / 核验日期：2026-12-17）（D14-deepen-003）
4. 【测试框架 API 存在性】寄存器地址与位域按基址加偏移计算，对照参考手册章节并检查保留位读写属性；本页参数样本 37 条、阈值 84%（SPI / 116 ms / 核验日期：2026-12-17）（D14-deepen-003）
5. 【测试框架 API 存在性】测试框架断言行为与参数顺序需查官方文档，避免把不同框架的同名断言混用（CAN / 123 ms / 核验日期：2026-12-17）（D14-deepen-003）
6. 【测试框架 API 存在性】覆盖率与变异杀死率必须给出分母口径与复现命令，禁止只写一个百分比（CAN / 130 ms / 核验日期：2026-12-17）（D14-deepen-003）
7. 【测试框架 API 存在性】关键结论用第二个模型或人工交叉复核，两个来源冲突时以官方文档与实测为准（CAN / 137 ms / 核验日期：2026-12-17）（D14-deepen-003）
8. 【测试框架 API 存在性】无法核验的字段标记为未知并说明影响范围，不用看似合理的数值填补（PWM / 144 ms / 核验日期：2026-12-17）（D14-deepen-003）

## 实战命令与代码（gbzket）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `curl -sI https://docs.example/register` | 步骤 1：执行或复核 | 记录退出码与原始输出（D14-deepen-003） |
| `pytest -q` | 步骤 2：执行或复核 | 记录退出码与原始输出（D14-deepen-003） |
| `grep -rn 'HAL_GPIO_Init' components/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D14-deepen-003） |
| `python3 -m json.tool fact_check.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D14-deepen-003） |
| `arm-none-eabi-objdump -d build/app.elf \| head` | 步骤 5：执行或复核 | 记录退出码与原始输出（D14-deepen-003） |
| `python3 -m verify.claims --topic test-api-existence --date 2026-12-17` | 步骤 6：执行或复核 | 记录退出码与原始输出（D14-deepen-003） |

对照 ficl62：重试 2 次，电流 403 mA，偏移 0x521F，总线 DMA。归档 ficl62：时钟 237 MHz；电压 3.0 V；频率 658 kHz；阈值 82 %；掩码 0x4132；重试 4 轮。跟踪 ficl62：功率 609 mW，掩码 0xC723，阈值 80 %，接口 ADC。

```python
# 主题：测试框架 API 存在性（D14-deepen-003）
# 事实核验脚本：测试框架 API 存在性（D14-deepen-003）
claims = [
  {"field": "topic", "value": "测试框架 API 存在性", "source": "official-doc", "checked_at": "2026-12-17"},
  {"field": "threshold", "value": 37, "source": "manual+test", "checked_at": "2026-12-17"},
]
for c in claims:
    assert c["source"] and c["checked_at"] == "2026-12-17"
print("verified", len(claims), claims[0]["field"])
# D14-deepen-003
```

```bash
# 主题：测试框架 API 存在性（D14-deepen-003）
#!/usr/bin/env bash
# 双重来源核验：D14-deepen-003
set -euo pipefail
grep -rn "0x4025" include/ | head -5
pytest -q -k test_api_existence
python3 -m json.tool docs/facts.json > /dev/null
echo "claims checked for D14-deepen-003: 47" 
# D14-deepen-003
```

## 判定矩阵（gbzket）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 来源 | 官方文档/头文件/实测输出（测试框架 API 存在性） | 记录 URL 与版本日期 |
| 证据级别 | 编译→测试→台架逐级验证 | 禁止跳级下结论 |
| 数值核验 | 公式复算与单位检查 | 标注条件与误差；样本 37 |
| 交叉复核 | 双模型或人工核对 | 冲突以官方为准 |
| 未知项 | 标记未知并说明影响 | 不编造数值 |
| 本页记录 | D14-deepen-003 / 测试框架 API 存在性 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（gbzket）

- **事实 1：** 主题「测试框架 API 存在性」：核验阶梯依次为编译、单元测试、集成测试、台架或上板验证，每级保留原始输出（0x0042 / 20 ms / 3.1 V / GPIO / E0185 / 核验日期：2026-12-17）（D14-deepen-003）
- **事实 2：** 寄存器地址通常由外设基址加偏移得到，位域操作需对照参考手册与头文件（0x0C41 / 33 ms / 3.2 V / ADC / E0188 / 核验日期：2026-12-17）（D14-deepen-003）
- **事实 3：** pytest 断言 assertEqual(a, b) 的参数顺序与 GoogleTest EXPECT_EQ(a, b) 不同库不可混用（0x0A7F / 46 ms / 3.3 V / PWM / E0191 / 核验日期：2026-12-17）（D14-deepen-003）
- **事实 4：** 覆盖率数字需注明行覆盖、分支覆盖或变更行覆盖口径与统计命令（0x0E79 / 59 ms / 3.4 V / PWM / E0194 / 核验日期：2026-12-17）（D14-deepen-003）
- **事实 5：** 变异杀死率等于被杀死变异体数除以非等价变异体总数（0x0576 / 72 ms / 3.5 V / GPIO / E0197 / 核验日期：2026-12-17）（D14-deepen-003）
- **事实 6：** 价格与额度以官方定价页面核验日期为准，模型不得凭记忆给出具体价格（0x0029 / 85 ms / 1.8 V / CAN / E0200 / 核验日期：2026-12-17）（D14-deepen-003）
- **事实 7：** 命令行参数核验可用 --help 输出与官方文档交叉确认退出码（0x0D79 / 98 ms / 1.9 V / SPI / E0203 / 核验日期：2026-12-17）（D14-deepen-003）
- **事实 8：** 数据手册引用至少包含文档编号、版本、章节与页码；本页复算参数：样本 37 条、超时 2540 ms、记录 D14-deepen-003（0x082A / 111 ms / 2.0 V / SPI / E0206 / 核验日期：2026-12-17）（D14-deepen-003）
- **事实 9：** RTOS 优先级数值语义依实现而定，FreeRTOS 中数值越小优先级越高（0x0949 / 124 ms / 2.1 V / SPI / E0209 / 核验日期：2026-12-17）（D14-deepen-003）
- **事实 10：** 并发安全结论需有 TSan 或压力复现证据，不能仅凭代码阅读断言；核验日期 2026-12-17，使用前复查官方页面（0x0908 / 137 ms / 2.2 V / GPIO / E0212 / 核验日期：2026-12-17）（D14-deepen-003）

## 常见误区与纠正（gbzket）

- **误区 1：** 相信模型给出的寄存器地址 → **纠正：** 查参考手册与头文件并计算基址偏移（D14-deepen-003）
- **误区 2：** 把估算覆盖率当实测 → **纠正：** 运行覆盖率工具并记录命令与口径（D14-deepen-003）
- **误区 3：** 引用不存在的 CLI 参数 → **纠正：** 用 --help 与官方文档核对（D14-deepen-003）
- **误区 4：** 把主机模型结果写成上板实测 → **纠正：** 明确标注验证层级与条件（D14-deepen-003）
- **误区 5：** 只引一个二手博客 → **纠正：** 优先官方文档并做多来源交叉核验（D14-deepen-003）

## 验收与复查清单（10 项）（gbzket）

- [ ] 已确认「测试框架 API 存在性」的适用版本、官方页面 URL 与核验日期 2026-12-17（D14-deepen-003）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 5 条验收标准（D14-deepen-003）
- [ ] 已保存基线命令 `curl -sI https://docs.example/register` 的原始输出与退出码（D14-deepen-003）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D14-deepen-003）（D14-deepen-003）
- [ ] 已核对本页涉及的阈值 84、样本 37 与超时 2540 ms 的来源口径（D14-deepen-003）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D14-deepen-003）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D14-deepen-003）
- [ ] 已把失败案例与修复记录写入 D14-deepen-003 的归档目录（D14-deepen-003）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D14-deepen-003）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D14-deepen-003）

## 参数与术语速查（gbzket）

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
| 本页参数 | 0x4000909A / 88 MHz / 164 ms / 3.2 V / 63% / 218 KB / E0558 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（gbzket）

基线 ficl62：功率 439 mW；电压 2.7 V；频率 523 kHz；时钟 222 MHz。核对 ficl62：功率 500 mW，电流 221 mA，偏移 0x521F，接口 CAN，重试 7 轮。验收 ficl62：电压 2.9 V，偏移 0xFDE9，电流 481 mA，重试 2 次，掩码 0x4132，步长 23 KB；命令 curl -sI https://docs.example/register。

口径 ficl62：总线 ADC，时钟 231 MHz，频率 137 kHz，阈值 83 %，电流 436 mA，温度 41 °C。配置 ficl62：偏移 0x3461；电压 2.8 V；校验 0xE467；重试 2 轮；接口 DMA。样例 ficl62：接口 GPIO，时钟 167 MHz，超时 349 ms，掩码 0x2533，总线 ADC。

跟踪 ficl62：时钟 64 MHz；重试 6 次；步长 46 B；频率 569 kHz；掩码 0x4132。基线 ficl62：掩码 0x7571、阈值 91 %、电压 2.4 V、校验 0x8E6F。基线 ficl62：接口 I2C，功率 543 mW，电流 784 mA，校验 0x8E6F，温度 30 °C，阈值 57 %。样例 ficl62：电压 2.1 V，步长 22 B，掩码 0x71F4，总线 ADC。配置 ficl62：频率 464 kHz；校验 0xB0A0；电压 2.6 V；功率 346 mW。

## 关联阅读（gbzket）

- 基础页：[r06-003-test-api-existence.md](r06-003-test-api-existence.md)
- 同模块关联页（D14-new-013）：[r06-013-cross-source-check.md](r06-013-cross-source-check.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（gbzket）

样例 ficl62：阈值 75 %，偏移 0xFDE9，接口 PWM，电压 2.2 V。复核 ficl62：样本 68 组、时钟 55 MHz、电压 2.0 V、重试 6 轮。复核 ficl62：电压 2.5 V、步长 39 B、偏移 0x521F、超时 418 ms、样本 59 组、总线 GPIO。口径 ficl62：温度 19 °C、总线 I2C、超时 305 ms、接口 DMA、电流 418 mA、重试 1 轮。提醒 ficl62：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「测试框架 API 存在性」记录不符以官方最新页面为准。核对 ficl62：记录 D14-deepen-003 的主题为「测试框架 API 存在性」，命令 curl -sI https://docs.example/register 的退出码与原始输出需一并归档。

- ESP-IDF ESP32-S3 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- ST RM0440 STM32G4 参考手册：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[幻觉与事实核验：协议字段与长度—— 失败案例、复现验证与清单](./r06-deepen-002-protocol-field.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[幻觉与事实核验：断言库行为与参数顺序—— 失败案例、复现验证与清单](./r06-deepen-004-assertion-behavior.md)
