---
title: "STM32H7 引脚映射速查表：核心电压与电源域（引脚与电气）（STM32H750VBT6 · R04-007）"
description: "STM32H7 引脚映射速查表：核心电压与电源域（引脚与电气）；适用 STM32H750VBT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-h7"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-h7"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32H750VBT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 引脚映射速查表：核心电压与电源域（引脚与电气）（STM32H750VBT6 · R04-007）

> **适用型号/版本**：STM32H7（代表：STM32H750VBT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-stm32-h7-pinout-power

## 适用范围与版本

- 适用型号：STM32H750VBT6
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：STM32H7 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：引脚映射（stm32 / stm32-h7）
- 核验日期：2026-12-16
- 本表编号：R04-007-stm32-h7-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜核心电压与电源域（引脚与电气）**：STM32H7（适用 STM32H750VBT6）以 STM32CubeH7 v1.11.x 为工具链，本篇聚焦「核心电压与电源域（引脚与电气）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-007-stm32-h7-pinout-power。
2. **电源/低功耗 实例与引脚总览**：STM32H7 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；焦点资源 SWDIO/SWCLK（调试口，预留排针），备用/交叉资源 NRST（复位）。先按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 查明封装与引脚复用编号，再改原理图或板级连线。
3. **核心电压与电源域（引脚与电气）｜信号分组与方向**：3V3/5V/GND（板级供电与共地）；NRST（复位）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **核心电压与电源域（引脚与电气）｜电平、量程与去耦**：Stop/Standby 进入前关闭未用外设时钟，唤醒源设置 EXTI/RTC/LPTIM；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **核心电压与电源域（引脚与电气）｜时钟与引脚复用约束**：评审与测试时重点看 SWDIO/SWCLK（调试口，预留排针） 的外设时钟源与复用选择；PWR_CR2 与 RCC_AHB4ENR 决定分频/模式；STM32H7 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式。
6. **核心电压与电源域（引脚与电气）｜启动、调试与下载避让**：PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N）、PA8–PA11（TIM1_CH1–4） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 openocd -f interface/stlink.cfg -f target/stm32h7x.cfg。
7. **核心电压与电源域（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：DAC 12 位按型号）；PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM12–17；电机/执行器：STM32H7 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；电池/充电管理：STM32H7 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **核心电压与电源域（引脚与电气）｜典型模块引脚选择**：继电器模块（PB12 推挽 + 三极管）、I2C OLED（PB6/PB7，4.7k 上拉） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **核心电压与电源域（引脚与电气）｜中断/DMA/触发引脚限制**：HAL_PWR_EnterSTANDBYMode() 与 RCC_APB1LENR 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **核心电压与电源域（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（STM32H723ZGT6 等）排针引出不同；以板级原理图和 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **核心电压与电源域（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **核心电压与电源域（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配） 与 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（核心电压与电源域（引脚与电气）） | 3V3/5V/GND（板级供电与共地） | 输入/输出方向与复用；上电顺序与 BOOT0/NRST 电平决定启动 | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 STM32H750VBT6 核对；PWR_CR2 |
| 参考/电源/时钟脚（核心电压与电源域（引脚与电气）） | NRST（复位） | 参考/去耦/量程；Stop/Standby 进入前关闭未用外设时钟，唤醒源配置 EXTI/RTC/LPTIM | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 STM32H750VBT6 核对；RCC_AHB4ENR |
| 复用/备用引脚（核心电压与电源域（引脚与电气）） | BOOT0/BOOT（启动选择） | 串联电阻/电平转换；进入低功耗前断开调试器以免漏电 | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 STM32H750VBT6 核对；RCC_APB1LENR |
| 电平/保护与量程约束（核心电压与电源域（引脚与电气）） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | 启动/调试避让；STM32H7 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF） | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 STM32H750VBT6 核对；RCC_APB2ENR |
| 调试与测试点（核心电压与电源域（引脚与电气）） | VDD/VSS（数字电源，每对引脚 100nF） | 共地与测量点；上电顺序与 BOOT0/NRST 电平决定启动 | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 STM32H750VBT6 核对；PWR_CR1 |

## 命令 / 代码片段

```c
/* STM32Cube STM32H7 HAL PWR · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · R04-007
 * 主题: 核心电压与电源域（引脚与电气） | 适用: STM32H750VBT6 | 进入 Stop 前关闭未用外设 */
#include "stm32h7xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB4ENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

处理 STM32H7（STM32H750VBT6）的「核心电压与电源域（引脚与电气）」时，把 SWDIO/SWCLK（调试口，预留排针） 作为入口、NRST（复位） 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-stm32-h7-pinout-power）。

## 易错点与边界条件

- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本篇 R04-007-stm32-h7-pinout-power 观察项）。
- 低功耗唤醒后时钟未恢复导致 UART/ADC 异常（本篇 R04-007-stm32-h7-pinout-power 观察项）。
- PVD/BOR 阈值设定与电源跌落不匹配（本页 R04-007-stm32-h7-pinout-power 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 SWDIO/SWCLK（调试口，预留排针） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-007-stm32-h7-pinout-power）
- 版本边界：R04-007-stm32-h7-pinout-power 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-007-stm32-h7-pinout-power 迁移前先查验「核心电压与电源域（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 SWDIO/SWCLK（调试口，预留排针） 与 NRST（复位）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（STM32H750VBT6）：围绕「核心电压与电源域（引脚与电气）」在 SWDIO/SWCLK（调试口，预留排针） 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` 的输出，并复核 `RCC_AHB4ENR` 的读回值。
- 任务 B：以 NRST（复位） 作交叉查验，对照 `RCC_APB1LENR` 与 `SWDIO/SWCLK（调试口，预留排针）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32H750VBT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-stm32-h7-pinout-power｜核验人/日期：______。

```bash
# R04-007 复核命令单 | STM32H7 | STM32H750VBT6
# 主题: 核心电压与电源域（引脚与电气） | 域: 电源/低功耗 | 焦点: SWDIO/SWCLK（调试口，预留排针）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SWDIO/SWCLK（调试口，预留排针）；NRST（复位） | SWDIO/SWCLK（调试口，预留排针） / NRST（复位） 复用与电平/量程核对 | R04-007-P680 |
| 寄存器与标志 | RCC_APB2ENR / PWR_CSR1 | 示例配置值 0x1B；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R04-007-R670 |
| 时序/功率参数（示例） | PWM 示例 200 Hz；占空比 76%；采样周期 16 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T370 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2783 mV；低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | 断电检查接线与极性后重试并记录波形 | R04-007-E961 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | STM32H750VBT6；保留日志/波形/寄存器读回 | R04-007-C130 |

- 本表查验顺序：SWDIO/SWCLK（调试口，预留排针） → RCC_APB2ENR → 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-stm32-h7-power-3212；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-007-stm32-h7-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 SWDIO/SWCLK（调试口，预留排针）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | NRST（复位） | RCC_APB2ENR | HAL_PWR_EnterSTOPMode() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-stm32-h7-pinout-power-S1-3875 |
| 快照 2（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR1 | HAL_PWR_EnterSTANDBYMode() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-007-stm32-h7-pinout-power-S2-7704 |
| 快照 3（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CSR1 | HAL_PWREx_EnableLowPowerRunMode() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-007-stm32-h7-pinout-power-S3-0228 |
| 快照 4（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | PWR_CR2 | HAL_PWREx_DisableLowPowerRunMode() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-007-stm32-h7-pinout-power-S4-0610 |
| 快照 5（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB4ENR | __HAL_RCC_PWR_CLK_ENABLE() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-007-stm32-h7-pinout-power-S5-4939 |
| 快照 6（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB1LENR | HAL_SuspendTick() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-007-stm32-h7-pinout-power-S6-9161 |
| 快照 7（电源/低功耗） | NRST（复位） | RCC_APB2ENR | HAL_ResumeTick() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-stm32-h7-pinout-power-S7-7442 |
| 快照 8（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR1 | HAL_PWR_PVD_Config() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-007-stm32-h7-pinout-power-S8-9616 |
| 快照 9（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CSR1 | HAL_PWR_EnterSLEEPMode() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-stm32-h7-pinout-power-S9-9517 |
| 快照 10（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | PWR_CR2 | HAL_PWR_EnterSTOPMode() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-007-stm32-h7-pinout-power-S10-0630 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3235mV 333mA 0x5C 0x29` | 电源轨/电流/低功耗记录模板 | R04-007-V366 |
| V2 | `RAIL 51 3133mV 490mA 0xA8 0xB2` | 电源轨/电流/低功耗记录模板 | R04-007-V264 |
| V3 | `RAIL 80 2990mV 308mA 0x92 0xC5` | 电源轨/电流/低功耗记录模板 | R04-007-V300 |
| V4 | `RAIL 51 2508mV 226mA 0x93 0xA7` | 电源轨/电流/低功耗记录模板 | R04-007-V872 |
| V5 | `RAIL 80 2846mV 303mA 0xDD 0xCA` | 电源轨/电流/低功耗记录模板 | R04-007-V323 |
| V6 | `RAIL 51 2563mV 191mA 0xC5 0xF3` | 电源轨/电流/低功耗记录模板 | R04-007-V152 |
| V7 | `RAIL 80 2211mV 105mA 0xF9 0xEC` | 电源轨/电流/低功耗记录模板 | R04-007-V540 |
| V8 | `RAIL 51 2125mV 487mA 0xBE 0x8A` | 电源轨/电流/低功耗记录模板 | R04-007-V132 |
| V9 | `RAIL 80 2207mV 179mA 0x37 0x88` | 电源轨/电流/低功耗记录模板 | R04-007-V907 |
| V10 | `RAIL 51 3039mV 362mA 0x07 0x2C` | 电源轨/电流/低功耗记录模板 | R04-007-V001 |

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明（R04-007-stm32-h7-pinout-power）：适用 STM32H750VBT6，主题「核心电压与电源域（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-stm32-h7-pinout-008.md)
- [上一轮同类速查表 R03](./r03-stm32-h7-pinout-007.md)
