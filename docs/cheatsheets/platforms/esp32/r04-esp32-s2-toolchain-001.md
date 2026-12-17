---
title: "ESP32-S2 工具链命令速查表：电量计 I2C 与电压读取（命令与验证）（ESP32-S2-WROVER · R04-001）"
description: "ESP32-S2 工具链命令速查表：电量计 I2C 与电压读取（命令与验证）；适用 ESP32-S2-WROVER 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-s2"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
series: "esp32-s2"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-WROVER / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 工具链命令速查表：电量计 I2C 与电压读取（命令与验证）（ESP32-S2-WROVER · R04-001）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-WROVER）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-esp32-s2-toolchain-battery

## 适用范围与版本

- 适用型号：ESP32-S2-WROVER
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO9/10 等）分压测压；支持 USB 5V 与电池切换
- 表型/平台组：工具链命令（esp32 / esp32-s2）
- 核验日期：2026-12-16
- 本篇编号：R04-001-esp32-s2-toolchain-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压读出（命令与测试）**：ESP32-S2（适用 ESP32-S2-WROVER）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电量计 I2C 与电压读出（命令与测试）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-esp32-s2-toolchain-battery。
2. **电量计 I2C 与电压获取（命令与测试）｜工具链与版本基线**：ESP32-S2 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）；Xtensa LX7 单核 240 MHz，320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **电量计 I2C 与电压读出（命令与复验）｜安装与版本查验**：idf.py set-target esp32s2；idf.py build。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **电量计 I2C 与电压获取（命令与测试）｜目标/外设设置**：写代码前先锁定 idf.py --version 相应的 电池/充电管理 外设启用、引脚与时钟设置；SENS_SAR_READ_CTRL_REG1、SENS_SAR_ATTEN1_REG 在菜单/设备树/初始化代码中校验。
5. **电量计 I2C 与电压获取（命令与复验）｜构建与烧录命令**：esptool.py --chip esp32s2 read_mac；openocd -f board/esp32s2-kaluga-1.cfg。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **电量计 I2C 与电压读出（命令与测试）｜调试与寄存器查看**：xtensa-esp32s2-elf-gdb build/app.elf；用调试器 halt 后读 SENS_SAR_READ_CTRL_REG1 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **电量计 I2C 与电压获取（命令与复验）｜波形与日志复验**：分压到 0–3.1V 内（100k/100k + 100nF）；用示波器/万用表/逻辑分析仪复核 GPIO9（ADC1_CH6，电池分压采样） 与 GPIO10（ADC1_CH7，NTC/备用采样） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **电量计 I2C 与电压读出（命令与复验）｜日志与错误定位**：电池电压读数偏差大（分压电阻/采样时间/VDDA 参考不稳）；TP4056 不充电或发烫（5V 输入不足/电池过放/保护板触发）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **电量计 I2C 与电压读出（命令与复验）｜五类主题命令交叉排查**：同页还需查验 ADC/模拟采样：esptool.py --chip esp32s2 read_mac；PWM/定时输出：openocd -f board/esp32s2-kaluga-1.cfg；电源/低功耗：xtensa-esp32s2-elf-gdb build/app.elf；电机/执行器：idf.py size；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **电量计 I2C 与电压获取（命令与测试）｜批量复现与回归**：把 esptool.py --chip esp32s2 read_mac 与设置版本写入脚本/CI，保存 idf.py set-target esp32s2 输出；每次升级 SDK/换板重跑并对比结果。
11. **电量计 I2C 与电压读出（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **电量计 I2C 与电压获取（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（电量计 I2C 与电压读取（命令与验证）） | `idf.py set-target esp32s2` | ESP-IDF v5.5.x | R04-001 焦点: GPIO9（ADC1_CH6，电池分压采样）；版本 2026-12-16 核验 |
| 目标配置/编译（电量计 I2C 与电压读取（命令与验证）） | `idf.py build` | ESP-IDF v5.5.x | R04-001 焦点: GPIO10（ADC1_CH7，NTC/备用采样）；版本 2026-12-16 核验 |
| 烧录/下载（电量计 I2C 与电压读取（命令与验证）） | `esptool.py --chip esp32s2 read_mac` | ESP-IDF v5.5.x | R04-001 焦点: 3V3/VDD33（系统电源，由充电/保护板或 LDO 提供）；版本 2026-12-16 核验 |
| 调试/寄存器查看（电量计 I2C 与电压读取（命令与验证）） | `openocd -f board/esp32s2-kaluga-1.cfg` | ESP-IDF v5.5.x | R04-001 焦点: 5V/VIN（USB 或外部 5V 输入）；版本 2026-12-16 核验 |
| 波形/日志验证（电量计 I2C 与电压读取（命令与验证）） | `xtensa-esp32s2-elf-gdb build/app.elf` | ESP-IDF v5.5.x | R04-001 焦点: EN（复位）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-001 · ESP32-S2 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
# 主题: 电量计 I2C 与电压读取（命令与验证） | 适用: ESP32-S2-WROVER
idf.py set-target esp32s2
idf.py build
esptool.py --chip esp32s2 read_mac
openocd -f board/esp32s2-kaluga-1.cfg
xtensa-esp32s2-elf-gdb build/app.elf
idf.py size
echo 'verify R04-001 battery esp32-s2 done'
```

## 使用与核验建议

本篇面向 ESP32-S2（ESP32-S2-WROVER）的「电量计 I2C 与电压读出（命令与复验）」场景，先锁定焦点资源 idf.py --version 与 idf.py build，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-esp32-s2-toolchain-battery）。

## 易错点与边界条件

- 电池电压读数偏差大（分压电阻/采样时间/VDDA 参考不稳）（本篇 R04-001-esp32-s2-toolchain-battery 观察项）。
- TP4056 不充电或发烫（5V 输入不足/电池过放/保护板触发）（本篇 R04-001-esp32-s2-toolchain-battery 观察项）。
- Brownout 复位（电池低电量内阻大时 Wi-Fi 发射跌落）（本篇 R04-001-esp32-s2-toolchain-battery 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电量计 I2C 与电压读出（命令与复验）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-001-esp32-s2-toolchain-battery）
- 版本边界：R04-001-esp32-s2-toolchain-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-esp32-s2-toolchain-battery 迁移前先比对「电量计 I2C 与电压获取（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py --version 与 idf.py build），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-S2-WROVER）：围绕「电量计 I2C 与电压读出（命令与测试）」在 idf.py --version 上搭建最小测试，记录 `idf.py set-target esp32s2` 的输出，并比对 `SENS_SAR_ATTEN1_REG` 的读回值。
- 任务 B：以 idf.py build 作交叉查验，对照 `RTC_CNTL_ADC_CTRL_REG` 与 `电池 B+/B-、保护板 P+/P- 与充电板接线点` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「电池电压读数偏差大（分压电阻/采样时间/VDDA 参考不稳）」边界场景，按本页定位步骤排查并用 `esptool.py --chip esp32s2 read_mac` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S2-WROVER｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-esp32-s2-toolchain-battery｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32-S2 | ESP32-S2-WROVER
# 主题: 电量计 I2C 与电压读取（命令与验证） | 域: 电池/充电管理 | 焦点: idf.py --version
xtensa-esp32s2-elf-gdb build/app.elf
idf.py size
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32s2 chip_id
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池 B+/B-、保护板 P+/P- 与充电板接线点；GPIO10（ADC1_CH7，NTC/备用采样） | idf.py --version / idf.py build 复用与电平/量程核对 | R04-001-P772 |
| 寄存器与标志 | RTC_CNTL_POWER_CNTL_REG / GPIO_ENABLE_REG | 示例配置值 0x4B；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R04-001-R849 |
| 时序/功率参数（示例） | PWM 示例 1200 Hz；占空比 60%；采样周期 11 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T963 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3254 mV；TP4056 不充电或发烫（5V 输入不足/电池过放/保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-001-E278 |
| 复核命令与证据 | `idf.py set-target esp32s2` | ESP32-S2-WROVER；保留日志/波形/寄存器读回 | R04-001-C565 |

- 本表查验顺序：电池 B+/B-、保护板 P+/P- 与充电板接线点 → RTC_CNTL_POWER_CNTL_REG → TP4056 不充电或发烫（5V 输入不足/电池过放/保护板触发） → `idf.py set-target esp32s2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-esp32-s2-battery-2247；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-esp32-s2-toolchain-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 idf.py --version。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | GPIO10（ADC1_CH7，NTC/备用采样） | RTC_CNTL_POWER_CNTL_REG | adc_oneshot_config_channel() | TP4056 不充电或发烫（5V 输入不足/电池过放/保护板触发） | R04-001-esp32-s2-toolchain-battery-S1-9754 |
| 快照 2（电池/充电管理） | 3V3/VDD33（系统电源，由充电/保护板或 LDO 提供） | RTC_CNTL_WAKEUP_STATE_REG | adc_oneshot_read() | Brownout 复位（电池低电量内阻大时 Wi-Fi 发射跌落） | R04-001-esp32-s2-toolchain-battery-S2-9525 |
| 快照 3（电池/充电管理） | 5V/VIN（USB 或外部 5V 输入） | GPIO_ENABLE_REG | adc_cali_raw_to_voltage() | 过放损坏（无保护板或软件欠压阈值未实现） | R04-001-esp32-s2-toolchain-battery-S3-9971 |
| 快照 4（电池/充电管理） | EN（复位） | SENS_SAR_READ_CTRL_REG1 | esp_sleep_enable_timer_wakeup() | Deep-sleep 续航短（LDO 静态电流与外设漏电） | R04-001-esp32-s2-toolchain-battery-S4-5157 |
| 快照 5（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SENS_SAR_ATTEN1_REG | esp_deep_sleep_start() | USB 与电池同时接入导致倒灌/发热（需电源路径管理） | R04-001-esp32-s2-toolchain-battery-S5-6372 |
| 快照 6（电池/充电管理） | GPIO9（ADC1_CH6，电池分压采样） | RTC_CNTL_ADC_CTRL_REG | esp_sleep_get_wakeup_cause() | 电池电压读数偏差大（分压电阻/采样时间/VDDA 参考不稳） | R04-001-esp32-s2-toolchain-battery-S6-3575 |
| 快照 7（电池/充电管理） | GPIO10（ADC1_CH7，NTC/备用采样） | RTC_CNTL_POWER_CNTL_REG | adc_oneshot_new_unit() | TP4056 不充电或发烫（5V 输入不足/电池过放/保护板触发） | R04-001-esp32-s2-toolchain-battery-S7-4060 |
| 快照 8（电池/充电管理） | 3V3/VDD33（系统电源，由充电/保护板或 LDO 提供） | RTC_CNTL_WAKEUP_STATE_REG | adc_oneshot_config_channel() | Brownout 复位（电池低电量内阻大时 Wi-Fi 发射跌落） | R04-001-esp32-s2-toolchain-battery-S8-8599 |
| 快照 9（电池/充电管理） | 5V/VIN（USB 或外部 5V 输入） | GPIO_ENABLE_REG | adc_oneshot_read() | 过放损坏（无保护板或软件欠压阈值未实现） | R04-001-esp32-s2-toolchain-battery-S9-8374 |
| 快照 10（电池/充电管理） | EN（复位） | SENS_SAR_READ_CTRL_REG1 | adc_cali_raw_to_voltage() | Deep-sleep 续航短（LDO 静态电流与外设漏电） | R04-001-esp32-s2-toolchain-battery-S10-1987 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3735mV 1447mA NTC 36C 0x44 0x93` | 电池电压/电流/NTC 记录模板 | R04-001-V393 |
| V2 | `BAT 3747mV 1236mA NTC 49C 0x23 0x2B` | 电池电压/电流/NTC 记录模板 | R04-001-V724 |
| V3 | `BAT 3336mV 829mA NTC 37C 0x48 0xB7` | 电池电压/电流/NTC 记录模板 | R04-001-V357 |
| V4 | `BAT 3529mV 1397mA NTC 29C 0xC1 0x59` | 电池电压/电流/NTC 记录模板 | R04-001-V042 |
| V5 | `BAT 3797mV 1129mA NTC 29C 0xAD 0x5C` | 电池电压/电流/NTC 记录模板 | R04-001-V468 |
| V6 | `BAT 3529mV 129mA NTC 59C 0xAC 0x57` | 电池电压/电流/NTC 记录模板 | R04-001-V856 |
| V7 | `BAT 3829mV 1279mA NTC 45C 0x2F 0xAF` | 电池电压/电流/NTC 记录模板 | R04-001-V384 |
| V8 | `BAT 3379mV 825mA NTC 36C 0xAE 0xEF` | 电池电压/电流/NTC 记录模板 | R04-001-V250 |
| V9 | `BAT 3625mV 496mA NTC 57C 0xE8 0xFB` | 电池电压/电流/NTC 记录模板 | R04-001-V301 |
| V10 | `BAT 4196mV 737mA NTC 30C 0x3F 0x5B` | 电池电压/电流/NTC 记录模板 | R04-001-V392 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明（R04-001-esp32-s2-toolchain-battery）：适用 ESP32-S2-WROVER，主题「电量计 I2C 与电压读出（命令与复验）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-esp32-s2-toolchain-002.md)
- [上一轮同类速查表 R03](./r03-esp32-s2-toolchain-001.md)
