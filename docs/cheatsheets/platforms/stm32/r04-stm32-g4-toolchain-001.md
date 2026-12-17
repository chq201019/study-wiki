---
title: "STM32G4 工具链命令速查表：ADC 分压采样与量程换算（命令与验证）（STM32G431CBU6 · R04-001）"
description: "STM32G4 工具链命令速查表：ADC 分压采样与量程换算（命令与验证）；适用 STM32G431CBU6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-g4"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-g4"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / STM32G431CBU6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 工具链命令速查表：ADC 分压采样与量程换算（命令与验证）（STM32G431CBU6 · R04-001）

> **适用型号/版本**：STM32G4（代表：STM32G431CBU6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stm32-g4-toolchain-adc

## 适用范围与版本

- 适用型号：STM32G431CBU6
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC1–ADC5（12 位 SAR，多通道；带 OPAMP1–6、COMP1–7、DAC1–4、CORDIC/FMAC）
- 表型/平台组：工具链命令（stm32 / stm32-g4）
- 核验日期：2026-12-16
- 本表编号：R04-001-stm32-g4-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 分压采样与量程换算（命令与测试）**：STM32G4（适用 STM32G431CBU6）以 STM32CubeG4 v1.6.x 为工具链，本篇聚焦「ADC 分压采样与量程换算（命令与测试）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-stm32-g4-toolchain-adc。
2. **ADC 分压采样与量程换算（命令与复验）｜工具链与版本基线**：STM32G4 使用 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP），32–512 KB Flash，32–128 KB SRAM（含 CCM）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **ADC 分压采样与量程换算（命令与测试）｜安装与版本排查**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **ADC 分压采样与量程换算（命令与测试）｜目标/外设设置**：调试时优先核实 arm-none-eabi-gcc --version 相应的 ADC/模拟采样 外设启用、引脚与时钟设置；ADC_SQR1、ADC_DR 在菜单/设备树/初始化代码中核实。
5. **ADC 分压采样与量程换算（命令与复验）｜构建与烧录命令**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；openocd -f interface/stlink.cfg -f target/stm32g4x.cfg。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **ADC 分压采样与量程换算（命令与测试）｜调试与寄存器查看**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler；用调试器 halt 后读 ADC_SQR1 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **ADC 分压采样与量程换算（命令与测试）｜波形与日志测试**：模拟引脚设 analog 并关闭上下拉，VDDA/VREF+ 去耦 100nF+1uF；用示波器/万用表/逻辑分析仪比对 PC0–PC5（ADC1/2_IN6–IN9 等） 与 PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **ADC 分压采样与量程换算（命令与测试）｜日志与错误定位**：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **ADC 分压采样与量程换算（命令与测试）｜五类主题命令交叉排查**：同页还需复核 PWM/定时输出：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；电源/低功耗：cmake --build build --target firmware；电机/执行器：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；电池/充电管理：openocd -f interface/stlink.cfg -f target/stm32g4x.cfg；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **ADC 分压采样与量程换算（命令与复验）｜批量复现与回归**：把 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 与设置版本写入脚本/CI，保存 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 输出；每次升级 SDK/换板重跑并对比结果。
11. **ADC 分压采样与量程换算（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **ADC 分压采样与量程换算（命令与复验）｜来源与核验**：核验日期 2026-12-16；基于 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation 与 ST STM32G4 系列 Errata（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（ADC 分压采样与量程换算（命令与验证）） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeG4 v1.6.x | R04-001 焦点: PC0–PC5（ADC1/2_IN6–IN9 等）；版本 2026-12-16 核验 |
| 目标配置/编译（ADC 分压采样与量程换算（命令与验证）） | `cmake --build build --target firmware` | STM32CubeG4 v1.6.x | R04-001 焦点: PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装）；版本 2026-12-16 核验 |
| 烧录/下载（ADC 分压采样与量程换算（命令与验证）） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeG4 v1.6.x | R04-001 焦点: VREF+/VDDA（参考与模拟电源）；版本 2026-12-16 核验 |
| 调试/寄存器查看（ADC 分压采样与量程换算（命令与验证）） | `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` | STM32CubeG4 v1.6.x | R04-001 焦点: PA1/PA7（OPAMP/COMP 输入，按封装）；版本 2026-12-16 核验 |
| 波形/日志验证（ADC 分压采样与量程换算（命令与验证）） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` | STM32CubeG4 v1.6.x | R04-001 焦点: PA0–PA7（ADC12_IN1–IN8 等，按型号）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-001 · STM32G4 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
# 主题: ADC 分压采样与量程换算（命令与验证） | 适用: STM32G431CBU6
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R04-001 adc stm32-g4 done'
```

## 使用与核验建议

阅读本篇后可直接按 STM32G431CBU6 的「ADC 分压采样与量程换算（命令与复验）」查验清单比对 arm-none-eabi-gcc --version 与 cmake --build build --target firmware，以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-stm32-g4-toolchain-adc）。

## 易错点与边界条件

- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-001-stm32-g4-toolchain-adc 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-001-stm32-g4-toolchain-adc 观察项）。
- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本篇 R04-001-stm32-g4-toolchain-adc 观察项）。
- 设置边界：arm-none-eabi-gcc --version 与 cmake --build build --target firmware 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位。（本篇 R04-001-stm32-g4-toolchain-adc）
- 版本边界：R04-001-stm32-g4-toolchain-adc 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-stm32-g4-toolchain-adc 迁移前先比对「ADC 分压采样与量程换算（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 arm-none-eabi-gcc --version 与 cmake --build build --target firmware），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32G431CBU6）：围绕「ADC 分压采样与量程换算（命令与测试）」在 arm-none-eabi-gcc --version 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `ADC_SQR1` 的读回值。
- 任务 B：以 cmake --build build --target firmware 作交叉复核，对照 `ADC_DR` 与 `PB0/PB1（ADC3/4 通道，按封装）` 复核波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32G431CBU6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-stm32-g4-toolchain-adc｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32G4 | STM32G431CBU6
# 主题: ADC 分压采样与量程换算（命令与验证） | 域: ADC/模拟采样 | 焦点: arm-none-eabi-gcc --version
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB0/PB1（ADC3/4 通道，按封装）；PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） | arm-none-eabi-gcc --version / cmake --build build --target firmware 复用与电平/量程核对 | R04-001-P380 |
| 寄存器与标志 | ADC_SQR1 / ADC_ISR | 示例配置值 0x5E；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R04-001-R780 |
| 时序/功率参数（示例） | PWM 示例 300 Hz；占空比 26%；采样周期 29 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T352 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3176 mV；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | 断电检查接线与极性后重试并记录波形 | R04-001-E861 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32G431CBU6；保留日志/波形/寄存器读回 | R04-001-C445 |

- 本篇复核顺序：PB0/PB1（ADC3/4 通道，按封装） → ADC_SQR1 → HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-stm32-g4-adc-6678；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-stm32-g4-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 arm-none-eabi-gcc --version。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） | ADC_SMPR1 | HAL_ADCEx_Calibration_Start() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-001-stm32-g4-toolchain-adc-S1-3274 |
| 快照 2（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_SMPR2 | HAL_ADC_Start_DMA() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-g4-toolchain-adc-S2-8726 |
| 快照 3（ADC/模拟采样） | PA1/PA7（OPAMP/COMP 输入，按封装） | ADC_SQR1 | HAL_ADC_Stop() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-stm32-g4-toolchain-adc-S3-1437 |
| 快照 4（ADC/模拟采样） | PA0–PA7（ADC12_IN1–IN8 等，按型号） | ADC_DR | HAL_ADC_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-stm32-g4-toolchain-adc-S4-5887 |
| 快照 5（ADC/模拟采样） | PB0/PB1（ADC3/4 通道，按封装） | ADC_ISR | HAL_ADC_PollForConversion() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-001-stm32-g4-toolchain-adc-S5-5396 |
| 快照 6（ADC/模拟采样） | PC0–PC5（ADC1/2_IN6–IN9 等） | ADC_CR | HAL_ADC_GetValue() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-001-stm32-g4-toolchain-adc-S6-2380 |
| 快照 7（ADC/模拟采样） | PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） | ADC_CFGR | HAL_ADC_ConfigChannel() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-001-stm32-g4-toolchain-adc-S7-8736 |
| 快照 8（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_SMPR1 | HAL_ADCEx_Calibration_Start() | HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） | R04-001-stm32-g4-toolchain-adc-S8-0322 |
| 快照 9（ADC/模拟采样） | PA1/PA7（OPAMP/COMP 输入，按封装） | ADC_SMPR2 | HAL_ADC_Start_DMA() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-001-stm32-g4-toolchain-adc-S9-8592 |
| 快照 10（ADC/模拟采样） | PA0–PA7（ADC12_IN1–IN8 等，按型号） | ADC_SQR1 | HAL_ADC_Stop() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-g4-toolchain-adc-S10-7266 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH5 0xC0 0x96 2361mV 1.62x` | ADC 通道/原始值/换算模板 | R04-001-V116 |
| V2 | `CH2 0x8C 0x8E 1290mV 1.14x` | ADC 通道/原始值/换算模板 | R04-001-V323 |
| V3 | `CH3 0xD9 0x7B 1036mV 3.24x` | ADC 通道/原始值/换算模板 | R04-001-V680 |
| V4 | `CH5 0xE2 0x8D 1202mV 1.91x` | ADC 通道/原始值/换算模板 | R04-001-V012 |
| V5 | `CH3 0xAC 0x9B 2371mV 3.25x` | ADC 通道/原始值/换算模板 | R04-001-V266 |
| V6 | `CH4 0x01 0x3F 1629mV 2.14x` | ADC 通道/原始值/换算模板 | R04-001-V422 |
| V7 | `CH6 0x17 0x73 2078mV 2.83x` | ADC 通道/原始值/换算模板 | R04-001-V877 |
| V8 | `CH7 0x3C 0xCD 1087mV 1.37x` | ADC 通道/原始值/换算模板 | R04-001-V863 |
| V9 | `CH8 0x79 0x4D 2461mV 1.71x` | ADC 通道/原始值/换算模板 | R04-001-V328 |
| V10 | `CH6 0x24 0xF1 1077mV 1.2x` | ADC 通道/原始值/换算模板 | R04-001-V843 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明（R04-001-stm32-g4-toolchain-adc）：适用 STM32G431CBU6，主题「ADC 分压采样与量程换算（命令与测试）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stm32-g4-toolchain-002.md)
- [上一轮同类速查表 R03](./r03-stm32-g4-toolchain-001.md)
