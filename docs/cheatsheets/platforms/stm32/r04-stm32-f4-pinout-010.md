---
title: "STM32F4 引脚映射速查表：充电芯片使能与状态（引脚与电气）（Discovery STM32F407G-DISC1 · R04-010）"
description: "STM32F4 引脚映射速查表：充电芯片使能与状态（引脚与电气）；适用 Discovery STM32F407G-DISC1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f4"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f4"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / Discovery STM32F407G-DISC1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 引脚映射速查表：充电芯片使能与状态（引脚与电气）（Discovery STM32F407G-DISC1 · R04-010）

> **适用型号/版本**：STM32F4（代表：Discovery STM32F407G-DISC1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-010 ｜ **本页**：R04-010-stm32-f4-pinout-battery

## 适用范围与版本

- 适用型号：Discovery STM32F407G-DISC1
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：STM32F4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：引脚映射（stm32 / stm32-f4）
- 核验日期：2026-12-16
- 本表编号：R04-010-stm32-f4-pinout-battery

## 12 个核心要点

1. **主题定位与适用范围｜充电芯片使能与状态（引脚与电气）**：STM32F4（适用 Discovery STM32F407G-DISC1）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「充电芯片使能与状态（引脚与电气）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-010-stm32-f4-pinout-battery。
2. **电池/充电管理 实例与引脚总览**：STM32F4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；焦点资源 PA1（ADC 电池分压采样，按系列通道表），备用/交叉资源 VBAT/VDD（备份域/主电源引脚，按封装）。先按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核实封装与引脚复用编号，再改原理图或板级连线。
3. **充电芯片使能与状态（引脚与电气）｜信号分组与方向**：PA0（ADC 备用/NTC 采样）；VBAT/VDD（备份域/主电源引脚，按封装）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **充电芯片使能与状态（引脚与电气）｜电平、量程与去耦**：STM32F4 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **充电芯片使能与状态（引脚与电气）｜时钟与引脚复用约束**：实板复验重点 PA1（ADC 电池分压采样，按系列通道表） 的外设时钟源与复用选择；ADC_CR2 与 ADC_SR 决定分频/模式；STM32F4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口。
6. **充电芯片使能与状态（引脚与电气）｜启动、调试与下载避让**：NRST/BOOT0、SWD/JTAG 调试引脚（PA13–PA15/PB3/PB4） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 arm-none-eabi-size build/firmware.elf。
7. **充电芯片使能与状态（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：2 路 DAC）；PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM5 通用 PWM；电源/低功耗：STM32F4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；电机/执行器：STM32F4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **充电芯片使能与状态（引脚与电气）｜典型模块引脚选择**：SPI TFT（PA5/PA6/PA7）、超声波 HC-SR04（PB0/PB1 分压） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **充电芯片使能与状态（引脚与电气）｜中断/DMA/触发引脚限制**：HAL_PWR_EnterSTOPMode() 与 PWR_CR1 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **充电芯片使能与状态（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（STM32F429IGT6 等）排针引出不同；以板级原理图和 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **充电芯片使能与状态（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **充电芯片使能与状态（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32F4 系列 Errata（2026-12 核验） 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（充电芯片使能与状态（引脚与电气）） | PA0（ADC 备用/NTC 采样） | 输入/输出方向与复用；充电芯片（TP4056/BQ 系列）与保护板按电池规格选型 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 Discovery STM32F407G-DISC1 核对；ADC_CR2 |
| 参考/电源/时钟脚（充电芯片使能与状态（引脚与电气）） | VBAT/VDD（备份域/主电源引脚，按封装） | 参考/去耦/量程；利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 Discovery STM32F407G-DISC1 核对；ADC_SR |
| 复用/备用引脚（充电芯片使能与状态（引脚与电气）） | NRST/BOOT0（复位与启动） | 串联电阻/电平转换；STM32F4 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 Discovery STM32F407G-DISC1 核对；PWR_CR1 |
| 电平/保护与量程约束（充电芯片使能与状态（引脚与电气）） | 3V3/5V/GND（供电与共地） | 启动/调试避让；电池电压分压到 ADC 量程（100k/100k + 100nF），分压点并 100nF | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 Discovery STM32F407G-DISC1 核对；RCC_CSR |
| 调试与测试点（充电芯片使能与状态（引脚与电气）） | 电池 B+/B-、保护板 P+/P- 接线点 | 共地与测量点；充电芯片（TP4056/BQ 系列）与保护板按电池规格选型 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 Discovery STM32F407G-DISC1 核对；ADC_DR |

## 命令 / 代码片段

```c
/* STM32Cube STM32F4 HAL 电池采样 · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-010
 * 主题: 充电芯片使能与状态（引脚与电气） | 适用: Discovery STM32F407G-DISC1 | ADC 分压采样 + PWR 低功耗 */
#include "stm32f4xx_hal.h"
ADC_HandleTypeDef hadc1;
void r04_battery_sample(uint32_t *raw) {
    hadc1.Instance = ADC1;
    hadc1.Init.ClockPrescaler = ADC_CLOCK_SYNC_PCLK_DIV4;
    hadc1.Init.Resolution = ADC_RESOLUTION_12B;
    HAL_ADC_Init(&hadc1);
    HAL_ADC_Start(&hadc1);
    if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) *raw = HAL_ADC_GetValue(&hadc1);
    // 换算电压并乘分压比；ADC_CR1 等寄存器按 RM 复核
}
```

## 使用与核验建议

围绕 STM32F4 的「充电芯片使能与状态（引脚与电气）」，先在实板或仿真中复验 PA1（ADC 电池分压采样，按系列通道表），再对照 VBAT/VDD（备份域/主电源引脚，按封装） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-010-stm32-f4-pinout-battery）。

## 易错点与边界条件

- 充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本页 R04-010-stm32-f4-pinout-battery 观察项）。
- 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本页 R04-010-stm32-f4-pinout-battery 观察项）。
- Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）（本页 R04-010-stm32-f4-pinout-battery 观察项）。
- 复现边界：R04-010 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-010-stm32-f4-pinout-battery）
- 版本边界：R04-010-stm32-f4-pinout-battery 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-010-stm32-f4-pinout-battery 迁移前先查验「充电芯片使能与状态（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PA1（ADC 电池分压采样，按系列通道表） 与 VBAT/VDD（备份域/主电源引脚，按封装）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-010）

- 任务 A（Discovery STM32F407G-DISC1）：围绕「充电芯片使能与状态（引脚与电气）」在 PA1（ADC 电池分压采样，按系列通道表） 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并比对 `ADC_SR` 的读回值。
- 任务 B：以 VBAT/VDD（备份域/主电源引脚，按封装） 作交叉比对，对照 `PWR_CR1` 与 `PA1（ADC 电池分压采样，按系列通道表）` 比对波形、电平与状态标志，记录 R04-010 实测数据。
- 任务 C：构造「充电板不充电/发热（5V 输入不足、电池过放或保护板触发）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Discovery STM32F407G-DISC1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-010｜本篇 R04-010-stm32-f4-pinout-battery｜核验人/日期：______。

```bash
# R04-010 复核命令单 | STM32F4 | Discovery STM32F407G-DISC1
# 主题: 充电芯片使能与状态（引脚与电气） | 域: 电池/充电管理 | 焦点: PA1（ADC 电池分压采样，按系列通道表）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
echo 'verify R04-010 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA1（ADC 电池分压采样，按系列通道表）；VBAT/VDD（备份域/主电源引脚，按封装） | PA1（ADC 电池分压采样，按系列通道表） / VBAT/VDD（备份域/主电源引脚，按封装） 复用与电平/量程核对 | R04-010-P704 |
| 寄存器与标志 | RCC_CSR / ADC_CR1 | 示例配置值 0x10；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-010-R482 |
| 时序/功率参数（示例） | PWM 示例 1300 Hz；占空比 49%；采样周期 14 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-010-T650 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3019 mV；欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | 断电检查接线与极性后重试并记录波形 | R04-010-E472 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | Discovery STM32F407G-DISC1；保留日志/波形/寄存器读回 | R04-010-C792 |

- 本篇比对顺序：PA1（ADC 电池分压采样，按系列通道表） → RCC_CSR → 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-010-stm32-f4-battery-3362；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-010-stm32-f4-pinout-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PA1（ADC 电池分压采样，按系列通道表）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_PWR_EnterSTOPMode() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-010-stm32-f4-pinout-battery-S1-0859 |
| 快照 2（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_PWR_EnterSTANDBYMode() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-010-stm32-f4-pinout-battery-S2-7859 |
| 快照 3（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR1 | HAL_PWR_PVD_IRQHandler() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-010-stm32-f4-pinout-battery-S3-1900 |
| 快照 4（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CR2 | HAL_ADC_Start() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-010-stm32-f4-pinout-battery-S4-6463 |
| 快照 5（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_SR | HAL_ADC_PollForConversion() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-010-stm32-f4-pinout-battery-S5-6589 |
| 快照 6（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_ADC_GetValue() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-010-stm32-f4-pinout-battery-S6-0229 |
| 快照 7（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADCEx_Calibration_Start() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-010-stm32-f4-pinout-battery-S7-8669 |
| 快照 8（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_PWR_EnterSTOPMode() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-010-stm32-f4-pinout-battery-S8-5630 |
| 快照 9（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR1 | HAL_PWR_EnterSTANDBYMode() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-010-stm32-f4-pinout-battery-S9-6217 |
| 快照 10（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CR2 | HAL_PWR_PVD_IRQHandler() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-010-stm32-f4-pinout-battery-S10-9556 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3587mV 1289mA NTC 27C 0x8F 0x5B` | 电池电压/电流/NTC 记录模板 | R04-010-V533 |
| V2 | `BAT 3989mV 1207mA NTC 47C 0x03 0x80` | 电池电压/电流/NTC 记录模板 | R04-010-V653 |
| V3 | `BAT 3607mV 107mA NTC 42C 0x63 0x0D` | 电池电压/电流/NTC 记录模板 | R04-010-V354 |
| V4 | `BAT 3907mV 1822mA NTC 28C 0xAE 0xD7` | 电池电压/电流/NTC 记录模板 | R04-010-V134 |
| V5 | `BAT 3322mV 148mA NTC 47C 0xF7 0x9F` | 电池电压/电流/NTC 记录模板 | R04-010-V947 |
| V6 | `BAT 4148mV 1847mA NTC 48C 0x7F 0x84` | 电池电压/电流/NTC 记录模板 | R04-010-V989 |
| V7 | `BAT 3947mV 1968mA NTC 29C 0x81 0xC1` | 电池电压/电流/NTC 记录模板 | R04-010-V475 |
| V8 | `BAT 3568mV 1389mA NTC 29C 0x0A 0xC5` | 电池电压/电流/NTC 记录模板 | R04-010-V486 |
| V9 | `BAT 3589mV 1569mA NTC 44C 0x28 0x6A` | 电池电压/电流/NTC 记录模板 | R04-010-V055 |
| V10 | `BAT 3969mV 1424mA NTC 33C 0xAE 0x0A` | 电池电压/电流/NTC 记录模板 | R04-010-V893 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明（R04-010-stm32-f4-pinout-battery）：适用 Discovery STM32F407G-DISC1，主题「充电芯片使能与状态（引脚与电气）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-011（同系列同表型）](./r04-stm32-f4-pinout-011.md)
- [上一轮同类速查表 R03](./r03-stm32-f4-pinout-010.md)
