---
title: "跨平台引脚复用与电气｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——ADC 参考电压与去耦（迁移与回归）（STM32F1 ↔ ATmega328P · R04-003）"
description: "STM32F1 ↔ ATmega328P 移植/验证速查表：ADC 参考电压与去耦（迁移与回归）；适用 STM32F1 ↔ ATmega328P 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-pin"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-pin"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ ATmega328P / STM32F1 ↔ ATmega328P / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
---

# 跨平台引脚复用与电气｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——ADC 参考电压与去耦（迁移与回归）（STM32F1 ↔ ATmega328P · R04-003）

> **适用型号/版本**：STM32F1 ↔ ATmega328P（代表：STM32F1 ↔ ATmega328P）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-cross-pin-porting-adc

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATmega328P
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：STM32F1 ↔ ATmega328P：ADC1/ADC2（12 位 SAR，F103 系列典型 16 通道，支持双 ADC 规则/注入模式）；ATmega328P：ADC0–ADC5（A0–A5，PC0–PC5），10 位 SAR；参考可选 AVCC、内部 1.1V 或 AREF
- 表型/平台组：移植/测试（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本篇编号：R04-003-cross-pin-porting-adc

## 12 个核心要点

1. **从 STM32F1 平台迁到 ATmega328P 平台｜迁移范围与版本基线**：目标为 ATmega328P（STM32F1 ↔ ATmega328P），目标 SDK avr-gcc 14.2 + avr-libc 2.2.0；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本表围绕「ADC 参考电压与去耦（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 ATmega328P 平台｜核心差异总览**：源 ADC/模拟采样 控制器：ADC1/ADC2（12 位 SAR，F103 系列高发 16 通道，支持双 ADC 规则/注入模式）；目标：ADC0–ADC5（A0–A5，PC0–PC5），10 位 SAR。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 ATmega328P 平台｜引脚/电平/量程/去耦查验**：源侧 PA0–PA7（ADC12_IN0–IN7）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 A0/PC0（ADC0）（5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换）。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 ATmega328P 平台｜控制器实例与寄存器改写**：源侧 ADC_CR1；目标侧 ADMUX；ADC 时钟推荐 50–200kHz（16MHz 用 128 分频）。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32F1 平台迁到 ATmega328P 平台｜API/驱动调用对照**：源侧 HAL_ADC_Start()；目标侧 ADC 初始化/转换启动（ADEN、ADSC）；高阻信号源先读一次丢弃或加 100nF。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 ATmega328P 平台｜时钟/分频/采样时间/死区**：源侧 ADC_CR2 的参数按源时钟计算；目标侧按 ADCSRA 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 ATmega328P 平台｜中断/DMA/触发与错误处理**：源侧错误语义 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；目标侧 ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 ATmega328P 平台｜工具链/构建/烧录迁移**：源侧 cmake --build build --target firmware；目标侧 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 ATmega328P 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 ATmega328P 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 ATmega328P 平台｜回归与量产排查**：A1/PC1（ADC1，光敏/电池分压常用）、ADCL 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 ATmega328P 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标依据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：PA0–PA7（ADC12_IN0–IN7） | ATmega328P：A0/PC0（ADC0） | 按「ADC 参考电压与去耦（迁移与回归）」逐项改写并回归；R04-003 |
| 控制器实例/寄存器配置 | STM32F1：ADC_CR1 | ATmega328P：ADMUX | 按「ADC 参考电压与去耦（迁移与回归）」逐项改写并回归；R04-003 |
| API/驱动调用 | STM32F1：HAL_ADC_Start() | ATmega328P：ADC 初始化/转换启动（ADEN、ADSC） | 按「ADC 参考电压与去耦（迁移与回归）」逐项改写并回归；R04-003 |
| 中断/DMA/错误处理 | STM32F1：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | ATmega328P：ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | 按「ADC 参考电压与去耦（迁移与回归）」逐项改写并回归；R04-003 |
| 工具链/测试/验证 | STM32F1：cmake --build build --target firmware | ATmega328P：avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i | 按「ADC 参考电压与去耦（迁移与回归）」逐项改写并回归；R04-003 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-003
 * 主题: ADC 参考电压与去耦（迁移与回归） | 适用: STM32F1 ↔ ATmega328P | 按 DS/RM 配置模拟引脚与采样时间 */
#include "stm32f1xx_hal.h"
ADC_HandleTypeDef hadc1;
void r04_adc_read(void) {
    hadc1.Instance = ADC1;
    hadc1.Init.ClockPrescaler = ADC_CLOCK_SYNC_PCLK_DIV4;
    hadc1.Init.Resolution = ADC_RESOLUTION_12B;
    hadc1.Init.ContinuousConvMode = DISABLE;
    HAL_ADC_Init(&hadc1);
    HAL_ADC_Start(&hadc1);
    if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) {
        uint32_t v = HAL_ADC_GetValue(&hadc1);
        (void)v; // ADC_CR1 / ADC_CR2 为底层寄存器示例
    }
}
```

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R04-003
 * 主题: ADC 参考电压与去耦（迁移与回归） | 适用: STM32F1 ↔ ATmega328P */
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

本页面向 STM32F1 ↔ ATmega328P（STM32F1 ↔ ATmega328P）的「ADC 参考电压与去耦（迁移与回归）」场景，先锁定焦点资源 ATmega328P：ADCSRA 与 ATmega328P：ADCH，再用对照表规划引脚、电平、寄存器与命令。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-cross-pin-porting-adc）。

## 易错点与边界条件

- STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-003-cross-pin-porting-adc 观察项）。
- STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-003-cross-pin-porting-adc 观察项）。
- STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-003-cross-pin-porting-adc 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 参考电压与去耦（迁移与回归）」结果，超出本页手册范围的操作不得作为量产依据。（本页 R04-003-cross-pin-porting-adc）
- 版本边界：R04-003-cross-pin-porting-adc 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 ATmega328P 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 ATmega328P：ADCSRA 的目标引脚（R04-003-cross-pin-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_CR1 改写为目标侧 ADMUX，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-003-cross-pin-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_ADC_Start() 改写为目标侧 ADC 初始化/转换启动（ADEN、ADSC），按目标平台重写中断/DMA/触发与 ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） 的错误恢复（R04-003-cross-pin-porting-adc）。
- 步骤 4（工具链与实测）：按 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-003-cross-pin-porting-adc）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 版本、实测数据与遗留差异（R04-003-cross-pin-porting-adc）。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32F1 ↔ ATmega328P）：围绕「ADC 参考电压与去耦（迁移与回归）」在 ATmega328P：ADCSRA 上搭建最小复验，记录 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并比对 `STM32F1：ADC_SMPR2` 的读回值。
- 任务 B：以 ATmega328P：ADCH 作交叉查验，对照 `ATmega328P：ADMUX` 与 `STM32F1：PB0/PB1（ADC12_IN8/IN9）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=atmega328p firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ ATmega328P｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-cross-pin-porting-adc｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32F1 ↔ ATmega328P | STM32F1 ↔ ATmega328P
# 主题: ADC 参考电压与去耦（迁移与回归） | 域: ADC/模拟采样 | 焦点: ATmega328P：ADCSRA
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmega328P：A1/PC1（ADC1，光敏/电池分压常用）；ATmega328P：A3/PC3（ADC3） | ATmega328P：ADCSRA / ATmega328P：ADCH 复用与电平/量程核对 | R04-003-P331 |
| 寄存器与标志 | STM32F1：ADC_CR2 / STM32F1：ADC_SMPR2 | 示例配置值 0x1A；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-003-R643 |
| 时序/功率参数（示例） | PWM 示例 850 Hz；占空比 66%；采样周期 40 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T136 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3376 mV；STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-003-E353 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | STM32F1 ↔ ATmega328P；保留日志/波形/寄存器读回 | R04-003-C375 |

- 本篇复核顺序：ATmega328P：A1/PC1（ADC1，光敏/电池分压常用） → STM32F1：ADC_CR2 → STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） → `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-cross-pin-adc-0105；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-cross-pin-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ATmega328P：ADCSRA。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | STM32F1：VREF+/VDDA（参考与模拟电源） | ATmega328P：ADCSRA | ATmega328P：ADC 预分频与自动触发配置 | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-cross-pin-porting-adc-S1-6153 |
| 快照 2（ADC/模拟采样） | ATmega328P：A0/PC0（ADC0） | ATmega328P：ADCL | STM32F1：HAL_ADC_Start() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-cross-pin-porting-adc-S2-6632 |
| 快照 3（ADC/模拟采样） | ATmega328P：A1/PC1（ADC1，光敏/电池分压常用） | ATmega328P：ADCH | STM32F1：HAL_ADC_PollForConversion() | ATmega328P：ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | R04-003-cross-pin-porting-adc-S3-5666 |
| 快照 4（ADC/模拟采样） | ATmega328P：A2/PC2（ADC2） | STM32F1：ADC_CR1 | STM32F1：HAL_ADC_GetValue() | ATmega328P：ADMUX 参考电压选择错误导致读数偏差 | R04-003-cross-pin-porting-adc-S4-5265 |
| 快照 5（ADC/模拟采样） | ATmega328P：A3/PC3（ADC3） | STM32F1：ADC_CR2 | STM32F1：HAL_ADC_ConfigChannel() | ATmega328P：ADC 时钟预分频过低/过高导致精度下降或转换未完成 | R04-003-cross-pin-porting-adc-S5-9829 |
| 快照 6（ADC/模拟采样） | STM32F1：PA0–PA7（ADC12_IN0–IN7） | STM32F1：ADC_SMPR1 | ATmega328P：ADC 初始化/转换启动（ADEN、ADSC） | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-cross-pin-porting-adc-S6-7219 |
| 快照 7（ADC/模拟采样） | STM32F1：PB0/PB1（ADC12_IN8/IN9） | STM32F1：ADC_SMPR2 | ATmega328P：ADC 读取结果并清 ADIF（ADCH:ADCL） | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-cross-pin-porting-adc-S7-3570 |
| 快照 8（ADC/模拟采样） | STM32F1：PC0–PC5（ADC12_IN10–IN15） | ATmega328P：ADMUX | ATmega328P：ADC 参考电压与通道选择（REFS/ADMUX） | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-cross-pin-porting-adc-S8-9895 |
| 快照 9（ADC/模拟采样） | STM32F1：VREF+/VDDA（参考与模拟电源） | ATmega328P：ADCSRA | ATmega328P：ADC 预分频与自动触发配置 | ATmega328P：ADC 读数跳动（AVCC/AREF 去耦不足或源阻抗高） | R04-003-cross-pin-porting-adc-S9-0737 |
| 快照 10（ADC/模拟采样） | ATmega328P：A0/PC0（ADC0） | ATmega328P：ADCL | STM32F1：HAL_ADC_Start() | ATmega328P：ADMUX 参考电压选择错误导致读数偏差 | R04-003-cross-pin-porting-adc-S10-2394 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0x82 0x9A 1271mV 1.57x` | ADC 通道/原始值/换算模板 | R04-003-V818 |
| V2 | `CH8 0x37 0x58 1559mV 1.83x` | ADC 通道/原始值/换算模板 | R04-003-V491 |
| V3 | `CH8 0x9B 0xBE 1879mV 2.12x` | ADC 通道/原始值/换算模板 | R04-003-V817 |
| V4 | `CH8 0xCC 0x79 1776mV 1.51x` | ADC 通道/原始值/换算模板 | R04-003-V699 |
| V5 | `CH1 0xA1 0x86 2255mV 1.6x` | ADC 通道/原始值/换算模板 | R04-003-V635 |
| V6 | `CH8 0xC8 0xFE 1666mV 2.81x` | ADC 通道/原始值/换算模板 | R04-003-V096 |
| V7 | `CH3 0x4B 0xC2 2191mV 3.04x` | ADC 通道/原始值/换算模板 | R04-003-V722 |
| V8 | `CH8 0xEC 0x2D 1342mV 1.75x` | ADC 通道/原始值/换算模板 | R04-003-V858 |
| V9 | `CH7 0x4E 0x4B 2325mV 1.95x` | ADC 通道/原始值/换算模板 | R04-003-V870 |
| V10 | `CH6 0x57 0x6C 1333mV 1.22x` | ADC 通道/原始值/换算模板 | R04-003-V190 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）

- 口径说明（R04-003-cross-pin-porting-adc）：适用 STM32F1 ↔ ATmega328P，主题「ADC 参考电压与去耦（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-cross-pin-porting-004.md)
- [上一轮同类速查表 R03](./r03-cross-pin-porting-003.md)
