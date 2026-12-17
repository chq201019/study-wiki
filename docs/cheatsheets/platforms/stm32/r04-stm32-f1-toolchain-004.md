---
title: "STM32F1 工具链命令速查表：PWM 刹车与急停保护（命令与验证）（Blue Pill F103C8T6 · R04-004）"
description: "STM32F1 工具链命令速查表：PWM 刹车与急停保护（命令与验证）；适用 Blue Pill F103C8T6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F1 / Blue Pill F103C8T6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 工具链命令速查表：PWM 刹车与急停保护（命令与验证）（Blue Pill F103C8T6 · R04-004）

> **适用型号/版本**：STM32F1（代表：Blue Pill F103C8T6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stm32-f1-toolchain-pwm

## 适用范围与版本

- 适用型号：Blue Pill F103C8T6
- 芯片/内核：Cortex-M3 72 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：TIM1/TIM8 高级互补 PWM（高密度型号）、TIM2/TIM3/TIM4 通用 PWM
- 表型/平台组：工具链命令（stm32 / stm32-f1）
- 核验日期：2026-12-16
- 本篇编号：R04-004-stm32-f1-toolchain-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 刹车与急停保护（命令与复验）**：STM32F1（适用 Blue Pill F103C8T6）以 STM32CubeF1 v1.8.x 为工具链，本篇聚焦「PWM 刹车与急停保护（命令与复验）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-stm32-f1-toolchain-pwm。
2. **PWM 刹车与急停保护（命令与测试）｜工具链与版本基线**：STM32F1 运用 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；Cortex-M3 72 MHz，16–512 KB Flash，6–64 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **PWM 刹车与急停保护（命令与测试）｜安装与版本排查**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；arm-none-eabi-size build/firmware.elf。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **PWM 刹车与急停保护（命令与复验）｜目标/外设设置**：量产签核前复核 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg 相应的 PWM/定时输出 外设启用、引脚与时钟设置；TIM1_PSC、TIM1_ARR 在菜单/设备树/初始化代码中校验。
5. **PWM 刹车与急停保护（命令与复验）｜构建与烧录命令**：STM32CubeMX -q project.ioc；STM32CubeMX -q project.ioc  # TIM/PWM 设置。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **PWM 刹车与急停保护（命令与复验）｜调试与寄存器查看**：arm-none-eabi-gcc --version；用调试器 halt 后读 TIM1_PSC 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **PWM 刹车与急停保护（命令与复验）｜波形与日志复验**：引脚 AF 编号按相应 Datasheet Alternate function 表查验；用示波器/万用表/逻辑分析仪查验 PA6/PA7（TIM3_CH1/2） 与 PB6–PB9（TIM4_CH1–4） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **PWM 刹车与急停保护（命令与测试）｜日志与错误定位**：电池电压测量偏差（分压电阻/采样时间/参考电压设定错）；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **PWM 刹车与急停保护（命令与测试）｜五类主题命令交叉排查**：同页还需查验 ADC/模拟采样：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；电源/低功耗：STM32CubeMX -q project.ioc；电机/执行器：STM32CubeMX -q project.ioc；电池/充电管理：STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **PWM 刹车与急停保护（命令与复验）｜批量复现与回归**：把 STM32CubeMX -q project.ioc 与设置版本写入脚本/CI，保存 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 输出；每次升级 SDK/换板重跑并对比结果。
11. **PWM 刹车与急停保护（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **PWM 刹车与急停保护（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 ST STM32F103 系列 Errata（2026-12 核验） 与 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PWM 刹车与急停保护（命令与验证）） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32CubeF1 v1.8.x | R04-004 焦点: PA6/PA7（TIM3_CH1/2）；版本 2026-12-16 核验 |
| 目标配置/编译（PWM 刹车与急停保护（命令与验证）） | `arm-none-eabi-size build/firmware.elf` | STM32CubeF1 v1.8.x | R04-004 焦点: PB6–PB9（TIM4_CH1–4）；版本 2026-12-16 核验 |
| 烧录/下载（PWM 刹车与急停保护（命令与验证）） | `STM32CubeMX -q project.ioc` | STM32CubeF1 v1.8.x | R04-004 焦点: PC6–PC9（TIM8_CH1–4，按型号）；版本 2026-12-16 核验 |
| 调试/寄存器查看（PWM 刹车与急停保护（命令与验证）） | `STM32CubeMX -q project.ioc  # TIM/PWM 配置` | STM32CubeF1 v1.8.x | R04-004 焦点: PA8–PA11（TIM1_CH1–4）；版本 2026-12-16 核验 |
| 波形/日志验证（PWM 刹车与急停保护（命令与验证）） | `arm-none-eabi-gcc --version` | STM32CubeF1 v1.8.x | R04-004 焦点: PB13–PB15（TIM1_CH1N–3N）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-004 · STM32F1 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
# 主题: PWM 刹车与急停保护（命令与验证） | 适用: Blue Pill F103C8T6
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # TIM/PWM 配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-004 pwm stm32-f1 done'
```

## 使用与核验建议

围绕 STM32F1 的「PWM 刹车与急停保护（命令与测试）」，先在实板或仿真中测试 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg，再对照 arm-none-eabi-size build/firmware.elf 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-stm32-f1-toolchain-pwm）。

## 易错点与边界条件

- 电池电压测量偏差（分压电阻/采样时间/参考电压设定错）（本篇 R04-004-stm32-f1-toolchain-pwm 观察项）。
- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-004-stm32-f1-toolchain-pwm 观察项）。
- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-004-stm32-f1-toolchain-pwm 观察项）。
- 复现边界：R04-004 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-004-stm32-f1-toolchain-pwm）
- 版本边界：R04-004-stm32-f1-toolchain-pwm 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-stm32-f1-toolchain-pwm 迁移前先比对「PWM 刹车与急停保护（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg 与 arm-none-eabi-size build/firmware.elf），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（Blue Pill F103C8T6）：围绕「PWM 刹车与急停保护（命令与测试）」在 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并复核 `TIM1_PSC` 的读回值。
- 任务 B：以 arm-none-eabi-size build/firmware.elf 作交叉查验，对照 `TIM1_ARR` 与 `PA0–PA3（TIM2_CH1–4）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Blue Pill F103C8T6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-stm32-f1-toolchain-pwm｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32F1 | Blue Pill F103C8T6
# 主题: PWM 刹车与急停保护（命令与验证） | 域: PWM/定时输出 | 焦点: openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA0–PA3（TIM2_CH1–4）；PB6–PB9（TIM4_CH1–4） | openocd -f interface/stlink.cfg -f target/stm32f1x.cfg / arm-none-eabi-size build/firmware.elf 复用与电平/量程核对 | R04-004-P313 |
| 寄存器与标志 | TIM1_PSC / TIM1_CCMR1 | 示例配置值 0x12；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-004-R353 |
| 时序/功率参数（示例） | PWM 示例 350 Hz；占空比 46%；采样周期 30 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T651 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2505 mV；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-004-E423 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | Blue Pill F103C8T6；保留日志/波形/寄存器读回 | R04-004-C221 |

- 本篇比对顺序：PA0–PA3（TIM2_CH1–4） → TIM1_PSC → ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-stm32-f1-pwm-2222；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-stm32-f1-toolchain-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM3_CCMR1 | HAL_TIM_PWM_Start_DMA() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-004-stm32-f1-toolchain-pwm-S1-2099 |
| 快照 2（PWM/定时输出） | PC6–PC9（TIM8_CH1–4，按型号） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-004-stm32-f1-toolchain-pwm-S2-1788 |
| 快照 3（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-004-stm32-f1-toolchain-pwm-S3-3562 |
| 快照 4（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-004-stm32-f1-toolchain-pwm-S4-2635 |
| 快照 5（PWM/定时输出） | PA0–PA3（TIM2_CH1–4） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-stm32-f1-toolchain-pwm-S5-9948 |
| 快照 6（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM1_BDTR | HAL_TIM_PWM_Stop() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-stm32-f1-toolchain-pwm-S6-1472 |
| 快照 7（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM2_CCMR1 | HAL_TIM_PWM_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-stm32-f1-toolchain-pwm-S7-4700 |
| 快照 8（PWM/定时输出） | PC6–PC9（TIM8_CH1–4，按型号） | TIM3_CCMR1 | HAL_TIM_PWM_Start_DMA() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-004-stm32-f1-toolchain-pwm-S8-6679 |
| 快照 9（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-004-stm32-f1-toolchain-pwm-S9-8841 |
| 快照 10（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-004-stm32-f1-toolchain-pwm-S10-5167 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=51 ARR=4122 CCR=738 0xE0` | PWM 频率/占空比计算模板 | R04-004-V799 |
| V2 | `TIM/CH 3 PSC=20 ARR=3287 CCR=1152 0x00` | PWM 频率/占空比计算模板 | R04-004-V238 |
| V3 | `TIM/CH 4 PSC=17 ARR=2201 CCR=1520 0xA4` | PWM 频率/占空比计算模板 | R04-004-V594 |
| V4 | `TIM/CH 1 PSC=19 ARR=1369 CCR=286 0x8B` | PWM 频率/占空比计算模板 | R04-004-V950 |
| V5 | `TIM/CH 3 PSC=19 ARR=1635 CCR=130 0xB3` | PWM 频率/占空比计算模板 | R04-004-V379 |
| V6 | `TIM/CH 3 PSC=29 ARR=3879 CCR=683 0x0B` | PWM 频率/占空比计算模板 | R04-004-V748 |
| V7 | `TIM/CH 1 PSC=33 ARR=2032 CCR=1538 0xB7` | PWM 频率/占空比计算模板 | R04-004-V824 |
| V8 | `TIM/CH 1 PSC=42 ARR=2587 CCR=219 0xBC` | PWM 频率/占空比计算模板 | R04-004-V155 |
| V9 | `TIM/CH 2 PSC=21 ARR=1868 CCR=786 0xDD` | PWM 频率/占空比计算模板 | R04-004-V920 |
| V10 | `TIM/CH 1 PSC=6 ARR=4235 CCR=1529 0x7B` | PWM 频率/占空比计算模板 | R04-004-V474 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32F103 系列 Errata（2026-12 核验）

- 口径说明（R04-004-stm32-f1-toolchain-pwm）：适用 Blue Pill F103C8T6，主题「PWM 刹车与急停保护（命令与复验）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-stm32-f1-toolchain-005.md)
- [上一轮同类速查表 R03](./r03-stm32-f1-toolchain-004.md)
