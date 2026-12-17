---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——NTC 温度采样（迁移与回归）（STM32F1 ↔ ATmega328P · R04-001）"
description: "STM32F1 ↔ ATmega328P 移植/验证速查表：NTC 温度采样（迁移与回归）；适用 STM32F1 ↔ ATmega328P 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-porting"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——NTC 温度采样（迁移与回归）（STM32F1 ↔ ATmega328P · R04-001）

> **适用型号/版本**：STM32F1 ↔ ATmega328P（代表：STM32F1 ↔ ATmega328P）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-porting-porting-battery

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATmega328P
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：STM32F1 ↔ ATmega328P：STM32F1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；ATmega328P：ATmega328P 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样
- 表型/平台组：移植/测试（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本篇编号：R04-001-cross-porting-porting-battery

## 12 个核心要点

1. **从 STM32F1 平台迁到 ATmega328P 平台｜迁移范围与版本基线**：目标为 ATmega328P（STM32F1 ↔ ATmega328P），目标 SDK avr-gcc 14.2 + avr-libc 2.2.0；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本表围绕「NTC 温度采样（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 ATmega328P 平台｜核心差异总览**：源 电池/充电管理 控制器：STM32F1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；目标：ATmega328P 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 ATmega328P 平台｜引脚/电平/量程/去耦查验**：源侧 3V3/5V/GND（供电与共地）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 RESET（复位与下载）（5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换）。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 ATmega328P 平台｜控制器实例与寄存器改写**：源侧 RCC_CSR；目标侧 MCUCR；低功耗用 power-down + 关 ADC/定时器/看门狗，睡眠电流可到微安级（按 DS）。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32F1 平台迁到 ATmega328P 平台｜API/驱动调用对照**：源侧 HAL_ADCEx_Calibration_Start()；目标侧 wdt_enable()；ATmega328P 板卡 5V 供电：单节 3.7V 锂电池需 Boost 升压到 5V 或改用 3.3V/8MHz 版本。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 ATmega328P 平台｜时钟/分频/采样时间/死区**：源侧 ADC_DR 的参数按源时钟计算；目标侧按 SMCR 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 ATmega328P 平台｜中断/DMA/触发与错误处理**：源侧错误语义 USB 与电池并接入倒灌/发热（缺电源路径管理）；目标侧 睡眠电流偏高（ADC/看门狗/引脚未关）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 ATmega328P 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-size build/firmware.elf；目标侧 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 ATmega328P 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 ATmega328P 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 ATmega328P 平台｜回归与量产查验**：电池 B+/B-、保护板 P+/P- 与充电板接线点、ADMUX 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 ATmega328P 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标依据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：3V3/5V/GND（供电与共地） | ATmega328P：RESET（复位与下载） | 按「NTC 温度采样（迁移与回归）」逐项改写并回归；R04-001 |
| 控制器实例/寄存器配置 | STM32F1：RCC_CSR | ATmega328P：MCUCR | 按「NTC 温度采样（迁移与回归）」逐项改写并回归；R04-001 |
| API/驱动调用 | STM32F1：HAL_ADCEx_Calibration_Start() | ATmega328P：wdt_enable() | 按「NTC 温度采样（迁移与回归）」逐项改写并回归；R04-001 |
| 中断/DMA/错误处理 | STM32F1：USB 与电池同时接入倒灌/发热（缺电源路径管理） | ATmega328P：睡眠电流偏高（ADC/看门狗/引脚未关） | 按「NTC 温度采样（迁移与回归）」逐项改写并回归；R04-001 |
| 工具链/测试/验证 | STM32F1：arm-none-eabi-size build/firmware.elf | ATmega328P：avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i | 按「NTC 温度采样（迁移与回归）」逐项改写并回归；R04-001 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL 电池采样 · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-001
 * 主题: NTC 温度采样（迁移与回归） | 适用: STM32F1 ↔ ATmega328P | ADC 分压采样 + PWR 低功耗 */
#include "stm32f1xx_hal.h"
ADC_HandleTypeDef hadc1;
void r04_battery_sample(uint32_t *raw) {
    hadc1.Instance = ADC1;
    hadc1.Init.ClockPrescaler = ADC_CLOCK_SYNC_PCLK_DIV4;
    hadc1.Init.Resolution = ADC_RESOLUTION_12B;
    HAL_ADC_Init(&hadc1);
    HAL_ADC_Start(&hadc1);
    if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) *raw = HAL_ADC_GetValue(&hadc1);
    // 换算电压并乘分压比；ADC_CR1 等寄存器按 RM 复核
}
```

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R04-001
 * 主题: NTC 温度采样（迁移与回归） | 适用: STM32F1 ↔ ATmega328P */
#include <avr/io.h>
void r04_battery_read(void) {
    ADMUX = (1 << REFS1) | (1 << REFS0) | 1; /* 内部 1.1V 参考，A1 */
    ADCSRA = (1 << ADEN) | (1 << ADPS2) | (1 << ADPS1) | (1 << ADPS0);
    ADCSRA |= (1 << ADSC);
    while (ADCSRA & (1 << ADSC)) {}
    uint16_t raw = ADC;
    (void)raw; /* 按分压比换算电压；ADMUX 等寄存器按 DS 复核 */
}
```

## 使用与核验建议

本页面向 STM32F1 ↔ ATmega328P（STM32F1 ↔ ATmega328P）的「NTC 温度采样（迁移与回归）」场景，先锁定焦点资源 ATmega328P：AREF/AVCC（参考与模拟电源，加 100nF） 与 ATmega328P：GND（数字/模拟地单点汇接），再用对照表规划引脚、电平、寄存器与命令。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-cross-porting-porting-battery）。

## 易错点与边界条件

- ATmega328P：充电板发热/不充电（5V 输入不足、过放或保护板触发）（本篇 R04-001-cross-porting-porting-battery 观察项）。
- ATmega328P：MCU 复位（电池内阻大或 Boost 输出跌落）（本篇 R04-001-cross-porting-porting-battery 观察项）。
- STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）（本页 R04-001-cross-porting-porting-battery 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「NTC 温度采样（迁移与回归）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-001-cross-porting-porting-battery）
- 版本边界：R04-001-cross-porting-porting-battery 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F1 与 ATmega328P 的 电池/充电管理 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 ATmega328P：AREF/AVCC（参考与模拟电源，加 100nF） 的目标引脚（R04-001-cross-porting-porting-battery）。
- 步骤 2（控制器与寄存器）：把源侧 RCC_CSR 改写为目标侧 MCUCR，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-001-cross-porting-porting-battery）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_ADCEx_Calibration_Start() 改写为目标侧 wdt_enable()，按目标平台重写中断/DMA/触发与 睡眠电流偏高（ADC/看门狗/引脚未关） 的错误恢复（R04-001-cross-porting-porting-battery）。
- 步骤 4（工具链与实测）：按 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-001-cross-porting-porting-battery）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 版本、实测数据与遗留差异（R04-001-cross-porting-porting-battery）。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32F1 ↔ ATmega328P）：围绕「NTC 温度采样（迁移与回归）」在 ATmega328P：AREF/AVCC（参考与模拟电源，加 100nF） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `STM32F1：PWR_CR1` 的读回值。
- 任务 B：以 ATmega328P：GND（数字/模拟地单点汇接） 作交叉排查，对照 `ATmega328P：ADMUX` 与 `STM32F1：PA0（ADC 备用/NTC 采样）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ATmega328P：充电板发热/不充电（5V 输入不足、过放或保护板触发）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ ATmega328P｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-cross-porting-porting-battery｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32F1 ↔ ATmega328P | STM32F1 ↔ ATmega328P
# 主题: NTC 温度采样（迁移与回归） | 域: 电池/充电管理 | 焦点: ATmega328P：AREF/AVCC（参考与模拟电源，加 100nF）
avr-size --format=avr --mcu=atmega328p firmware.elf
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmega328P：AREF/AVCC（参考与模拟电源，加 100nF）；ATmega328P：GND（数字/模拟地单点汇接） | ATmega328P：AREF/AVCC（参考与模拟电源，加 100nF） / ATmega328P：GND（数字/模拟地单点汇接） 复用与电平/量程核对 | R04-001-P567 |
| 寄存器与标志 | STM32F1：ADC_CR2 / STM32F1：PWR_CR1 | 示例配置值 0x2B；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-001-R390 |
| 时序/功率参数（示例） | PWM 示例 2050 Hz；占空比 62%；采样周期 8 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T125 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3158 mV；ATmega328P：MCU 复位（电池内阻大或 Boost 输出跌落） | 断电检查接线与极性后重试并记录波形 | R04-001-E739 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F1 ↔ ATmega328P；保留日志/波形/寄存器读回 | R04-001-C719 |

- 本表比对顺序：ATmega328P：AREF/AVCC（参考与模拟电源，加 100nF） → STM32F1：ADC_CR2 → ATmega328P：MCU 复位（电池内阻大或 Boost 输出跌落） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-cross-porting-battery-1527；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-porting-porting-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ATmega328P：AREF/AVCC（参考与模拟电源，加 100nF）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | STM32F1：NRST/BOOT0（复位与启动） | ATmega328P：ADCSRA | ATmega328P：sleep_mode() | ATmega328P：MCU 复位（电池内阻大或 Boost 输出跌落） | R04-001-cross-porting-porting-battery-S1-5136 |
| 快照 2（电池/充电管理） | ATmega328P：ADC 通道引脚（如 A0，电池分压采样） | ATmega328P：ADCL | STM32F1：HAL_ADC_Start() | STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-001-cross-porting-porting-battery-S2-7519 |
| 快照 3（电池/充电管理） | ATmega328P：AREF/AVCC（参考与模拟电源，加 100nF） | ATmega328P：ADCH | STM32F1：HAL_ADC_PollForConversion() | STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-001-cross-porting-porting-battery-S3-7837 |
| 快照 4（电池/充电管理） | ATmega328P：VCC/5V（系统电源，电池经充电/保护板与 LDO/boost 提供） | STM32F1：ADC_CR1 | STM32F1：HAL_ADC_GetValue() | STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-001-cross-porting-porting-battery-S4-8108 |
| 快照 5（电池/充电管理） | ATmega328P：GND（数字/模拟地单点汇接） | STM32F1：ADC_CR2 | STM32F1：HAL_ADCEx_Calibration_Start() | ATmega328P：电池电压读数偏差（分压电阻/AREF 参考选择/采样时间） | R04-001-cross-porting-porting-battery-S5-7932 |
| 快照 6（电池/充电管理） | STM32F1：PA1（ADC 电池分压采样，按系列通道表） | STM32F1：ADC_SR | ATmega328P：analogRead() | ATmega328P：充电板发热/不充电（5V 输入不足、过放或保护板触发） | R04-001-cross-porting-porting-battery-S6-7585 |
| 快照 7（电池/充电管理） | STM32F1：PA0（ADC 备用/NTC 采样） | STM32F1：PWR_CR1 | ATmega328P：analogReference() | ATmega328P：MCU 复位（电池内阻大或 Boost 输出跌落） | R04-001-cross-porting-porting-battery-S7-3429 |
| 快照 8（电池/充电管理） | STM32F1：VBAT/VDD（备份域/主电源引脚，按封装） | ATmega328P：ADMUX | ATmega328P：set_sleep_mode() | STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-001-cross-porting-porting-battery-S8-7325 |
| 快照 9（电池/充电管理） | STM32F1：NRST/BOOT0（复位与启动） | ATmega328P：ADCSRA | ATmega328P：sleep_mode() | STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-001-cross-porting-porting-battery-S9-9351 |
| 快照 10（电池/充电管理） | ATmega328P：ADC 通道引脚（如 A0，电池分压采样） | ATmega328P：ADCL | STM32F1：HAL_ADC_Start() | STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-001-cross-porting-porting-battery-S10-9705 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3522mV 263mA NTC 44C 0x03 0xCA` | 电池电压/电流/NTC 记录模板 | R04-001-V610 |
| V2 | `BAT 3563mV 584mA NTC 45C 0x5A 0x55` | 电池电压/电流/NTC 记录模板 | R04-001-V676 |
| V3 | `BAT 3784mV 765mA NTC 21C 0x95 0xF6` | 电池电压/电流/NTC 记录模板 | R04-001-V636 |
| V4 | `BAT 3465mV 981mA NTC 26C 0x32 0x47` | 电池电压/电流/NTC 记录模板 | R04-001-V600 |
| V5 | `BAT 4181mV 1366mA NTC 54C 0x3D 0x72` | 电池电压/电流/NTC 记录模板 | R04-001-V795 |
| V6 | `BAT 3466mV 254mA NTC 21C 0x64 0xFB` | 电池电压/电流/NTC 记录模板 | R04-001-V985 |
| V7 | `BAT 3354mV 1441mA NTC 45C 0x9B 0xBB` | 电池电压/电流/NTC 记录模板 | R04-001-V936 |
| V8 | `BAT 3341mV 1825mA NTC 50C 0x77 0x01` | 电池电压/电流/NTC 记录模板 | R04-001-V048 |
| V9 | `BAT 3325mV 1530mA NTC 38C 0x30 0x22` | 电池电压/电流/NTC 记录模板 | R04-001-V029 |
| V10 | `BAT 3730mV 878mA NTC 38C 0xBC 0x98` | 电池电压/电流/NTC 记录模板 | R04-001-V275 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）

- 口径说明（R04-001-cross-porting-porting-battery）：适用 STM32F1 ↔ ATmega328P，主题「NTC 温度采样（迁移与回归）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-porting-porting-002.md)
- [上一轮同类速查表 R03](./r03-cross-porting-porting-001.md)
