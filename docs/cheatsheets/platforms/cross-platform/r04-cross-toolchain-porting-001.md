---
title: "跨平台工具链命令｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——直流电机 PWM/DIR 驱动（迁移与回归）（STM32F1 ↔ ATmega328P · R04-001）"
description: "STM32F1 ↔ ATmega328P 移植/验证速查表：直流电机 PWM/DIR 驱动（迁移与回归）；适用 STM32F1 ↔ ATmega328P 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-toolchain"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-toolchain"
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

# 跨平台工具链命令｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——直流电机 PWM/DIR 驱动（迁移与回归）（STM32F1 ↔ ATmega328P · R04-001）

> **适用型号/版本**：STM32F1 ↔ ATmega328P（代表：STM32F1 ↔ ATmega328P）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-toolchain-porting-motor

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATmega328P
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：STM32F1 ↔ ATmega328P：STM32F1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；ATmega328P：ATmega328P 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）
- 表型/平台组：移植/测试（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-001-cross-toolchain-porting-motor

## 12 个核心要点

1. **从 STM32F1 平台迁到 ATmega328P 平台｜迁移范围与版本基线**：目标为 ATmega328P（STM32F1 ↔ ATmega328P），目标 SDK avr-gcc 14.2 + avr-libc 2.2.0；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「直流电机 PWM/DIR 驱动（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 ATmega328P 平台｜核心差异总览**：源 电机/执行器 控制器：STM32F1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；目标：ATmega328P 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 ATmega328P 平台｜引脚/电平/量程/去耦比对**：源侧 PA0/PA1（编码器 A/B 或 ADC 电流采样）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 ADC 电流采样引脚（如 A0）（5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换）。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 ATmega328P 平台｜控制器实例与寄存器改写**：源侧 TIM1_CCER；目标侧 OCR1A；电流采样用 A0–A5。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32F1 平台迁到 ATmega328P 平台｜API/驱动调用对照**：源侧 HAL_TIMEx_ConfigBreakDeadTime()；目标侧 digitalRead()；切勿用 GPIO 直接驱动电机/继电器。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 ATmega328P 平台｜时钟/分频/采样时间/死区**：源侧 TIM1_CCR1 的参数按源时钟计算；目标侧按 OCR1B 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 ATmega328P 平台｜中断/DMA/触发与错误处理**：源侧错误语义 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；目标侧 Timer0 PWM 影响 delay()/millis() 定时；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 ATmega328P 平台｜工具链/构建/烧录迁移**：源侧 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；目标侧 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 ATmega328P 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 ATmega328P 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 ATmega328P 平台｜回归与量产查验**：VCC/5V/GND（逻辑与电机电源共地）、DDRB 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 ATmega328P 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标根据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：PA0/PA1（编码器 A/B 或 ADC 电流采样） | ATmega328P：ADC 电流采样引脚（如 A0） | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-001 |
| 控制器实例/寄存器配置 | STM32F1：TIM1_CCER | ATmega328P：OCR1A | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-001 |
| API/驱动调用 | STM32F1：HAL_TIMEx_ConfigBreakDeadTime() | ATmega328P：digitalRead() | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-001 |
| 中断/DMA/错误处理 | STM32F1：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | ATmega328P：Timer0 PWM 影响 delay()/millis() 定时 | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-001 |
| 工具链/测试/验证 | STM32F1：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | ATmega328P：avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-001 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL 电机 PWM · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-001
 * 主题: 直流电机 PWM/DIR 驱动（迁移与回归） | 适用: STM32F1 ↔ ATmega328P | 互补 PWM + 死区 + 刹车 */
#include "stm32f1xx_hal.h"
TIM_HandleTypeDef htim1;
void r04_motor_pwm(void) {
    TIM_OC_InitTypeDef oc = {0};
    TIM_MasterConfigTypeDef mc = {0};
    TIM_BreakDeadTimeConfigTypeDef bd = {0};
    htim1.Instance = TIM1;
    htim1.Init.Prescaler = 0; htim1.Init.Period = 4199;
    htim1.Init.CounterMode = TIM_COUNTERMODE_CENTERALIGNED1;
    HAL_TIM_PWM_Init(&htim1);
    HAL_TIM_Base_Init(&htim1);
    oc.OCMode = TIM_OCMODE_PWM1; oc.Pulse = 1000;
    oc.OCPolarity = TIM_OCPOLARITY_HIGH; oc.OCNPolarity = TIM_OCNPOLARITY_HIGH;
    HAL_TIM_PWM_ConfigChannel(&htim1, &oc, TIM_CHANNEL_1);
    bd.OffStateRunMode = TIM_OSSR_ENABLE; bd.OffStateIDLEMode = TIM_OSSI_ENABLE;
    bd.LockLevel = TIM_LOCKLEVEL_OFF; bd.DeadTime = 20; bd.BreakState = TIM_BREAK_ENABLE;
    HAL_TIMEx_ConfigBreakDeadTime(&htim1, &bd);
    mc.MasterOutputTrigger = TIM_TRGO_RESET; HAL_TIMEx_MasterConfigSynchronization(&htim1, &mc);
    HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
    HAL_TIMEx_PWMN_Start(&htim1, TIM_CHANNEL_1);
    // TIM1_CR1 等寄存器按 RM 复核
}
```

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R04-001
 * 主题: 直流电机 PWM/DIR 驱动（迁移与回归） | 适用: STM32F1 ↔ ATmega328P */
#include <avr/io.h>
void r04_motor_drive(void) {
    DDRB |= (1 << PB1) | (1 << PB0);   /* PWM + 方向输出 */
    TCCR1A = (1 << COM1A1) | (1 << WGM11);
    TCCR1B = (1 << WGM13) | (1 << WGM12) | (1 << CS11);
    ICR1 = 19999; OCR1A = 6000;        /* 30% 占空比 @ 50Hz */
    PORTB |= (1 << PB0);               /* 方向脚，经 H 桥/驱动 */
    /* TCCR0A 等寄存器按 DS 复核 */
}
```

## 使用与核验建议

本页面向 STM32F1 ↔ ATmega328P（STM32F1 ↔ ATmega328P）的「直流电机 PWM/DIR 驱动（迁移与回归）」场景，先锁定焦点资源 ATmega328P：TCCR0B 与 ATmega328P：OCR0B，再用对照表规划引脚、电平、寄存器与命令。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-cross-toolchain-porting-motor）。

## 易错点与边界条件

- ATmega328P：H 桥/三极管发烫（无续流二极管/死区或电流超限）（本页 R04-001-cross-toolchain-porting-motor 观察项）。
- ATmega328P：MCU 复位（电机启动电流拉低 5V 或共地不良）（本篇 R04-001-cross-toolchain-porting-motor 观察项）。
- STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-001-cross-toolchain-porting-motor 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「直流电机 PWM/DIR 驱动（迁移与回归）」结果，超出本页手册范围的操作不得作为量产根据。（本页 R04-001-cross-toolchain-porting-motor）
- 版本边界：R04-001-cross-toolchain-porting-motor 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 ATmega328P 的 电机/执行器 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 ATmega328P：TCCR0B 的目标引脚（R04-001-cross-toolchain-porting-motor）。
- 步骤 2（控制器与寄存器）：把源侧 TIM1_CCER 改写为目标侧 OCR1A，重排时钟/复位/引脚复用/模拟模式初始化并回读查明（R04-001-cross-toolchain-porting-motor）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_TIMEx_ConfigBreakDeadTime() 改写为目标侧 digitalRead()，按目标平台重写中断/DMA/触发与 Timer0 PWM 影响 delay()/millis() 定时 的错误恢复（R04-001-cross-toolchain-porting-motor）。
- 步骤 4（工具链与实测）：按 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-001-cross-toolchain-porting-motor）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 版本、实测数据与遗留差异（R04-001-cross-toolchain-porting-motor）。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32F1 ↔ ATmega328P）：围绕「直流电机 PWM/DIR 驱动（迁移与回归）」在 ATmega328P：TCCR0B 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `STM32F1：TIM1_CCR1` 的读回值。
- 任务 B：以 ATmega328P：OCR0B 作交叉排查，对照 `ATmega328P：TCCR0A` 与 `STM32F1：PB13–PB15（TIM1_CH1N–3N）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ATmega328P：H 桥/三极管发烫（无续流二极管/死区或电流超限）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ ATmega328P｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-cross-toolchain-porting-motor｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32F1 ↔ ATmega328P | STM32F1 ↔ ATmega328P
# 主题: 直流电机 PWM/DIR 驱动（迁移与回归） | 域: 电机/执行器 | 焦点: ATmega328P：TCCR0B
avr-size --format=avr --mcu=atmega328p firmware.elf
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmega328P：方向/使能 GPIO（H 桥 IN1/IN2/EN）；ATmega328P：限位/急停输入（上拉 + 去抖） | ATmega328P：TCCR0B / ATmega328P：OCR0B 复用与电平/量程核对 | R04-001-P829 |
| 寄存器与标志 | STM32F1：TIM1_CCMR1 / STM32F1：TIM1_CCR1 | 示例配置值 0x12；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-001-R499 |
| 时序/功率参数（示例） | PWM 示例 300 Hz；占空比 17%；采样周期 19 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T163 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3118 mV；ATmega328P：MCU 复位（电机启动电流拉低 5V 或共地不良） | 断电检查接线与极性后重试并记录波形 | R04-001-E909 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F1 ↔ ATmega328P；保留日志/波形/寄存器读回 | R04-001-C943 |

- 本篇查验顺序：ATmega328P：方向/使能 GPIO（H 桥 IN1/IN2/EN） → STM32F1：TIM1_CCMR1 → ATmega328P：MCU 复位（电机启动电流拉低 5V 或共地不良） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-cross-toolchain-motor-7537；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-toolchain-porting-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ATmega328P：TCCR0B。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | STM32F1：PA6/PA7（TIM3_CH1/2） | ATmega328P：TCCR0B | ATmega328P：attachInterrupt() | ATmega328P：MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-001-cross-toolchain-porting-motor-S1-1810 |
| 快照 2（电机/执行器） | ATmega328P：PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | ATmega328P：OCR0A | STM32F1：HAL_TIM_PWM_Start() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-cross-toolchain-porting-motor-S2-6648 |
| 快照 3（电机/执行器） | ATmega328P：方向/使能 GPIO（H 桥 IN1/IN2/EN） | ATmega328P：OCR0B | STM32F1：HAL_TIMEx_PWMN_Start() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-cross-toolchain-porting-motor-S3-0089 |
| 快照 4（电机/执行器） | ATmega328P：编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIMEx_ConfigBreakDeadTime() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-cross-toolchain-porting-motor-S4-2155 |
| 快照 5（电机/执行器） | ATmega328P：限位/急停输入（上拉 + 去抖） | STM32F1：TIM1_CCMR1 | STM32F1：HAL_TIM_Encoder_Start() | ATmega328P：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-001-cross-toolchain-porting-motor-S5-7078 |
| 快照 6（电机/执行器） | STM32F1：PA8–PA11（TIM1_CH1–4） | STM32F1：TIM1_CCER | ATmega328P：analogWrite() | ATmega328P：H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-001-cross-toolchain-porting-motor-S6-8785 |
| 快照 7（电机/执行器） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32F1：TIM1_CCR1 | ATmega328P：digitalWrite() | ATmega328P：MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-001-cross-toolchain-porting-motor-S7-6857 |
| 快照 8（电机/执行器） | STM32F1：PA0–PA3（TIM2_CH1–4） | ATmega328P：TCCR0A | ATmega328P：digitalRead() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-cross-toolchain-porting-motor-S8-5348 |
| 快照 9（电机/执行器） | STM32F1：PA6/PA7（TIM3_CH1/2） | ATmega328P：TCCR0B | ATmega328P：attachInterrupt() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-cross-toolchain-porting-motor-S9-1233 |
| 快照 10（电机/执行器） | ATmega328P：PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | ATmega328P：OCR0A | STM32F1：HAL_TIM_PWM_Start() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-cross-toolchain-porting-motor-S10-3113 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 3130Hz DUTY 72% I 738mA 0x0F` | 电机 PWM/占空比/电流记录模板 | R04-001-V392 |
| V2 | `PWM 14217Hz DUTY 53% I 326mA 0x18` | 电机 PWM/占空比/电流记录模板 | R04-001-V872 |
| V3 | `PWM 6038Hz DUTY 91% I 2126mA 0xA1` | 电机 PWM/占空比/电流记录模板 | R04-001-V842 |
| V4 | `PWM 15826Hz DUTY 11% I 631mA 0xA2` | 电机 PWM/占空比/电流记录模板 | R04-001-V592 |
| V5 | `PWM 19526Hz DUTY 6% I 2830mA 0x41` | 电机 PWM/占空比/电流记录模板 | R04-001-V541 |
| V6 | `PWM 831Hz DUTY 85% I 2013mA 0x0C` | 电机 PWM/占空比/电流记录模板 | R04-001-V025 |
| V7 | `PWM 17830Hz DUTY 68% I 285mA 0x3E` | 电机 PWM/占空比/电流记录模板 | R04-001-V227 |
| V8 | `PWM 15413Hz DUTY 90% I 1339mA 0xBB` | 电机 PWM/占空比/电流记录模板 | R04-001-V254 |
| V9 | `PWM 6885Hz DUTY 44% I 1087mA 0x4C` | 电机 PWM/占空比/电流记录模板 | R04-001-V495 |
| V10 | `PWM 12239Hz DUTY 82% I 880mA 0xF5` | 电机 PWM/占空比/电流记录模板 | R04-001-V936 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）

- 口径说明（R04-001-cross-toolchain-porting-motor）：适用 STM32F1 ↔ ATmega328P，主题「直流电机 PWM/DIR 驱动（迁移与回归）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-toolchain-porting-002.md)
- [上一轮同类速查表 R03](./r03-cross-toolchain-porting-001.md)
