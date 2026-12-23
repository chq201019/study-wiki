---
title: "ATtiny 外设/寄存器速查表：跨平台低功耗（ATtiny84）"
description: "ATtiny 外设/寄存器速查表：跨平台低功耗；适用 ATtiny84 与 Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny84 / Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）"
  - "Microchip ATtiny1614 Datasheet DS40002214 & tinyAVR 1-series Manual"
  - "Microchip AVR Instruction Set Manual DS40002198"
  - "ATtiny Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# ATtiny 外设/寄存器速查表：跨平台低功耗（ATtiny84）

> **适用型号/版本**：ATtiny（代表型号：ATtiny84）｜ **SDK/工具链**：Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny84（ATtiny）
- 芯片/内核：AVR 8-bit RISC 1–20 MHz
- 存储/SDK 版本：512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM；Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- 表型/平台组：外设/寄存器（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **跨平台低功耗**：关键寄存器/接口 ESP32 RTC/deep-sleep；STM32 Sleep/Stop/Standby；RP2040 dormant；nRF System OFF；AVR power-down；MSP430 LPM；Linux suspend；配置与用法：低功耗模式可关闭的时钟/内存域不同；唤醒源与恢复时间不同；易错/边界：外设漏电（上拉/未用引脚/稳压器）常比 MCU 本身耗电大；必须实测 µA 级电流。
2. **TWI（I2C）** 寄存器组：TWBR / TWSR / TWAR / TWDR / TWCR；状态码 0x08/0x18/0x40/0x20 等；使用要点：硬件 TWI 主机/从机；100k/400k；START/STOP/ACK 由 TWCR 控制；状态机处理；限制条件：需外部上拉；总线挂死恢复；状态码判断不完整导致死循环；初始化前先确认外设时钟/引脚复用与复位值。
3. **ADC** — 配置入口 ADMUX / ADCSRA / ADCSRB / ADCH / ADCL / DIDR0；10-bit SAR；通道选择 REFS0/1 与 MUX；预分频 2–128；首次转换需 25 ADC 周期；边界条件：ADC 时钟建议 50–200kHz；AVCC 去耦；高阻信号源需足够采样时间；DIDR 关闭数字输入；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **跨平台 DMA/搬运**：关键寄存器/接口 ESP32 GDMA / STM32 DMA+DMAMUX / RP2040 DMA / nRF EasyDMA / AVR 无 DMA；配置与用法：没有 DMA 的平台用中断/轮询或缓冲；有 DMA 的平台注意缓存一致性与通道映射；易错/边界：软硬件迁移时不能假设有 DMA；用中断/缓冲区实现等价功能并测吞吐。
5. **睡眠模式** 寄存器组：SMCR（SE/SM2–0）；sleep_mode/sleep_cpu；使用要点：Idle / ADC noise reduction / Power-down / Standby / Power-save；定时器/外部中断唤醒；限制条件：进入睡眠前关闭未用外设/ADC；看门狗可能继续运行；唤醒源与时钟；初始化前先确认外设时钟/引脚复用与复位值。
6. **GPIO 端口** — 配置入口 DDRx / PORTx / PINx（x=B/C/D 等）；写 1 到 DDRx 设输出，PORTx 设电平；写 1 到 PINx 翻转输出；读 PINx 读引脚；边界条件：读-改-写指令对 PINx 影响特殊；外部 5V 逻辑；驱动大电流负载需外扩器件；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **调试与编程接口**：关键寄存器/接口 ISP（SPI）/ JTAG（大容量 AVR）/ debugWIRE（部分）/ UPDI（megaAVR 0）；配置与用法：ISP 6-pin；JTAG 4 线；debugWIRE 单线共用 RESET；UPDI 单线；易错/边界：接口互斥/引脚复用；安全熔丝可能禁用某种接口；调试器与目标电压匹配。
8. **Flash / Bootloader / SPM** 寄存器组：SPMCSR / Boot 区 / 中断向量表；使用要点：Bootloader 位于 Boot 区；应用通过串口/ISP 更新；可选 BOD 复位向量；限制条件：SELFPRGEN 写 Flash；Boot 大小 fuse 配置；中断向量表重定位（IVSEL）；初始化前先确认外设时钟/引脚复用与复位值。
9. **Fuse / Lock** — 配置入口 LOW / HIGH / EXTENDED fuse；Lock bits；CKDIV8、CKOUT、SUT、CKSEL、BOOTRST、BOOTSZ、EESAVE、WDTON、RSTDISBL、DWEN、SPIEN；边界条件：误烧 RSTDISBL/DWEN 会导致 ISP 失效需高压编程；先读备份并核对熔丝计算器；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **EEPROM**：关键寄存器/接口 EEARH/L / EEDR / EECR（EERE/EEPE/EEMPE/EERIE）；配置与用法：按字节读写；写前等待 EEPE=0；可中断/轮询；寿命约 10 万次；易错/边界：写期间 CPU 停顿约 3.3ms（按型号）；掉电保护需软件校验。
11. **跨平台寄存器抽象** 寄存器组：各平台 GPIO/PWM/ADC/TIMER/UART 寄存器命名/基址不同；建议用 HAL/SDK 抽象；使用要点：对照外设寄存器需同时记录基址、位域、时钟使能、复用选择、复位状态；限制条件：直接照搬寄存器地址/位定义是移植失败主因；先查目标 TRM/Reference Manual 并做最小点灯验证；初始化前先确认外设时钟/引脚复用与复位值。
12. **跨平台中断模型** — 配置入口 NVIC（Cortex-M）/ PLIC（RISC-V）/ 固定向量（8051）/ 端口中断（AVR/MSP430）/ Linux IRQ；中断优先级、向量表、清除标志方式各异；RTOS 下使用统一抽象层；边界条件：中断服务程序尽量短；注意优先级分组/嵌套/标志清除；8051 中断号与向量地址不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 跨平台低功耗 | ESP32 RTC/deep-sleep；STM32 Sleep/Stop/Standby；RP2040 dormant；nRF System OFF；AVR power-down；MSP430 LPM；Linux suspend | 低功耗模式可关闭的时钟/内存域不同；唤醒源与恢复时间不同 | 外设漏电（上拉/未用引脚/稳压器）常比 MCU 本身耗电大；必须实测 µA 级电流 |
| TWI（I2C） | TWBR / TWSR / TWAR / TWDR / TWCR；状态码 0x08/0x18/0x40/0x20 等 | 硬件 TWI 主机/从机；100k/400k；START/STOP/ACK 由 TWCR 控制；状态机处理 | 需外部上拉；总线挂死恢复；状态码判断不完整导致死循环 |
| ADC | ADMUX / ADCSRA / ADCSRB / ADCH / ADCL / DIDR0 | 10-bit SAR；通道选择 REFS0/1 与 MUX；预分频 2–128；首次转换需 25 ADC 周期 | ADC 时钟建议 50–200kHz；AVCC 去耦；高阻信号源需足够采样时间；DIDR 关闭数字输入 |
| 跨平台 DMA/搬运 | ESP32 GDMA / STM32 DMA+DMAMUX / RP2040 DMA / nRF EasyDMA / AVR 无 DMA | 没有 DMA 的平台用中断/轮询或缓冲；有 DMA 的平台注意缓存一致性与通道映射 | 软硬件迁移时不能假设有 DMA；用中断/缓冲区实现等价功能并测吞吐 |
| 睡眠模式 | SMCR（SE/SM2–0）；sleep_mode/sleep_cpu | Idle / ADC noise reduction / Power-down / Standby / Power-save；定时器/外部中断唤醒 | 进入睡眠前关闭未用外设/ADC；看门狗可能继续运行；唤醒源与时钟 |
| GPIO 端口 | DDRx / PORTx / PINx（x=B/C/D 等） | 写 1 到 DDRx 设输出，PORTx 设电平；写 1 到 PINx 翻转输出；读 PINx 读引脚 | 读-改-写指令对 PINx 影响特殊；外部 5V 逻辑；驱动大电流负载需外扩器件 |

## 命令 / 代码片段

```c
/* ATtiny 寄存器级 GPIO/PWM 片段（avr-gcc 7.3.0 / avr-libc，） */
#include <avr/io.h>
#include <util/delay.h>
int main(void) {
    DDRB  |= (1 << DDB5);      // D13 / PB5 输出
    PORTB |= (1 << PB5);       // 高电平点亮（按板卡 LED 接法）
    TCCR0A = (1 << WGM00) | (1 << WGM01) | (1 << COM0A1);
    TCCR0B = (1 << CS01);      // 8 分频
    OCR0A  = 128;              // 约 50% 占空比
    // 备注：跨平台低功耗；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：ATtiny 的「跨平台低功耗」往往牵涉时钟、复用与电平三处约束，ATtiny84 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：外设漏电（上拉/未用引脚/稳压器）常比 MCU 本身耗电大；必须实测 µA 级电流。
- 边界条件：需外部上拉；总线挂死恢复；状态码判断不完整导致死循环。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATtiny 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega32U4 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「跨平台低功耗」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「跨平台低功耗」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- Microchip ATtiny1614 Datasheet DS40002214 & tinyAVR 1-series Manual
- Microchip AVR Instruction Set Manual DS40002198
- ATtiny Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-attiny-periph-008](./r01-attiny-periph-008.md)

---

**上一篇**：[ATtiny 外设/寄存器速查表：调试与编程接口（ATtiny85）](./r01-attiny-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 外设/寄存器速查表：调试与编程接口（ATtiny2313）](./r01-attiny-periph-003.md)
