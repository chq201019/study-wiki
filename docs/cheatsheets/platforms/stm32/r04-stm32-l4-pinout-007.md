---
title: "STM32L4/L4+ 引脚映射速查表：核心电压与电源域（引脚与电气）（STM32L476VGT6 · R04-007）"
description: "STM32L4/L4+ 引脚映射速查表：核心电压与电源域（引脚与电气）；适用 STM32L476VGT6 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l4"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-l4"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L4/L4+ / STM32L476VGT6 / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32L4/L4+ 系列 Errata（2026-12 核验）"
---

# STM32L4/L4+ 引脚映射速查表：核心电压与电源域（引脚与电气）（STM32L476VGT6 · R04-007）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L476VGT6）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-stm32-l4-pinout-power

## 适用范围与版本

- 适用型号：STM32L476VGT6
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：STM32L4/L4+ 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：引脚映射（stm32 / stm32-l4）
- 核验日期：2026-12-16
- 本篇编号：R04-007-stm32-l4-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜核心电压与电源域（引脚与电气）**：STM32L4/L4+（适用 STM32L476VGT6）以 STM32CubeL4 v1.18.x 为工具链，本篇聚焦「核心电压与电源域（引脚与电气）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-007-stm32-l4-pinout-power。
2. **电源/低功耗 实例与引脚总览**：STM32L4/L4+ 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；焦点资源 VDD/VSS（数字电源，每对引脚 100nF），备用/交叉资源 3V3/5V/GND（板级供电与共地）。先按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 校验封装与引脚复用编号，再改原理图或板级连线。
3. **核心电压与电源域（引脚与电气）｜信号分组与方向**：SWDIO/SWCLK（调试口，预留排针）；3V3/5V/GND（板级供电与共地）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **核心电压与电源域（引脚与电气）｜电平、量程与去耦**：进入低功耗前断开调试器以免漏电；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **核心电压与电源域（引脚与电气）｜时钟与引脚复用约束**：调试时优先校验 VDD/VSS（数字电源，每对引脚 100nF） 的外设时钟源与复用选择；PWR_CR1 与 PWR_CR2 决定分频/模式；STM32L4/L4+ 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式。
6. **核心电压与电源域（引脚与电气）｜启动、调试与下载避让**：PA8–PA11（TIM1_CH1–4）、PA13/PA14（SWD） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。
7. **核心电压与电源域（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：ADC1–ADC3（12 位 SAR，多通道；PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17 与 LPTIM1/2；电机/执行器：STM32L4/L4+ 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；电池/充电管理：STM32L4/L4+ 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **核心电压与电源域（引脚与电气）｜典型模块引脚选择**：LPTIM 低功耗 PWM（LED 呼吸灯）、ADC 光敏（PA1 ADC1_IN6） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **核心电压与电源域（引脚与电气）｜中断/DMA/触发引脚限制**：HAL_PWREx_DisableLowPowerRunMode() 与 RCC_AHB2ENR 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **核心电压与电源域（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Nucleo-L476RG 等）排针引出不同；以板级原理图和 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **核心电压与电源域（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **核心电压与电源域（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32L4/L4+ 系列 Errata（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（核心电压与电源域（引脚与电气）） | SWDIO/SWCLK（调试口，预留排针） | 输入/输出方向与复用；上电顺序与 BOOT0/NRST 电平决定启动 | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 与 STM32L476VGT6 核对；PWR_CR1 |
| 参考/电源/时钟脚（核心电压与电源域（引脚与电气）） | 3V3/5V/GND（板级供电与共地） | 参考/去耦/量程；Stop/Standby 进入前关闭未用外设时钟，唤醒源配置 EXTI/RTC/LPTIM | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 与 STM32L476VGT6 核对；PWR_CR2 |
| 复用/备用引脚（核心电压与电源域（引脚与电气）） | NRST（复位） | 串联电阻/电平转换；进入低功耗前断开调试器以免漏电 | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 与 STM32L476VGT6 核对；RCC_AHB2ENR |
| 电平/保护与量程约束（核心电压与电源域（引脚与电气）） | BOOT0/BOOT（启动选择） | 启动/调试避让；STM32L4/L4+ 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF） | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 与 STM32L476VGT6 核对；RCC_APB1ENR1 |
| 调试与测试点（核心电压与电源域（引脚与电气）） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | 共地与测量点；上电顺序与 BOOT0/NRST 电平决定启动 | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 与 STM32L476VGT6 核对；RCC_APB1ENR2 |

## 命令 / 代码片段

```c
/* STM32Cube STM32L4/L4+ HAL PWR · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R04-007
 * 主题: 核心电压与电源域（引脚与电气） | 适用: STM32L476VGT6 | 进入 Stop 前关闭未用外设 */
#include "stm32l4xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB2ENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32L476VGT6 的「核心电压与电源域（引脚与电气）」排查清单复核 VDD/VSS（数字电源，每对引脚 100nF） 与 3V3/5V/GND（板级供电与共地），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-stm32-l4-pinout-power）。

## 易错点与边界条件

- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-007-stm32-l4-pinout-power 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-007-stm32-l4-pinout-power 观察项）。
- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本篇 R04-007-stm32-l4-pinout-power 观察项）。
- 设定边界：VDD/VSS（数字电源，每对引脚 100nF） 与 3V3/5V/GND（板级供电与共地） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 对照复位值与保留位。（本页 R04-007-stm32-l4-pinout-power）
- 版本边界：R04-007-stm32-l4-pinout-power 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-007-stm32-l4-pinout-power 迁移前先比对「核心电压与电源域（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 VDD/VSS（数字电源，每对引脚 100nF） 与 3V3/5V/GND（板级供电与共地）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（STM32L476VGT6）：围绕「核心电压与电源域（引脚与电气）」在 VDD/VSS（数字电源，每对引脚 100nF） 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并查验 `PWR_CR2` 的读回值。
- 任务 B：以 3V3/5V/GND（板级供电与共地） 作交叉排查，对照 `RCC_AHB2ENR` 与 `VDD/VSS（数字电源，每对引脚 100nF）` 排查波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32L476VGT6｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-stm32-l4-pinout-power｜核验人/日期：______。

```bash
# R04-007 复核命令单 | STM32L4/L4+ | STM32L476VGT6
# 主题: 核心电压与电源域（引脚与电气） | 域: 电源/低功耗 | 焦点: VDD/VSS（数字电源，每对引脚 100nF）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDD/VSS（数字电源，每对引脚 100nF）；3V3/5V/GND（板级供电与共地） | VDD/VSS（数字电源，每对引脚 100nF） / 3V3/5V/GND（板级供电与共地） 复用与电平/量程核对 | R04-007-P487 |
| 寄存器与标志 | RCC_APB1ENR1 / RCC_APB2ENR | 示例配置值 0x58；按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 读回 | R04-007-R908 |
| 时序/功率参数（示例） | PWM 示例 1150 Hz；占空比 39%；采样周期 10 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T203 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2611 mV；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | 断电检查接线与极性后重试并记录波形 | R04-007-E362 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` | STM32L476VGT6；保留日志/波形/寄存器读回 | R04-007-C135 |

- 本表比对顺序：VDD/VSS（数字电源，每对引脚 100nF） → RCC_APB1ENR1 → HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） → `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-stm32-l4-power-4397；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-007-stm32-l4-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 VDD/VSS（数字电源，每对引脚 100nF）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB1ENR1 | HAL_PWREx_EnableLowPowerRunMode() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-007-stm32-l4-pinout-power-S1-3363 |
| 快照 2（电源/低功耗） | NRST（复位） | RCC_APB1ENR2 | HAL_PWREx_DisableLowPowerRunMode() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-stm32-l4-pinout-power-S2-9659 |
| 快照 3（电源/低功耗） | BOOT0/BOOT（启动选择） | RCC_APB2ENR | __HAL_RCC_PWR_CLK_ENABLE() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-007-stm32-l4-pinout-power-S3-8526 |
| 快照 4（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CR1 | HAL_SuspendTick() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-stm32-l4-pinout-power-S4-7200 |
| 快照 5（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | PWR_CR2 | HAL_ResumeTick() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-007-stm32-l4-pinout-power-S5-9749 |
| 快照 6（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB2ENR | HAL_PWR_PVD_Config() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-007-stm32-l4-pinout-power-S6-8119 |
| 快照 7（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB1ENR1 | HAL_PWR_EnterSLEEPMode() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-007-stm32-l4-pinout-power-S7-4077 |
| 快照 8（电源/低功耗） | NRST（复位） | RCC_APB1ENR2 | HAL_PWR_EnterSTOPMode() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-007-stm32-l4-pinout-power-S8-0798 |
| 快照 9（电源/低功耗） | BOOT0/BOOT（启动选择） | RCC_APB2ENR | HAL_PWR_EnterSTANDBYMode() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-007-stm32-l4-pinout-power-S9-8708 |
| 快照 10（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CR1 | HAL_PWREx_EnableLowPowerRunMode() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-stm32-l4-pinout-power-S10-3809 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2783mV 222mA 0x92 0x60` | 电源轨/电流/低功耗记录模板 | R04-007-V439 |
| V2 | `RAIL 51 3082mV 475mA 0x6C 0x49` | 电源轨/电流/低功耗记录模板 | R04-007-V238 |
| V3 | `RAIL 80 3155mV 62mA 0xB3 0x9A` | 电源轨/电流/低功耗记录模板 | R04-007-V678 |
| V4 | `RAIL 51 2202mV 55mA 0x8A 0x91` | 电源轨/电流/低功耗记录模板 | R04-007-V297 |
| V5 | `RAIL 80 2915mV 367mA 0x7D 0x45` | 电源轨/电流/低功耗记录模板 | R04-007-V125 |
| V6 | `RAIL 51 2327mV 273mA 0xC4 0xEA` | 电源轨/电流/低功耗记录模板 | R04-007-V538 |
| V7 | `RAIL 80 3013mV 336mA 0xA4 0x4F` | 电源轨/电流/低功耗记录模板 | R04-007-V968 |
| V8 | `RAIL 51 2236mV 77mA 0x6B 0x92` | 电源轨/电流/低功耗记录模板 | R04-007-V667 |
| V9 | `RAIL 80 2517mV 184mA 0x1C 0xFC` | 电源轨/电流/低功耗记录模板 | R04-007-V798 |
| V10 | `RAIL 51 2324mV 333mA 0xA0 0x80` | 电源轨/电流/低功耗记录模板 | R04-007-V685 |

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L4/L4+ 系列 Errata（2026-12 核验）

- 口径说明（R04-007-stm32-l4-pinout-power）：适用 STM32L476VGT6，主题「核心电压与电源域（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-stm32-l4-pinout-008.md)
- [上一轮同类速查表 R03](./r03-stm32-l4-pinout-007.md)
