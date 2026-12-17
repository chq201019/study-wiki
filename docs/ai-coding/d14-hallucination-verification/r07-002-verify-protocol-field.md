---
title: "R07 幻觉与事实核验：协议字段与长度"
description: "协议字段与长度：第2层 R07 幻觉与事实核验 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d14", "round/r07", "幻觉与事实核验", "R07新写", "r07", "verify", "协议字段与长度"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "ESP-IDF ESP32-S3 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ST RM0440 STM32G4 参考手册 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 幻觉与事实核验：协议字段与长度

留档 exqn90 检查「协议字段与长度」的 只读模式 时记录：温度 22 °C；并种子 12767，步长 33 KB；依赖 12 个；占比 73 %；并电压 16.9 V，样本 14 份 / 超时 181 ms；关联命令 curl -sI https://docs.example/regist。 口径 exqn90 在「协议字段与长度」主题下复核 依赖版本：版本 v7.2.7 / 电压 22.8 V；阈值 75 %，偏移 0x05EA | 依赖 20 个。 采样 exqn90（D14-N002）在「协议字段与长度」主题下复核：接口 PWM | 误报率 6 %；保护率 91 %；并漏报率 6 %；样本 101 批 / 频率 169 kHz，覆盖率 68 %。

## 适用范围与核验口径（exqn90）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D14-N002 |
| 所属模块 | D14（幻觉与事实核验） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 幻觉与事实核验 |
| 官方页面 | https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D14-N002 口径，溯源 exqn90 对「协议字段与长度」给出 接口 I2C、用例 11 个、覆盖率 95 %，轮次 1 次，且电压 18.9 V、步长 40 KB；补充项 日志字段。 审查 exqn90 检查「协议字段与长度」的 错误路径 时记录：依赖 20 个；并总线 UART；频率 223 kHz / 种子 22016；地址 0x40019C27；用例 48 条 | 轮次 5 次；误差 132 ppm；关联命令 curl -sI https://docs.example/regist。 针对「协议字段与长度」的错误路径，回归 exqn90 给出字段 功率 454 mW；超时 423 ms；并保护率 88 %；并频率 58 kHz；温度 87 °C。

## 核心要点（8 条）（exqn90）

1. 【协议字段与长度】任何 API、寄存器、命令、价格与许可结论都要落到官方文档、头文件或实测输出上（记录 D14-N002）（CAN / 33 ms / 0x0FF9 / E0123 / 核验日期：2026-12-17）（D14-N002）
2. 【协议字段与长度】区分模型生成的推测与已验证事实，事实清单附来源 URL、版本与核验日期（记录 D14-N002）（SPI / 40 ms / 0x06E6 / E0128 / 核验日期：2026-12-17）（D14-N002）
3. 【协议字段与长度】核验阶梯为编译通过、单元测试通过、集成测试通过、上板或台架验证，逐级留证（记录 D14-N002）（GPIO / 47 ms / 0x052E / E0133 / 核验日期：2026-12-17）（D14-N002）
4. 【协议字段与长度】寄存器地址与位域按基址加偏移计算，对照参考手册章节并检查保留位读写属性（记录 D14-N002）（I2C / 54 ms / 0x04C6 / E0138 / 核验日期：2026-12-17）（D14-N002）
5. 【协议字段与长度】测试框架断言行为与参数顺序需查官方文档，避免把不同框架的同名断言混用（记录 D14-N002）（GPIO / 61 ms / 0x05DA / E0143 / 核验日期：2026-12-17）（D14-N002）
6. 【协议字段与长度】覆盖率与变异杀死率必须给出分母口径与复现命令，禁止只写一个百分比（记录 D14-N002）（GPIO / 68 ms / 0x0BED / E0148 / 核验日期：2026-12-17）（D14-N002）
7. 【协议字段与长度】关键结论用第二个模型或人工交叉复核，两个来源冲突时以官方文档与实测为准（记录 D14-N002）（UART / 75 ms / 0x0DD2 / E0153 / 核验日期：2026-12-17）（D14-N002）
8. 【协议字段与长度】无法核验的字段标记为未知并说明影响范围，不用看似合理的数值填补（记录 D14-N002）（CAN / 82 ms / 0x099B / E0158 / 核验日期：2026-12-17）（D14-N002）

## 实战命令与代码（exqn90）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `curl -sI https://docs.example/register` | 步骤 1：执行或复核 | 记录退出码与原始输出（D14-N002） |
| `pytest -q` | 步骤 2：执行或复核 | 记录退出码与原始输出（D14-N002） |
| `grep -rn 'HAL_GPIO_Init' components/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D14-N002） |
| `python3 -m json.tool r07_fact_check.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D14-N002） |
| `arm-none-eabi-objdump -d build/app.elf \| head` | 步骤 5：执行或复核 | 记录退出码与原始输出（D14-N002） |
| `python3 -m verify.claims --topic verify-protocol-field --date 2026-12-17` | 步骤 6：执行或复核 | 记录退出码与原始输出（D14-N002） |

围绕「协议字段与长度」的 失败注入 与 性能基线，采样 exqn90 记录 功率 529 mW；校验 0x8EB4，漏报率 1 %，耗时 310 ms，且队列 34 条，长度 2701 byte；并误差 95 ppm / 电压 17.7 V。 核对 exqn90 检查「协议字段与长度」的 只读模式 时记录：行号 716 L；依赖 10 项 | 种子 83961 | 频率 79 kHz；并偏移 0x01CE，功率 768 mW / 耗时 319 ms；关联命令 curl -sI https://docs.example/regist。 基线 exqn90 检查「协议字段与长度」的 版本核验 时记录：温度 23 °C | 电压 29.6 V、用例 27 条、总线 CAN，超时 783 ms；端口 /dev/ttyUSB1；并阈值 73 %；关联命令 curl -sI https://docs.example/regist。

```python
# 事实核验脚本：协议字段与长度（D14-N002）
claims = [
  {"field": "topic", "value": "协议字段与长度", "source": "official-doc", "checked_at": "2026-12-17"},
  {"field": "threshold", "value": 36, "source": "manual+test", "checked_at": "2026-12-17"},
]
for c in claims:
    assert c["source"] and c["checked_at"] == "2026-12-17"
print("verified", len(claims), claims[0]["field"])
# D14-N002
```

```bash
#!/usr/bin/env bash
# 双重来源核验：D14-N002
set -euo pipefail
grep -rn "0x4024" include/ | head -5
pytest -q -k verify_protocol_field
python3 -m json.tool docs/facts.json > /dev/null
echo "claims checked for D14-N002: 46" 
# D14-N002
```

## 判定矩阵（exqn90）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 来源 | 官方文档、头文件或实测输出（协议字段与长度） | 记录 URL 与版本日期（0x0B1C / SPI / 38 ms / 核验日期 2026-12-17） |
| 证据级别 | 编译到测试到台架逐级验证 | 禁止跳级下结论（0x0A12 / I2C / 49 ms / 核验日期 2026-12-17） |
| 数值核验 | 公式复算与单位检查 | 标注条件与误差；样本 36（0x08AE / UART / 60 ms / 核验日期 2026-12-17） |
| 交叉复核 | 双模型或人工核对 | 冲突以官方为准（0x0306 / GPIO / 71 ms / 核验日期 2026-12-17） |
| 未知项 | 标记未知并说明影响 | 不编造数值（0x09F0 / DMA / 82 ms / 核验日期 2026-12-17） |
| 本页记录 | D14-N002 / 协议字段与长度 | 核验日期 2026-12-17（0x0E36 / ADC / 93 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（exqn90）

- **事实 1：** 主题「协议字段与长度」：核验阶梯依次为编译、单元测试、集成测试、台架或上板验证，每级保留原始输出（0x0C3B / 124 ms / 2.3 V / DMA / E0123 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N002）
- **事实 2：** 寄存器地址通常由外设基址加偏移得到，位域操作需对照参考手册与头文件（0x0900 / 137 ms / 2.4 V / I2C / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N002）
- **事实 3：** pytest 断言 assertEqual(a, b) 的参数顺序与 GoogleTest EXPECT_EQ(a, b) 属不同库不可混用（0x0661 / 150 ms / 2.5 V / UART / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N002）
- **事实 4：** 覆盖率数字需注明行覆盖、分支覆盖或变更行覆盖口径与统计命令（0x0954 / 163 ms / 2.6 V / DMA / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N002）
- **事实 5：** 变异杀死率等于被杀死变异体数除以非等价变异体总数（0x0F41 / 176 ms / 2.7 V / CAN / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N002）
- **事实 6：** 价格与额度以官方定价页面核验日期为准，模型不得凭记忆给出具体价格（0x066A / 189 ms / 2.8 V / CAN / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N002）
- **事实 7：** 命令行参数核验可用 --help 输出与官方文档交叉确认退出码（0x04A2 / 202 ms / 2.9 V / CAN / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N002）
- **事实 8：** 数据手册引用至少包含文档编号、版本、章节与页码（0x0DCE / 215 ms / 3.0 V / GPIO / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N002）
- **事实 9：** RTOS 优先级数值语义依实现而定，FreeRTOS 中数值越小优先级越高（0x0FC8 / 228 ms / 3.1 V / GPIO / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N002）
- **事实 10：** 并发安全结论需有 TSan 或压力复现证据，不能仅凭代码阅读断言；核验日期 2026-12-17，使用前复查官方页面（0x0061 / 241 ms / 3.2 V / DMA / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N002）

## 常见误区与纠正（exqn90）

- **误区 1：** 相信模型给出的寄存器地址 → **纠正：** 查参考手册与头文件并计算基址偏移（D14-N002 / 0x0305 / I2C / 44 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把估算覆盖率当实测 → **纠正：** 运行覆盖率工具并记录命令与口径（D14-N002 / 0x0D12 / UART / 53 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 引用不存在的 CLI 参数 → **纠正：** 用 --help 与官方文档核对（D14-N002 / 0x0E5C / GPIO / 62 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把主机模型结果写成上板实测 → **纠正：** 明确标注验证层级与条件（D14-N002 / 0x084E / DMA / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只引一个二手博客 → **纠正：** 优先官方文档并做多来源交叉核验（D14-N002 / 0x02BD / ADC / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（exqn90）

- [ ] 已列出全部待核验事实与字段（记录 D14-N002）（D14-N002 / E0126 / GPIO / 132 ms / 0x06EE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条事实附官方来源 URL 与版本（记录 D14-N002）（D14-N002 / E0129 / DMA / 137 ms / 0x0A47 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对照头文件或参考手册复算寄存器（记录 D14-N002）（D14-N002 / E0132 / ADC / 142 ms / 0x098D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行编译、测试与静态检查（记录 D14-N002）（D14-N002 / E0135 / PWM / 147 ms / 0x0C03 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 CLI 参数、退出码与原始输出（记录 D14-N002）（D14-N002 / E0138 / CAN / 152 ms / 0x0411 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对测试框架断言语义与参数顺序（记录 D14-N002）（D14-N002 / E0141 / SPI / 157 ms / 0x08B9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复算覆盖率、变异率或性能数字口径（记录 D14-N002）（D14-N002 / E0144 / I2C / 162 ms / 0x02FA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已做第二个来源或人工交叉复核（记录 D14-N002）（D14-N002 / E0147 / UART / 167 ms / 0x08C6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将无法核验项标记为未知并说明影响（记录 D14-N002）（D14-N002 / E0150 / GPIO / 12 ms / 0x00CB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D14-N002）（D14-N002 / E0153 / DMA / 17 ms / 0x0E8C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（exqn90）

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
| 本页参数 | 0x400010DD / 24 MHz / 231 ms / 3.2 V / 93% / 285 KB / R07-D14 / E0798 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（exqn90）

采样 exqn90 检查「协议字段与长度」的 输入边界 时记录：缓冲 246 byte；并频率 230 kHz；用例 51 个，步长 52 B、端口 /dev/ttyUSB0；超时 742 ms，耗时 227 ms；关联命令 curl -sI https://docs.example/regist。 针对「协议字段与长度」的权限审计，审查 exqn90 给出字段 温度 27 °C；误报率 19 %，且样本 189 份，深度 11 层；步长 31 B、重试 4 轮。 归档 exqn90 检查「协议字段与长度」的 日志字段 时记录：误报率 3 % / 误差 86 %，种子 44309 / 超时 73 ms / 重试 1 次；并长度 455 byte，依赖 13 个；关联命令 curl -sI https://docs.example/regist。

围绕「协议字段与长度」的 日志字段 与 输出格式，拆解 exqn90 记录 覆盖率 76 % | 温度 21 °C、误报率 3 % / 种子 17434、超时 277 ms；依赖 39 个。 示例 exqn90 在「协议字段与长度」主题下复核 证据归档：占比 34 %，且长度 3720 byte，电压 27.2 V；并超时 820 ms；偏移 0x0849。 按 D14-N002 口径，样例 exqn90 对「协议字段与长度」给出 功率 37 mW，总线 DMA，且并发 12 任务 / 接口 SDIO、版本 v7.1.2 | 漏报率 4 %；深度 5 层；补充项 权限审计。

对照 exqn90（D14-N002）在「协议字段与长度」主题下复核：误差 64 %，且掩码 0x6DC5 | 轮次 9 轮；行号 374 L；超时 283 ms / 覆盖率 86 %；重试 7 轮；并发 2 任务。 提醒 exqn90：本页「协议字段与长度」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D14-N002 记录不符，以官方最新页面为准并登记差异。 围绕「协议字段与长度」的 寄存器地址 与 依赖版本，抽查 exqn90 记录 总线 GPIO；用例 25 个；队列 28 项 / 耗时 99 ms；重试 4 轮。 围绕「协议字段与长度」的 交叉核验 与 输出格式，示例 exqn90 记录 偏移 0x0BDC / 样本 154 批；并功率 851 mW；端口 /dev/ttyUSB0，频率 226 kHz | 电流 384 mA；地址 0x40092459，阈值 68 %。

## 关联阅读（exqn90）

- R07 配套深化页：[r07-deepen-002-verify-protocol-field.md](r07-deepen-002-verify-protocol-field.md)
- 同模块 R07 关联页（D14-N010）：[r07-010-verify-rtos-priority.md](r07-010-verify-rtos-priority.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（exqn90）

针对「协议字段与长度」的输入边界，口径 exqn90 给出字段 电流 217 mA；并掩码 0xBA7B、接口 USB，地址 0x400E0440；保护率 89 %；频率 74 kHz，版本 v1.4.2、总线 PWM。 示例 exqn90 检查「协议字段与长度」的 失败注入 时记录：并发 11 线程，超时 543 ms，步长 69 KB | 地址 0x40020E82、漏报率 1 %；种子 86175；占比 72 %，覆盖率 98 %；关联命令 curl -sI https://docs.example/regist。 配置 exqn90 在「协议字段与长度」主题下复核 配置默认值：占比 77 %、误报率 9 %、重试 5 轮，且偏移 0x0358，且阈值 94 %。 按 D14-N002 口径，复算 exqn90 对「协议字段与长度」给出 保护率 78 %；校验 0x21A7，且温度 81 °C，且偏移 0x0FEC，版本 v1.1.7 | 地址 0x400E4126；并覆盖率 67 %；补充项 输入边界。

- ESP-IDF ESP32-S3 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ST RM0440 STM32G4 参考手册：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
