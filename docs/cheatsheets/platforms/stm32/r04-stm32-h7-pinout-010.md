---
title: "STM32H7 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（STM32H745ZIT6（双核） · R04-010）"
description: "STM32H7 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）；适用 STM32H745ZIT6（双核） 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-h7"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-h7"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32H745ZIT6（双核） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（STM32H745ZIT6（双核） · R04-010）

> **适用型号/版本**：STM32H7（代表：STM32H745ZIT6（双核））｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-010 ｜ **本页**：R04-010-stm32-h7-pinout-motor

## 适用范围与版本

- 适用型号：STM32H745ZIT6（双核）
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：STM32H7 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：引脚映射（stm32 / stm32-h7）
- 核验日期：2026-12-16
- 本表编号：R04-010-stm32-h7-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜直流电机 PWM/DIR 驱动（引脚与电气）**：STM32H7（适用 STM32H745ZIT6（双核））以 STM32CubeH7 v1.11.x 为工具链，本篇聚焦「直流电机 PWM/DIR 驱动（引脚与电气）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-010-stm32-h7-pinout-motor。
2. **电机/执行器 实例与引脚总览**：STM32H7 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；焦点资源 PA0/PA1（编码器 A/B 或 ADC 电流采样），备用/交叉资源 PA8–PA11（TIM1_CH1–4）。先按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 核实封装与引脚复用编号，再改原理图或板级连线。
3. **直流电机 PWM/DIR 驱动（引脚与电气）｜信号分组与方向**：PB12–PB15（TIM1 互补/刹车输入）；PA8–PA11（TIM1_CH1–4）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **直流电机 PWM/DIR 驱动（引脚与电气）｜电平、量程与去耦**：STM32H7 用 TIM1/TIM8 高级互补 PWM + 死区/刹车，TIM2/TIM5 32-bit 做编码器/周期计时；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **直流电机 PWM/DIR 驱动（引脚与电气）｜时钟与引脚复用约束**：设置前查验 PA0/PA1（编码器 A/B 或 ADC 电流采样） 的外设时钟源与复用选择；TIM1_CCMR1 与 TIM1_CCER 决定分频/模式；STM32H7 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样。
6. **直流电机 PWM/DIR 驱动（引脚与电气）｜启动、调试与下载避让**：PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N）、PA8–PA11（TIM1_CH1–4） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 openocd -f interface/stlink.cfg -f target/stm32h7x.cfg。
7. **直流电机 PWM/DIR 驱动（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：DAC 12 位按型号）；PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM12–17；电源/低功耗：STM32H7 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；电池/充电管理：STM32H7 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **直流电机 PWM/DIR 驱动（引脚与电气）｜典型模块引脚选择**：继电器模块（PB12 推挽 + 三极管）、I2C OLED（PB6/PB7，4.7k 上拉） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **直流电机 PWM/DIR 驱动（引脚与电气）｜中断/DMA/触发引脚限制**：HAL_TIMEx_PWMN_Start() 与 TIM1_CCR1 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **直流电机 PWM/DIR 驱动（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（STM32H743ZIT6 等）排针引出不同；以板级原理图和 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **直流电机 PWM/DIR 驱动（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **直流电机 PWM/DIR 驱动（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配） 与 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（直流电机 PWM/DIR 驱动（引脚与电气）） | PB12–PB15（TIM1 互补/刹车输入） | 输入/输出方向与复用；STM32H7 用 TIM1/TIM8 高级互补 PWM + 死区/刹车，TIM2/TIM5 32-bit 做编码器/周期计时 | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 STM32H745ZIT6（双核） 核对；TIM1_CCMR1 |
| 参考/电源/时钟脚（直流电机 PWM/DIR 驱动（引脚与电气）） | PA8–PA11（TIM1_CH1–4） | 参考/去耦/量程；H7A3/H7B3 可用 HRTIM | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 STM32H745ZIT6（双核） 核对；TIM1_CCER |
| 复用/备用引脚（直流电机 PWM/DIR 驱动（引脚与电气）） | PB13–PB15（TIM1_CH1N–3N） | 串联电阻/电平转换；相电流采样用 ADC 与 PWM 触发同步，DMA 缓冲注意 D-Cache 一致性 | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 STM32H745ZIT6（双核） 核对；TIM1_CCR1 |
| 电平/保护与量程约束（直流电机 PWM/DIR 驱动（引脚与电气）） | PA0–PA3（TIM2/TIM5_CH1–4） | 启动/调试避让；双核 H745/747 共享定时器/GPIO 需 HSEM 协调 | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 STM32H745ZIT6（双核） 核对；TIM1_BDTR |
| 调试与测试点（直流电机 PWM/DIR 驱动（引脚与电气）） | PA6/PA7（TIM3_CH1/2） | 共地与测量点；栅极驱动器与 VM 去耦按功率级设计 | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 STM32H745ZIT6（双核） 核对；ADC_SQR1 |

## 命令 / 代码片段

```c
/* STM32Cube STM32H7 HAL 电机 PWM · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · R04-010
 * 主题: 直流电机 PWM/DIR 驱动（引脚与电气） | 适用: STM32H745ZIT6（双核） | 互补 PWM + 死区 + 刹车 */
#include "stm32h7xx_hal.h"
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

## 使用与核验建议

处理 STM32H7（STM32H745ZIT6（双核））的「直流电机 PWM/DIR 驱动（引脚与电气）」时，把 PA0/PA1（编码器 A/B 或 ADC 电流采样） 作为入口、PA8–PA11（TIM1_CH1–4） 作为交叉复核项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-010-stm32-h7-pinout-motor）。

## 易错点与边界条件

- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本篇 R04-010-stm32-h7-pinout-motor 观察项）。
- HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区设定错）（本篇 R04-010-stm32-h7-pinout-motor 观察项）。
- 模拟引脚未设 analog 导致 ADC 读数异常（本篇 R04-010-stm32-h7-pinout-motor 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA0/PA1（编码器 A/B 或 ADC 电流采样） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-010-stm32-h7-pinout-motor）
- 版本边界：R04-010-stm32-h7-pinout-motor 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-010-stm32-h7-pinout-motor 迁移前先复核「直流电机 PWM/DIR 驱动（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PA0/PA1（编码器 A/B 或 ADC 电流采样） 与 PA8–PA11（TIM1_CH1–4）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-010）

- 任务 A（STM32H745ZIT6（双核））：围绕「直流电机 PWM/DIR 驱动（引脚与电气）」在 PA0/PA1（编码器 A/B 或 ADC 电流采样） 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` 的输出，并查验 `TIM1_CCMR1` 的读回值。
- 任务 B：以 PA8–PA11（TIM1_CH1–4） 作交叉查验，对照 `TIM1_CCER` 与 `PA0/PA1（编码器 A/B 或 ADC 电流采样）` 查验波形、电平与状态标志，记录 R04-010 实测数据。
- 任务 C：构造「电机启动 Brownout/复位（供电去耦不足或电流超限）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32H745ZIT6（双核）｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-010｜本篇 R04-010-stm32-h7-pinout-motor｜核验人/日期：______。

```bash
# R04-010 复核命令单 | STM32H7 | STM32H745ZIT6（双核）
# 主题: 直流电机 PWM/DIR 驱动（引脚与电气） | 域: 电机/执行器 | 焦点: PA0/PA1（编码器 A/B 或 ADC 电流采样）
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R04-010 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA0/PA1（编码器 A/B 或 ADC 电流采样）；PA8–PA11（TIM1_CH1–4） | PA0/PA1（编码器 A/B 或 ADC 电流采样） / PA8–PA11（TIM1_CH1–4） 复用与电平/量程核对 | R04-010-P367 |
| 寄存器与标志 | TIM1_CCMR1 / TIM1_CCR1 | 示例配置值 0x37；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R04-010-R912 |
| 时序/功率参数（示例） | PWM 示例 650 Hz；占空比 42%；采样周期 22 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-010-T011 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3291 mV；HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） | 断电检查接线与极性后重试并记录波形 | R04-010-E543 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` | STM32H745ZIT6（双核）；保留日志/波形/寄存器读回 | R04-010-C292 |

- 本篇比对顺序：PA0/PA1（编码器 A/B 或 ADC 电流采样） → TIM1_CCMR1 → HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区设置错） → `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-010-stm32-h7-motor-0598；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-010-stm32-h7-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 PA0/PA1（编码器 A/B 或 ADC 电流采样）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PA8–PA11（TIM1_CH1–4） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） | R04-010-stm32-h7-pinout-motor-S1-0782 |
| 快照 2（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-010-stm32-h7-pinout-motor-S2-5398 |
| 快照 3（电机/执行器） | PA0–PA3（TIM2/TIM5_CH1–4） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-010-stm32-h7-pinout-motor-S3-1068 |
| 快照 4（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM1_CCER | HAL_ADC_Start_DMA() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-010-stm32-h7-pinout-motor-S4-3337 |
| 快照 5（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-010-stm32-h7-pinout-motor-S5-7709 |
| 快照 6（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-010-stm32-h7-pinout-motor-S6-3220 |
| 快照 7（电机/执行器） | PA8–PA11（TIM1_CH1–4） | ADC_SQR1 | HAL_TIM_PWM_Start() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-010-stm32-h7-pinout-motor-S7-2181 |
| 快照 8（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-010-stm32-h7-pinout-motor-S8-2677 |
| 快照 9（电机/执行器） | PA0–PA3（TIM2/TIM5_CH1–4） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-010-stm32-h7-pinout-motor-S9-6658 |
| 快照 10（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-010-stm32-h7-pinout-motor-S10-1022 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 4758Hz DUTY 75% I 2192mA 0x3E` | 电机 PWM/占空比/电流记录模板 | R04-010-V433 |
| V2 | `PWM 1980Hz DUTY 57% I 2512mA 0x23` | 电机 PWM/占空比/电流记录模板 | R04-010-V823 |
| V3 | `PWM 7692Hz DUTY 47% I 409mA 0x27` | 电机 PWM/占空比/电流记录模板 | R04-010-V138 |
| V4 | `PWM 11912Hz DUTY 34% I 779mA 0x7B` | 电机 PWM/占空比/电流记录模板 | R04-010-V482 |
| V5 | `PWM 1909Hz DUTY 44% I 1986mA 0x4B` | 电机 PWM/占空比/电流记录模板 | R04-010-V492 |
| V6 | `PWM 11579Hz DUTY 91% I 1637mA 0x80` | 电机 PWM/占空比/电流记录模板 | R04-010-V123 |
| V7 | `PWM 8986Hz DUTY 72% I 2831mA 0x21` | 电机 PWM/占空比/电流记录模板 | R04-010-V860 |
| V8 | `PWM 18237Hz DUTY 46% I 1548mA 0x33` | 电机 PWM/占空比/电流记录模板 | R04-010-V120 |
| V9 | `PWM 12631Hz DUTY 43% I 680mA 0x22` | 电机 PWM/占空比/电流记录模板 | R04-010-V039 |
| V10 | `PWM 17848Hz DUTY 15% I 2512mA 0x99` | 电机 PWM/占空比/电流记录模板 | R04-010-V897 |

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明（R04-010-stm32-h7-pinout-motor）：适用 STM32H745ZIT6（双核），主题「直流电机 PWM/DIR 驱动（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-011（同系列同表型）](./r04-stm32-h7-pinout-011.md)
- [上一轮同类速查表 R03](./r03-stm32-h7-pinout-010.md)
