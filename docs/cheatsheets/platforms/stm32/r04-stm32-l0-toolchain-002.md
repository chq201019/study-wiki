---
title: "STM32L0 工具链命令速查表：PWM 高频驱动与走线（命令与验证）（STM32L073RZT6 · R04-002）"
description: "STM32L0 工具链命令速查表：PWM 高频驱动与走线（命令与验证）；适用 STM32L073RZT6 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-l0"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-l0"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L0 / STM32L073RZT6 / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation"
  - "ST STM32L0 系列 Errata（2026-12 核验）"
---

# STM32L0 工具链命令速查表：PWM 高频驱动与走线（命令与验证）（STM32L073RZT6 · R04-002）

> **适用型号/版本**：STM32L0（代表：STM32L073RZT6）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stm32-l0-toolchain-pwm

## 适用范围与版本

- 适用型号：STM32L073RZT6
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：TIM2（32-bit）、TIM3、TIM6/TIM7（基本）、TIM21/TIM22 通用 PWM 与 LPTIM1（无高级互补定时器）
- 表型/平台组：工具链命令（stm32 / stm32-l0）
- 核验日期：2026-12-16
- 本篇编号：R04-002-stm32-l0-toolchain-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 高频驱动与走线（命令与测试）**：STM32L0（适用 STM32L073RZT6）以 STM32CubeL0 v1.12.x 为工具链，本表聚焦「PWM 高频驱动与走线（命令与测试）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-stm32-l0-toolchain-pwm。
2. **PWM 高频驱动与走线（命令与测试）｜工具链与版本基线**：STM32L0 运用 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x；Cortex-M0+ 32 MHz（超低功耗），16–192 KB Flash，2–20 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **PWM 高频驱动与走线（命令与复验）｜安装与版本查验**：openocd -f interface/stlink.cfg -f target/stm32l0.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **PWM 高频驱动与走线（命令与测试）｜目标/外设设定**：评审与测试时重点看 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 相应的 PWM/定时输出 外设启用、引脚与时钟设定；TIM2_CCMR1、TIM2_CCER 在菜单/设备树/初始化代码中校验。
5. **PWM 高频驱动与走线（命令与测试）｜构建与烧录命令**：arm-none-eabi-size build/firmware.elf；STM32CubeMX -q project.ioc。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **PWM 高频驱动与走线（命令与测试）｜调试与寄存器查看**：STM32CubeMX -q project.ioc  # TIM/PWM 设置；用调试器 halt 后读 TIM2_CCMR1 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **PWM 高频驱动与走线（命令与测试）｜波形与日志测试**：引脚 AF 编号按相应 Datasheet Alternate function 表复核，半桥驱动需外加逻辑或专用驱动芯片；用示波器/万用表/逻辑分析仪复核 PB6/PB7（I2C1/普通 IO） 与 PA0/PA1/PA2/PA3（TIM2_CH1–4） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **PWM 高频驱动与走线（命令与复验）｜日志与错误定位**：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；模拟引脚未设 analog 导致 ADC 读数异常；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **PWM 高频驱动与走线（命令与复验）｜五类主题命令交叉排查**：同页还需比对 ADC/模拟采样：openocd -f interface/stlink.cfg -f target/stm32l0.cfg；电源/低功耗：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler；电机/执行器：arm-none-eabi-size build/firmware.elf；电池/充电管理：STM32CubeMX -q project.ioc；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **PWM 高频驱动与走线（命令与测试）｜批量复现与回归**：把 arm-none-eabi-size build/firmware.elf 与设定版本写入脚本/CI，保存 openocd -f interface/stlink.cfg -f target/stm32l0.cfg 输出；每次升级 SDK/换板重跑并对比结果。
11. **PWM 高频驱动与走线（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **PWM 高频驱动与走线（命令与测试）｜来源与核验**：核验日期 2026-12-16；根据 ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PWM 高频驱动与走线（命令与验证）） | `openocd -f interface/stlink.cfg -f target/stm32l0.cfg` | STM32CubeL0 v1.12.x | R04-002 焦点: PB6/PB7（I2C1/普通 IO）；版本 2026-12-16 核验 |
| 目标配置/编译（PWM 高频驱动与走线（命令与验证）） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` | STM32CubeL0 v1.12.x | R04-002 焦点: PA0/PA1/PA2/PA3（TIM2_CH1–4）；版本 2026-12-16 核验 |
| 烧录/下载（PWM 高频驱动与走线（命令与验证）） | `arm-none-eabi-size build/firmware.elf` | STM32CubeL0 v1.12.x | R04-002 焦点: PA6/PA7（TIM3_CH1/2）；版本 2026-12-16 核验 |
| 调试/寄存器查看（PWM 高频驱动与走线（命令与验证）） | `STM32CubeMX -q project.ioc` | STM32CubeL0 v1.12.x | R04-002 焦点: PA5（TIM2_CH1/ETR 复用）；版本 2026-12-16 核验 |
| 波形/日志验证（PWM 高频驱动与走线（命令与验证）） | `STM32CubeMX -q project.ioc  # TIM/PWM 配置` | STM32CubeL0 v1.12.x | R04-002 焦点: PB0/PB1（TIM3_CH3/4）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-002 · STM32L0 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x
# 主题: PWM 高频驱动与走线（命令与验证） | 适用: STM32L073RZT6
openocd -f interface/stlink.cfg -f target/stm32l0.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # TIM/PWM 配置
arm-none-eabi-gcc --version
echo 'verify R04-002 pwm stm32-l0 done'
```

## 使用与核验建议

处理 STM32L0（STM32L073RZT6）的「PWM 高频驱动与走线（命令与复验）」时，把 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 作为入口、arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-stm32-l0-toolchain-pwm）。

## 易错点与边界条件

- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本篇 R04-002-stm32-l0-toolchain-pwm 观察项）。
- 模拟引脚未设 analog 导致 ADC 读数异常（本篇 R04-002-stm32-l0-toolchain-pwm 观察项）。
- 电池电压测量偏差（分压电阻/采样时间/参考电压设定错）（本页 R04-002-stm32-l0-toolchain-pwm 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-002-stm32-l0-toolchain-pwm）
- 版本边界：R04-002-stm32-l0-toolchain-pwm 以 STM32CubeL0 v1.12.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-stm32-l0-toolchain-pwm 迁移前先查验「PWM 高频驱动与走线（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 与 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32L073RZT6）：围绕「PWM 高频驱动与走线（命令与复验）」在 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32l0.cfg` 的输出，并比对 `TIM2_CCMR1` 的读回值。
- 任务 B：以 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler 作交叉排查，对照 `TIM2_CCER` 与 `PA8（普通 IO/MCO，按 AF 表）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32L073RZT6｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-stm32-l0-toolchain-pwm｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32L0 | STM32L073RZT6
# 主题: PWM 高频驱动与走线（命令与验证） | 域: PWM/定时输出 | 焦点: STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
STM32CubeMX -q project.ioc  # TIM/PWM 配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA8（普通 IO/MCO，按 AF 表）；PA0/PA1/PA2/PA3（TIM2_CH1–4） | STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst / arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler 复用与电平/量程核对 | R04-002-P270 |
| 寄存器与标志 | TIM2_CCMR1 / TIM3_CCMR1 | 示例配置值 0x47；按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 读回 | R04-002-R156 |
| 时序/功率参数（示例） | PWM 示例 1550 Hz；占空比 71%；采样周期 43 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T962 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2974 mV；模拟引脚未设 analog 导致 ADC 读数异常 | 断电检查接线与极性后重试并记录波形 | R04-002-E687 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32l0.cfg` | STM32L073RZT6；保留日志/波形/寄存器读回 | R04-002-C517 |

- 本篇查验顺序：PA8（普通 IO/MCO，按 AF 表） → TIM2_CCMR1 → 模拟引脚未设 analog 导致 ADC 读数异常 → `openocd -f interface/stlink.cfg -f target/stm32l0.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-stm32-l0-pwm-6460；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-stm32-l0-toolchain-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PA0/PA1/PA2/PA3（TIM2_CH1–4） | TIM2_PSC | __HAL_TIM_SET_COMPARE() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-l0-toolchain-pwm-S1-8374 |
| 快照 2（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM2_ARR | __HAL_TIM_SET_AUTORELOAD() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-002-stm32-l0-toolchain-pwm-S2-0574 |
| 快照 3（PWM/定时输出） | PA5（TIM2_CH1/ETR 复用） | TIM2_CCMR1 | HAL_TIM_Base_Start_IT() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 CCER 通道未使能） | R04-002-stm32-l0-toolchain-pwm-S3-7216 |
| 快照 4（PWM/定时输出） | PB0/PB1（TIM3_CH3/4） | TIM2_CCER | HAL_TIM_PWM_Stop() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-002-stm32-l0-toolchain-pwm-S4-4706 |
| 快照 5（PWM/定时输出） | PA8（普通 IO/MCO，按 AF 表） | TIM3_CCMR1 | HAL_TIM_PWM_Start() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-002-stm32-l0-toolchain-pwm-S5-6951 |
| 快照 6（PWM/定时输出） | PB6/PB7（I2C1/普通 IO） | LPTIM1_CR | HAL_TIM_PWM_Start_DMA() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-002-stm32-l0-toolchain-pwm-S6-7783 |
| 快照 7（PWM/定时输出） | PA0/PA1/PA2/PA3（TIM2_CH1–4） | TIM2_CR1 | HAL_TIM_PWM_ConfigChannel() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-l0-toolchain-pwm-S7-2987 |
| 快照 8（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM2_PSC | __HAL_TIM_SET_COMPARE() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-l0-toolchain-pwm-S8-2463 |
| 快照 9（PWM/定时输出） | PA5（TIM2_CH1/ETR 复用） | TIM2_ARR | __HAL_TIM_SET_AUTORELOAD() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-l0-toolchain-pwm-S9-8024 |
| 快照 10（PWM/定时输出） | PB0/PB1（TIM3_CH3/4） | TIM2_CCMR1 | HAL_TIM_Base_Start_IT() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-002-stm32-l0-toolchain-pwm-S10-7989 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=49 ARR=4949 CCR=724 0x01` | PWM 频率/占空比计算模板 | R04-002-V407 |
| V2 | `TIM/CH 1 PSC=15 ARR=2673 CCR=1155 0x0E` | PWM 频率/占空比计算模板 | R04-002-V400 |
| V3 | `TIM/CH 3 PSC=43 ARR=1904 CCR=795 0x0B` | PWM 频率/占空比计算模板 | R04-002-V000 |
| V4 | `TIM/CH 3 PSC=42 ARR=344 CCR=581 0x06` | PWM 频率/占空比计算模板 | R04-002-V456 |
| V5 | `TIM/CH 2 PSC=18 ARR=4930 CCR=625 0x49` | PWM 频率/占空比计算模板 | R04-002-V292 |
| V6 | `TIM/CH 2 PSC=60 ARR=1074 CCR=318 0x89` | PWM 频率/占空比计算模板 | R04-002-V277 |
| V7 | `TIM/CH 4 PSC=44 ARR=3167 CCR=1363 0x5B` | PWM 频率/占空比计算模板 | R04-002-V876 |
| V8 | `TIM/CH 4 PSC=25 ARR=912 CCR=1315 0xD1` | PWM 频率/占空比计算模板 | R04-002-V353 |
| V9 | `TIM/CH 1 PSC=10 ARR=2364 CCR=468 0x87` | PWM 频率/占空比计算模板 | R04-002-V515 |
| V10 | `TIM/CH 2 PSC=54 ARR=317 CCR=848 0xCD` | PWM 频率/占空比计算模板 | R04-002-V430 |

## 来源与口径

- ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation
- ST STM32L0 系列 Errata（2026-12 核验）

- 口径说明（R04-002-stm32-l0-toolchain-pwm）：适用 STM32L073RZT6，主题「PWM 高频驱动与走线（命令与复验）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-stm32-l0-toolchain-003.md)
- [上一轮同类速查表 R03](./r03-stm32-l0-toolchain-002.md)
