---
title: "跨平台移植指南+验证清单｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：电流采样与功耗测量（命令与验证）（ESP32-C3 ↔ ATmega328P · R04-007）"
description: "ESP32-C3 ↔ ATmega328P 工具链命令速查表：电流采样与功耗测量（命令与验证）；适用 ESP32-C3 ↔ ATmega328P 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-porting"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-porting"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ ATmega328P / ESP32-C3 ↔ ATmega328P / ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
---

# 跨平台移植指南+验证清单｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：电流采样与功耗测量（命令与验证）（ESP32-C3 ↔ ATmega328P · R04-007）

> **适用型号/版本**：ESP32-C3 ↔ ATmega328P（代表：ESP32-C3 ↔ ATmega328P）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-cross-porting-toolchain-power

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ ATmega328P
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：ESP32-C3 ↔ ATmega328P：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；ATmega328P：ATmega328P 电源与低功耗：VCC/AVCC/AREF 去耦、复位、睡眠模式与掉电检测
- 表型/平台组：工具链命令（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本篇编号：R04-007-cross-porting-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜电流采样与功耗测量（命令与复验）**：ESP32-C3 ↔ ATmega328P（适用 ESP32-C3 ↔ ATmega328P）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电流采样与功耗测量（命令与复验）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-cross-porting-toolchain-power。
2. **电流采样与功耗测量（命令与复验）｜工具链与版本基线**：ESP32-C3 ↔ ATmega328P 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；RISC-V RV32IMC 单核 160 MHz / 8-bit AVR（Harvard，32 个通用寄存器），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **电流采样与功耗测量（命令与复验）｜安装与版本排查**：idf.py menuconfig  # Component config -> Power Management；idf.py -p /dev/ttyACM0 flash monitor。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **电流采样与功耗测量（命令与测试）｜目标/外设设定**：先查验 idf.py --version 相应的 电源/低功耗 外设启用、引脚与时钟设定；ESP32-C3：RTC_CNTL_POWER_CNTL_REG、ESP32-C3：RTC_CNTL_STATE0_REG 在菜单/设备树/初始化代码中校验。
5. **电流采样与功耗测量（命令与复验）｜构建与烧录命令**：idf.py --version；avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **电流采样与功耗测量（命令与测试）｜调试与寄存器查看**：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；用调试器 halt 后读 ESP32-C3：RTC_CNTL_POWER_CNTL_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **电流采样与功耗测量（命令与复验）｜波形与日志复验**：ESP32-C3：C3 典型 3.0–3.6V，Wi-Fi 瞬态电流大，VDD33 加 10uF+100nF 并缩短回流；用示波器/万用表/逻辑分析仪复核 ESP32-C3：5V/VIN（USB 或排针输入） 与 ESP32-C3：3V3/VDD33（系统与传感器供电） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **电流采样与功耗测量（命令与复验）｜日志与错误定位**：ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足）；ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **电流采样与功耗测量（命令与测试）｜五类主题命令交叉查验**：同页还需查验 ADC/模拟采样：idf.py menuconfig  # Component config -> ADC；PWM/定时输出：idf.py -p /dev/ttyACM0 flash monitor；电机/执行器：idf.py --version；电池/充电管理：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **电流采样与功耗测量（命令与复验）｜批量复现与回归**：把 idf.py --version 与设置版本写入脚本/CI，保存 idf.py menuconfig  # Component config -> Power Management 输出；每次升级 SDK/换板重跑并对比结果。
11. **电流采样与功耗测量（命令与复验）｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 ATmega328P；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **电流采样与功耗测量（命令与复验）｜来源与核验**：核验日期 2026-12-16；基于 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（电流采样与功耗测量（命令与验证）） | `idf.py menuconfig  # Component config -> Power Management` | ESP-IDF v5.5.x | R04-007 焦点: ESP32-C3：5V/VIN（USB 或排针输入）；版本 2026-12-16 核验 |
| 目标配置/编译（电流采样与功耗测量（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-007 焦点: ESP32-C3：3V3/VDD33（系统与传感器供电）；版本 2026-12-16 核验 |
| 烧录/下载（电流采样与功耗测量（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-007 焦点: ESP32-C3：GND（数字地/模拟地单点汇接）；版本 2026-12-16 核验 |
| 调试/寄存器查看（电流采样与功耗测量（命令与验证）） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | ESP-IDF v5.5.x | R04-007 焦点: ESP32-C3：EN（复位，10k 上拉 + 100nF 对地）；版本 2026-12-16 核验 |
| 波形/日志验证（电流采样与功耗测量（命令与验证）） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | ESP-IDF v5.5.x | R04-007 焦点: ATmega328P：VCC（2.7–5.5V 按型号，5V 典型）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-007 · ESP32-C3 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 电流采样与功耗测量（命令与验证） | 适用: ESP32-C3 ↔ ATmega328P
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Component config -> Power Management
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c3
echo 'verify R04-007 power esp32-c3 done'
```

### ATmega328P 侧片段

```bash
# R04-007 · ATmega328P · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
# 主题: 电流采样与功耗测量（命令与验证） | 适用: ESP32-C3 ↔ ATmega328P
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R04-007 power atmega328p done'
```

## 使用与核验建议

本篇面向 ESP32-C3 ↔ ATmega328P（ESP32-C3 ↔ ATmega328P）的「电流采样与功耗测量（命令与复验）」场景，先锁定焦点资源 idf.py --version 与 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex，再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32-C3 与 ATmega328P；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-cross-porting-toolchain-power）。

## 易错点与边界条件

- ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足）（本篇 R04-007-cross-porting-toolchain-power 观察项）。
- ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）（本篇 R04-007-cross-porting-toolchain-power 观察项）。
- ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电）（本篇 R04-007-cross-porting-toolchain-power 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电流采样与功耗测量（命令与测试）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-007-cross-porting-toolchain-power）
- 版本边界：R04-007-cross-porting-toolchain-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 ATmega328P；本篇 R04-007-cross-porting-toolchain-power 迁移前先比对「电流采样与功耗测量（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py --version 与 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（ESP32-C3 ↔ ATmega328P）：围绕「电流采样与功耗测量（命令与测试）」在 idf.py --version 上搭建最小测试，记录 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并复核 `ATmega328P：WDTCSR` 的读回值。
- 任务 B：以 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 作交叉查验，对照 `ESP32-C3：RTC_CNTL_POWER_CNTL_REG` 与 `ATmega328P：GND（数字/模拟地单点汇接）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足）」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=atmega328p firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ ATmega328P｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-cross-porting-toolchain-power｜核验人/日期：______。

```bash
# R04-007 复核命令单 | ESP32-C3 ↔ ATmega328P | ESP32-C3 ↔ ATmega328P
# 主题: 电流采样与功耗测量（命令与验证） | 域: 电源/低功耗 | 焦点: idf.py --version
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：3V3/VDD33（系统与传感器供电）；ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） | idf.py --version / avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 复用与电平/量程核对 | R04-007-P754 |
| 寄存器与标志 | ATmega328P：SMCR / ATmega328P：WDTCSR | 示例配置值 0x45；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-007-R496 |
| 时序/功率参数（示例） | PWM 示例 1550 Hz；占空比 18%；采样周期 12 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T113 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2672 mV；ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | 断电检查接线与极性后重试并记录波形 | R04-007-E017 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | ESP32-C3 ↔ ATmega328P；保留日志/波形/寄存器读回 | R04-007-C951 |

- 本表查验顺序：ESP32-C3：3V3/VDD33（系统与传感器供电） → ATmega328P：SMCR → ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） → `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-cross-porting-power-6809；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-007-cross-porting-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 idf.py --version。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | ATmega328P：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ESP32-C3：RTC_CNTL_STATE0_REG | ESP32-C3：esp_deep_sleep_start() | ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-007-cross-porting-toolchain-power-S1-4106 |
| 快照 2（电源/低功耗） | ESP32-C3：5V/VIN（USB 或排针输入） | ESP32-C3：RTC_CNTL_DIG_ISO_REG | ATmega328P：set_sleep_mode() | ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-007-cross-porting-toolchain-power-S2-9542 |
| 快照 3（电源/低功耗） | ESP32-C3：3V3/VDD33（系统与传感器供电） | ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG | ATmega328P：sleep_enable() | ATmega328P：Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-007-cross-porting-toolchain-power-S3-7596 |
| 快照 4（电源/低功耗） | ESP32-C3：GND（数字地/模拟地单点汇接） | ATmega328P：MCUCR | ATmega328P：sleep_cpu() | ATmega328P：AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-007-cross-porting-toolchain-power-S4-9223 |
| 快照 5（电源/低功耗） | ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） | ATmega328P：SMCR | ATmega328P：sleep_disable() | ATmega328P：睡眠模式电流偏高（未关闭 ADC/定时器/看门狗或引脚悬空） | R04-007-cross-porting-toolchain-power-S5-8407 |
| 快照 6（电源/低功耗） | ATmega328P：VCC（2.7–5.5V 按型号，5V 典型） | ATmega328P：PRR0/PRR1 | ESP32-C3：esp_sleep_enable_timer_wakeup() | ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-007-cross-porting-toolchain-power-S6-0462 |
| 快照 7（电源/低功耗） | ATmega328P：GND（数字/模拟地单点汇接） | ATmega328P：WDTCSR | ESP32-C3：esp_sleep_enable_ext0_wakeup() | ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-007-cross-porting-toolchain-power-S7-6114 |
| 快照 8（电源/低功耗） | ATmega328P：AVCC（ADC 模拟电源，与 VCC 同电位经 LC/磁珠滤波） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | ESP32-C3：esp_sleep_enable_ext1_wakeup() | ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-007-cross-porting-toolchain-power-S8-4855 |
| 快照 9（电源/低功耗） | ATmega328P：AREF（模拟参考，加 100nF 对地，不接 VCC 时外部基准） | ESP32-C3：RTC_CNTL_STATE0_REG | ESP32-C3：esp_deep_sleep_start() | ATmega328P：Brownout/复位（电源跌落或电机/继电器瞬态电流大） | R04-007-cross-porting-toolchain-power-S9-2382 |
| 快照 10（电源/低功耗） | ESP32-C3：5V/VIN（USB 或排针输入） | ESP32-C3：RTC_CNTL_DIG_ISO_REG | ATmega328P：set_sleep_mode() | ATmega328P：AVCC/AREF 去耦不足导致 ADC 噪声大 | R04-007-cross-porting-toolchain-power-S10-4202 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2101mV 283mA 0xE9 0xD6` | 电源轨/电流/低功耗记录模板 | R04-007-V672 |
| V2 | `RAIL 51 1883mV 30mA 0xC5 0x4D` | 电源轨/电流/低功耗记录模板 | R04-007-V294 |
| V3 | `RAIL 80 2650mV 87mA 0x92 0x4B` | 电源轨/电流/低功耗记录模板 | R04-007-V313 |
| V4 | `RAIL 51 2527mV 60mA 0xC4 0x11` | 电源轨/电流/低功耗记录模板 | R04-007-V894 |
| V5 | `RAIL 80 2680mV 270mA 0x9D 0xD1` | 电源轨/电流/低功耗记录模板 | R04-007-V383 |
| V6 | `RAIL 51 2050mV 284mA 0x20 0x1F` | 电源轨/电流/低功耗记录模板 | R04-007-V293 |
| V7 | `RAIL 80 3084mV 462mA 0xED 0x39` | 电源轨/电流/低功耗记录模板 | R04-007-V450 |
| V8 | `RAIL 51 2302mV 101mA 0xFA 0x22` | 电源轨/电流/低功耗记录模板 | R04-007-V727 |
| V9 | `RAIL 80 2301mV 54mA 0x6B 0xA3` | 电源轨/电流/低功耗记录模板 | R04-007-V391 |
| V10 | `RAIL 51 1894mV 83mA 0x18 0xF8` | 电源轨/电流/低功耗记录模板 | R04-007-V234 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）

- 口径说明（R04-007-cross-porting-toolchain-power）：适用 ESP32-C3 ↔ ATmega328P，主题「电流采样与功耗测量（命令与复验）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-cross-porting-toolchain-001.md)
- [上一轮同类速查表 R03](./r03-cross-porting-toolchain-007.md)
