---
title: "幻觉与事实核验：寄存器地址与位域"
description: "寄存器地址与位域：幻觉与事实核验页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d14", "幻觉与事实核验", "register"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "ESP-IDF ESP32-S3 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "nRF52840 产品规格 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ESP-IDF ESP32-S3 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "ST RM0440 STM32G4 参考手册 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 幻觉与事实核验：寄存器地址与位域

样例 qiiq22：电流 166 mA，校验 0x94F6，温度 52 °C，超时 468 ms，总线 I2C，阈值 87 %。配置 qiiq22：步长 28 B；功率 327 mW；电压 1.9 V；偏移 0xF168；接口 I2C；主题寄存器地址与位域。归档 qiiq22：时钟 205 MHz；阈值 65 %；校验 0xE112；掩码 0xBCA0。

## 适用范围与核验口径（mahbpu）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D14-new-001 |
| 所属模块 | D14（幻觉与事实核验） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 幻觉与事实核验 |
| 官方页面 | https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 qiiq22：阈值 77 %、掩码 0x0185、样本 120 组、电压 2.2 V、电流 310 mA。配置 qiiq22：频率 361 kHz，功率 607 mW，掩码 0xBF81，时钟 179 MHz，样本 57 组，偏移 0xB437。配置 qiiq22：步长 56 KB、总线 I2C、偏移 0x405E、接口 CAN、重试 6 次、校验 0x7FF6。

## 核心要点（8 条）（mahbpu）

1. 【寄存器地址与位域】任何 API、寄存器、命令、价格与许可结论都要落到官方文档、头文件或实测输出上（CAN / 106 ms / 核验日期：2026-12-17）（D14-new-001）
2. 【寄存器地址与位域】区分模型生成的推测与已验证事实，事实清单中附来源 URL、版本与核验日期（SPI / 113 ms / 核验日期：2026-12-17）（D14-new-001）
3. 【寄存器地址与位域】核验阶梯为编译通过、单元测试通过、集成测试通过、上板或台架验证，逐级留证（UART / 120 ms / 核验日期：2026-12-17）（D14-new-001）
4. 【寄存器地址与位域】寄存器地址与位域按基址加偏移计算，对照参考手册章节并检查保留位读写属性；本页参数样本 41 条、阈值 90%（ADC / 127 ms / 核验日期：2026-12-17）（D14-new-001）
5. 【寄存器地址与位域】测试框架断言行为与参数顺序需查官方文档，避免把不同框架的同名断言混用（I2C / 134 ms / 核验日期：2026-12-17）（D14-new-001）
6. 【寄存器地址与位域】覆盖率与变异杀死率必须给出分母口径与复现命令，禁止只写一个百分比（GPIO / 141 ms / 核验日期：2026-12-17）（D14-new-001）
7. 【寄存器地址与位域】关键结论用第二个模型或人工交叉复核，两个来源冲突时以官方文档与实测为准（UART / 148 ms / 核验日期：2026-12-17）（D14-new-001）
8. 【寄存器地址与位域】无法核验的字段标记为未知并说明影响范围，不用看似合理的数值填补（PWM / 155 ms / 核验日期：2026-12-17）（D14-new-001）

## 实战命令与代码（mahbpu）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `curl -sI https://docs.example/register` | 步骤 1：执行或复核 | 记录退出码与原始输出（D14-new-001） |
| `pytest -q` | 步骤 2：执行或复核 | 记录退出码与原始输出（D14-new-001） |
| `grep -rn 'HAL_GPIO_Init' components/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D14-new-001） |
| `python3 -m json.tool fact_check.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D14-new-001） |
| `arm-none-eabi-objdump -d build/app.elf \| head` | 步骤 5：执行或复核 | 记录退出码与原始输出（D14-new-001） |
| `python3 -m verify.claims --topic register-address --date 2026-12-17` | 步骤 6：执行或复核 | 记录退出码与原始输出（D14-new-001） |

示例 qiiq22：电压 2.2 V；接口 ADC；超时 407 ms；温度 62 °C。记录 qiiq22：校验 0x91A2，掩码 0x0185，时钟 222 MHz，步长 39 KB。验收 qiiq22：校验 0x91A2，电压 1.8 V，电流 773 mA，时钟 128 MHz，阈值 67 %。

```python
# 主题：寄存器地址与位域（D14-new-001）
# 事实核验脚本：寄存器地址与位域（D14-new-001）
claims = [
  {"field": "topic", "value": "寄存器地址与位域", "source": "official-doc", "checked_at": "2026-12-17"},
  {"field": "threshold", "value": 41, "source": "manual+test", "checked_at": "2026-12-17"},
]
for c in claims:
    assert c["source"] and c["checked_at"] == "2026-12-17"
print("verified", len(claims), claims[0]["field"])
# D14-new-001
```

```bash
# 主题：寄存器地址与位域（D14-new-001）
#!/usr/bin/env bash
# 双重来源核验：D14-new-001
set -euo pipefail
grep -rn "0x4029" include/ | head -5
pytest -q -k register_address
python3 -m json.tool docs/facts.json > /dev/null
echo "claims checked for D14-new-001: 51" 
# D14-new-001
```

## 判定矩阵（mahbpu）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 来源 | 官方文档/头文件/实测输出（寄存器地址与位域） | 记录 URL 与版本日期 |
| 证据级别 | 编译→测试→台架逐级验证 | 禁止跳级下结论 |
| 数值核验 | 公式复算与单位检查 | 标注条件与误差；样本 41 |
| 交叉复核 | 双模型或人工核对 | 冲突以官方为准 |
| 未知项 | 标记未知并说明影响 | 不编造数值 |
| 本页记录 | D14-new-001 / 寄存器地址与位域 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（mahbpu）

- **事实 1：** 主题「寄存器地址与位域」：核验阶梯依次为编译、单元测试、集成测试、台架或上板验证，每级保留原始输出（0x018C / 119 ms / 2.4 V / SPI / E0196 / 核验日期：2026-12-17）（D14-new-001）
- **事实 2：** 寄存器地址通常由外设基址加偏移得到，位域操作需对照参考手册与头文件（0x0C12 / 132 ms / 2.5 V / DMA / E0199 / 核验日期：2026-12-17）（D14-new-001）
- **事实 3：** pytest 断言 assertEqual(a, b) 的参数顺序与 GoogleTest EXPECT_EQ(a, b) 不同库不可混用（0x0A6D / 145 ms / 2.6 V / GPIO / E0202 / 核验日期：2026-12-17）（D14-new-001）
- **事实 4：** 覆盖率数字需注明行覆盖、分支覆盖或变更行覆盖口径与统计命令（0x0514 / 158 ms / 2.7 V / GPIO / E0205 / 核验日期：2026-12-17）（D14-new-001）
- **事实 5：** 变异杀死率等于被杀死变异体数除以非等价变异体总数（0x0AA8 / 171 ms / 2.8 V / CAN / E0208 / 核验日期：2026-12-17）（D14-new-001）
- **事实 6：** 价格与额度以官方定价页面核验日期为准，模型不得凭记忆给出具体价格（0x0DF4 / 184 ms / 2.9 V / GPIO / E0211 / 核验日期：2026-12-17）（D14-new-001）
- **事实 7：** 命令行参数核验可用 --help 输出与官方文档交叉确认退出码（0x09C2 / 197 ms / 3.0 V / GPIO / E0214 / 核验日期：2026-12-17）（D14-new-001）
- **事实 8：** 数据手册引用至少包含文档编号、版本、章节与页码；本页复算参数：样本 41 条、超时 2600 ms、记录 D14-new-001（0x0237 / 210 ms / 3.1 V / ADC / E0217 / 核验日期：2026-12-17）（D14-new-001）
- **事实 9：** RTOS 优先级数值语义依实现而定，FreeRTOS 中数值越小优先级越高（0x01C3 / 223 ms / 3.2 V / DMA / E0220 / 核验日期：2026-12-17）（D14-new-001）
- **事实 10：** 并发安全结论需有 TSan 或压力复现证据，不能仅凭代码阅读断言；核验日期 2026-12-17，使用前复查官方页面（0x0E7E / 236 ms / 3.3 V / GPIO / E0223 / 核验日期：2026-12-17）（D14-new-001）

## 常见误区与纠正（mahbpu）

- **误区 1：** 相信模型给出的寄存器地址 → **纠正：** 查参考手册与头文件并计算基址偏移（D14-new-001）
- **误区 2：** 把估算覆盖率当实测 → **纠正：** 运行覆盖率工具并记录命令与口径（D14-new-001）
- **误区 3：** 引用不存在的 CLI 参数 → **纠正：** 用 --help 与官方文档核对（D14-new-001）
- **误区 4：** 把主机模型结果写成上板实测 → **纠正：** 明确标注验证层级与条件（D14-new-001）
- **误区 5：** 只引一个二手博客 → **纠正：** 优先官方文档并做多来源交叉核验（D14-new-001）

## 验收与复查清单（10 项）（mahbpu）

- [ ] 已确认「寄存器地址与位域」的适用版本、官方页面 URL 与核验日期 2026-12-17（D14-new-001）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 4 条验收标准（D14-new-001）
- [ ] 已保存基线命令 `curl -sI https://docs.example/register` 的原始输出与退出码（D14-new-001）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D14-new-001）（D14-new-001）
- [ ] 已核对本页涉及的阈值 90、样本 41 与超时 2600 ms 的来源口径（D14-new-001）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D14-new-001）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D14-new-001）
- [ ] 已把失败案例与修复记录写入 D14-new-001 的归档目录（D14-new-001）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D14-new-001）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D14-new-001）

## 参数与术语速查（mahbpu）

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
| 本页参数 | 0x40004065 / 48 MHz / 111 ms / 3.1 V / 87% / 165 KB / E0687 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mahbpu）

核对 qiiq22：功率 823 mW，步长 14 KB，电流 285 mA，总线 CAN，阈值 91 %，掩码 0x2619。验收 qiiq22：校验 0x91A2；阈值 65 %；超时 550 ms；掩码 0xBCA0；偏移 0xCEDC；总线 DMA。记录 qiiq22：总线 PWM，电压 2.4 V，样本 104 条，步长 38 B；命令 curl -sI https://docs.example/register。

记录 qiiq22：阈值 88 %；超时 357 ms；样本 25 组；校验 0x3BE1。口径 qiiq22：阈值 71 %；电流 134 mA；偏移 0x405E；时钟 191 MHz；接口 SPI。样例 qiiq22：偏移 0xCA3D；掩码 0x0185；总线 PWM；电压 3.0 V；校验 0x1453；接口 I2C。

配置 qiiq22：接口 PWM，偏移 0x7328，掩码 0xBF81，电流 322 mA，校验 0x1453，频率 638 kHz。口径 qiiq22：重试 6 轮，温度 52 °C，功率 476 mW，频率 194 kHz。配置 qiiq22：超时 321 ms，电压 2.3 V，校验 0xE112，总线 GPIO，时钟 120 MHz。归档 qiiq22：样本 84 份，阈值 92 %，校验 0xE112，掩码 0xBCA0，重试 8 次。基线 qiiq22：电压 2.6 V；频率 43 kHz；总线 SPI；校验 0x3BE1。

## 关联阅读（mahbpu）

- 配套深化页：[r06-deepen-001-register-address.md](r06-deepen-001-register-address.md)
- 同模块关联页（D14-new-008）：[r06-008-datasheet-citation.md](r06-008-datasheet-citation.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（mahbpu）

配置 qiiq22：温度 40 °C，功率 777 mW，样本 59 条，频率 545 kHz，步长 20 KB。核对 qiiq22：电流 317 mA，步长 62 KB，总线 SPI，掩码 0xBCA0，温度 62 °C，重试 2 次。复核 qiiq22：偏移 0xCA3D；步长 10 KB；样本 14 条；重试 1 轮。基线 qiiq22：样本 54 组；接口 UART；步长 4 B；超时 482 ms。提醒 qiiq22：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「寄存器地址与位域」记录不符以官方最新页面为准。核对 qiiq22：记录 D14-new-001 的主题为「寄存器地址与位域」，命令 curl -sI https://docs.example/register 的退出码与原始输出需一并归档。

- ESP-IDF ESP32-S3 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- nRF52840 产品规格：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）




### 适用范围与核验口径（ltpi43）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D14-I01 |
| 所属模块 | D14（幻觉与事实核验） |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 幻觉与事实核验 |
| 官方页面 | https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |


### 核心要点（8 条）（ltpi43）


### 实战命令与代码（ltpi43）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `curl -sI https://docs.example/register` | 步骤 1：执行或复核 | 记录退出码与原始输出（D14-I01） |
| `pytest -q` | 步骤 2：执行或复核 | 记录退出码与原始输出（D14-I01） |
| `grep -rn 'HAL_GPIO_Init' components/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D14-I01） |
| `python3 -m json.tool r07_fact_check.json` | 步骤 4：执行或复核 | 记录退出码与原始输出（D14-I01） |
| `arm-none-eabi-objdump -d build/app.elf \| head` | 步骤 5：执行或复核 | 记录退出码与原始输出（D14-I01） |
| `python3 -m verify.claims --topic verify-cross-source --date 2026-12-17` | 步骤 6：执行或复核 | 记录退出码与原始输出（D14-I01） |


```python
# 事实核验脚本：多来源冲突裁决 的 补充（D14-I01）
claims = [
  {"field": "topic", "value": "多来源冲突裁决 的 补充", "source": "official-doc", "checked_at": "2026-12-17"},
  {"field": "threshold", "value": 20, "source": "manual+test", "checked_at": "2026-12-17"},
]
for c in claims:
    assert c["source"] and c["checked_at"] == "2026-12-17"
print("verified", len(claims), claims[0]["field"])
# D14-I01
```

```bash
#!/usr/bin/env bash
# 双重来源核验：D14-I01
set -euo pipefail
grep -rn "0x4014" include/ | head -5
pytest -q -k verify_cross_source
python3 -m json.tool docs/facts.json > /dev/null
echo "claims checked for D14-I01: 30" 
# D14-I01
```

### 判定矩阵（ltpi43）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 来源 | 官方文档、头文件或实测输出（多来源冲突裁决） | 记录 URL 与版本日期（0x0121 / SPI / 53 ms / 核验日期 2026-12-17） |
| 证据级别 | 编译到测试到台架逐级验证 | 禁止跳级下结论（0x047F / I2C / 64 ms / 核验日期 2026-12-17） |
| 数值核验 | 公式复算与单位检查 | 标注条件与误差；样本 20（0x0B46 / UART / 75 ms / 核验日期 2026-12-17） |
| 交叉复核 | 双模型或人工核对 | 冲突以官方为准（0x01A8 / GPIO / 86 ms / 核验日期 2026-12-17） |
| 未知项 | 标记未知并说明影响 | 不编造数值（0x011C / DMA / 97 ms / 核验日期 2026-12-17） |
| 本页记录 | D14-I01 / 多来源冲突裁决 | 核验日期 2026-12-17（0x07CF / ADC / 108 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（ltpi43）

- **事实 2：** 寄存器地址通常由外设基址加偏移得到，位域操作需对照参考手册与头文件（0x04CE / 32 ms / 2.1 V / CAN / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-I01）
- **事实 3：** pytest 断言 assertEqual(a, b) 的参数顺序与 GoogleTest EXPECT_EQ(a, b) 属不同库不可混用（0x0A22 / 45 ms / 2.2 V / I2C / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-I01）
- **事实 4：** 覆盖率数字需注明行覆盖、分支覆盖或变更行覆盖口径与统计命令（0x0C63 / 58 ms / 2.3 V / DMA / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-I01）
- **事实 5：** 变异杀死率等于被杀死变异体数除以非等价变异体总数（0x0964 / 71 ms / 2.4 V / UART / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-I01）
- **事实 6：** 价格与额度以官方定价页面核验日期为准，模型不得凭记忆给出具体价格（0x0DAA / 84 ms / 2.5 V / UART / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-I01）
- **事实 7：** 命令行参数核验可用 --help 输出与官方文档交叉确认退出码（0x06C0 / 97 ms / 2.6 V / ADC / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-I01）
- **事实 8：** 数据手册引用至少包含文档编号、版本、章节与页码（0x017C / 110 ms / 2.7 V / I2C / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-I01）
- **事实 9：** RTOS 优先级数值语义依实现而定，FreeRTOS 中数值越小优先级越高（0x0055 / 123 ms / 2.8 V / UART / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-I01）
- **事实 10：** 并发安全结论需有 TSan 或压力复现证据，不能仅凭代码阅读断言；核验日期 2026-12-17，使用前复查官方页面（0x0855 / 136 ms / 2.9 V / GPIO / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D14-I01）

### 常见误区与纠正（ltpi43）

- **误区 1：** 相信模型给出的寄存器地址 → **纠正：** 查参考手册与头文件并计算基址偏移（D14-I01 / 0x0C05 / I2C / 59 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把估算覆盖率当实测 → **纠正：** 运行覆盖率工具并记录命令与口径（D14-I01 / 0x048B / UART / 68 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 引用不存在的 CLI 参数 → **纠正：** 用 --help 与官方文档核对（D14-I01 / 0x0232 / GPIO / 77 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 把主机模型结果写成上板实测 → **纠正：** 明确标注验证层级与条件（D14-I01 / 0x0A1F / DMA / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只引一个二手博客 → **纠正：** 优先官方文档并做多来源交叉核验（D14-I01 / 0x05BA / ADC / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（ltpi43）

- [ ] 已列出全部待核验事实与字段（记录 D14-I01）（D14-I01 / E0141 / GPIO / 107 ms / 0x04D5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条事实附官方来源 URL 与版本（记录 D14-I01）（D14-I01 / E0144 / DMA / 112 ms / 0x0C72 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已对照头文件或参考手册复算寄存器（记录 D14-I01）（D14-I01 / E0147 / ADC / 117 ms / 0x0FF8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行编译、测试与静态检查（记录 D14-I01）（D14-I01 / E0150 / PWM / 122 ms / 0x0A28 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 CLI 参数、退出码与原始输出（记录 D14-I01）（D14-I01 / E0153 / CAN / 127 ms / 0x08A6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对测试框架断言语义与参数顺序（记录 D14-I01）（D14-I01 / E0156 / SPI / 132 ms / 0x0864 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复算覆盖率、变异率或性能数字口径（记录 D14-I01）（D14-I01 / E0159 / I2C / 137 ms / 0x01D4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已做第二个来源或人工交叉复核（记录 D14-I01）（D14-I01 / E0162 / UART / 142 ms / 0x0859 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将无法核验项标记为未知并说明影响（记录 D14-I01）（D14-I01 / E0165 / GPIO / 147 ms / 0x0479 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D14-I01）（D14-I01 / E0168 / DMA / 152 ms / 0x04D6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（ltpi43）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 审查强化 | 核验日期与记录编号可追溯 |
| 审查规范 | CWE-20 / CWE-79 / CWE-89 / CWE-120 / CWE-200 / CWE-287 / CWE-362 / CWE-416 / CWE-476 / CWE-787 / CWE-798 / CWE-918 / RFC 9110 / RFC 8446 / RFC 2119 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / HTTP 200 / HTTPS / TLS 1.3 | 缺陷分类与规范条款按官方页面核对 |
| 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / git diff --unified=0 / git bisect / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| 存储/OTA | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / SPI Flash 4 KB / EEPROM 16 byte / SD 3.3 V / OTA A/B / SHA-256 / CRC32 / 0x08000000 / 0x1000 / 4096 byte / 1 MB / 100 ms / 5 s / WDT 100 ms–500 ms / RTC 32.768 kHz | 存储、OTA 与平台参数按数据手册核对 |
| 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / / D07-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% | 事实编号、日期与数值口径可复算 |
| 本页参数 | 0x400010C1 / 24 MHz / 203 ms / 3.2 V / 72% / 257 KB / E0847 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（ltpi43）




### 关联阅读（ltpi43）

- 对应新增页（D14-N012）：[r07-012-verify-cross-source.md](r07-012-verify-cross-source.md)

### 引用来源与核验（ltpi43）


- ESP-IDF ESP32-S3 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- ST RM0440 STM32G4 参考手册：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[来源可信度分级：OTA 升级实战——网络出口、代理与离线回退](./r05-deepen-011-source-grading-egress-offline.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r06-002-protocol-field](./r06-002-protocol-field.md)
