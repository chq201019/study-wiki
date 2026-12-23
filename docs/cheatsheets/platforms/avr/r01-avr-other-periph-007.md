---
title: "其他 AVR 外设/寄存器速查表：模拟外设/内部资源（ATmega1284P）"
description: "其他 AVR 外设/寄存器速查表：模拟外设/内部资源；适用 ATmega1284P 与 Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 其他 AVR 外设/寄存器速查表：模拟外设/内部资源（ATmega1284P）

> **适用型号/版本**：其他 AVR（代表型号：ATmega1284P）｜ **SDK/工具链**：Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ATmega1284P（其他 AVR）
- 芯片/内核：AVR 8-bit RISC 8–24 MHz
- 存储/SDK 版本：16–128 KB Flash，1–16 KB SRAM，0.5–4 KB EEPROM；Arduino AVR Core / megaAVR Core (MegaCoreX) / avr-gcc 7.3.0
- 文档版本：Microchip 对应型号 Datasheet（ATmega16/32 数据手册，以官网最新修订为准）
- 表型/平台组：外设/寄存器（avr）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模拟外设/内部资源**：关键寄存器/接口内部 1.1V 参考 / 温度传感器 / 振荡器校准；配置与用法：ADC 参考可选 AVCC/AREF/内部 1.1V；内部 RC 校准量与频率匹配；易错/边界：内部参考/RC 精度有限；高温/电压变化影响；正式产品用外部晶振。
2. **跨平台低功耗** 寄存器组：ESP32 RTC/deep-sleep；STM32 Sleep/Stop/Standby；RP2040 dormant；nRF System OFF；AVR power-down；MSP430 LPM；Linux suspend；使用要点：低功耗模式可关闭的时钟/内存域不同；唤醒源与恢复时间不同；限制条件：外设漏电（上拉/未用引脚/稳压器）常比 MCU 本身耗电大；必须实测 µA 级电流；初始化前先确认外设时钟/引脚复用与复位值。
3. **Timer0 / Timer1 / Timer2** — 配置入口 TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B；8/16-bit 定时器；普通/CTC/快速 PWM/相位修正 PWM；预分频 1–1024；边界条件：Timer0 被 Arduino millis 占用；改变频率/预分频会影响延时与 Serial 时序；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **USI（ATtiny 等）**：关键寄存器/接口 USISR / USICR / USIDR；配置与用法：3 线 USI 可模拟 SPI/I2C；需软件状态机；易错/边界：非标准 SPI/I2C 外设；时钟/数据/锁存配置复杂；ATtiny 无独立 TWI/SPI。
5. **跨平台工具链构建** 寄存器组：ESP-IDF idf.py / STM32CubeIDE+CMake / pico-sdk CMake / NCS west / avrdude+avr-gcc / Keil C51 / CCS / Linux 原生；使用要点：构建系统、链接脚本、启动文件、库版本各不相同；统一用版本固定与 CI 可重复构建；限制条件：工具链版本与芯片支持包不匹配会报隐藏错误；交叉编译注意路径与大小写；初始化前先确认外设时钟/引脚复用与复位值。
6. **模拟比较器 / 基准** — 配置入口 ACSR / DIDR1；比较 AIN0/AIN1；可触发定时器输入捕获/中断；ACIC 配置；边界条件：输入共模范围；迟滞/噪声；可关闭比较器省电；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **睡眠模式**：关键寄存器/接口 SMCR（SE/SM2–0）；sleep_mode/sleep_cpu；配置与用法：Idle / ADC noise reduction / Power-down / Standby / Power-save；定时器/外部中断唤醒；易错/边界：进入睡眠前关闭未用外设/ADC；看门狗可能继续运行；唤醒源与时钟。
8. **TWI（I2C）** 寄存器组：TWBR / TWSR / TWAR / TWDR / TWCR；状态码 0x08/0x18/0x40/0x20 等；使用要点：硬件 TWI 主机/从机；100k/400k；START/STOP/ACK 由 TWCR 控制；状态机处理；限制条件：需外部上拉；总线挂死恢复；状态码判断不完整导致死循环；初始化前先确认外设时钟/引脚复用与复位值。
9. **跨平台时钟树** — 配置入口 PLL/分频器/门控寄存器各不相同；时钟决定 UART/PWM/Timer 精度；迁移时先配置时钟树再配外设；使用 CubeMX/ESP-IDF menuconfig/设备树 clock 节点；边界条件：忘记使能外设时钟、忘记等 PLL lock、Flash latency 未调整是常见初始化失败原因；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **外部中断 / PCINT**：关键寄存器/接口 EICRA / EIMSK / EIFR；PCICR / PCMSK0/1/2；ISR(INT0_vect)/PCINTx_vect；配置与用法：INT0/INT1 支持上升/下降/任意边沿；PCINT 按端口分组，需在 ISR 中判断引脚；易错/边界：PCINT 共用向量；中断服务简短；未清标志会重复进中断。
11. **跨平台 Flash/NVS** 寄存器组：ESP32 NVS/partition；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash；nRF NVS/settings；AVR EEPROM；FRAM；使用要点：Flash 需擦除/写保护/掉电保护；EEPROM/FRAM 可字节写但寿命/容量不同；限制条件：Flash 写期间可能阻塞取指（XIP）；掉电保护与版本化数据结构是量产必备；初始化前先确认外设时钟/引脚复用与复位值。
12. **跨平台 DMA/搬运** — 配置入口 ESP32 GDMA / STM32 DMA+DMAMUX / RP2040 DMA / nRF EasyDMA / AVR 无 DMA；没有 DMA 的平台用中断/轮询或缓冲；有 DMA 的平台注意缓存一致性与通道映射；边界条件：软硬件迁移时不能假设有 DMA；用中断/缓冲区实现等价功能并测吞吐；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 模拟外设/内部资源 | 内部 1.1V 参考 / 温度传感器 / 振荡器校准 | ADC 参考可选 AVCC/AREF/内部 1.1V；内部 RC 校准量与频率匹配 | 内部参考/RC 精度有限；高温/电压变化影响；正式产品用外部晶振 |
| 跨平台低功耗 | ESP32 RTC/deep-sleep；STM32 Sleep/Stop/Standby；RP2040 dormant；nRF System OFF；AVR power-down；MSP430 LPM；Linux suspend | 低功耗模式可关闭的时钟/内存域不同；唤醒源与恢复时间不同 | 外设漏电（上拉/未用引脚/稳压器）常比 MCU 本身耗电大；必须实测 µA 级电流 |
| Timer0 / Timer1 / Timer2 | TCCR0A/B / TCNT0 / OCR0A/B / TIMSK0 / TIFR0；TCCR1A/B/C / ICR1 / OCR1A/B；TCCR2A/B | 8/16-bit 定时器；普通/CTC/快速 PWM/相位修正 PWM；预分频 1–1024 | Timer0 被 Arduino millis 占用；改变频率/预分频会影响延时与 Serial 时序 |
| USI（ATtiny 等） | USISR / USICR / USIDR | 3 线 USI 可模拟 SPI/I2C；需软件状态机 | 非标准 SPI/I2C 外设；时钟/数据/锁存配置复杂；ATtiny 无独立 TWI/SPI |
| 跨平台工具链构建 | ESP-IDF idf.py / STM32CubeIDE+CMake / pico-sdk CMake / NCS west / avrdude+avr-gcc / Keil C51 / CCS / Linux 原生 | 构建系统、链接脚本、启动文件、库版本各不相同；统一用版本固定与 CI 可重复构建 | 工具链版本与芯片支持包不匹配会报隐藏错误；交叉编译注意路径与大小写 |
| 模拟比较器 / 基准 | ACSR / DIDR1 | 比较 AIN0/AIN1；可触发定时器输入捕获/中断；ACIC 配置 | 输入共模范围；迟滞/噪声；可关闭比较器省电 |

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
    // 备注：模拟外设/内部资源；修改 Timer0 会影响 Arduino millis()/delay()
    while (1) { _delay_ms(100); }
}
```

## 使用与核验建议

本页聚焦其他 AVR 的「模拟外设/内部资源」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ATmega1284P 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：内部参考/RC 精度有限；高温/电压变化影响；正式产品用外部晶振。
- 边界条件：外设漏电（上拉/未用引脚/稳压器）常比 MCU 本身耗电大；必须实测 µA 级电流。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以其他 AVR 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到其他 AVR 时：先核对目标平台 Pin Definitions/设备树中与「模拟外设/内部资源」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「模拟外设/内部资源」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-avr-other-periph-006](./r01-avr-other-periph-006.md)

---

**上一篇**：[其他 AVR 外设/寄存器速查表：USI（ATtiny 等）（ATmega16/32](./r01-avr-other-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[其他 AVR 外设/寄存器速查表：GPIO 端口（ATmega4809 (megaAVR 0-s](./r01-avr-other-periph-008.md)
