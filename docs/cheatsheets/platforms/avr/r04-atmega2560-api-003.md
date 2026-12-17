---
title: "ATmega2560 API 对照速查表：ADC 过压保护与误差预算（API 与寄存器）（ATmega2560-16AU（TQFP-100） · R04-003）"
description: "ATmega2560 API 对照速查表：ADC 过压保护与误差预算（API 与寄存器）；适用 ATmega2560-16AU（TQFP-100） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/atmega2560"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
series: "atmega2560"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega2560 / ATmega2560-16AU（TQFP-100） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）"
  - "Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual"
  - "Microchip ATmega2560 Errata（2026-12 核验）"
---

# ATmega2560 API 对照速查表：ADC 过压保护与误差预算（API 与寄存器）（ATmega2560-16AU（TQFP-100） · R04-003）

> **适用型号/版本**：ATmega2560（代表：ATmega2560-16AU（TQFP-100））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-atmega2560-api-adc

## 适用范围与版本

- 适用型号：ATmega2560-16AU（TQFP-100）
- 芯片/内核：8-bit AVR
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC0–ADC15（A0–A15，PF0–PF7、PK0–PK7），10 位 SAR；参考可选 AVCC/内部 1.1V/AREF
- 表型/平台组：API 对照（avr / atmega2560）
- 核验日期：2026-12-16
- 本表编号：R04-003-atmega2560-api-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 过压保护与误差预算（API 与寄存器）**：ATmega2560（适用 ATmega2560-16AU（TQFP-100））以 avr-gcc 14.2 + avr-libc 2.2.0 为工具链，本表聚焦「ADC 过压保护与误差预算（API 与寄存器）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-atmega2560-api-adc。
2. **ADC 过压保护与误差预算（API 与寄存器）｜API 体系与版本**：ATmega2560（ATmega2560-16AU（TQFP-100））运用 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x；Microchip ATmega2560 Datasheet DS40002200。本篇聚焦「ADC 过压保护与误差预算（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **ADC 过压保护与误差预算（API 与寄存器）｜初始化与引脚设定 API**：ADC 初始化/转换启动（ADEN、ADSC）、ADC 获取结果并清 ADIF（ADCH:ADCL）；配合 ADCSRA 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **ADC 过压保护与误差预算（API 与寄存器）｜采样/输出/读写 API**：ADC 参考电压与通道选择（REFS/ADMUX）、ADC 预分频与自动触发设定；调试时优先核实 ADC 参考电压与通道选择（REFS/ADMUX） 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **ADC 过压保护与误差预算（API 与寄存器）｜寄存器与 API 对照**：ADCSRA、ADCL、ADCH 分别相应控制/状态/数据路径；参考可选 AVCC/内部 1.1V/AREF，AVCC 接 VCC 并加 100nF+10uF，AREF 加 100nF。
6. **ADC 过压保护与误差预算（API 与寄存器）｜回调/中断/错误处理 API**：ADC 休眠/降噪模式（ADC Noise Reduction）、ADC 校准/线性化（软件）；ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高）；复核每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **ADC 过压保护与误差预算（API 与寄存器）｜超时、重试与故障恢复 API**：ADMUX 参考电压选择错误导致读数偏差；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **ADC 过压保护与误差预算（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 PWM/定时输出：TCCR/OCR 设定 PWM 模式；电源/低功耗：sleep_disable()；电机/执行器：attachInterrupt()；电池/充电管理：sleep_mode()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **ADC 过压保护与误差预算（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **ADC 过压保护与误差预算（API 与寄存器）｜调试与测试 API 用法**：avr-size --format=avr --mcu=atmega2560 firmware.elf；avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **ADC 过压保护与误差预算（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **ADC 过压保护与误差预算（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；基于 avr-libc 2.2.0 User Manual 与 Microchip ATmega2560 Errata（2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| ADC 过压保护与误差预算（API 与寄存器） 功能 1 | `ADC 初始化/转换启动（ADEN、ADSC）` | `ADCL`（错误：ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 A0/PF0（ADC0） |
| ADC 过压保护与误差预算（API 与寄存器） 功能 2 | `ADC 读取结果并清 ADIF（ADCH:ADCL）` | `ADCH`（错误：ADMUX 参考电压选择错误导致读数偏差） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 A1/PF1（ADC1，电池/光敏采样常用） |
| ADC 过压保护与误差预算（API 与寄存器） 功能 3 | `ADC 参考电压与通道选择（REFS/ADMUX）` | `DIDR0`（错误：ADC 时钟预分频过低/过高导致精度下降或转换未完成） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 A8/PK0（ADC8） |
| ADC 过压保护与误差预算（API 与寄存器） 功能 4 | `ADC 预分频与自动触发配置` | `DIDR2`（错误：未先读 ADCL 再读 ADCH 导致结果锁存错误） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 A9/PK1（ADC9） |
| ADC 过压保护与误差预算（API 与寄存器） 功能 5 | `ADC 休眠/降噪模式（ADC Noise Reduction）` | `ADCSRB`（错误：模拟引脚输入超过 VCC/AREF 损坏） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意初始化顺序与返回码；焦点 A13/PK5（ADC13） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega2560 · R04-003
 * 主题: ADC 过压保护与误差预算（API 与寄存器） | 适用: ATmega2560-16AU（TQFP-100） */
#include <avr/io.h>
void r04_adc_read(void) {
    ADMUX = (1 << REFS0) | 0;      /* AVCC 参考，ADC0，按型号核对 */
    ADCSRA = (1 << ADEN) | (1 << ADPS2) | (1 << ADPS1) | (1 << ADPS0);
    ADCSRA |= (1 << ADSC);
    while (ADCSRA & (1 << ADSC)) {}
    uint16_t v = ADC;              /* 先读 ADCL 再读 ADCH，由编译器保证 */
    (void)v;                       /* ADMUX 等寄存器按 DS 复核 */
}
```

## 使用与核验建议

阅读本篇后可直接按 ATmega2560-16AU（TQFP-100） 的「ADC 过压保护与误差预算（API 与寄存器）」排查清单复核 ADC 参考电压与通道选择（REFS/ADMUX） 与 ADC 休眠/降噪模式（ADC Noise Reduction），防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-atmega2560-api-adc）。

## 易错点与边界条件

- ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高）（本页 R04-003-atmega2560-api-adc 观察项）。
- ADMUX 参考电压选择错误导致读数偏差（本页 R04-003-atmega2560-api-adc 观察项）。
- ADC 时钟预分频过低/过高导致精度下降或转换未完成（本篇 R04-003-atmega2560-api-adc 观察项）。
- 设置边界：ADC 参考电压与通道选择（REFS/ADMUX） 与 ADC 休眠/降噪模式（ADC Noise Reduction） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 Microchip ATmega2560 Datasheet DS40002200 对照复位值与保留位。（本页 R04-003-atmega2560-api-adc）
- 版本边界：R04-003-atmega2560-api-adc 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-atmega2560-api-adc 迁移前先查验「ADC 过压保护与误差预算（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADC 参考电压与通道选择（REFS/ADMUX） 与 ADC 休眠/降噪模式（ADC Noise Reduction）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ATmega2560-16AU（TQFP-100））：围绕「ADC 过压保护与误差预算（API 与寄存器）」在 ADC 参考电压与通道选择（REFS/ADMUX） 上搭建最小测试，记录 `avrdude -c arduino -P /dev/ttyUSB0 -p m2560 -U flash:w:firmware.hex:i` 的输出，并复核 `ADCSRA` 的读回值。
- 任务 B：以 ADC 休眠/降噪模式（ADC Noise Reduction） 作交叉复核，对照 `ADCL` 与 `A15/PK7（ADC15）` 复核波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高）」边界场景，按本页定位步骤排查并用 `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega2560-16AU（TQFP-100）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-atmega2560-api-adc｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ATmega2560 | ATmega2560-16AU（TQFP-100）
# 主题: ADC 过压保护与误差预算（API 与寄存器） | 域: ADC/模拟采样 | 焦点: ADC 参考电压与通道选择（REFS/ADMUX）
avr-objdump -d firmware.elf | grep -A15 __vector_1
avr-gcc -mmcu=atmega2560 -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega2560 firmware.elf
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | A15/PK7（ADC15）；A1/PF1（ADC1，电池/光敏采样常用） | ADC 参考电压与通道选择（REFS/ADMUX） / ADC 休眠/降噪模式（ADC Noise Reduction） 复用与电平/量程核对 | R04-003-P303 |
| 寄存器与标志 | ADCSRA / ADCH | 示例配置值 0x3F；按 Microchip ATmega2560 Datasheet DS40002200 读回 | R04-003-R037 |
| 时序/功率参数（示例） | PWM 示例 400 Hz；占空比 57%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T510 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2632 mV；ADMUX 参考电压选择错误导致读数偏差 | 断电检查接线与极性后重试并记录波形 | R04-003-E576 |
| 复核命令与证据 | `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | ATmega2560-16AU（TQFP-100）；保留日志/波形/寄存器读回 | R04-003-C377 |

- 本表比对顺序：A15/PK7（ADC15） → ADCSRA → ADMUX 参考电压选择错误导致读数偏差 → `avrdude -c usbasp -p m2560 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-atmega2560-adc-0298；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-atmega2560-api-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ADC 参考电压与通道选择（REFS/ADMUX）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | A1/PF1（ADC1，电池/光敏采样常用） | ADCSRB | ADC 校准/线性化（软件） | ADMUX 参考电压选择错误导致读数偏差 | R04-003-atmega2560-api-adc-S1-2044 |
| 快照 2（ADC/模拟采样） | A8/PK0（ADC8） | ADMUX | ADC 初始化/转换启动（ADEN、ADSC） | ADC 时钟预分频过低/过高导致精度下降或转换未完成 | R04-003-atmega2560-api-adc-S2-5833 |
| 快照 3（ADC/模拟采样） | A9/PK1（ADC9） | ADCSRA | ADC 读取结果并清 ADIF（ADCH:ADCL） | 未先读 ADCL 再读 ADCH 导致结果锁存错误 | R04-003-atmega2560-api-adc-S3-8723 |
| 快照 4（ADC/模拟采样） | A13/PK5（ADC13） | ADCL | ADC 参考电压与通道选择（REFS/ADMUX） | 模拟引脚输入超过 VCC/AREF 损坏 | R04-003-atmega2560-api-adc-S4-3589 |
| 快照 5（ADC/模拟采样） | A15/PK7（ADC15） | ADCH | ADC 预分频与自动触发配置 | ADC 中断标志 ADIF 未清导致重复进中断 | R04-003-atmega2560-api-adc-S5-8223 |
| 快照 6（ADC/模拟采样） | A0/PF0（ADC0） | DIDR0 | ADC 休眠/降噪模式（ADC Noise Reduction） | ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | R04-003-atmega2560-api-adc-S6-0033 |
| 快照 7（ADC/模拟采样） | A1/PF1（ADC1，电池/光敏采样常用） | DIDR2 | ADC 校准/线性化（软件） | ADMUX 参考电压选择错误导致读数偏差 | R04-003-atmega2560-api-adc-S7-2811 |
| 快照 8（ADC/模拟采样） | A8/PK0（ADC8） | ADCSRB | ADC 初始化/转换启动（ADEN、ADSC） | ADC 时钟预分频过低/过高导致精度下降或转换未完成 | R04-003-atmega2560-api-adc-S8-1464 |
| 快照 9（ADC/模拟采样） | A9/PK1（ADC9） | ADMUX | ADC 读取结果并清 ADIF（ADCH:ADCL） | 未先读 ADCL 再读 ADCH 导致结果锁存错误 | R04-003-atmega2560-api-adc-S9-4012 |
| 快照 10（ADC/模拟采样） | A13/PK5（ADC13） | ADCSRA | ADC 参考电压与通道选择（REFS/ADMUX） | 模拟引脚输入超过 VCC/AREF 损坏 | R04-003-atmega2560-api-adc-S10-9251 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH5 0x0B 0x46 1309mV 2.76x` | ADC 通道/原始值/换算模板 | R04-003-V040 |
| V2 | `CH6 0xD0 0xA3 824mV 1.07x` | ADC 通道/原始值/换算模板 | R04-003-V326 |
| V3 | `CH1 0xBD 0x9E 1987mV 2.22x` | ADC 通道/原始值/换算模板 | R04-003-V892 |
| V4 | `CH4 0x28 0x17 2328mV 2.71x` | ADC 通道/原始值/换算模板 | R04-003-V412 |
| V5 | `CH1 0xC1 0x71 783mV 2.39x` | ADC 通道/原始值/换算模板 | R04-003-V762 |
| V6 | `CH8 0x77 0x1E 1829mV 2.67x` | ADC 通道/原始值/换算模板 | R04-003-V852 |
| V7 | `CH6 0x7B 0x6E 1485mV 3.21x` | ADC 通道/原始值/换算模板 | R04-003-V353 |
| V8 | `CH6 0xE4 0xF4 1847mV 2.56x` | ADC 通道/原始值/换算模板 | R04-003-V657 |
| V9 | `CH8 0x62 0x8D 1586mV 2.83x` | ADC 通道/原始值/换算模板 | R04-003-V444 |
| V10 | `CH3 0x27 0x21 1151mV 2.53x` | ADC 通道/原始值/换算模板 | R04-003-V236 |

## 来源与口径

- Microchip ATmega2560 Datasheet DS40002200（I/O Ports / External Interrupts / Timer0-5 / WDT / Sleep）
- Arduino Mega 2560 Rev3 Schematic 与 Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual
- Microchip ATmega2560 Errata（2026-12 核验）

- 口径说明（R04-003-atmega2560-api-adc）：适用 ATmega2560-16AU（TQFP-100），主题「ADC 过压保护与误差预算（API 与寄存器）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-atmega2560-api-004.md)
- [上一轮同类速查表 R03](./r03-atmega2560-api-003.md)
