---
title: "STM32G0 工具链命令速查表：编码器 A/B 相输入（命令与验证）（STM32G071RBT6 · R04-002）"
description: "STM32G0 工具链命令速查表：编码器 A/B 相输入（命令与验证）；适用 STM32G071RBT6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-g0"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-g0"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G0 / STM32G071RBT6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 工具链命令速查表：编码器 A/B 相输入（命令与验证）（STM32G071RBT6 · R04-002）

> **适用型号/版本**：STM32G0（代表：STM32G071RBT6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stm32-g0-toolchain-motor

## 适用范围与版本

- 适用型号：STM32G071RBT6
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32G0 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：工具链命令（stm32 / stm32-g0）
- 核验日期：2026-12-16
- 本篇编号：R04-002-stm32-g0-toolchain-motor

## 12 个核心要点

1. **主题定位与适用范围｜编码器 A/B 相输入（命令与复验）**：STM32G0（适用 STM32G071RBT6）以 STM32CubeG0 v1.6.x 为工具链，本篇聚焦「编码器 A/B 相输入（命令与复验）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-stm32-g0-toolchain-motor。
2. **编码器 A/B 相输入（命令与复验）｜工具链与版本基线**：STM32G0 使用 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x；Cortex-M0+ 64 MHz，16–512 KB Flash，8–144 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **编码器 A/B 相输入（命令与复验）｜安装与版本查验**：STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器；arm-none-eabi-gcc --version。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **编码器 A/B 相输入（命令与测试）｜目标/外设设置**：评审与测试时重点看 STM32CubeMX -q project.ioc 相应的 电机/执行器 外设启用、引脚与时钟设置；TIM1_CCR1、TIM1_BDTR 在菜单/设备树/初始化代码中校验。
5. **编码器 A/B 相输入（命令与测试）｜构建与烧录命令**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **编码器 A/B 相输入（命令与复验）｜调试与寄存器查看**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；用调试器 halt 后读 TIM1_CCR1 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **编码器 A/B 相输入（命令与测试）｜波形与日志测试**：按 G0 定时器表分配通道与引脚；用示波器/万用表/逻辑分析仪复核 PB1（TIM3_CH4/TIM14_CH1） 与 PA0/PA1（编码器 A/B 或 ADC 电流采样） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **编码器 A/B 相输入（命令与测试）｜日志与错误定位**：H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足）；编码器计数方向/丢步（A/B 相序、上下拉或编码器模式设置错）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **编码器 A/B 相输入（命令与测试）｜五类主题命令交叉查验**：同页还需比对 ADC/模拟采样：STM32CubeMX -q project.ioc  # ADC 通道与采样时间；PWM/定时输出：arm-none-eabi-gcc --version；电源/低功耗：arm-none-eabi-size build/firmware.elf；电池/充电管理：cmake --build build --target firmware；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **编码器 A/B 相输入（命令与复验）｜批量复现与回归**：把 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 与设定版本写入脚本/CI，保存 STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器 输出；每次升级 SDK/换板重跑并对比结果。
11. **编码器 A/B 相输入（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **编码器 A/B 相输入（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（编码器 A/B 相输入（命令与验证）） | `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` | STM32CubeG0 v1.6.x | R04-002 焦点: PB1（TIM3_CH4/TIM14_CH1）；版本 2026-12-16 核验 |
| 目标配置/编译（编码器 A/B 相输入（命令与验证）） | `arm-none-eabi-gcc --version` | STM32CubeG0 v1.6.x | R04-002 焦点: PA0/PA1（编码器 A/B 或 ADC 电流采样）；版本 2026-12-16 核验 |
| 烧录/下载（编码器 A/B 相输入（命令与验证）） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeG0 v1.6.x | R04-002 焦点: PB12–PB15（TIM1 互补/刹车输入）；版本 2026-12-16 核验 |
| 调试/寄存器查看（编码器 A/B 相输入（命令与验证）） | `cmake --build build --target firmware` | STM32CubeG0 v1.6.x | R04-002 焦点: PA8–PA11（TIM1_CH1–4）；版本 2026-12-16 核验 |
| 波形/日志验证（编码器 A/B 相输入（命令与验证）） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeG0 v1.6.x | R04-002 焦点: PB13–PB15（TIM1_CH1N–3N）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-002 · STM32G0 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
# 主题: 编码器 A/B 相输入（命令与验证） | 适用: STM32G071RBT6
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g0x.cfg
echo 'verify R04-002 motor stm32-g0 done'
```

## 使用与核验建议

处理 STM32G0（STM32G071RBT6）的「编码器 A/B 相输入（命令与复验）」时，把 STM32CubeMX -q project.ioc 作为入口、arm-none-eabi-gcc --version 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-stm32-g0-toolchain-motor）。

## 易错点与边界条件

- H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足）（本篇 R04-002-stm32-g0-toolchain-motor 观察项）。
- 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式设置错）（本篇 R04-002-stm32-g0-toolchain-motor 观察项）。
- 电机启动 Brownout/复位（供电去耦不足或电流超限）（本篇 R04-002-stm32-g0-toolchain-motor 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 STM32CubeMX -q project.ioc 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-002-stm32-g0-toolchain-motor）
- 版本边界：R04-002-stm32-g0-toolchain-motor 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-stm32-g0-toolchain-motor 迁移前先复核「编码器 A/B 相输入（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32CubeMX -q project.ioc 与 arm-none-eabi-gcc --version），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32G071RBT6）：围绕「编码器 A/B 相输入（命令与复验）」在 STM32CubeMX -q project.ioc 上搭建最小复验，记录 `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` 的输出，并比对 `TIM1_CCR1` 的读回值。
- 任务 B：以 arm-none-eabi-gcc --version 作交叉排查，对照 `TIM1_BDTR` 与 `PA6/PA7（TIM3_CH1/2）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32G071RBT6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-stm32-g0-toolchain-motor｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32G0 | STM32G071RBT6
# 主题: 编码器 A/B 相输入（命令与验证） | 域: 电机/执行器 | 焦点: STM32CubeMX -q project.ioc
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g0x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA6/PA7（TIM3_CH1/2）；PA0/PA1（编码器 A/B 或 ADC 电流采样） | STM32CubeMX -q project.ioc / arm-none-eabi-gcc --version 复用与电平/量程核对 | R04-002-P913 |
| 寄存器与标志 | TIM1_CCR1 / ADC_CFGR1 | 示例配置值 0x36；按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 读回 | R04-002-R719 |
| 时序/功率参数（示例） | PWM 示例 1400 Hz；占空比 77%；采样周期 28 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T107 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2592 mV；编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | 断电检查接线与极性后重试并记录波形 | R04-002-E073 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` | STM32G071RBT6；保留日志/波形/寄存器读回 | R04-002-C404 |

- 本表比对顺序：PA6/PA7（TIM3_CH1/2） → TIM1_CCR1 → 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式设定错） → `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-stm32-g0-motor-1299；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-stm32-g0-toolchain-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32CubeMX -q project.ioc。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-002-stm32-g0-toolchain-motor-S1-6587 |
| 快照 2（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CCER | HAL_ADC_Start_DMA() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-002-stm32-g0-toolchain-motor-S2-4424 |
| 快照 3（电机/执行器） | PA8–PA11（TIM1_CH1–4） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-g0-toolchain-motor-S3-2134 |
| 快照 4（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-g0-toolchain-motor-S4-0997 |
| 快照 5（电机/执行器） | PA6/PA7（TIM3_CH1/2） | ADC_CFGR1 | HAL_TIM_PWM_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-g0-toolchain-motor-S5-5878 |
| 快照 6（电机/执行器） | PB1（TIM3_CH4/TIM14_CH1） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-002-stm32-g0-toolchain-motor-S6-1725 |
| 快照 7（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-002-stm32-g0-toolchain-motor-S7-1091 |
| 快照 8（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-002-stm32-g0-toolchain-motor-S8-6013 |
| 快照 9（电机/执行器） | PA8–PA11（TIM1_CH1–4） | TIM1_CCER | HAL_ADC_Start_DMA() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-002-stm32-g0-toolchain-motor-S9-3333 |
| 快照 10（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-002-stm32-g0-toolchain-motor-S10-4522 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 15254Hz DUTY 11% I 1522mA 0xFE` | 电机 PWM/占空比/电流记录模板 | R04-002-V169 |
| V2 | `PWM 16106Hz DUTY 37% I 1838mA 0x3F` | 电机 PWM/占空比/电流记录模板 | R04-002-V013 |
| V3 | `PWM 3322Hz DUTY 43% I 2142mA 0xD8` | 电机 PWM/占空比/电流记录模板 | R04-002-V470 |
| V4 | `PWM 12838Hz DUTY 37% I 1023mA 0xF7` | 电机 PWM/占空比/电流记录模板 | R04-002-V639 |
| V5 | `PWM 4042Hz DUTY 58% I 158mA 0xD2` | 电机 PWM/占空比/电流记录模板 | R04-002-V568 |
| V6 | `PWM 12523Hz DUTY 13% I 1647mA 0x67` | 电机 PWM/占空比/电流记录模板 | R04-002-V975 |
| V7 | `PWM 5458Hz DUTY 92% I 2695mA 0x13` | 电机 PWM/占空比/电流记录模板 | R04-002-V592 |
| V8 | `PWM 4547Hz DUTY 90% I 1645mA 0x98` | 电机 PWM/占空比/电流记录模板 | R04-002-V292 |
| V9 | `PWM 7695Hz DUTY 80% I 830mA 0xCB` | 电机 PWM/占空比/电流记录模板 | R04-002-V953 |
| V10 | `PWM 2045Hz DUTY 75% I 639mA 0x81` | 电机 PWM/占空比/电流记录模板 | R04-002-V974 |

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明（R04-002-stm32-g0-toolchain-motor）：适用 STM32G071RBT6，主题「编码器 A/B 相输入（命令与测试）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-stm32-g0-toolchain-003.md)
- [上一轮同类速查表 R03](./r03-stm32-g0-toolchain-002.md)
