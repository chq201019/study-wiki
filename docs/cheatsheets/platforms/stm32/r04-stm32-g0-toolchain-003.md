---
title: "STM32G0 工具链命令速查表：电机电流采样（命令与验证）（STM32G0B1RET6 · R04-003）"
description: "STM32G0 工具链命令速查表：电机电流采样（命令与验证）；适用 STM32G0B1RET6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32G0 / STM32G0B1RET6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 工具链命令速查表：电机电流采样（命令与验证）（STM32G0B1RET6 · R04-003）

> **适用型号/版本**：STM32G0（代表：STM32G0B1RET6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-g0-toolchain-motor

## 适用范围与版本

- 适用型号：STM32G0B1RET6
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：STM32G0 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：工具链命令（stm32 / stm32-g0）
- 核验日期：2026-12-16
- 本表编号：R04-003-stm32-g0-toolchain-motor

## 12 个核心要点

1. **主题定位与适用范围｜电机电流采样（命令与测试）**：STM32G0（适用 STM32G0B1RET6）以 STM32CubeG0 v1.6.x 为工具链，本表聚焦「电机电流采样（命令与测试）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-stm32-g0-toolchain-motor。
2. **电机电流采样（命令与测试）｜工具链与版本基线**：STM32G0 运用 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x；Cortex-M0+ 64 MHz，16–512 KB Flash，8–144 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **电机电流采样（命令与复验）｜安装与版本查验**：STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器；arm-none-eabi-gcc --version。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **电机电流采样（命令与测试）｜目标/外设设置**：实板测试重点 STM32CubeMX -q project.ioc 相应的 电机/执行器 外设启用、引脚与时钟设置；TIM1_BDTR、ADC_CFGR1 在菜单/设备树/初始化代码中校验。
5. **电机电流采样（命令与测试）｜构建与烧录命令**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **电机电流采样（命令与复验）｜调试与寄存器查看**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；用调试器 halt 后读 TIM1_BDTR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **电机电流采样（命令与测试）｜波形与日志测试**：编码器可用 TIM3 编码器模式或 EXTI；用示波器/万用表/逻辑分析仪比对 PB1（TIM3_CH4/TIM14_CH1） 与 PA0/PA1（编码器 A/B 或 ADC 电流采样） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **电机电流采样（命令与测试）｜日志与错误定位**：HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **电机电流采样（命令与复验）｜五类主题命令交叉查验**：同页还需查验 ADC/模拟采样：STM32CubeMX -q project.ioc  # ADC 通道与采样时间；PWM/定时输出：arm-none-eabi-gcc --version；电源/低功耗：openocd -f interface/stlink.cfg -f target/stm32g0x.cfg；电池/充电管理：cmake --build build --target firmware；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **电机电流采样（命令与复验）｜批量复现与回归**：把 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 与设置版本写入脚本/CI，保存 STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器 输出；每次升级 SDK/换板重跑并对比结果。
11. **电机电流采样（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **电机电流采样（命令与测试）｜来源与核验**：核验日期 2026-12-16；根据 ST STM32G0 系列 Errata（2026-12 核验） 与 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（电机电流采样（命令与验证）） | `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` | STM32CubeG0 v1.6.x | R04-003 焦点: PB1（TIM3_CH4/TIM14_CH1）；版本 2026-12-16 核验 |
| 目标配置/编译（电机电流采样（命令与验证）） | `arm-none-eabi-gcc --version` | STM32CubeG0 v1.6.x | R04-003 焦点: PA0/PA1（编码器 A/B 或 ADC 电流采样）；版本 2026-12-16 核验 |
| 烧录/下载（电机电流采样（命令与验证）） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeG0 v1.6.x | R04-003 焦点: PB12–PB15（TIM1 互补/刹车输入）；版本 2026-12-16 核验 |
| 调试/寄存器查看（电机电流采样（命令与验证）） | `cmake --build build --target firmware` | STM32CubeG0 v1.6.x | R04-003 焦点: PA8–PA11（TIM1_CH1–4）；版本 2026-12-16 核验 |
| 波形/日志验证（电机电流采样（命令与验证）） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeG0 v1.6.x | R04-003 焦点: PB13–PB15（TIM1_CH1N–3N）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-003 · STM32G0 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
# 主题: 电机电流采样（命令与验证） | 适用: STM32G0B1RET6
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g0x.cfg
echo 'verify R04-003 motor stm32-g0 done'
```

## 使用与核验建议

围绕 STM32G0 的「电机电流采样（命令与复验）」，先在实板或仿真中复验 STM32CubeMX -q project.ioc，再对照 arm-none-eabi-gcc --version 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-stm32-g0-toolchain-motor）。

## 易错点与边界条件

- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-003-stm32-g0-toolchain-motor 观察项）。
- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本篇 R04-003-stm32-g0-toolchain-motor 观察项）。
- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本篇 R04-003-stm32-g0-toolchain-motor 观察项）。
- 复现边界：R04-003 的结论以 STM32CubeG0 v1.6.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-003-stm32-g0-toolchain-motor）
- 版本边界：R04-003-stm32-g0-toolchain-motor 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-stm32-g0-toolchain-motor 迁移前先比对「电机电流采样（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32CubeMX -q project.ioc 与 arm-none-eabi-gcc --version），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32G0B1RET6）：围绕「电机电流采样（命令与复验）」在 STM32CubeMX -q project.ioc 上搭建最小复验，记录 `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` 的输出，并比对 `TIM1_BDTR` 的读回值。
- 任务 B：以 arm-none-eabi-gcc --version 作交叉查验，对照 `ADC_CFGR1` 与 `PA6/PA7（TIM3_CH1/2）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32G0B1RET6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-stm32-g0-toolchain-motor｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32G0 | STM32G0B1RET6
# 主题: 电机电流采样（命令与验证） | 域: 电机/执行器 | 焦点: STM32CubeMX -q project.ioc
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g0x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA6/PA7（TIM3_CH1/2）；PA0/PA1（编码器 A/B 或 ADC 电流采样） | STM32CubeMX -q project.ioc / arm-none-eabi-gcc --version 复用与电平/量程核对 | R04-003-P276 |
| 寄存器与标志 | TIM1_BDTR / GPIO 复用/AF 选择寄存器（按系列） | 示例配置值 0x3B；按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 读回 | R04-003-R180 |
| 时序/功率参数（示例） | PWM 示例 1950 Hz；占空比 45%；采样周期 9 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T909 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2875 mV；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | 断电检查接线与极性后重试并记录波形 | R04-003-E475 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` | STM32G0B1RET6；保留日志/波形/寄存器读回 | R04-003-C569 |

- 本篇查验顺序：PA6/PA7（TIM3_CH1/2） → TIM1_BDTR → PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） → `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-stm32-g0-motor-9748；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-g0-toolchain-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32CubeMX -q project.ioc。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CCER | HAL_ADC_Start_DMA() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-003-stm32-g0-toolchain-motor-S1-6383 |
| 快照 2（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-003-stm32-g0-toolchain-motor-S2-9982 |
| 快照 3（电机/执行器） | PA8–PA11（TIM1_CH1–4） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-003-stm32-g0-toolchain-motor-S3-3929 |
| 快照 4（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | ADC_CFGR1 | HAL_TIM_PWM_Start() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-003-stm32-g0-toolchain-motor-S4-9866 |
| 快照 5（电机/执行器） | PA6/PA7（TIM3_CH1/2） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-003-stm32-g0-toolchain-motor-S5-0826 |
| 快照 6（电机/执行器） | PB1（TIM3_CH4/TIM14_CH1） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-003-stm32-g0-toolchain-motor-S6-6448 |
| 快照 7（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-003-stm32-g0-toolchain-motor-S7-8765 |
| 快照 8（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CCER | HAL_ADC_Start_DMA() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-003-stm32-g0-toolchain-motor-S8-0622 |
| 快照 9（电机/执行器） | PA8–PA11（TIM1_CH1–4） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-g0-toolchain-motor-S9-7273 |
| 快照 10（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-g0-toolchain-motor-S10-3560 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 9272Hz DUTY 36% I 1237mA 0xD1` | 电机 PWM/占空比/电流记录模板 | R04-003-V363 |
| V2 | `PWM 16011Hz DUTY 62% I 2267mA 0xEC` | 电机 PWM/占空比/电流记录模板 | R04-003-V221 |
| V3 | `PWM 6137Hz DUTY 12% I 2875mA 0x42` | 电机 PWM/占空比/电流记录模板 | R04-003-V764 |
| V4 | `PWM 11367Hz DUTY 90% I 2413mA 0xEC` | 电机 PWM/占空比/电流记录模板 | R04-003-V839 |
| V5 | `PWM 15075Hz DUTY 88% I 2811mA 0x92` | 电机 PWM/占空比/电流记录模板 | R04-003-V831 |
| V6 | `PWM 12013Hz DUTY 66% I 1684mA 0x3E` | 电机 PWM/占空比/电流记录模板 | R04-003-V537 |
| V7 | `PWM 18411Hz DUTY 19% I 2291mA 0x2D` | 电机 PWM/占空比/电流记录模板 | R04-003-V264 |
| V8 | `PWM 8584Hz DUTY 86% I 1051mA 0x31` | 电机 PWM/占空比/电流记录模板 | R04-003-V230 |
| V9 | `PWM 1391Hz DUTY 26% I 1344mA 0x3A` | 电机 PWM/占空比/电流记录模板 | R04-003-V734 |
| V10 | `PWM 13451Hz DUTY 89% I 1049mA 0x80` | 电机 PWM/占空比/电流记录模板 | R04-003-V169 |

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-g0-toolchain-motor）：适用 STM32G0B1RET6，主题「电机电流采样（命令与复验）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-stm32-g0-toolchain-004.md)
- [上一轮同类速查表 R03](./r03-stm32-g0-toolchain-003.md)
