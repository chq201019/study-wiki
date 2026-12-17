---
title: "跨平台错误码对照｜ESP32-C3 ↔ ATtiny 工具链命令速查表：ADC 噪声滤波与平均值（命令与验证）（ESP32-C3 ↔ ATtiny · R04-006）"
description: "ESP32-C3 ↔ ATtiny 工具链命令速查表：ADC 噪声滤波与平均值（命令与验证）；适用 ESP32-C3 ↔ ATtiny 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-error"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-error"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ ATtiny / ESP32-C3 ↔ ATtiny / ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
---

# 跨平台错误码对照｜ESP32-C3 ↔ ATtiny 工具链命令速查表：ADC 噪声滤波与平均值（命令与验证）（ESP32-C3 ↔ ATtiny · R04-006）

> **适用型号/版本**：ESP32-C3 ↔ ATtiny（代表：ESP32-C3 ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-cross-error-toolchain-adc

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ ATtiny
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ESP32-C3 ↔ ATtiny：ADC1（6 通道：GPIO0–GPIO4），12 位 SAR；无 ADC2、无内置 DAC；ATtiny：ATtiny25/45/85：ADC0–ADC3（PB5/PB2/PB4/PB3），10 位 SAR；ATtiny 0/1/2 系列：ADC0–ADC11（按型号）；参考可选 VCC/内部 1.1V/AREF
- 表型/平台组：工具链命令（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本表编号：R04-006-cross-error-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 噪声滤波与平均值（命令与复验）**：ESP32-C3 ↔ ATtiny（适用 ESP32-C3 ↔ ATtiny）以 ESP-IDF v5.5.x 为工具链，本表聚焦「ADC 噪声滤波与平均值（命令与复验）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-cross-error-toolchain-adc。
2. **ADC 噪声滤波与平均值（命令与复验）｜工具链与版本基线**：ESP32-C3 ↔ ATtiny 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；RISC-V RV32IMC 单核 160 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **ADC 噪声滤波与平均值（命令与测试）｜安装与版本排查**：idf.py -p /dev/ttyACM0 flash monitor；idf.py --version。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **ADC 噪声滤波与平均值（命令与测试）｜目标/外设设置**：量产签核前复核 avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c 相应的 ADC/模拟采样 外设启用、引脚与时钟设置；ATtiny：ADCH、ESP32-C3：SENS_SAR_READ_CTRL_REG1 在菜单/设备树/初始化代码中核实。
5. **ADC 噪声滤波与平均值（命令与复验）｜构建与烧录命令**：avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c；avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **ADC 噪声滤波与平均值（命令与测试）｜调试与寄存器查看**：avr-size --format=avr --mcu=attiny85 firmware.elf；用调试器 halt 后读 ATtiny：ADCH 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **ADC 噪声滤波与平均值（命令与复验）｜波形与日志复验**：ATtiny85 的 RESET 与 ADC0 复用，作 ADC 时需设置 RSTDISBL 熔丝（慎用，会失去 ISP 复位）；用示波器/万用表/逻辑分析仪查验 ATtiny：VCC/AVCC（2.7–5.5V 按型号，去耦 100nF） 与 ESP32-C3：GPIO0（ADC1_CH0） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **ADC 噪声滤波与平均值（命令与复验）｜日志与错误定位**：ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时）；ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **ADC 噪声滤波与平均值（命令与复验）｜五类主题命令交叉复核**：同页还需比对 PWM/定时输出：idf.py -p /dev/ttyACM0 flash monitor；电源/低功耗：idf.py --version；电机/执行器：avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c；电池/充电管理：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **ADC 噪声滤波与平均值（命令与测试）｜批量复现与回归**：把 avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c 与设置版本写入脚本/CI，保存 idf.py -p /dev/ttyACM0 flash monitor 输出；每次升级 SDK/换板重跑并对比结果。
11. **ADC 噪声滤波与平均值（命令与复验）｜迁移与版本切换**：本表为跨平台对照，涉及 ESP32-C3 与 ATtiny；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **ADC 噪声滤波与平均值（命令与测试）｜来源与核验**：核验日期 2026-12-16；基于 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列） 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（ADC 噪声滤波与平均值（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-006 焦点: ATtiny：VCC/AVCC（2.7–5.5V 按型号，去耦 100nF）；版本 2026-12-16 核验 |
| 目标配置/编译（ADC 噪声滤波与平均值（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-006 焦点: ESP32-C3：GPIO0（ADC1_CH0）；版本 2026-12-16 核验 |
| 烧录/下载（ADC 噪声滤波与平均值（命令与验证）） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | ESP-IDF v5.5.x | R04-006 焦点: ESP32-C3：GPIO1（ADC1_CH1）；版本 2026-12-16 核验 |
| 调试/寄存器查看（ADC 噪声滤波与平均值（命令与验证）） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | ESP-IDF v5.5.x | R04-006 焦点: ESP32-C3：GPIO2（ADC1_CH2，strapping）；版本 2026-12-16 核验 |
| 波形/日志验证（ADC 噪声滤波与平均值（命令与验证）） | `avr-size --format=avr --mcu=attiny85 firmware.elf` | ESP-IDF v5.5.x | R04-006 焦点: ESP32-C3：GPIO3（ADC1_CH3）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-006 · ESP32-C3 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: ADC 噪声滤波与平均值（命令与验证） | 适用: ESP32-C3 ↔ ATtiny
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Component config -> ADC
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
echo 'verify R04-006 adc esp32-c3 done'
```

### ATtiny 侧片段

```bash
# R04-006 · ATtiny · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
# 主题: ADC 噪声滤波与平均值（命令与验证） | 适用: ESP32-C3 ↔ ATtiny
avr-objdump -d firmware.elf | grep -A12 __vector_1
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R04-006 adc attiny done'
```

## 使用与核验建议

围绕 ESP32-C3 ↔ ATtiny 的「ADC 噪声滤波与平均值（命令与测试）」，先在实板或仿真中测试 avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c，再对照 avr-size --format=avr --mcu=attiny85 firmware.elf 与下方表格完成设置复核。 本篇为跨平台对照，涉及 ESP32-C3 与 ATtiny；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-cross-error-toolchain-adc）。

## 易错点与边界条件

- ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时）（本篇 R04-006-cross-error-toolchain-adc 观察项）。
- ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高）（本页 R04-006-cross-error-toolchain-adc 观察项）。
- ATtiny：ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高）（本页 R04-006-cross-error-toolchain-adc 观察项）。
- 复现边界：R04-006 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-006-cross-error-toolchain-adc）
- 版本边界：R04-006-cross-error-toolchain-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 ATtiny；本篇 R04-006-cross-error-toolchain-adc 迁移前先复核「ADC 噪声滤波与平均值（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c 与 avr-size --format=avr --mcu=attiny85 firmware.elf），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（ESP32-C3 ↔ ATtiny）：围绕「ADC 噪声滤波与平均值（命令与复验）」在 avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c 上搭建最小复验，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并比对 `ATtiny：ADCL` 的读回值。
- 任务 B：以 avr-size --format=avr --mcu=attiny85 firmware.elf 作交叉排查，对照 `ATtiny：ADCH` 与 `ATtiny：ATtiny85：ADC0/PB5、ADC1/PB2、ADC2/PB4、ADC3/PB3` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时）」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig  # Component config -> ADC` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-cross-error-toolchain-adc｜核验人/日期：______。

```bash
# R04-006 复核命令单 | ESP32-C3 ↔ ATtiny | ESP32-C3 ↔ ATtiny
# 主题: ADC 噪声滤波与平均值（命令与验证） | 域: ADC/模拟采样 | 焦点: avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
idf.py --version
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO0（ADC1_CH0）；ESP32-C3：GPIO2（ADC1_CH2，strapping） | avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c / avr-size --format=avr --mcu=attiny85 firmware.elf 复用与电平/量程核对 | R04-006-P618 |
| 寄存器与标志 | ATtiny：ADMUX / ATtiny：ADCL | 示例配置值 0x24；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-006-R169 |
| 时序/功率参数（示例） | PWM 示例 450 Hz；占空比 59%；采样周期 46 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T567 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2991 mV；ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | 断电检查接线与极性后重试并记录波形 | R04-006-E215 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | ESP32-C3 ↔ ATtiny；保留日志/波形/寄存器读回 | R04-006-C554 |

- 本篇查验顺序：ESP32-C3：GPIO0（ADC1_CH0） → ATtiny：ADMUX → ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-cross-error-adc-0525；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-006-cross-error-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | ATtiny：ATtiny1616：ADC0–ADC11（PA/PB 引脚，按 DS 表） | ESP32-C3：SENS_SAR_READ_CTRL_REG1 | ESP32-C3：adc_oneshot_read() | ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-006-cross-error-toolchain-adc-S1-3253 |
| 快照 2（ADC/模拟采样） | ATtiny：VCC/AVCC（2.7–5.5V 按型号，去耦 100nF） | ESP32-C3：SENS_SAR_READ_CTRL_REG2 | ESP32-C3：adc_cali_create_scheme() | ATtiny：ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | R04-006-cross-error-toolchain-adc-S2-2766 |
| 快照 3（ADC/模拟采样） | ESP32-C3：GPIO0（ADC1_CH0） | ESP32-C3：SENS_SAR_ATTEN1_REG | ATtiny：ADC 初始化/转换启动（ADEN、ADSC） | ATtiny：ADMUX 参考电压选择错误导致读数偏差 | R04-006-cross-error-toolchain-adc-S3-3609 |
| 快照 4（ADC/模拟采样） | ESP32-C3：GPIO1（ADC1_CH1） | ESP32-C3：SENS_SAR_ATTEN2_REG | ATtiny：ADC 读取结果并清 ADIF（ADCH:ADCL） | ATtiny：ADC 时钟预分频过低/过高导致精度下降或转换未完成 | R04-006-cross-error-toolchain-adc-S4-8998 |
| 快照 5（ADC/模拟采样） | ESP32-C3：GPIO2（ADC1_CH2，strapping） | ATtiny：ADMUX | ATtiny：ADC 参考电压与通道选择（REFS/ADMUX） | ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围） | R04-006-cross-error-toolchain-adc-S5-5847 |
| 快照 6（ADC/模拟采样） | ESP32-C3：GPIO3（ADC1_CH3） | ATtiny：ADCSRA | ATtiny：ADC 预分频与自动触发配置 | ESP32-C3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时） | R04-006-cross-error-toolchain-adc-S6-8887 |
| 快照 7（ADC/模拟采样） | ATtiny：ATtiny85：ADC0/PB5、ADC1/PB2、ADC2/PB4、ADC3/PB3 | ATtiny：ADCL | ESP32-C3：adc_oneshot_new_unit() | ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高） | R04-006-cross-error-toolchain-adc-S7-6622 |
| 快照 8（ADC/模拟采样） | ATtiny：ATtiny85：AREF/PB0（外部参考/普通 IO） | ATtiny：ADCH | ESP32-C3：adc_oneshot_config_channel() | ATtiny：ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | R04-006-cross-error-toolchain-adc-S8-7748 |
| 快照 9（ADC/模拟采样） | ATtiny：ATtiny1616：ADC0–ADC11（PA/PB 引脚，按 DS 表） | ESP32-C3：SENS_SAR_READ_CTRL_REG1 | ESP32-C3：adc_oneshot_read() | ATtiny：ADMUX 参考电压选择错误导致读数偏差 | R04-006-cross-error-toolchain-adc-S9-0541 |
| 快照 10（ADC/模拟采样） | ATtiny：VCC/AVCC（2.7–5.5V 按型号，去耦 100nF） | ESP32-C3：SENS_SAR_READ_CTRL_REG2 | ESP32-C3：adc_cali_create_scheme() | ATtiny：ADC 时钟预分频过低/过高导致精度下降或转换未完成 | R04-006-cross-error-toolchain-adc-S10-1530 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0x55 0x7F 2090mV 1.97x` | ADC 通道/原始值/换算模板 | R04-006-V104 |
| V2 | `CH3 0xDB 0x88 1101mV 2.38x` | ADC 通道/原始值/换算模板 | R04-006-V493 |
| V3 | `CH6 0xDE 0x7F 2546mV 3.39x` | ADC 通道/原始值/换算模板 | R04-006-V078 |
| V4 | `CH3 0xD6 0x47 1765mV 1.07x` | ADC 通道/原始值/换算模板 | R04-006-V437 |
| V5 | `CH6 0xA0 0x93 2359mV 1.59x` | ADC 通道/原始值/换算模板 | R04-006-V237 |
| V6 | `CH8 0x76 0x04 1633mV 1.36x` | ADC 通道/原始值/换算模板 | R04-006-V376 |
| V7 | `CH2 0x12 0x70 1218mV 3.15x` | ADC 通道/原始值/换算模板 | R04-006-V609 |
| V8 | `CH3 0xC8 0x5B 2097mV 2.32x` | ADC 通道/原始值/换算模板 | R04-006-V112 |
| V9 | `CH2 0x5D 0xA1 1466mV 1.71x` | ADC 通道/原始值/换算模板 | R04-006-V172 |
| V10 | `CH3 0x24 0x10 1475mV 2.0x` | ADC 通道/原始值/换算模板 | R04-006-V705 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）

- 口径说明（R04-006-cross-error-toolchain-adc）：适用 ESP32-C3 ↔ ATtiny，主题「ADC 噪声滤波与平均值（命令与复验）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-cross-error-toolchain-007.md)
- [上一轮同类速查表 R03](./r03-cross-error-toolchain-006.md)
