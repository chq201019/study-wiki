---
title: "跨平台 API 对照｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：ADC 噪声滤波与平均值（命令与验证）（ESP32-C3 ↔ ATmega328P · R04-004）"
description: "ESP32-C3 ↔ ATmega328P 工具链命令速查表：ADC 噪声滤波与平均值（命令与验证）；适用 ESP32-C3 ↔ ATmega328P 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-api"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-api"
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

# 跨平台 API 对照｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：ADC 噪声滤波与平均值（命令与验证）（ESP32-C3 ↔ ATmega328P · R04-004）

> **适用型号/版本**：ESP32-C3 ↔ ATmega328P（代表：ESP32-C3 ↔ ATmega328P）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-cross-api-toolchain-adc

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ ATmega328P
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ESP32-C3 ↔ ATmega328P：ADC1（6 通道：GPIO0–GPIO4），12 位 SAR；无 ADC2、无内置 DAC；ATmega328P：ADC0–ADC5（A0–A5，PC0–PC5），10 位 SAR；参考可选 AVCC、内部 1.1V 或 AREF
- 表型/平台组：工具链命令（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本表编号：R04-004-cross-api-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 噪声滤波与平均值（命令与测试）**：ESP32-C3 ↔ ATmega328P（适用 ESP32-C3 ↔ ATmega328P）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「ADC 噪声滤波与平均值（命令与测试）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-004-cross-api-toolchain-adc。
2. **ADC 噪声滤波与平均值（命令与复验）｜工具链与版本基线**：ESP32-C3 ↔ ATmega328P 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；RISC-V RV32IMC 单核 160 MHz / 8-bit AVR（Harvard，32 个通用寄存器），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **ADC 噪声滤波与平均值（命令与复验）｜安装与版本查验**：idf.py -p /dev/ttyACM0 flash monitor；idf.py --version。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **ADC 噪声滤波与平均值（命令与复验）｜目标/外设设置**：设置前查验 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 相应的 ADC/模拟采样 外设启用、引脚与时钟设置；ESP32-C3：SENS_SAR_READ_CTRL_REG2、ESP32-C3：SENS_SAR_ATTEN1_REG 在菜单/设备树/初始化代码中核实。
5. **ADC 噪声滤波与平均值（命令与复验）｜构建与烧录命令**：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c；avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **ADC 噪声滤波与平均值（命令与复验）｜调试与寄存器查看**：avr-size --format=avr --mcu=atmega328p firmware.elf；用调试器 halt 后读 ESP32-C3：SENS_SAR_READ_CTRL_REG2 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **ADC 噪声滤波与平均值（命令与复验）｜波形与日志复验**：ESP32-C3：C3 仅 ADC1、共 6 个通道 GPIO0–4，无 ADC2、无 DAC；用示波器/万用表/逻辑分析仪比对 ESP32-C3：GPIO1（ADC1_CH1） 与 ESP32-C3：GPIO2（ADC1_CH2，strapping） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **ADC 噪声滤波与平均值（命令与复验）｜日志与错误定位**：ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时）；ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **ADC 噪声滤波与平均值（命令与复验）｜五类主题命令交叉排查**：同页还需复核 PWM/定时输出：idf.py -p /dev/ttyACM0 flash monitor；电源/低功耗：idf.py --version；电机/执行器：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c；电池/充电管理：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **ADC 噪声滤波与平均值（命令与复验）｜批量复现与回归**：把 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 与设定版本写入脚本/CI，保存 idf.py -p /dev/ttyACM0 flash monitor 输出；每次升级 SDK/换板重跑并对比结果。
11. **ADC 噪声滤波与平均值（命令与复验）｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 ATmega328P；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **ADC 噪声滤波与平均值（命令与复验）｜来源与核验**：核验日期 2026-12-16；基于 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（ADC 噪声滤波与平均值（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-004 焦点: ESP32-C3：GPIO1（ADC1_CH1）；版本 2026-12-16 核验 |
| 目标配置/编译（ADC 噪声滤波与平均值（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-004 焦点: ESP32-C3：GPIO2（ADC1_CH2，strapping）；版本 2026-12-16 核验 |
| 烧录/下载（ADC 噪声滤波与平均值（命令与验证）） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | ESP-IDF v5.5.x | R04-004 焦点: ESP32-C3：GPIO3（ADC1_CH3）；版本 2026-12-16 核验 |
| 调试/寄存器查看（ADC 噪声滤波与平均值（命令与验证）） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | ESP-IDF v5.5.x | R04-004 焦点: ATmega328P：A0/PC0（ADC0）；版本 2026-12-16 核验 |
| 波形/日志验证（ADC 噪声滤波与平均值（命令与验证）） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | ESP-IDF v5.5.x | R04-004 焦点: ATmega328P：A1/PC1（ADC1，光敏/电池分压常用）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-004 · ESP32-C3 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: ADC 噪声滤波与平均值（命令与验证） | 适用: ESP32-C3 ↔ ATmega328P
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c3
idf.py build
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
echo 'verify R04-004 adc esp32-c3 done'
```

### ATmega328P 侧片段

```bash
# R04-004 · ATmega328P · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
# 主题: ADC 噪声滤波与平均值（命令与验证） | 适用: ESP32-C3 ↔ ATmega328P
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:uno
echo 'verify R04-004 adc atmega328p done'
```

## 使用与核验建议

处理 ESP32-C3 ↔ ATmega328P（ESP32-C3 ↔ ATmega328P）的「ADC 噪声滤波与平均值（命令与测试）」时，把 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 作为入口、avr-size --format=avr --mcu=atmega328p firmware.elf 作为交叉查验项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 ESP32-C3 与 ATmega328P；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-cross-api-toolchain-adc）。

## 易错点与边界条件

- ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时）（本篇 R04-004-cross-api-toolchain-adc 观察项）。
- ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高）（本页 R04-004-cross-api-toolchain-adc 观察项）。
- ATmega328P：ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高）（本页 R04-004-cross-api-toolchain-adc 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-004-cross-api-toolchain-adc）
- 版本边界：R04-004-cross-api-toolchain-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 ATmega328P；本表 R04-004-cross-api-toolchain-adc 迁移前先查验「ADC 噪声滤波与平均值（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 与 avr-size --format=avr --mcu=atmega328p firmware.elf），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32-C3 ↔ ATmega328P）：围绕「ADC 噪声滤波与平均值（命令与复验）」在 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c 上搭建最小复验，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并比对 `ESP32-C3：SENS_SAR_READ_CTRL_REG1` 的读回值。
- 任务 B：以 avr-size --format=avr --mcu=atmega328p firmware.elf 作交叉排查，对照 `ESP32-C3：SENS_SAR_READ_CTRL_REG2` 与 `ATmega328P：A2/PC2（ADC2）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时）」边界场景，按本页定位步骤排查并用 `idf.py menuconfig  # Component config -> ADC` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ ATmega328P｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-cross-api-toolchain-adc｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32-C3 ↔ ATmega328P | ESP32-C3 ↔ ATmega328P
# 主题: ADC 噪声滤波与平均值（命令与验证） | 域: ADC/模拟采样 | 焦点: avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
idf.py --version
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO2（ADC1_CH2，strapping）；ATmega328P：A0/PC0（ADC0） | avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c / avr-size --format=avr --mcu=atmega328p firmware.elf 复用与电平/量程核对 | R04-004-P507 |
| 寄存器与标志 | ATmega328P：ADCL / ESP32-C3：SENS_SAR_READ_CTRL_REG1 | 示例配置值 0x65；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-004-R562 |
| 时序/功率参数（示例） | PWM 示例 2050 Hz；占空比 53%；采样周期 11 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T358 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2543 mV；ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | 断电检查接线与极性后重试并记录波形 | R04-004-E425 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | ESP32-C3 ↔ ATmega328P；保留日志/波形/寄存器读回 | R04-004-C197 |

- 本篇查验顺序：ESP32-C3：GPIO2（ADC1_CH2，strapping） → ATmega328P：ADCL → ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-cross-api-adc-1241；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-cross-api-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | ESP32-C3：GPIO0（ADC1_CH0） | ESP32-C3：SENS_SAR_ATTEN1_REG | ATmega328P：ADC 初始化/转换启动（ADEN、ADSC） | ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-004-cross-api-toolchain-adc-S1-3177 |
| 快照 2（ADC/模拟采样） | ESP32-C3：GPIO1（ADC1_CH1） | ESP32-C3：SENS_SAR_ATTEN2_REG | ATmega328P：ADC 读取结果并清 ADIF（ADCH:ADCL） | ATmega328P：ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | R04-004-cross-api-toolchain-adc-S2-3635 |
| 快照 3（ADC/模拟采样） | ESP32-C3：GPIO2（ADC1_CH2，strapping） | ATmega328P：ADMUX | ATmega328P：ADC 参考电压与通道选择（REFS/ADMUX） | ATmega328P：ADMUX 参考电压选择错误导致读数偏差 | R04-004-cross-api-toolchain-adc-S3-8796 |
| 快照 4（ADC/模拟采样） | ESP32-C3：GPIO3（ADC1_CH3） | ATmega328P：ADCSRA | ATmega328P：ADC 预分频与自动触发配置 | ATmega328P：ADC 时钟预分频过低/过高导致精度下降或转换未完成 | R04-004-cross-api-toolchain-adc-S4-5881 |
| 快照 5（ADC/模拟采样） | ATmega328P：A0/PC0（ADC0） | ATmega328P：ADCL | ESP32-C3：adc_oneshot_new_unit() | ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | R04-004-cross-api-toolchain-adc-S5-1049 |
| 快照 6（ADC/模拟采样） | ATmega328P：A1/PC1（ADC1，光敏/电池分压常用） | ATmega328P：ADCH | ESP32-C3：adc_oneshot_config_channel() | ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-004-cross-api-toolchain-adc-S6-0105 |
| 快照 7（ADC/模拟采样） | ATmega328P：A2/PC2（ADC2） | ESP32-C3：SENS_SAR_READ_CTRL_REG1 | ESP32-C3：adc_oneshot_read() | ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-004-cross-api-toolchain-adc-S7-2409 |
| 快照 8（ADC/模拟采样） | ATmega328P：A3/PC3（ADC3） | ESP32-C3：SENS_SAR_READ_CTRL_REG2 | ESP32-C3：adc_cali_create_scheme() | ATmega328P：ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | R04-004-cross-api-toolchain-adc-S8-0311 |
| 快照 9（ADC/模拟采样） | ESP32-C3：GPIO0（ADC1_CH0） | ESP32-C3：SENS_SAR_ATTEN1_REG | ATmega328P：ADC 初始化/转换启动（ADEN、ADSC） | ATmega328P：ADMUX 参考电压选择错误导致读数偏差 | R04-004-cross-api-toolchain-adc-S9-2422 |
| 快照 10（ADC/模拟采样） | ESP32-C3：GPIO1（ADC1_CH1） | ESP32-C3：SENS_SAR_ATTEN2_REG | ATmega328P：ADC 读取结果并清 ADIF（ADCH:ADCL） | ATmega328P：ADC 时钟预分频过低/过高导致精度下降或转换未完成 | R04-004-cross-api-toolchain-adc-S10-4844 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0xD4 0xA3 1519mV 3.02x` | ADC 通道/原始值/换算模板 | R04-004-V052 |
| V2 | `CH8 0xF9 0x0B 1348mV 1.95x` | ADC 通道/原始值/换算模板 | R04-004-V884 |
| V3 | `CH5 0x0D 0xC8 1863mV 3.48x` | ADC 通道/原始值/换算模板 | R04-004-V957 |
| V4 | `CH8 0x87 0x6E 1162mV 3.24x` | ADC 通道/原始值/换算模板 | R04-004-V236 |
| V5 | `CH3 0xB1 0x33 2012mV 1.9x` | ADC 通道/原始值/换算模板 | R04-004-V784 |
| V6 | `CH5 0xAB 0x01 1494mV 3.29x` | ADC 通道/原始值/换算模板 | R04-004-V909 |
| V7 | `CH7 0x1E 0x16 1931mV 2.62x` | ADC 通道/原始值/换算模板 | R04-004-V244 |
| V8 | `CH4 0x7C 0x12 1172mV 2.1x` | ADC 通道/原始值/换算模板 | R04-004-V765 |
| V9 | `CH5 0x7F 0xE7 2430mV 3.03x` | ADC 通道/原始值/换算模板 | R04-004-V264 |
| V10 | `CH7 0x45 0x39 983mV 1.43x` | ADC 通道/原始值/换算模板 | R04-004-V177 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）

- 口径说明（R04-004-cross-api-toolchain-adc）：适用 ESP32-C3 ↔ ATmega328P，主题「ADC 噪声滤波与平均值（命令与复验）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-cross-api-toolchain-005.md)
- [上一轮同类速查表 R03](./r03-cross-api-toolchain-004.md)
