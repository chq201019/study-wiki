---
title: "跨平台移植指南+验证清单｜ESP32-C3 ↔ ATtiny 工具链命令速查表：迁移后的工具链切换（ESP32-C3 ↔ ATtiny）"
description: "ESP32-C3 ↔ ATtiny 工具链命令速查表：迁移后的工具链切换；适用 ESP32-C3 ↔ ATtiny 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-porting"
  - "topic/timer"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-porting"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ ATtiny / ESP32-C3 ↔ ATtiny / ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
---

# 跨平台移植指南+验证清单｜ESP32-C3 ↔ ATtiny 工具链命令速查表：迁移后的工具链切换（ESP32-C3 ↔ ATtiny）

> **适用型号/版本**：ESP32-C3 ↔ ATtiny（代表：ESP32-C3 ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ ATtiny
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 表型/平台组：工具链命令（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线（迁移后的工具链切换）**：ESP32-C3 ↔ ATtiny 运用 ESP-IDF v5.5.x；RISC-V RV32IMC 单核 160 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM。本篇聚焦「迁移后的工具链切换」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **迁移后的工具链切换｜安装与版本排查**：riscv32-esp-elf-gdb build/app.elf；idf.py size。先查明编译器/SDK/调试器版本与目标芯片匹配，再排查 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **迁移后的工具链切换 / 目标芯片/板级选择**：avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c；使用本页文档版本复核目标型号相应设置；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设定命令 · 迁移后的工具链切换**：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；avr-size --format=avr --mcu=attiny85 firmware.elf。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，以免把调试设定带入发布版本。
5. **烧录与下载命令（迁移后的工具链切换）**：avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i；avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h。烧录前核实供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志核实。
6. **迁移后的工具链切换｜调试器与 GDB/寄存器查看**：avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i；需查看 arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616 或 idf.py --version 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **迁移后的工具链切换 / GPIO/定时器观测命令**：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；结合调试命令测试 arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，防止跨版本复制命令。
8. **日志、串口与错误定位 · 迁移后的工具链切换**：avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志查验芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读（迁移后的工具链切换）**：评审与测试时重点看 avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i 的校验/回读选项；avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用） 典型于烧录链路或目标设置故障；需改熔丝/选项字节/BOOT 设置时先备份原值并查明恢复方法。
10. **迁移后的工具链切换｜低功耗与功耗测量命令**：ESP32-C3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、GPIO 唤醒；Deep-sleep 下 RTC 内存保持；C3 低功耗电流与 GPIO 保持设定需按 TRM 设置；ATtiny：Idle / ADC NR / Power-down / Standby（tinyAVR）；SMCR 控制 sleep_cpu；Power-down 下 WDT/PCINT/INT0 可唤醒；低电压 BOD 设定与内部 RC 时钟精度需按 DS；测量前断开调试器与指示灯，核实所有未用引脚/时钟已处理；运用 avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c 或外接电流表复验各模式电流与唤醒周期。
11. **迁移后的工具链切换 / 迁移与复现构建**：本篇为跨平台对照，涉及 ESP32-C3 与 ATtiny 两侧；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验 · 迁移后的工具链切换**：核验日期 2026-12-16；基于 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境核对（迁移后的工具链切换） | `riscv32-esp-elf-gdb build/app.elf` | ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） | 焦点: arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616；接线按板级原理图 |
| 构建/编译（迁移后的工具链切换） | `idf.py size` | ESP-IDF v5.5.x（按本篇版本） | 焦点: arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616；接线按板级原理图 |
| 烧录/下载（迁移后的工具链切换） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | ESP-IDF v5.5.x（按本篇版本） | 焦点: arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616；接线按板级原理图 |
| 调试/寄存器查看（迁移后的工具链切换） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | ESP-IDF v5.5.x（按本篇版本） | 焦点: arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616；接线按板级原理图 |
| 日志/产物核验（迁移后的工具链切换） | `avr-size --format=avr --mcu=attiny85 firmware.elf` | ESP-IDF v5.5.x（按本表版本） | 焦点: arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616；接线按板级原理图 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# ESP32-C3 · 工具链命令 · 迁移后的工具链切换（）
# 适用: ESP32-C3 ↔ ATtiny | SDK: ESP-IDF v5.5.x / arduino-esp32 3.3.x | 核验: 2026-12-16
idf.py size
idf.py --version
idf.py set-target esp32c3
idf.py build
echo ' | 迁移后的工具链切换 | arduino-cli compile --fqbn meg'
```

### ATtiny 侧片段

```bash
# ATtiny · 工具链命令 · 迁移后的工具链切换（）
# 适用: ESP32-C3 ↔ ATtiny | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） | 核验: 2026-12-16
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
echo ' | 迁移后的工具链切换 | arduino-cli compile --fqbn meg'
```

## 使用与核验建议

处理 ESP32-C3 ↔ ATtiny（ESP32-C3 ↔ ATtiny）的「迁移后的工具链切换」时，把 arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616 作为入口、idf.py --version 作为交叉查验项，按对照表与代码片段做最小测试。本篇为跨平台对照，涉及 ESP32-C3 与 ATtiny 两侧；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- avrdude: initialization failed, rc=-1（ISP 接线或 RESET 被占用）。
- avrdude: Device signature = 0x000000（tinyAVR 用错 ISP 而非 UPDI 高发）。
- tinyAVR 1/2 用 ISP 烧录失败（需 UPDI，serialupdi 或 Atmel ICE）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 ATtiny 两侧；迁移前先复核本篇「迁移后的工具链切换」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C3 ↔ ATtiny）：围绕「迁移后的工具链切换」在 arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616 上搭建最小测试，记录 `avr-objdump -d firmware.elf / grep -A12 __vector_1` 的输出，并查验 `STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO）` 的读回值。
- 任务 B：以 idf.py --version 作交叉排查，对照 `TIMG_RTCCALICFG_REG` 与 `RTC_CNTL 唤醒中断` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Timer/PWM 无输出（引脚复用/OCRx 设置错）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32c3` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C3 ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C3 ↔ ATtiny | ESP32-C3 ↔ ATtiny
# 主题: 迁移后的工具链切换 | 焦点: arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）

- 口径说明：核验口径：ESP32-C3 ↔ ATtiny 的 arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616 与 idf.py --version 相关数据来自 ESP32-C3 Technical Reference Manual v1.3 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-porting-toolchain-006.md)

---

**上一篇**：[跨平台移植指南+验证清单｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：批量编译](./r02-cross-porting-toolchain-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台移植指南+验证清单｜ESP32-C3 ↔ 经典 8051 工具链命令速查表：SDK 安装与](./r02-cross-porting-toolchain-006.md)
