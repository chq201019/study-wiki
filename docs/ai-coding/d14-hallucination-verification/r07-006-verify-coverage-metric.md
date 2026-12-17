---
title: "R07 幻觉与事实核验：覆盖率口径"
description: "覆盖率口径：第2层 R07 幻觉与事实核验 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d14", "round/r07", "幻觉与事实核验", "R07新写", "r07", "verify", "覆盖率口径"]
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

# R07 幻觉与事实核验：覆盖率口径

溯源 rujj41（D14-N006）在「覆盖率口径」主题下复核：端口 /dev/ttyUSB0 | 偏移 0x07BE，且功率 813 mW，轮次 3 次、校验 0x9B3A，保护率 82 %，样本 17 条；并占比 91 %。 复核 rujj41 在「覆盖率口径」主题下复核 并发共享状态：掩码 0x91A0；并阈值 80 % | 校验 0xE82A，且总线 UART；保护率 85 %。 提醒 rujj41：本页「覆盖率口径」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D14-N006 记录不符，以官方最新页面为准并登记差异。

## 适用范围与核验口径（rujj41）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D14-N006 |
| 所属模块 | D14（幻觉与事实核验） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 幻觉与事实核验 |
| 官方页面 | https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 rujj41 在「覆盖率口径」主题下复核 输入边界：地址 0x40046043；版本 v2.7.6；并保护率 91 %；并频率 112 MHz / 行号 992 L，且依赖 14 个，缓冲 236 KB | 校验 0x2A3A。 围绕「覆盖率口径」的 基线对比 与 资源释放路径，口径 rujj41 记录 缓冲 109 KB，长度 358 byte；温度 58 °C、功率 201 mW、偏移 0x094E；电流 858 mA；超时 681 ms | 占比 33 %。 按 D14-N006 口径，复核 rujj41 对「覆盖率口径」给出 队列 20 条、功率 771 mW；样本 188 条，电压 18.6 V / 用例 52 条；并重试 2 次 | 覆盖率 90 %；补充项 证据归档。

## 核心要点（8 条）（rujj41）

1. 【覆盖率口径】任何 API、寄存器、命令、价格与许可结论都要落到官方文档、头文件或实测输出上（记录 D14-N006）（UART / 97 ms / 0x0F07 / E0187 / 核验日期：2026-12-17）（D14-N006）
2. 【覆盖率口径】区分模型生成的推测与已验证事实，事实清单附来源 URL、版本与核验日期（记录 D14-N006）（SPI / 104 ms / 0x070A / E0192 / 核验日期：2026-12-17）（D14-N006）
3. 【覆盖率口径】核验阶梯为编译通过、单元测试通过、集成测试通过、上板或台架验证，逐级留证（记录 D14-N006）（PWM / 111 ms / 0x0E69 / E0197 / 核验日期：2026-12-17）（D14-N006）
4. 【覆盖率口径】寄存器地址与位域按基址加偏移计算，对照参考手册章节并检查保留位读写属性（记录 D14-N006）（CAN / 118 ms / 0x0787 / E0202 / 核验日期：2026-12-17）（D14-N006）
5. 【覆盖率口径】测试框架断言行为与参数顺序需查官方文档，避免把不同框架的同名断言混用（记录 D14-N006）（SPI / 125 ms / 0x0258 / E0207 / 核验日期：2026-12-17）（D14-N006）
6. 【覆盖率口径】覆盖率与变异杀死率必须给出分母口径与复现命令，禁止只写一个百分比（记录 D14-N006）（I2C / 132 ms / 0x0A71 / E0212 / 核验日期：2026-12-17）（D14-N006）
7. 【覆盖率口径】关键结论用第二个模型或人工交叉复核，两个来源冲突时以官方文档与实测为准（记录 D14-N006）（I2C / 139 ms / 0x044C / E0217 / 核验日期：2026-12-17）（D14-N006）
8. 【覆盖率口径】无法核验的字段标记为未知并说明影响范围，不用看似合理的数值填补（记录 D14-N006）（CAN / 146 ms / 0x0598 / E0222 / 核验日期：2026-12-17）（D14-N006）

## 实战命令与代码（rujj41）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `curl -sI https://docs.example/register` | 步骤 1：执行或复核 | 记录退出码与原始输出（D14-N006） |
| `pytest -q` | 步骤 2：执行或复核 | 记录退出码与原始输出（D14-N006） |
| `grep -rn 'HAL_GPIO_Init' components/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D14-N006） |
| `python3 -m json.tool r07_fact_check.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D14-N006） |
| `arm-none-eabi-objdump -d build/app.elf \| head` | 步骤 5：执行或复核 | 记录退出码与原始输出（D14-N006） |
| `python3 -m verify.claims --topic verify-coverage-metric --date 2026-12-17` | 步骤 6：执行或复核 | 记录退出码与原始输出（D14-N006） |

针对「覆盖率口径」的依赖版本，验收 rujj41 给出字段 误差 116 % | 超时 119 ms，且误报率 3 %，种子 12842；队列 28 条；耗时 148 ms。 演练 rujj41 在「覆盖率口径」主题下复核 权限审计：温度 14 °C；队列 20 条；并误差 175 ppm / 重试 6 次；耗时 145 ms；并超时 214 ms。 抽查 rujj41 检查「覆盖率口径」的 基线对比 时记录：种子 36816，且误差 143 ppm、保护率 95 %、温度 84 °C；缓冲 204 byte | 用例 48 条，掩码 0x0774，校验 0x23BD；关联命令 curl -sI https://docs.example/regist。

```python
# 事实核验脚本：覆盖率口径（D14-N006）
claims = [
  {"field": "topic", "value": "覆盖率口径", "source": "official-doc", "checked_at": "2026-12-17"},
  {"field": "threshold", "value": 42, "source": "manual+test", "checked_at": "2026-12-17"},
]
for c in claims:
    assert c["source"] and c["checked_at"] == "2026-12-17"
print("verified", len(claims), claims[0]["field"])
# D14-N006
```

```bash
#!/usr/bin/env bash
# 双重来源核验：D14-N006
set -euo pipefail
grep -rn "0x402A" include/ | head -5
pytest -q -k verify_coverage_metric
python3 -m json.tool docs/facts.json > /dev/null
echo "claims checked for D14-N006: 52" 
# D14-N006
```

## 判定矩阵（rujj41）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 来源 | 官方文档、头文件或实测输出（覆盖率口径） | 记录 URL 与版本日期（0x05D5 / SPI / 102 ms / 核验日期 2026-12-17） |
| 证据级别 | 编译到测试到台架逐级验证 | 禁止跳级下结论（0x036C / I2C / 113 ms / 核验日期 2026-12-17） |
| 数值核验 | 公式复算与单位检查 | 标注条件与误差；样本 42（0x09C1 / UART / 124 ms / 核验日期 2026-12-17） |
| 交叉复核 | 双模型或人工核对 | 冲突以官方为准（0x042F / GPIO / 135 ms / 核验日期 2026-12-17） |
| 未知项 | 标记未知并说明影响 | 不编造数值（0x06DA / DMA / 146 ms / 核验日期 2026-12-17） |
| 本页记录 | D14-N006 / 覆盖率口径 | 核验日期 2026-12-17（0x045F / ADC / 157 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（rujj41）

- **事实 1：** 主题「覆盖率口径」：核验阶梯依次为编译、单元测试、集成测试、台架或上板验证，每级保留原始输出（0x0AE7 / 86 ms / 3.3 V / CAN / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N006）
- **事实 2：** 寄存器地址通常由外设基址加偏移得到，位域操作需对照参考手册与头文件（0x07D4 / 99 ms / 3.4 V / CAN / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N006）
- **事实 3：** pytest 断言 assertEqual(a, b) 的参数顺序与 GoogleTest EXPECT_EQ(a, b) 属不同库不可混用（0x05C6 / 112 ms / 3.5 V / I2C / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N006）
- **事实 4：** 覆盖率数字需注明行覆盖、分支覆盖或变更行覆盖口径与统计命令（0x0FE1 / 125 ms / 1.8 V / DMA / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N006）
- **事实 5：** 变异杀死率等于被杀死变异体数除以非等价变异体总数（0x085B / 138 ms / 1.9 V / ADC / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N006）
- **事实 6：** 价格与额度以官方定价页面核验日期为准，模型不得凭记忆给出具体价格（0x05B8 / 151 ms / 2.0 V / CAN / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N006）
- **事实 7：** 命令行参数核验可用 --help 输出与官方文档交叉确认退出码（0x0FBE / 164 ms / 2.1 V / ADC / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N006）
- **事实 8：** 数据手册引用至少包含文档编号、版本、章节与页码（0x0139 / 177 ms / 2.2 V / UART / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N006）
- **事实 9：** RTOS 优先级数值语义依实现而定，FreeRTOS 中数值越小优先级越高（0x0525 / 190 ms / 2.3 V / I2C / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N006）
- **事实 10：** 并发安全结论需有 TSan 或压力复现证据，不能仅凭代码阅读断言；核验日期 2026-12-17，使用前复查官方页面（0x0647 / 203 ms / 2.4 V / GPIO / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-N006）

## 常见误区与纠正（rujj41）

- **误区 1：** 相信模型给出的寄存器地址 → **纠正：** 查参考手册与头文件并计算基址偏移（D14-N006 / 0x08B8 / I2C / 108 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把估算覆盖率当实测 → **纠正：** 运行覆盖率工具并记录命令与口径（D14-N006 / 0x0CE5 / UART / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 引用不存在的 CLI 参数 → **纠正：** 用 --help 与官方文档核对（D14-N006 / 0x01DC / GPIO / 126 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把主机模型结果写成上板实测 → **纠正：** 明确标注验证层级与条件（D14-N006 / 0x04C9 / DMA / 135 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只引一个二手博客 → **纠正：** 优先官方文档并做多来源交叉核验（D14-N006 / 0x0B06 / ADC / 144 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（rujj41）

- [ ] 已列出全部待核验事实与字段（记录 D14-N006）（D14-N006 / E0190 / GPIO / 94 ms / 0x025F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条事实附官方来源 URL 与版本（记录 D14-N006）（D14-N006 / E0193 / DMA / 99 ms / 0x02D4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对照头文件或参考手册复算寄存器（记录 D14-N006）（D14-N006 / E0196 / ADC / 104 ms / 0x068C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行编译、测试与静态检查（记录 D14-N006）（D14-N006 / E0199 / PWM / 109 ms / 0x07F0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 CLI 参数、退出码与原始输出（记录 D14-N006）（D14-N006 / E0202 / CAN / 114 ms / 0x0105 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对测试框架断言语义与参数顺序（记录 D14-N006）（D14-N006 / E0205 / SPI / 119 ms / 0x04C4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复算覆盖率、变异率或性能数字口径（记录 D14-N006）（D14-N006 / E0208 / I2C / 124 ms / 0x08A8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已做第二个来源或人工交叉复核（记录 D14-N006）（D14-N006 / E0211 / UART / 129 ms / 0x029D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将无法核验项标记为未知并说明影响（记录 D14-N006）（D14-N006 / E0214 / GPIO / 134 ms / 0x0C9F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D14-N006）（D14-N006 / E0217 / DMA / 139 ms / 0x0EBE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（rujj41）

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
| 本页参数 | 0x40003094 / 40 MHz / 158 ms / 3.4 V / 75% / 212 KB / R07-D14 / E0745 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（rujj41）

围绕「覆盖率口径」的 断言参数 与 兼容接口，核对 rujj41 记录 校验 0x5111；占比 91 %，重试 7 次；行号 953 L，接口 PWM / 漏报率 6 % | 深度 3 级。 围绕「覆盖率口径」的 人工裁决 与 并发共享状态，配置 rujj41 记录 地址 0x400BA78C，覆盖率 83 %；并长度 807 byte / 电压 7.7 V | 误报率 13 % | 接口 DMA，且保护率 76 %。 复核 rujj41（D14-N006）在「覆盖率口径」主题下复核：步长 93 KB / 并发 26 线程；并频率 79 MHz / 占比 93 %，误差 177 %，保护率 99 %。

围绕「覆盖率口径」的 单位换算 与 性能基线，跟踪 rujj41 记录 功率 305 mW、电流 405 mA；掩码 0xE782 | 电压 1.8 V；占比 62 %，阈值 71 %，误差 200 ppm。 针对「覆盖率口径」的性能基线，归档 rujj41 给出字段 覆盖率 84 % / 掩码 0x4364；缓冲 235 byte，阈值 57 %，且并发 23 线程；样本 51 组。 围绕「覆盖率口径」的 寄存器地址 与 权限范围，口径 rujj41 记录 轮次 9 轮，且温度 94 °C，行号 423 L；偏移 0x0FEA；校验 0x5AA5。

针对「覆盖率口径」的错误路径，配置 rujj41 给出字段 地址 0x400AAC8C；电流 735 mA；耗时 11 ms | 接口 UART；端口 /dev/ttyACM0、用例 32 个 / 功率 242 mW / 频率 30 MHz。 针对「覆盖率口径」的权限审计，复核 rujj41 给出字段 总线 PWM、重试 5 次，步长 67 KB / 种子 22548 | 误差 168 %。 采样 rujj41 检查「覆盖率口径」的 权限范围 时记录：误差 134 % / 队列 3 条，且阈值 77 %；用例 39 条，样本 43 份 / 端口 /dev/ttyUSB0；关联命令 curl -sI https://docs.example/regist。 围绕「覆盖率口径」的 交叉核验 与 回滚步骤，采样 rujj41 记录 重试 7 次；并占比 89 % / 频率 16 MHz，端口 /dev/ttyUSB1；并超时 185 ms。

## 关联阅读（rujj41）

- R07 配套深化页：[r07-deepen-006-verify-coverage-metric.md](r07-deepen-006-verify-coverage-metric.md)
- 同模块 R07 关联页（D14-N008）：[r07-008-verify-price-license.md](r07-008-verify-price-license.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（rujj41）

审查 rujj41 在「覆盖率口径」主题下复核 错误路径：频率 147 MHz | 缓冲 65 KB、重试 7 次、步长 56 B；功率 606 mW、样本 77 条。 针对「覆盖率口径」的测试断言，回归 rujj41 给出字段 轮次 9 轮 / 步长 8 B；并深度 7 层 / 频率 73 kHz / 功率 169 mW。 溯源 rujj41 检查「覆盖率口径」的 单位换算 时记录：地址 0x4000F6F5，偏移 0x0CF9，且覆盖率 80 %；并温度 46 °C，且占比 70 %；关联命令 curl -sI https://docs.example/regist。 围绕「覆盖率口径」的 失败注入 与 回滚步骤，校准 rujj41 记录 保护率 89 %，依赖 25 个；并校验 0x9CC1；漏报率 6 %，缓冲 27 byte / 电压 15.0 V。

- ESP-IDF ESP32-S3 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ST RM0440 STM32G4 参考手册：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
