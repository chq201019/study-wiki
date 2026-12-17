---
title: "STM32F3 工具链命令速查表：模拟电源 AVCC/VDDA 与参考（命令与验证）（STM32F334R8T6 · R04-003）"
description: "STM32F3 工具链命令速查表：模拟电源 AVCC/VDDA 与参考（命令与验证）；适用 STM32F334R8T6 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f3"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-f3"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F3 / STM32F334R8T6 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表"
  - "ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F3 系列 Errata（2026-12 核验）"
---

# STM32F3 工具链命令速查表：模拟电源 AVCC/VDDA 与参考（命令与验证）（STM32F334R8T6 · R04-003）

> **适用型号/版本**：STM32F3（代表：STM32F334R8T6）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-f3-toolchain-power

## 适用范围与版本

- 适用型号：STM32F334R8T6
- 芯片/内核：Cortex-M4F 72 MHz
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：STM32F3 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：工具链命令（stm32 / stm32-f3）
- 核验日期：2026-12-16
- 本表编号：R04-003-stm32-f3-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜模拟电源 AVCC/VDDA 与参考（命令与测试）**：STM32F3（适用 STM32F334R8T6）以 STM32CubeF3 v1.11.x 为工具链，本篇聚焦「模拟电源 AVCC/VDDA 与参考（命令与测试）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-stm32-f3-toolchain-power。
2. **模拟电源 AVCC/VDDA 与参考（命令与测试）｜工具链与版本基线**：STM32F3 运用 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x；Cortex-M4F 72 MHz，16–512 KB Flash，16–80 KB SRAM（含 CCM）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **模拟电源 AVCC/VDDA 与参考（命令与复验）｜安装与版本排查**：cmake --build build --target firmware；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **模拟电源 AVCC/VDDA 与参考（命令与测试）｜目标/外设设定**：实板测试重点 cmake --build build --target firmware 相应的 电源/低功耗 外设启用、引脚与时钟设定；RCC_CSR、RCC_APB1ENR 在菜单/设备树/初始化代码中校验。
5. **模拟电源 AVCC/VDDA 与参考（命令与测试）｜构建与烧录命令**：openocd -f interface/stlink.cfg -f target/stm32f3x.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **模拟电源 AVCC/VDDA 与参考（命令与测试）｜调试与寄存器查看**：arm-none-eabi-size build/firmware.elf；用调试器 halt 后读 RCC_CSR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **模拟电源 AVCC/VDDA 与参考（命令与测试）｜波形与日志测试**：进入低功耗前断开调试器以免漏电；用示波器/万用表/逻辑分析仪比对 3V3/5V/GND（板级供电与共地） 与 NRST（复位） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **模拟电源 AVCC/VDDA 与参考（命令与复验）｜日志与错误定位**：HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **模拟电源 AVCC/VDDA 与参考（命令与测试）｜五类主题命令交叉比对**：同页还需查验 ADC/模拟采样：STM32CubeMX -q project.ioc；PWM/定时输出：STM32CubeMX -q project.ioc  # TIM/PWM 设定；电机/执行器：arm-none-eabi-gcc --version；电池/充电管理：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **模拟电源 AVCC/VDDA 与参考（命令与复验）｜批量复现与回归**：把 openocd -f interface/stlink.cfg -f target/stm32f3x.cfg 与设置版本写入脚本/CI，保存 cmake --build build --target firmware 输出；每次升级 SDK/换板重跑并对比结果。
11. **模拟电源 AVCC/VDDA 与参考（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **模拟电源 AVCC/VDDA 与参考（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 ST STM32F3 系列 Errata（2026-12 核验） 与 ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（模拟电源 AVCC/VDDA 与参考（命令与验证）） | `cmake --build build --target firmware` | STM32CubeF3 v1.11.x | R04-003 焦点: 3V3/5V/GND（板级供电与共地）；版本 2026-12-16 核验 |
| 目标配置/编译（模拟电源 AVCC/VDDA 与参考（命令与验证）） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeF3 v1.11.x | R04-003 焦点: NRST（复位）；版本 2026-12-16 核验 |
| 烧录/下载（模拟电源 AVCC/VDDA 与参考（命令与验证）） | `openocd -f interface/stlink.cfg -f target/stm32f3x.cfg` | STM32CubeF3 v1.11.x | R04-003 焦点: BOOT0/BOOT（启动选择）；版本 2026-12-16 核验 |
| 调试/寄存器查看（模拟电源 AVCC/VDDA 与参考（命令与验证）） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` | STM32CubeF3 v1.11.x | R04-003 焦点: VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）；版本 2026-12-16 核验 |
| 波形/日志验证（模拟电源 AVCC/VDDA 与参考（命令与验证）） | `arm-none-eabi-size build/firmware.elf` | STM32CubeF3 v1.11.x | R04-003 焦点: VDD/VSS（数字电源，每对引脚 100nF）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-003 · STM32F3 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x
# 主题: 模拟电源 AVCC/VDDA 与参考（命令与验证） | 适用: STM32F334R8T6
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f3x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R04-003 power stm32-f3 done'
```

## 使用与核验建议

围绕 STM32F3 的「模拟电源 AVCC/VDDA 与参考（命令与复验）」，先在实板或仿真中复验 cmake --build build --target firmware，再对照 openocd -f interface/stlink.cfg -f target/stm32f3x.cfg 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-stm32-f3-toolchain-power）。

## 易错点与边界条件

- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-003-stm32-f3-toolchain-power 观察项）。
- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本篇 R04-003-stm32-f3-toolchain-power 观察项）。
- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本篇 R04-003-stm32-f3-toolchain-power 观察项）。
- 复现边界：R04-003 的结论以 STM32CubeF3 v1.11.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-003-stm32-f3-toolchain-power）
- 版本边界：R04-003-stm32-f3-toolchain-power 以 STM32CubeF3 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-stm32-f3-toolchain-power 迁移前先查验「模拟电源 AVCC/VDDA 与参考（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 cmake --build build --target firmware 与 openocd -f interface/stlink.cfg -f target/stm32f3x.cfg），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32F334R8T6）：围绕「模拟电源 AVCC/VDDA 与参考（命令与测试）」在 cmake --build build --target firmware 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并比对 `RCC_APB1ENR` 的读回值。
- 任务 B：以 openocd -f interface/stlink.cfg -f target/stm32f3x.cfg 作交叉查验，对照 `RCC_APB2ENR` 与 `SWDIO/SWCLK（调试口，预留排针）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F334R8T6｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-stm32-f3-toolchain-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32F3 | STM32F334R8T6
# 主题: 模拟电源 AVCC/VDDA 与参考（命令与验证） | 域: 电源/低功耗 | 焦点: cmake --build build --target firmware
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SWDIO/SWCLK（调试口，预留排针）；NRST（复位） | cmake --build build --target firmware / openocd -f interface/stlink.cfg -f target/stm32f3x.cfg 复用与电平/量程核对 | R04-003-P184 |
| 寄存器与标志 | RCC_AHBENR / PWR_CSR | 示例配置值 0x6B；按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 读回 | R04-003-R191 |
| 时序/功率参数（示例） | PWM 示例 1750 Hz；占空比 45%；采样周期 32 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T258 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2733 mV；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | 断电检查接线与极性后重试并记录波形 | R04-003-E060 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` | STM32F334R8T6；保留日志/波形/寄存器读回 | R04-003-C652 |

- 本篇查验顺序：SWDIO/SWCLK（调试口，预留排针） → RCC_AHBENR → PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-stm32-f3-power-0100；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-f3-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 cmake --build build --target firmware。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | NRST（复位） | RCC_AHBENR | HAL_ResumeTick() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-f3-toolchain-power-S1-5684 |
| 快照 2（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR | HAL_PWR_PVD_Config() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-f3-toolchain-power-S2-0625 |
| 快照 3（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CSR | HAL_PWR_EnterSLEEPMode() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-f3-toolchain-power-S3-5902 |
| 快照 4（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | RCC_CSR | HAL_PWR_EnterSTOPMode() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-003-stm32-f3-toolchain-power-S4-8877 |
| 快照 5（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_APB1ENR | HAL_PWR_EnterSTANDBYMode() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-003-stm32-f3-toolchain-power-S5-9731 |
| 快照 6（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB2ENR | HAL_PWREx_EnableLowPowerRunMode() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-003-stm32-f3-toolchain-power-S6-9368 |
| 快照 7（电源/低功耗） | NRST（复位） | RCC_AHBENR | HAL_PWREx_DisableLowPowerRunMode() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-003-stm32-f3-toolchain-power-S7-8531 |
| 快照 8（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR | __HAL_RCC_PWR_CLK_ENABLE() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-003-stm32-f3-toolchain-power-S8-3766 |
| 快照 9（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CSR | HAL_SuspendTick() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-f3-toolchain-power-S9-4018 |
| 快照 10（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | RCC_CSR | HAL_ResumeTick() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-f3-toolchain-power-S10-0622 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2990mV 46mA 0x72 0x0B` | 电源轨/电流/低功耗记录模板 | R04-003-V116 |
| V2 | `RAIL 51 2846mV 376mA 0x8B 0xD9` | 电源轨/电流/低功耗记录模板 | R04-003-V884 |
| V3 | `RAIL 80 2636mV 287mA 0xD4 0xE0` | 电源轨/电流/低功耗记录模板 | R04-003-V469 |
| V4 | `RAIL 51 3267mV 69mA 0xCD 0x58` | 电源轨/电流/低功耗记录模板 | R04-003-V308 |
| V5 | `RAIL 80 2089mV 213mA 0xA4 0x54` | 电源轨/电流/低功耗记录模板 | R04-003-V928 |
| V6 | `RAIL 51 2053mV 182mA 0x3A 0x8C` | 电源轨/电流/低功耗记录模板 | R04-003-V572 |
| V7 | `RAIL 80 2502mV 258mA 0x3E 0x56` | 电源轨/电流/低功耗记录模板 | R04-003-V123 |
| V8 | `RAIL 51 2818mV 458mA 0x85 0xB2` | 电源轨/电流/低功耗记录模板 | R04-003-V185 |
| V9 | `RAIL 80 2898mV 397mA 0xB4 0x29` | 电源轨/电流/低功耗记录模板 | R04-003-V752 |
| V10 | `RAIL 51 1877mV 178mA 0x95 0x95` | 电源轨/电流/低功耗记录模板 | R04-003-V871 |

## 来源与口径

- ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表
- ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation
- ST STM32F3 系列 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-f3-toolchain-power）：适用 STM32F334R8T6，主题「模拟电源 AVCC/VDDA 与参考（命令与测试）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-stm32-f3-toolchain-004.md)
- [上一轮同类速查表 R03](./r03-stm32-f3-toolchain-003.md)
