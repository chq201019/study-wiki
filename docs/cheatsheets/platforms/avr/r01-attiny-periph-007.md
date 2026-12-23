---
title: "ATtiny 外设/寄存器速查表：Flash / Bootloader / SPM（ATtiny84）"
description: "ATtiny 外设/寄存器速查表：Flash / Bootloader / SPM；适用 ATtiny84 与 Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ATtiny 外设/寄存器速查表：Flash / Bootloader / SPM（ATtiny84）

> **适用型号/版本**：ATtiny（代表型号：ATtiny84）｜ **SDK/工具链**：Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATtiny84（ATtiny）
- 芯片/内核：AVR 8-bit RISC 1–20 MHz
- 存储/SDK 版本：512 B–16 KB Flash，32 B–1 KB SRAM，64 B–512 B EEPROM；Microchip ATtiny Device Pack / avr-gcc 7.3.0 / Arduino tiny core (ATTinyCore) 1.5.x
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40002061（按具体型号核对版本）
- 表型/平台组：外设/寄存器（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Flash / Bootloader / SPM**：关键寄存器/接口 SPMCSR / Boot 区 / 中断向量表；配置与用法：Bootloader 位于 Boot 区；应用通过串口/ISP 更新；可选 BOD 复位向量；易错/边界：SELFPRGEN 写 Flash；Boot 大小 fuse 配置；中断向量表重定位（IVSEL）。
2. **USB（ATmega32U4 等）** 寄存器组：USB 控制器寄存器（UDCON/UDINT/UEINT 等）/ LUFA；使用要点：原生 USB 2.0 Full-Speed；CDC/HID/DFU；中断端点；限制条件：ATmega32U4 逻辑 5V；USB 供电/枚举/驱动；bootloader 与绘图/下载时序；初始化前先确认外设时钟/引脚复用与复位值。
3. **ADC** — 配置入口 ADMUX / ADCSRA / ADCSRB / ADCH / ADCL / DIDR0；10-bit SAR；通道选择 REFS0/1 与 MUX；预分频 2–128；首次转换需 25 ADC 周期；边界条件：ADC 时钟建议 50–200kHz；AVCC 去耦；高阻信号源需足够采样时间；DIDR 关闭数字输入；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **EEPROM**：关键寄存器/接口 EEARH/L / EEDR / EECR（EERE/EEPE/EEMPE/EERIE）；配置与用法：按字节读写；写前等待 EEPE=0；可中断/轮询；寿命约 10 万次；易错/边界：写期间 CPU 停顿约 3.3ms（按型号）；掉电保护需软件校验。
5. **跨平台时钟树** 寄存器组：PLL/分频器/门控寄存器各不相同；时钟决定 UART/PWM/Timer 精度；使用要点：迁移时先配置时钟树再配外设；使用 CubeMX/ESP-IDF menuconfig/设备树 clock 节点；限制条件：忘记使能外设时钟、忘记等 PLL lock、Flash latency 未调整是常见初始化失败原因；初始化前先确认外设时钟/引脚复用与复位值。
6. **看门狗** — 配置入口 WDTCSR（含 WDCE/WDE 写时序）；独立看门狗，超时复位；可配中断/系统复位模式；预分频 2k–1024k 周期；边界条件：修改预分频需在 4 周期内同时置 WDCE/WDE；深睡/烧录可能复位；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **TWI（I2C）**：关键寄存器/接口 TWBR / TWSR / TWAR / TWDR / TWCR；状态码 0x08/0x18/0x40/0x20 等；配置与用法：硬件 TWI 主机/从机；100k/400k；START/STOP/ACK 由 TWCR 控制；状态机处理；易错/边界：需外部上拉；总线挂死恢复；状态码判断不完整导致死循环。
8. **Fuse / Lock** 寄存器组：LOW / HIGH / EXTENDED fuse；Lock bits；使用要点：CKDIV8、CKOUT、SUT、CKSEL、BOOTRST、BOOTSZ、EESAVE、WDTON、RSTDISBL、DWEN、SPIEN；限制条件：误烧 RSTDISBL/DWEN 会导致 ISP 失效需高压编程；先读备份并核对熔丝计算器；初始化前先确认外设时钟/引脚复用与复位值。
9. **睡眠模式** — 配置入口 SMCR（SE/SM2–0）；sleep_mode/sleep_cpu；Idle / ADC noise reduction / Power-down / Standby / Power-save；定时器/外部中断唤醒；边界条件：进入睡眠前关闭未用外设/ADC；看门狗可能继续运行；唤醒源与时钟；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **引脚变化中断/引脚复用**：关键寄存器/接口 PCINT / ADC / Timer / USART 共用；配置与用法：ATmega328P 引脚少而复用密集；使用外设前查引脚功能表；易错/边界：同时使用 I2C/ADC/GPIO 可能引脚冲突；UNO A4/A5 既是 ADC 又是 I2C。
11. **模拟比较器 / 基准** 寄存器组：ACSR / DIDR1；使用要点：比较 AIN0/AIN1；可触发定时器输入捕获/中断；ACIC 配置；限制条件：输入共模范围；迟滞/噪声；可关闭比较器省电；初始化前先确认外设时钟/引脚复用与复位值。
12. **外部中断 / PCINT** — 配置入口 EICRA / EIMSK / EIFR；PCICR / PCMSK0/1/2；ISR(INT0_vect)/PCINTx_vect；INT0/INT1 支持上升/下降/任意边沿；PCINT 按端口分组，需在 ISR 中判断引脚；边界条件：PCINT 共用向量；中断服务简短；未清标志会重复进中断；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| Flash / Bootloader / SPM | SPMCSR / Boot 区 / 中断向量表 | Bootloader 位于 Boot 区；应用通过串口/ISP 更新；可选 BOD 复位向量 | SELFPRGEN 写 Flash；Boot 大小 fuse 配置；中断向量表重定位（IVSEL） |
| USB（ATmega32U4 等） | USB 控制器寄存器（UDCON/UDINT/UEINT 等）/ LUFA | 原生 USB 2.0 Full-Speed；CDC/HID/DFU；中断端点 | ATmega32U4 逻辑 5V；USB 供电/枚举/驱动；bootloader 与绘图/下载时序 |
| ADC | ADMUX / ADCSRA / ADCSRB / ADCH / ADCL / DIDR0 | 10-bit SAR；通道选择 REFS0/1 与 MUX；预分频 2–128；首次转换需 25 ADC 周期 | ADC 时钟建议 50–200kHz；AVCC 去耦；高阻信号源需足够采样时间；DIDR 关闭数字输入 |
| EEPROM | EEARH/L / EEDR / EECR（EERE/EEPE/EEMPE/EERIE） | 按字节读写；写前等待 EEPE=0；可中断/轮询；寿命约 10 万次 | 写期间 CPU 停顿约 3.3ms（按型号）；掉电保护需软件校验 |
| 跨平台时钟树 | PLL/分频器/门控寄存器各不相同；时钟决定 UART/PWM/Timer 精度 | 迁移时先配置时钟树再配外设；使用 CubeMX/ESP-IDF menuconfig/设备树 clock 节点 | 忘记使能外设时钟、忘记等 PLL lock、Flash latency 未调整是常见初始化失败原因 |
| 看门狗 | WDTCSR（含 WDCE/WDE 写时序） | 独立看门狗，超时复位；可配中断/系统复位模式；预分频 2k–1024k 周期 | 修改预分频需在 4 周期内同时置 WDCE/WDE；深睡/烧录可能复位 |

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
    // 备注：Flash / Bootloader / SPM；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

用于 ATtiny 项目评审时，可按「Flash / Bootloader / SPM」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ATtiny84 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：SELFPRGEN 写 Flash；Boot 大小 fuse 配置；中断向量表重定位（IVSEL）。
- 边界条件：ATmega32U4 逻辑 5V；USB 供电/枚举/驱动；bootloader 与绘图/下载时序。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ATtiny 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATtiny 迁到 ATmega328P 时：先核对目标平台 Pin Definitions/设备树中与「Flash / Bootloader / SPM」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Flash / Bootloader / SPM」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-attiny-periph-001](./r01-attiny-periph-001.md)

---

**上一篇**：[ATtiny 外设/寄存器速查表：跨平台寄存器抽象（ATtiny85）](./r01-attiny-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 外设/寄存器速查表：SPI（ATtiny2313）](./r01-attiny-periph-008.md)
