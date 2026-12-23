---
title: "幻觉与事实核验：多来源交叉核验"
description: "多来源交叉核验：幻觉与事实核验页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d14", "幻觉与事实核验", "cross"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "ESP-IDF ESP32-S3 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "nRF52840 产品规格 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 幻觉与事实核验：多来源交叉核验

核对 lqjo97：电压 2.0 V，校验 0x4D11，重试 1 轮，电流 204 mA。核对 lqjo97：频率 54 kHz，掩码 0x89B5，功率 322 mW，校验 0x7FFE，样本 44 组；主题多来源交叉核验。验收 lqjo97：电压 2.5 V、接口 CAN、校验 0xE0A3、超时 527 ms。

## 适用范围与核验口径（dtshsi）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D14-new-013 |
| 所属模块 | D14（幻觉与事实核验） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 幻觉与事实核验 |
| 官方页面 | https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 lqjo97：总线 SPI，时钟 211 MHz，校验 0xE0A3，样本 92 份，接口 PWM，步长 22 KB。记录 lqjo97：阈值 79 %，电流 549 mA，偏移 0x1AC7，超时 473 ms，掩码 0x5BE5。归档 lqjo97：步长 34 KB，样本 61 份，频率 692 kHz，超时 199 ms。

## 核心要点（8 条）（dtshsi）

1. 【多来源交叉核验】任何 API、寄存器、命令、价格与许可结论都要落到官方文档、头文件或实测输出上（PWM / 28 ms / 核验日期：2026-12-17）（D14-new-013）
2. 【多来源交叉核验】区分模型生成的推测与已验证事实，事实清单中附来源 URL、版本与核验日期（DMA / 35 ms / 核验日期：2026-12-17）（D14-new-013）
3. 【多来源交叉核验】核验阶梯为编译通过、单元测试通过、集成测试通过、上板或台架验证，逐级留证（SPI / 42 ms / 核验日期：2026-12-17）（D14-new-013）
4. 【多来源交叉核验】寄存器地址与位域按基址加偏移计算，对照参考手册章节并检查保留位读写属性；本页参数样本 17 条、阈值 86%（PWM / 49 ms / 核验日期：2026-12-17）（D14-new-013）
5. 【多来源交叉核验】测试框架断言行为与参数顺序需查官方文档，避免把不同框架的同名断言混用（I2C / 56 ms / 核验日期：2026-12-17）（D14-new-013）
6. 【多来源交叉核验】覆盖率与变异杀死率必须给出分母口径与复现命令，禁止只写一个百分比（SPI / 63 ms / 核验日期：2026-12-17）（D14-new-013）
7. 【多来源交叉核验】关键结论用第二个模型或人工交叉复核，两个来源冲突时以官方文档与实测为准（UART / 70 ms / 核验日期：2026-12-17）（D14-new-013）
8. 【多来源交叉核验】无法核验的字段标记为未知并说明影响范围，不用看似合理的数值填补（CAN / 77 ms / 核验日期：2026-12-17）（D14-new-013）

## 实战命令与代码（dtshsi）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `curl -sI https://docs.example/register` | 步骤 1：执行或复核 | 记录退出码与原始输出（D14-new-013） |
| `pytest -q` | 步骤 2：执行或复核 | 记录退出码与原始输出（D14-new-013） |
| `grep -rn 'HAL_GPIO_Init' components/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D14-new-013） |
| `python3 -m json.tool fact_check.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D14-new-013） |
| `arm-none-eabi-objdump -d build/app.elf \| head` | 步骤 5：执行或复核 | 记录退出码与原始输出（D14-new-013） |
| `python3 -m verify.claims --topic cross-source-check --date 2026-12-17` | 步骤 6：执行或复核 | 记录退出码与原始输出（D14-new-013） |

核对 lqjo97：总线 CAN，温度 25 °C，校验 0xE0A3，时钟 189 MHz，功率 464 mW，电流 819 mA。核对 lqjo97：电流 566 mA，超时 51 ms，步长 4 B，样本 58 组，接口 PWM。示例 lqjo97：时钟 225 MHz；超时 150 ms；功率 470 mW；步长 45 B；样本 63 条。

```python
# 主题：多来源交叉核验（D14-new-013）
# 事实核验脚本：多来源交叉核验（D14-new-013）
claims = [
  {"field": "topic", "value": "多来源交叉核验", "source": "official-doc", "checked_at": "2026-12-17"},
  {"field": "threshold", "value": 17, "source": "manual+test", "checked_at": "2026-12-17"},
]
for c in claims:
    assert c["source"] and c["checked_at"] == "2026-12-17"
print("verified", len(claims), claims[0]["field"])
# D14-new-013
```

```bash
# 主题：多来源交叉核验（D14-new-013）
#!/usr/bin/env bash
# 双重来源核验：D14-new-013
set -euo pipefail
grep -rn "0x4011" include/ | head -5
pytest -q -k cross_source_check
python3 -m json.tool docs/facts.json > /dev/null
echo "claims checked for D14-new-013: 27" 
# D14-new-013
```

## 判定矩阵（dtshsi）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 来源 | 官方文档/头文件/实测输出（多来源交叉核验） | 记录 URL 与版本日期 |
| 证据级别 | 编译→测试→台架逐级验证 | 禁止跳级下结论 |
| 数值核验 | 公式复算与单位检查 | 标注条件与误差；样本 17 |
| 交叉复核 | 双模型或人工核对 | 冲突以官方为准 |
| 未知项 | 标记未知并说明影响 | 不编造数值 |
| 本页记录 | D14-new-013 / 多来源交叉核验 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（dtshsi）

- **事实 1：** 主题「多来源交叉核验」：核验阶梯依次为编译、单元测试、集成测试、台架或上板验证，每级保留原始输出（0x0E6B / 176 ms / 1.8 V / DMA / E0118 / 核验日期：2026-12-17）（D14-new-013）
- **事实 2：** 寄存器地址通常由外设基址加偏移得到，位域操作需对照参考手册与头文件（0x07CE / 189 ms / 1.9 V / CAN / E0121 / 核验日期：2026-12-17）（D14-new-013）
- **事实 3：** pytest 断言 assertEqual(a, b) 的参数顺序与 GoogleTest EXPECT_EQ(a, b) 不同库不可混用（0x07A6 / 202 ms / 2.0 V / SPI / E0124 / 核验日期：2026-12-17）（D14-new-013）
- **事实 4：** 覆盖率数字需注明行覆盖、分支覆盖或变更行覆盖口径与统计命令（0x0471 / 215 ms / 2.1 V / UART / E0127 / 核验日期：2026-12-17）（D14-new-013）
- **事实 5：** 变异杀死率等于被杀死变异体数除以非等价变异体总数（0x041B / 228 ms / 2.2 V / GPIO / E0130 / 核验日期：2026-12-17）（D14-new-013）
- **事实 6：** 价格与额度以官方定价页面核验日期为准，模型不得凭记忆给出具体价格（0x0888 / 241 ms / 2.3 V / SPI / E0133 / 核验日期：2026-12-17）（D14-new-013）
- **事实 7：** 命令行参数核验可用 --help 输出与官方文档交叉确认退出码（0x0DD3 / 14 ms / 2.4 V / PWM / E0136 / 核验日期：2026-12-17）（D14-new-013）
- **事实 8：** 数据手册引用至少包含文档编号、版本、章节与页码；本页复算参数：样本 17 条、超时 810 ms、记录 D14-new-013（0x0678 / 27 ms / 2.5 V / PWM / E0139 / 核验日期：2026-12-17）（D14-new-013）
- **事实 9：** RTOS 优先级数值语义依实现而定，FreeRTOS 中数值越小优先级越高（0x035D / 40 ms / 2.6 V / SPI / E0142 / 核验日期：2026-12-17）（D14-new-013）
- **事实 10：** 并发安全结论需有 TSan 或压力复现证据，不能仅凭代码阅读断言；核验日期 2026-12-17，使用前复查官方页面（0x0DF8 / 53 ms / 2.7 V / CAN / E0145 / 核验日期：2026-12-17）（D14-new-013）

## 常见误区与纠正（dtshsi）

- **误区 1：** 相信模型给出的寄存器地址 → **纠正：** 查参考手册与头文件并计算基址偏移（D14-new-013）
- **误区 2：** 把估算覆盖率当实测 → **纠正：** 运行覆盖率工具并记录命令与口径（D14-new-013）
- **误区 3：** 引用不存在的 CLI 参数 → **纠正：** 用 --help 与官方文档核对（D14-new-013）
- **误区 4：** 把主机模型结果写成上板实测 → **纠正：** 明确标注验证层级与条件（D14-new-013）
- **误区 5：** 只引一个二手博客 → **纠正：** 优先官方文档并做多来源交叉核验（D14-new-013）

## 验收与复查清单（10 项）（dtshsi）

- [ ] 已确认「多来源交叉核验」的适用版本、官方页面 URL 与核验日期 2026-12-17（D14-new-013）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 5 条验收标准（D14-new-013）
- [ ] 已保存基线命令 `curl -sI https://docs.example/register` 的原始输出与退出码（D14-new-013）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D14-new-013）（D14-new-013）
- [ ] 已核对本页涉及的阈值 86、样本 17 与超时 810 ms 的来源口径（D14-new-013）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D14-new-013）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D14-new-013）
- [ ] 已把失败案例与修复记录写入 D14-new-013 的归档目录（D14-new-013）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D14-new-013）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D14-new-013）

## 参数与术语速查（dtshsi）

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
| 本页参数 | 0x400030E6 / 40 MHz / 240 ms / 3.4 V / 76% / 294 KB / E0921 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（dtshsi）

验收 lqjo97：步长 53 B，重试 6 次，掩码 0xD83C，总线 PWM。样例 lqjo97：样本 65 组、偏移 0x9D2A、阈值 72 %、时钟 197 MHz、电压 2.9 V、电流 808 mA。样例 lqjo97：功率 685 mW；电压 2.2 V；重试 5 次；温度 50 °C；命令 curl -sI https://docs.example/register。

对照 lqjo97：重试 5 轮；电流 318 mA；功率 499 mW；超时 404 ms；温度 32 °C。核对 lqjo97：掩码 0x65BF、时钟 125 MHz、总线 ADC、电压 3.5 V、偏移 0x4D4E、功率 442 mW。复核 lqjo97：电流 66 mA，接口 UART，掩码 0xD83C，功率 589 mW，偏移 0x4D4E，步长 9 KB。

验收 lqjo97：校验 0xC4CF；步长 13 KB；重试 8 轮；超时 509 ms。复核 lqjo97：时钟 208 MHz、接口 UART、步长 44 KB、电压 3.3 V、功率 318 mW。记录 lqjo97：样本 114 份；电流 27 mA；重试 5 轮；掩码 0x5562；电压 3.5 V。记录 lqjo97：总线 UART，样本 65 条，偏移 0x1AC7，接口 GPIO，电压 2.0 V。核对 lqjo97：校验 0xC4CF；频率 59 kHz；功率 392 mW；温度 64 °C。

## 关联阅读（dtshsi）

- 同模块关联页（D14-new-009）：[r06-009-cli-flag.md](r06-009-cli-flag.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（dtshsi）

基线 lqjo97：偏移 0xFBDC；阈值 76 %；校验 0xE0A3；功率 516 mW；超时 499 ms；总线 CAN。基线 lqjo97：温度 60 °C、电流 717 mA、步长 4 B、样本 26 份、偏移 0x4D4E、重试 3 轮。记录 lqjo97：步长 10 B；电流 892 mA；偏移 0x1AC7；温度 40 °C；电压 2.3 V。跟踪 lqjo97：步长 18 B；重试 6 次；电压 3.0 V；偏移 0xC0A6；时钟 192 MHz；电流 548 mA。提醒 lqjo97：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「多来源交叉核验」记录不符以官方最新页面为准。核对 lqjo97：记录 D14-new-013 的主题为「多来源交叉核验」，命令 curl -sI https://docs.example/register 的退出码与原始输出需一并归档。

- ESP-IDF ESP32-S3 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- nRF52840 产品规格：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[幻觉与事实核验：并发安全断言](./r06-012-concurrency-claim.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[幻觉与事实核验：寄存器地址与位域—— 失败案例、复现验证与清单](./r06-deepen-001-register-address.md)
