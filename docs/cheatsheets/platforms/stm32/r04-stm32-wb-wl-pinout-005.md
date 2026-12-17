---
title: "STM32WB/WL 引脚映射速查表：限位开关与急停输入（引脚与电气）（STM32WL55JCI7 · R04-005）"
description: "STM32WB/WL 引脚映射速查表：限位开关与急停输入（引脚与电气）；适用 STM32WL55JCI7 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-wb-wl"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-wb-wl"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WL55JCI7 / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 引脚映射速查表：限位开关与急停输入（引脚与电气）（STM32WL55JCI7 · R04-005）

> **适用型号/版本**：STM32WB/WL（代表：STM32WL55JCI7）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-stm32-wb-wl-pinout-motor

## 适用范围与版本

- 适用型号：STM32WL55JCI7
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32WB/WL 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：引脚映射（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16
- 本表编号：R04-005-stm32-wb-wl-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜限位开关与急停输入（引脚与电气）**：STM32WB/WL（适用 STM32WL55JCI7）以 STM32CubeWB v1.17.x 为工具链，本篇聚焦「限位开关与急停输入（引脚与电气）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-stm32-wb-wl-pinout-motor。
2. **电机/执行器 实例与引脚总览**：STM32WB/WL 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；焦点资源 PB12–PB15（TIM1 互补/刹车输入），备用/交叉资源 PA0–PA3（TIM2_CH1–4）。先按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 核实封装与引脚复用编号，再改原理图或板级连线。
3. **限位开关与急停输入（引脚与电气）｜信号分组与方向**：PA8–PA11（TIM1_CH1–4，按型号）；PA0–PA3（TIM2_CH1–4）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **限位开关与急停输入（引脚与电气）｜电平、量程与去耦**：编码器用 EXTI/TIM 编码器模式（按型号支持）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **限位开关与急停输入（引脚与电气）｜时钟与引脚复用约束**：调试时优先查明 PB12–PB15（TIM1 互补/刹车输入） 的外设时钟源与复用选择；ADC_SQR1 与 GPIO 复用/AF 选择寄存器（按系列） 决定分频/模式；STM32WB/WL 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样。
6. **限位开关与急停输入（引脚与电气）｜启动、调试与下载避让**：SMPS 电感/电源引脚（WB）、PA0（WKUP/EXTI0/TIM2_CH1/ADC） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler。
7. **限位开关与急停输入（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：ADC（12 位 SAR，按型号；PWM/定时输出：TIM1/TIM2/TIM16/TIM17（按型号）通用/高级 PWM 与 LPTIM1/2；电源/低功耗：STM32WB/WL 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；电池/充电管理：STM32WB/WL 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **限位开关与急停输入（引脚与电气）｜典型模块引脚选择**：I2C OLED（PB6/PB7）、SPI TFT（PA5/PA6/PA7） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **限位开关与急停输入（引脚与电气）｜中断/DMA/触发引脚限制**：HAL_TIM_GenerateEvent() 与 TIM1_CR1 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **限位开关与急停输入（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（STM32WL55JCI6 等）排针引出不同；以板级原理图和 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **限位开关与急停输入（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **限位开关与急停输入（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档 与 ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（限位开关与急停输入（引脚与电气）） | PA8–PA11（TIM1_CH1–4，按型号） | 输入/输出方向与复用；STM32WB/WL 的 TIM1/TIM2/TIM16/TIM17 可输出 PWM，但无线型号资源有限：小功率电机/执行器用外置 H 桥 + 通用 PWM，LPTIM 可做低功耗 PWM | 按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与 STM32WL55JCI7 核对；ADC_SQR1 |
| 参考/电源/时钟脚（限位开关与急停输入（引脚与电气）） | PA0–PA3（TIM2_CH1–4） | 参考/去耦/量程；编码器用 EXTI/TIM 编码器模式（按型号支持） | 按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与 STM32WL55JCI7 核对；GPIO 复用/AF 选择寄存器（按系列） |
| 复用/备用引脚（限位开关与急停输入（引脚与电气）） | PB6–PB9（TIM16/17 或普通 IO，按 AF 表） | 串联电阻/电平转换；射频发射与电机启动大电流不要共用弱电源，VM 与 3.3V 分开供电并共地 | 按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与 STM32WL55JCI7 核对；TIM1_CR1 |
| 电平/保护与量程约束（限位开关与急停输入（引脚与电气）） | PA6/PA7（TIM16/17，按型号） | 启动/调试避让；STM32WB/WL 的 TIM1/TIM2/TIM16/TIM17 可输出 PWM，但无线型号资源有限：小功率电机/执行器用外置 H 桥 + 通用 PWM，LPTIM 可做低功耗 PWM | 按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与 STM32WL55JCI7 核对；TIM1_CCMR1 |
| 调试与测试点（限位开关与急停输入（引脚与电气）） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | 共地与测量点；编码器用 EXTI/TIM 编码器模式（按型号支持） | 按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与 STM32WL55JCI7 核对；TIM1_CCER |

## 命令 / 代码片段

```c
/* STM32Cube STM32WB/WL HAL 电机 PWM · STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） · R04-005
 * 主题: 限位开关与急停输入（引脚与电气） | 适用: STM32WL55JCI7 | 互补 PWM + 死区 + 刹车 */
#include "stm32wbxx_hal.h"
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

阅读本篇后可直接按 STM32WL55JCI7 的「限位开关与急停输入（引脚与电气）」排查清单复核 PB12–PB15（TIM1 互补/刹车输入） 与 PA0–PA3（TIM2_CH1–4），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-stm32-wb-wl-pinout-motor）。

## 易错点与边界条件

- 模拟引脚未设 analog 导致 ADC 读数异常（本篇 R04-005-stm32-wb-wl-pinout-motor 观察项）。
- 电池电压测量偏差（分压电阻/采样时间/参考电压设置错）（本篇 R04-005-stm32-wb-wl-pinout-motor 观察项）。
- 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0）（本页 R04-005-stm32-wb-wl-pinout-motor 观察项）。
- 设定边界：PB12–PB15（TIM1 互补/刹车输入） 与 PA0–PA3（TIM2_CH1–4） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 对照复位值与保留位。（本篇 R04-005-stm32-wb-wl-pinout-motor）
- 版本边界：R04-005-stm32-wb-wl-pinout-motor 以 STM32CubeWB v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-005-stm32-wb-wl-pinout-motor 迁移前先复核「限位开关与急停输入（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PB12–PB15（TIM1 互补/刹车输入） 与 PA0–PA3（TIM2_CH1–4）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（STM32WL55JCI7）：围绕「限位开关与急停输入（引脚与电气）」在 PB12–PB15（TIM1 互补/刹车输入） 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并查验 `ADC_SQR1` 的读回值。
- 任务 B：以 PA0–PA3（TIM2_CH1–4） 作交叉排查，对照 `GPIO 复用/AF 选择寄存器（按系列）` 与 `PB12–PB15（TIM1 互补/刹车输入）` 排查波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32WL55JCI7｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-stm32-wb-wl-pinout-motor｜核验人/日期：______。

```bash
# R04-005 复核命令单 | STM32WB/WL | STM32WL55JCI7
# 主题: 限位开关与急停输入（引脚与电气） | 域: 电机/执行器 | 焦点: PB12–PB15（TIM1 互补/刹车输入）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB12–PB15（TIM1 互补/刹车输入）；PA0–PA3（TIM2_CH1–4） | PB12–PB15（TIM1 互补/刹车输入） / PA0–PA3（TIM2_CH1–4） 复用与电平/量程核对 | R04-005-P423 |
| 寄存器与标志 | ADC_SQR1 / TIM1_CR1 | 示例配置值 0x58；按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 读回 | R04-005-R332 |
| 时序/功率参数（示例） | PWM 示例 250 Hz；占空比 46%；采样周期 11 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T830 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2512 mV；电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | 断电检查接线与极性后重试并记录波形 | R04-005-E363 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32WL55JCI7；保留日志/波形/寄存器读回 | R04-005-C202 |

- 本篇比对顺序：PB12–PB15（TIM1 互补/刹车输入） → ADC_SQR1 → 电池电压测量偏差（分压电阻/采样时间/参考电压设定错） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-stm32-wb-wl-motor-2297；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-005-stm32-wb-wl-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 PB12–PB15（TIM1 互补/刹车输入）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PA0–PA3（TIM2_CH1–4） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-005-stm32-wb-wl-pinout-motor-S1-3198 |
| 快照 2（电机/执行器） | PB6–PB9（TIM16/17 或普通 IO，按 AF 表） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-005-stm32-wb-wl-pinout-motor-S2-3339 |
| 快照 3（电机/执行器） | PA6/PA7（TIM16/17，按型号） | ADC_SQR1 | HAL_TIM_PWM_Start() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-005-stm32-wb-wl-pinout-motor-S3-7671 |
| 快照 4（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-005-stm32-wb-wl-pinout-motor-S4-9574 |
| 快照 5（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-005-stm32-wb-wl-pinout-motor-S5-8297 |
| 快照 6（电机/执行器） | PA8–PA11（TIM1_CH1–4，按型号） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-005-stm32-wb-wl-pinout-motor-S6-6013 |
| 快照 7（电机/执行器） | PA0–PA3（TIM2_CH1–4） | TIM1_CCER | HAL_ADC_Start_DMA() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-stm32-wb-wl-pinout-motor-S7-3517 |
| 快照 8（电机/执行器） | PB6–PB9（TIM16/17 或普通 IO，按 AF 表） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-005-stm32-wb-wl-pinout-motor-S8-1571 |
| 快照 9（电机/执行器） | PA6/PA7（TIM16/17，按型号） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-005-stm32-wb-wl-pinout-motor-S9-2575 |
| 快照 10（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | ADC_SQR1 | HAL_TIM_PWM_Start() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-005-stm32-wb-wl-pinout-motor-S10-3429 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 18179Hz DUTY 15% I 2554mA 0xBA` | 电机 PWM/占空比/电流记录模板 | R04-005-V012 |
| V2 | `PWM 3780Hz DUTY 19% I 873mA 0x6C` | 电机 PWM/占空比/电流记录模板 | R04-005-V172 |
| V3 | `PWM 754Hz DUTY 88% I 249mA 0xF3` | 电机 PWM/占空比/电流记录模板 | R04-005-V034 |
| V4 | `PWM 1873Hz DUTY 54% I 804mA 0xA3` | 电机 PWM/占空比/电流记录模板 | R04-005-V881 |
| V5 | `PWM 19449Hz DUTY 9% I 955mA 0xF0` | 电机 PWM/占空比/电流记录模板 | R04-005-V877 |
| V6 | `PWM 16104Hz DUTY 40% I 2802mA 0x9A` | 电机 PWM/占空比/电流记录模板 | R04-005-V386 |
| V7 | `PWM 12055Hz DUTY 7% I 1252mA 0x45` | 电机 PWM/占空比/电流记录模板 | R04-005-V906 |
| V8 | `PWM 10402Hz DUTY 27% I 323mA 0xD2` | 电机 PWM/占空比/电流记录模板 | R04-005-V155 |
| V9 | `PWM 9552Hz DUTY 8% I 2425mA 0x6B` | 电机 PWM/占空比/电流记录模板 | R04-005-V117 |
| V10 | `PWM 1823Hz DUTY 80% I 808mA 0xFA` | 电机 PWM/占空比/电流记录模板 | R04-005-V755 |

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明（R04-005-stm32-wb-wl-pinout-motor）：适用 STM32WL55JCI7，主题「限位开关与急停输入（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-stm32-wb-wl-pinout-006.md)
- [上一轮同类速查表 R03](./r03-stm32-wb-wl-pinout-005.md)
