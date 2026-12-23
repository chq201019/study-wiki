---
title: "ATmega328P 外设/寄存器速查表：Fuse / Lock（ATmega328P-PU (Arduino UNO R3)）"
description: "ATmega328P 外设/寄存器速查表：Fuse / Lock；适用 ATmega328P-PU (Arduino UNO R3) 与 Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328P-PU (Arduino UNO R3) / Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0"
sources:
  - "Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC"
  - "Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATmega328P Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ATmega328P 外设/寄存器速查表：Fuse / Lock（ATmega328P-PU (Arduino UNO R3)）

> **适用型号/版本**：ATmega328P（代表型号：ATmega328P-PU (Arduino UNO R3)）｜ **SDK/工具链**：Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega328P-PU (Arduino UNO R3)（ATmega328P）
- 芯片/内核：AVR 8-bit RISC，16 MHz（5V）/ 8 MHz（3.3V）
- 存储/SDK 版本：32 KB Flash，2 KB SRAM，1 KB EEPROM；Arduino AVR Core 1.8.6 / avr-gcc 7.3.0 / Microchip Studio 7.0
- 文档版本：Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- 表型/平台组：外设/寄存器（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Fuse / Lock**：关键寄存器/接口 LOW / HIGH / EXTENDED fuse；Lock bits；配置与用法：CKDIV8、CKOUT、SUT、CKSEL、BOOTRST、BOOTSZ、EESAVE、WDTON、RSTDISBL、DWEN、SPIEN；易错/边界：误烧 RSTDISBL/DWEN 会导致 ISP 失效需高压编程；先读备份并核对熔丝计算器。
2. **跨平台调试接口** 寄存器组：SWD（STM32/nRF/RP2040）/ JTAG / SBW（MSP430）/ ISP（AVR/8051）/ UART console+SSH（Linux）；使用要点：调试器/烧录器（ST-LINK、J-Link、CMSIS-DAP、nrfjprog、CCS、OpenOCD、probe-rs）对应不同目标；限制条件：接线错误/目标供电/复位/APPROTECT/RDP 都会导致无法连接；准备恢复/擦除手段；初始化前先确认外设时钟/引脚复用与复位值。
3. **调试与编程接口** — 配置入口 ISP（SPI）/ JTAG（大容量 AVR）/ debugWIRE（部分）/ UPDI（megaAVR 0）；ISP 6-pin；JTAG 4 线；debugWIRE 单线共用 RESET；UPDI 单线；边界条件：接口互斥/引脚复用；安全熔丝可能禁用某种接口；调试器与目标电压匹配；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **模拟比较器 / 基准**：关键寄存器/接口 ACSR / DIDR1；配置与用法：比较 AIN0/AIN1；可触发定时器输入捕获/中断；ACIC 配置；易错/边界：输入共模范围；迟滞/噪声；可关闭比较器省电。
5. **跨平台寄存器抽象** 寄存器组：各平台 GPIO/PWM/ADC/TIMER/UART 寄存器命名/基址不同；建议用 HAL/SDK 抽象；使用要点：对照外设寄存器需同时记录基址、位域、时钟使能、复用选择、复位状态；限制条件：直接照搬寄存器地址/位定义是移植失败主因；先查目标 TRM/Reference Manual 并做最小点灯验证；初始化前先确认外设时钟/引脚复用与复位值。
6. **跨平台时钟树** — 配置入口 PLL/分频器/门控寄存器各不相同；时钟决定 UART/PWM/Timer 精度；迁移时先配置时钟树再配外设；使用 CubeMX/ESP-IDF menuconfig/设备树 clock 节点；边界条件：忘记使能外设时钟、忘记等 PLL lock、Flash latency 未调整是常见初始化失败原因；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **EEPROM**：关键寄存器/接口 EEARH/L / EEDR / EECR（EERE/EEPE/EEMPE/EERIE）；配置与用法：按字节读写；写前等待 EEPE=0；可中断/轮询；寿命约 10 万次；易错/边界：写期间 CPU 停顿约 3.3ms（按型号）；掉电保护需软件校验。
8. **USB（ATmega32U4 等）** 寄存器组：USB 控制器寄存器（UDCON/UDINT/UEINT 等）/ LUFA；使用要点：原生 USB 2.0 Full-Speed；CDC/HID/DFU；中断端点；限制条件：ATmega32U4 逻辑 5V；USB 供电/枚举/驱动；bootloader 与绘图/下载时序；初始化前先确认外设时钟/引脚复用与复位值。
9. **跨平台工具链构建** — 配置入口 ESP-IDF idf.py / STM32CubeIDE+CMake / pico-sdk CMake / NCS west / avrdude+avr-gcc / Keil C51 / CCS / Linux 原生；构建系统、链接脚本、启动文件、库版本各不相同；统一用版本固定与 CI 可重复构建；边界条件：工具链版本与芯片支持包不匹配会报隐藏错误；交叉编译注意路径与大小写；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **跨平台低功耗**：关键寄存器/接口 ESP32 RTC/deep-sleep；STM32 Sleep/Stop/Standby；RP2040 dormant；nRF System OFF；AVR power-down；MSP430 LPM；Linux suspend；配置与用法：低功耗模式可关闭的时钟/内存域不同；唤醒源与恢复时间不同；易错/边界：外设漏电（上拉/未用引脚/稳压器）常比 MCU 本身耗电大；必须实测 µA 级电流。
11. **引脚变化中断/引脚复用** 寄存器组：PCINT / ADC / Timer / USART 共用；使用要点：ATmega328P 引脚少而复用密集；使用外设前查引脚功能表；限制条件：同时使用 I2C/ADC/GPIO 可能引脚冲突；UNO A4/A5 既是 ADC 又是 I2C；初始化前先确认外设时钟/引脚复用与复位值。
12. **跨平台 Flash/NVS** — 配置入口 ESP32 NVS/partition；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash；nRF NVS/settings；AVR EEPROM；FRAM；Flash 需擦除/写保护/掉电保护；EEPROM/FRAM 可字节写但寿命/容量不同；边界条件：Flash 写期间可能阻塞取指（XIP）；掉电保护与版本化数据结构是量产必备；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| Fuse / Lock | LOW / HIGH / EXTENDED fuse；Lock bits | CKDIV8、CKOUT、SUT、CKSEL、BOOTRST、BOOTSZ、EESAVE、WDTON、RSTDISBL、DWEN、SPIEN | 误烧 RSTDISBL/DWEN 会导致 ISP 失效需高压编程；先读备份并核对熔丝计算器 |
| 跨平台调试接口 | SWD（STM32/nRF/RP2040）/ JTAG / SBW（MSP430）/ ISP（AVR/8051）/ UART console+SSH（Linux） | 调试器/烧录器（ST-LINK、J-Link、CMSIS-DAP、nrfjprog、CCS、OpenOCD、probe-rs）对应不同目标 | 接线错误/目标供电/复位/APPROTECT/RDP 都会导致无法连接；准备恢复/擦除手段 |
| 调试与编程接口 | ISP（SPI）/ JTAG（大容量 AVR）/ debugWIRE（部分）/ UPDI（megaAVR 0） | ISP 6-pin；JTAG 4 线；debugWIRE 单线共用 RESET；UPDI 单线 | 接口互斥/引脚复用；安全熔丝可能禁用某种接口；调试器与目标电压匹配 |
| 模拟比较器 / 基准 | ACSR / DIDR1 | 比较 AIN0/AIN1；可触发定时器输入捕获/中断；ACIC 配置 | 输入共模范围；迟滞/噪声；可关闭比较器省电 |
| 跨平台寄存器抽象 | 各平台 GPIO/PWM/ADC/TIMER/UART 寄存器命名/基址不同；建议用 HAL/SDK 抽象 | 对照外设寄存器需同时记录基址、位域、时钟使能、复用选择、复位状态 | 直接照搬寄存器地址/位定义是移植失败主因；先查目标 TRM/Reference Manual 并做最小点灯验证 |
| 跨平台时钟树 | PLL/分频器/门控寄存器各不相同；时钟决定 UART/PWM/Timer 精度 | 迁移时先配置时钟树再配外设；使用 CubeMX/ESP-IDF menuconfig/设备树 clock 节点 | 忘记使能外设时钟、忘记等 PLL lock、Flash latency 未调整是常见初始化失败原因 |

## 命令 / 代码片段

```c
/* ATmega328P 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
#include <avr/io.h>
#include <util/delay.h>
int main(void) {
    DDRB  |= (1 << DDB5);      // D13 / PB5 输出
    PORTB |= (1 << PB5);       // 高电平点亮（按板卡 LED 接法）
    TCCR0A = (1 << WGM00) | (1 << WGM01) | (1 << COM0A1);
    TCCR0B = (1 << CS01);      // 8 分频
    OCR0A  = 128;              // 约 50% 占空比
    // 备注：Fuse / Lock；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

排查 ATmega328P 的「Fuse / Lock」问题时，先对照本表确认 ATmega328P-PU (Arduino UNO R3) 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：误烧 RSTDISBL/DWEN 会导致 ISP 失效需高压编程；先读备份并核对熔丝计算器。
- 边界条件：接线错误/目标供电/复位/APPROTECT/RDP 都会导致无法连接；准备恢复/擦除手段。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATmega328P 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega32U4 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「Fuse / Lock」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Fuse / Lock」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061B (2018), I/O Ports / Timers / USART / ADC
- Arduino UNO R3 Schematic Rev 3 & Arduino AVR Core 1.8.6 Reference
- Microchip AVR Instruction Set Manual DS40002198
- ATmega328P Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-atmega328p-periph-004](./r01-atmega328p-periph-004.md)

---

**上一篇**：[ATmega328P 外设/寄存器速查表：模拟比较器 / 基准（ATmega328PB · R0](./r01-atmega328p-periph-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATmega328P 外设/寄存器速查表：EEPROM（ATmega328P-AU (Ardui](./r01-atmega328p-periph-006.md)
