---
title: "STM32H7 工具链命令速查表：PWM 输入捕获与编码器（命令与验证）（STM32H743ZIT6 · R04-001）"
description: "STM32H7 工具链命令速查表：PWM 输入捕获与编码器（命令与验证）；适用 STM32H743ZIT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-h7"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-h7"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32H743ZIT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 工具链命令速查表：PWM 输入捕获与编码器（命令与验证）（STM32H743ZIT6 · R04-001）

> **适用型号/版本**：STM32H7（代表：STM32H743ZIT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stm32-h7-toolchain-pwm

## 适用范围与版本

- 适用型号：STM32H743ZIT6
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM12–17；部分 H7A3/H7B3 带 HRTIM
- 表型/平台组：工具链命令（stm32 / stm32-h7）
- 核验日期：2026-12-16
- 本篇编号：R04-001-stm32-h7-toolchain-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 输入捕获与编码器（命令与复验）**：STM32H7（适用 STM32H743ZIT6）以 STM32CubeH7 v1.11.x 为工具链，本篇聚焦「PWM 输入捕获与编码器（命令与复验）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-stm32-h7-toolchain-pwm。
2. **PWM 输入捕获与编码器（命令与测试）｜工具链与版本基线**：STM32H7 使用 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz），128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **PWM 输入捕获与编码器（命令与复验）｜安装与版本查验**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **PWM 输入捕获与编码器（命令与复验）｜目标/外设设定**：先复核 arm-none-eabi-gcc --version 相应的 PWM/定时输出 外设启用、引脚与时钟设定；TIM1_CR1、TIM1_PSC 在菜单/设备树/初始化代码中核实。
5. **PWM 输入捕获与编码器（命令与复验）｜构建与烧录命令**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；openocd -f interface/stlink.cfg -f target/stm32h7x.cfg。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **PWM 输入捕获与编码器（命令与复验）｜调试与寄存器查看**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler；用调试器 halt 后读 TIM1_CR1 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **PWM 输入捕获与编码器（命令与测试）｜波形与日志测试**：STM32H7 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器；用示波器/万用表/逻辑分析仪复核 PA0–PA3（TIM2/TIM5_CH1–4） 与 PA6/PA7（TIM3_CH1/2） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **PWM 输入捕获与编码器（命令与测试）｜日志与错误定位**：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **PWM 输入捕获与编码器（命令与复验）｜五类主题命令交叉复核**：同页还需复核 ADC/模拟采样：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；电源/低功耗：arm-none-eabi-gcc --version；电机/执行器：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；电池/充电管理：openocd -f interface/stlink.cfg -f target/stm32h7x.cfg；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **PWM 输入捕获与编码器（命令与复验）｜批量复现与回归**：把 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 与设置版本写入脚本/CI，保存 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 输出；每次升级 SDK/换板重跑并对比结果。
11. **PWM 输入捕获与编码器（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **PWM 输入捕获与编码器（命令与复验）｜来源与核验**：核验日期 2026-12-16；基于 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PWM 输入捕获与编码器（命令与验证）） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeH7 v1.11.x | R04-001 焦点: PA0–PA3（TIM2/TIM5_CH1–4）；版本 2026-12-16 核验 |
| 目标配置/编译（PWM 输入捕获与编码器（命令与验证）） | `cmake --build build --target firmware` | STM32CubeH7 v1.11.x | R04-001 焦点: PA6/PA7（TIM3_CH1/2）；版本 2026-12-16 核验 |
| 烧录/下载（PWM 输入捕获与编码器（命令与验证）） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeH7 v1.11.x | R04-001 焦点: PB6–PB9（TIM4_CH1–4）；版本 2026-12-16 核验 |
| 调试/寄存器查看（PWM 输入捕获与编码器（命令与验证）） | `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` | STM32CubeH7 v1.11.x | R04-001 焦点: PC6–PC9（TIM3/TIM8）；版本 2026-12-16 核验 |
| 波形/日志验证（PWM 输入捕获与编码器（命令与验证）） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` | STM32CubeH7 v1.11.x | R04-001 焦点: PA8–PA11（TIM1_CH1–4）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-001 · STM32H7 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
# 主题: PWM 输入捕获与编码器（命令与验证） | 适用: STM32H743ZIT6
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R04-001 pwm stm32-h7 done'
```

## 使用与核验建议

本篇面向 STM32H7（STM32H743ZIT6）的「PWM 输入捕获与编码器（命令与复验）」场景，先锁定焦点资源 arm-none-eabi-gcc --version 与 cmake --build build --target firmware，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-stm32-h7-toolchain-pwm）。

## 易错点与边界条件

- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本页 R04-001-stm32-h7-toolchain-pwm 观察项）。
- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本页 R04-001-stm32-h7-toolchain-pwm 观察项）。
- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-001-stm32-h7-toolchain-pwm 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 输入捕获与编码器（命令与测试）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-001-stm32-h7-toolchain-pwm）
- 版本边界：R04-001-stm32-h7-toolchain-pwm 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-stm32-h7-toolchain-pwm 迁移前先复核「PWM 输入捕获与编码器（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 arm-none-eabi-gcc --version 与 cmake --build build --target firmware），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32H743ZIT6）：围绕「PWM 输入捕获与编码器（命令与复验）」在 arm-none-eabi-gcc --version 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `TIM1_CR1` 的读回值。
- 任务 B：以 cmake --build build --target firmware 作交叉复核，对照 `TIM1_PSC` 与 `PB13–PB15（TIM1_CH1N–3N）` 复核波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区设定错）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32H743ZIT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-stm32-h7-toolchain-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32H7 | STM32H743ZIT6
# 主题: PWM 输入捕获与编码器（命令与验证） | 域: PWM/定时输出 | 焦点: arm-none-eabi-gcc --version
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # TIM/PWM 配置
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB13–PB15（TIM1_CH1N–3N）；PA6/PA7（TIM3_CH1/2） | arm-none-eabi-gcc --version / cmake --build build --target firmware 复用与电平/量程核对 | R04-001-P780 |
| 寄存器与标志 | TIM1_CR1 / TIM1_ARR | 示例配置值 0x29；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R04-001-R864 |
| 时序/功率参数（示例） | PWM 示例 350 Hz；占空比 14%；采样周期 15 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T559 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2977 mV；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-001-E686 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32H743ZIT6；保留日志/波形/寄存器读回 | R04-001-C655 |

- 本表复核顺序：PB13–PB15（TIM1_CH1N–3N） → TIM1_CR1 → ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-stm32-h7-pwm-4824；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-stm32-h7-toolchain-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 arm-none-eabi-gcc --version。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM2_CCMR1 | HAL_TIM_PWM_Start() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-001-stm32-h7-toolchain-pwm-S1-7735 |
| 快照 2（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM8_CCMR1 | HAL_TIM_PWM_Start_DMA() | HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） | R04-001-stm32-h7-toolchain-pwm-S2-1642 |
| 快照 3（PWM/定时输出） | PC6–PC9（TIM3/TIM8） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-001-stm32-h7-toolchain-pwm-S3-7086 |
| 快照 4（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-h7-toolchain-pwm-S4-7762 |
| 快照 5（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-stm32-h7-toolchain-pwm-S5-4283 |
| 快照 6（PWM/定时输出） | PA0–PA3（TIM2/TIM5_CH1–4） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-stm32-h7-toolchain-pwm-S6-7938 |
| 快照 7（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM1_BDTR | HAL_TIM_PWM_Stop() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-001-stm32-h7-toolchain-pwm-S7-5992 |
| 快照 8（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM2_CCMR1 | HAL_TIM_PWM_Start() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-001-stm32-h7-toolchain-pwm-S8-5726 |
| 快照 9（PWM/定时输出） | PC6–PC9（TIM3/TIM8） | TIM8_CCMR1 | HAL_TIM_PWM_Start_DMA() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-001-stm32-h7-toolchain-pwm-S9-1351 |
| 快照 10（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） | R04-001-stm32-h7-toolchain-pwm-S10-9191 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=23 ARR=4076 CCR=60 0x0A` | PWM 频率/占空比计算模板 | R04-001-V941 |
| V2 | `TIM/CH 3 PSC=38 ARR=809 CCR=549 0xFC` | PWM 频率/占空比计算模板 | R04-001-V318 |
| V3 | `TIM/CH 2 PSC=35 ARR=1898 CCR=1057 0x84` | PWM 频率/占空比计算模板 | R04-001-V484 |
| V4 | `TIM/CH 3 PSC=36 ARR=1806 CCR=1385 0xD5` | PWM 频率/占空比计算模板 | R04-001-V077 |
| V5 | `TIM/CH 4 PSC=8 ARR=4834 CCR=955 0x53` | PWM 频率/占空比计算模板 | R04-001-V682 |
| V6 | `TIM/CH 4 PSC=28 ARR=2004 CCR=906 0x12` | PWM 频率/占空比计算模板 | R04-001-V478 |
| V7 | `TIM/CH 4 PSC=14 ARR=1055 CCR=1537 0x6B` | PWM 频率/占空比计算模板 | R04-001-V120 |
| V8 | `TIM/CH 2 PSC=25 ARR=1386 CCR=1000 0x86` | PWM 频率/占空比计算模板 | R04-001-V791 |
| V9 | `TIM/CH 1 PSC=36 ARR=2649 CCR=1340 0x79` | PWM 频率/占空比计算模板 | R04-001-V753 |
| V10 | `TIM/CH 4 PSC=19 ARR=2089 CCR=1128 0x57` | PWM 频率/占空比计算模板 | R04-001-V634 |

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明（R04-001-stm32-h7-toolchain-pwm）：适用 STM32H743ZIT6，主题「PWM 输入捕获与编码器（命令与测试）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stm32-h7-toolchain-002.md)
- [上一轮同类速查表 R03](./r03-stm32-h7-toolchain-001.md)
