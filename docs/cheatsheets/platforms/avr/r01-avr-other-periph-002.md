---
title: "其他 AVR 外设/寄存器速查表：Flash / Bootloader / SPM（ATmega1284P）"
description: "其他 AVR 外设/寄存器速查表：Flash / Bootloader / SPM；适用 ATmega1284P 与 Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / ATmega1284P / Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0"
sources:
  - "Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）"
  - "Microchip megaAVR 0-series Datasheet DS40002147 (ATmega4809)"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "其他 AVR Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# 其他 AVR 外设/寄存器速查表：Flash / Bootloader / SPM（ATmega1284P）

> **适用型号/版本**：其他 AVR（代表型号：ATmega1284P）｜ **SDK/工具链**：Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega1284P（其他 AVR）
- 芯片/内核：AVR 8-bit RISC 8–24 MHz
- 存储/SDK 版本：16–128 KB Flash，1–16 KB SRAM，0.5–4 KB EEPROM；Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0
- 文档版本：Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）
- 表型/平台组：外设/寄存器（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Flash / Bootloader / SPM**：关键寄存器/接口 SPMCSR / Boot 区 / 中断向量表；配置与用法：Bootloader 位于 Boot 区；应用通过串口/ISP 更新；可选 BOD 复位向量；易错/边界：SELFPRGEN 写 Flash；Boot 大小 fuse 配置；中断向量表重定位（IVSEL）。
2. **调试与编程接口** 寄存器组：ISP（SPI）/ JTAG（大容量 AVR）/ debugWIRE（部分）/ UPDI（megaAVR 0）；使用要点：ISP 6-pin；JTAG 4 线；debugWIRE 单线共用 RESET；UPDI 单线；限制条件：接口互斥/引脚复用；安全熔丝可能禁用某种接口；调试器与目标电压匹配；初始化前先确认外设时钟/引脚复用与复位值。
3. **跨平台工具链构建** — 配置入口 ESP-IDF idf.py / STM32CubeIDE+CMake / pico-sdk CMake / NCS west / avrdude+avr-gcc / Keil C51 / CCS / Linux 原生；构建系统、链接脚本、启动文件、库版本各不相同；统一用版本固定与 CI 可重复构建；边界条件：工具链版本与芯片支持包不匹配会报隐藏错误；交叉编译注意路径与大小写；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **看门狗**：关键寄存器/接口 WDTCSR（含 WDCE/WDE 写时序）；配置与用法：独立看门狗，超时复位；可配中断/系统复位模式；预分频 2k–1024k 周期；易错/边界：修改预分频需在 4 周期内同时置 WDCE/WDE；深睡/烧录可能复位。
5. **引脚变化中断/引脚复用** 寄存器组：PCINT / ADC / Timer / USART 共用；使用要点：ATmega328P 引脚少而复用密集；使用外设前查引脚功能表；限制条件：同时使用 I2C/ADC/GPIO 可能引脚冲突；UNO A4/A5 既是 ADC 又是 I2C；初始化前先确认外设时钟/引脚复用与复位值。
6. **模拟外设/内部资源** — 配置入口内部 1.1V 参考 / 温度传感器 / 振荡器校准；ADC 参考可选 AVCC/AREF/内部 1.1V；内部 RC 校准量与频率匹配；边界条件：内部参考/RC 精度有限；高温/电压变化影响；正式产品用外部晶振；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **USART0（/USART1 等）**：关键寄存器/接口 UCSR0A / UCSR0B / UCSR0C / UBRR0H/L / UDR0；配置与用法：异步/同步串口；波特率 = F_CPU/(16*(UBRR+1))（U2X 可 /8）；中断/DMA 无；易错/边界：波特率误差需 <2–3%；高波特率选 11.0592MHz 或启用 U2X；接收中断需读 UDR 清 RXC。
8. **GPIO 端口** 寄存器组：DDRx / PORTx / PINx（x=B/C/D 等）；使用要点：写 1 到 DDRx 设输出，PORTx 设电平；写 1 到 PINx 翻转输出；读 PINx 读引脚；限制条件：读-改-写指令对 PINx 影响特殊；外部 5V 逻辑；驱动大电流负载需外扩器件；初始化前先确认外设时钟/引脚复用与复位值。
9. **USB（ATmega32U4 等）** — 配置入口 USB 控制器寄存器（UDCON/UDINT/UEINT 等）/ LUFA；原生 USB 2.0 Full-Speed；CDC/HID/DFU；中断端点；边界条件：ATmega32U4 逻辑 5V；USB 供电/枚举/驱动；bootloader 与绘图/下载时序；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **模拟比较器 / 基准**：关键寄存器/接口 ACSR / DIDR1；配置与用法：比较 AIN0/AIN1；可触发定时器输入捕获/中断；ACIC 配置；易错/边界：输入共模范围；迟滞/噪声；可关闭比较器省电。
11. **跨平台 DMA/搬运** 寄存器组：ESP32 GDMA / STM32 DMA+DMAMUX / RP2040 DMA / nRF EasyDMA / AVR 无 DMA；使用要点：没有 DMA 的平台用中断/轮询或缓冲；有 DMA 的平台注意缓存一致性与通道映射；限制条件：软硬件迁移时不能假设有 DMA；用中断/缓冲区实现等价功能并测吞吐；初始化前先确认外设时钟/引脚复用与复位值。
12. **跨平台寄存器抽象** — 配置入口各平台 GPIO/PWM/ADC/TIMER/UART 寄存器命名/基址不同；建议用 HAL/SDK 抽象；对照外设寄存器需同时记录基址、位域、时钟使能、复用选择、复位状态；边界条件：直接照搬寄存器地址/位定义是移植失败主因；先查目标 TRM/Reference Manual 并做最小点灯验证；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| Flash / Bootloader / SPM | SPMCSR / Boot 区 / 中断向量表 | Bootloader 位于 Boot 区；应用通过串口/ISP 更新；可选 BOD 复位向量 | SELFPRGEN 写 Flash；Boot 大小 fuse 配置；中断向量表重定位（IVSEL） |
| 调试与编程接口 | ISP（SPI）/ JTAG（大容量 AVR）/ debugWIRE（部分）/ UPDI（megaAVR 0） | ISP 6-pin；JTAG 4 线；debugWIRE 单线共用 RESET；UPDI 单线 | 接口互斥/引脚复用；安全熔丝可能禁用某种接口；调试器与目标电压匹配 |
| 跨平台工具链构建 | ESP-IDF idf.py / STM32CubeIDE+CMake / pico-sdk CMake / NCS west / avrdude+avr-gcc / Keil C51 / CCS / Linux 原生 | 构建系统、链接脚本、启动文件、库版本各不相同；统一用版本固定与 CI 可重复构建 | 工具链版本与芯片支持包不匹配会报隐藏错误；交叉编译注意路径与大小写 |
| 看门狗 | WDTCSR（含 WDCE/WDE 写时序） | 独立看门狗，超时复位；可配中断/系统复位模式；预分频 2k–1024k 周期 | 修改预分频需在 4 周期内同时置 WDCE/WDE；深睡/烧录可能复位 |
| 引脚变化中断/引脚复用 | PCINT / ADC / Timer / USART 共用 | ATmega328P 引脚少而复用密集；使用外设前查引脚功能表 | 同时使用 I2C/ADC/GPIO 可能引脚冲突；UNO A4/A5 既是 ADC 又是 I2C |
| 模拟外设/内部资源 | 内部 1.1V 参考 / 温度传感器 / 振荡器校准 | ADC 参考可选 AVCC/AREF/内部 1.1V；内部 RC 校准量与频率匹配 | 内部参考/RC 精度有限；高温/电压变化影响；正式产品用外部晶振 |

## 命令 / 代码片段

```c
/* 其他 AVR 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
#include <avr/io.h>
#include <util/delay.h>
int main(void) {
    DDRB  |= (1 << DDB5);      // D13 / PB5 输出
    PORTB |= (1 << PB5);       // 高电平点亮（按板卡 LED 接法）
    TCCR0A = (1 << WGM00) | (1 << WGM01) | (1 << COM0A1);
    TCCR0B = (1 << CS01);      // 8 分频
    OCR0A  = 128;              // 约 50% 占空比
    // 备注：Flash / Bootloader / SPM；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立其他 AVR「Flash / Bootloader / SPM」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ATmega1284P 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：SELFPRGEN 写 Flash；Boot 大小 fuse 配置；中断向量表重定位（IVSEL）。
- 边界条件：接口互斥/引脚复用；安全熔丝可能禁用某种接口；调试器与目标电压匹配。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以其他 AVR 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega32U4 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「Flash / Bootloader / SPM」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Flash / Bootloader / SPM」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）
- Microchip megaAVR 0-series Datasheet DS40002147 (ATmega4809)
- Microchip AVR Instruction Set Manual DS40002198
- 其他 AVR Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-avr-other-periph-008](./r01-avr-other-periph-008.md)

---

**上一篇**：[其他 AVR 外设/寄存器速查表：Timer0 / Timer1 / Timer2（ATmega](./r01-avr-other-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 外设/寄存器速查表：调试与编程接口（ATmega4809 (megaAVR 0-s](./r01-avr-other-periph-003.md)
