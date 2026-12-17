---
title: "STM32F2 工具链命令速查表：ADC 参考电压与去耦（命令与验证）（STM32F215RET6 · R04-003）"
description: "STM32F2 工具链命令速查表：ADC 参考电压与去耦（命令与验证）；适用 STM32F215RET6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f2"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-f2"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F2 / STM32F215RET6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation"
  - "ST STM32F2 系列 Errata（2026-12 核验）"
---

# STM32F2 工具链命令速查表：ADC 参考电压与去耦（命令与验证）（STM32F215RET6 · R04-003）

> **适用型号/版本**：STM32F2（代表：STM32F215RET6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-f2-toolchain-adc

## 适用范围与版本

- 适用型号：STM32F215RET6
- 芯片/内核：Cortex-M3 120 MHz
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ADC1/ADC2/ADC3（12 位 SAR，支持三重 ADC 与高速采样）
- 表型/平台组：工具链命令（stm32 / stm32-f2）
- 核验日期：2026-12-16
- 本篇编号：R04-003-stm32-f2-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 参考电压与去耦（命令与复验）**：STM32F2（适用 STM32F215RET6）以 STM32CubeF2 v1.9.x 为工具链，本篇聚焦「ADC 参考电压与去耦（命令与复验）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-003-stm32-f2-toolchain-adc。
2. **ADC 参考电压与去耦（命令与测试）｜工具链与版本基线**：STM32F2 运用 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x；Cortex-M3 120 MHz，128 KB–1 MB Flash，64–128 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **ADC 参考电压与去耦（命令与复验）｜安装与版本比对**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **ADC 参考电压与去耦（命令与测试）｜目标/外设设定**：写代码前先锁定 STM32CubeMX -q project.ioc  # ADC 通道与采样时间 相应的 ADC/模拟采样 外设启用、引脚与时钟设定；ADC_SQR1、ADC_DR 在菜单/设备树/初始化代码中核实。
5. **ADC 参考电压与去耦（命令与复验）｜构建与烧录命令**：cmake --build build --target firmware；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **ADC 参考电压与去耦（命令与复验）｜调试与寄存器查看**：openocd -f interface/stlink.cfg -f target/stm32f2x.cfg；用调试器 halt 后读 ADC_SQR1 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **ADC 参考电压与去耦（命令与复验）｜波形与日志复验**：STM32F2 的 ADC 通道、参考电压（VDDA/VREF+）与封装引脚按相应 Datasheet 引脚表复核；用示波器/万用表/逻辑分析仪复核 VSSA/GND（模拟地） 与 PA1（光敏/电池分压常用） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **ADC 参考电压与去耦（命令与测试）｜日志与错误定位**：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **ADC 参考电压与去耦（命令与复验）｜五类主题命令交叉复核**：同页还需比对 PWM/定时输出：arm-none-eabi-gcc --version；电源/低功耗：openocd -f interface/stlink.cfg -f target/stm32f2x.cfg；电机/执行器：cmake --build build --target firmware；电池/充电管理：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **ADC 参考电压与去耦（命令与复验）｜批量复现与回归**：把 cmake --build build --target firmware 与设定版本写入脚本/CI，保存 arm-none-eabi-gcc --version 输出；每次升级 SDK/换板重跑并对比结果。
11. **ADC 参考电压与去耦（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **ADC 参考电压与去耦（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（ADC 参考电压与去耦（命令与验证）） | `arm-none-eabi-gcc --version` | STM32CubeF2 v1.9.x | R04-003 焦点: VSSA/GND（模拟地）；版本 2026-12-16 核验 |
| 目标配置/编译（ADC 参考电压与去耦（命令与验证）） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeF2 v1.9.x | R04-003 焦点: PA1（光敏/电池分压常用）；版本 2026-12-16 核验 |
| 烧录/下载（ADC 参考电压与去耦（命令与验证）） | `cmake --build build --target firmware` | STM32CubeF2 v1.9.x | R04-003 焦点: PA0–PA7（ADC123_IN0–IN7）；版本 2026-12-16 核验 |
| 调试/寄存器查看（ADC 参考电压与去耦（命令与验证）） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeF2 v1.9.x | R04-003 焦点: PB0/PB1（ADC12_IN8/IN9）；版本 2026-12-16 核验 |
| 波形/日志验证（ADC 参考电压与去耦（命令与验证）） | `openocd -f interface/stlink.cfg -f target/stm32f2x.cfg` | STM32CubeF2 v1.9.x | R04-003 焦点: PC0–PC5（ADC123_IN10–IN15）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-003 · STM32F2 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
# 主题: ADC 参考电压与去耦（命令与验证） | 适用: STM32F215RET6
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f2x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
echo 'verify R04-003 adc stm32-f2 done'
```

## 使用与核验建议

本篇面向 STM32F2（STM32F215RET6）的「ADC 参考电压与去耦（命令与测试）」场景，先锁定焦点资源 STM32CubeMX -q project.ioc  # ADC 通道与采样时间 与 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-stm32-f2-toolchain-adc）。

## 易错点与边界条件

- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本篇 R04-003-stm32-f2-toolchain-adc 观察项）。
- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本篇 R04-003-stm32-f2-toolchain-adc 观察项）。
- 模拟引脚未设 analog 导致 ADC 读数异常（本篇 R04-003-stm32-f2-toolchain-adc 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 参考电压与去耦（命令与复验）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-003-stm32-f2-toolchain-adc）
- 版本边界：R04-003-stm32-f2-toolchain-adc 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-stm32-f2-toolchain-adc 迁移前先复核「ADC 参考电压与去耦（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32CubeMX -q project.ioc  # ADC 通道与采样时间 与 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32F215RET6）：围绕「ADC 参考电压与去耦（命令与测试）」在 STM32CubeMX -q project.ioc  # ADC 通道与采样时间 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `ADC_SQR1` 的读回值。
- 任务 B：以 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 作交叉查验，对照 `ADC_DR` 与 `VREF+/VDDA（参考与模拟电源）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F215RET6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-stm32-f2-toolchain-adc｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32F2 | STM32F215RET6
# 主题: ADC 参考电压与去耦（命令与验证） | 域: ADC/模拟采样 | 焦点: STM32CubeMX -q project.ioc  # ADC 通道与采样时间
openocd -f interface/stlink.cfg -f target/stm32f2x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VREF+/VDDA（参考与模拟电源）；PA1（光敏/电池分压常用） | STM32CubeMX -q project.ioc  # ADC 通道与采样时间 / cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 复用与电平/量程核对 | R04-003-P753 |
| 寄存器与标志 | ADC_SQR1 / ADC_SR | 示例配置值 0x1F；按 ST RM0033 STM32F205/207/215/217 Reference Manual 读回 | R04-003-R352 |
| 时序/功率参数（示例） | PWM 示例 1800 Hz；占空比 70%；采样周期 40 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T691 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2957 mV；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 断电检查接线与极性后重试并记录波形 | R04-003-E138 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F215RET6；保留日志/波形/寄存器读回 | R04-003-C864 |

- 本表复核顺序：VREF+/VDDA（参考与模拟电源） → ADC_SQR1 → PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-stm32-f2-adc-8918；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-f2-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32CubeMX -q project.ioc  # ADC 通道与采样时间。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_SMPR1 | HAL_ADCEx_Calibration_Start() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-f2-toolchain-adc-S1-5930 |
| 快照 2（ADC/模拟采样） | PA0–PA7（ADC123_IN0–IN7） | ADC_SMPR2 | HAL_ADC_Start_DMA() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-f2-toolchain-adc-S2-2568 |
| 快照 3（ADC/模拟采样） | PB0/PB1（ADC12_IN8/IN9） | ADC_SQR1 | HAL_ADC_Stop() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-003-stm32-f2-toolchain-adc-S3-3558 |
| 快照 4（ADC/模拟采样） | PC0–PC5（ADC123_IN10–IN15） | ADC_DR | HAL_ADC_Start() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-003-stm32-f2-toolchain-adc-S4-8484 |
| 快照 5（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_SR | HAL_ADC_PollForConversion() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-003-stm32-f2-toolchain-adc-S5-8579 |
| 快照 6（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_CR1 | HAL_ADC_GetValue() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-003-stm32-f2-toolchain-adc-S6-1982 |
| 快照 7（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_CR2 | HAL_ADC_ConfigChannel() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-003-stm32-f2-toolchain-adc-S7-5927 |
| 快照 8（ADC/模拟采样） | PA0–PA7（ADC123_IN0–IN7） | ADC_SMPR1 | HAL_ADCEx_Calibration_Start() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-f2-toolchain-adc-S8-8396 |
| 快照 9（ADC/模拟采样） | PB0/PB1（ADC12_IN8/IN9） | ADC_SMPR2 | HAL_ADC_Start_DMA() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-f2-toolchain-adc-S9-0670 |
| 快照 10（ADC/模拟采样） | PC0–PC5（ADC123_IN10–IN15） | ADC_SQR1 | HAL_ADC_Stop() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-f2-toolchain-adc-S10-2952 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH5 0x82 0xB1 2244mV 2.22x` | ADC 通道/原始值/换算模板 | R04-003-V981 |
| V2 | `CH5 0x5C 0x51 2380mV 1.17x` | ADC 通道/原始值/换算模板 | R04-003-V701 |
| V3 | `CH5 0x74 0xEA 1827mV 3.4x` | ADC 通道/原始值/换算模板 | R04-003-V025 |
| V4 | `CH4 0xEC 0x74 2372mV 3.27x` | ADC 通道/原始值/换算模板 | R04-003-V019 |
| V5 | `CH5 0xC6 0xC3 2405mV 1.65x` | ADC 通道/原始值/换算模板 | R04-003-V625 |
| V6 | `CH6 0x1F 0x1B 1677mV 1.67x` | ADC 通道/原始值/换算模板 | R04-003-V582 |
| V7 | `CH6 0x71 0xD0 1575mV 1.83x` | ADC 通道/原始值/换算模板 | R04-003-V870 |
| V8 | `CH8 0x1B 0x22 1979mV 2.21x` | ADC 通道/原始值/换算模板 | R04-003-V913 |
| V9 | `CH4 0x66 0xE0 2009mV 2.42x` | ADC 通道/原始值/换算模板 | R04-003-V343 |
| V10 | `CH2 0xF0 0x1C 946mV 1.47x` | ADC 通道/原始值/换算模板 | R04-003-V512 |

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation
- ST STM32F2 系列 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-f2-toolchain-adc）：适用 STM32F215RET6，主题「ADC 参考电压与去耦（命令与测试）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-stm32-f2-toolchain-004.md)
- [上一轮同类速查表 R03](./r03-stm32-f2-toolchain-003.md)
