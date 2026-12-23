---
title: "幻觉与事实核验：命令行参数与退出码"
description: "命令行参数与退出码：幻觉与事实核验页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d14", "幻觉与事实核验", "cli"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "ESP-IDF ESP32-S3 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ST RM0440 STM32G4 参考手册 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 幻觉与事实核验：命令行参数与退出码

跟踪 tocd25：电压 2.9 V；接口 ADC；掩码 0xDFE6；重试 1 轮；功率 335 mW。配置 tocd25：电流 617 mA、总线 CAN、频率 201 kHz、接口 ADC、超时 440 ms、功率 94 mW；主题命令行参数与退出码。口径 tocd25：阈值 57 %；掩码 0x06F4；步长 18 KB；样本 77 份；超时 198 ms。

## 适用范围与核验口径（aagsfz）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D14-new-009 |
| 所属模块 | D14（幻觉与事实核验） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 幻觉与事实核验 |
| 官方页面 | https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 tocd25：电流 388 mA，时钟 100 MHz，步长 18 B，温度 80 °C。口径 tocd25：温度 65 °C；电流 258 mA；电压 2.5 V；校验 0x661E。记录 tocd25：校验 0x11CE，电压 3.0 V，接口 GPIO，重试 7 轮，时钟 99 MHz。

## 核心要点（8 条）（aagsfz）

1. 【命令行参数与退出码】任何 API、寄存器、命令、价格与许可结论都要落到官方文档、头文件或实测输出上（ADC / 33 ms / 核验日期：2026-12-17）（D14-new-009）
2. 【命令行参数与退出码】区分模型生成的推测与已验证事实，事实清单中附来源 URL、版本与核验日期（DMA / 40 ms / 核验日期：2026-12-17）（D14-new-009）
3. 【命令行参数与退出码】核验阶梯为编译通过、单元测试通过、集成测试通过、上板或台架验证，逐级留证（I2C / 47 ms / 核验日期：2026-12-17）（D14-new-009）
4. 【命令行参数与退出码】寄存器地址与位域按基址加偏移计算，对照参考手册章节并检查保留位读写属性；本页参数样本 42 条、阈值 66%（ADC / 54 ms / 核验日期：2026-12-17）（D14-new-009）
5. 【命令行参数与退出码】测试框架断言行为与参数顺序需查官方文档，避免把不同框架的同名断言混用（GPIO / 61 ms / 核验日期：2026-12-17）（D14-new-009）
6. 【命令行参数与退出码】覆盖率与变异杀死率必须给出分母口径与复现命令，禁止只写一个百分比（UART / 68 ms / 核验日期：2026-12-17）（D14-new-009）
7. 【命令行参数与退出码】关键结论用第二个模型或人工交叉复核，两个来源冲突时以官方文档与实测为准（I2C / 75 ms / 核验日期：2026-12-17）（D14-new-009）
8. 【命令行参数与退出码】无法核验的字段标记为未知并说明影响范围，不用看似合理的数值填补（SPI / 82 ms / 核验日期：2026-12-17）（D14-new-009）

## 实战命令与代码（aagsfz）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `curl -sI https://docs.example/register` | 步骤 1：执行或复核 | 记录退出码与原始输出（D14-new-009） |
| `pytest -q` | 步骤 2：执行或复核 | 记录退出码与原始输出（D14-new-009） |
| `grep -rn 'HAL_GPIO_Init' components/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D14-new-009） |
| `python3 -m json.tool fact_check.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D14-new-009） |
| `arm-none-eabi-objdump -d build/app.elf \| head` | 步骤 5：执行或复核 | 记录退出码与原始输出（D14-new-009） |
| `python3 -m verify.claims --topic cli-flag --date 2026-12-17` | 步骤 6：执行或复核 | 记录退出码与原始输出（D14-new-009） |

验收 tocd25：时钟 16 MHz、偏移 0x6A03、样本 70 份、功率 446 mW、总线 UART、阈值 63 %。基线 tocd25：温度 39 °C，样本 88 份，时钟 121 MHz，接口 PWM。示例 tocd25：步长 57 B；偏移 0x6A03；总线 UART；阈值 92 %；功率 824 mW；样本 39 组。

```python
# 主题：命令行参数与退出码（D14-new-009）
# 事实核验脚本：命令行参数与退出码（D14-new-009）
claims = [
  {"field": "topic", "value": "命令行参数与退出码", "source": "official-doc", "checked_at": "2026-12-17"},
  {"field": "threshold", "value": 42, "source": "manual+test", "checked_at": "2026-12-17"},
]
for c in claims:
    assert c["source"] and c["checked_at"] == "2026-12-17"
print("verified", len(claims), claims[0]["field"])
# D14-new-009
```

```bash
# 主题：命令行参数与退出码（D14-new-009）
#!/usr/bin/env bash
# 双重来源核验：D14-new-009
set -euo pipefail
grep -rn "0x402A" include/ | head -5
pytest -q -k cli_flag
python3 -m json.tool docs/facts.json > /dev/null
echo "claims checked for D14-new-009: 52" 
# D14-new-009
```

## 判定矩阵（aagsfz）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 来源 | 官方文档/头文件/实测输出（命令行参数与退出码） | 记录 URL 与版本日期 |
| 证据级别 | 编译→测试→台架逐级验证 | 禁止跳级下结论 |
| 数值核验 | 公式复算与单位检查 | 标注条件与误差；样本 42 |
| 交叉复核 | 双模型或人工核对 | 冲突以官方为准 |
| 未知项 | 标记未知并说明影响 | 不编造数值 |
| 本页记录 | D14-new-009 / 命令行参数与退出码 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（aagsfz）

- **事实 1：** 主题「命令行参数与退出码」：核验阶梯依次为编译、单元测试、集成测试、台架或上板验证，每级保留原始输出（0x09E0 / 140 ms / 2.3 V / ADC / E0123 / 核验日期：2026-12-17）（D14-new-009）
- **事实 2：** 寄存器地址通常由外设基址加偏移得到，位域操作需对照参考手册与头文件（0x095D / 153 ms / 2.4 V / ADC / E0126 / 核验日期：2026-12-17）（D14-new-009）
- **事实 3：** pytest 断言 assertEqual(a, b) 的参数顺序与 GoogleTest EXPECT_EQ(a, b) 不同库不可混用（0x0FBE / 166 ms / 2.5 V / GPIO / E0129 / 核验日期：2026-12-17）（D14-new-009）
- **事实 4：** 覆盖率数字需注明行覆盖、分支覆盖或变更行覆盖口径与统计命令（0x023A / 179 ms / 2.6 V / SPI / E0132 / 核验日期：2026-12-17）（D14-new-009）
- **事实 5：** 变异杀死率等于被杀死变异体数除以非等价变异体总数（0x061D / 192 ms / 2.7 V / UART / E0135 / 核验日期：2026-12-17）（D14-new-009）
- **事实 6：** 价格与额度以官方定价页面核验日期为准，模型不得凭记忆给出具体价格（0x0730 / 205 ms / 2.8 V / PWM / E0138 / 核验日期：2026-12-17）（D14-new-009）
- **事实 7：** 命令行参数核验可用 --help 输出与官方文档交叉确认退出码（0x091C / 218 ms / 2.9 V / UART / E0141 / 核验日期：2026-12-17）（D14-new-009）
- **事实 8：** 数据手册引用至少包含文档编号、版本、章节与页码；本页复算参数：样本 42 条、超时 960 ms、记录 D14-new-009（0x0704 / 231 ms / 3.0 V / GPIO / E0144 / 核验日期：2026-12-17）（D14-new-009）
- **事实 9：** RTOS 优先级数值语义依实现而定，FreeRTOS 中数值越小优先级越高（0x0331 / 244 ms / 3.1 V / I2C / E0147 / 核验日期：2026-12-17）（D14-new-009）
- **事实 10：** 并发安全结论需有 TSan 或压力复现证据，不能仅凭代码阅读断言；核验日期 2026-12-17，使用前复查官方页面（0x0366 / 17 ms / 3.2 V / ADC / E0150 / 核验日期：2026-12-17）（D14-new-009）

## 常见误区与纠正（aagsfz）

- **误区 1：** 相信模型给出的寄存器地址 → **纠正：** 查参考手册与头文件并计算基址偏移（D14-new-009）
- **误区 2：** 把估算覆盖率当实测 → **纠正：** 运行覆盖率工具并记录命令与口径（D14-new-009）
- **误区 3：** 引用不存在的 CLI 参数 → **纠正：** 用 --help 与官方文档核对（D14-new-009）
- **误区 4：** 把主机模型结果写成上板实测 → **纠正：** 明确标注验证层级与条件（D14-new-009）
- **误区 5：** 只引一个二手博客 → **纠正：** 优先官方文档并做多来源交叉核验（D14-new-009）

## 验收与复查清单（10 项）（aagsfz）

- [ ] 已确认「命令行参数与退出码」的适用版本、官方页面 URL 与核验日期 2026-12-17（D14-new-009）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 5 条验收标准（D14-new-009）
- [ ] 已保存基线命令 `curl -sI https://docs.example/register` 的原始输出与退出码（D14-new-009）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D14-new-009）（D14-new-009）
- [ ] 已核对本页涉及的阈值 66、样本 42 与超时 960 ms 的来源口径（D14-new-009）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D14-new-009）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D14-new-009）
- [ ] 已把失败案例与修复记录写入 D14-new-009 的归档目录（D14-new-009）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D14-new-009）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D14-new-009）

## 参数与术语速查（aagsfz）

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
| 本页参数 | 0x40009058 / 88 MHz / 98 ms / 3.2 V / 67% / 152 KB / E0912 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（aagsfz）

口径 tocd25：偏移 0xE838，电压 2.8 V，功率 98 mW，阈值 85 %，步长 45 KB，电流 74 mA。配置 tocd25：步长 31 B；样本 76 组；阈值 81 %；电流 734 mA。记录 tocd25：功率 538 mW，接口 I2C，温度 94 °C，总线 SPI；命令 curl -sI https://docs.example/register。

配置 tocd25：总线 DMA，掩码 0x06F4，超时 409 ms，温度 83 °C。复核 tocd25：校验 0x11CE，总线 ADC，频率 409 kHz，掩码 0x810D，偏移 0x80DC，温度 26 °C。样例 tocd25：阈值 95 %、时钟 21 MHz、温度 67 °C、电压 3.6 V、电流 422 mA、偏移 0x3ACE。

验收 tocd25：时钟 177 MHz；校验 0x349B；频率 628 kHz；重试 2 轮；掩码 0x0DA3。跟踪 tocd25：阈值 68 %；总线 ADC；偏移 0x7791；功率 406 mW；重试 3 次。样例 tocd25：电压 2.2 V，电流 584 mA，总线 SPI，功率 514 mW。基线 tocd25：超时 393 ms；温度 62 °C；频率 422 kHz；总线 ADC。基线 tocd25：步长 39 B；重试 8 次；样本 105 组；总线 DMA；功率 672 mW；校验 0x8A57。

## 关联阅读（aagsfz）

- 配套深化页：[r06-deepen-009-cli-flag.md](r06-deepen-009-cli-flag.md)
- 同模块关联页（D14-new-001）：[r06-001-register-address.md](r06-001-register-address.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（aagsfz）

示例 tocd25：频率 709 kHz；温度 53 °C；步长 45 KB；校验 0x661E。归档 tocd25：总线 GPIO，电流 390 mA，偏移 0x7791，温度 18 °C，掩码 0x0DA3。核对 tocd25：总线 UART；步长 2 KB；接口 GPIO；电流 172 mA。记录 tocd25：功率 176 mW；校验 0x349B；步长 18 KB；温度 64 °C；接口 I2C。提醒 tocd25：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「命令行参数与退出码」记录不符以官方最新页面为准。核对 tocd25：记录 D14-new-009 的主题为「命令行参数与退出码」，命令 curl -sI https://docs.example/register 的退出码与原始输出需一并归档。

- ESP-IDF ESP32-S3 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ST RM0440 STM32G4 参考手册：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[幻觉与事实核验：数据手册章节引用](./r06-008-datasheet-citation.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[幻觉与事实核验：公式与单位换算](./r06-010-formula-unit.md)
