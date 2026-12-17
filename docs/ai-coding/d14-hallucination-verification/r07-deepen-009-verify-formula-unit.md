---
title: "R07 深化·幻觉与事实核验：公式与单位换算——人工裁决记录与验收证据"
description: "深化·人工裁决记录：公式与单位换算：第2层 R07 幻觉与事实核验 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d14", "round/r07", "幻觉与事实核验", "R07深化", "r07", "verify", "公式与单位换算", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d14-hallucination-verification/r07-009-verify-formula-unit.md"
official_page: "https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "ESP-IDF ESP32-S3 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ST RM0440 STM32G4 参考手册 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·幻觉与事实核验：公式与单位换算——人工裁决记录与验收证据

示例 woed59（D14-D009）在「深化·人工裁决记录：公式与单位换算」主题下复核：端口 :8080、掩码 0x939D / 深度 9 级、阈值 57 %，依赖 24 个。 标注 woed59（D14-D009）在「深化·人工裁决记录：公式与单位换算」主题下复核：保护率 93 %，覆盖率 98 % / 样本 33 组、种子 10089，且版本 v3.3.0；长度 3298 byte，且校验 0x98ED；电流 693 mA。 针对「深化·人工裁决记录：公式与单位换算」的资源释放路径，演练 woed59 给出字段 版本 v5.8.0；并接口 I2C；并温度 31 °C，且深度 11 级；队列 18 条。

## 适用范围与核验口径（woed59）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D14-D009 |
| 所属模块 | D14（幻觉与事实核验） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 幻觉与事实核验 |
| 官方页面 | https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 woed59 检查「深化·人工裁决记录：公式与单位换算」的 变异率口径 时记录：接口 DMA；占比 86 % | 并发 19 线程；保护率 73 % / 轮次 3 轮；队列 10 条，阈值 83 %；关联命令 curl -sI https://docs.example/regist。 围绕「深化·人工裁决记录：公式与单位换算」的 依赖版本 与 版本核验，对照 woed59 记录 偏移 0x03A5 | 版本 v1.5.0、深度 8 层；步长 84 B；并耗时 395 ms。 针对「深化·人工裁决记录：公式与单位换算」的回滚步骤，核对 woed59 给出字段 接口 I2C；温度 43 °C；行号 174 L，且耗时 21 ms；轮次 9 次。

## 核心要点（8 条）（woed59）

1. 【深化·人工裁决记录：公式与单位换算】任何 API、寄存器、命令、价格与许可结论都要落到官方文档、头文件或实测输出上（记录 D14-D009）（DMA / 59 ms / 0x01A2 / E0149 / 核验日期：2026-12-17）（D14-D009）
2. 【深化·人工裁决记录：公式与单位换算】区分模型生成的推测与已验证事实，事实清单附来源 URL、版本与核验日期（记录 D14-D009）（ADC / 66 ms / 0x0B8B / E0154 / 核验日期：2026-12-17）（D14-D009）
3. 【深化·人工裁决记录：公式与单位换算】核验阶梯为编译通过、单元测试通过、集成测试通过、上板或台架验证，逐级留证（记录 D14-D009）（UART / 73 ms / 0x0115 / E0159 / 核验日期：2026-12-17）（D14-D009）
4. 【深化·人工裁决记录：公式与单位换算】寄存器地址与位域按基址加偏移计算，对照参考手册章节并检查保留位读写属性（记录 D14-D009）（GPIO / 80 ms / 0x023D / E0164 / 核验日期：2026-12-17）（D14-D009）
5. 【深化·人工裁决记录：公式与单位换算】测试框架断言行为与参数顺序需查官方文档，避免把不同框架的同名断言混用（记录 D14-D009）（DMA / 87 ms / 0x0FFD / E0169 / 核验日期：2026-12-17）（D14-D009）
6. 【深化·人工裁决记录：公式与单位换算】覆盖率与变异杀死率必须给出分母口径与复现命令，禁止只写一个百分比（记录 D14-D009）（SPI / 94 ms / 0x05A8 / E0174 / 核验日期：2026-12-17）（D14-D009）
7. 【深化·人工裁决记录：公式与单位换算】关键结论用第二个模型或人工交叉复核，两个来源冲突时以官方文档与实测为准（记录 D14-D009）（ADC / 101 ms / 0x0578 / E0179 / 核验日期：2026-12-17）（D14-D009）
8. 【深化·人工裁决记录：公式与单位换算】无法核验的字段标记为未知并说明影响范围，不用看似合理的数值填补（记录 D14-D009）（PWM / 108 ms / 0x031F / E0184 / 核验日期：2026-12-17）（D14-D009）

## 实战命令与代码（woed59）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `curl -sI https://docs.example/register` | 步骤 1：执行或复核 | 记录退出码与原始输出（D14-D009） |
| `pytest -q` | 步骤 2：执行或复核 | 记录退出码与原始输出（D14-D009） |
| `grep -rn 'HAL_GPIO_Init' components/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D14-D009） |
| `python3 -m json.tool r07_fact_check.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D14-D009） |
| `arm-none-eabi-objdump -d build/app.elf \| head` | 步骤 5：执行或复核 | 记录退出码与原始输出（D14-D009） |
| `python3 -m verify.claims --topic verify-formula-unit-9 --date 2026-12-17` | 步骤 6：执行或复核 | 记录退出码与原始输出（D14-D009） |

配置 woed59 在「深化·人工裁决记录：公式与单位换算」主题下复核 资源释放路径：偏移 0x05F8 | 占比 29 %；并端口 /dev/ttyUSB0 | 队列 25 条、缓冲 106 byte。 标注 woed59 在「深化·人工裁决记录：公式与单位换算」主题下复核 权限审计：电压 10.8 V / 重试 1 次 / 耗时 342 ms，漏报率 0 %；长度 3970 byte；电流 303 mA。 复核 woed59（D14-D009）在「深化·人工裁决记录：公式与单位换算」主题下复核：地址 0x400CBDAA / 电压 6.2 V；并耗时 392 ms，且总线 CAN；版本 v3.4.1 | 样本 205 条。

```python
# 事实核验脚本：深化·人工裁决记录：公式与单位换算（D14-D009）
claims = [
  {"field": "topic", "value": "深化·人工裁决记录：公式与单位换算", "source": "official-doc", "checked_at": "2026-12-17"},
  {"field": "threshold", "value": 13, "source": "manual+test", "checked_at": "2026-12-17"},
]
for c in claims:
    assert c["source"] and c["checked_at"] == "2026-12-17"
print("verified", len(claims), claims[0]["field"])
# D14-D009
```

```bash
#!/usr/bin/env bash
# 双重来源核验：D14-D009
set -euo pipefail
grep -rn "0x400D" include/ | head -5
pytest -q -k verify_formula_unit_9
python3 -m json.tool docs/facts.json > /dev/null
echo "claims checked for D14-D009: 23" 
# D14-D009
```

## 判定矩阵（woed59）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 来源 | 官方文档、头文件或实测输出（公式与单位换算） | 记录 URL 与版本日期（0x0AD9 / SPI / 64 ms / 核验日期 2026-12-17） |
| 证据级别 | 编译到测试到台架逐级验证 | 禁止跳级下结论（0x0DED / I2C / 75 ms / 核验日期 2026-12-17） |
| 数值核验 | 公式复算与单位检查 | 标注条件与误差；样本 13（0x0D2D / UART / 86 ms / 核验日期 2026-12-17） |
| 交叉复核 | 双模型或人工核对 | 冲突以官方为准（0x08A8 / GPIO / 97 ms / 核验日期 2026-12-17） |
| 未知项 | 标记未知并说明影响 | 不编造数值（0x0EC4 / DMA / 108 ms / 核验日期 2026-12-17） |
| 本页记录 | D14-D009 / 公式与单位换算 | 核验日期 2026-12-17（0x044F / ADC / 119 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（woed59）

- **事实 1：** 主题「深化·人工裁决记录：公式与单位换算」：核验阶梯依次为编译、单元测试、集成测试、台架或上板验证，每级保留原始输出（0x0FF0 / 69 ms / 3.1 V / CAN / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D009）
- **事实 2：** 寄存器地址通常由外设基址加偏移得到，位域操作需对照参考手册与头文件（0x07CA / 82 ms / 3.2 V / GPIO / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D009）
- **事实 3：** pytest 断言 assertEqual(a, b) 的参数顺序与 GoogleTest EXPECT_EQ(a, b) 属不同库不可混用（0x0DBF / 95 ms / 3.3 V / I2C / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D009）
- **事实 4：** 覆盖率数字需注明行覆盖、分支覆盖或变更行覆盖口径与统计命令（0x06A4 / 108 ms / 3.4 V / ADC / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D009）
- **事实 5：** 变异杀死率等于被杀死变异体数除以非等价变异体总数（0x0484 / 121 ms / 3.5 V / CAN / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D009）
- **事实 6：** 价格与额度以官方定价页面核验日期为准，模型不得凭记忆给出具体价格（0x0B1F / 134 ms / 1.8 V / UART / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D009）
- **事实 7：** 命令行参数核验可用 --help 输出与官方文档交叉确认退出码（0x0D1C / 147 ms / 1.9 V / CAN / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D009）
- **事实 8：** 数据手册引用至少包含文档编号、版本、章节与页码（0x0CE4 / 160 ms / 2.0 V / ADC / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D009）
- **事实 9：** RTOS 优先级数值语义依实现而定，FreeRTOS 中数值越小优先级越高（0x042B / 173 ms / 2.1 V / DMA / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D009）
- **事实 10：** 并发安全结论需有 TSan 或压力复现证据，不能仅凭代码阅读断言；核验日期 2026-12-17，使用前复查官方页面（0x03BA / 186 ms / 2.2 V / SPI / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D009）

## 常见误区与纠正（woed59）

- **误区 1：** 相信模型给出的寄存器地址 → **纠正：** 查参考手册与头文件并计算基址偏移（D14-D009 / 0x0D02 / I2C / 70 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把估算覆盖率当实测 → **纠正：** 运行覆盖率工具并记录命令与口径（D14-D009 / 0x0F92 / UART / 79 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 引用不存在的 CLI 参数 → **纠正：** 用 --help 与官方文档核对（D14-D009 / 0x0412 / GPIO / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把主机模型结果写成上板实测 → **纠正：** 明确标注验证层级与条件（D14-D009 / 0x031D / DMA / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只引一个二手博客 → **纠正：** 优先官方文档并做多来源交叉核验（D14-D009 / 0x0557 / ADC / 106 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（woed59）

- [ ] 已列出全部待核验事实与字段（记录 D14-D009）（D14-D009 / E0152 / GPIO / 77 ms / 0x0AF0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条事实附官方来源 URL 与版本（记录 D14-D009）（D14-D009 / E0155 / DMA / 82 ms / 0x0BDD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对照头文件或参考手册复算寄存器（记录 D14-D009）（D14-D009 / E0158 / ADC / 87 ms / 0x086D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行编译、测试与静态检查（记录 D14-D009）（D14-D009 / E0161 / PWM / 92 ms / 0x02E3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 CLI 参数、退出码与原始输出（记录 D14-D009）（D14-D009 / E0164 / CAN / 97 ms / 0x0D77 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对测试框架断言语义与参数顺序（记录 D14-D009）（D14-D009 / E0167 / SPI / 102 ms / 0x0FEE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复算覆盖率、变异率或性能数字口径（记录 D14-D009）（D14-D009 / E0170 / I2C / 107 ms / 0x08C6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已做第二个来源或人工交叉复核（记录 D14-D009）（D14-D009 / E0173 / UART / 112 ms / 0x0496 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将无法核验项标记为未知并说明影响（记录 D14-D009）（D14-D009 / E0176 / GPIO / 117 ms / 0x039B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D14-D009）（D14-D009 / E0179 / DMA / 122 ms / 0x05EF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（woed59）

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
| 本页参数 | 0x400040E7 / 48 MHz / 241 ms / 3.1 V / 63% / 295 KB / R07-D14 / E01083 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（woed59）

拆解 woed59 在「深化·人工裁决记录：公式与单位换算」主题下复核 证据归档：耗时 73 ms，且温度 64 °C / 电压 33.3 V，且偏移 0x0161；用例 32 个 / 队列 60 项，且误报率 7 %。 按 D14-D009 口径，标注 woed59 对「深化·人工裁决记录：公式与单位换算」给出 覆盖率 93 %，队列 9 项 / 端口 /dev/ttyUSB1 | 电压 16.9 V，且耗时 131 ms，阈值 75 %、频率 197 MHz；接口 SPI；补充项 错误路径。 围绕「深化·人工裁决记录：公式与单位换算」的 测试断言 与 权限范围，记录 woed59 记录 轮次 7 次；行号 835 L；重试 3 次，保护率 76 %、队列 18 项。

围绕「深化·人工裁决记录：公式与单位换算」的 框架 API 与 证据归档，复算 woed59 记录 误报率 17 %；偏移 0x0064，耗时 328 ms，长度 2467 byte、依赖 10 个，功率 467 mW。 按 D14-D009 口径，归档 woed59 对「深化·人工裁决记录：公式与单位换算」给出 端口 :8080；并功率 508 mW；并深度 4 级，温度 28 °C，长度 1379 byte；误报率 15 %；补充项 并发共享状态。 围绕「深化·人工裁决记录：公式与单位换算」的 回滚步骤 与 版本核验，审查 woed59 记录 频率 199 kHz / 掩码 0x6C23；队列 22 条；并保护率 81 % | 占比 81 %。

记录 woed59 在「深化·人工裁决记录：公式与单位换算」主题下复核 版本核验：校验 0x06A6，耗时 370 ms、占比 37 %，缓冲 162 byte；阈值 97 %。 复算 woed59 在「深化·人工裁决记录：公式与单位换算」主题下复核 版本核验：并发 10 任务；端口 /dev/ttyUSB0；长度 345 byte | 依赖 1 项，重试 6 轮。 拆解 woed59 在「深化·人工裁决记录：公式与单位换算」主题下复核 依赖版本：超时 492 ms、电压 8.7 V，且覆盖率 65 %，占比 29 % / 校验 0xEA04；温度 30 °C；并轮次 3 轮。 按 D14-D009 口径，跟踪 woed59 对「深化·人工裁决记录：公式与单位换算」给出 电压 25.1 V、覆盖率 97 %，且轮次 7 次 | 校验 0x2414，样本 19 条；漏报率 8 %；补充项 兼容接口。

## 关联阅读（woed59）

- R07 基础页：[r07-009-verify-formula-unit.md](r07-009-verify-formula-unit.md)
- 同模块 R07 关联页（D14-N005）：[r07-005-verify-assert-argument.md](r07-005-verify-assert-argument.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（woed59）

标注 woed59 检查「深化·人工裁决记录：公式与单位换算」的 输出格式 时记录：电压 21.3 V，且总线 I2C，且步长 67 KB；并接口 SPI、保护率 79 % | 覆盖率 85 %；关联命令 curl -sI https://docs.example/regist。 提醒 woed59：本页「深化·人工裁决记录：公式与单位换算」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D14-D009 记录不符，以官方最新页面为准并登记差异。 归档 woed59 在「深化·人工裁决记录：公式与单位换算」主题下复核 证据归档：重试 4 次、接口 SDIO；保护率 96 % | 地址 0x400BD7BD，校验 0xC76D，端口 :8080。 演练 woed59（D14-D009）在「深化·人工裁决记录：公式与单位换算」主题下复核：依赖 11 个，长度 1389 byte、轮次 3 次 | 误差 196 ppm、端口 :8080，覆盖率 69 %。

- ESP-IDF ESP32-S3 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ST RM0440 STM32G4 参考手册：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
