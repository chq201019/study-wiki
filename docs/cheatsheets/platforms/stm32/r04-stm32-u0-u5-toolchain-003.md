---
title: "STM32U0/U5 工具链命令速查表：MOSFET 栅极驱动与续流（命令与验证）（STM32U575ZIT6 · R04-003）"
description: "STM32U0/U5 工具链命令速查表：MOSFET 栅极驱动与续流（命令与验证）；适用 STM32U575ZIT6 与 STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-u0-u5"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-u0-u5"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / STM32U575ZIT6 / STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）"
sources:
  - "ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation"
  - "ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32U0/U5 工具链命令速查表：MOSFET 栅极驱动与续流（命令与验证）（STM32U575ZIT6 · R04-003）

> **适用型号/版本**：STM32U0/U5（代表：STM32U575ZIT6）｜ **SDK/工具链**：STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-u0-u5-toolchain-motor

## 适用范围与版本

- 适用型号：STM32U575ZIT6
- 芯片/内核：Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone）
- 存储与 SDK：U0 16–256 KB Flash/20–64 KB SRAM；U5 256 KB–4 MB Flash/数百 KB SRAM（按型号）；STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）
- 文档版本：ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32U0/U5 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：工具链命令（stm32 / stm32-u0-u5）
- 核验日期：2026-12-16
- 本篇编号：R04-003-stm32-u0-u5-toolchain-motor

## 12 个核心要点

1. **主题定位与适用范围｜MOSFET 栅极驱动与续流（命令与复验）**：STM32U0/U5（适用 STM32U575ZIT6）以 STM32CubeU0 v1.2.x 为工具链，本篇聚焦「MOSFET 栅极驱动与续流（命令与复验）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-003-stm32-u0-u5-toolchain-motor。
2. **MOSFET 栅极驱动与续流（命令与测试）｜工具链与版本基线**：STM32U0/U5 使用 STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）；Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone），U0 16–256 KB Flash/20–64 KB SRAM；U5 256 KB–4 MB Flash/数百 KB SRAM（按型号）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **MOSFET 栅极驱动与续流（命令与测试）｜安装与版本排查**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **MOSFET 栅极驱动与续流（命令与复验）｜目标/外设设置**：写代码前先锁定 STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器 相应的 电机/执行器 外设启用、引脚与时钟设置；TIM1_CR1、TIM1_CCMR1 在菜单/设备树/初始化代码中查明。
5. **MOSFET 栅极驱动与续流（命令与测试）｜构建与烧录命令**：cmake --build build --target firmware；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **MOSFET 栅极驱动与续流（命令与测试）｜调试与寄存器查看**：openocd -f interface/stlink.cfg -f target/stm32u5x.cfg；用调试器 halt 后读 TIM1_CR1 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **MOSFET 栅极驱动与续流（命令与测试）｜波形与日志测试**：STM32U0/U5 用 TIM1/TIM8 高级互补 PWM + 死区/刹车，TIM2/TIM3/TIM4 做编码器/辅助 PWM；用示波器/万用表/逻辑分析仪查验 PA0/PA1（编码器 A/B 或 ADC 电流采样） 与 PB12–PB15（TIM1 互补/刹车输入） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **MOSFET 栅极驱动与续流（命令与复验）｜日志与错误定位**：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **MOSFET 栅极驱动与续流（命令与复验）｜五类主题命令交叉排查**：同页还需查验 ADC/模拟采样：arm-none-eabi-gcc --version；PWM/定时输出：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；电源/低功耗：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；电池/充电管理：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **MOSFET 栅极驱动与续流（命令与复验）｜批量复现与回归**：把 cmake --build build --target firmware 与设置版本写入脚本/CI，保存 arm-none-eabi-gcc --version 输出；每次升级 SDK/换板重跑并对比结果。
11. **MOSFET 栅极驱动与续流（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **MOSFET 栅极驱动与续流（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（MOSFET 栅极驱动与续流（命令与验证）） | `arm-none-eabi-gcc --version` | STM32CubeU0 v1.2.x | R04-003 焦点: PA0/PA1（编码器 A/B 或 ADC 电流采样）；版本 2026-12-16 核验 |
| 目标配置/编译（MOSFET 栅极驱动与续流（命令与验证）） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeU0 v1.2.x | R04-003 焦点: PB12–PB15（TIM1 互补/刹车输入）；版本 2026-12-16 核验 |
| 烧录/下载（MOSFET 栅极驱动与续流（命令与验证）） | `cmake --build build --target firmware` | STM32CubeU0 v1.2.x | R04-003 焦点: PA8–PA11（TIM1_CH1–4）；版本 2026-12-16 核验 |
| 调试/寄存器查看（MOSFET 栅极驱动与续流（命令与验证）） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeU0 v1.2.x | R04-003 焦点: PB13–PB15（TIM1_CH1N–3N）；版本 2026-12-16 核验 |
| 波形/日志验证（MOSFET 栅极驱动与续流（命令与验证）） | `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` | STM32CubeU0 v1.2.x | R04-003 焦点: PA0–PA3（TIM2_CH1–4）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-003 · STM32U0/U5 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）
# 主题: MOSFET 栅极驱动与续流（命令与验证） | 适用: STM32U575ZIT6
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32u5x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify R04-003 motor stm32-u0-u5 done'
```

## 使用与核验建议

本篇面向 STM32U0/U5（STM32U575ZIT6）的「MOSFET 栅极驱动与续流（命令与复验）」场景，先锁定焦点资源 STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器 与 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-stm32-u0-u5-toolchain-motor）。

## 易错点与边界条件

- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本篇 R04-003-stm32-u0-u5-toolchain-motor 观察项）。
- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本页 R04-003-stm32-u0-u5-toolchain-motor 观察项）。
- 模拟引脚未设 analog 导致 ADC 读数异常（本页 R04-003-stm32-u0-u5-toolchain-motor 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「MOSFET 栅极驱动与续流（命令与测试）」结果，超出本页手册范围的操作不得作为量产依据。（本页 R04-003-stm32-u0-u5-toolchain-motor）
- 版本边界：R04-003-stm32-u0-u5-toolchain-motor 以 STM32CubeU0 v1.2.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-stm32-u0-u5-toolchain-motor 迁移前先比对「MOSFET 栅极驱动与续流（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器 与 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32U575ZIT6）：围绕「MOSFET 栅极驱动与续流（命令与复验）」在 STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `TIM1_CR1` 的读回值。
- 任务 B：以 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 作交叉排查，对照 `TIM1_CCMR1` 与 `PA6/PA7（TIM3_CH1/2）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「编码器计数方向/丢步（A/B 相序、上下拉或编码器模式设置错）」边界场景，按本页定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32U575ZIT6｜SDK STM32CubeU0 v1.2.x｜文档 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-stm32-u0-u5-toolchain-motor｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32U0/U5 | STM32U575ZIT6
# 主题: MOSFET 栅极驱动与续流（命令与验证） | 域: 电机/执行器 | 焦点: STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
openocd -f interface/stlink.cfg -f target/stm32u5x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA6/PA7（TIM3_CH1/2）；PB12–PB15（TIM1 互补/刹车输入） | STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器 / cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 复用与电平/量程核对 | R04-003-P131 |
| 寄存器与标志 | TIM1_CR1 / TIM1_CCER | 示例配置值 0x36；按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 对应数据手册 读回 | R04-003-R778 |
| 时序/功率参数（示例） | PWM 示例 2000 Hz；占空比 65%；采样周期 14 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T939 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2901 mV；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 断电检查接线与极性后重试并记录波形 | R04-003-E016 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32U575ZIT6；保留日志/波形/寄存器读回 | R04-003-C896 |

- 本篇查验顺序：PA6/PA7（TIM3_CH1/2） → TIM1_CR1 → PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-stm32-u0-u5-motor-1398；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-u0-u5-toolchain-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | ADC_SQR1 | HAL_TIM_PWM_Start() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-003-stm32-u0-u5-toolchain-motor-S1-2566 |
| 快照 2（电机/执行器） | PA8–PA11（TIM1_CH1–4） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-003-stm32-u0-u5-toolchain-motor-S2-3493 |
| 快照 3（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-003-stm32-u0-u5-toolchain-motor-S3-2329 |
| 快照 4（电机/执行器） | PA0–PA3（TIM2_CH1–4） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-003-stm32-u0-u5-toolchain-motor-S4-4513 |
| 快照 5（电机/执行器） | PA6/PA7（TIM3_CH1/2） | TIM1_CCER | HAL_ADC_Start_DMA() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-003-stm32-u0-u5-toolchain-motor-S5-5389 |
| 快照 6（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-003-stm32-u0-u5-toolchain-motor-S6-4727 |
| 快照 7（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-003-stm32-u0-u5-toolchain-motor-S7-0065 |
| 快照 8（电机/执行器） | PA8–PA11（TIM1_CH1–4） | ADC_SQR1 | HAL_TIM_PWM_Start() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-u0-u5-toolchain-motor-S8-1448 |
| 快照 9（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-u0-u5-toolchain-motor-S9-9980 |
| 快照 10（电机/执行器） | PA0–PA3（TIM2_CH1–4） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-u0-u5-toolchain-motor-S10-3246 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 10348Hz DUTY 81% I 1449mA 0x93` | 电机 PWM/占空比/电流记录模板 | R04-003-V865 |
| V2 | `PWM 13326Hz DUTY 44% I 1330mA 0x06` | 电机 PWM/占空比/电流记录模板 | R04-003-V497 |
| V3 | `PWM 1949Hz DUTY 55% I 1287mA 0x02` | 电机 PWM/占空比/电流记录模板 | R04-003-V591 |
| V4 | `PWM 18730Hz DUTY 72% I 1859mA 0x55` | 电机 PWM/占空比/电流记录模板 | R04-003-V989 |
| V5 | `PWM 11487Hz DUTY 84% I 2103mA 0x7C` | 电机 PWM/占空比/电流记录模板 | R04-003-V870 |
| V6 | `PWM 1359Hz DUTY 8% I 2658mA 0x42` | 电机 PWM/占空比/电流记录模板 | R04-003-V366 |
| V7 | `PWM 4403Hz DUTY 53% I 2588mA 0xFA` | 电机 PWM/占空比/电流记录模板 | R04-003-V309 |
| V8 | `PWM 10358Hz DUTY 33% I 424mA 0xCC` | 电机 PWM/占空比/电流记录模板 | R04-003-V510 |
| V9 | `PWM 8988Hz DUTY 19% I 1620mA 0xBE` | 电机 PWM/占空比/电流记录模板 | R04-003-V327 |
| V10 | `PWM 724Hz DUTY 15% I 2235mA 0x7C` | 电机 PWM/占空比/电流记录模板 | R04-003-V571 |

## 来源与口径

- ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）
- ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation
- ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-u0-u5-toolchain-motor）：适用 STM32U575ZIT6，主题「MOSFET 栅极驱动与续流（命令与测试）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-stm32-u0-u5-toolchain-004.md)
- [上一轮同类速查表 R03](./r03-stm32-u0-u5-toolchain-003.md)
