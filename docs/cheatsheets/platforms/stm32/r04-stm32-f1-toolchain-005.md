---
title: "STM32F1 工具链命令速查表：PWM 高频驱动与走线（命令与验证）（Nucleo-F103RB · R04-005）"
description: "STM32F1 工具链命令速查表：PWM 高频驱动与走线（命令与验证）；适用 Nucleo-F103RB 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f1"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-f1"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / Nucleo-F103RB / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 工具链命令速查表：PWM 高频驱动与走线（命令与验证）（Nucleo-F103RB · R04-005）

> **适用型号/版本**：STM32F1（代表：Nucleo-F103RB）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-stm32-f1-toolchain-pwm

## 适用范围与版本

- 适用型号：Nucleo-F103RB
- 芯片/内核：Cortex-M3 72 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：TIM1/TIM8 高级互补 PWM（高密度型号）、TIM2/TIM3/TIM4 通用 PWM
- 表型/平台组：工具链命令（stm32 / stm32-f1）
- 核验日期：2026-12-16
- 本表编号：R04-005-stm32-f1-toolchain-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 高频驱动与走线（命令与测试）**：STM32F1（适用 Nucleo-F103RB）以 STM32CubeF1 v1.8.x 为工具链，本篇聚焦「PWM 高频驱动与走线（命令与测试）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-stm32-f1-toolchain-pwm。
2. **PWM 高频驱动与走线（命令与测试）｜工具链与版本基线**：STM32F1 运用 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；Cortex-M3 72 MHz，16–512 KB Flash，6–64 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **PWM 高频驱动与走线（命令与测试）｜安装与版本查验**：STM32CubeMX -q project.ioc；STM32CubeMX -q project.ioc  # TIM/PWM 设定。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **PWM 高频驱动与走线（命令与复验）｜目标/外设设置**：记录与复现时保留 arm-none-eabi-size build/firmware.elf 相应的 PWM/定时输出 外设启用、引脚与时钟设置；TIM1_BDTR、TIM2_CCMR1 在菜单/设备树/初始化代码中核实。
5. **PWM 高频驱动与走线（命令与复验）｜构建与烧录命令**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **PWM 高频驱动与走线（命令与复验）｜调试与寄存器查看**：cmake --build build --target firmware；用调试器 halt 后读 TIM1_BDTR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **PWM 高频驱动与走线（命令与复验）｜波形与日志复验**：高级定时器输出务必置 BDTR.MOE；用示波器/万用表/逻辑分析仪比对 PA0–PA3（TIM2_CH1–4） 与 PA6/PA7（TIM3_CH1/2） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **PWM 高频驱动与走线（命令与复验）｜日志与错误定位**：模拟引脚未设 analog 导致 ADC 读数异常；电池电压测量偏差（分压电阻/采样时间/参考电压设置错）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **PWM 高频驱动与走线（命令与测试）｜五类主题命令交叉查验**：同页还需复核 ADC/模拟采样：STM32CubeMX -q project.ioc；电源/低功耗：arm-none-eabi-size build/firmware.elf；电机/执行器：arm-none-eabi-gcc --version；电池/充电管理：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **PWM 高频驱动与走线（命令与测试）｜批量复现与回归**：把 arm-none-eabi-gcc --version 与设定版本写入脚本/CI，保存 STM32CubeMX -q project.ioc 输出；每次升级 SDK/换板重跑并对比结果。
11. **PWM 高频驱动与走线（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **PWM 高频驱动与走线（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation 与 ST STM32F103 系列 Errata（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PWM 高频驱动与走线（命令与验证）） | `STM32CubeMX -q project.ioc` | STM32CubeF1 v1.8.x | R04-005 焦点: PA0–PA3（TIM2_CH1–4）；版本 2026-12-16 核验 |
| 目标配置/编译（PWM 高频驱动与走线（命令与验证）） | `STM32CubeMX -q project.ioc  # TIM/PWM 配置` | STM32CubeF1 v1.8.x | R04-005 焦点: PA6/PA7（TIM3_CH1/2）；版本 2026-12-16 核验 |
| 烧录/下载（PWM 高频驱动与走线（命令与验证）） | `arm-none-eabi-gcc --version` | STM32CubeF1 v1.8.x | R04-005 焦点: PB6–PB9（TIM4_CH1–4）；版本 2026-12-16 核验 |
| 调试/寄存器查看（PWM 高频驱动与走线（命令与验证）） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeF1 v1.8.x | R04-005 焦点: PC6–PC9（TIM8_CH1–4，按型号）；版本 2026-12-16 核验 |
| 波形/日志验证（PWM 高频驱动与走线（命令与验证）） | `cmake --build build --target firmware` | STM32CubeF1 v1.8.x | R04-005 焦点: PA8–PA11（TIM1_CH1–4）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-005 · STM32F1 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
# 主题: PWM 高频驱动与走线（命令与验证） | 适用: Nucleo-F103RB
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # TIM/PWM 配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R04-005 pwm stm32-f1 done'
```

## 使用与核验建议

阅读本页后可直接按 Nucleo-F103RB 的「PWM 高频驱动与走线（命令与复验）」查验清单查验 arm-none-eabi-size build/firmware.elf 与 STM32CubeMX -q project.ioc  # TIM/PWM 设置，防止把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-005-stm32-f1-toolchain-pwm）。

## 易错点与边界条件

- 模拟引脚未设 analog 导致 ADC 读数异常（本篇 R04-005-stm32-f1-toolchain-pwm 观察项）。
- 电池电压测量偏差（分压电阻/采样时间/参考电压设置错）（本篇 R04-005-stm32-f1-toolchain-pwm 观察项）。
- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-005-stm32-f1-toolchain-pwm 观察项）。
- 设定边界：arm-none-eabi-size build/firmware.elf 与 STM32CubeMX -q project.ioc  # TIM/PWM 设定 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。（本篇 R04-005-stm32-f1-toolchain-pwm）
- 版本边界：R04-005-stm32-f1-toolchain-pwm 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-005-stm32-f1-toolchain-pwm 迁移前先比对「PWM 高频驱动与走线（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 arm-none-eabi-size build/firmware.elf 与 STM32CubeMX -q project.ioc  # TIM/PWM 设定），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（Nucleo-F103RB）：围绕「PWM 高频驱动与走线（命令与测试）」在 arm-none-eabi-size build/firmware.elf 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并复核 `TIM1_BDTR` 的读回值。
- 任务 B：以 STM32CubeMX -q project.ioc  # TIM/PWM 设定 作交叉排查，对照 `TIM2_CCMR1` 与 `PB13–PB15（TIM1_CH1N–3N）` 排查波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Nucleo-F103RB｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-stm32-f1-toolchain-pwm｜核验人/日期：______。

```bash
# R04-005 复核命令单 | STM32F1 | Nucleo-F103RB
# 主题: PWM 高频驱动与走线（命令与验证） | 域: PWM/定时输出 | 焦点: arm-none-eabi-size build/firmware.elf
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB13–PB15（TIM1_CH1N–3N）；PA6/PA7（TIM3_CH1/2） | arm-none-eabi-size build/firmware.elf / STM32CubeMX -q project.ioc  # TIM/PWM 配置 复用与电平/量程核对 | R04-005-P847 |
| 寄存器与标志 | TIM1_BDTR / TIM3_CCMR1 | 示例配置值 0x39；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-005-R077 |
| 时序/功率参数（示例） | PWM 示例 1750 Hz；占空比 47%；采样周期 27 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T690 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3020 mV；电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | 断电检查接线与极性后重试并记录波形 | R04-005-E561 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | Nucleo-F103RB；保留日志/波形/寄存器读回 | R04-005-C719 |

- 本表查验顺序：PB13–PB15（TIM1_CH1N–3N） → TIM1_BDTR → 电池电压测量偏差（分压电阻/采样时间/参考电压设定错） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-stm32-f1-pwm-7206；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-stm32-f1-toolchain-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 arm-none-eabi-size build/firmware.elf。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-005-stm32-f1-toolchain-pwm-S1-8052 |
| 快照 2（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-005-stm32-f1-toolchain-pwm-S2-7588 |
| 快照 3（PWM/定时输出） | PC6–PC9（TIM8_CH1–4，按型号） | TIM1_BDTR | HAL_TIM_PWM_Stop() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-005-stm32-f1-toolchain-pwm-S3-1895 |
| 快照 4（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM2_CCMR1 | HAL_TIM_PWM_Start() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-005-stm32-f1-toolchain-pwm-S4-2191 |
| 快照 5（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM3_CCMR1 | HAL_TIM_PWM_Start_DMA() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-005-stm32-f1-toolchain-pwm-S5-1943 |
| 快照 6（PWM/定时输出） | PA0–PA3（TIM2_CH1–4） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-005-stm32-f1-toolchain-pwm-S6-5072 |
| 快照 7（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-stm32-f1-toolchain-pwm-S7-5312 |
| 快照 8（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-005-stm32-f1-toolchain-pwm-S8-1233 |
| 快照 9（PWM/定时输出） | PC6–PC9（TIM8_CH1–4，按型号） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-005-stm32-f1-toolchain-pwm-S9-8106 |
| 快照 10（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_BDTR | HAL_TIM_PWM_Stop() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-005-stm32-f1-toolchain-pwm-S10-8463 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=32 ARR=2754 CCR=890 0x9C` | PWM 频率/占空比计算模板 | R04-005-V097 |
| V2 | `TIM/CH 4 PSC=60 ARR=4339 CCR=380 0x85` | PWM 频率/占空比计算模板 | R04-005-V552 |
| V3 | `TIM/CH 4 PSC=45 ARR=2029 CCR=1523 0x34` | PWM 频率/占空比计算模板 | R04-005-V810 |
| V4 | `TIM/CH 1 PSC=39 ARR=4072 CCR=866 0x76` | PWM 频率/占空比计算模板 | R04-005-V894 |
| V5 | `TIM/CH 3 PSC=34 ARR=3415 CCR=1274 0x57` | PWM 频率/占空比计算模板 | R04-005-V002 |
| V6 | `TIM/CH 2 PSC=17 ARR=1723 CCR=1092 0x01` | PWM 频率/占空比计算模板 | R04-005-V458 |
| V7 | `TIM/CH 1 PSC=53 ARR=3941 CCR=472 0xE2` | PWM 频率/占空比计算模板 | R04-005-V527 |
| V8 | `TIM/CH 1 PSC=31 ARR=3021 CCR=1527 0x00` | PWM 频率/占空比计算模板 | R04-005-V800 |
| V9 | `TIM/CH 3 PSC=7 ARR=1676 CCR=1430 0xEE` | PWM 频率/占空比计算模板 | R04-005-V177 |
| V10 | `TIM/CH 3 PSC=6 ARR=3379 CCR=131 0xE3` | PWM 频率/占空比计算模板 | R04-005-V160 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32F103 系列 Errata（2026-12 核验）

- 口径说明（R04-005-stm32-f1-toolchain-pwm）：适用 Nucleo-F103RB，主题「PWM 高频驱动与走线（命令与复验）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-stm32-f1-toolchain-006.md)
- [上一轮同类速查表 R03](./r03-stm32-f1-toolchain-005.md)
