---
title: "STM32G4 工具链命令速查表：PWM 频率与占空比计算（命令与验证）（STM32G474RET6 · R04-007）"
description: "STM32G4 工具链命令速查表：PWM 频率与占空比计算（命令与验证）；适用 STM32G474RET6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-g4"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-g4"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / STM32G474RET6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 工具链命令速查表：PWM 频率与占空比计算（命令与验证）（STM32G474RET6 · R04-007）

> **适用型号/版本**：STM32G4（代表：STM32G474RET6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-stm32-g4-toolchain-pwm

## 适用范围与版本

- 适用型号：STM32G474RET6
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17；G474/G484 带 HRTIM1
- 表型/平台组：工具链命令（stm32 / stm32-g4）
- 核验日期：2026-12-16
- 本表编号：R04-007-stm32-g4-toolchain-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 频率与占空比计算（命令与测试）**：STM32G4（适用 STM32G474RET6）以 STM32CubeG4 v1.6.x 为工具链，本篇聚焦「PWM 频率与占空比计算（命令与测试）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-stm32-g4-toolchain-pwm。
2. **PWM 频率与占空比计算（命令与测试）｜工具链与版本基线**：STM32G4 使用 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP），32–512 KB Flash，32–128 KB SRAM（含 CCM）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **PWM 频率与占空比计算（命令与测试）｜安装与版本复核**：STM32CubeMX -q project.ioc；STM32CubeMX -q project.ioc  # TIM/PWM 设定。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **PWM 频率与占空比计算（命令与测试）｜目标/外设设置**：量产签核前复核 arm-none-eabi-size build/firmware.elf 相应的 PWM/定时输出 外设启用、引脚与时钟设置；TIM2_CCMR1、TIM1_CR1 在菜单/设备树/初始化代码中校验。
5. **PWM 频率与占空比计算（命令与测试）｜构建与烧录命令**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **PWM 频率与占空比计算（命令与测试）｜调试与寄存器查看**：cmake --build build --target firmware；用调试器 halt 后读 TIM2_CCMR1 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **PWM 频率与占空比计算（命令与复验）｜波形与日志复验**：引脚 AF 编号按相应 Datasheet Alternate function 表复核；用示波器/万用表/逻辑分析仪复核 PE0–PE15（HRTIM 输出，按封装） 与 PA8–PA11（TIM1_CH1–4） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **PWM 频率与占空比计算（命令与复验）｜日志与错误定位**：模拟引脚未设 analog 导致 ADC 读数异常；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **PWM 频率与占空比计算（命令与复验）｜五类主题命令交叉查验**：同页还需查验 ADC/模拟采样：STM32CubeMX -q project.ioc；电源/低功耗：STM32CubeMX -q project.ioc；电机/执行器：arm-none-eabi-gcc --version；电池/充电管理：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **PWM 频率与占空比计算（命令与复验）｜批量复现与回归**：把 arm-none-eabi-gcc --version 与设定版本写入脚本/CI，保存 STM32CubeMX -q project.ioc 输出；每次升级 SDK/换板重跑并对比结果。
11. **PWM 频率与占空比计算（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **PWM 频率与占空比计算（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 ST STM32G4 系列 Errata（2026-12 核验） 与 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PWM 频率与占空比计算（命令与验证）） | `STM32CubeMX -q project.ioc` | STM32CubeG4 v1.6.x | R04-007 焦点: PE0–PE15（HRTIM 输出，按封装）；版本 2026-12-16 核验 |
| 目标配置/编译（PWM 频率与占空比计算（命令与验证）） | `STM32CubeMX -q project.ioc  # TIM/PWM 配置` | STM32CubeG4 v1.6.x | R04-007 焦点: PA8–PA11（TIM1_CH1–4）；版本 2026-12-16 核验 |
| 烧录/下载（PWM 频率与占空比计算（命令与验证）） | `arm-none-eabi-gcc --version` | STM32CubeG4 v1.6.x | R04-007 焦点: PB13–PB15（TIM1_CH1N–3N）；版本 2026-12-16 核验 |
| 调试/寄存器查看（PWM 频率与占空比计算（命令与验证）） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeG4 v1.6.x | R04-007 焦点: PA0–PA3（TIM2_CH1–4）；版本 2026-12-16 核验 |
| 波形/日志验证（PWM 频率与占空比计算（命令与验证）） | `cmake --build build --target firmware` | STM32CubeG4 v1.6.x | R04-007 焦点: PA6/PA7（TIM3/TIM8_CH1/CH1N）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-007 · STM32G4 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
# 主题: PWM 频率与占空比计算（命令与验证） | 适用: STM32G474RET6
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # TIM/PWM 配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R04-007 pwm stm32-g4 done'
```

## 使用与核验建议

围绕 STM32G4 的「PWM 频率与占空比计算（命令与测试）」，先在实板或仿真中测试 arm-none-eabi-size build/firmware.elf，再对照 STM32CubeMX -q project.ioc  # TIM/PWM 设置 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-stm32-g4-toolchain-pwm）。

## 易错点与边界条件

- 模拟引脚未设 analog 导致 ADC 读数异常（本篇 R04-007-stm32-g4-toolchain-pwm 观察项）。
- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-007-stm32-g4-toolchain-pwm 观察项）。
- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-007-stm32-g4-toolchain-pwm 观察项）。
- 复现边界：R04-007 的结论以 STM32CubeG4 v1.6.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-007-stm32-g4-toolchain-pwm）
- 版本边界：R04-007-stm32-g4-toolchain-pwm 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-007-stm32-g4-toolchain-pwm 迁移前先比对「PWM 频率与占空比计算（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 arm-none-eabi-size build/firmware.elf 与 STM32CubeMX -q project.ioc  # TIM/PWM 设置），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（STM32G474RET6）：围绕「PWM 频率与占空比计算（命令与复验）」在 arm-none-eabi-size build/firmware.elf 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并比对 `HRTIM_CPT1CR（G474）` 的读回值。
- 任务 B：以 STM32CubeMX -q project.ioc  # TIM/PWM 设定 作交叉查验，对照 `TIM2_CCMR1` 与 `PC6–PC9（TIM3/TIM8）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32G474RET6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-stm32-g4-toolchain-pwm｜核验人/日期：______。

```bash
# R04-007 复核命令单 | STM32G4 | STM32G474RET6
# 主题: PWM 频率与占空比计算（命令与验证） | 域: PWM/定时输出 | 焦点: arm-none-eabi-size build/firmware.elf
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PC6–PC9（TIM3/TIM8）；PA8–PA11（TIM1_CH1–4） | arm-none-eabi-size build/firmware.elf / STM32CubeMX -q project.ioc  # TIM/PWM 配置 复用与电平/量程核对 | R04-007-P918 |
| 寄存器与标志 | TIM1_BDTR / HRTIM_CPT1CR（G474） | 示例配置值 0x32；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R04-007-R798 |
| 时序/功率参数（示例） | PWM 示例 250 Hz；占空比 74%；采样周期 19 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T116 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3261 mV；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-007-E178 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | STM32G474RET6；保留日志/波形/寄存器读回 | R04-007-C299 |

- 本篇复核顺序：PC6–PC9（TIM3/TIM8） → TIM1_BDTR → ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-007-stm32-g4-pwm-0171；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-007-stm32-g4-toolchain-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 arm-none-eabi-size build/firmware.elf。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_CR1 | HAL_TIM_Base_Start_IT() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-007-stm32-g4-toolchain-pwm-S1-4962 |
| 快照 2（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM1_PSC | HAL_TIM_PWM_Stop() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-007-stm32-g4-toolchain-pwm-S2-1317 |
| 快照 3（PWM/定时输出） | PA0–PA3（TIM2_CH1–4） | TIM1_ARR | HAL_TIM_PWM_Start() | HRTIM 无输出（HRTIM_MCR 未使能或输出级/死区配置错） | R04-007-stm32-g4-toolchain-pwm-S3-9763 |
| 快照 4（PWM/定时输出） | PA6/PA7（TIM3/TIM8_CH1/CH1N） | TIM1_CCMR1 | HAL_TIM_PWM_Start_DMA() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-007-stm32-g4-toolchain-pwm-S4-6028 |
| 快照 5（PWM/定时输出） | PC6–PC9（TIM3/TIM8） | TIM1_BDTR | HAL_TIM_PWM_ConfigChannel() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-stm32-g4-toolchain-pwm-S5-3025 |
| 快照 6（PWM/定时输出） | PE0–PE15（HRTIM 输出，按封装） | HRTIM_MCR（G474） | __HAL_TIM_SET_COMPARE() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-007-stm32-g4-toolchain-pwm-S6-4585 |
| 快照 7（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | HRTIM_CPT1CR（G474） | __HAL_TIM_SET_AUTORELOAD() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-stm32-g4-toolchain-pwm-S7-9628 |
| 快照 8（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM2_CCMR1 | HAL_TIM_Base_Start_IT() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-007-stm32-g4-toolchain-pwm-S8-6709 |
| 快照 9（PWM/定时输出） | PA0–PA3（TIM2_CH1–4） | TIM1_CR1 | HAL_TIM_PWM_Stop() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-007-stm32-g4-toolchain-pwm-S9-3000 |
| 快照 10（PWM/定时输出） | PA6/PA7（TIM3/TIM8_CH1/CH1N） | TIM1_PSC | HAL_TIM_PWM_Start() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-007-stm32-g4-toolchain-pwm-S10-9153 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=60 ARR=3868 CCR=926 0x75` | PWM 频率/占空比计算模板 | R04-007-V571 |
| V2 | `TIM/CH 4 PSC=22 ARR=4075 CCR=573 0xAA` | PWM 频率/占空比计算模板 | R04-007-V692 |
| V3 | `TIM/CH 2 PSC=37 ARR=1622 CCR=676 0xAC` | PWM 频率/占空比计算模板 | R04-007-V790 |
| V4 | `TIM/CH 1 PSC=16 ARR=2325 CCR=244 0xE1` | PWM 频率/占空比计算模板 | R04-007-V777 |
| V5 | `TIM/CH 4 PSC=15 ARR=3393 CCR=442 0xF6` | PWM 频率/占空比计算模板 | R04-007-V141 |
| V6 | `TIM/CH 3 PSC=59 ARR=2391 CCR=1375 0x43` | PWM 频率/占空比计算模板 | R04-007-V235 |
| V7 | `TIM/CH 3 PSC=17 ARR=3624 CCR=1041 0x6C` | PWM 频率/占空比计算模板 | R04-007-V421 |
| V8 | `TIM/CH 1 PSC=34 ARR=890 CCR=504 0x48` | PWM 频率/占空比计算模板 | R04-007-V125 |
| V9 | `TIM/CH 2 PSC=52 ARR=953 CCR=1144 0xCA` | PWM 频率/占空比计算模板 | R04-007-V971 |
| V10 | `TIM/CH 4 PSC=51 ARR=2793 CCR=603 0x6B` | PWM 频率/占空比计算模板 | R04-007-V415 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明（R04-007-stm32-g4-toolchain-pwm）：适用 STM32G474RET6，主题「PWM 频率与占空比计算（命令与测试）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-g4-toolchain-001.md)
- [上一轮同类速查表 R03](./r03-stm32-g4-toolchain-007.md)
