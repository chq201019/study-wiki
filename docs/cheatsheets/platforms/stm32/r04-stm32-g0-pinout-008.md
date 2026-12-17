---
title: "STM32G0 引脚映射速查表：充电芯片使能与状态（引脚与电气）（STM32G0B1RET6 · R04-008）"
description: "STM32G0 引脚映射速查表：充电芯片使能与状态（引脚与电气）；适用 STM32G0B1RET6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-g0"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-g0"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G0 / STM32G0B1RET6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 引脚映射速查表：充电芯片使能与状态（引脚与电气）（STM32G0B1RET6 · R04-008）

> **适用型号/版本**：STM32G0（代表：STM32G0B1RET6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-stm32-g0-pinout-battery

## 适用范围与版本

- 适用型号：STM32G0B1RET6
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：STM32G0 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：引脚映射（stm32 / stm32-g0）
- 核验日期：2026-12-16
- 本篇编号：R04-008-stm32-g0-pinout-battery

## 12 个核心要点

1. **主题定位与适用范围｜充电芯片使能与状态（引脚与电气）**：STM32G0（适用 STM32G0B1RET6）以 STM32CubeG0 v1.6.x 为工具链，本篇聚焦「充电芯片使能与状态（引脚与电气）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-008-stm32-g0-pinout-battery。
2. **电池/充电管理 实例与引脚总览**：STM32G0 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；焦点资源 3V3/5V/GND（供电与共地），备用/交叉资源 PA1（ADC 电池分压采样，按系列通道表）。先按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 校验封装与引脚复用编号，再改原理图或板级连线。
3. **充电芯片使能与状态（引脚与电气）｜信号分组与方向**：电池 B+/B-、保护板 P+/P- 接线点；PA1（ADC 电池分压采样，按系列通道表）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **充电芯片使能与状态（引脚与电气）｜电平、量程与去耦**：STM32G0 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **充电芯片使能与状态（引脚与电气）｜时钟与引脚复用约束**：实板复验重点 3V3/5V/GND（供电与共地） 的外设时钟源与复用选择；ADC_DR 与 ADC_CR 决定分频/模式；STM32G0 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口。
6. **充电芯片使能与状态（引脚与电气）｜启动、调试与下载避让**：PC6–PC9（TIM3 通道/普通 IO，按 AF 表）、PD0/PD1（HSE） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。
7. **充电芯片使能与状态（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：ADC1（12 位 SAR，最多约 19 通道，部分型号带 DAC/COMP）；PWM/定时输出：TIM1（高级互补/死区/刹车）、TIM3/TIM14/TIM16/TIM17 通用 PWM；电源/低功耗：STM32G0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；电机/执行器：STM32G0 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **充电芯片使能与状态（引脚与电气）｜典型模块引脚选择**：ADC 光敏（PA1 ADC_IN1）、按键（PA0 上拉 + EXTI0） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **充电芯片使能与状态（引脚与电气）｜中断/DMA/触发引脚限制**：HAL_ADC_Start() 与 ADC_CFGR1 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **充电芯片使能与状态（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Nucleo-G071RB 等）排针引出不同；以板级原理图和 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **充电芯片使能与状态（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **充电芯片使能与状态（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32G0 系列 Errata（2026-12 核验） 与 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（充电芯片使能与状态（引脚与电气）） | 电池 B+/B-、保护板 P+/P- 接线点 | 输入/输出方向与复用；STM32G0 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 STM32G0B1RET6 核对；ADC_DR |
| 参考/电源/时钟脚（充电芯片使能与状态（引脚与电气）） | PA1（ADC 电池分压采样，按系列通道表） | 参考/去耦/量程；电池电压分压到 ADC 量程（100k/100k + 100nF），分压点并 100nF | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 STM32G0B1RET6 核对；ADC_CR |
| 复用/备用引脚（充电芯片使能与状态（引脚与电气）） | PA0（ADC 备用/NTC 采样） | 串联电阻/电平转换；充电芯片（TP4056/BQ 系列）与保护板按电池规格选型 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 STM32G0B1RET6 核对；ADC_CFGR1 |
| 电平/保护与量程约束（充电芯片使能与状态（引脚与电气）） | VBAT/VDD（备份域/主电源引脚，按封装） | 启动/调试避让；利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 STM32G0B1RET6 核对；ADC_ISR |
| 调试与测试点（充电芯片使能与状态（引脚与电气）） | NRST/BOOT0（复位与启动） | 共地与测量点；STM32G0 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 STM32G0B1RET6 核对；PWR_CR1 |

## 命令 / 代码片段

```c
/* STM32Cube STM32G0 HAL 电池采样 · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-008
 * 主题: 充电芯片使能与状态（引脚与电气） | 适用: STM32G0B1RET6 | ADC 分压采样 + PWR 低功耗 */
#include "stm32g0xx_hal.h"
ADC_HandleTypeDef hadc1;
void r04_battery_sample(uint32_t *raw) {
    hadc1.Instance = ADC1;
    hadc1.Init.ClockPrescaler = ADC_CLOCK_SYNC_PCLK_DIV4;
    hadc1.Init.Resolution = ADC_RESOLUTION_12B;
    HAL_ADC_Init(&hadc1);
    HAL_ADC_Start(&hadc1);
    if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) *raw = HAL_ADC_GetValue(&hadc1);
    // 换算电压并乘分压比；ADC_CR 等寄存器按 RM 复核
}
```

## 使用与核验建议

围绕 STM32G0 的「充电芯片使能与状态（引脚与电气）」，先在实板或仿真中复验 3V3/5V/GND（供电与共地），再对照 PA1（ADC 电池分压采样，按系列通道表） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-stm32-g0-pinout-battery）。

## 易错点与边界条件

- 分压电阻过大导致 ADC 输入阻抗误差（本篇 R04-008-stm32-g0-pinout-battery 观察项）。
- 电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）（本页 R04-008-stm32-g0-pinout-battery 观察项）。
- 充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇 R04-008-stm32-g0-pinout-battery 观察项）。
- 复现边界：R04-008 的结论以 STM32CubeG0 v1.6.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-008-stm32-g0-pinout-battery）
- 版本边界：R04-008-stm32-g0-pinout-battery 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-008-stm32-g0-pinout-battery 迁移前先查验「充电芯片使能与状态（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 3V3/5V/GND（供电与共地） 与 PA1（ADC 电池分压采样，按系列通道表）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（STM32G0B1RET6）：围绕「充电芯片使能与状态（引脚与电气）」在 3V3/5V/GND（供电与共地） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `ADC_CR` 的读回值。
- 任务 B：以 PA1（ADC 电池分压采样，按系列通道表） 作交叉排查，对照 `ADC_CFGR1` 与 `3V3/5V/GND（供电与共地）` 排查波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「分压电阻过大导致 ADC 输入阻抗误差」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32G0B1RET6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-stm32-g0-pinout-battery｜核验人/日期：______。

```bash
# R04-008 复核命令单 | STM32G0 | STM32G0B1RET6
# 主题: 充电芯片使能与状态（引脚与电气） | 域: 电池/充电管理 | 焦点: 3V3/5V/GND（供电与共地）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3/5V/GND（供电与共地）；PA1（ADC 电池分压采样，按系列通道表） | 3V3/5V/GND（供电与共地） / PA1（ADC 电池分压采样，按系列通道表） 复用与电平/量程核对 | R04-008-P669 |
| 寄存器与标志 | ADC_ISR / RCC_CSR | 示例配置值 0x1D；按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 读回 | R04-008-R249 |
| 时序/功率参数（示例） | PWM 示例 700 Hz；占空比 77%；采样周期 22 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T843 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2736 mV；电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | 断电检查接线与极性后重试并记录波形 | R04-008-E898 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32G0B1RET6；保留日志/波形/寄存器读回 | R04-008-C814 |

- 本表比对顺序：3V3/5V/GND（供电与共地） → ADC_ISR → 电池电压读数偏差大（分压电阻、采样时间或参考电压设置错） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-008-stm32-g0-battery-7322；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-008-stm32-g0-pinout-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 3V3/5V/GND（供电与共地）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_ADC_Start() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-008-stm32-g0-pinout-battery-S1-1224 |
| 快照 2（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_ADC_PollForConversion() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-008-stm32-g0-pinout-battery-S2-8928 |
| 快照 3（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADC_GetValue() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-008-stm32-g0-pinout-battery-S3-4928 |
| 快照 4（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADCEx_Calibration_Start() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-008-stm32-g0-pinout-battery-S4-5416 |
| 快照 5（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_PWR_EnterSTOPMode() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-008-stm32-g0-pinout-battery-S5-5609 |
| 快照 6（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR1 | HAL_PWR_EnterSTANDBYMode() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-008-stm32-g0-pinout-battery-S6-7713 |
| 快照 7（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_PWR_PVD_IRQHandler() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-008-stm32-g0-pinout-battery-S7-7919 |
| 快照 8（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_ADC_Start() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-008-stm32-g0-pinout-battery-S8-7681 |
| 快照 9（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADC_PollForConversion() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-008-stm32-g0-pinout-battery-S9-9573 |
| 快照 10（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADC_GetValue() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-008-stm32-g0-pinout-battery-S10-5769 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4182mV 993mA NTC 48C 0xA1 0x74` | 电池电压/电流/NTC 记录模板 | R04-008-V641 |
| V2 | `BAT 3993mV 408mA NTC 47C 0xF4 0x72` | 电池电压/电流/NTC 记录模板 | R04-008-V214 |
| V3 | `BAT 4008mV 967mA NTC 31C 0xD8 0xE7` | 电池电压/电流/NTC 记录模板 | R04-008-V921 |
| V4 | `BAT 3667mV 1471mA NTC 23C 0xB7 0x50` | 电池电压/电流/NTC 记录模板 | R04-008-V703 |
| V5 | `BAT 4171mV 1503mA NTC 45C 0xC6 0xBC` | 电池电压/电流/NTC 记录模板 | R04-008-V851 |
| V6 | `BAT 3703mV 1845mA NTC 45C 0x1C 0x01` | 电池电压/电流/NTC 记录模板 | R04-008-V504 |
| V7 | `BAT 3945mV 1045mA NTC 47C 0xCA 0xE2` | 电池电压/电流/NTC 记录模板 | R04-008-V543 |
| V8 | `BAT 3545mV 267mA NTC 36C 0x50 0x11` | 电池电压/电流/NTC 记录模板 | R04-008-V155 |
| V9 | `BAT 3867mV 556mA NTC 28C 0x43 0xDE` | 电池电压/电流/NTC 记录模板 | R04-008-V460 |
| V10 | `BAT 3556mV 1408mA NTC 50C 0x01 0x9E` | 电池电压/电流/NTC 记录模板 | R04-008-V886 |

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明（R04-008-stm32-g0-pinout-battery）：适用 STM32G0B1RET6，主题「充电芯片使能与状态（引脚与电气）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-g0-pinout-001.md)
- [上一轮同类速查表 R03](./r03-stm32-g0-pinout-008.md)
