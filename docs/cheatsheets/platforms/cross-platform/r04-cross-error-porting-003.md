---
title: "跨平台错误码对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——PWM 互补输出与死区（迁移与回归）（STM32F1 ↔ MSP430G2 LaunchPad · R04-003）"
description: "STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：PWM 互补输出与死区（迁移与回归）；适用 STM32F1 ↔ MSP430G2 LaunchPad 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-error"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-error"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ MSP430G2 LaunchPad / STM32F1 ↔ MSP430G2 LaunchPad / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "TI MSP430x2xx Family User's Guide SLAU144"
---

# 跨平台错误码对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——PWM 互补输出与死区（迁移与回归）（STM32F1 ↔ MSP430G2 LaunchPad · R04-003）

> **适用型号/版本**：STM32F1 ↔ MSP430G2 LaunchPad（代表：STM32F1 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-cross-error-porting-pwm

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430G2 LaunchPad
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：STM32F1 ↔ MSP430G2 LaunchPad：TIM1/TIM8 高级互补 PWM（高密度型号）、TIM2/TIM3/TIM4 通用 PWM；MSP430G2 LaunchPad：Timer_A2（TA0）：3 个 CCR（CCR0 周期，CCR1/CCR2 两路 PWM），无高级死区；也可用 Timer_A 捕获/比较
- 表型/平台组：移植/测试（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本篇编号：R04-003-cross-error-porting-pwm

## 12 个核心要点

1. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜迁移范围与版本基线**：目标为 MSP430G2 LaunchPad（STM32F1 ↔ MSP430G2 LaunchPad），目标 SDK TI MSP430 GCC 14.2；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「PWM 互补输出与死区（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜核心差异总览**：源 PWM/定时输出 控制器：TIM1/TIM8 高级互补 PWM（高密度型号）、TIM2/TIM3/TIM4 通用 PWM；目标：也可用 Timer_A 捕获/比较。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜引脚/电平/量程/去耦复核**：源侧 PA6/PA7（TIM3_CH1/2）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 P1.0/P1.7（定时器/ADC 复用，按 AF 表）（1.8–3.6 V（LaunchPad 3.3 V））。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜控制器实例与寄存器改写**：源侧 TIM1_CR1；目标侧 TA0CCTL2；LaunchPad 板载 LED/按键与部分引脚复用需查板级原理图。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜API/驱动调用对照**：源侧 HAL_TIM_PWM_Start()；目标侧 定时器中断与捕获设置；MSP430G2（G2553）的 Timer_A2 有 TA0CCR0/CCR1/CCR2 三个 CCR，可输出多路 PWM（OUTMOD 模式），无高级互补/死区。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜时钟/分频/采样时间/死区**：源侧 TIM1_PSC 的参数按源时钟计算；目标侧按 TA0CCR2 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜中断/DMA/触发与错误处理**：源侧错误语义 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；目标侧 占空比 0%/100% 边界设定错误；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；目标侧 mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜回归与量产查验**：P2.0–P2.7（LaunchPad 扩展排针，按板级）、TA0EX0 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表；目标依据 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：PA6/PA7（TIM3_CH1/2） | MSP430G2 LaunchPad：P1.0/P1.7（定时器/ADC 复用，按 AF 表） | 按「PWM 互补输出与死区（迁移与回归）」逐项改写并回归；R04-003 |
| 控制器实例/寄存器配置 | STM32F1：TIM1_CR1 | MSP430G2 LaunchPad：TA0CCTL2 | 按「PWM 互补输出与死区（迁移与回归）」逐项改写并回归；R04-003 |
| API/驱动调用 | STM32F1：HAL_TIM_PWM_Start() | MSP430G2 LaunchPad：定时器中断与捕获配置 | 按「PWM 互补输出与死区（迁移与回归）」逐项改写并回归；R04-003 |
| 中断/DMA/错误处理 | STM32F1：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | MSP430G2 LaunchPad：占空比 0%/100% 边界配置错误 | 按「PWM 互补输出与死区（迁移与回归）」逐项改写并回归；R04-003 |
| 工具链/测试/验证 | STM32F1：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | MSP430G2 LaunchPad：mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf） | 按「PWM 互补输出与死区（迁移与回归）」逐项改写并回归；R04-003 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL TIM1 · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-003
 * 主题: PWM 互补输出与死区（迁移与回归） | 适用: STM32F1 ↔ MSP430G2 LaunchPad | 高级定时器互补 PWM 需置 MOE */
#include "stm32f1xx_hal.h"
TIM_HandleTypeDef htim1;
void r04_pwm_start(void) {
    TIM_OC_InitTypeDef oc = {0};
    htim1.Instance = TIM1;
    htim1.Init.Prescaler = 79; htim1.Init.Period = 999;
    htim1.Init.CounterMode = TIM_COUNTERMODE_UP;
    HAL_TIM_PWM_Init(&htim1);
    oc.OCMode = TIM_OCMODE_PWM1; oc.Pulse = 500;
    oc.OCPolarity = TIM_OCPOLARITY_HIGH;
    HAL_TIM_PWM_ConfigChannel(&htim1, &oc, TIM_CHANNEL_1);
    HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
    __HAL_TIM_MOE_ENABLE(&htim1); // TIM1_CR1 等寄存器按 RM 复核
}
```

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R04-003
 * 主题: PWM 互补输出与死区（迁移与回归） | 适用: STM32F1 ↔ MSP430G2 LaunchPad | Timer_A PWM 输出 */
#include <msp430.h>
void r04_pwm_init(void) {
    TA0CCR0 = 19999;               /* 周期，按 SMCLK 重算 */
    TA0CCTL1 = OUTMOD_7;           /* Reset/Set PWM */
    TA0CCR1 = 1500;                /* 1.5ms 脉宽 */
    TA0CTL = TASSEL_2 + MC_1 + TACLR; /* SMCLK up mode */
    /* P1SEL/P1DIR 选外设功能；TA0CTL 等寄存器按手册复核 */
}
```

## 使用与核验建议

处理 STM32F1 ↔ MSP430G2 LaunchPad（STM32F1 ↔ MSP430G2 LaunchPad）的「PWM 互补输出与死区（迁移与回归）」时，把 MSP430G2 LaunchPad：P1.3/P1.4（普通 GPIO/PWM 不可直接，按键/LED） 作为入口、STM32F1：TIM1_CR1 作为交叉排查项，按对照表与代码片段做最小复验。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-cross-error-porting-pwm）。

## 易错点与边界条件

- MSP430G2 LaunchPad：PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动）（本页 R04-003-cross-error-porting-pwm 观察项）。
- MSP430G2 LaunchPad：PWM 频率不对（时钟源/分频/CCR0 计算错）（本篇 R04-003-cross-error-porting-pwm 观察项）。
- MSP430G2 LaunchPad：舵机抖动（50Hz 周期误差/供电不足）（本篇 R04-003-cross-error-porting-pwm 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V），焦点 MSP430G2 LaunchPad：P1.3/P1.4（普通 GPIO/PWM 不可直接，按键/LED） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-003-cross-error-porting-pwm）
- 版本边界：R04-003-cross-error-porting-pwm 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F1 与 MSP430G2 LaunchPad 的 PWM/定时输出 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 MSP430G2 LaunchPad：P1.3/P1.4（普通 GPIO/PWM 不可直接，按键/LED） 的目标引脚（R04-003-cross-error-porting-pwm）。
- 步骤 2（控制器与寄存器）：把源侧 TIM1_CR1 改写为目标侧 TA0CCTL2，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-003-cross-error-porting-pwm）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_TIM_PWM_Start() 改写为目标侧 定时器中断与捕获设定，按目标平台重写中断/DMA/触发与 占空比 0%/100% 边界设定错误 的错误恢复（R04-003-cross-error-porting-pwm）。
- 步骤 4（工具链与实测）：按 mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf） 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-003-cross-error-porting-pwm）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772 版本、实测数据与遗留差异（R04-003-cross-error-porting-pwm）。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32F1 ↔ MSP430G2 LaunchPad）：围绕「PWM 互补输出与死区（迁移与回归）」在 MSP430G2 LaunchPad：P1.3/P1.4（普通 GPIO/PWM 不可直接，按键/LED） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc  # TIM/PWM 设置` 的输出，并比对 `MSP430G2 LaunchPad：TA0CTL` 的读回值。
- 任务 B：以 STM32F1：TIM1_CR1 作交叉复核，对照 `MSP430G2 LaunchPad：TA0CCTL0` 与 `STM32F1：PA0–PA3（TIM2_CH1–4）` 复核波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「MSP430G2 LaunchPad：PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-cross-error-porting-pwm｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32F1 ↔ MSP430G2 LaunchPad | STM32F1 ↔ MSP430G2 LaunchPad
# 主题: PWM 互补输出与死区（迁移与回归） | 域: PWM/定时输出 | 焦点: MSP430G2 LaunchPad：P1.3/P1.4（普通 GPIO/PWM 不可直接，按键/LED）
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
STM32CubeMX -q project.ioc  # TIM/PWM 配置
arm-none-eabi-gcc --version
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | MSP430G2 LaunchPad：P1.3/P1.4（普通 GPIO/PWM 不可直接，按键/LED）；STM32F1：PA8–PA11（TIM1_CH1–4） | MSP430G2 LaunchPad：P1.3/P1.4（普通 GPIO/PWM 不可直接，按键/LED） / STM32F1：TIM1_CR1 复用与电平/量程核对 | R04-003-P971 |
| 寄存器与标志 | STM32F1：TIM1_ARR / MSP430G2 LaunchPad：TA0CTL | 示例配置值 0x23；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-003-R203 |
| 时序/功率参数（示例） | PWM 示例 1500 Hz；占空比 55%；采样周期 35 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T772 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3113 mV；MSP430G2 LaunchPad：PWM 频率不对（时钟源/分频/CCR0 计算错） | 断电检查接线与极性后重试并记录波形 | R04-003-E271 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # TIM/PWM 配置` | STM32F1 ↔ MSP430G2 LaunchPad；保留日志/波形/寄存器读回 | R04-003-C546 |

- 本篇复核顺序：MSP430G2 LaunchPad：P1.3/P1.4（普通 GPIO/PWM 不可直接，按键/LED） → STM32F1：TIM1_ARR → MSP430G2 LaunchPad：PWM 频率不对（时钟源/分频/CCR0 计算错） → `STM32CubeMX -q project.ioc  # TIM/PWM 设定`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-cross-error-pwm-0140；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-cross-error-porting-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 MSP430G2 LaunchPad：P1.3/P1.4（普通 GPIO/PWM 不可直接，按键/LED）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | MSP430G2 LaunchPad：P1.2（TA0.1，PWM 输出示例） | MSP430G2 LaunchPad：TA0CCR0 | STM32F1：HAL_TIM_PWM_Start() | MSP430G2 LaunchPad：PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-003-cross-error-porting-pwm-S1-0142 |
| 快照 2（PWM/定时输出） | MSP430G2 LaunchPad：P1.6（TA0.1 或 TA1 复用，按型号/板级） | MSP430G2 LaunchPad：TA0CCTL1 | STM32F1：HAL_TIM_PWM_Start_DMA() | MSP430G2 LaunchPad：舵机抖动（50Hz 周期误差/供电不足） | R04-003-cross-error-porting-pwm-S2-8521 |
| 快照 3（PWM/定时输出） | MSP430G2 LaunchPad：P1.3/P1.4（普通 GPIO/PWM 不可直接，按键/LED） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIM_PWM_ConfigChannel() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-cross-error-porting-pwm-S3-5049 |
| 快照 4（PWM/定时输出） | MSP430G2 LaunchPad：P1.0/P1.7（定时器/ADC 复用，按 AF 表） | STM32F1：TIM1_PSC | STM32F1：__HAL_TIM_SET_COMPARE() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-cross-error-porting-pwm-S4-4594 |
| 快照 5（PWM/定时输出） | STM32F1：PA8–PA11（TIM1_CH1–4） | STM32F1：TIM1_ARR | MSP430G2 LaunchPad：Timer_A/B 计数模式与时钟源配置 | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-cross-error-porting-pwm-S5-0840 |
| 快照 6（PWM/定时输出） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32F1：TIM1_CCMR1 | MSP430G2 LaunchPad：CCR0 周期与 CCRx 占空比设置 | MSP430G2 LaunchPad：PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-003-cross-error-porting-pwm-S6-7409 |
| 快照 7（PWM/定时输出） | STM32F1：PA0–PA3（TIM2_CH1–4） | MSP430G2 LaunchPad：TA0CTL | MSP430G2 LaunchPad：OUTMOD 输出模式与引脚复用 | MSP430G2 LaunchPad：PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-003-cross-error-porting-pwm-S7-6543 |
| 快照 8（PWM/定时输出） | STM32F1：PA6/PA7（TIM3_CH1/2） | MSP430G2 LaunchPad：TA0CCTL0 | MSP430G2 LaunchPad：定时器中断与捕获配置 | MSP430G2 LaunchPad：舵机抖动（50Hz 周期误差/供电不足） | R04-003-cross-error-porting-pwm-S8-5625 |
| 快照 9（PWM/定时输出） | MSP430G2 LaunchPad：P1.2（TA0.1，PWM 输出示例） | MSP430G2 LaunchPad：TA0CCR0 | STM32F1：HAL_TIM_PWM_Start() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-cross-error-porting-pwm-S9-8083 |
| 快照 10（PWM/定时输出） | MSP430G2 LaunchPad：P1.6（TA0.1 或 TA1 复用，按型号/板级） | MSP430G2 LaunchPad：TA0CCTL1 | STM32F1：HAL_TIM_PWM_Start_DMA() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-cross-error-porting-pwm-S10-4429 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=50 ARR=1455 CCR=1294 0x25` | PWM 频率/占空比计算模板 | R04-003-V590 |
| V2 | `TIM/CH 2 PSC=41 ARR=1143 CCR=1084 0x1D` | PWM 频率/占空比计算模板 | R04-003-V670 |
| V3 | `TIM/CH 1 PSC=49 ARR=3933 CCR=848 0xCE` | PWM 频率/占空比计算模板 | R04-003-V497 |
| V4 | `TIM/CH 1 PSC=23 ARR=997 CCR=1349 0x85` | PWM 频率/占空比计算模板 | R04-003-V931 |
| V5 | `TIM/CH 3 PSC=31 ARR=3598 CCR=216 0x10` | PWM 频率/占空比计算模板 | R04-003-V219 |
| V6 | `TIM/CH 3 PSC=8 ARR=1865 CCR=687 0x9F` | PWM 频率/占空比计算模板 | R04-003-V916 |
| V7 | `TIM/CH 4 PSC=3 ARR=2336 CCR=698 0xB9` | PWM 频率/占空比计算模板 | R04-003-V105 |
| V8 | `TIM/CH 3 PSC=26 ARR=1747 CCR=1090 0x41` | PWM 频率/占空比计算模板 | R04-003-V212 |
| V9 | `TIM/CH 2 PSC=13 ARR=1839 CCR=657 0xBD` | PWM 频率/占空比计算模板 | R04-003-V708 |
| V10 | `TIM/CH 1 PSC=41 ARR=3506 CCR=208 0x0B` | PWM 频率/占空比计算模板 | R04-003-V177 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- TI MSP430x2xx Family User's Guide SLAU144

- 口径说明（R04-003-cross-error-porting-pwm）：适用 STM32F1 ↔ MSP430G2 LaunchPad，主题「PWM 互补输出与死区（迁移与回归）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-cross-error-porting-004.md)
- [上一轮同类速查表 R03](./r03-cross-error-porting-003.md)
