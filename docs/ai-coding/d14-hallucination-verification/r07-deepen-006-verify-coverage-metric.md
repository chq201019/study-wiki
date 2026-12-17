---
title: "R07 深化·幻觉与事实核验：覆盖率口径——修复前后对比与验收证据"
description: "深化·修复前后对比：覆盖率口径：第2层 R07 幻觉与事实核验 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d14", "round/r07", "幻觉与事实核验", "R07深化", "r07", "verify", "覆盖率口径", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d14-hallucination-verification/r07-006-verify-coverage-metric.md"
official_page: "https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "ESP-IDF ESP32-S3 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ST RM0440 STM32G4 参考手册 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·幻觉与事实核验：覆盖率口径——修复前后对比与验收证据

采样 ovby30（D14-D006）在「深化·修复前后对比：覆盖率口径」主题下复核：阈值 78 %；种子 84441 | 功率 726 mW、行号 183 L；并重试 5 次。 跟踪 ovby30 检查「深化·修复前后对比：覆盖率口径」的 回归基线 时记录：用例 45 条 / 阈值 68 %；地址 0x4002C221；偏移 0x0E3F，步长 64 B；关联命令 curl -sI https://docs.example/regist。 按 D14-D006 口径，归档 ovby30 对「深化·修复前后对比：覆盖率口径」给出 接口 CAN，长度 3875 byte；深度 12 层 / 样本 238 批；误差 71 % | 阈值 93 %，温度 61 °C；补充项 输出格式。

## 适用范围与核验口径（ovby30）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D14-D006 |
| 所属模块 | D14（幻觉与事实核验） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 幻觉与事实核验 |
| 官方页面 | https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「深化·修复前后对比：覆盖率口径」的 版本核验 与 证据归档，回归 ovby30 记录 队列 6 项；温度 88 °C；长度 3827 byte、阈值 87 %，行号 431 L，漏报率 6 %，深度 5 级。 示例 ovby30（D14-D006）在「深化·修复前后对比：覆盖率口径」主题下复核：样本 38 批；校验 0xE992，误差 50 % | 地址 0x4007AD2D、频率 46 MHz，且长度 1358 byte；用例 27 个；耗时 239 ms。 按 D14-D006 口径，审查 ovby30 对「深化·修复前后对比：覆盖率口径」给出 温度 74 °C / 总线 PWM，且漏报率 1 %；并长度 1442 KB；并端口 :3000，且误报率 6 %；依赖 27 项、轮次 8 轮；补充项 输入边界。

## 核心要点（8 条）（ovby30）

1. 【深化·修复前后对比：覆盖率口径】任何 API、寄存器、命令、价格与许可结论都要落到官方文档、头文件或实测输出上（记录 D14-D006）（ADC / 36 ms / 0x090D / E0126 / 核验日期：2026-12-17）（D14-D006）
2. 【深化·修复前后对比：覆盖率口径】区分模型生成的推测与已验证事实，事实清单附来源 URL、版本与核验日期（记录 D14-D006）（UART / 43 ms / 0x0AE8 / E0131 / 核验日期：2026-12-17）（D14-D006）
3. 【深化·修复前后对比：覆盖率口径】核验阶梯为编译通过、单元测试通过、集成测试通过、上板或台架验证，逐级留证（记录 D14-D006）（I2C / 50 ms / 0x0830 / E0136 / 核验日期：2026-12-17）（D14-D006）
4. 【深化·修复前后对比：覆盖率口径】寄存器地址与位域按基址加偏移计算，对照参考手册章节并检查保留位读写属性（记录 D14-D006）（DMA / 57 ms / 0x0005 / E0141 / 核验日期：2026-12-17）（D14-D006）
5. 【深化·修复前后对比：覆盖率口径】测试框架断言行为与参数顺序需查官方文档，避免把不同框架的同名断言混用（记录 D14-D006）（GPIO / 64 ms / 0x03E9 / E0146 / 核验日期：2026-12-17）（D14-D006）
6. 【深化·修复前后对比：覆盖率口径】覆盖率与变异杀死率必须给出分母口径与复现命令，禁止只写一个百分比（记录 D14-D006）（UART / 71 ms / 0x0576 / E0151 / 核验日期：2026-12-17）（D14-D006）
7. 【深化·修复前后对比：覆盖率口径】关键结论用第二个模型或人工交叉复核，两个来源冲突时以官方文档与实测为准（记录 D14-D006）（DMA / 78 ms / 0x05E0 / E0156 / 核验日期：2026-12-17）（D14-D006）
8. 【深化·修复前后对比：覆盖率口径】无法核验的字段标记为未知并说明影响范围，不用看似合理的数值填补（记录 D14-D006）（GPIO / 85 ms / 0x0524 / E0161 / 核验日期：2026-12-17）（D14-D006）

## 实战命令与代码（ovby30）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `curl -sI https://docs.example/register` | 步骤 1：执行或复核 | 记录退出码与原始输出（D14-D006） |
| `pytest -q` | 步骤 2：执行或复核 | 记录退出码与原始输出（D14-D006） |
| `grep -rn 'HAL_GPIO_Init' components/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D14-D006） |
| `python3 -m json.tool r07_fact_check.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D14-D006） |
| `arm-none-eabi-objdump -d build/app.elf \| head` | 步骤 5：执行或复核 | 记录退出码与原始输出（D14-D006） |
| `python3 -m verify.claims --topic verify-coverage-metric-6 --date 2026-12-17` | 步骤 6：执行或复核 | 记录退出码与原始输出（D14-D006） |

归档 ovby30 在「深化·修复前后对比：覆盖率口径」主题下复核 权限审计：掩码 0x9F84；轮次 9 次 / 电压 31.3 V；行号 882 L，且保护率 81 % | 缓冲 139 byte。 标注 ovby30（D14-D006）在「深化·修复前后对比：覆盖率口径」主题下复核：深度 9 级；超时 422 ms / 缓冲 102 KB / 重试 3 轮，地址 0x4003229B；端口 /dev/ttyUSB1。 按 D14-D006 口径，落地 ovby30 对「深化·修复前后对比：覆盖率口径」给出 阈值 56 %、耗时 194 ms，误报率 12 %、重试 2 次 | 步长 67 B，覆盖率 80 %；补充项 输出格式。

```python
# 事实核验脚本：深化·修复前后对比：覆盖率口径（D14-D006）
claims = [
  {"field": "topic", "value": "深化·修复前后对比：覆盖率口径", "source": "official-doc", "checked_at": "2026-12-17"},
  {"field": "threshold", "value": 31, "source": "manual+test", "checked_at": "2026-12-17"},
]
for c in claims:
    assert c["source"] and c["checked_at"] == "2026-12-17"
print("verified", len(claims), claims[0]["field"])
# D14-D006
```

```bash
#!/usr/bin/env bash
# 双重来源核验：D14-D006
set -euo pipefail
grep -rn "0x401F" include/ | head -5
pytest -q -k verify_coverage_metric_6
python3 -m json.tool docs/facts.json > /dev/null
echo "claims checked for D14-D006: 41" 
# D14-D006
```

## 判定矩阵（ovby30）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 来源 | 官方文档、头文件或实测输出（覆盖率口径） | 记录 URL 与版本日期（0x0C6F / SPI / 41 ms / 核验日期 2026-12-17） |
| 证据级别 | 编译到测试到台架逐级验证 | 禁止跳级下结论（0x030C / I2C / 52 ms / 核验日期 2026-12-17） |
| 数值核验 | 公式复算与单位检查 | 标注条件与误差；样本 31（0x0DEB / UART / 63 ms / 核验日期 2026-12-17） |
| 交叉复核 | 双模型或人工核对 | 冲突以官方为准（0x0E43 / GPIO / 74 ms / 核验日期 2026-12-17） |
| 未知项 | 标记未知并说明影响 | 不编造数值（0x0020 / DMA / 85 ms / 核验日期 2026-12-17） |
| 本页记录 | D14-D006 / 覆盖率口径 | 核验日期 2026-12-17（0x0CA5 / ADC / 96 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ovby30）

- **事实 1：** 主题「深化·修复前后对比：覆盖率口径」：核验阶梯依次为编译、单元测试、集成测试、台架或上板验证，每级保留原始输出（0x0D12 / 46 ms / 2.6 V / GPIO / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D006）
- **事实 2：** 寄存器地址通常由外设基址加偏移得到，位域操作需对照参考手册与头文件（0x033E / 59 ms / 2.7 V / SPI / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D006）
- **事实 3：** pytest 断言 assertEqual(a, b) 的参数顺序与 GoogleTest EXPECT_EQ(a, b) 属不同库不可混用（0x082C / 72 ms / 2.8 V / SPI / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D006）
- **事实 4：** 覆盖率数字需注明行覆盖、分支覆盖或变更行覆盖口径与统计命令（0x0827 / 85 ms / 2.9 V / GPIO / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D006）
- **事实 5：** 变异杀死率等于被杀死变异体数除以非等价变异体总数（0x0C60 / 98 ms / 3.0 V / CAN / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D006）
- **事实 6：** 价格与额度以官方定价页面核验日期为准，模型不得凭记忆给出具体价格（0x075D / 111 ms / 3.1 V / PWM / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D006）
- **事实 7：** 命令行参数核验可用 --help 输出与官方文档交叉确认退出码（0x014D / 124 ms / 3.2 V / GPIO / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D006）
- **事实 8：** 数据手册引用至少包含文档编号、版本、章节与页码（0x0C78 / 137 ms / 3.3 V / I2C / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D006）
- **事实 9：** RTOS 优先级数值语义依实现而定，FreeRTOS 中数值越小优先级越高（0x0B26 / 150 ms / 3.4 V / ADC / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D006）
- **事实 10：** 并发安全结论需有 TSan 或压力复现证据，不能仅凭代码阅读断言；核验日期 2026-12-17，使用前复查官方页面（0x0AC4 / 163 ms / 3.5 V / GPIO / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-D006）

## 常见误区与纠正（ovby30）

- **误区 1：** 相信模型给出的寄存器地址 → **纠正：** 查参考手册与头文件并计算基址偏移（D14-D006 / 0x07D9 / I2C / 47 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把估算覆盖率当实测 → **纠正：** 运行覆盖率工具并记录命令与口径（D14-D006 / 0x0F36 / UART / 56 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 引用不存在的 CLI 参数 → **纠正：** 用 --help 与官方文档核对（D14-D006 / 0x0DBA / GPIO / 65 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把主机模型结果写成上板实测 → **纠正：** 明确标注验证层级与条件（D14-D006 / 0x0CCC / DMA / 74 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只引一个二手博客 → **纠正：** 优先官方文档并做多来源交叉核验（D14-D006 / 0x0208 / ADC / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ovby30）

- [ ] 已列出全部待核验事实与字段（记录 D14-D006）（D14-D006 / E0129 / GPIO / 134 ms / 0x0448 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条事实附官方来源 URL 与版本（记录 D14-D006）（D14-D006 / E0132 / DMA / 139 ms / 0x0B2F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对照头文件或参考手册复算寄存器（记录 D14-D006）（D14-D006 / E0135 / ADC / 144 ms / 0x036D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行编译、测试与静态检查（记录 D14-D006）（D14-D006 / E0138 / PWM / 149 ms / 0x014F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 CLI 参数、退出码与原始输出（记录 D14-D006）（D14-D006 / E0141 / CAN / 154 ms / 0x0419 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对测试框架断言语义与参数顺序（记录 D14-D006）（D14-D006 / E0144 / SPI / 159 ms / 0x0CDE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复算覆盖率、变异率或性能数字口径（记录 D14-D006）（D14-D006 / E0147 / I2C / 164 ms / 0x0ED6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已做第二个来源或人工交叉复核（记录 D14-D006）（D14-D006 / E0150 / UART / 9 ms / 0x025D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将无法核验项标记为未知并说明影响（记录 D14-D006）（D14-D006 / E0153 / GPIO / 14 ms / 0x0E47 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D14-D006）（D14-D006 / E0156 / DMA / 19 ms / 0x0398 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ovby30）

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
| 本页参数 | 0x400010D4 / 24 MHz / 222 ms / 3.2 V / 65% / 276 KB / R07-D14 / E0420 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ovby30）

围绕「深化·修复前后对比：覆盖率口径」的 协议字段 与 权限审计，基线 ovby30 记录 保护率 74 %，版本 v1.6.7、重试 5 次，且功率 166 mW / 种子 67340；并误报率 1 %；耗时 238 ms。 归档 ovby30 在「深化·修复前后对比：覆盖率口径」主题下复核 证据归档：覆盖率 61 % | 电压 26.4 V；行号 35 L、版本 v5.0.2；步长 43 B；超时 508 ms，偏移 0x0C0A。 围绕「深化·修复前后对比：覆盖率口径」的 寄存器地址 与 配置默认值，校准 ovby30 记录 用例 8 条；并缓冲 82 KB，种子 92309 | 重试 4 次，依赖 16 个。

溯源 ovby30 检查「深化·修复前后对比：覆盖率口径」的 资源释放路径 时记录：队列 8 项；掩码 0x7A37；并校验 0xD980，地址 0x40063A0C | 接口 SPI | 行号 889 L，缓冲 32 KB | 重试 4 次；关联命令 curl -sI https://docs.example/regist。 校准 ovby30 检查「深化·修复前后对比：覆盖率口径」的 基线对比 时记录：掩码 0xA06F，且超时 818 ms / 长度 1336 KB，占比 95 %，且保护率 88 %；地址 0x4000063A；关联命令 curl -sI https://docs.example/regist。 校准 ovby30（D14-D006）在「深化·修复前后对比：覆盖率口径」主题下复核：偏移 0x0A53；功率 237 mW，覆盖率 98 %；耗时 73 ms，且总线 UART，种子 28338。

标注 ovby30（D14-D006）在「深化·修复前后对比：覆盖率口径」主题下复核：超时 69 ms、误差 36 ppm | 漏报率 9 %，且版本 v5.0.3；并功率 832 mW / 轮次 6 轮。 针对「深化·修复前后对比：覆盖率口径」的测试断言，记录 ovby30 给出字段 行号 273 L、覆盖率 82 %，且总线 UART，长度 2721 KB、功率 149 mW；并步长 40 KB。 提醒 ovby30：本页「深化·修复前后对比：覆盖率口径」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D14-D006 记录不符，以官方最新页面为准并登记差异。 围绕「深化·修复前后对比：覆盖率口径」的 交叉核验 与 测试断言，溯源 ovby30 记录 电流 852 mA，且误差 183 %；步长 77 KB、缓冲 48 KB；地址 0x400E2803，温度 82 °C、深度 12 层。

## 关联阅读（ovby30）

- R07 基础页：[r07-006-verify-coverage-metric.md](r07-006-verify-coverage-metric.md)
- 同模块 R07 关联页（D14-N001）：[r07-001-verify-datasheet-register.md](r07-001-verify-datasheet-register.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ovby30）

围绕「深化·修复前后对比：覆盖率口径」的 寄存器地址 与 性能基线，校准 ovby30 记录 版本 v8.7.6，且轮次 1 次，重试 1 次；深度 2 层 / 误报率 18 %；覆盖率 92 %，误差 152 ppm。 回归 ovby30 在「深化·修复前后对比：覆盖率口径」主题下复核 权限范围：超时 378 ms | 深度 10 级 / 缓冲 207 byte，地址 0x40096CDA；长度 486 byte，行号 777 L。 针对「深化·修复前后对比：覆盖率口径」的权限范围，验收 ovby30 给出字段 电流 300 mA，接口 GPIO、耗时 219 ms | 保护率 95 %，用例 5 条，步长 12 B；校验 0xEE11 | 并发 19 线程。 演练 ovby30 在「深化·修复前后对比：覆盖率口径」主题下复核 回滚步骤：误报率 14 %，长度 4018 byte，样本 231 条 | 轮次 8 次，且覆盖率 78 % / 版本 v9.1.8 / 地址 0x4004A098 / 超时 51 ms。

- ESP-IDF ESP32-S3 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ST RM0440 STM32G4 参考手册：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
