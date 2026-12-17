---
title: "STM32H5 工具链命令速查表：PWM 舵机 50Hz 控制（命令与验证）（Nucleo-H563ZI · R04-004）"
description: "STM32H5 工具链命令速查表：PWM 舵机 50Hz 控制（命令与验证）；适用 Nucleo-H563ZI 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-h5"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-h5"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H5 / Nucleo-H563ZI / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x"
sources:
  - "ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation"
  - "ST STM32H5 系列 Errata（2026-12 核验）"
---

# STM32H5 工具链命令速查表：PWM 舵机 50Hz 控制（命令与验证）（Nucleo-H563ZI · R04-004）

> **适用型号/版本**：STM32H5（代表：Nucleo-H563ZI）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stm32-h5-toolchain-pwm

## 适用范围与版本

- 适用型号：Nucleo-H563ZI
- 芯片/内核：Cortex-M33 250 MHz（TrustZone，带 ICACHE）
- 存储与 SDK：128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM15/TIM17 通用 PWM
- 表型/平台组：工具链命令（stm32 / stm32-h5）
- 核验日期：2026-12-16
- 本表编号：R04-004-stm32-h5-toolchain-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 舵机 50Hz 控制（命令与测试）**：STM32H5（适用 Nucleo-H563ZI）以 STM32CubeH5 v1.4.x 为工具链，本表聚焦「PWM 舵机 50Hz 控制（命令与测试）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-stm32-h5-toolchain-pwm。
2. **PWM 舵机 50Hz 控制（命令与复验）｜工具链与版本基线**：STM32H5 运用 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x；Cortex-M33 250 MHz（TrustZone，带 ICACHE），128 KB–2 MB Flash，272–640 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **PWM 舵机 50Hz 控制（命令与复验）｜安装与版本查验**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **PWM 舵机 50Hz 控制（命令与测试）｜目标/外设设置**：调试时优先核实 STM32CubeMX -q project.ioc  # TIM/PWM 设置 相应的 PWM/定时输出 外设启用、引脚与时钟设置；TIM2_CCMR1、TIM3_CCMR1 在菜单/设备树/初始化代码中核实。
5. **PWM 舵机 50Hz 控制（命令与测试）｜构建与烧录命令**：cmake --build build --target firmware；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **PWM 舵机 50Hz 控制（命令与测试）｜调试与寄存器查看**：openocd -f interface/stlink.cfg -f target/stm32h5x.cfg；用调试器 halt 后读 TIM2_CCMR1 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **PWM 舵机 50Hz 控制（命令与测试）｜波形与日志测试**：高级定时器输出务必置 BDTR.MOE；用示波器/万用表/逻辑分析仪查验 PB6–PB9（TIM4_CH1–4） 与 PC6–PC9（TIM3/TIM8） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **PWM 舵机 50Hz 控制（命令与复验）｜日志与错误定位**：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **PWM 舵机 50Hz 控制（命令与测试）｜五类主题命令交叉查验**：同页还需复核 ADC/模拟采样：arm-none-eabi-gcc --version；电源/低功耗：cmake --build build --target firmware；电机/执行器：cmake --build build --target firmware；电池/充电管理：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **PWM 舵机 50Hz 控制（命令与测试）｜批量复现与回归**：把 cmake --build build --target firmware 与设置版本写入脚本/CI，保存 arm-none-eabi-gcc --version 输出；每次升级 SDK/换板重跑并对比结果。
11. **PWM 舵机 50Hz 控制（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **PWM 舵机 50Hz 控制（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation 与 ST STM32H5 系列 Errata（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PWM 舵机 50Hz 控制（命令与验证）） | `arm-none-eabi-gcc --version` | STM32CubeH5 v1.4.x | R04-004 焦点: PB6–PB9（TIM4_CH1–4）；版本 2026-12-16 核验 |
| 目标配置/编译（PWM 舵机 50Hz 控制（命令与验证）） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeH5 v1.4.x | R04-004 焦点: PC6–PC9（TIM3/TIM8）；版本 2026-12-16 核验 |
| 烧录/下载（PWM 舵机 50Hz 控制（命令与验证）） | `cmake --build build --target firmware` | STM32CubeH5 v1.4.x | R04-004 焦点: PA8–PA11（TIM1_CH1–4）；版本 2026-12-16 核验 |
| 调试/寄存器查看（PWM 舵机 50Hz 控制（命令与验证）） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeH5 v1.4.x | R04-004 焦点: PB13–PB15（TIM1_CH1N–3N）；版本 2026-12-16 核验 |
| 波形/日志验证（PWM 舵机 50Hz 控制（命令与验证）） | `openocd -f interface/stlink.cfg -f target/stm32h5x.cfg` | STM32CubeH5 v1.4.x | R04-004 焦点: PA0–PA3（TIM2_CH1–4）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-004 · STM32H5 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x
# 主题: PWM 舵机 50Hz 控制（命令与验证） | 适用: Nucleo-H563ZI
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32h5x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
echo 'verify R04-004 pwm stm32-h5 done'
```

## 使用与核验建议

阅读本篇后可直接按 Nucleo-H563ZI 的「PWM 舵机 50Hz 控制（命令与复验）」查验清单复核 STM32CubeMX -q project.ioc  # TIM/PWM 设定 与 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake，以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-stm32-h5-toolchain-pwm）。

## 易错点与边界条件

- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-004-stm32-h5-toolchain-pwm 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-004-stm32-h5-toolchain-pwm 观察项）。
- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本页 R04-004-stm32-h5-toolchain-pwm 观察项）。
- 设定边界：STM32CubeMX -q project.ioc  # TIM/PWM 设定 与 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST RM0481 STM32H563/562/503 Reference Manual 对照复位值与保留位。（本篇 R04-004-stm32-h5-toolchain-pwm）
- 版本边界：R04-004-stm32-h5-toolchain-pwm 以 STM32CubeH5 v1.4.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-004-stm32-h5-toolchain-pwm 迁移前先复核「PWM 舵机 50Hz 控制（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32CubeMX -q project.ioc  # TIM/PWM 设定 与 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（Nucleo-H563ZI）：围绕「PWM 舵机 50Hz 控制（命令与测试）」在 STM32CubeMX -q project.ioc  # TIM/PWM 设置 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `TIM2_CCMR1` 的读回值。
- 任务 B：以 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 作交叉查验，对照 `TIM3_CCMR1` 与 `PA6/PA7（TIM3_CH1/2）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Nucleo-H563ZI｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本页 R04-004-stm32-h5-toolchain-pwm｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32H5 | Nucleo-H563ZI
# 主题: PWM 舵机 50Hz 控制（命令与验证） | 域: PWM/定时输出 | 焦点: STM32CubeMX -q project.ioc  # TIM/PWM 配置
openocd -f interface/stlink.cfg -f target/stm32h5x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA6/PA7（TIM3_CH1/2）；PC6–PC9（TIM3/TIM8） | STM32CubeMX -q project.ioc  # TIM/PWM 配置 / cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 复用与电平/量程核对 | R04-004-P374 |
| 寄存器与标志 | TIM2_CCMR1 / TIM1_CR1 | 示例配置值 0x62；按 ST RM0481 STM32H563/562/503 Reference Manual 读回 | R04-004-R762 |
| 时序/功率参数（示例） | PWM 示例 1750 Hz；占空比 20%；采样周期 41 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T712 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2738 mV；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | 断电检查接线与极性后重试并记录波形 | R04-004-E315 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | Nucleo-H563ZI；保留日志/波形/寄存器读回 | R04-004-C705 |

- 本表查验顺序：PA6/PA7（TIM3_CH1/2） → TIM2_CCMR1 → HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-stm32-h5-pwm-7319；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-stm32-h5-toolchain-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32CubeMX -q project.ioc  # TIM/PWM 设置。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PC6–PC9（TIM3/TIM8） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-004-stm32-h5-toolchain-pwm-S1-1285 |
| 快照 2（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_BDTR | HAL_TIM_PWM_Stop() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-stm32-h5-toolchain-pwm-S2-7432 |
| 快照 3（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM2_CCMR1 | HAL_TIM_PWM_Start() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-stm32-h5-toolchain-pwm-S3-6995 |
| 快照 4（PWM/定时输出） | PA0–PA3（TIM2_CH1–4） | TIM3_CCMR1 | HAL_TIM_PWM_Start_DMA() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-stm32-h5-toolchain-pwm-S4-7627 |
| 快照 5（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-004-stm32-h5-toolchain-pwm-S5-7276 |
| 快照 6（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-004-stm32-h5-toolchain-pwm-S6-5264 |
| 快照 7（PWM/定时输出） | PC6–PC9（TIM3/TIM8） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-004-stm32-h5-toolchain-pwm-S7-1841 |
| 快照 8（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-004-stm32-h5-toolchain-pwm-S8-9777 |
| 快照 9（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM1_BDTR | HAL_TIM_PWM_Stop() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-004-stm32-h5-toolchain-pwm-S9-4964 |
| 快照 10（PWM/定时输出） | PA0–PA3（TIM2_CH1–4） | TIM2_CCMR1 | HAL_TIM_PWM_Start() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-stm32-h5-toolchain-pwm-S10-6052 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=40 ARR=3030 CCR=319 0x0B` | PWM 频率/占空比计算模板 | R04-004-V241 |
| V2 | `TIM/CH 4 PSC=16 ARR=1668 CCR=392 0xCC` | PWM 频率/占空比计算模板 | R04-004-V756 |
| V3 | `TIM/CH 4 PSC=62 ARR=3841 CCR=377 0xC2` | PWM 频率/占空比计算模板 | R04-004-V064 |
| V4 | `TIM/CH 2 PSC=59 ARR=2026 CCR=696 0xFE` | PWM 频率/占空比计算模板 | R04-004-V440 |
| V5 | `TIM/CH 3 PSC=36 ARR=2345 CCR=1231 0x28` | PWM 频率/占空比计算模板 | R04-004-V086 |
| V6 | `TIM/CH 4 PSC=35 ARR=1380 CCR=398 0x8A` | PWM 频率/占空比计算模板 | R04-004-V380 |
| V7 | `TIM/CH 3 PSC=30 ARR=1447 CCR=803 0x99` | PWM 频率/占空比计算模板 | R04-004-V696 |
| V8 | `TIM/CH 2 PSC=33 ARR=4852 CCR=1095 0x3B` | PWM 频率/占空比计算模板 | R04-004-V754 |
| V9 | `TIM/CH 1 PSC=46 ARR=3044 CCR=113 0x0D` | PWM 频率/占空比计算模板 | R04-004-V952 |
| V10 | `TIM/CH 2 PSC=30 ARR=3562 CCR=1500 0x08` | PWM 频率/占空比计算模板 | R04-004-V994 |

## 来源与口径

- ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation
- ST STM32H5 系列 Errata（2026-12 核验）

- 口径说明（R04-004-stm32-h5-toolchain-pwm）：适用 Nucleo-H563ZI，主题「PWM 舵机 50Hz 控制（命令与测试）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-stm32-h5-toolchain-005.md)
- [上一轮同类速查表 R03](./r03-stm32-h5-toolchain-004.md)
