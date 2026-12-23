---
title: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：引脚变化中断/引脚复用（Arduino UNO / Nano / Mega / Pro Micro）"
description: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：引脚变化中断/引脚复用；适用 Arduino UNO / Nano / Mega / Pro Micro 与 avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / Arduino UNO / Nano / Mega / Pro Micro / avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x"
sources:
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "avrdude 8.0 Manual（配置、fuse 读写、ISP 参数）"
  - "Arduino AVR Core 1.8.6 & Arduino CLI 1.x Documentation"
  - "AVR 工具链/熔丝/ISP Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 外设/寄存器速查表：引脚变化中断/引脚复用（Arduino UNO / Nano / Mega / Pro Micro）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表型号：Arduino UNO / Nano / Mega / Pro Micro）｜ **SDK/工具链**：avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Arduino UNO / Nano / Mega / Pro Micro（AVR 工具链/熔丝/ISP）
- 芯片/内核：AVR 8-bit RISC（统一 avr-gcc/avrdude 工具链）
- 存储/SDK 版本：按目标 MCU 型号（Flash/SRAM/EEPROM 与 fuse 位不同）；avr-gcc 7.3.0 (Arduino) / avr-gcc 12+ (Microchip) / avrdude 8.0 / Arduino CLI 1.x
- 文档版本：Microchip AVR Instruction Set Manual DS40002198
- 表型/平台组：外设/寄存器（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **引脚变化中断/引脚复用**：关键寄存器/接口 PCINT / ADC / Timer / USART 共用；配置与用法：ATmega328P 引脚少而复用密集；使用外设前查引脚功能表；易错/边界：同时使用 I2C/ADC/GPIO 可能引脚冲突；UNO A4/A5 既是 ADC 又是 I2C。
2. **模拟比较器 / 基准** 寄存器组：ACSR / DIDR1；使用要点：比较 AIN0/AIN1；可触发定时器输入捕获/中断；ACIC 配置；限制条件：输入共模范围；迟滞/噪声；可关闭比较器省电；初始化前先确认外设时钟/引脚复用与复位值。
3. **睡眠模式** — 配置入口 SMCR（SE/SM2–0）；sleep_mode/sleep_cpu；Idle / ADC noise reduction / Power-down / Standby / Power-save；定时器/外部中断唤醒；边界条件：进入睡眠前关闭未用外设/ADC；看门狗可能继续运行；唤醒源与时钟；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **USART0（/USART1 等）**：关键寄存器/接口 UCSR0A / UCSR0B / UCSR0C / UBRR0H/L / UDR0；配置与用法：异步/同步串口；波特率 = F_CPU/(16*(UBRR+1))（U2X 可 /8）；中断/DMA 无；易错/边界：波特率误差需 <2–3%；高波特率选 11.0592MHz 或启用 U2X；接收中断需读 UDR 清 RXC。
5. **跨平台工具链构建** 寄存器组：ESP-IDF idf.py / STM32CubeIDE+CMake / pico-sdk CMake / NCS west / avrdude+avr-gcc / Keil C51 / CCS / Linux 原生；使用要点：构建系统、链接脚本、启动文件、库版本各不相同；统一用版本固定与 CI 可重复构建；限制条件：工具链版本与芯片支持包不匹配会报隐藏错误；交叉编译注意路径与大小写；初始化前先确认外设时钟/引脚复用与复位值。
6. **Flash / Bootloader / SPM** — 配置入口 SPMCSR / Boot 区 / 中断向量表；Bootloader 位于 Boot 区；应用通过串口/ISP 更新；可选 BOD 复位向量；边界条件：SELFPRGEN 写 Flash；Boot 大小 fuse 配置；中断向量表重定位（IVSEL）；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **看门狗**：关键寄存器/接口 WDTCSR（含 WDCE/WDE 写时序）；配置与用法：独立看门狗，超时复位；可配中断/系统复位模式；预分频 2k–1024k 周期；易错/边界：修改预分频需在 4 周期内同时置 WDCE/WDE；深睡/烧录可能复位。
8. **SPI** 寄存器组：SPCR / SPSR / SPDR；使用要点：主机/从机；CPOL/CPHA；时钟分频 /2–/128；传输完成标志 SPIF；限制条件：SS 引脚作从机片选或主机冲突需配置 DDR；高速长线信号完整性；SPDR 读写需按序；初始化前先确认外设时钟/引脚复用与复位值。
9. **跨平台时钟树** — 配置入口 PLL/分频器/门控寄存器各不相同；时钟决定 UART/PWM/Timer 精度；迁移时先配置时钟树再配外设；使用 CubeMX/ESP-IDF menuconfig/设备树 clock 节点；边界条件：忘记使能外设时钟、忘记等 PLL lock、Flash latency 未调整是常见初始化失败原因；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **GPIO 端口**：关键寄存器/接口 DDRx / PORTx / PINx（x=B/C/D 等）；配置与用法：写 1 到 DDRx 设输出，PORTx 设电平；写 1 到 PINx 翻转输出；读 PINx 读引脚；易错/边界：读-改-写指令对 PINx 影响特殊；外部 5V 逻辑；驱动大电流负载需外扩器件。
11. **调试与编程接口** 寄存器组：ISP（SPI）/ JTAG（大容量 AVR）/ debugWIRE（部分）/ UPDI（megaAVR 0）；使用要点：ISP 6-pin；JTAG 4 线；debugWIRE 单线共用 RESET；UPDI 单线；限制条件：接口互斥/引脚复用；安全熔丝可能禁用某种接口；调试器与目标电压匹配；初始化前先确认外设时钟/引脚复用与复位值。
12. **ADC** — 配置入口 ADMUX / ADCSRA / ADCSRB / ADCH / ADCL / DIDR0；10-bit SAR；通道选择 REFS0/1 与 MUX；预分频 2–128；首次转换需 25 ADC 周期；边界条件：ADC 时钟建议 50–200kHz；AVCC 去耦；高阻信号源需足够采样时间；DIDR 关闭数字输入；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 引脚变化中断/引脚复用 | PCINT / ADC / Timer / USART 共用 | ATmega328P 引脚少而复用密集；使用外设前查引脚功能表 | 同时使用 I2C/ADC/GPIO 可能引脚冲突；UNO A4/A5 既是 ADC 又是 I2C |
| 模拟比较器 / 基准 | ACSR / DIDR1 | 比较 AIN0/AIN1；可触发定时器输入捕获/中断；ACIC 配置 | 输入共模范围；迟滞/噪声；可关闭比较器省电 |
| 睡眠模式 | SMCR（SE/SM2–0）；sleep_mode/sleep_cpu | Idle / ADC noise reduction / Power-down / Standby / Power-save；定时器/外部中断唤醒 | 进入睡眠前关闭未用外设/ADC；看门狗可能继续运行；唤醒源与时钟 |
| USART0（/USART1 等） | UCSR0A / UCSR0B / UCSR0C / UBRR0H/L / UDR0 | 异步/同步串口；波特率 = F_CPU/(16*(UBRR+1))（U2X 可 /8）；中断/DMA 无 | 波特率误差需 <2–3%；高波特率选 11.0592MHz 或启用 U2X；接收中断需读 UDR 清 RXC |
| 跨平台工具链构建 | ESP-IDF idf.py / STM32CubeIDE+CMake / pico-sdk CMake / NCS west / avrdude+avr-gcc / Keil C51 / CCS / Linux 原生 | 构建系统、链接脚本、启动文件、库版本各不相同；统一用版本固定与 CI 可重复构建 | 工具链版本与芯片支持包不匹配会报隐藏错误；交叉编译注意路径与大小写 |
| Flash / Bootloader / SPM | SPMCSR / Boot 区 / 中断向量表 | Bootloader 位于 Boot 区；应用通过串口/ISP 更新；可选 BOD 复位向量 | SELFPRGEN 写 Flash；Boot 大小 fuse 配置；中断向量表重定位（IVSEL） |

## 命令 / 代码片段

```c
/* AVR 工具链/熔丝/ISP 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
#include <avr/io.h>
#include <util/delay.h>
int main(void) {
    DDRB  |= (1 << DDB5);      // D13 / PB5 输出
    PORTB |= (1 << PB5);       // 高电平点亮（按板卡 LED 接法）
    TCCR0A = (1 << WGM00) | (1 << WGM01) | (1 << COM0A1);
    TCCR0B = (1 << CS01);      // 8 分频
    OCR0A  = 128;              // 约 50% 占空比
    // 备注：引脚变化中断/引脚复用；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：AVR 工具链/熔丝/ISP 的「引脚变化中断/引脚复用」往往牵涉时钟、复用与电平三处约束，Arduino UNO / Nano / Mega / Pro Micro 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：同时使用 I2C/ADC/GPIO 可能引脚冲突；UNO A4/A5 既是 ADC 又是 I2C。
- 边界条件：输入共模范围；迟滞/噪声；可关闭比较器省电。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 AVR 工具链/熔丝/ISP 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「引脚变化中断/引脚复用」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「引脚变化中断/引脚复用」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip AVR Instruction Set Manual DS40002198
- avrdude 8.0 Manual（配置、fuse 读写、ISP 参数）
- Arduino AVR Core 1.8.6 & Arduino CLI 1.x Documentation
- AVR 工具链/熔丝/ISP Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-avr-toolchain-periph-003](./r01-avr-toolchain-periph-003.md)

---

**上一篇**：[AVR 工具链/熔丝/ISP 外设/寄存器速查表：调试与编程接口（ATmega328P / AT](./r01-avr-toolchain-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AVR 工具链/熔丝/ISP 外设/寄存器速查表：睡眠模式（ATmega328P / ATmeg](./r01-avr-toolchain-periph-005.md)
