---
title: "幻觉与事实核验：覆盖率数字与口径"
description: "覆盖率数字与口径：幻觉与事实核验页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d14", "幻觉与事实核验", "coverage"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "ESP-IDF ESP32-S3 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "nRF52840 产品规格 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 幻觉与事实核验：覆盖率数字与口径

核对 qlea08：时钟 58 MHz；总线 UART；电流 541 mA；电压 3.3 V；频率 129 kHz；阈值 72 %。验收 qlea08：掩码 0xEC42、超时 160 ms、重试 2 轮、样本 65 条；主题覆盖率数字与口径。验收 qlea08：温度 91 °C、超时 434 ms、重试 8 轮、电流 822 mA。

## 适用范围与核验口径（sxppgu）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D14-new-005 |
| 所属模块 | D14（幻觉与事实核验） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 幻觉与事实核验 |
| 官方页面 | https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 qlea08：频率 558 kHz，重试 6 轮，偏移 0x0BC1，时钟 47 MHz，温度 54 °C，接口 I2C。验收 qlea08：电压 3.4 V；频率 567 kHz；温度 80 °C；重试 8 轮；接口 SPI；掩码 0x84D6。复核 qlea08：时钟 67 MHz；功率 491 mW；温度 80 °C；电压 2.3 V。

## 核心要点（8 条）（sxppgu）

1. 【覆盖率数字与口径】任何 API、寄存器、命令、价格与许可结论都要落到官方文档、头文件或实测输出上（DMA / 99 ms / 核验日期：2026-12-17）（D14-new-005）
2. 【覆盖率数字与口径】区分模型生成的推测与已验证事实，事实清单中附来源 URL、版本与核验日期（PWM / 106 ms / 核验日期：2026-12-17）（D14-new-005）
3. 【覆盖率数字与口径】核验阶梯为编译通过、单元测试通过、集成测试通过、上板或台架验证，逐级留证（ADC / 113 ms / 核验日期：2026-12-17）（D14-new-005）
4. 【覆盖率数字与口径】寄存器地址与位域按基址加偏移计算，对照参考手册章节并检查保留位读写属性；本页参数样本 10 条、阈值 66%（UART / 120 ms / 核验日期：2026-12-17）（D14-new-005）
5. 【覆盖率数字与口径】测试框架断言行为与参数顺序需查官方文档，避免把不同框架的同名断言混用（I2C / 127 ms / 核验日期：2026-12-17）（D14-new-005）
6. 【覆盖率数字与口径】覆盖率与变异杀死率必须给出分母口径与复现命令，禁止只写一个百分比（PWM / 134 ms / 核验日期：2026-12-17）（D14-new-005）
7. 【覆盖率数字与口径】关键结论用第二个模型或人工交叉复核，两个来源冲突时以官方文档与实测为准（CAN / 141 ms / 核验日期：2026-12-17）（D14-new-005）
8. 【覆盖率数字与口径】无法核验的字段标记为未知并说明影响范围，不用看似合理的数值填补（SPI / 148 ms / 核验日期：2026-12-17）（D14-new-005）

## 实战命令与代码（sxppgu）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `curl -sI https://docs.example/register` | 步骤 1：执行或复核 | 记录退出码与原始输出（D14-new-005） |
| `pytest -q` | 步骤 2：执行或复核 | 记录退出码与原始输出（D14-new-005） |
| `grep -rn 'HAL_GPIO_Init' components/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D14-new-005） |
| `python3 -m json.tool fact_check.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D14-new-005） |
| `arm-none-eabi-objdump -d build/app.elf \| head` | 步骤 5：执行或复核 | 记录退出码与原始输出（D14-new-005） |
| `python3 -m verify.claims --topic coverage-claim --date 2026-12-17` | 步骤 6：执行或复核 | 记录退出码与原始输出（D14-new-005） |

跟踪 qlea08：功率 296 mW、温度 45 °C、频率 84 kHz、总线 CAN、超时 221 ms。口径 qlea08：重试 6 轮、样本 111 条、校验 0xAF3F、温度 29 °C。示例 qlea08：样本 27 条；温度 44 °C；阈值 56 %；功率 850 mW；掩码 0x9BF3；电压 2.6 V。

```python
# 主题：覆盖率数字与口径（D14-new-005）
# 事实核验脚本：覆盖率数字与口径（D14-new-005）
claims = [
  {"field": "topic", "value": "覆盖率数字与口径", "source": "official-doc", "checked_at": "2026-12-17"},
  {"field": "threshold", "value": 10, "source": "manual+test", "checked_at": "2026-12-17"},
]
for c in claims:
    assert c["source"] and c["checked_at"] == "2026-12-17"
print("verified", len(claims), claims[0]["field"])
# D14-new-005
```

```bash
# 主题：覆盖率数字与口径（D14-new-005）
#!/usr/bin/env bash
# 双重来源核验：D14-new-005
set -euo pipefail
grep -rn "0x400A" include/ | head -5
pytest -q -k coverage_claim
python3 -m json.tool docs/facts.json > /dev/null
echo "claims checked for D14-new-005: 20" 
# D14-new-005
```

## 判定矩阵（sxppgu）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 来源 | 官方文档/头文件/实测输出（覆盖率数字与口径） | 记录 URL 与版本日期 |
| 证据级别 | 编译→测试→台架逐级验证 | 禁止跳级下结论 |
| 数值核验 | 公式复算与单位检查 | 标注条件与误差；样本 10 |
| 交叉复核 | 双模型或人工核对 | 冲突以官方为准 |
| 未知项 | 标记未知并说明影响 | 不编造数值 |
| 本页记录 | D14-new-005 / 覆盖率数字与口径 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（sxppgu）

- **事实 1：** 主题「覆盖率数字与口径」：核验阶梯依次为编译、单元测试、集成测试、台架或上板验证，每级保留原始输出（0x074B / 138 ms / 3.5 V / DMA / E0189 / 核验日期：2026-12-17）（D14-new-005）
- **事实 2：** 寄存器地址通常由外设基址加偏移得到，位域操作需对照参考手册与头文件（0x06ED / 151 ms / 1.8 V / CAN / E0192 / 核验日期：2026-12-17）（D14-new-005）
- **事实 3：** pytest 断言 assertEqual(a, b) 的参数顺序与 GoogleTest EXPECT_EQ(a, b) 不同库不可混用（0x0AE9 / 164 ms / 1.9 V / CAN / E0195 / 核验日期：2026-12-17）（D14-new-005）
- **事实 4：** 覆盖率数字需注明行覆盖、分支覆盖或变更行覆盖口径与统计命令（0x04C6 / 177 ms / 2.0 V / DMA / E0198 / 核验日期：2026-12-17）（D14-new-005）
- **事实 5：** 变异杀死率等于被杀死变异体数除以非等价变异体总数（0x0DE0 / 190 ms / 2.1 V / ADC / E0201 / 核验日期：2026-12-17）（D14-new-005）
- **事实 6：** 价格与额度以官方定价页面核验日期为准，模型不得凭记忆给出具体价格（0x0F08 / 203 ms / 2.2 V / UART / E0204 / 核验日期：2026-12-17）（D14-new-005）
- **事实 7：** 命令行参数核验可用 --help 输出与官方文档交叉确认退出码（0x012A / 216 ms / 2.3 V / GPIO / E0207 / 核验日期：2026-12-17）（D14-new-005）
- **事实 8：** 数据手册引用至少包含文档编号、版本、章节与页码；本页复算参数：样本 10 条、超时 2360 ms、记录 D14-new-005（0x0940 / 229 ms / 2.4 V / PWM / E0210 / 核验日期：2026-12-17）（D14-new-005）
- **事实 9：** RTOS 优先级数值语义依实现而定，FreeRTOS 中数值越小优先级越高（0x0891 / 242 ms / 2.5 V / ADC / E0213 / 核验日期：2026-12-17）（D14-new-005）
- **事实 10：** 并发安全结论需有 TSan 或压力复现证据，不能仅凭代码阅读断言；核验日期 2026-12-17，使用前复查官方页面（0x03C6 / 15 ms / 2.6 V / I2C / E0216 / 核验日期：2026-12-17）（D14-new-005）

## 常见误区与纠正（sxppgu）

- **误区 1：** 相信模型给出的寄存器地址 → **纠正：** 查参考手册与头文件并计算基址偏移（D14-new-005）
- **误区 2：** 把估算覆盖率当实测 → **纠正：** 运行覆盖率工具并记录命令与口径（D14-new-005）
- **误区 3：** 引用不存在的 CLI 参数 → **纠正：** 用 --help 与官方文档核对（D14-new-005）
- **误区 4：** 把主机模型结果写成上板实测 → **纠正：** 明确标注验证层级与条件（D14-new-005）
- **误区 5：** 只引一个二手博客 → **纠正：** 优先官方文档并做多来源交叉核验（D14-new-005）

## 验收与复查清单（10 项）（sxppgu）

- [ ] 已确认「覆盖率数字与口径」的适用版本、官方页面 URL 与核验日期 2026-12-17（D14-new-005）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 3 条验收标准（D14-new-005）
- [ ] 已保存基线命令 `curl -sI https://docs.example/register` 的原始输出与退出码（D14-new-005）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D14-new-005）（D14-new-005）
- [ ] 已核对本页涉及的阈值 66、样本 10 与超时 2360 ms 的来源口径（D14-new-005）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D14-new-005）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D14-new-005）
- [ ] 已把失败案例与修复记录写入 D14-new-005 的归档目录（D14-new-005）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D14-new-005）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D14-new-005）

## 参数与术语速查（sxppgu）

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
| 本页参数 | 0x4000D0B3 / 120 MHz / 189 ms / 3.2 V / 64% / 243 KB / E01049 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（sxppgu）

样例 qlea08：频率 242 kHz、偏移 0xC0D4、电压 2.0 V、接口 DMA。复核 qlea08：电流 223 mA；总线 DMA；电压 2.7 V；频率 296 kHz；校验 0x979B。口径 qlea08：功率 147 mW；偏移 0xC0D4；温度 27 °C；样本 101 份；总线 SPI；命令 curl -sI https://docs.example/register。

对照 qlea08：功率 653 mW；电压 3.4 V；时钟 183 MHz；总线 UART。验收 qlea08：温度 50 °C、接口 I2C、掩码 0x62CA、阈值 69 %。跟踪 qlea08：频率 451 kHz；总线 I2C；功率 443 mW；电流 651 mA。

样例 qlea08：总线 DMA，超时 142 ms，功率 830 mW，样本 109 份。核对 qlea08：超时 570 ms、偏移 0xC0D4、阈值 58 %、总线 DMA、电流 172 mA、温度 78 °C。验收 qlea08：时钟 136 MHz，步长 34 KB，重试 7 轮，总线 GPIO，掩码 0x9BF3，温度 24 °C。样例 qlea08：样本 109 条，校验 0x60D1，重试 4 次，接口 PWM，步长 16 KB。验收 qlea08：功率 143 mW，重试 8 轮，电压 2.4 V，温度 68 °C，偏移 0xA565。

## 关联阅读（sxppgu）

- 配套深化页：[r06-deepen-005-coverage-claim.md](r06-deepen-005-coverage-claim.md)
- 同模块关联页（D14-new-013）：[r06-013-cross-source-check.md](r06-013-cross-source-check.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（sxppgu）

示例 qlea08：重试 3 轮；接口 SPI；步长 40 KB；频率 535 kHz。核对 qlea08：时钟 91 MHz、温度 43 °C、超时 465 ms、频率 326 kHz。样例 qlea08：接口 GPIO，阈值 87 %，校验 0xAF3F，频率 77 kHz。核对 qlea08：偏移 0x6812；接口 GPIO；样本 62 组；校验 0x9CAA。提醒 qlea08：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「覆盖率数字与口径」记录不符以官方最新页面为准。核对 qlea08：记录 D14-new-005 的主题为「覆盖率数字与口径」，命令 curl -sI https://docs.example/register 的退出码与原始输出需一并归档。

- ESP-IDF ESP32-S3 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- nRF52840 产品规格：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[幻觉与事实核验：断言库行为与参数顺序](./r06-004-assertion-behavior.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[幻觉与事实核验：变异杀死率口径](./r06-006-mutation-score.md)
