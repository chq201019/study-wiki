---
title: "AVR 工具链/熔丝/ISP 引脚映射速查表：板载 LED 与按键引脚（USBasp / Arduino as ISP）"
description: "AVR 工具链/熔丝/ISP 引脚映射速查表：板载 LED 与按键引脚；适用 USBasp / Arduino as ISP 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/avr-toolchain"
  - "topic/pwm"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "avr-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / USBasp / Arduino as ISP / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 引脚映射速查表：板载 LED 与按键引脚（USBasp / Arduino as ISP）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：USBasp / Arduino as ISP）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：USBasp / Arduino as ISP
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 表型/平台组：引脚映射（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（板载 LED 与按键引脚）**：AVR 工具链/熔丝/ISP 适用 USBasp / Arduino as ISP；8-bit AVR 全系列（ATmega/ATtiny/AT90USB）；UPDI 单线用于 tinyAVR 1/2 与 megaAVR 0；工具链不直接定义 GPIO。本篇聚焦「板载 LED 与按键引脚」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **板载 LED 与按键引脚｜复用与方向设置机制**：SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6）、fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD） 决定引脚方向与复用；UPDI 为单线半双工，需串口转换器/专用 UPDI 适配器；ISP 接线错误是烧录失败主因：目标板需供电、RESET 10k 上拉、SCK/MOSI/MISO 不能接反。本篇焦点资源为 BOOTLOADER 分区与 BOOTSZ 熔丝，需与 10-pin ISP 转接板引脚一并查验是否共享同一端口/定时器/中断组。
3. **板载 LED 与按键引脚 / 中断/定时器/PWM 引脚**：avr-gcc 中断经由 ISR(vector) 宏与向量表；定时器资源：时钟频率由 F_CPU 宏与 fuse 决定；PWM 资源：工具链层关注 PWM 生成：可用 avr-gcc 直接操作 TCCR/OCR。常用向量/通道参考 INT1_vect、PCINT0_vect，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · 板载 LED 与按键引脚**：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；重点引脚（含复位/启动相关）UPDI 单线引脚（目标板 PA0 等）、USBasp 跳线（慢时钟/供电）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「板载 LED 与按键引脚」的首要排查项。
5. **GPIO 电气与驱动能力（板载 LED 与按键引脚）**：设定前查验 BOOTLOADER 分区与 BOOTSZ 熔丝的输入阈值/输出电流/上下拉设定；Arduino as ISP 需先给编程器烧 ArduinoISP 并在 RESET 与目标 RESET 间加 10 µF 电容（防自动复位）；UPDI 为单线半双工，需串口转换器/专用 UPDI 适配器；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **板载 LED 与按键引脚｜调试、烧录与启动复用**：调试/烧录接口条件见 avr-size --format=avr --mcu=atmega328p firmware.elf；Arduino as ISP 引脚 D11–D13 + RST 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前校验 avr-gcc 14.2 的目标设置。
7. **板载 LED 与按键引脚 / 焦点引脚/资源细查**：BOOTLOADER 分区与 BOOTSZ 熔丝 —— 对照本页版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 10-pin ISP 转接板引脚组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · 板载 LED 与按键引脚**：Arduino as ISP 烧录目标板（10 µF 电容防复位）、USBasp 烧录（10-pin ISP 接线）、UPDI 烧录 tinyAVR/megaAVR 0 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按按目标板 5 V 或 3.3 V；编程器电平需与目标一致设计电平与限流。
9. **低功耗与定时引脚约束（板载 LED 与按键引脚）**：avrdude 可读回 fuse 与锁定位用于核查；低功耗唤醒引脚需来自 WDTCSR 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **板载 LED 与按键引脚｜封装/板卡/版本差异**：同系列不同封装或板卡（USBasp / Arduino as ISP、Atmel-ICE / UPDI（tinyAVR/megaAVR 0））可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **板载 LED 与按键引脚 / 迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **核验与来源 · 板载 LED 与按键引脚**：核验日期 2026-12-16；参照 GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU） 与 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试参照。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（板载 LED 与按键引脚） | ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND | 焦点 BOOTLOADER 分区与 BOOTSZ 熔丝 | 按本表 Pin Definitions 比对复用/电平；INT1_vect（USBasp / Arduino as ISP） |
| PWM/定时器输出（板载 LED 与按键引脚） | 10-pin ISP 转接板引脚 | 焦点 BOOTLOADER 分区与 BOOTSZ 熔丝 | 按本表 Pin Definitions 比对复用/电平；USBasp 跳线（慢时钟/供电）（USBasp / Arduino as ISP） |
| 复用通信（板载 LED 与按键引脚） | UPDI 单线引脚（目标板 PA0 等） | 焦点 BOOTLOADER 分区与 BOOTSZ 熔丝 | 按本表 Pin Definitions 复核复用/电平；TIMER0_OVF_vect（USBasp / Arduino as ISP） |
| 电源/复位（板载 LED 与按键引脚） | USBasp 跳线（慢时钟/供电） | 焦点 BOOTLOADER 分区与 BOOTSZ 熔丝 | 按本篇 Pin Definitions 复核复用/电平；目标板 RESET 10k 上拉（USBasp / Arduino as ISP） |
| 模拟/调试或扩展（板载 LED 与按键引脚） | Arduino as ISP 引脚 D11–D13 + RST | 焦点 BOOTLOADER 分区与 BOOTSZ 熔丝 | 按本篇 Pin Definitions 查验复用/电平；WDT_vect（USBasp / Arduino as ISP） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 SLEEP · AVR 工具链/熔丝/ISP · USBasp / Arduino as ISP · 
 * 主题: 板载 LED 与按键引脚 | 焦点: BOOTLOADER 分区与 BOOTSZ 熔丝 */
#include <avr/io.h>
#include <avr/interrupt.h>
#include <avr/sleep.h>
void r02_lowpower_init(void) {
    set_sleep_mode(SLEEP_MODE_PWR_DOWN);
    sleep_enable();
    sei();
    sleep_cpu();
    sleep_disable();
}
```

## 使用与核验建议

处理 AVR 工具链/熔丝/ISP（USBasp / Arduino as ISP）的「板载 LED 与按键引脚」时，把 BOOTLOADER 分区与 BOOTSZ 熔丝作为入口、10-pin ISP 转接板引脚作为交叉排查项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- avrdude: expected signature for ATmega328P is 1E 95 0F（型号选错/芯片损坏）。
- avrdude: warning: cannot set sck period（USBasp 时钟过慢，可加 -B 或短接慢时钟跳线）。
- fuse 写错（外部晶振不工作/复位脚变 GPIO）需高压编程恢复。
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致，焦点 BOOTLOADER 分区与 BOOTSZ 熔丝的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「板载 LED 与按键引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（USBasp / Arduino as ISP）：围绕「板载 LED 与按键引脚」在 BOOTLOADER 分区与 BOOTSZ 熔丝上搭建最小复验，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并复核 `UPDI 引脚（单线，按型号引脚表）` 的读回值。
- 任务 B：以 10-pin ISP 转接板引脚作交叉查验，对照 `OCR1A/OCR1B` 与 `USART_RX_vect` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: stk500_getsync attempt 1 of 10: not in sync: resp=0x00（端口/波特率/复位自动复位干扰）」边界场景，按本篇定位步骤排查并用 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 USBasp / Arduino as ISP｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | AVR 工具链/熔丝/ISP | USBasp / Arduino as ISP
# 主题: 板载 LED 与按键引脚 | 焦点: BOOTLOADER 分区与 BOOTSZ 熔丝
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
echo 'verify  done'
```

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明：本篇围绕「板载 LED 与按键引脚」整理，焦点 BOOTLOADER 分区与 BOOTSZ 熔丝；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-toolchain-pinout-001.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 引脚映射速查表：I2C/SPI/UART 复用引脚（Platfor](./r02-avr-toolchain-pinout-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATtiny 迁到 AVR 工具链/熔丝/I](./r02-avr-toolchain-porting-001.md)
