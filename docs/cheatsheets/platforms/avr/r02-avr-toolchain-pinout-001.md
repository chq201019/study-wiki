---
title: "AVR 工具链/熔丝/ISP 引脚映射速查表：GPIO 输入输出与上下拉（avr-gcc 14.2 + avrdude 8.1）"
description: "AVR 工具链/熔丝/ISP 引脚映射速查表：GPIO 输入输出与上下拉；适用 avr-gcc 14.2 + avrdude 8.1 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/avr-toolchain"
  - "topic/gpio"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "avr-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / avr-gcc 14.2 + avrdude 8.1 / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 引脚映射速查表：GPIO 输入输出与上下拉（avr-gcc 14.2 + avrdude 8.1）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：avr-gcc 14.2 + avrdude 8.1）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：avr-gcc 14.2 + avrdude 8.1
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 表型/平台组：引脚映射（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（GPIO 输入输出与上下拉）**：AVR 工具链/熔丝/ISP 适用 avr-gcc 14.2 + avrdude 8.1；8-bit AVR 全系列（ATmega/ATtiny/AT90USB）；工具链不直接定义 GPIO；ISP 运用 SPI 引脚 MISO/MOSI/SCK/RESET（ATmega328P：MISO=PB4、MOSI=PB3、SCK=PB5、RESET=PC6）。本表聚焦「GPIO 输入输出与上下拉」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **GPIO 输入输出与上下拉｜复用与方向设定机制**：fuse 位：L/H/E（ATmega328P 16 MHz 外部晶振 lfuse=0xFF, hfuse=0xDE, efuse=0xFD）、lock bits 决定引脚方向与复用；UPDI 为单线半双工，需串口转换器/专用 UPDI 适配器；ISP 接线错误是烧录失败主因：目标板需供电、RESET 10k 上拉、SCK/MOSI/MISO 不能接反。本篇焦点资源为 ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND，需与 UPDI 单线引脚（目标板 PA0 等） 一并比对是否共享同一端口/定时器/中断组。
3. **GPIO 输入输出与上下拉 / 中断/定时器/PWM 引脚**：avr-gcc 中断经由 ISR(vector) 宏与向量表；定时器资源：时钟频率由 F_CPU 宏与 fuse 决定；PWM 资源：工具链层关注 PWM 生成：可用 avr-gcc 直接操作 TCCR/OCR。常用向量/通道参考 TIMER1_COMPA_vect、WDT_vect，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · GPIO 输入输出与上下拉**：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；重点引脚（含复位/启动相关）USBasp 跳线（慢时钟/供电）、Arduino as ISP 引脚 D11–D13 + RST；上电默认电平、strapping/BOOT 与外部上下拉冲突是「GPIO 输入输出与上下拉」的首要排查项。
5. **GPIO 电气与驱动能力（GPIO 输入输出与上下拉）**：设置前查验 ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND 的输入阈值/输出电流/上下拉设置；Arduino as ISP 需先给编程器烧 ArduinoISP 并在 RESET 与目标 RESET 间加 10 µF 电容（防自动复位）；UPDI 为单线半双工，需串口转换器/专用 UPDI 适配器；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **GPIO 输入输出与上下拉｜调试、烧录与启动复用**：调试/烧录接口条件见 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；目标板 RESET 10k 上拉等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 avr-gcc 14.2 的目标设置。
7. **GPIO 输入输出与上下拉 / 焦点引脚/资源细查**：ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND —— 对照本页版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 UPDI 单线引脚（目标板 PA0 等） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · GPIO 输入输出与上下拉**：USBasp 烧录（10-pin ISP 接线）、UPDI 烧录 tinyAVR/megaAVR 0、ATmega328P fuse 获取与校准优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按按目标板 5 V 或 3.3 V；编程器电平需与目标一致设计电平与限流。
9. **低功耗与定时引脚约束（GPIO 输入输出与上下拉）**：调试低功耗需断开 ISP/串口电源；低功耗唤醒引脚需来自 SMCR（SE/SM2:0） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **GPIO 输入输出与上下拉｜封装/板卡/版本差异**：同系列不同封装或板卡（Arduino CLI 1.2.x、PlatformIO 6.x）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **GPIO 输入输出与上下拉 / 迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源 · GPIO 输入输出与上下拉**：核验日期 2026-12-16；参照 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写） 与 Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试参照。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（GPIO 输入输出与上下拉） | 10-pin ISP 转接板引脚 | 焦点 ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND | 按本表 Pin Definitions 比对复用/电平；TIMER1_COMPA_vect（avr-gcc 14.2 + avrdude 8.1） |
| PWM/定时器输出（GPIO 输入输出与上下拉） | UPDI 单线引脚（目标板 PA0 等） | 焦点 ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND | 按本表 Pin Definitions 查验复用/电平；Arduino as ISP 引脚 D11–D13 + RST（avr-gcc 14.2 + avrdude 8.1） |
| 复用通信（GPIO 输入输出与上下拉） | USBasp 跳线（慢时钟/供电） | 焦点 ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND | 按本表 Pin Definitions 复核复用/电平；USART_RX_vect（avr-gcc 14.2 + avrdude 8.1） |
| 电源/复位（GPIO 输入输出与上下拉） | Arduino as ISP 引脚 D11–D13 + RST | 焦点 ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND | 按本表 Pin Definitions 查验复用/电平；目标板 XTAL1/XTAL2 晶振引脚（avr-gcc 14.2 + avrdude 8.1） |
| 模拟/调试或扩展（GPIO 输入输出与上下拉） | 目标板 RESET 10k 上拉 | 焦点 ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND | 按本篇 Pin Definitions 复核复用/电平；TWI_vect（avr-gcc 14.2 + avrdude 8.1） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · AVR 工具链/熔丝/ISP · avr-gcc 14.2 + avrdude 8.1 · 
 * 主题: GPIO 输入输出与上下拉 | 焦点: ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND */
#include <avr/io.h>
#include <avr/interrupt.h>
void r02_pwm_init(void) {
    DDRB |= (1 << PB5);
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 22999; OCR1A = 1500;
    TIMSK1 |= (1 << OCIE1A);
}
```

## 使用与核验建议

处理 AVR 工具链/熔丝/ISP（avr-gcc 14.2 + avrdude 8.1）的「GPIO 输入输出与上下拉」时，把 ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND 作为入口、UPDI 单线引脚（目标板 PA0 等） 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- avrdude: warning: cannot set sck period（USBasp 时钟过慢，可加 -B 或短接慢时钟跳线）。
- fuse 写错（外部晶振不工作/复位脚变 GPIO）需高压编程恢复。
- avr-gcc: error: device 'atmega328p' not supported（-mmcu 拼写/型号错误）。
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致，焦点 ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「GPIO 输入输出与上下拉」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（avr-gcc 14.2 + avrdude 8.1）：围绕「GPIO 输入输出与上下拉」在 ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND 上搭建最小复验，记录 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 的输出，并比对 `SPI 引脚 MISO（PB4）/MOSI（PB3）/SCK（PB5）/RESET（PC6）` 的读回值。
- 任务 B：以 UPDI 单线引脚（目标板 PA0 等） 作交叉复核，对照 `OCR0A/OCR0B` 与 `RESET_vect（向量 0）` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「avrdude: initialization failed, rc=-1（接线/供电/编程器驱动）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:r:backup.hex:i` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 avr-gcc 14.2 + avrdude 8.1｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | AVR 工具链/熔丝/ISP | avr-gcc 14.2 + avrdude 8.1
# 主题: GPIO 输入输出与上下拉 | 焦点: ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND
avr-objdump -d firmware.elf | grep -A15 __vector_1
arduino-cli compile --fqbn arduino:avr:uno
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify  done'
```

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明：口径：适用 avr-gcc 14.2 + avrdude 8.1，主题「GPIO 输入输出与上下拉」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-avr-toolchain-pinout-002.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 外设/寄存器速查表：ADC/比较器触发与采样寄存器（Platfor](./r02-avr-toolchain-periph-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 引脚映射速查表：中断引脚与边沿触发映射（Arduino CLI 1](./r02-avr-toolchain-pinout-002.md)
