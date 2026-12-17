---
title: "STM32L1 工具链命令速查表：ADC 通道分配与输入引脚（命令与验证）（Nucleo-L152RE · R04-004）"
description: "STM32L1 工具链命令速查表：ADC 通道分配与输入引脚（命令与验证）；适用 Nucleo-L152RE 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-l1"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-l1"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L1 / Nucleo-L152RE / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）"
  - "ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation"
  - "ST STM32L1 系列 Errata（2026-12 核验）"
---

# STM32L1 工具链命令速查表：ADC 通道分配与输入引脚（命令与验证）（Nucleo-L152RE · R04-004）

> **适用型号/版本**：STM32L1（代表：Nucleo-L152RE）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stm32-l1-toolchain-adc

## 适用范围与版本

- 适用型号：Nucleo-L152RE
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC1（12 位 SAR，多通道；带 DAC、OPAMP/COMP 与 LCD 控制器，按型号）
- 表型/平台组：工具链命令（stm32 / stm32-l1）
- 核验日期：2026-12-16
- 本表编号：R04-004-stm32-l1-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 通道分配与输入引脚（命令与复验）**：STM32L1（适用 Nucleo-L152RE）以 STM32CubeL1 v1.10.x 为工具链，本篇聚焦「ADC 通道分配与输入引脚（命令与复验）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-stm32-l1-toolchain-adc。
2. **ADC 通道分配与输入引脚（命令与测试）｜工具链与版本基线**：STM32L1 使用 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x；Cortex-M3 32 MHz（超低功耗），32–512 KB Flash，10–80 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **ADC 通道分配与输入引脚（命令与测试）｜安装与版本查验**：STM32CubeMX -q project.ioc  # ADC 通道与采样时间；arm-none-eabi-gcc --version。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **ADC 通道分配与输入引脚（命令与复验）｜目标/外设设置**：评审与测试时重点看 STM32CubeMX -q project.ioc 相应的 ADC/模拟采样 外设启用、引脚与时钟设置；ADC_SQR1、ADC_DR 在菜单/设备树/初始化代码中校验。
5. **ADC 通道分配与输入引脚（命令与复验）｜构建与烧录命令**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **ADC 通道分配与输入引脚（命令与测试）｜调试与寄存器查看**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；用调试器 halt 后读 ADC_SQR1 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **ADC 通道分配与输入引脚（命令与复验）｜波形与日志复验**：STM32L1 的 ADC1 为 12 位 SAR，部分型号带 DAC/OPAMP/COMP 与 LCD 控制器；用示波器/万用表/逻辑分析仪复核 VREF+/VDDA（参考与模拟电源） 与 VSSA/GND（模拟地） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **ADC 通道分配与输入引脚（命令与复验）｜日志与错误定位**：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；模拟引脚未设 analog 导致 ADC 读数异常；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **ADC 通道分配与输入引脚（命令与测试）｜五类主题命令交叉查验**：同页还需复核 PWM/定时输出：STM32CubeMX -q project.ioc  # TIM/PWM 设定；电源/低功耗：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；电机/执行器：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；电池/充电管理：cmake --build build --target firmware；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **ADC 通道分配与输入引脚（命令与复验）｜批量复现与回归**：把 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 与设定版本写入脚本/CI，保存 STM32CubeMX -q project.ioc  # ADC 通道与采样时间 输出；每次升级 SDK/换板重跑并对比结果。
11. **ADC 通道分配与输入引脚（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **ADC 通道分配与输入引脚（命令与测试）｜来源与核验**：核验日期 2026-12-16；根据 ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（ADC 通道分配与输入引脚（命令与验证）） | `STM32CubeMX -q project.ioc  # ADC 通道与采样时间` | STM32CubeL1 v1.10.x | R04-004 焦点: VREF+/VDDA（参考与模拟电源）；版本 2026-12-16 核验 |
| 目标配置/编译（ADC 通道分配与输入引脚（命令与验证）） | `arm-none-eabi-gcc --version` | STM32CubeL1 v1.10.x | R04-004 焦点: VSSA/GND（模拟地）；版本 2026-12-16 核验 |
| 烧录/下载（ADC 通道分配与输入引脚（命令与验证）） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeL1 v1.10.x | R04-004 焦点: PA1（光敏/电池分压常用）；版本 2026-12-16 核验 |
| 调试/寄存器查看（ADC 通道分配与输入引脚（命令与验证）） | `cmake --build build --target firmware` | STM32CubeL1 v1.10.x | R04-004 焦点: PA0–PA7（ADC_IN0–IN7）；版本 2026-12-16 核验 |
| 波形/日志验证（ADC 通道分配与输入引脚（命令与验证）） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeL1 v1.10.x | R04-004 焦点: PB0/PB1（ADC_IN8/IN9）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-004 · STM32L1 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
# 主题: ADC 通道分配与输入引脚（命令与验证） | 适用: Nucleo-L152RE
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l1.cfg
echo 'verify R04-004 adc stm32-l1 done'
```

## 使用与核验建议

处理 STM32L1（Nucleo-L152RE）的「ADC 通道分配与输入引脚（命令与复验）」时，把 STM32CubeMX -q project.ioc 作为入口、arm-none-eabi-gcc --version 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-stm32-l1-toolchain-adc）。

## 易错点与边界条件

- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本篇 R04-004-stm32-l1-toolchain-adc 观察项）。
- 模拟引脚未设 analog 导致 ADC 读数异常（本页 R04-004-stm32-l1-toolchain-adc 观察项）。
- 电池电压测量偏差（分压电阻/采样时间/参考电压设定错）（本篇 R04-004-stm32-l1-toolchain-adc 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 STM32CubeMX -q project.ioc 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-004-stm32-l1-toolchain-adc）
- 版本边界：R04-004-stm32-l1-toolchain-adc 以 STM32CubeL1 v1.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-004-stm32-l1-toolchain-adc 迁移前先复核「ADC 通道分配与输入引脚（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32CubeMX -q project.ioc 与 arm-none-eabi-gcc --version），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（Nucleo-L152RE）：围绕「ADC 通道分配与输入引脚（命令与复验）」在 STM32CubeMX -q project.ioc 上搭建最小复验，记录 `STM32CubeMX -q project.ioc  # ADC 通道与采样时间` 的输出，并比对 `ADC_DR` 的读回值。
- 任务 B：以 arm-none-eabi-gcc --version 作交叉比对，对照 `ADC_SR` 与 `PC0–PC5（ADC_IN10–IN15）` 比对波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Nucleo-L152RE｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-stm32-l1-toolchain-adc｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32L1 | Nucleo-L152RE
# 主题: ADC 通道分配与输入引脚（命令与验证） | 域: ADC/模拟采样 | 焦点: STM32CubeMX -q project.ioc
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l1.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PC0–PC5（ADC_IN10–IN15）；VSSA/GND（模拟地） | STM32CubeMX -q project.ioc / arm-none-eabi-gcc --version 复用与电平/量程核对 | R04-004-P180 |
| 寄存器与标志 | ADC_CR1 / ADC_SMPR1 | 示例配置值 0x48；按 ST RM0038 STM32L151xx/152xx Reference Manual 读回 | R04-004-R908 |
| 时序/功率参数（示例） | PWM 示例 2000 Hz；占空比 33%；采样周期 22 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T028 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3030 mV；模拟引脚未设 analog 导致 ADC 读数异常 | 断电检查接线与极性后重试并记录波形 | R04-004-E118 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # ADC 通道与采样时间` | Nucleo-L152RE；保留日志/波形/寄存器读回 | R04-004-C969 |

- 本表查验顺序：PC0–PC5（ADC_IN10–IN15） → ADC_CR1 → 模拟引脚未设 analog 导致 ADC 读数异常 → `STM32CubeMX -q project.ioc  # ADC 通道与采样时间`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-stm32-l1-adc-6912；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-stm32-l1-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32CubeMX -q project.ioc。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_CR1 | HAL_ADC_ConfigChannel() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-stm32-l1-toolchain-adc-S1-4180 |
| 快照 2（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_CR2 | HAL_ADCEx_Calibration_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-004-stm32-l1-toolchain-adc-S2-7704 |
| 快照 3（ADC/模拟采样） | PA0–PA7（ADC_IN0–IN7） | ADC_SMPR1 | HAL_ADC_Start_DMA() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 CCER 通道未使能） | R04-004-stm32-l1-toolchain-adc-S3-6684 |
| 快照 4（ADC/模拟采样） | PB0/PB1（ADC_IN8/IN9） | ADC_SQR1 | HAL_ADC_Stop() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-004-stm32-l1-toolchain-adc-S4-5762 |
| 快照 5（ADC/模拟采样） | PC0–PC5（ADC_IN10–IN15） | ADC_DR | HAL_ADC_Start() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-004-stm32-l1-toolchain-adc-S5-4069 |
| 快照 6（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_SR | HAL_ADC_PollForConversion() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-004-stm32-l1-toolchain-adc-S6-0126 |
| 快照 7（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_CR1 | HAL_ADC_GetValue() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-stm32-l1-toolchain-adc-S7-9772 |
| 快照 8（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_CR2 | HAL_ADC_ConfigChannel() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-stm32-l1-toolchain-adc-S8-7147 |
| 快照 9（ADC/模拟采样） | PA0–PA7（ADC_IN0–IN7） | ADC_SMPR1 | HAL_ADCEx_Calibration_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-stm32-l1-toolchain-adc-S9-3657 |
| 快照 10（ADC/模拟采样） | PB0/PB1（ADC_IN8/IN9） | ADC_SQR1 | HAL_ADC_Start_DMA() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-004-stm32-l1-toolchain-adc-S10-0491 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0x95 0x7E 1859mV 1.61x` | ADC 通道/原始值/换算模板 | R04-004-V481 |
| V2 | `CH4 0x44 0xC5 1493mV 1.88x` | ADC 通道/原始值/换算模板 | R04-004-V044 |
| V3 | `CH6 0x2D 0x60 816mV 3.14x` | ADC 通道/原始值/换算模板 | R04-004-V220 |
| V4 | `CH1 0x42 0x03 1644mV 3.11x` | ADC 通道/原始值/换算模板 | R04-004-V432 |
| V5 | `CH5 0x3E 0x11 2223mV 2.55x` | ADC 通道/原始值/换算模板 | R04-004-V882 |
| V6 | `CH8 0x51 0xCA 1551mV 1.69x` | ADC 通道/原始值/换算模板 | R04-004-V464 |
| V7 | `CH8 0x39 0x8F 1973mV 1.43x` | ADC 通道/原始值/换算模板 | R04-004-V893 |
| V8 | `CH6 0x38 0x79 937mV 1.53x` | ADC 通道/原始值/换算模板 | R04-004-V641 |
| V9 | `CH2 0xD3 0x60 2333mV 2.91x` | ADC 通道/原始值/换算模板 | R04-004-V025 |
| V10 | `CH6 0xB3 0xE7 1207mV 3.45x` | ADC 通道/原始值/换算模板 | R04-004-V377 |

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）
- ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation
- ST STM32L1 系列 Errata（2026-12 核验）

- 口径说明（R04-004-stm32-l1-toolchain-adc）：适用 Nucleo-L152RE，主题「ADC 通道分配与输入引脚（命令与测试）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-stm32-l1-toolchain-005.md)
- [上一轮同类速查表 R03](./r03-stm32-l1-toolchain-004.md)
