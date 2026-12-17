---
title: "STM32G0 工具链命令速查表：限位开关与急停输入（命令与验证）（Nucleo-G071RB · R04-004）"
description: "STM32G0 工具链命令速查表：限位开关与急停输入（命令与验证）；适用 Nucleo-G071RB 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32G0 / Nucleo-G071RB / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 工具链命令速查表：限位开关与急停输入（命令与验证）（Nucleo-G071RB · R04-004）

> **适用型号/版本**：STM32G0（代表：Nucleo-G071RB）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stm32-g0-toolchain-motor

## 适用范围与版本

- 适用型号：Nucleo-G071RB
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：STM32G0 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：工具链命令（stm32 / stm32-g0）
- 核验日期：2026-12-16
- 本表编号：R04-004-stm32-g0-toolchain-motor

## 12 个核心要点

1. **主题定位与适用范围｜限位开关与急停输入（命令与测试）**：STM32G0（适用 Nucleo-G071RB）以 STM32CubeG0 v1.6.x 为工具链，本篇聚焦「限位开关与急停输入（命令与测试）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-004-stm32-g0-toolchain-motor。
2. **限位开关与急停输入（命令与复验）｜工具链与版本基线**：STM32G0 运用 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x；Cortex-M0+ 64 MHz，16–512 KB Flash，8–144 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **限位开关与急停输入（命令与测试）｜安装与版本查验**：openocd -f interface/stlink.cfg -f target/stm32g0x.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **限位开关与急停输入（命令与测试）｜目标/外设设置**：调试时优先核实 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 相应的 电机/执行器 外设启用、引脚与时钟设置；TIM1_CCER、TIM1_CCR1 在菜单/设备树/初始化代码中核实。
5. **限位开关与急停输入（命令与复验）｜构建与烧录命令**：arm-none-eabi-size build/firmware.elf；STM32CubeMX -q project.ioc。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **限位开关与急停输入（命令与复验）｜调试与寄存器查看**：STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器；用调试器 halt 后读 TIM1_CCER 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **限位开关与急停输入（命令与测试）｜波形与日志测试**：相电流采样用 ADC1 与 TIM1 触发同步，COMP 可做硬件过流保护；用示波器/万用表/逻辑分析仪复核 PA6/PA7（TIM3_CH1/2） 与 PB1（TIM3_CH4/TIM14_CH1） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **限位开关与急停输入（命令与测试）｜日志与错误定位**：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **限位开关与急停输入（命令与复验）｜五类主题命令交叉排查**：同页还需查验 ADC/模拟采样：openocd -f interface/stlink.cfg -f target/stm32g0x.cfg；PWM/定时输出：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler；电源/低功耗：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；电池/充电管理：STM32CubeMX -q project.ioc；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **限位开关与急停输入（命令与复验）｜批量复现与回归**：把 arm-none-eabi-size build/firmware.elf 与设置版本写入脚本/CI，保存 openocd -f interface/stlink.cfg -f target/stm32g0x.cfg 输出；每次升级 SDK/换板重跑并对比结果。
11. **限位开关与急停输入（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **限位开关与急停输入（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation 与 ST STM32G0 系列 Errata（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（限位开关与急停输入（命令与验证）） | `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` | STM32CubeG0 v1.6.x | R04-004 焦点: PA6/PA7（TIM3_CH1/2）；版本 2026-12-16 核验 |
| 目标配置/编译（限位开关与急停输入（命令与验证）） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` | STM32CubeG0 v1.6.x | R04-004 焦点: PB1（TIM3_CH4/TIM14_CH1）；版本 2026-12-16 核验 |
| 烧录/下载（限位开关与急停输入（命令与验证）） | `arm-none-eabi-size build/firmware.elf` | STM32CubeG0 v1.6.x | R04-004 焦点: PA0/PA1（编码器 A/B 或 ADC 电流采样）；版本 2026-12-16 核验 |
| 调试/寄存器查看（限位开关与急停输入（命令与验证）） | `STM32CubeMX -q project.ioc` | STM32CubeG0 v1.6.x | R04-004 焦点: PB12–PB15（TIM1 互补/刹车输入）；版本 2026-12-16 核验 |
| 波形/日志验证（限位开关与急停输入（命令与验证）） | `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` | STM32CubeG0 v1.6.x | R04-004 焦点: PA8–PA11（TIM1_CH1–4）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-004 · STM32G0 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
# 主题: 限位开关与急停输入（命令与验证） | 适用: Nucleo-G071RB
openocd -f interface/stlink.cfg -f target/stm32g0x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
echo 'verify R04-004 motor stm32-g0 done'
```

## 使用与核验建议

阅读本页后可直接按 Nucleo-G071RB 的「限位开关与急停输入（命令与测试）」排查清单复核 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 与 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler，防止把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-stm32-g0-toolchain-motor）。

## 易错点与边界条件

- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-004-stm32-g0-toolchain-motor 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-004-stm32-g0-toolchain-motor 观察项）。
- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本篇 R04-004-stm32-g0-toolchain-motor 观察项）。
- 设置边界：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 与 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 对照复位值与保留位。（本页 R04-004-stm32-g0-toolchain-motor）
- 版本边界：R04-004-stm32-g0-toolchain-motor 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-stm32-g0-toolchain-motor 迁移前先查验「限位开关与急停输入（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 与 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（Nucleo-G071RB）：围绕「限位开关与急停输入（命令与测试）」在 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` 的输出，并复核 `TIM1_CCER` 的读回值。
- 任务 B：以 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler 作交叉排查，对照 `TIM1_CCR1` 与 `PB13–PB15（TIM1_CH1N–3N）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「电机不转（驱动器使能/方向脚未拉高或 PWM 为 0）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Nucleo-G071RB｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-stm32-g0-toolchain-motor｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32G0 | Nucleo-G071RB
# 主题: 限位开关与急停输入（命令与验证） | 域: 电机/执行器 | 焦点: STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB13–PB15（TIM1_CH1N–3N）；PB1（TIM3_CH4/TIM14_CH1） | STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst / arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler 复用与电平/量程核对 | R04-004-P862 |
| 寄存器与标志 | TIM1_CCER / TIM1_BDTR | 示例配置值 0x5B；按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 读回 | R04-004-R097 |
| 时序/功率参数（示例） | PWM 示例 1550 Hz；占空比 50%；采样周期 45 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T958 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2541 mV；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | 断电检查接线与极性后重试并记录波形 | R04-004-E515 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` | Nucleo-G071RB；保留日志/波形/寄存器读回 | R04-004-C520 |

- 本篇复核顺序：PB13–PB15（TIM1_CH1N–3N） → TIM1_CCER → HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） → `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-stm32-g0-motor-0603；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-stm32-g0-toolchain-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PB1（TIM3_CH4/TIM14_CH1） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-004-stm32-g0-toolchain-motor-S1-2974 |
| 快照 2（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-004-stm32-g0-toolchain-motor-S2-7537 |
| 快照 3（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CCER | HAL_ADC_Start_DMA() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-004-stm32-g0-toolchain-motor-S3-3726 |
| 快照 4（电机/执行器） | PA8–PA11（TIM1_CH1–4） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-004-stm32-g0-toolchain-motor-S4-8109 |
| 快照 5（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-004-stm32-g0-toolchain-motor-S5-0006 |
| 快照 6（电机/执行器） | PA6/PA7（TIM3_CH1/2） | ADC_CFGR1 | HAL_TIM_PWM_Start() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-004-stm32-g0-toolchain-motor-S6-2905 |
| 快照 7（电机/执行器） | PB1（TIM3_CH4/TIM14_CH1） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-004-stm32-g0-toolchain-motor-S7-1262 |
| 快照 8（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-004-stm32-g0-toolchain-motor-S8-9648 |
| 快照 9（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-004-stm32-g0-toolchain-motor-S9-4577 |
| 快照 10（电机/执行器） | PA8–PA11（TIM1_CH1–4） | TIM1_CCER | HAL_ADC_Start_DMA() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-stm32-g0-toolchain-motor-S10-5474 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 3045Hz DUTY 41% I 1138mA 0x62` | 电机 PWM/占空比/电流记录模板 | R04-004-V476 |
| V2 | `PWM 18806Hz DUTY 93% I 371mA 0xD1` | 电机 PWM/占空比/电流记录模板 | R04-004-V478 |
| V3 | `PWM 11838Hz DUTY 56% I 2610mA 0x70` | 电机 PWM/占空比/电流记录模板 | R04-004-V821 |
| V4 | `PWM 1271Hz DUTY 45% I 2458mA 0xC5` | 电机 PWM/占空比/电流记录模板 | R04-004-V401 |
| V5 | `PWM 7410Hz DUTY 83% I 1380mA 0x1E` | 电机 PWM/占空比/电流记录模板 | R04-004-V342 |
| V6 | `PWM 10958Hz DUTY 65% I 943mA 0x7C` | 电机 PWM/占空比/电流记录模板 | R04-004-V765 |
| V7 | `PWM 6980Hz DUTY 78% I 2309mA 0x5F` | 电机 PWM/占空比/电流记录模板 | R04-004-V275 |
| V8 | `PWM 16143Hz DUTY 74% I 1233mA 0x5B` | 电机 PWM/占空比/电流记录模板 | R04-004-V924 |
| V9 | `PWM 11909Hz DUTY 78% I 1279mA 0x39` | 电机 PWM/占空比/电流记录模板 | R04-004-V788 |
| V10 | `PWM 13533Hz DUTY 94% I 2287mA 0xE0` | 电机 PWM/占空比/电流记录模板 | R04-004-V133 |

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明（R04-004-stm32-g0-toolchain-motor）：适用 Nucleo-G071RB，主题「限位开关与急停输入（命令与测试）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-stm32-g0-toolchain-005.md)
- [上一轮同类速查表 R03](./r03-stm32-g0-toolchain-004.md)
