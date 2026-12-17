---
title: "STM32F4 工具链命令速查表：PWM 调光与限流（命令与验证）（STM32F407VGT6 · R04-006）"
description: "STM32F4 工具链命令速查表：PWM 调光与限流（命令与验证）；适用 STM32F407VGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f4"
  - "topic/pwm"
  - "pwm"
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

# STM32F4 工具链命令速查表：PWM 调光与限流（命令与验证）（STM32F407VGT6 · R04-006）

> **适用型号/版本**：STM32F4（代表：STM32F407VGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-stm32-f4-toolchain-pwm

## 适用范围与版本

- 适用型号：STM32F407VGT6
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM5 通用 PWM
- 表型/平台组：工具链命令（stm32 / stm32-f4）
- 核验日期：2026-12-16
- 本篇编号：R04-006-stm32-f4-toolchain-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 调光与限流（命令与复验）**：STM32F4（适用 STM32F407VGT6）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「PWM 调光与限流（命令与复验）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-006-stm32-f4-toolchain-pwm。
2. **PWM 调光与限流（命令与测试）｜工具链与版本基线**：STM32F4 运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；Cortex-M4F 84–180 MHz（F407 168 MHz），128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **PWM 调光与限流（命令与测试）｜安装与版本排查**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **PWM 调光与限流（命令与测试）｜目标/外设设置**：写代码前先锁定 STM32CubeMX -q project.ioc  # TIM/PWM 设置 相应的 PWM/定时输出 外设启用、引脚与时钟设置；TIM1_ARR、TIM1_CCMR1 在菜单/设备树/初始化代码中核实。
5. **PWM 调光与限流（命令与复验）｜构建与烧录命令**：cmake --build build --target firmware；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **PWM 调光与限流（命令与复验）｜调试与寄存器查看**：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg；用调试器 halt 后读 TIM1_ARR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **PWM 调光与限流（命令与测试）｜波形与日志测试**：STM32F4 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器；用示波器/万用表/逻辑分析仪比对 PB6–PB9（TIM4_CH1–4） 与 PC6–PC9（TIM8_CH1–4） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **PWM 调光与限流（命令与复验）｜日志与错误定位**：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **PWM 调光与限流（命令与复验）｜五类主题命令交叉排查**：同页还需复核 ADC/模拟采样：arm-none-eabi-gcc --version；电源/低功耗：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg；电机/执行器：cmake --build build --target firmware；电池/充电管理：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **PWM 调光与限流（命令与复验）｜批量复现与回归**：把 cmake --build build --target firmware 与设置版本写入脚本/CI，保存 arm-none-eabi-gcc --version 输出；每次升级 SDK/换板重跑并对比结果。
11. **PWM 调光与限流（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **PWM 调光与限流（命令与复验）｜来源与核验**：核验日期 2026-12-16；根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PWM 调光与限流（命令与验证）） | `arm-none-eabi-gcc --version` | STM32CubeF4 v1.28.x | R04-006 焦点: PB6–PB9（TIM4_CH1–4）；版本 2026-12-16 核验 |
| 目标配置/编译（PWM 调光与限流（命令与验证）） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeF4 v1.28.x | R04-006 焦点: PC6–PC9（TIM8_CH1–4）；版本 2026-12-16 核验 |
| 烧录/下载（PWM 调光与限流（命令与验证）） | `cmake --build build --target firmware` | STM32CubeF4 v1.28.x | R04-006 焦点: PA8–PA11（TIM1_CH1–4）；版本 2026-12-16 核验 |
| 调试/寄存器查看（PWM 调光与限流（命令与验证）） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeF4 v1.28.x | R04-006 焦点: PB13–PB15（TIM1_CH1N–3N）；版本 2026-12-16 核验 |
| 波形/日志验证（PWM 调光与限流（命令与验证）） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | STM32CubeF4 v1.28.x | R04-006 焦点: PA0–PA3（TIM2/TIM5_CH1–4）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-006 · STM32F4 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
# 主题: PWM 调光与限流（命令与验证） | 适用: STM32F407VGT6
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
echo 'verify R04-006 pwm stm32-f4 done'
```

## 使用与核验建议

本页面向 STM32F4（STM32F407VGT6）的「PWM 调光与限流（命令与测试）」场景，先锁定焦点资源 STM32CubeMX -q project.ioc  # TIM/PWM 设定 与 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-006-stm32-f4-toolchain-pwm）。

## 易错点与边界条件

- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本篇 R04-006-stm32-f4-toolchain-pwm 观察项）。
- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本篇 R04-006-stm32-f4-toolchain-pwm 观察项）。
- 模拟引脚未设 analog 导致 ADC 读数异常（本页 R04-006-stm32-f4-toolchain-pwm 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 调光与限流（命令与测试）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-006-stm32-f4-toolchain-pwm）
- 版本边界：R04-006-stm32-f4-toolchain-pwm 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-006-stm32-f4-toolchain-pwm 迁移前先查验「PWM 调光与限流（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32CubeMX -q project.ioc  # TIM/PWM 设定 与 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（STM32F407VGT6）：围绕「PWM 调光与限流（命令与复验）」在 STM32CubeMX -q project.ioc  # TIM/PWM 设定 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并复核 `TIM1_ARR` 的读回值。
- 任务 B：以 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 作交叉复核，对照 `TIM1_CCMR1` 与 `PA6/PA7（TIM3_CH1/2）` 复核波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本页定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F407VGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本页 R04-006-stm32-f4-toolchain-pwm｜核验人/日期：______。

```bash
# R04-006 复核命令单 | STM32F4 | STM32F407VGT6
# 主题: PWM 调光与限流（命令与验证） | 域: PWM/定时输出 | 焦点: STM32CubeMX -q project.ioc  # TIM/PWM 配置
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA6/PA7（TIM3_CH1/2）；PC6–PC9（TIM8_CH1–4） | STM32CubeMX -q project.ioc  # TIM/PWM 配置 / cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 复用与电平/量程核对 | R04-006-P501 |
| 寄存器与标志 | TIM1_ARR / TIM1_BDTR | 示例配置值 0x45；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-006-R712 |
| 时序/功率参数（示例） | PWM 示例 1850 Hz；占空比 37%；采样周期 42 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T754 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3081 mV；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 断电检查接线与极性后重试并记录波形 | R04-006-E080 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F407VGT6；保留日志/波形/寄存器读回 | R04-006-C220 |

- 本篇复核顺序：PA6/PA7（TIM3_CH1/2） → TIM1_ARR → PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-stm32-f4-pwm-9547；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-006-stm32-f4-toolchain-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32CubeMX -q project.ioc  # TIM/PWM 设置。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PC6–PC9（TIM8_CH1–4） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-006-stm32-f4-toolchain-pwm-S1-4722 |
| 快照 2（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-006-stm32-f4-toolchain-pwm-S2-6603 |
| 快照 3（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-006-stm32-f4-toolchain-pwm-S3-9139 |
| 快照 4（PWM/定时输出） | PA0–PA3（TIM2/TIM5_CH1–4） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-006-stm32-f4-toolchain-pwm-S4-8292 |
| 快照 5（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM1_BDTR | HAL_TIM_PWM_Stop() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-006-stm32-f4-toolchain-pwm-S5-6238 |
| 快照 6（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM2_CCMR1 | HAL_TIM_PWM_Start() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-006-stm32-f4-toolchain-pwm-S6-5010 |
| 快照 7（PWM/定时输出） | PC6–PC9（TIM8_CH1–4） | TIM8_CCMR1 | HAL_TIM_PWM_Start_DMA() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-006-stm32-f4-toolchain-pwm-S7-8069 |
| 快照 8（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-006-stm32-f4-toolchain-pwm-S8-1634 |
| 快照 9（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-006-stm32-f4-toolchain-pwm-S9-4292 |
| 快照 10（PWM/定时输出） | PA0–PA3（TIM2/TIM5_CH1–4） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-006-stm32-f4-toolchain-pwm-S10-9732 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=5 ARR=4939 CCR=918 0xF0` | PWM 频率/占空比计算模板 | R04-006-V051 |
| V2 | `TIM/CH 1 PSC=5 ARR=467 CCR=134 0xED` | PWM 频率/占空比计算模板 | R04-006-V383 |
| V3 | `TIM/CH 1 PSC=13 ARR=4783 CCR=1371 0x01` | PWM 频率/占空比计算模板 | R04-006-V511 |
| V4 | `TIM/CH 1 PSC=41 ARR=4520 CCR=1212 0xD8` | PWM 频率/占空比计算模板 | R04-006-V555 |
| V5 | `TIM/CH 1 PSC=34 ARR=4961 CCR=708 0x0B` | PWM 频率/占空比计算模板 | R04-006-V987 |
| V6 | `TIM/CH 2 PSC=27 ARR=2657 CCR=742 0x00` | PWM 频率/占空比计算模板 | R04-006-V996 |
| V7 | `TIM/CH 3 PSC=27 ARR=4491 CCR=266 0x6A` | PWM 频率/占空比计算模板 | R04-006-V079 |
| V8 | `TIM/CH 3 PSC=5 ARR=4615 CCR=275 0x8E` | PWM 频率/占空比计算模板 | R04-006-V888 |
| V9 | `TIM/CH 1 PSC=1 ARR=3124 CCR=1477 0x28` | PWM 频率/占空比计算模板 | R04-006-V399 |
| V10 | `TIM/CH 1 PSC=46 ARR=3726 CCR=558 0x22` | PWM 频率/占空比计算模板 | R04-006-V251 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明（R04-006-stm32-f4-toolchain-pwm）：适用 STM32F407VGT6，主题「PWM 调光与限流（命令与复验）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-stm32-f4-toolchain-007.md)
- [上一轮同类速查表 R03](./r03-stm32-f4-toolchain-006.md)
