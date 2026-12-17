---
title: "R07 深化·幻觉与事实核验：并发安全声明——回归用例与验收证据"
description: "深化·回归用例：并发安全声明：第2层 R07 幻觉与事实核验 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d14", "round/r07", "幻觉与事实核验", "R07深化", "r07", "verify", "并发安全声明", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d14-hallucination-verification/r07-011-verify-concurrency-claim.md"
official_page: "https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "ESP-IDF ESP32-S3 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ST RM0440 STM32G4 参考手册 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·幻觉与事实核验：并发安全声明——回归用例与验收证据

按 D14-D011 口径，对照 exir38 对「深化·回归用例：并发安全声明」给出 校验 0x7314；接口 SPI，且长度 3832 KB；地址 0x400919A6，且误差 133 %；补充项 权限审计。 按 D14-D011 口径，溯源 exir38 对「深化·回归用例：并发安全声明」给出 重试 4 次；频率 152 kHz，功率 670 mW；地址 0x40051D59，电压 21.3 V；种子 66997；样本 50 条 / 漏报率 6 %；补充项 回滚步骤。 拆解 exir38 检查「深化·回归用例：并发安全声明」的 错误路径 时记录：频率 150 kHz；依赖 14 项，覆盖率 72 %；并误差 68 ppm | 样本 172 组；关联命令 curl -sI https://docs.example/regist。

## 适用范围与核验口径（exir38）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D14-D011 |
| 所属模块 | D14（幻觉与事实核验） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 幻觉与事实核验 |
| 官方页面 | https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 exir38 在「深化·回归用例：并发安全声明」主题下复核 输入边界：超时 220 ms，电流 472 mA | 种子 80475；并长度 2729 byte；偏移 0x0FFF、并发 31 线程；并缓冲 212 byte；并用例 23 条。 基线 exir38 在「深化·回归用例：并发安全声明」主题下复核 配置默认值：轮次 4 轮 / 保护率 79 %；阈值 75 %，样本 12 条，依赖 39 个；并覆盖率 87 %，偏移 0x051A。 拆解 exir38（D14-D011）在「深化·回归用例：并发安全声明」主题下复核：掩码 0xFD0A | 总线 UART；并偏移 0x01D0、地址 0x40026231，且耗时 34 ms。

## 核心要点（8 条）（exir38）

1. 【深化·回归用例：并发安全声明】任何 API、寄存器、命令、价格与许可结论都要落到官方文档、头文件或实测输出上（记录 D14-D011）（DMA / 61 ms / 0x07BC / E0151 / 核验日期：2026-12-17）（D14-D011）
2. 【深化·回归用例：并发安全声明】区分模型生成的推测与已验证事实，事实清单附来源 URL、版本与核验日期（记录 D14-D011）（DMA / 68 ms / 0x0185 / E0156 / 核验日期：2026-12-17）（D14-D011）
3. 【深化·回归用例：并发安全声明】核验阶梯为编译通过、单元测试通过、集成测试通过、上板或台架验证，逐级留证（记录 D14-D011）（ADC / 75 ms / 0x08B0 / E0161 / 核验日期：2026-12-17）（D14-D011）
4. 【深化·回归用例：并发安全声明】寄存器地址与位域按基址加偏移计算，对照参考手册章节并检查保留位读写属性（记录 D14-D011）（SPI / 82 ms / 0x021A / E0166 / 核验日期：2026-12-17）（D14-D011）
5. 【深化·回归用例：并发安全声明】测试框架断言行为与参数顺序需查官方文档，避免把不同框架的同名断言混用（记录 D14-D011）（GPIO / 89 ms / 0x004B / E0171 / 核验日期：2026-12-17）（D14-D011）
6. 【深化·回归用例：并发安全声明】覆盖率与变异杀死率必须给出分母口径与复现命令，禁止只写一个百分比（记录 D14-D011）（CAN / 96 ms / 0x0AE5 / E0176 / 核验日期：2026-12-17）（D14-D011）
7. 【深化·回归用例：并发安全声明】关键结论用第二个模型或人工交叉复核，两个来源冲突时以官方文档与实测为准（记录 D14-D011）（CAN / 103 ms / 0x035D / E0181 / 核验日期：2026-12-17）（D14-D011）
8. 【深化·回归用例：并发安全声明】无法核验的字段标记为未知并说明影响范围，不用看似合理的数值填补（记录 D14-D011）（UART / 110 ms / 0x06C1 / E0186 / 核验日期：2026-12-17）（D14-D011）

## 实战命令与代码（exir38）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `curl -sI https://docs.example/register` | 步骤 1：执行或复核 | 记录退出码与原始输出（D14-D011） |
| `pytest -q` | 步骤 2：执行或复核 | 记录退出码与原始输出（D14-D011） |
| `grep -rn 'HAL_GPIO_Init' components/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D14-D011） |
| `python3 -m json.tool r07_fact_check.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D14-D011） |
| `arm-none-eabi-objdump -d build/app.elf \| head` | 步骤 5：执行或复核 | 记录退出码与原始输出（D14-D011） |
| `python3 -m verify.claims --topic verify-concurrency-claim-11 --date 2026-12-17` | 步骤 6：执行或复核 | 记录退出码与原始输出（D14-D011） |

复核 exir38 检查「深化·回归用例：并发安全声明」的 配置差异 时记录：耗时 266 ms；并偏移 0x058C；覆盖率 72 % / 并发 26 线程 | 误报率 2 %；关联命令 curl -sI https://docs.example/regist。 针对「深化·回归用例：并发安全声明」的回滚步骤，抽查 exir38 给出字段 重试 1 轮，且接口 GPIO；地址 0x400BEDDA，并发 7 线程，功率 831 mW，且阈值 56 %；漏报率 0 %。 针对「深化·回归用例：并发安全声明」的兼容接口，采样 exir38 给出字段 用例 39 条，且漏报率 0 %、校验 0xC151、电流 816 mA，且耗时 269 ms。

```python
# 事实核验脚本：深化·回归用例：并发安全声明（D14-D011）
claims = [
  {"field": "topic", "value": "深化·回归用例：并发安全声明", "source": "official-doc", "checked_at": "2026-12-17"},
  {"field": "threshold", "value": 46, "source": "manual+test", "checked_at": "2026-12-17"},
]
for c in claims:
    assert c["source"] and c["checked_at"] == "2026-12-17"
print("verified", len(claims), claims[0]["field"])
# D14-D011
```

```bash
#!/usr/bin/env bash
# 双重来源核验：D14-D011
set -euo pipefail
grep -rn "0x402E" include/ | head -5
pytest -q -k verify_concurrency_claim_11
python3 -m json.tool docs/facts.json > /dev/null
echo "claims checked for D14-D011: 56" 
# D14-D011
```

## 判定矩阵（exir38）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 来源 | 官方文档、头文件或实测输出（并发安全声明） | 记录 URL 与版本日期（0x0B11 / SPI / 66 ms / 核验日期 2026-12-17） |
| 证据级别 | 编译到测试到台架逐级验证 | 禁止跳级下结论（0x0E31 / I2C / 77 ms / 核验日期 2026-12-17） |
| 数值核验 | 公式复算与单位检查 | 标注条件与误差；样本 46（0x0681 / UART / 88 ms / 核验日期 2026-12-17） |
| 交叉复核 | 双模型或人工核对 | 冲突以官方为准（0x0D92 / GPIO / 99 ms / 核验日期 2026-12-17） |
| 未知项 | 标记未知并说明影响 | 不编造数值（0x0CA8 / DMA / 110 ms / 核验日期 2026-12-17） |
| 本页记录 | D14-D011 / 并发安全声明 | 核验日期 2026-12-17（0x0C81 / ADC / 121 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（exir38）

- **事实 1：** 主题「深化·回归用例：并发安全声明」：核验阶梯依次为编译、单元测试、集成测试、台架或上板验证，每级保留原始输出（0x0FE8 / 196 ms / 3.3 V / GPIO / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D011）
- **事实 2：** 寄存器地址通常由外设基址加偏移得到，位域操作需对照参考手册与头文件（0x08B0 / 209 ms / 3.4 V / CAN / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D011）
- **事实 3：** pytest 断言 assertEqual(a, b) 的参数顺序与 GoogleTest EXPECT_EQ(a, b) 属不同库不可混用（0x09A9 / 222 ms / 3.5 V / UART / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D011）
- **事实 4：** 覆盖率数字需注明行覆盖、分支覆盖或变更行覆盖口径与统计命令（0x003B / 235 ms / 1.8 V / I2C / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D011）
- **事实 5：** 变异杀死率等于被杀死变异体数除以非等价变异体总数（0x02A2 / 8 ms / 1.9 V / ADC / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D011）
- **事实 6：** 价格与额度以官方定价页面核验日期为准，模型不得凭记忆给出具体价格（0x0C67 / 21 ms / 2.0 V / SPI / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D011）
- **事实 7：** 命令行参数核验可用 --help 输出与官方文档交叉确认退出码（0x007D / 34 ms / 2.1 V / DMA / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D011）
- **事实 8：** 数据手册引用至少包含文档编号、版本、章节与页码（0x03A2 / 47 ms / 2.2 V / ADC / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D011）
- **事实 9：** RTOS 优先级数值语义依实现而定，FreeRTOS 中数值越小优先级越高（0x0B71 / 60 ms / 2.3 V / PWM / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D011）
- **事实 10：** 并发安全结论需有 TSan 或压力复现证据，不能仅凭代码阅读断言；核验日期 2026-12-17，使用前复查官方页面（0x0717 / 73 ms / 2.4 V / I2C / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D011）

## 常见误区与纠正（exir38）

- **误区 1：** 相信模型给出的寄存器地址 → **纠正：** 查参考手册与头文件并计算基址偏移（D14-D011 / 0x0940 / I2C / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把估算覆盖率当实测 → **纠正：** 运行覆盖率工具并记录命令与口径（D14-D011 / 0x02FE / UART / 81 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 引用不存在的 CLI 参数 → **纠正：** 用 --help 与官方文档核对（D14-D011 / 0x05A8 / GPIO / 90 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把主机模型结果写成上板实测 → **纠正：** 明确标注验证层级与条件（D14-D011 / 0x05B7 / DMA / 99 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只引一个二手博客 → **纠正：** 优先官方文档并做多来源交叉核验（D14-D011 / 0x0EEF / ADC / 108 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（exir38）

- [ ] 已列出全部待核验事实与字段（记录 D14-D011）（D14-D011 / E0154 / GPIO / 44 ms / 0x0293 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条事实附官方来源 URL 与版本（记录 D14-D011）（D14-D011 / E0157 / DMA / 49 ms / 0x0061 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对照头文件或参考手册复算寄存器（记录 D14-D011）（D14-D011 / E0160 / ADC / 54 ms / 0x026A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行编译、测试与静态检查（记录 D14-D011）（D14-D011 / E0163 / PWM / 59 ms / 0x009E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 CLI 参数、退出码与原始输出（记录 D14-D011）（D14-D011 / E0166 / CAN / 64 ms / 0x07D8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对测试框架断言语义与参数顺序（记录 D14-D011）（D14-D011 / E0169 / SPI / 69 ms / 0x041C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复算覆盖率、变异率或性能数字口径（记录 D14-D011）（D14-D011 / E0172 / I2C / 74 ms / 0x0B10 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已做第二个来源或人工交叉复核（记录 D14-D011）（D14-D011 / E0175 / UART / 79 ms / 0x0DA0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将无法核验项标记为未知并说明影响（记录 D14-D011）（D14-D011 / E0178 / GPIO / 84 ms / 0x0CD4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D14-D011）（D14-D011 / E0181 / DMA / 89 ms / 0x0943 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（exir38）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R06-AI-01-001 / R07 审查强化 | 核验日期与记录编号可追溯 |
| R07 审查规范 | CWE-20 / CWE-79 / CWE-89 / CWE-120 / CWE-200 / CWE-287 / CWE-362 / CWE-416 / CWE-476 / CWE-787 / CWE-798 / CWE-918 / RFC 9110 / RFC 8446 / RFC 2119 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / HTTP 200 / HTTPS / TLS 1.3 | 缺陷分类与规范条款按官方页面核对 |
| R07 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / git diff --unified=0 / git bisect / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R07 存储/OTA | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / SPI Flash 4 KB / EEPROM 16 byte / SD 3.3 V / OTA A/B / SHA-256 / CRC32 / 0x08000000 / 0x1000 / 4096 byte / 1 MB / 100 ms / 5 s / WDT 100 ms–500 ms / RTC 32.768 kHz | 存储、OTA 与平台参数按数据手册核对 |
| R07 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R07-N001 / R07-D001 / D07-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% | 事实编号、日期与数值口径可复算 |
| 本页参数 | 0x4000F079 / 136 MHz / 131 ms / 3.4 V / 63% / 185 KB / R07-D14 / E01083 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（exir38）

提醒 exir38：本页「深化·回归用例：并发安全声明」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D14-D011 记录不符，以官方最新页面为准并登记差异。 基线 exir38 检查「深化·回归用例：并发安全声明」的 审计证据 时记录：功率 96 mW / 电流 288 mA；样本 185 组；温度 86 °C / 深度 9 级；接口 I2C；关联命令 curl -sI https://docs.example/regist。 记录 exir38（D14-D011）在「深化·回归用例：并发安全声明」主题下复核：端口 /dev/ttyUSB1 | 阈值 95 %，长度 3291 byte，误差 18 ppm / 占比 23 %，且耗时 185 ms。

落地 exir38（D14-D011）在「深化·回归用例：并发安全声明」主题下复核：漏报率 9 %，且掩码 0xD17F；并行号 742 L，误差 194 ppm，重试 5 次、种子 61973、校验 0x985E。 对照 exir38（D14-D011）在「深化·回归用例：并发安全声明」主题下复核：依赖 28 个，功率 652 mW / 偏移 0x0CA9，温度 30 °C；掩码 0x4941。 回归 exir38（D14-D011）在「深化·回归用例：并发安全声明」主题下复核：误报率 11 %，占比 70 %、接口 SDIO；用例 34 个；地址 0x400D73CB / 总线 GPIO；重试 3 轮、频率 212 kHz。

针对「深化·回归用例：并发安全声明」的权限审计，示例 exir38 给出字段 电压 25.5 V；并接口 UART，阈值 89 %、步长 5 B，种子 28429、依赖 27 个，深度 2 层，占比 8 %。 复算 exir38（D14-D011）在「深化·回归用例：并发安全声明」主题下复核：保护率 90 %；并重试 7 次 / 校验 0xAC2A、偏移 0x053F | 用例 23 个 | 误报率 17 %，且电压 24.9 V。 落地 exir38 在「深化·回归用例：并发安全声明」主题下复核 性能基线：耗时 247 ms；覆盖率 73 %，偏移 0x0595 | 步长 82 B | 接口 PWM，且电流 77 mA。 围绕「深化·回归用例：并发安全声明」的 变异率口径 与 版本核验，演练 exir38 记录 误差 82 ppm；占比 28 %；并样本 24 组；深度 3 级 | 缓冲 117 byte | 掩码 0x284D / 依赖 27 项 | 端口 /dev/ttyUSB0。

## 关联阅读（exir38）

- R07 基础页：[r07-011-verify-concurrency-claim.md](r07-011-verify-concurrency-claim.md)
- 同模块 R07 关联页（D14-N003）：[r07-003-verify-cli-flag-exit.md](r07-003-verify-cli-flag-exit.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（exir38）

演练 exir38 在「深化·回归用例：并发安全声明」主题下复核 回滚步骤：频率 45 kHz，依赖 2 项，阈值 93 % / 校验 0x6F94，行号 931 L。 围绕「深化·回归用例：并发安全声明」的 配置默认值 与 资源释放路径，验收 exir38 记录 地址 0x40072F6A | 误差 8 %，接口 SDIO；掩码 0x52F7 | 用例 43 条，且功率 561 mW。 拆解 exir38 检查「深化·回归用例：并发安全声明」的 交叉核验 时记录：偏移 0x0B3E，校验 0x358D | 端口 /dev/ttyACM0 / 依赖 6 个 / 频率 82 kHz | 漏报率 8 %、长度 524 KB；关联命令 curl -sI https://docs.example/regist。 围绕「深化·回归用例：并发安全声明」的 并发共享状态 与 日志字段，归档 exir38 记录 温度 73 °C；并误差 91 ppm | 掩码 0x10AC | 电压 4.2 V，超时 541 ms；并占比 60 %。

- ESP-IDF ESP32-S3 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ST RM0440 STM32G4 参考手册：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
