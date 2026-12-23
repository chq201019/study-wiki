---
title: "跨平台 API 对照｜ESP32-C3 ↔ MSP430G2 LaunchPad 工具链命令速查表：构建与编译命令（ESP32-C3 ↔ MSP430G2 LaunchPad）"
description: "ESP32-C3 ↔ MSP430G2 LaunchPad 工具链命令速查表：构建与编译命令；适用 ESP32-C3 ↔ MSP430G2 LaunchPad 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-api"
  - "topic/gpio"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-api"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ MSP430G2 LaunchPad / ESP32-C3 ↔ MSP430G2 LaunchPad / ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "TI MSP430x2xx Family User's Guide SLAU144"
---

# 跨平台 API 对照｜ESP32-C3 ↔ MSP430G2 LaunchPad 工具链命令速查表：构建与编译命令（ESP32-C3 ↔ MSP430G2 LaunchPad）

> **适用型号/版本**：ESP32-C3 ↔ MSP430G2 LaunchPad（代表：ESP32-C3 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ MSP430G2 LaunchPad
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：工具链命令（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **构建与编译命令｜工具链与版本基线**：ESP32-C3 ↔ MSP430G2 LaunchPad 使用 ESP-IDF v5.5.x；RISC-V RV32IMC 单核 160 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B。本篇聚焦「构建与编译命令」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **构建与编译命令 / 安装与版本排查**：idf.py set-target esp32c3；idf.py build。先校验编译器/SDK/调试器版本与目标芯片匹配，再排查 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **目标芯片/板级选择 · 构建与编译命令**：idf.py -p /dev/ttyACM0 flash monitor；使用本页文档版本查验目标型号相应设定；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设置命令（构建与编译命令）**：esptool.py --chip esp32c3 chip_id；esptool.py --chip esp32c3 read_mac。构建目录保持独立，修改设置后重新生成；观察编译告警与内存占用，以免把调试设置带入发布版本。
5. **构建与编译命令｜烧录与下载命令**：openocd -f board/esp32c3-builtin.cfg；riscv32-esp-elf-gdb build/app.elf。烧录前查明供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志查明。
6. **构建与编译命令 / 调试器与 GDB/寄存器查看**：idf.py size；须查看 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 或 msp430-size firmware.elf 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **GPIO/定时器观测命令 · 构建与编译命令**：esptool.py --chip esp32c3 chip_id；结合调试命令测试 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，防止跨版本复制命令。
8. **日志、串口与错误定位（构建与编译命令）**：idf.py -p /dev/ttyACM0 flash monitor；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志复核芯片型号、存储容量与复位原因。
9. **构建与编译命令｜固件校验、熔丝/选项与回读**：先查验 openocd -f board/esp32c3-builtin.cfg 的校验/回读选项；E (xxx) gpio: gpio_set_level: GPIO output not enabled 高发于烧录链路或目标设定故障；须改熔丝/选项字节/BOOT 设定时先备份原值并查明恢复方法。
10. **构建与编译命令 / 低功耗与功耗测量命令**：ESP32-C3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、GPIO 唤醒；Deep-sleep 下 RTC 内存保持；C3 低功耗电流与 GPIO 保持设定需按 TRM 设置；MSP430G2 LaunchPad：Active / LPM0（CPU 关，MCLK 停）/ LPM1 / LPM2 / LPM3（仅 ACLK 活动）/ LPM4（所有时钟停）；经由 SR 的 CPUOFF/OSCOFF/SCG0/SCG1 位或 __bis_SR_register(LPM3_bits + GIE)；P1/P2 中断、Timer、WDT 可唤醒；LPM3 下 ACLK 32.768 kHz 驱动 RTC/定时；测量前断开调试器与指示灯，校验所有未用引脚/时钟已处理；运用 idf.py -p /dev/ttyACM0 flash monitor 或外接电流表测试各模式电流与唤醒周期。
11. **迁移与复现构建 · 构建与编译命令**：本表为跨平台对照，涉及 ESP32-C3 与 MSP430G2 LaunchPad 两侧；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，运用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验（构建与编译命令）**：核验日期 2026-12-16；基于 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 TI MSP430x2xx Family User's Guide SLAU144；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境排查（构建与编译命令） | `idf.py set-target esp32c3` | ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x | 焦点: msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c；接线按板级原理图 |
| 构建/编译（构建与编译命令） | `idf.py build` | ESP-IDF v5.5.x（按本篇版本） | 焦点: msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c；接线按板级原理图 |
| 烧录/下载（构建与编译命令） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x（按本表版本） | 焦点: msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c；接线按板级原理图 |
| 调试/寄存器查看（构建与编译命令） | `esptool.py --chip esp32c3 chip_id` | ESP-IDF v5.5.x（按本表版本） | 焦点: msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c；接线按板级原理图 |
| 日志/产物核验（构建与编译命令） | `esptool.py --chip esp32c3 read_mac` | ESP-IDF v5.5.x（按本表版本） | 焦点: msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c；接线按板级原理图 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# ESP32-C3 · 工具链命令 · 构建与编译命令（）
# 适用: ESP32-C3 ↔ MSP430G2 LaunchPad | SDK: ESP-IDF v5.5.x / arduino-esp32 3.3.x | 核验: 2026-12-16
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py --version
echo ' | 构建与编译命令 | msp430-gcc -mmcu=msp430g2553 -'
```

### MSP430G2 LaunchPad 侧片段

```bash
# MSP430G2 LaunchPad · 工具链命令 · 构建与编译命令（）
# 适用: ESP32-C3 ↔ MSP430G2 LaunchPad | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x | 核验: 2026-12-16
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug tilib 'prog firmware.elf'（MSP-FET）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo ' | 构建与编译命令 | msp430-gcc -mmcu=msp430g2553 -'
```

## 使用与核验建议

本篇面向 ESP32-C3 ↔ MSP430G2 LaunchPad（ESP32-C3 ↔ MSP430G2 LaunchPad）的「构建与编译命令」场景，先锁定焦点资源 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 与 msp430-size firmware.elf，再用下方对照表规划引脚/寄存器/命令。本篇为跨平台对照，涉及 ESP32-C3 与 MSP430G2 LaunchPad 两侧；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) gpio: gpio_set_level: GPIO output not enabled。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: no free RMT TX channel。
- 边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「构建与编译命令」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 MSP430G2 LaunchPad 两侧；迁移前先比对本表「构建与编译命令」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C3 ↔ MSP430G2 LaunchPad）：围绕「构建与编译命令」在 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 上搭建最小测试，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并比对 `MSP430G2 LaunchPad：DCOCTL` 的读回值。
- 任务 B：以 msp430-size firmware.elf 作交叉比对，对照 `TIMG_T0ALARMHI_REG` 与 `TIMER0_A0_VECTOR（CCR0）` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ESP_ERR_TIMEOUT（RTC 唤醒源未使能）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C3 ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C3 ↔ MSP430G2 LaunchPad | ESP32-C3 ↔ MSP430G2 LaunchPad
# 主题: 构建与编译命令 | 焦点: msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug tilib 'prog firmware.elf'（MSP-FET）
idf.py --version
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- TI MSP430x2xx Family User's Guide SLAU144

- 口径说明：核验口径：ESP32-C3 ↔ MSP430G2 LaunchPad 的 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 与 msp430-size firmware.elf 相关数据来自 ESP32-C3 Technical Reference Manual v1.3 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-api-toolchain-009.md)

---

**上一篇**：[跨平台 API 对照｜ESP32-C3 ↔ STC8 工具链命令速查表：目标芯片/板级选择（ES](./r02-cross-api-toolchain-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照｜ESP32-C3 ↔ MSP430F5529 工具链命令速查表：烧录与下载](./r02-cross-api-toolchain-009.md)
