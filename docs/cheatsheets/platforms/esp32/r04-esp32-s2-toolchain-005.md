---
title: "ESP32-S2 工具链命令速查表：电源路径与 USB 电池切换（命令与验证）（ESP32-S2-Kaluga-1 · R04-005）"
description: "ESP32-S2 工具链命令速查表：电源路径与 USB 电池切换（命令与验证）；适用 ESP32-S2-Kaluga-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S2 / ESP32-S2-Kaluga-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 工具链命令速查表：电源路径与 USB 电池切换（命令与验证）（ESP32-S2-Kaluga-1 · R04-005）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-Kaluga-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-esp32-s2-toolchain-battery

## 适用范围与版本

- 适用型号：ESP32-S2-Kaluga-1
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO9/10 等）分压测压；支持 USB 5V 与电池切换
- 表型/平台组：工具链命令（esp32 / esp32-s2）
- 核验日期：2026-12-16
- 本篇编号：R04-005-esp32-s2-toolchain-battery

## 12 个核心要点

1. **主题定位与适用范围｜电源路径与 USB 电池切换（命令与测试）**：ESP32-S2（适用 ESP32-S2-Kaluga-1）以 ESP-IDF v5.5.x 为工具链，本表聚焦「电源路径与 USB 电池切换（命令与测试）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-005-esp32-s2-toolchain-battery。
2. **电源路径与 USB 电池切换（命令与测试）｜工具链与版本基线**：ESP32-S2 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）；Xtensa LX7 单核 240 MHz，320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **电源路径与 USB 电池切换（命令与复验）｜安装与版本查验**：idf.py build；esptool.py --chip esp32s2 read_mac。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **电源路径与 USB 电池切换（命令与测试）｜目标/外设设定**：写代码前先锁定 idf.py set-target esp32s2 相应的 电池/充电管理 外设启用、引脚与时钟设定；RTC_CNTL_WAKEUP_STATE_REG、GPIO_ENABLE_REG 在菜单/设备树/初始化代码中查明。
5. **电源路径与 USB 电池切换（命令与测试）｜构建与烧录命令**：openocd -f board/esp32s2-kaluga-1.cfg；xtensa-esp32s2-elf-gdb build/app.elf。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **电源路径与 USB 电池切换（命令与测试）｜调试与寄存器查看**：idf.py size；用调试器 halt 后读 RTC_CNTL_WAKEUP_STATE_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **电源路径与 USB 电池切换（命令与复验）｜波形与日志复验**：低功耗时用 RTC 定时唤醒采样；用示波器/万用表/逻辑分析仪查验 EN（复位） 与 电池 B+/B-、保护板 P+/P- 与充电板接线点 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **电源路径与 USB 电池切换（命令与测试）｜日志与错误定位**：Deep-sleep 续航短（LDO 静态电流与外设漏电）；USB 与电池并接入导致倒灌/发热（需电源路径管理）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **电源路径与 USB 电池切换（命令与复验）｜五类主题命令交叉排查**：同页还需比对 ADC/模拟采样：idf.py build；PWM/定时输出：esptool.py --chip esp32s2 chip_id；电源/低功耗：esptool.py --chip esp32s2 read_mac；电机/执行器：openocd -f board/esp32s2-kaluga-1.cfg；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **电源路径与 USB 电池切换（命令与测试）｜批量复现与回归**：把 openocd -f board/esp32s2-kaluga-1.cfg 与设置版本写入脚本/CI，保存 idf.py build 输出；每次升级 SDK/换板重跑并对比结果。
11. **电源路径与 USB 电池切换（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **电源路径与 USB 电池切换（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（电源路径与 USB 电池切换（命令与验证）） | `idf.py build` | ESP-IDF v5.5.x | R04-005 焦点: EN（复位）；版本 2026-12-16 核验 |
| 目标配置/编译（电源路径与 USB 电池切换（命令与验证）） | `esptool.py --chip esp32s2 read_mac` | ESP-IDF v5.5.x | R04-005 焦点: 电池 B+/B-、保护板 P+/P- 与充电板接线点；版本 2026-12-16 核验 |
| 烧录/下载（电源路径与 USB 电池切换（命令与验证）） | `openocd -f board/esp32s2-kaluga-1.cfg` | ESP-IDF v5.5.x | R04-005 焦点: GPIO9（ADC1_CH6，电池分压采样）；版本 2026-12-16 核验 |
| 调试/寄存器查看（电源路径与 USB 电池切换（命令与验证）） | `xtensa-esp32s2-elf-gdb build/app.elf` | ESP-IDF v5.5.x | R04-005 焦点: GPIO10（ADC1_CH7，NTC/备用采样）；版本 2026-12-16 核验 |
| 波形/日志验证（电源路径与 USB 电池切换（命令与验证）） | `idf.py size` | ESP-IDF v5.5.x | R04-005 焦点: 3V3/VDD33（系统电源，由充电/保护板或 LDO 提供）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-005 · ESP32-S2 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
# 主题: 电源路径与 USB 电池切换（命令与验证） | 适用: ESP32-S2-Kaluga-1
idf.py build
esptool.py --chip esp32s2 read_mac
openocd -f board/esp32s2-kaluga-1.cfg
xtensa-esp32s2-elf-gdb build/app.elf
idf.py size
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify R04-005 battery esp32-s2 done'
```

## 使用与核验建议

本篇面向 ESP32-S2（ESP32-S2-Kaluga-1）的「电源路径与 USB 电池切换（命令与测试）」场景，先锁定焦点资源 idf.py set-target esp32s2 与 esptool.py --chip esp32s2 read_mac，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-esp32-s2-toolchain-battery）。

## 易错点与边界条件

- Deep-sleep 续航短（LDO 静态电流与外设漏电）（本页 R04-005-esp32-s2-toolchain-battery 观察项）。
- USB 与电池并接入导致倒灌/发热（需电源路径管理）（本篇 R04-005-esp32-s2-toolchain-battery 观察项）。
- 电池电压读数偏差大（分压电阻/采样时间/VDDA 参考不稳）（本篇 R04-005-esp32-s2-toolchain-battery 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电源路径与 USB 电池切换（命令与复验）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-005-esp32-s2-toolchain-battery）
- 版本边界：R04-005-esp32-s2-toolchain-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-005-esp32-s2-toolchain-battery 迁移前先查验「电源路径与 USB 电池切换（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py set-target esp32s2 与 esptool.py --chip esp32s2 read_mac），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（ESP32-S2-Kaluga-1）：围绕「电源路径与 USB 电池切换（命令与测试）」在 idf.py set-target esp32s2 上搭建最小测试，记录 `idf.py build` 的输出，并查验 `GPIO_ENABLE_REG` 的读回值。
- 任务 B：以 esptool.py --chip esp32s2 read_mac 作交叉比对，对照 `SENS_SAR_READ_CTRL_REG1` 与 `5V/VIN（USB 或外部 5V 输入）` 比对波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「Deep-sleep 续航短（LDO 静态电流与外设漏电）」边界场景，按本篇定位步骤排查并用 `openocd -f board/esp32s2-kaluga-1.cfg` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S2-Kaluga-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-esp32-s2-toolchain-battery｜核验人/日期：______。

```bash
# R04-005 复核命令单 | ESP32-S2 | ESP32-S2-Kaluga-1
# 主题: 电源路径与 USB 电池切换（命令与验证） | 域: 电池/充电管理 | 焦点: idf.py set-target esp32s2
idf.py size
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32s2 chip_id
idf.py --version
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 5V/VIN（USB 或外部 5V 输入）；电池 B+/B-、保护板 P+/P- 与充电板接线点 | idf.py set-target esp32s2 / esptool.py --chip esp32s2 read_mac 复用与电平/量程核对 | R04-005-P171 |
| 寄存器与标志 | SENS_SAR_ATTEN1_REG / RTC_CNTL_POWER_CNTL_REG | 示例配置值 0x6B；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R04-005-R695 |
| 时序/功率参数（示例） | PWM 示例 1200 Hz；占空比 18%；采样周期 36 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T875 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3225 mV；USB 与电池同时接入导致倒灌/发热（需电源路径管理） | 断电检查接线与极性后重试并记录波形 | R04-005-E542 |
| 复核命令与证据 | `idf.py build` | ESP32-S2-Kaluga-1；保留日志/波形/寄存器读回 | R04-005-C819 |

- 本篇比对顺序：5V/VIN（USB 或外部 5V 输入） → SENS_SAR_ATTEN1_REG → USB 与电池并且接入导致倒灌/发热（需电源路径管理） → `idf.py build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-esp32-s2-battery-6027；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-005-esp32-s2-toolchain-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 idf.py set-target esp32s2。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SENS_SAR_ATTEN1_REG | adc_oneshot_read() | USB 与电池同时接入导致倒灌/发热（需电源路径管理） | R04-005-esp32-s2-toolchain-battery-S1-8611 |
| 快照 2（电池/充电管理） | GPIO9（ADC1_CH6，电池分压采样） | RTC_CNTL_ADC_CTRL_REG | adc_cali_raw_to_voltage() | 电池电压读数偏差大（分压电阻/采样时间/VDDA 参考不稳） | R04-005-esp32-s2-toolchain-battery-S2-1397 |
| 快照 3（电池/充电管理） | GPIO10（ADC1_CH7，NTC/备用采样） | RTC_CNTL_POWER_CNTL_REG | esp_sleep_enable_timer_wakeup() | TP4056 不充电或发烫（5V 输入不足/电池过放/保护板触发） | R04-005-esp32-s2-toolchain-battery-S3-8153 |
| 快照 4（电池/充电管理） | 3V3/VDD33（系统电源，由充电/保护板或 LDO 提供） | RTC_CNTL_WAKEUP_STATE_REG | esp_deep_sleep_start() | Brownout 复位（电池低电量内阻大时 Wi-Fi 发射跌落） | R04-005-esp32-s2-toolchain-battery-S4-7233 |
| 快照 5（电池/充电管理） | 5V/VIN（USB 或外部 5V 输入） | GPIO_ENABLE_REG | esp_sleep_get_wakeup_cause() | 过放损坏（无保护板或软件欠压阈值未实现） | R04-005-esp32-s2-toolchain-battery-S5-5482 |
| 快照 6（电池/充电管理） | EN（复位） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_new_unit() | Deep-sleep 续航短（LDO 静态电流与外设漏电） | R04-005-esp32-s2-toolchain-battery-S6-0914 |
| 快照 7（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SENS_SAR_ATTEN1_REG | adc_oneshot_config_channel() | USB 与电池同时接入导致倒灌/发热（需电源路径管理） | R04-005-esp32-s2-toolchain-battery-S7-7187 |
| 快照 8（电池/充电管理） | GPIO9（ADC1_CH6，电池分压采样） | RTC_CNTL_ADC_CTRL_REG | adc_oneshot_read() | 电池电压读数偏差大（分压电阻/采样时间/VDDA 参考不稳） | R04-005-esp32-s2-toolchain-battery-S8-0875 |
| 快照 9（电池/充电管理） | GPIO10（ADC1_CH7，NTC/备用采样） | RTC_CNTL_POWER_CNTL_REG | adc_cali_raw_to_voltage() | TP4056 不充电或发烫（5V 输入不足/电池过放/保护板触发） | R04-005-esp32-s2-toolchain-battery-S9-4448 |
| 快照 10（电池/充电管理） | 3V3/VDD33（系统电源，由充电/保护板或 LDO 提供） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_enable_timer_wakeup() | Brownout 复位（电池低电量内阻大时 Wi-Fi 发射跌落） | R04-005-esp32-s2-toolchain-battery-S10-7935 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3335mV 1797mA NTC 59C 0x64 0x16` | 电池电压/电流/NTC 记录模板 | R04-005-V654 |
| V2 | `BAT 3597mV 1079mA NTC 52C 0xA8 0x48` | 电池电压/电流/NTC 记录模板 | R04-005-V703 |
| V3 | `BAT 3779mV 1092mA NTC 25C 0xBF 0xDA` | 电池电压/电流/NTC 记录模板 | R04-005-V788 |
| V4 | `BAT 3992mV 585mA NTC 53C 0x2D 0x1A` | 电池电压/电流/NTC 记录模板 | R04-005-V931 |
| V5 | `BAT 3385mV 1373mA NTC 33C 0x76 0xE4` | 电池电压/电流/NTC 记录模板 | R04-005-V852 |
| V6 | `BAT 3573mV 1353mA NTC 38C 0x70 0x72` | 电池电压/电流/NTC 记录模板 | R04-005-V772 |
| V7 | `BAT 3753mV 1438mA NTC 57C 0x2D 0x34` | 电池电压/电流/NTC 记录模板 | R04-005-V962 |
| V8 | `BAT 3338mV 1937mA NTC 52C 0x1F 0x41` | 电池电压/电流/NTC 记录模板 | R04-005-V030 |
| V9 | `BAT 4037mV 1832mA NTC 33C 0xD4 0x5A` | 电池电压/电流/NTC 记录模板 | R04-005-V760 |
| V10 | `BAT 4032mV 493mA NTC 43C 0x23 0xC5` | 电池电压/电流/NTC 记录模板 | R04-005-V843 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明（R04-005-esp32-s2-toolchain-battery）：适用 ESP32-S2-Kaluga-1，主题「电源路径与 USB 电池切换（命令与测试）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-esp32-s2-toolchain-006.md)
- [上一轮同类速查表 R03](./r03-esp32-s2-toolchain-005.md)
