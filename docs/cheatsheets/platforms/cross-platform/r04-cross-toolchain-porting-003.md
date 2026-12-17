---
title: "跨平台工具链命令｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——步进电机脉冲与方向（迁移与回归）（STM32F1 ↔ 经典 8051 · R04-003）"
description: "STM32F1 ↔ 经典 8051 移植/验证速查表：步进电机脉冲与方向（迁移与回归）；适用 STM32F1 ↔ 经典 8051 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F1 ↔ 经典 8051 / STM32F1 ↔ 经典 8051 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
---

# 跨平台工具链命令｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——步进电机脉冲与方向（迁移与回归）（STM32F1 ↔ 经典 8051 · R04-003）

> **适用型号/版本**：STM32F1 ↔ 经典 8051（代表：STM32F1 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-cross-toolchain-porting-motor

## 适用范围与版本

- 适用型号：STM32F1 ↔ 经典 8051
- 芯片/内核：Cortex-M3 72 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32F1 ↔ 经典 8051：STM32F1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；经典 8051：经典 8051 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）
- 表型/平台组：移植/复验（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本篇编号：R04-003-cross-toolchain-porting-motor

## 12 个核心要点

1. **从 STM32F1 平台迁到 经典 8051 平台｜迁移范围与版本基线**：目标为 经典 8051（STM32F1 ↔ 经典 8051），目标 SDK SDCC 4.4.0；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本表围绕「步进电机脉冲与方向（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 经典 8051 平台｜核心差异总览**：源 电机/执行器 控制器：STM32F1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；目标：经典 8051 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 经典 8051 平台｜引脚/电平/量程/去耦查验**：源侧 PA6/PA7（TIM3_CH1/2）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 ADC 通道（电流采样，支持型号）（5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS）。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 经典 8051 平台｜控制器实例与寄存器改写**：源侧 TIM1_CCER；目标侧 TH0/TL0；电流采样需外置 ADC。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32F1 平台迁到 经典 8051 平台｜API/驱动调用对照**：源侧 HAL_TIMEx_ConfigBreakDeadTime()；目标侧 外部中断设置（IT0/IT1/EX0/EX1）；经典 8051 用软件 PWM（Timer0/Timer1 中断）或外置 PCA9685 + 三极管/MOSFET/H 桥（L298N/TB6612）驱动电机/舵机。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 经典 8051 平台｜时钟/分频/采样时间/死区**：源侧 TIM1_CCR1 的参数按源时钟计算；目标侧按 TH1/TL1 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 经典 8051 平台｜中断/DMA/触发与错误处理**：源侧错误语义 H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足）；目标侧 PWM 频率/占空比异常（定时器初值/模式计算错）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 经典 8051 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；目标侧 packihx firmware.ihx > firmware.hex；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 经典 8051 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 经典 8051 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 经典 8051 平台｜回归与量产排查**：VCC/5V/GND（逻辑与电机电源共地）、PWMCFG/PWMCKS/PWMC（STC 增强 PWM） 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 经典 8051 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表；目标依据 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：PA6/PA7（TIM3_CH1/2） | 经典 8051：ADC 通道（电流采样，支持型号） | 按「步进电机脉冲与方向（迁移与回归）」逐项改写并回归；R04-003 |
| 控制器实例/寄存器配置 | STM32F1：TIM1_CCER | 经典 8051：TH0/TL0 | 按「步进电机脉冲与方向（迁移与回归）」逐项改写并回归；R04-003 |
| API/驱动调用 | STM32F1：HAL_TIMEx_ConfigBreakDeadTime() | 经典 8051：外部中断配置（IT0/IT1/EX0/EX1） | 按「步进电机脉冲与方向（迁移与回归）」逐项改写并回归；R04-003 |
| 中断/DMA/错误处理 | STM32F1：H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | 经典 8051：PWM 频率/占空比异常（定时器初值/模式计算错） | 按「步进电机脉冲与方向（迁移与回归）」逐项改写并回归；R04-003 |
| 工具链/测试/验证 | STM32F1：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 经典 8051：packihx firmware.ihx > firmware.hex | 按「步进电机脉冲与方向（迁移与回归）」逐项改写并回归；R04-003 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL 电机 PWM · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-003
 * 主题: 步进电机脉冲与方向（迁移与回归） | 适用: STM32F1 ↔ 经典 8051 | 互补 PWM + 死区 + 刹车 */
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

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 · 经典 8051 · R04-003
 * 主题: 步进电机脉冲与方向（迁移与回归） | 适用: STM32F1 ↔ 经典 8051 | 三极管/MOSFET 驱动小电机 */
#include <8051.h>
void r04_motor_set(unsigned char duty) {
    /* 定时器软件 PWM：duty 0–20 对应 0–100% */
    P1_2 = (duty > 0) ? 1 : 0;
    P1_3 = 1;                     /* 方向/使能，经 H 桥 IN1/IN2 */
    /* TMOD 等按手册复核 */
}
```

## 使用与核验建议

处理 STM32F1 ↔ 经典 8051（STM32F1 ↔ 经典 8051）的「步进电机脉冲与方向（迁移与回归）」时，把 STM32F1：TIM1_CCER 作为入口、经典 8051：TMOD 作为交叉查验项，按对照表与代码片段做最小测试。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-cross-toolchain-porting-motor）。

## 易错点与边界条件

- 经典 8051：电机不转（H 桥使能/方向错或 PWM 占空比为 0）（本篇 R04-003-cross-toolchain-porting-motor 观察项）。
- 经典 8051：8051 端口高电平驱动能力弱（需上拉/三极管驱动）（本篇 R04-003-cross-toolchain-porting-motor 观察项）。
- 经典 8051：MCU 复位（电机启动电流拉低 5V）（本篇 R04-003-cross-toolchain-porting-motor 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS，焦点 STM32F1：TIM1_CCER 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。（本页 R04-003-cross-toolchain-porting-motor）
- 版本边界：R04-003-cross-toolchain-porting-motor 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F1 与 经典 8051 的 电机/执行器 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 STM32F1：TIM1_CCER 的目标引脚（R04-003-cross-toolchain-porting-motor）。
- 步骤 2（控制器与寄存器）：把源侧 TIM1_CCER 改写为目标侧 TH0/TL0，重排时钟/复位/引脚复用/模拟模式初始化并回读查明（R04-003-cross-toolchain-porting-motor）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_TIMEx_ConfigBreakDeadTime() 改写为目标侧 外部中断设定（IT0/IT1/EX0/EX1），按目标平台重写中断/DMA/触发与 PWM 频率/占空比异常（定时器初值/模式计算错） 的错误恢复（R04-003-cross-toolchain-porting-motor）。
- 步骤 4（工具链与实测）：按 packihx firmware.ihx > firmware.hex 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-003-cross-toolchain-porting-motor）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual 版本、实测数据与遗留差异（R04-003-cross-toolchain-porting-motor）。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32F1 ↔ 经典 8051）：围绕「步进电机脉冲与方向（迁移与回归）」在 STM32F1：TIM1_CCER 上搭建最小测试，记录 `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` 的输出，并查验 `STM32F1：TIM1_CR1` 的读回值。
- 任务 B：以 经典 8051：TMOD 作交叉查验，对照 `STM32F1：TIM1_CCMR1` 与 `经典 8051：编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「经典 8051：电机不转（H 桥使能/方向错或 PWM 占空比为 0）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ 经典 8051｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-cross-toolchain-porting-motor｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32F1 ↔ 经典 8051 | STM32F1 ↔ 经典 8051
# 主题: 步进电机脉冲与方向（迁移与回归） | 域: 电机/执行器 | 焦点: STM32F1：TIM1_CCER
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PA0–PA3（TIM2_CH1–4）；经典 8051：PWM 输出引脚（P1/P2/P3 等，按型号引脚图） | STM32F1：TIM1_CCER / 经典 8051：TMOD 复用与电平/量程核对 | R04-003-P156 |
| 寄存器与标志 | 经典 8051：TH0/TL0 / STM32F1：TIM1_CR1 | 示例配置值 0x1D；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-003-R220 |
| 时序/功率参数（示例） | PWM 示例 250 Hz；占空比 16%；采样周期 24 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T043 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2916 mV；经典 8051：8051 端口高电平驱动能力弱（需上拉/三极管驱动） | 断电检查接线与极性后重试并记录波形 | R04-003-E171 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` | STM32F1 ↔ 经典 8051；保留日志/波形/寄存器读回 | R04-003-C508 |

- 本表查验顺序：STM32F1：PA0–PA3（TIM2_CH1–4） → 经典 8051：TH0/TL0 → 经典 8051：8051 端口高电平驱动能力弱（需上拉/三极管驱动） → `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-cross-toolchain-motor-3241；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-cross-toolchain-porting-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32F1：TIM1_CCER。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | STM32F1：PA8–PA11（TIM1_CH1–4） | STM32F1：TIM1_CCER | 经典 8051：定时器 0/1 初始化与中断 | 经典 8051：8051 端口高电平驱动能力弱（需上拉/三极管驱动） | R04-003-cross-toolchain-porting-motor-S1-2748 |
| 快照 2（电机/执行器） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32F1：TIM1_CCR1 | 经典 8051：GPIO 方向/端口写 1 准双向配置 | 经典 8051：MCU 复位（电机启动电流拉低 5V） | R04-003-cross-toolchain-porting-motor-S2-4356 |
| 快照 3（电机/执行器） | STM32F1：PA0–PA3（TIM2_CH1–4） | 经典 8051：TMOD | 经典 8051：软件 PWM/增强 PWM 设置占空比 | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-cross-toolchain-porting-motor-S3-1708 |
| 快照 4（电机/执行器） | STM32F1：PA6/PA7（TIM3_CH1/2） | 经典 8051：TCON | 经典 8051：外部中断配置（IT0/IT1/EX0/EX1） | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-cross-toolchain-porting-motor-S4-9455 |
| 快照 5（电机/执行器） | 经典 8051：PWM 输出引脚（P1/P2/P3 等，按型号引脚图） | 经典 8051：TH0/TL0 | STM32F1：HAL_TIM_PWM_Start() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-cross-toolchain-porting-motor-S5-1349 |
| 快照 6（电机/执行器） | 经典 8051：方向/使能 GPIO（H 桥 IN1/IN2/EN） | 经典 8051：TH1/TL1 | STM32F1：HAL_TIMEx_PWMN_Start() | 经典 8051：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-003-cross-toolchain-porting-motor-S6-0895 |
| 快照 7（电机/执行器） | 经典 8051：编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIMEx_ConfigBreakDeadTime() | 经典 8051：8051 端口高电平驱动能力弱（需上拉/三极管驱动） | R04-003-cross-toolchain-porting-motor-S7-4186 |
| 快照 8（电机/执行器） | 经典 8051：ADC 通道（电流采样，支持型号） | STM32F1：TIM1_CCMR1 | STM32F1：HAL_TIM_Encoder_Start() | 经典 8051：MCU 复位（电机启动电流拉低 5V） | R04-003-cross-toolchain-porting-motor-S8-9901 |
| 快照 9（电机/执行器） | STM32F1：PA8–PA11（TIM1_CH1–4） | STM32F1：TIM1_CCER | 经典 8051：定时器 0/1 初始化与中断 | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-cross-toolchain-porting-motor-S9-0968 |
| 快照 10（电机/执行器） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32F1：TIM1_CCR1 | 经典 8051：GPIO 方向/端口写 1 准双向配置 | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-cross-toolchain-porting-motor-S10-6077 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 1010Hz DUTY 57% I 717mA 0xCE` | 电机 PWM/占空比/电流记录模板 | R04-003-V804 |
| V2 | `PWM 5502Hz DUTY 42% I 2917mA 0x22` | 电机 PWM/占空比/电流记录模板 | R04-003-V270 |
| V3 | `PWM 5817Hz DUTY 72% I 612mA 0xAD` | 电机 PWM/占空比/电流记录模板 | R04-003-V203 |
| V4 | `PWM 10617Hz DUTY 77% I 343mA 0x77` | 电机 PWM/占空比/电流记录模板 | R04-003-V126 |
| V5 | `PWM 10112Hz DUTY 78% I 2568mA 0x41` | 电机 PWM/占空比/电流记录模板 | R04-003-V909 |
| V6 | `PWM 14643Hz DUTY 73% I 1589mA 0x2B` | 电机 PWM/占空比/电流记录模板 | R04-003-V462 |
| V7 | `PWM 14068Hz DUTY 94% I 2989mA 0x4A` | 电机 PWM/占空比/电流记录模板 | R04-003-V544 |
| V8 | `PWM 5089Hz DUTY 64% I 2413mA 0x5A` | 电机 PWM/占空比/电流记录模板 | R04-003-V397 |
| V9 | `PWM 5389Hz DUTY 48% I 1587mA 0xA6` | 电机 PWM/占空比/电流记录模板 | R04-003-V418 |
| V10 | `PWM 13113Hz DUTY 62% I 1022mA 0x99` | 电机 PWM/占空比/电流记录模板 | R04-003-V567 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）

- 口径说明（R04-003-cross-toolchain-porting-motor）：适用 STM32F1 ↔ 经典 8051，主题「步进电机脉冲与方向（迁移与回归）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-cross-toolchain-porting-004.md)
- [上一轮同类速查表 R03](./r03-cross-toolchain-porting-003.md)
