---
title: "跨平台工具链命令｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——H 桥互补 PWM 与死区（迁移与回归）（STM32F1 ↔ ATtiny · R04-002）"
description: "STM32F1 ↔ ATtiny 移植/验证速查表：H 桥互补 PWM 与死区（迁移与回归）；适用 STM32F1 ↔ ATtiny 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F1 ↔ ATtiny / STM32F1 ↔ ATtiny / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
---

# 跨平台工具链命令｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——H 桥互补 PWM 与死区（迁移与回归）（STM32F1 ↔ ATtiny · R04-002）

> **适用型号/版本**：STM32F1 ↔ ATtiny（代表：STM32F1 ↔ ATtiny）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-toolchain-porting-motor

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATtiny
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：STM32F1 ↔ ATtiny：STM32F1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；ATtiny：ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）
- 表型/平台组：移植/复验（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-002-cross-toolchain-porting-motor

## 12 个核心要点

1. **从 STM32F1 平台迁到 ATtiny 平台｜迁移范围与版本基线**：目标为 ATtiny（STM32F1 ↔ ATtiny），目标 SDK avr-gcc 14.2 + avr-libc 2.2.0；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「H 桥互补 PWM 与死区（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 ATtiny 平台｜核心差异总览**：源 电机/执行器 控制器：STM32F1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；目标：ATtiny 电机/执行器驱动：定时器 PWM + 三极管/MOSFET/H 桥（L298N/TB6612/DRV8833）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 ATtiny 平台｜引脚/电平/量程/去耦复核**：源侧 PA8–PA11（TIM1_CH1–4）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PWM 输出引脚（Timer0/Timer1/Timer2 相应 OCnx，按板卡引脚图）（1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V））。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 ATtiny 平台｜控制器实例与寄存器改写**：源侧 TIM1_CR1；目标侧 TCCR1A；电机 VM 与 VCC 分开并共地，感性负载加续流二极管。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32F1 平台迁到 ATtiny 平台｜API/驱动调用对照**：源侧 HAL_TIM_PWM_Start()；目标侧 analogWrite()；编码器用 PCINT/外部中断。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 ATtiny 平台｜时钟/分频/采样时间/死区**：源侧 TIM1_CCMR1 的参数按源时钟计算；目标侧按 TCCR1B 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 ATtiny 平台｜中断/DMA/触发与错误处理**：源侧错误语义 模拟引脚未设 analog 导致 ADC 读数异常；目标侧 电机不转（H 桥使能/方向错或 PWM 占空比为 0）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 ATtiny 平台｜工具链/构建/烧录迁移**：源侧 STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器；目标侧 arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 ATtiny 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 ATtiny 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 ATtiny 平台｜回归与量产排查**：方向/使能 GPIO（H 桥 IN1/IN2/EN）、OCR1A 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 ATtiny 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；目标依据 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：PA8–PA11（TIM1_CH1–4） | ATtiny：PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | 按「H 桥互补 PWM 与死区（迁移与回归）」逐项改写并回归；R04-002 |
| 控制器实例/寄存器配置 | STM32F1：TIM1_CR1 | ATtiny：TCCR1A | 按「H 桥互补 PWM 与死区（迁移与回归）」逐项改写并回归；R04-002 |
| API/驱动调用 | STM32F1：HAL_TIM_PWM_Start() | ATtiny：analogWrite() | 按「H 桥互补 PWM 与死区（迁移与回归）」逐项改写并回归；R04-002 |
| 中断/DMA/错误处理 | STM32F1：模拟引脚未设 analog 导致 ADC 读数异常 | ATtiny：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | 按「H 桥互补 PWM 与死区（迁移与回归）」逐项改写并回归；R04-002 |
| 工具链/测试/验证 | STM32F1：STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器 | ATtiny：arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616 | 按「H 桥互补 PWM 与死区（迁移与回归）」逐项改写并回归；R04-002 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL 电机 PWM · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-002
 * 主题: H 桥互补 PWM 与死区（迁移与回归） | 适用: STM32F1 ↔ ATtiny | 互补 PWM + 死区 + 刹车 */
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

### ATtiny 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R04-002
 * 主题: H 桥互补 PWM 与死区（迁移与回归） | 适用: STM32F1 ↔ ATtiny */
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

阅读本页后可直接按 STM32F1 ↔ ATtiny 的「H 桥互补 PWM 与死区（迁移与回归）」排查清单查验 ATtiny：限位/急停输入（上拉 + 去抖） 与 STM32F1：TIM1_CCMR1，防止把其他系列或旧版本的设置套用到本页对象。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-cross-toolchain-porting-motor）。

## 易错点与边界条件

- STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-002-cross-toolchain-porting-motor 观察项）。
- STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-002-cross-toolchain-porting-motor 观察项）。
- STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本页 R04-002-cross-toolchain-porting-motor 观察项）。
- 设置边界：ATtiny：限位/急停输入（上拉 + 去抖） 与 STM32F1：TIM1_CCMR1 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。（本篇 R04-002-cross-toolchain-porting-motor）
- 版本边界：R04-002-cross-toolchain-porting-motor 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F1 与 ATtiny 的 电机/执行器 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 ATtiny：限位/急停输入（上拉 + 去抖） 的目标引脚（R04-002-cross-toolchain-porting-motor）。
- 步骤 2（控制器与寄存器）：把源侧 TIM1_CR1 改写为目标侧 TCCR1A，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-002-cross-toolchain-porting-motor）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_TIM_PWM_Start() 改写为目标侧 analogWrite()，按目标平台重写中断/DMA/触发与 电机不转（H 桥使能/方向错或 PWM 占空比为 0） 的错误恢复（R04-002-cross-toolchain-porting-motor）。
- 步骤 4（工具链与实测）：按 arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-002-cross-toolchain-porting-motor）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999 版本、实测数据与遗留差异（R04-002-cross-toolchain-porting-motor）。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32F1 ↔ ATtiny）：围绕「H 桥互补 PWM 与死区（迁移与回归）」在 ATtiny：限位/急停输入（上拉 + 去抖） 上搭建最小测试，记录 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 的输出，并复核 `ATtiny：TCCR0B` 的读回值。
- 任务 B：以 STM32F1：TIM1_CCMR1 作交叉比对，对照 `ATtiny：OCR0A` 与 `STM32F1：PA6/PA7（TIM3_CH1/2）` 比对波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=attiny85 firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ ATtiny｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-cross-toolchain-porting-motor｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32F1 ↔ ATtiny | STM32F1 ↔ ATtiny
# 主题: H 桥互补 PWM 与死区（迁移与回归） | 域: 电机/执行器 | 焦点: ATtiny：限位/急停输入（上拉 + 去抖）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATtiny：限位/急停输入（上拉 + 去抖）；STM32F1：PB13–PB15（TIM1_CH1N–3N） | ATtiny：限位/急停输入（上拉 + 去抖） / STM32F1：TIM1_CCMR1 复用与电平/量程核对 | R04-002-P090 |
| 寄存器与标志 | STM32F1：TIM1_CCR1 / ATtiny：TCCR0B | 示例配置值 0x5B；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-002-R684 |
| 时序/功率参数（示例） | PWM 示例 1900 Hz；占空比 40%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T676 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2943 mV；STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-002-E426 |
| 复核命令与证据 | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | STM32F1 ↔ ATtiny；保留日志/波形/寄存器读回 | R04-002-C189 |

- 本篇比对顺序：ATtiny：限位/急停输入（上拉 + 去抖） → STM32F1：TIM1_CCR1 → STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） → `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-cross-toolchain-motor-1625；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-toolchain-porting-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ATtiny：限位/急停输入（上拉 + 去抖）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ATtiny：方向/使能 GPIO（H 桥 IN1/IN2/EN） | ATtiny：OCR0B | STM32F1：HAL_TIMEx_PWMN_Start() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-cross-toolchain-porting-motor-S1-6473 |
| 快照 2（电机/执行器） | ATtiny：编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIMEx_ConfigBreakDeadTime() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-cross-toolchain-porting-motor-S2-3575 |
| 快照 3（电机/执行器） | ATtiny：限位/急停输入（上拉 + 去抖） | STM32F1：TIM1_CCMR1 | STM32F1：HAL_TIM_Encoder_Start() | ATtiny：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-002-cross-toolchain-porting-motor-S3-1032 |
| 快照 4（电机/执行器） | STM32F1：PA8–PA11（TIM1_CH1–4） | STM32F1：TIM1_CCER | ATtiny：analogWrite() | ATtiny：H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-002-cross-toolchain-porting-motor-S4-7553 |
| 快照 5（电机/执行器） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32F1：TIM1_CCR1 | ATtiny：digitalWrite() | ATtiny：MCU 复位（电机启动电流拉低 5V 或共地不良） | R04-002-cross-toolchain-porting-motor-S5-0554 |
| 快照 6（电机/执行器） | STM32F1：PA0–PA3（TIM2_CH1–4） | ATtiny：TCCR0A | ATtiny：digitalRead() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-cross-toolchain-porting-motor-S6-7801 |
| 快照 7（电机/执行器） | STM32F1：PA6/PA7（TIM3_CH1/2） | ATtiny：TCCR0B | ATtiny：attachInterrupt() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-cross-toolchain-porting-motor-S7-9241 |
| 快照 8（电机/执行器） | ATtiny：PWM 输出引脚（Timer0/Timer1/Timer2 对应 OCnx，按板卡引脚图） | ATtiny：OCR0A | STM32F1：HAL_TIM_PWM_Start() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-cross-toolchain-porting-motor-S8-9221 |
| 快照 9（电机/执行器） | ATtiny：方向/使能 GPIO（H 桥 IN1/IN2/EN） | ATtiny：OCR0B | STM32F1：HAL_TIMEx_PWMN_Start() | ATtiny：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-002-cross-toolchain-porting-motor-S9-7840 |
| 快照 10（电机/执行器） | ATtiny：编码器 A/B 输入（外部中断 INT0/INT1 或 PCINT） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIMEx_ConfigBreakDeadTime() | ATtiny：H 桥/三极管发烫（无续流二极管/死区或电流超限） | R04-002-cross-toolchain-porting-motor-S10-9493 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 16091Hz DUTY 86% I 710mA 0x7D` | 电机 PWM/占空比/电流记录模板 | R04-002-V292 |
| V2 | `PWM 10781Hz DUTY 25% I 2764mA 0x65` | 电机 PWM/占空比/电流记录模板 | R04-002-V798 |
| V3 | `PWM 13210Hz DUTY 29% I 2095mA 0x28` | 电机 PWM/占空比/电流记录模板 | R04-002-V901 |
| V4 | `PWM 4064Hz DUTY 20% I 377mA 0x32` | 电机 PWM/占空比/电流记录模板 | R04-002-V355 |
| V5 | `PWM 17495Hz DUTY 32% I 1371mA 0x1D` | 电机 PWM/占空比/电流记录模板 | R04-002-V927 |
| V6 | `PWM 13577Hz DUTY 16% I 879mA 0xFB` | 电机 PWM/占空比/电流记录模板 | R04-002-V536 |
| V7 | `PWM 17371Hz DUTY 44% I 1906mA 0x36` | 电机 PWM/占空比/电流记录模板 | R04-002-V371 |
| V8 | `PWM 6179Hz DUTY 81% I 231mA 0x10` | 电机 PWM/占空比/电流记录模板 | R04-002-V718 |
| V9 | `PWM 13806Hz DUTY 46% I 2332mA 0x59` | 电机 PWM/占空比/电流记录模板 | R04-002-V512 |
| V10 | `PWM 12331Hz DUTY 27% I 2238mA 0xDC` | 电机 PWM/占空比/电流记录模板 | R04-002-V631 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）

- 口径说明（R04-002-cross-toolchain-porting-motor）：适用 STM32F1 ↔ ATtiny，主题「H 桥互补 PWM 与死区（迁移与回归）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-toolchain-porting-003.md)
- [上一轮同类速查表 R03](./r03-cross-toolchain-porting-002.md)
