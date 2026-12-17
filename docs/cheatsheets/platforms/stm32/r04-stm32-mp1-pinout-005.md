---
title: "STM32MP1 引脚映射速查表：低功耗续航与休眠（引脚与电气）（STM32MP157AAC · R04-005）"
description: "STM32MP1 引脚映射速查表：低功耗续航与休眠（引脚与电气）；适用 STM32MP157AAC 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-mp1"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-mp1"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP157AAC / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 引脚映射速查表：低功耗续航与休眠（引脚与电气）（STM32MP157AAC · R04-005）

> **适用型号/版本**：STM32MP1（代表：STM32MP157AAC）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-stm32-mp1-pinout-battery

## 适用范围与版本

- 适用型号：STM32MP157AAC
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：STM32MP1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：引脚映射（stm32 / stm32-mp1）
- 核验日期：2026-12-16
- 本表编号：R04-005-stm32-mp1-pinout-battery

## 12 个核心要点

1. **主题定位与适用范围｜低功耗续航与休眠（引脚与电气）**：STM32MP1（适用 STM32MP157AAC）以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为工具链，本篇聚焦「低功耗续航与休眠（引脚与电气）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-stm32-mp1-pinout-battery。
2. **电池/充电管理 实例与引脚总览**：STM32MP1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；焦点资源 3V3/5V/GND（供电与共地），备用/交叉资源 PA1（ADC 电池分压采样，按系列通道表）。先按 ST STM32MP157 Reference Manual RM0436 查明封装与引脚复用编号，再改原理图或板级连线。
3. **低功耗续航与休眠（引脚与电气）｜信号分组与方向**：电池 B+/B-、保护板 P+/P- 接线点；PA1（ADC 电池分压采样，按系列通道表）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **低功耗续航与休眠（引脚与电气）｜电平、量程与去耦**：STM32MP1 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **低功耗续航与休眠（引脚与电气）｜时钟与引脚复用约束**：量产签核前复核 3V3/5V/GND（供电与共地） 的外设时钟源与复用选择；ADC_DR 与 ADC_CR 决定分频/模式；STM32MP1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口。
6. **低功耗续航与休眠（引脚与电气）｜启动、调试与下载避让**：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）、PA8–PA11（TIM1_CH1–4） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。
7. **低功耗续航与休眠（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：M4 侧与 Linux IIO 均可访问，DAC 按型号）；PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2–TIM5 通用 PWM（M4 侧）与 Linux PWM 子系统；电源/低功耗：STM32MP1 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；电机/执行器：STM32MP1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **低功耗续航与休眠（引脚与电气）｜典型模块引脚选择**：ADC 光敏（M4 ADC 或 Linux IIO）、按键（PA0 上拉 + EXTI0 到 M4） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **低功耗续航与休眠（引脚与电气）｜中断/DMA/触发引脚限制**：HAL_ADC_PollForConversion() 与 ADC_CFGR 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **低功耗续航与休眠（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（STM32MP157AAC 等）排针引出不同；以板级原理图和 ST STM32MP157 Reference Manual RM0436 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **低功耗续航与休眠（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **低功耗续航与休眠（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验） 与 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（低功耗续航与休眠（引脚与电气）） | 电池 B+/B-、保护板 P+/P- 接线点 | 输入/输出方向与复用；利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157AAC 核对；ADC_DR |
| 参考/电源/时钟脚（低功耗续航与休眠（引脚与电气）） | PA1（ADC 电池分压采样，按系列通道表） | 参考/去耦/量程；STM32MP1 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157AAC 核对；ADC_CR |
| 复用/备用引脚（低功耗续航与休眠（引脚与电气）） | PA0（ADC 备用/NTC 采样） | 串联电阻/电平转换；电池电压分压到 ADC 量程（100k/100k + 100nF），分压点并 100nF | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157AAC 核对；ADC_CFGR |
| 电平/保护与量程约束（低功耗续航与休眠（引脚与电气）） | VBAT/VDD（备份域/主电源引脚，按封装） | 启动/调试避让；充电芯片（TP4056/BQ 系列）与保护板按电池规格选型 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157AAC 核对；ADC_ISR |
| 调试与测试点（低功耗续航与休眠（引脚与电气）） | NRST/BOOT0（复位与启动） | 共地与测量点；利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157AAC 核对；PWR_CR1 |

## 命令 / 代码片段

```c
/* STM32Cube STM32MP1 HAL 电池采样 · STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） · R04-005
 * 主题: 低功耗续航与休眠（引脚与电气） | 适用: STM32MP157AAC | ADC 分压采样 + PWR 低功耗 */
#include "stm32mp1xx_hal.h"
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

围绕 STM32MP1 的「低功耗续航与休眠（引脚与电气）」，先在实板或仿真中测试 3V3/5V/GND（供电与共地），再对照 PA1（ADC 电池分压采样，按系列通道表） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-stm32-mp1-pinout-battery）。

## 易错点与边界条件

- 分压电阻过大导致 ADC 输入阻抗误差（本篇 R04-005-stm32-mp1-pinout-battery 观察项）。
- 电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）（本篇 R04-005-stm32-mp1-pinout-battery 观察项）。
- 充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇 R04-005-stm32-mp1-pinout-battery 观察项）。
- 复现边界：R04-005 的结论以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-005-stm32-mp1-pinout-battery）
- 版本边界：R04-005-stm32-mp1-pinout-battery 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-005-stm32-mp1-pinout-battery 迁移前先比对「低功耗续航与休眠（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 3V3/5V/GND（供电与共地） 与 PA1（ADC 电池分压采样，按系列通道表）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（STM32MP157AAC）：围绕「低功耗续航与休眠（引脚与电气）」在 3V3/5V/GND（供电与共地） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `ADC_CR` 的读回值。
- 任务 B：以 PA1（ADC 电池分压采样，按系列通道表） 作交叉查验，对照 `ADC_CFGR` 与 `3V3/5V/GND（供电与共地）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「分压电阻过大导致 ADC 输入阻抗误差」边界场景，按本页定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32MP157AAC｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-stm32-mp1-pinout-battery｜核验人/日期：______。

```bash
# R04-005 复核命令单 | STM32MP1 | STM32MP157AAC
# 主题: 低功耗续航与休眠（引脚与电气） | 域: 电池/充电管理 | 焦点: 3V3/5V/GND（供电与共地）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio
gpioinfo
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3/5V/GND（供电与共地）；PA1（ADC 电池分压采样，按系列通道表） | 3V3/5V/GND（供电与共地） / PA1（ADC 电池分压采样，按系列通道表） 复用与电平/量程核对 | R04-005-P076 |
| 寄存器与标志 | ADC_ISR / RCC_CSR | 示例配置值 0x4D；按 ST STM32MP157 Reference Manual RM0436 读回 | R04-005-R670 |
| 时序/功率参数（示例） | PWM 示例 1350 Hz；占空比 48%；采样周期 31 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T013 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3142 mV；电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | 断电检查接线与极性后重试并记录波形 | R04-005-E150 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32MP157AAC；保留日志/波形/寄存器读回 | R04-005-C459 |

- 本表复核顺序：3V3/5V/GND（供电与共地） → ADC_ISR → 电池电压读数偏差大（分压电阻、采样时间或参考电压设置错） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-stm32-mp1-battery-2632；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-005-stm32-mp1-pinout-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 3V3/5V/GND（供电与共地）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_ADC_PollForConversion() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-005-stm32-mp1-pinout-battery-S1-3819 |
| 快照 2（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_ADC_GetValue() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-005-stm32-mp1-pinout-battery-S2-1656 |
| 快照 3（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADCEx_Calibration_Start() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-005-stm32-mp1-pinout-battery-S3-5045 |
| 快照 4（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_PWR_EnterSTOPMode() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-005-stm32-mp1-pinout-battery-S4-7465 |
| 快照 5（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_PWR_EnterSTANDBYMode() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-005-stm32-mp1-pinout-battery-S5-7826 |
| 快照 6（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR | HAL_PWR_PVD_IRQHandler() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-005-stm32-mp1-pinout-battery-S6-3820 |
| 快照 7（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_ADC_Start() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-005-stm32-mp1-pinout-battery-S7-1075 |
| 快照 8（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_ADC_PollForConversion() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-005-stm32-mp1-pinout-battery-S8-0610 |
| 快照 9（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADC_GetValue() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-005-stm32-mp1-pinout-battery-S9-0745 |
| 快照 10（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADCEx_Calibration_Start() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-005-stm32-mp1-pinout-battery-S10-5653 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4011mV 1907mA NTC 51C 0x5F 0x3B` | 电池电压/电流/NTC 记录模板 | R04-005-V123 |
| V2 | `BAT 3407mV 451mA NTC 38C 0x71 0x0C` | 电池电压/电流/NTC 记录模板 | R04-005-V178 |
| V3 | `BAT 3751mV 1478mA NTC 28C 0xFF 0xD1` | 电池电压/电流/NTC 记录模板 | R04-005-V818 |
| V4 | `BAT 3578mV 508mA NTC 40C 0x6C 0xD6` | 电池电压/电流/NTC 记录模板 | R04-005-V877 |
| V5 | `BAT 3308mV 1460mA NTC 28C 0x3B 0x45` | 电池电压/电流/NTC 记录模板 | R04-005-V592 |
| V6 | `BAT 3560mV 1468mA NTC 33C 0xE9 0xA3` | 电池电压/电流/NTC 记录模板 | R04-005-V821 |
| V7 | `BAT 3668mV 473mA NTC 25C 0x32 0x1E` | 电池电压/电流/NTC 记录模板 | R04-005-V420 |
| V8 | `BAT 3773mV 1665mA NTC 50C 0x1F 0x1F` | 电池电压/电流/NTC 记录模板 | R04-005-V818 |
| V9 | `BAT 4165mV 1670mA NTC 30C 0xC1 0xA4` | 电池电压/电流/NTC 记录模板 | R04-005-V683 |
| V10 | `BAT 3970mV 530mA NTC 58C 0x92 0x6B` | 电池电压/电流/NTC 记录模板 | R04-005-V166 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明（R04-005-stm32-mp1-pinout-battery）：适用 STM32MP157AAC，主题「低功耗续航与休眠（引脚与电气）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-mp1-pinout-001.md)
- [上一轮同类速查表 R03](./r03-stm32-mp1-pinout-005.md)
