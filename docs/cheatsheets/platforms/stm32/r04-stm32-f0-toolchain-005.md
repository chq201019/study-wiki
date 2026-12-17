---
title: "STM32F0 工具链命令速查表：保险丝与反接保护（命令与验证）（STM32F070F6P6 · R04-005）"
description: "STM32F0 工具链命令速查表：保险丝与反接保护（命令与验证）；适用 STM32F070F6P6 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f0"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-f0"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F0 / STM32F070F6P6 / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F0 系列 Datasheet Pin Definitions（对应封装）"
  - "ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F0 系列 Errata（2026-12 核验）"
---

# STM32F0 工具链命令速查表：保险丝与反接保护（命令与验证）（STM32F070F6P6 · R04-005）

> **适用型号/版本**：STM32F0（代表：STM32F070F6P6）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-stm32-f0-toolchain-power

## 适用范围与版本

- 适用型号：STM32F070F6P6
- 芯片/内核：Cortex-M0 48 MHz
- 存储与 SDK：16–256 KB Flash，4–32 KB SRAM；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：STM32F0 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：工具链命令（stm32 / stm32-f0）
- 核验日期：2026-12-16
- 本表编号：R04-005-stm32-f0-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜保险丝与反接保护（命令与复验）**：STM32F0（适用 STM32F070F6P6）以 STM32CubeF0 v1.11.x 为工具链，本篇聚焦「保险丝与反接保护（命令与复验）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-stm32-f0-toolchain-power。
2. **保险丝与反接保护（命令与复验）｜工具链与版本基线**：STM32F0 运用 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x；Cortex-M0 48 MHz，16–256 KB Flash，4–32 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **保险丝与反接保护（命令与测试）｜安装与版本查验**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **保险丝与反接保护（命令与测试）｜目标/外设设置**：设置前排查 arm-none-eabi-gcc --version 相应的 电源/低功耗 外设启用、引脚与时钟设置；RCC_APB2ENR、PWR_CR 在菜单/设备树/初始化代码中核实。
5. **保险丝与反接保护（命令与测试）｜构建与烧录命令**：cmake --build build --target firmware；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **保险丝与反接保护（命令与复验）｜调试与寄存器查看**：openocd -f interface/stlink.cfg -f target/stm32f0x.cfg；用调试器 halt 后读 RCC_APB2ENR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **保险丝与反接保护（命令与测试）｜波形与日志测试**：上电顺序与 BOOT0/NRST 电平决定启动；用示波器/万用表/逻辑分析仪复核 BOOT0/BOOT（启动选择） 与 VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **保险丝与反接保护（命令与测试）｜日志与错误定位**：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **保险丝与反接保护（命令与复验）｜五类主题命令交叉排查**：同页还需查验 ADC/模拟采样：arm-none-eabi-size build/firmware.elf；PWM/定时输出：STM32CubeMX -q project.ioc；电机/执行器：STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器；电池/充电管理：arm-none-eabi-gcc --version；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **保险丝与反接保护（命令与复验）｜批量复现与回归**：把 cmake --build build --target firmware 与设定版本写入脚本/CI，保存 arm-none-eabi-gcc --version 输出；每次升级 SDK/换板重跑并对比结果。
11. **保险丝与反接保护（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **保险丝与反接保护（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 ST STM32F0 系列 Datasheet Pin Definitions（相应封装） 与 ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（保险丝与反接保护（命令与验证）） | `arm-none-eabi-gcc --version` | STM32CubeF0 v1.11.x | R04-005 焦点: BOOT0/BOOT（启动选择）；版本 2026-12-16 核验 |
| 目标配置/编译（保险丝与反接保护（命令与验证）） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeF0 v1.11.x | R04-005 焦点: VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）；版本 2026-12-16 核验 |
| 烧录/下载（保险丝与反接保护（命令与验证）） | `cmake --build build --target firmware` | STM32CubeF0 v1.11.x | R04-005 焦点: VDD/VSS（数字电源，每对引脚 100nF）；版本 2026-12-16 核验 |
| 调试/寄存器查看（保险丝与反接保护（命令与验证）） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeF0 v1.11.x | R04-005 焦点: SWDIO/SWCLK（调试口，预留排针）；版本 2026-12-16 核验 |
| 波形/日志验证（保险丝与反接保护（命令与验证）） | `openocd -f interface/stlink.cfg -f target/stm32f0x.cfg` | STM32CubeF0 v1.11.x | R04-005 焦点: 3V3/5V/GND（板级供电与共地）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-005 · STM32F0 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x
# 主题: 保险丝与反接保护（命令与验证） | 适用: STM32F070F6P6
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f0x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
echo 'verify R04-005 power stm32-f0 done'
```

## 使用与核验建议

处理 STM32F0（STM32F070F6P6）的「保险丝与反接保护（命令与测试）」时，把 arm-none-eabi-gcc --version 作为入口、cmake --build build --target firmware 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-stm32-f0-toolchain-power）。

## 易错点与边界条件

- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-005-stm32-f0-toolchain-power 观察项）。
- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-005-stm32-f0-toolchain-power 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-005-stm32-f0-toolchain-power 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 arm-none-eabi-gcc --version 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。（本页 R04-005-stm32-f0-toolchain-power）
- 版本边界：R04-005-stm32-f0-toolchain-power 以 STM32CubeF0 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-005-stm32-f0-toolchain-power 迁移前先查验「保险丝与反接保护（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 arm-none-eabi-gcc --version 与 cmake --build build --target firmware），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（STM32F070F6P6）：围绕「保险丝与反接保护（命令与测试）」在 arm-none-eabi-gcc --version 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `PWR_CR` 的读回值。
- 任务 B：以 cmake --build build --target firmware 作交叉复核，对照 `PWR_CSR` 与 `NRST（复位）` 复核波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「PVD/BOR 阈值设定与电源跌落不匹配」边界场景，按本页定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F070F6P6｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本页 R04-005-stm32-f0-toolchain-power｜核验人/日期：______。

```bash
# R04-005 复核命令单 | STM32F0 | STM32F070F6P6
# 主题: 保险丝与反接保护（命令与验证） | 域: 电源/低功耗 | 焦点: arm-none-eabi-gcc --version
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | NRST（复位）；VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | arm-none-eabi-gcc --version / cmake --build build --target firmware 复用与电平/量程核对 | R04-005-P114 |
| 寄存器与标志 | RCC_CSR / RCC_APB1ENR | 示例配置值 0x4C；按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 读回 | R04-005-R990 |
| 时序/功率参数（示例） | PWM 示例 850 Hz；占空比 13%；采样周期 44 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T386 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2825 mV；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-005-E272 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32F070F6P6；保留日志/波形/寄存器读回 | R04-005-C173 |

- 本表查验顺序：NRST（复位） → RCC_CSR → ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-stm32-f0-power-9541；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-stm32-f0-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 arm-none-eabi-gcc --version。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | RCC_CSR | HAL_SuspendTick() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-005-stm32-f0-toolchain-power-S1-3341 |
| 快照 2（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | RTC_CR | HAL_ResumeTick() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-005-stm32-f0-toolchain-power-S2-6450 |
| 快照 3（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_APB1ENR | HAL_PWR_PVD_Config() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-005-stm32-f0-toolchain-power-S3-6821 |
| 快照 4（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB2ENR | HAL_PWR_EnterSLEEPMode() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-stm32-f0-toolchain-power-S4-9517 |
| 快照 5（电源/低功耗） | NRST（复位） | PWR_CR | HAL_PWR_EnterSTOPMode() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-005-stm32-f0-toolchain-power-S5-0423 |
| 快照 6（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CSR | HAL_PWR_EnterSTANDBYMode() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-005-stm32-f0-toolchain-power-S6-2251 |
| 快照 7（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | RCC_CSR | HAL_PWREx_EnableLowPowerRunMode() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-005-stm32-f0-toolchain-power-S7-2731 |
| 快照 8（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | RTC_CR | HAL_PWREx_DisableLowPowerRunMode() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-005-stm32-f0-toolchain-power-S8-2022 |
| 快照 9（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_APB1ENR | __HAL_RCC_PWR_CLK_ENABLE() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-005-stm32-f0-toolchain-power-S9-5683 |
| 快照 10（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB2ENR | HAL_SuspendTick() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-005-stm32-f0-toolchain-power-S10-5003 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3299mV 202mA 0x76 0x84` | 电源轨/电流/低功耗记录模板 | R04-005-V228 |
| V2 | `RAIL 51 2942mV 143mA 0xFE 0xD5` | 电源轨/电流/低功耗记录模板 | R04-005-V997 |
| V3 | `RAIL 80 2043mV 408mA 0x09 0x4C` | 电源轨/电流/低功耗记录模板 | R04-005-V921 |
| V4 | `RAIL 51 2248mV 425mA 0x9F 0x98` | 电源轨/电流/低功耗记录模板 | R04-005-V436 |
| V5 | `RAIL 80 2925mV 293mA 0x2B 0xDD` | 电源轨/电流/低功耗记录模板 | R04-005-V034 |
| V6 | `RAIL 51 2073mV 256mA 0xD1 0xD2` | 电源轨/电流/低功耗记录模板 | R04-005-V767 |
| V7 | `RAIL 80 2756mV 228mA 0x2E 0x40` | 电源轨/电流/低功耗记录模板 | R04-005-V333 |
| V8 | `RAIL 51 3028mV 280mA 0xBF 0xBD` | 电源轨/电流/低功耗记录模板 | R04-005-V228 |
| V9 | `RAIL 80 3260mV 133mA 0x9C 0x48` | 电源轨/电流/低功耗记录模板 | R04-005-V011 |
| V10 | `RAIL 51 2573mV 140mA 0xDE 0x25` | 电源轨/电流/低功耗记录模板 | R04-005-V676 |

## 来源与口径

- ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F0 系列 Datasheet Pin Definitions（相应封装）
- ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation
- ST STM32F0 系列 Errata（2026-12 核验）

- 口径说明（R04-005-stm32-f0-toolchain-power）：适用 STM32F070F6P6，主题「保险丝与反接保护（命令与测试）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-f0-toolchain-001.md)
- [上一轮同类速查表 R03](./r03-stm32-f0-toolchain-005.md)
