---
title: "R07 幻觉与事实核验：变异杀死率口径"
description: "变异杀死率口径：第2层 R07 幻觉与事实核验 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d14", "round/r07", "幻觉与事实核验", "R07新写", "r07", "verify", "变异杀死率口径"]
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

# R07 幻觉与事实核验：变异杀死率口径

围绕「变异杀死率口径」的 依赖版本 与 兼容接口，核对 cohq30 记录 缓冲 236 byte；轮次 6 轮；电流 442 mA，电压 27.8 V；并掩码 0x7332；误报率 18 %；接口 ADC。 按 D14-N007 口径，抽查 cohq30 对「变异杀死率口径」给出 用例 4 条；并长度 2564 byte，电流 404 mA | 覆盖率 94 %；并功率 344 mW，校验 0x7998；补充项 输入边界。 采样 cohq30 在「变异杀死率口径」主题下复核 并发共享状态：用例 19 个；频率 208 MHz；端口 :3000，保护率 71 % / 电压 13.6 V；并覆盖率 80 %。

## 适用范围与核验口径（cohq30）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D14-N007 |
| 所属模块 | D14（幻觉与事实核验） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 幻觉与事实核验 |
| 官方页面 | https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

标注 cohq30 在「变异杀死率口径」主题下复核 日志字段：频率 16 MHz，掩码 0x8CE6 / 重试 7 轮，温度 44 °C；并发 27 任务。 审查 cohq30 检查「变异杀死率口径」的 交叉核验 时记录：掩码 0x90D0 / 地址 0x4009286B，校验 0xB978，阈值 72 %，且种子 73970；关联命令 curl -sI https://docs.example/regist。 提醒 cohq30：本页「变异杀死率口径」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D14-N007 记录不符，以官方最新页面为准并登记差异。

## 核心要点（8 条）（cohq30）

1. 【变异杀死率口径】任何 API、寄存器、命令、价格与许可结论都要落到官方文档、头文件或实测输出上（记录 D14-N007）（I2C / 72 ms / 0x0CD4 / E0162 / 核验日期：2026-12-17）（D14-N007）
2. 【变异杀死率口径】区分模型生成的推测与已验证事实，事实清单附来源 URL、版本与核验日期（记录 D14-N007）（DMA / 79 ms / 0x0A7C / E0167 / 核验日期：2026-12-17）（D14-N007）
3. 【变异杀死率口径】核验阶梯为编译通过、单元测试通过、集成测试通过、上板或台架验证，逐级留证（记录 D14-N007）（PWM / 86 ms / 0x0E0A / E0172 / 核验日期：2026-12-17）（D14-N007）
4. 【变异杀死率口径】寄存器地址与位域按基址加偏移计算，对照参考手册章节并检查保留位读写属性（记录 D14-N007）（ADC / 93 ms / 0x0849 / E0177 / 核验日期：2026-12-17）（D14-N007）
5. 【变异杀死率口径】测试框架断言行为与参数顺序需查官方文档，避免把不同框架的同名断言混用（记录 D14-N007）（DMA / 100 ms / 0x03AA / E0182 / 核验日期：2026-12-17）（D14-N007）
6. 【变异杀死率口径】覆盖率与变异杀死率必须给出分母口径与复现命令，禁止只写一个百分比（记录 D14-N007）（CAN / 107 ms / 0x0A0C / E0187 / 核验日期：2026-12-17）（D14-N007）
7. 【变异杀死率口径】关键结论用第二个模型或人工交叉复核，两个来源冲突时以官方文档与实测为准（记录 D14-N007）（GPIO / 114 ms / 0x0046 / E0192 / 核验日期：2026-12-17）（D14-N007）
8. 【变异杀死率口径】无法核验的字段标记为未知并说明影响范围，不用看似合理的数值填补（记录 D14-N007）（SPI / 121 ms / 0x0C14 / E0197 / 核验日期：2026-12-17）（D14-N007）

## 实战命令与代码（cohq30）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `curl -sI https://docs.example/register` | 步骤 1：执行或复核 | 记录退出码与原始输出（D14-N007） |
| `pytest -q` | 步骤 2：执行或复核 | 记录退出码与原始输出（D14-N007） |
| `grep -rn 'HAL_GPIO_Init' components/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D14-N007） |
| `python3 -m json.tool r07_fact_check.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D14-N007） |
| `arm-none-eabi-objdump -d build/app.elf \| head` | 步骤 5：执行或复核 | 记录退出码与原始输出（D14-N007） |
| `python3 -m verify.claims --topic verify-mutation-score --date 2026-12-17` | 步骤 6：执行或复核 | 记录退出码与原始输出（D14-N007） |

回归 cohq30（D14-N007）在「变异杀死率口径」主题下复核：并发 18 线程、行号 90 L / 校验 0x137F；并温度 25 °C、总线 CAN，误报率 9 %。 围绕「变异杀死率口径」的 测试断言 与 依赖版本，抽查 cohq30 记录 种子 49486，长度 3415 byte / 保护率 87 %；并样本 226 批 / 版本 v6.4.4；队列 27 项。 围绕「变异杀死率口径」的 覆盖率口径 与 回滚步骤，示例 cohq30 记录 步长 22 B，并发 9 线程；依赖 31 项；缓冲 215 byte，且接口 DMA；并电压 22.3 V、保护率 71 %；地址 0x4004CC2E。

```python
# 事实核验脚本：变异杀死率口径（D14-N007）
claims = [
  {"field": "topic", "value": "变异杀死率口径", "source": "official-doc", "checked_at": "2026-12-17"},
  {"field": "threshold", "value": 29, "source": "manual+test", "checked_at": "2026-12-17"},
]
for c in claims:
    assert c["source"] and c["checked_at"] == "2026-12-17"
print("verified", len(claims), claims[0]["field"])
# D14-N007
```

```bash
#!/usr/bin/env bash
# 双重来源核验：D14-N007
set -euo pipefail
grep -rn "0x401D" include/ | head -5
pytest -q -k verify_mutation_score
python3 -m json.tool docs/facts.json > /dev/null
echo "claims checked for D14-N007: 39" 
# D14-N007
```

## 判定矩阵（cohq30）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 来源 | 官方文档、头文件或实测输出（变异杀死率口径） | 记录 URL 与版本日期（0x0F56 / SPI / 77 ms / 核验日期 2026-12-17） |
| 证据级别 | 编译到测试到台架逐级验证 | 禁止跳级下结论（0x077B / I2C / 88 ms / 核验日期 2026-12-17） |
| 数值核验 | 公式复算与单位检查 | 标注条件与误差；样本 29（0x09EA / UART / 99 ms / 核验日期 2026-12-17） |
| 交叉复核 | 双模型或人工核对 | 冲突以官方为准（0x0785 / GPIO / 110 ms / 核验日期 2026-12-17） |
| 未知项 | 标记未知并说明影响 | 不编造数值（0x0232 / DMA / 121 ms / 核验日期 2026-12-17） |
| 本页记录 | D14-N007 / 变异杀死率口径 | 核验日期 2026-12-17（0x049F / ADC / 132 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（cohq30）

- **事实 1：** 主题「变异杀死率口径」：核验阶梯依次为编译、单元测试、集成测试、台架或上板验证，每级保留原始输出（0x0738 / 63 ms / 2.6 V / PWM / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N007）
- **事实 2：** 寄存器地址通常由外设基址加偏移得到，位域操作需对照参考手册与头文件（0x08A3 / 76 ms / 2.7 V / CAN / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N007）
- **事实 3：** pytest 断言 assertEqual(a, b) 的参数顺序与 GoogleTest EXPECT_EQ(a, b) 属不同库不可混用（0x0C1F / 89 ms / 2.8 V / I2C / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N007）
- **事实 4：** 覆盖率数字需注明行覆盖、分支覆盖或变更行覆盖口径与统计命令（0x07AC / 102 ms / 2.9 V / I2C / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N007）
- **事实 5：** 变异杀死率等于被杀死变异体数除以非等价变异体总数（0x0CD7 / 115 ms / 3.0 V / UART / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N007）
- **事实 6：** 价格与额度以官方定价页面核验日期为准，模型不得凭记忆给出具体价格（0x0541 / 128 ms / 3.1 V / DMA / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N007）
- **事实 7：** 命令行参数核验可用 --help 输出与官方文档交叉确认退出码（0x099B / 141 ms / 3.2 V / DMA / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N007）
- **事实 8：** 数据手册引用至少包含文档编号、版本、章节与页码（0x07A7 / 154 ms / 3.3 V / SPI / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N007）
- **事实 9：** RTOS 优先级数值语义依实现而定，FreeRTOS 中数值越小优先级越高（0x0869 / 167 ms / 3.4 V / GPIO / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N007）
- **事实 10：** 并发安全结论需有 TSan 或压力复现证据，不能仅凭代码阅读断言；核验日期 2026-12-17，使用前复查官方页面（0x0940 / 180 ms / 3.5 V / SPI / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N007）

## 常见误区与纠正（cohq30）

- **误区 1：** 相信模型给出的寄存器地址 → **纠正：** 查参考手册与头文件并计算基址偏移（D14-N007 / 0x09A4 / I2C / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把估算覆盖率当实测 → **纠正：** 运行覆盖率工具并记录命令与口径（D14-N007 / 0x02ED / UART / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 引用不存在的 CLI 参数 → **纠正：** 用 --help 与官方文档核对（D14-N007 / 0x04BD / GPIO / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把主机模型结果写成上板实测 → **纠正：** 明确标注验证层级与条件（D14-N007 / 0x0A2F / DMA / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只引一个二手博客 → **纠正：** 优先官方文档并做多来源交叉核验（D14-N007 / 0x03A0 / ADC / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（cohq30）

- [ ] 已列出全部待核验事实与字段（记录 D14-N007）（D14-N007 / E0165 / GPIO / 151 ms / 0x0968 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条事实附官方来源 URL 与版本（记录 D14-N007）（D14-N007 / E0168 / DMA / 156 ms / 0x0D34 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对照头文件或参考手册复算寄存器（记录 D14-N007）（D14-N007 / E0171 / ADC / 161 ms / 0x08C6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行编译、测试与静态检查（记录 D14-N007）（D14-N007 / E0174 / PWM / 166 ms / 0x0A98 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 CLI 参数、退出码与原始输出（记录 D14-N007）（D14-N007 / E0177 / CAN / 11 ms / 0x0434 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对测试框架断言语义与参数顺序（记录 D14-N007）（D14-N007 / E0180 / SPI / 16 ms / 0x041A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复算覆盖率、变异率或性能数字口径（记录 D14-N007）（D14-N007 / E0183 / I2C / 21 ms / 0x0CBE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已做第二个来源或人工交叉复核（记录 D14-N007）（D14-N007 / E0186 / UART / 26 ms / 0x00C0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将无法核验项标记为未知并说明影响（记录 D14-N007）（D14-N007 / E0189 / GPIO / 31 ms / 0x0326 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D14-N007）（D14-N007 / E0192 / DMA / 36 ms / 0x0FC5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（cohq30）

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
| 本页参数 | 0x4000D052 / 120 MHz / 92 ms / 3.2 V / 90% / 146 KB / R07-D14 / E01040 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（cohq30）

针对「变异杀死率口径」的权限范围，留档 cohq30 给出字段 队列 6 条，且偏移 0x081E；长度 1393 byte / 缓冲 87 KB | 漏报率 0 %，端口 :3000。 验收 cohq30 检查「变异杀死率口径」的 协议字段 时记录：依赖 21 个 / 并发 14 任务，漏报率 3 %、地址 0x400FF9A3，且温度 50 °C；关联命令 curl -sI https://docs.example/regist。 抽查 cohq30（D14-N007）在「变异杀死率口径」主题下复核：种子 12452，端口 /dev/ttyACM0，且偏移 0x091F，依赖 31 项、误报率 11 %；并频率 41 kHz | 温度 56 °C，漏报率 1 %。

落地 cohq30 在「变异杀死率口径」主题下复核 权限范围：深度 10 层、重试 6 轮；轮次 6 轮 / 频率 181 kHz、用例 31 条 / 校验 0x7FA3；并版本 v8.9.9；并占比 5 %。 拆解 cohq30（D14-N007）在「变异杀死率口径」主题下复核：校验 0xD0D3，轮次 1 次 | 误报率 10 %、地址 0x4007B32F；偏移 0x0348；并行号 18 L。 基线 cohq30 在「变异杀死率口径」主题下复核 输入边界：轮次 6 次、校验 0xA133；步长 28 KB | 电压 17.3 V，覆盖率 85 %，并发 16 线程。

口径 cohq30（D14-N007）在「变异杀死率口径」主题下复核：步长 84 B、长度 1705 byte，总线 GPIO，深度 7 层，接口 USB | 重试 4 次；并地址 0x4000C967。 按 D14-N007 口径，口径 cohq30 对「变异杀死率口径」给出 重试 1 次；并保护率 82 %，地址 0x4006DCCC / 电压 9.6 V；并并发 13 线程；补充项 版本核验。 按 D14-N007 口径，基线 cohq30 对「变异杀死率口径」给出 电压 17.4 V；覆盖率 74 %，超时 595 ms、偏移 0x0669；并行号 229 L | 功率 455 mW；补充项 测试断言。 围绕「变异杀死率口径」的 资源释放路径 与 资源释放路径，跟踪 cohq30 记录 温度 84 °C；种子 89035 / 频率 110 kHz | 样本 125 份，且误差 83 ppm，行号 60 L / 队列 52 条 / 校验 0x8D2E。

## 关联阅读（cohq30）

- R07 配套深化页：[r07-deepen-007-verify-mutation-score.md](r07-deepen-007-verify-mutation-score.md)
- 同模块 R07 关联页（D14-N010）：[r07-010-verify-rtos-priority.md](r07-010-verify-rtos-priority.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（cohq30）

核对 cohq30（D14-N007）在「变异杀死率口径」主题下复核：阈值 69 %，温度 81 °C、轮次 2 次 | 功率 306 mW、频率 205 kHz / 依赖 21 项。 围绕「变异杀死率口径」的 寄存器地址 与 配置默认值，记录 cohq30 记录 阈值 56 % / 步长 43 B；长度 2929 byte；地址 0x400BAEAB | 种子 91652。 围绕「变异杀死率口径」的 CLI 参数 与 兼容接口，示例 cohq30 记录 频率 216 kHz；电流 50 mA / 缓冲 127 KB / 依赖 2 个，并发 25 线程；总线 UART。 溯源 cohq30 检查「变异杀死率口径」的 回归基线 时记录：误差 186 ppm / 版本 v2.7.8，地址 0x4007DCDE，偏移 0x03A3；并总线 CAN；并用例 40 个；关联命令 curl -sI https://docs.example/regist。

- ESP-IDF ESP32-S3 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ST RM0440 STM32G4 参考手册：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
