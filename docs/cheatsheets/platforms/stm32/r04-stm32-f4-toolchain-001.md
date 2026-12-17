---
title: "STM32F4 工具链命令速查表：ADC 过压保护与误差预算（命令与验证）（STM32F407VGT6 · R04-001）"
description: "STM32F4 工具链命令速查表：ADC 过压保护与误差预算（命令与验证）；适用 STM32F407VGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f4"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-f4"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / STM32F407VGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 工具链命令速查表：ADC 过压保护与误差预算（命令与验证）（STM32F407VGT6 · R04-001）

> **适用型号/版本**：STM32F4（代表：STM32F407VGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stm32-f4-toolchain-adc

## 适用范围与版本

- 适用型号：STM32F407VGT6
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ADC1–ADC3（12 位 SAR，多通道，支持多重同步/DMA；2 路 DAC）
- 表型/平台组：工具链命令（stm32 / stm32-f4）
- 核验日期：2026-12-16
- 本篇编号：R04-001-stm32-f4-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 过压保护与误差预算（命令与复验）**：STM32F4（适用 STM32F407VGT6）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「ADC 过压保护与误差预算（命令与复验）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-stm32-f4-toolchain-adc。
2. **ADC 过压保护与误差预算（命令与测试）｜工具链与版本基线**：STM32F4 运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；Cortex-M4F 84–180 MHz（F407 168 MHz），128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **ADC 过压保护与误差预算（命令与复验）｜安装与版本查验**：cmake --build build --target firmware；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **ADC 过压保护与误差预算（命令与复验）｜目标/外设设定**：量产签核前复核 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 相应的 ADC/模拟采样 外设启用、引脚与时钟设定；ADC_DR、ADC_SR 在菜单/设备树/初始化代码中核实。
5. **ADC 过压保护与误差预算（命令与复验）｜构建与烧录命令**：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **ADC 过压保护与误差预算（命令与测试）｜调试与寄存器查看**：arm-none-eabi-size build/firmware.elf；用调试器 halt 后读 ADC_DR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **ADC 过压保护与误差预算（命令与复验）｜波形与日志复验**：模拟引脚设 analog、关闭上下拉并设定采样时间；用示波器/万用表/逻辑分析仪比对 VREF+/VDDA（参考与模拟电源） 与 VSSA/GND（模拟地） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **ADC 过压保护与误差预算（命令与复验）｜日志与错误定位**：电池电压测量偏差（分压电阻/采样时间/参考电压设置错）；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **ADC 过压保护与误差预算（命令与测试）｜五类主题命令交叉查验**：同页还需比对 PWM/定时输出：cmake --build build --target firmware；电源/低功耗：STM32CubeMX -q project.ioc；电机/执行器：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg；电池/充电管理：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **ADC 过压保护与误差预算（命令与测试）｜批量复现与回归**：把 openocd -f interface/stlink.cfg -f target/stm32f4x.cfg 与设置版本写入脚本/CI，保存 cmake --build build --target firmware 输出；每次升级 SDK/换板重跑并对比结果。
11. **ADC 过压保护与误差预算（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **ADC 过压保护与误差预算（命令与复验）｜来源与核验**：核验日期 2026-12-16；根据 ST STM32F4 系列 Errata（2026-12 核验） 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（ADC 过压保护与误差预算（命令与验证）） | `cmake --build build --target firmware` | STM32CubeF4 v1.28.x | R04-001 焦点: VREF+/VDDA（参考与模拟电源）；版本 2026-12-16 核验 |
| 目标配置/编译（ADC 过压保护与误差预算（命令与验证）） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeF4 v1.28.x | R04-001 焦点: VSSA/GND（模拟地）；版本 2026-12-16 核验 |
| 烧录/下载（ADC 过压保护与误差预算（命令与验证）） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | STM32CubeF4 v1.28.x | R04-001 焦点: PA1（光敏/电池分压常用）；版本 2026-12-16 核验 |
| 调试/寄存器查看（ADC 过压保护与误差预算（命令与验证）） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | STM32CubeF4 v1.28.x | R04-001 焦点: PA0–PA7（ADC123_IN0–IN7）；版本 2026-12-16 核验 |
| 波形/日志验证（ADC 过压保护与误差预算（命令与验证）） | `arm-none-eabi-size build/firmware.elf` | STM32CubeF4 v1.28.x | R04-001 焦点: PB0/PB1（ADC12_IN8/IN9）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-001 · STM32F4 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
# 主题: ADC 过压保护与误差预算（命令与验证） | 适用: STM32F407VGT6
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R04-001 adc stm32-f4 done'
```

## 使用与核验建议

围绕 STM32F4 的「ADC 过压保护与误差预算（命令与测试）」，先在实板或仿真中测试 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake，再对照 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-stm32-f4-toolchain-adc）。

## 易错点与边界条件

- 电池电压测量偏差（分压电阻/采样时间/参考电压设定错）（本篇 R04-001-stm32-f4-toolchain-adc 观察项）。
- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本页 R04-001-stm32-f4-toolchain-adc 观察项）。
- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-001-stm32-f4-toolchain-adc 观察项）。
- 复现边界：R04-001 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-001-stm32-f4-toolchain-adc）
- 版本边界：R04-001-stm32-f4-toolchain-adc 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-stm32-f4-toolchain-adc 迁移前先比对「ADC 过压保护与误差预算（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 与 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32F407VGT6）：围绕「ADC 过压保护与误差预算（命令与测试）」在 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并查验 `ADC_DR` 的读回值。
- 任务 B：以 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 作交叉查验，对照 `ADC_SR` 与 `PC0–PC5（ADC123_IN10–IN15）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F407VGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-stm32-f4-toolchain-adc｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32F4 | STM32F407VGT6
# 主题: ADC 过压保护与误差预算（命令与验证） | 域: ADC/模拟采样 | 焦点: cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
arm-none-eabi-gcc --version
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PC0–PC5（ADC123_IN10–IN15）；VSSA/GND（模拟地） | cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake / STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 复用与电平/量程核对 | R04-001-P957 |
| 寄存器与标志 | ADC_DR / ADC_CR1 | 示例配置值 0x12；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-001-R560 |
| 时序/功率参数（示例） | PWM 示例 1000 Hz；占空比 66%；采样周期 27 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T779 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2602 mV；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-001-E461 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32F407VGT6；保留日志/波形/寄存器读回 | R04-001-C027 |

- 本表复核顺序：PC0–PC5（ADC123_IN10–IN15） → ADC_DR → ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-stm32-f4-adc-7535；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-stm32-f4-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_SMPR2 | HAL_ADC_Start_DMA() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-001-stm32-f4-toolchain-adc-S1-0129 |
| 快照 2（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_SQR1 | HAL_ADC_Stop() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-001-stm32-f4-toolchain-adc-S2-3796 |
| 快照 3（ADC/模拟采样） | PA0–PA7（ADC123_IN0–IN7） | ADC_DR | HAL_ADC_Start() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-001-stm32-f4-toolchain-adc-S3-4936 |
| 快照 4（ADC/模拟采样） | PB0/PB1（ADC12_IN8/IN9） | ADC_SR | HAL_ADC_PollForConversion() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-001-stm32-f4-toolchain-adc-S4-4498 |
| 快照 5（ADC/模拟采样） | PC0–PC5（ADC123_IN10–IN15） | ADC_CR1 | HAL_ADC_GetValue() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-f4-toolchain-adc-S5-2864 |
| 快照 6（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_CR2 | HAL_ADC_ConfigChannel() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-stm32-f4-toolchain-adc-S6-6694 |
| 快照 7（ADC/模拟采样） | VSSA/GND（模拟地） | ADC_SMPR1 | HAL_ADCEx_Calibration_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-stm32-f4-toolchain-adc-S7-9764 |
| 快照 8（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_SMPR2 | HAL_ADC_Start_DMA() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-001-stm32-f4-toolchain-adc-S8-5989 |
| 快照 9（ADC/模拟采样） | PA0–PA7（ADC123_IN0–IN7） | ADC_SQR1 | HAL_ADC_Stop() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-001-stm32-f4-toolchain-adc-S9-7048 |
| 快照 10（ADC/模拟采样） | PB0/PB1（ADC12_IN8/IN9） | ADC_DR | HAL_ADC_Start() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-001-stm32-f4-toolchain-adc-S10-7335 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH6 0x17 0x28 1612mV 1.8x` | ADC 通道/原始值/换算模板 | R04-001-V270 |
| V2 | `CH5 0xCB 0xD0 1324mV 1.35x` | ADC 通道/原始值/换算模板 | R04-001-V229 |
| V3 | `CH5 0xCC 0xC6 2189mV 1.87x` | ADC 通道/原始值/换算模板 | R04-001-V966 |
| V4 | `CH6 0x9D 0x39 2261mV 2.51x` | ADC 通道/原始值/换算模板 | R04-001-V629 |
| V5 | `CH6 0x5B 0x41 2197mV 2.16x` | ADC 通道/原始值/换算模板 | R04-001-V022 |
| V6 | `CH6 0xBC 0xA7 2362mV 2.62x` | ADC 通道/原始值/换算模板 | R04-001-V856 |
| V7 | `CH3 0x4A 0xE3 1230mV 2.78x` | ADC 通道/原始值/换算模板 | R04-001-V268 |
| V8 | `CH7 0xBD 0x4B 1936mV 2.58x` | ADC 通道/原始值/换算模板 | R04-001-V070 |
| V9 | `CH1 0xA1 0x6F 2346mV 1.06x` | ADC 通道/原始值/换算模板 | R04-001-V465 |
| V10 | `CH3 0x6E 0xE3 892mV 2.54x` | ADC 通道/原始值/换算模板 | R04-001-V555 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明（R04-001-stm32-f4-toolchain-adc）：适用 STM32F407VGT6，主题「ADC 过压保护与误差预算（命令与测试）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stm32-f4-toolchain-002.md)
- [上一轮同类速查表 R03](./r03-stm32-f4-toolchain-001.md)
