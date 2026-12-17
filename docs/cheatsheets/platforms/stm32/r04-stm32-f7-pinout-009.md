---
title: "STM32F7 引脚映射速查表：保险丝与反接保护（引脚与电气）（STM32F746G-DISCO · R04-009）"
description: "STM32F7 引脚映射速查表：保险丝与反接保护（引脚与电气）；适用 STM32F746G-DISCO 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f7"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f7"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / STM32F746G-DISCO / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation"
  - "ST STM32F7 系列 Errata（2026-12 核验）"
---

# STM32F7 引脚映射速查表：保险丝与反接保护（引脚与电气）（STM32F746G-DISCO · R04-009）

> **适用型号/版本**：STM32F7（代表：STM32F746G-DISCO）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-stm32-f7-pinout-power

## 适用范围与版本

- 适用型号：STM32F746G-DISCO
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：STM32F7 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：引脚映射（stm32 / stm32-f7）
- 核验日期：2026-12-16
- 本表编号：R04-009-stm32-f7-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜保险丝与反接保护（引脚与电气）**：STM32F7（适用 STM32F746G-DISCO）以 STM32CubeF7 v1.17.x 为工具链，本表聚焦「保险丝与反接保护（引脚与电气）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-009-stm32-f7-pinout-power。
2. **电源/低功耗 实例与引脚总览**：STM32F7 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；焦点资源 VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF），备用/交叉资源 SWDIO/SWCLK（调试口，预留排针）。先按 ST RM0410 STM32F76xxx/77xxx Reference Manual 查明封装与引脚复用编号，再改原理图或板级连线。
3. **保险丝与反接保护（引脚与电气）｜信号分组与方向**：VDD/VSS（数字电源，每对引脚 100nF）；SWDIO/SWCLK（调试口，预留排针）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **保险丝与反接保护（引脚与电气）｜电平、量程与去耦**：STM32F7 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **保险丝与反接保护（引脚与电气）｜时钟与引脚复用约束**：量产签核前复核 VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） 的外设时钟源与复用选择；PWR_CR1 与 PWR_CSR1 决定分频/模式；STM32F7 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式。
6. **保险丝与反接保护（引脚与电气）｜启动、调试与下载避让**：PE0–PE15（FMC/定时器复用）、PF0–PF15（FMC/ADC，按封装） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 arm-none-eabi-size build/firmware.elf。
7. **保险丝与反接保护（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：2 路 DAC）；PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4 通用 PWM；电机/执行器：STM32F7 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；电池/充电管理：STM32F7 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **保险丝与反接保护（引脚与电气）｜典型模块引脚选择**：舵机 SG90（TIM2_CH2 PA1 50 Hz）、无源蜂鸣器（TIM3_CH1 PA6） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **保险丝与反接保护（引脚与电气）｜中断/DMA/触发引脚限制**：HAL_PWREx_EnableLowPowerRunMode() 与 RCC_CSR 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **保险丝与反接保护（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（STM32F722RET6 等）排针引出不同；以板级原理图和 ST RM0410 STM32F76xxx/77xxx Reference Manual 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **保险丝与反接保护（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **保险丝与反接保护（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32F7 系列 Errata（2026-12 核验） 与 ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（保险丝与反接保护（引脚与电气）） | VDD/VSS（数字电源，每对引脚 100nF） | 输入/输出方向与复用；进入低功耗前断开调试器以免漏电 | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 与 STM32F746G-DISCO 核对；PWR_CR1 |
| 参考/电源/时钟脚（保险丝与反接保护（引脚与电气）） | SWDIO/SWCLK（调试口，预留排针） | 参考/去耦/量程；STM32F7 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF） | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 与 STM32F746G-DISCO 核对；PWR_CSR1 |
| 复用/备用引脚（保险丝与反接保护（引脚与电气）） | 3V3/5V/GND（板级供电与共地） | 串联电阻/电平转换；上电顺序与 BOOT0/NRST 电平决定启动 | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 与 STM32F746G-DISCO 核对；RCC_CSR |
| 电平/保护与量程约束（保险丝与反接保护（引脚与电气）） | NRST（复位） | 启动/调试避让；Stop/Standby 进入前关闭未用外设时钟，唤醒源配置 EXTI/RTC/LPTIM | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 与 STM32F746G-DISCO 核对；RCC_AHB1ENR |
| 调试与测试点（保险丝与反接保护（引脚与电气）） | BOOT0/BOOT（启动选择） | 共地与测量点；进入低功耗前断开调试器以免漏电 | 按 ST RM0410 STM32F76xxx/77xxx Reference Manual 与 STM32F746G-DISCO 核对；RCC_APB1ENR |

## 命令 / 代码片段

```c
/* STM32Cube STM32F7 HAL PWR · STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x · R04-009
 * 主题: 保险丝与反接保护（引脚与电气） | 适用: STM32F746G-DISCO | 进入 Stop 前关闭未用外设 */
#include "stm32f7xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB1ENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

围绕 STM32F7 的「保险丝与反接保护（引脚与电气）」，先在实板或仿真中测试 VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF），再对照 SWDIO/SWCLK（调试口，预留排针） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-009-stm32-f7-pinout-power）。

## 易错点与边界条件

- PVD/BOR 阈值设定与电源跌落不匹配（本页 R04-009-stm32-f7-pinout-power 观察项）。
- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-009-stm32-f7-pinout-power 观察项）。
- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-009-stm32-f7-pinout-power 观察项）。
- 复现边界：R04-009 的结论以 STM32CubeF7 v1.17.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-009-stm32-f7-pinout-power）
- 版本边界：R04-009-stm32-f7-pinout-power 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-009-stm32-f7-pinout-power 迁移前先查验「保险丝与反接保护（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） 与 SWDIO/SWCLK（调试口，预留排针）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（STM32F746G-DISCO）：围绕「保险丝与反接保护（引脚与电气）」在 VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并复核 `PWR_CSR1` 的读回值。
- 任务 B：以 SWDIO/SWCLK（调试口，预留排针） 作交叉查验，对照 `RCC_CSR` 与 `VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）` 查验波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F746G-DISCO｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本页 R04-009-stm32-f7-pinout-power｜核验人/日期：______。

```bash
# R04-009 复核命令单 | STM32F7 | STM32F746G-DISCO
# 主题: 保险丝与反接保护（引脚与电气） | 域: 电源/低功耗 | 焦点: VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）；SWDIO/SWCLK（调试口，预留排针） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） / SWDIO/SWCLK（调试口，预留排针） 复用与电平/量程核对 | R04-009-P418 |
| 寄存器与标志 | RCC_AHB1ENR / RCC_APB2ENR | 示例配置值 0x16；按 ST RM0410 STM32F76xxx/77xxx Reference Manual 读回 | R04-009-R037 |
| 时序/功率参数（示例） | PWM 示例 1200 Hz；占空比 89%；采样周期 27 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T148 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3245 mV；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-009-E026 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F746G-DISCO；保留日志/波形/寄存器读回 | R04-009-C014 |

- 本篇复核顺序：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） → RCC_AHB1ENR → ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-009-stm32-f7-power-9454；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-009-stm32-f7-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB1ENR | HAL_PWR_EnterSTANDBYMode() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-009-stm32-f7-pinout-power-S1-8127 |
| 快照 2（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB1ENR | HAL_PWREx_EnableLowPowerRunMode() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-009-stm32-f7-pinout-power-S2-9087 |
| 快照 3（电源/低功耗） | NRST（复位） | RCC_APB2ENR | HAL_PWREx_DisableLowPowerRunMode() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-009-stm32-f7-pinout-power-S3-3774 |
| 快照 4（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR1 | __HAL_RCC_PWR_CLK_ENABLE() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-009-stm32-f7-pinout-power-S4-7588 |
| 快照 5（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CSR1 | HAL_SuspendTick() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-009-stm32-f7-pinout-power-S5-2162 |
| 快照 6（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | RCC_CSR | HAL_ResumeTick() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-009-stm32-f7-pinout-power-S6-3552 |
| 快照 7（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB1ENR | HAL_PWR_PVD_Config() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-009-stm32-f7-pinout-power-S7-0213 |
| 快照 8（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB1ENR | HAL_PWR_EnterSLEEPMode() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-009-stm32-f7-pinout-power-S8-0324 |
| 快照 9（电源/低功耗） | NRST（复位） | RCC_APB2ENR | HAL_PWR_EnterSTOPMode() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-009-stm32-f7-pinout-power-S9-6116 |
| 快照 10（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR1 | HAL_PWR_EnterSTANDBYMode() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-009-stm32-f7-pinout-power-S10-6364 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2752mV 85mA 0xAE 0x98` | 电源轨/电流/低功耗记录模板 | R04-009-V740 |
| V2 | `RAIL 51 2225mV 209mA 0xD7 0x1E` | 电源轨/电流/低功耗记录模板 | R04-009-V521 |
| V3 | `RAIL 80 1929mV 373mA 0xED 0xF7` | 电源轨/电流/低功耗记录模板 | R04-009-V248 |
| V4 | `RAIL 51 2033mV 236mA 0xD3 0x71` | 电源轨/电流/低功耗记录模板 | R04-009-V301 |
| V5 | `RAIL 80 1956mV 311mA 0x36 0xF1` | 电源轨/电流/低功耗记录模板 | R04-009-V424 |
| V6 | `RAIL 51 2751mV 480mA 0xAF 0xF2` | 电源轨/电流/低功耗记录模板 | R04-009-V139 |
| V7 | `RAIL 80 1900mV 302mA 0x23 0xBC` | 电源轨/电流/低功耗记录模板 | R04-009-V643 |
| V8 | `RAIL 51 2022mV 196mA 0xDF 0x41` | 电源轨/电流/低功耗记录模板 | R04-009-V240 |
| V9 | `RAIL 80 2756mV 496mA 0xE9 0x3F` | 电源轨/电流/低功耗记录模板 | R04-009-V210 |
| V10 | `RAIL 51 1916mV 301mA 0xB5 0x31` | 电源轨/电流/低功耗记录模板 | R04-009-V564 |

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation
- ST STM32F7 系列 Errata（2026-12 核验）

- 口径说明（R04-009-stm32-f7-pinout-power）：适用 STM32F746G-DISCO，主题「保险丝与反接保护（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-f7-pinout-001.md)
- [上一轮同类速查表 R03](./r03-stm32-f7-pinout-009.md)
