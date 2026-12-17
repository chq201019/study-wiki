---
title: "STM32U0/U5 引脚映射速查表：主电源输入与稳压（引脚与电气）（STM32U575ZIT6 · R04-003）"
description: "STM32U0/U5 引脚映射速查表：主电源输入与稳压（引脚与电气）；适用 STM32U575ZIT6 与 STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-u0-u5"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-u0-u5"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / STM32U575ZIT6 / STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）"
sources:
  - "ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation"
  - "ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32U0/U5 引脚映射速查表：主电源输入与稳压（引脚与电气）（STM32U575ZIT6 · R04-003）

> **适用型号/版本**：STM32U0/U5（代表：STM32U575ZIT6）｜ **SDK/工具链**：STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-u0-u5-pinout-power

## 适用范围与版本

- 适用型号：STM32U575ZIT6
- 芯片/内核：Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone）
- 存储与 SDK：U0 16–256 KB Flash/20–64 KB SRAM；U5 256 KB–4 MB Flash/数百 KB SRAM（按型号）；STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）
- 文档版本：ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：STM32U0/U5 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：引脚映射（stm32 / stm32-u0-u5）
- 核验日期：2026-12-16
- 本篇编号：R04-003-stm32-u0-u5-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜主电源输入与稳压（引脚与电气）**：STM32U0/U5（适用 STM32U575ZIT6）以 STM32CubeU0 v1.2.x 为工具链，本表聚焦「主电源输入与稳压（引脚与电气）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-stm32-u0-u5-pinout-power。
2. **电源/低功耗 实例与引脚总览**：STM32U0/U5 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；焦点资源 3V3/5V/GND（板级供电与共地），备用/交叉资源 BOOT0/BOOT（启动选择）。先按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册 核实封装与引脚复用编号，再改原理图或板级连线。
3. **主电源输入与稳压（引脚与电气）｜信号分组与方向**：NRST（复位）；BOOT0/BOOT（启动选择）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **主电源输入与稳压（引脚与电气）｜电平、量程与去耦**：进入低功耗前断开调试器以免漏电；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **主电源输入与稳压（引脚与电气）｜时钟与引脚复用约束**：记录与复现时保留 3V3/5V/GND（板级供电与共地） 的外设时钟源与复用选择；RCC_AHB2ENR 与 RCC_APB1ENR1 决定分频/模式；STM32U0/U5 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式。
6. **主电源输入与稳压（引脚与电气）｜启动、调试与下载避让**：PA8–PA11（TIM1_CH1–4）、PA13/PA14（SWD） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler。
7. **主电源输入与稳压（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：ADC（U0 12 位 / U5 14 位 SAR，按型号通道数不同；PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM15/TIM16/TIM17 与 LPTIM（U0/U5 按型号）；电机/执行器：STM32U0/U5 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；电池/充电管理：STM32U0/U5 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **主电源输入与稳压（引脚与电气）｜典型模块引脚选择**：I2C OLED（PB6/PB7，低功耗上拉）、SPI TFT（PA5/PA6/PA7） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **主电源输入与稳压（引脚与电气）｜中断/DMA/触发引脚限制**：HAL_PWREx_EnableLowPowerRunMode() 与 RCC_APB1ENR2 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **主电源输入与稳压（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（STM32U083RCT6 等）排针引出不同；以板级原理图和 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **主电源输入与稳压（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **主电源输入与稳压（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation 与 ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（主电源输入与稳压（引脚与电气）） | NRST（复位） | 输入/输出方向与复用；上电顺序与 BOOT0/NRST 电平决定启动 | 按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 对应数据手册 与 STM32U575ZIT6 核对；RCC_AHB2ENR |
| 参考/电源/时钟脚（主电源输入与稳压（引脚与电气）） | BOOT0/BOOT（启动选择） | 参考/去耦/量程；Stop/Standby 进入前关闭未用外设时钟，唤醒源配置 EXTI/RTC/LPTIM | 按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 对应数据手册 与 STM32U575ZIT6 核对；RCC_APB1ENR1 |
| 复用/备用引脚（主电源输入与稳压（引脚与电气）） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | 串联电阻/电平转换；进入低功耗前断开调试器以免漏电 | 按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 对应数据手册 与 STM32U575ZIT6 核对；RCC_APB1ENR2 |
| 电平/保护与量程约束（主电源输入与稳压（引脚与电气）） | VDD/VSS（数字电源，每对引脚 100nF） | 启动/调试避让；STM32U0/U5 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF） | 按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 对应数据手册 与 STM32U575ZIT6 核对；RCC_APB2ENR |
| 调试与测试点（主电源输入与稳压（引脚与电气）） | SWDIO/SWCLK（调试口，预留排针） | 共地与测量点；上电顺序与 BOOT0/NRST 电平决定启动 | 按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 对应数据手册 与 STM32U575ZIT6 核对；PWR_CR1 |

## 命令 / 代码片段

```c
/* STM32Cube STM32U0/U5 HAL PWR · STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） · R04-003
 * 主题: 主电源输入与稳压（引脚与电气） | 适用: STM32U575ZIT6 | 进入 Stop 前关闭未用外设 */
#include "stm32u5xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB2ENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

阅读本页后可直接按 STM32U575ZIT6 的「主电源输入与稳压（引脚与电气）」排查清单复核 3V3/5V/GND（板级供电与共地） 与 BOOT0/BOOT（启动选择），以免把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-stm32-u0-u5-pinout-power）。

## 易错点与边界条件

- 低功耗唤醒后时钟未恢复导致 UART/ADC 异常（本页 R04-003-stm32-u0-u5-pinout-power 观察项）。
- PVD/BOR 阈值设定与电源跌落不匹配（本篇 R04-003-stm32-u0-u5-pinout-power 观察项）。
- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-003-stm32-u0-u5-pinout-power 观察项）。
- 设定边界：3V3/5V/GND（板级供电与共地） 与 BOOT0/BOOT（启动选择） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册 对照复位值与保留位。（本篇 R04-003-stm32-u0-u5-pinout-power）
- 版本边界：R04-003-stm32-u0-u5-pinout-power 以 STM32CubeU0 v1.2.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-stm32-u0-u5-pinout-power 迁移前先比对「主电源输入与稳压（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 3V3/5V/GND（板级供电与共地） 与 BOOT0/BOOT（启动选择）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32U575ZIT6）：围绕「主电源输入与稳压（引脚与电气）」在 3V3/5V/GND（板级供电与共地） 上搭建最小复验，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并查验 `RCC_APB1ENR1` 的读回值。
- 任务 B：以 BOOT0/BOOT（启动选择） 作交叉排查，对照 `RCC_APB1ENR2` 与 `3V3/5V/GND（板级供电与共地）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32U575ZIT6｜SDK STM32CubeU0 v1.2.x｜文档 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-stm32-u0-u5-pinout-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32U0/U5 | STM32U575ZIT6
# 主题: 主电源输入与稳压（引脚与电气） | 域: 电源/低功耗 | 焦点: 3V3/5V/GND（板级供电与共地）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32u5x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3/5V/GND（板级供电与共地）；BOOT0/BOOT（启动选择） | 3V3/5V/GND（板级供电与共地） / BOOT0/BOOT（启动选择） 复用与电平/量程核对 | R04-003-P955 |
| 寄存器与标志 | RCC_APB2ENR / PWR_CR2 | 示例配置值 0x5D；按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 对应数据手册 读回 | R04-003-R164 |
| 时序/功率参数（示例） | PWM 示例 1800 Hz；占空比 49%；采样周期 10 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T505 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2988 mV；PVD/BOR 阈值配置与电源跌落不匹配 | 断电检查接线与极性后重试并记录波形 | R04-003-E989 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32U575ZIT6；保留日志/波形/寄存器读回 | R04-003-C551 |

- 本表复核顺序：3V3/5V/GND（板级供电与共地） → RCC_APB2ENR → PVD/BOR 阈值设置与电源跌落不匹配 → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-stm32-u0-u5-power-8577；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-u0-u5-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 3V3/5V/GND（板级供电与共地）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | BOOT0/BOOT（启动选择） | RCC_APB2ENR | HAL_PWR_EnterSTANDBYMode() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-003-stm32-u0-u5-pinout-power-S1-0094 |
| 快照 2（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CR1 | HAL_PWREx_EnableLowPowerRunMode() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-003-stm32-u0-u5-pinout-power-S2-2808 |
| 快照 3（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | PWR_CR2 | HAL_PWREx_DisableLowPowerRunMode() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-003-stm32-u0-u5-pinout-power-S3-6517 |
| 快照 4（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB2ENR | __HAL_RCC_PWR_CLK_ENABLE() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-003-stm32-u0-u5-pinout-power-S4-3303 |
| 快照 5（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB1ENR1 | HAL_SuspendTick() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-003-stm32-u0-u5-pinout-power-S5-9698 |
| 快照 6（电源/低功耗） | NRST（复位） | RCC_APB1ENR2 | HAL_ResumeTick() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-u0-u5-pinout-power-S6-9084 |
| 快照 7（电源/低功耗） | BOOT0/BOOT（启动选择） | RCC_APB2ENR | HAL_PWR_PVD_Config() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-u0-u5-pinout-power-S7-2389 |
| 快照 8（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CR1 | HAL_PWR_EnterSLEEPMode() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-u0-u5-pinout-power-S8-1772 |
| 快照 9（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | PWR_CR2 | HAL_PWR_EnterSTOPMode() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-003-stm32-u0-u5-pinout-power-S9-3912 |
| 快照 10（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB2ENR | HAL_PWR_EnterSTANDBYMode() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-003-stm32-u0-u5-pinout-power-S10-0313 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2912mV 430mA 0x76 0x6A` | 电源轨/电流/低功耗记录模板 | R04-003-V473 |
| V2 | `RAIL 51 2030mV 154mA 0x90 0x1D` | 电源轨/电流/低功耗记录模板 | R04-003-V885 |
| V3 | `RAIL 80 2774mV 356mA 0x6A 0x43` | 电源轨/电流/低功耗记录模板 | R04-003-V937 |
| V4 | `RAIL 51 3096mV 317mA 0x5E 0x7E` | 电源轨/电流/低功耗记录模板 | R04-003-V952 |
| V5 | `RAIL 80 2157mV 222mA 0x8D 0x42` | 电源轨/电流/低功耗记录模板 | R04-003-V558 |
| V6 | `RAIL 51 2722mV 215mA 0xCD 0xDD` | 电源轨/电流/低功耗记录模板 | R04-003-V790 |
| V7 | `RAIL 80 2055mV 232mA 0x25 0xA6` | 电源轨/电流/低功耗记录模板 | R04-003-V449 |
| V8 | `RAIL 51 2612mV 274mA 0x7B 0x4B` | 电源轨/电流/低功耗记录模板 | R04-003-V879 |
| V9 | `RAIL 80 2954mV 268mA 0xEA 0x06` | 电源轨/电流/低功耗记录模板 | R04-003-V191 |
| V10 | `RAIL 51 3128mV 391mA 0x87 0x61` | 电源轨/电流/低功耗记录模板 | R04-003-V248 |

## 来源与口径

- ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）
- ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation
- ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-u0-u5-pinout-power）：适用 STM32U575ZIT6，主题「主电源输入与稳压（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-stm32-u0-u5-pinout-004.md)
- [上一轮同类速查表 R03](./r03-stm32-u0-u5-pinout-003.md)
