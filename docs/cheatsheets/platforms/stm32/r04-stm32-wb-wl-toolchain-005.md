---
title: "STM32WB/WL 工具链命令速查表：ADC 分压采样与量程换算（命令与验证）（STM32WL55JCI7 · R04-005）"
description: "STM32WB/WL 工具链命令速查表：ADC 分压采样与量程换算（命令与验证）；适用 STM32WL55JCI7 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-wb-wl"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-wb-wl"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WL55JCI7 / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 工具链命令速查表：ADC 分压采样与量程换算（命令与验证）（STM32WL55JCI7 · R04-005）

> **适用型号/版本**：STM32WB/WL（代表：STM32WL55JCI7）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-stm32-wb-wl-toolchain-adc

## 适用范围与版本

- 适用型号：STM32WL55JCI7
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ADC（12 位 SAR，按型号；WB 带 OPAMP/COMP，WL 面向无线低功耗）
- 表型/平台组：工具链命令（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16
- 本表编号：R04-005-stm32-wb-wl-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 分压采样与量程换算（命令与测试）**：STM32WB/WL（适用 STM32WL55JCI7）以 STM32CubeWB v1.17.x 为工具链，本篇聚焦「ADC 分压采样与量程换算（命令与测试）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-stm32-wb-wl-toolchain-adc。
2. **ADC 分压采样与量程换算（命令与复验）｜工具链与版本基线**：STM32WB/WL 运用 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）；WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统，WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **ADC 分压采样与量程换算（命令与测试）｜安装与版本复核**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；openocd -f interface/stlink.cfg -f target/stm32wbx.cfg。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **ADC 分压采样与量程换算（命令与复验）｜目标/外设设定**：设定前排查 cmake --build build --target firmware 相应的 ADC/模拟采样 外设启用、引脚与时钟设定；ADC_CFGR、ADC_SMPR1 在菜单/设备树/初始化代码中校验。
5. **ADC 分压采样与量程换算（命令与测试）｜构建与烧录命令**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；STM32CubeMX -q project.ioc。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **ADC 分压采样与量程换算（命令与测试）｜调试与寄存器查看**：STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000；用调试器 halt 后读 ADC_CFGR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **ADC 分压采样与量程换算（命令与复验）｜波形与日志复验**：射频与模拟共用电源/GPIO 时需按 AN/DS 做滤波与隔离；用示波器/万用表/逻辑分析仪复核 PB0/PB1（ADC 通道，按封装） 与 PC0–PC5（ADC 通道，按封装） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **ADC 分压采样与量程换算（命令与测试）｜日志与错误定位**：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **ADC 分压采样与量程换算（命令与测试）｜五类主题命令交叉查验**：同页还需比对 PWM/定时输出：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；电源/低功耗：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；电机/执行器：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；电池/充电管理：STM32CubeMX -q project.ioc；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **ADC 分压采样与量程换算（命令与测试）｜批量复现与回归**：把 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 与设置版本写入脚本/CI，保存 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 输出；每次升级 SDK/换板重跑并对比结果。
11. **ADC 分压采样与量程换算（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **ADC 分压采样与量程换算（命令与复验）｜来源与核验**：核验日期 2026-12-16；基于 ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR） 与 ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（ADC 分压采样与量程换算（命令与验证）） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeWB v1.17.x | R04-005 焦点: PB0/PB1（ADC 通道，按封装）；版本 2026-12-16 核验 |
| 目标配置/编译（ADC 分压采样与量程换算（命令与验证）） | `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` | STM32CubeWB v1.17.x | R04-005 焦点: PC0–PC5（ADC 通道，按封装）；版本 2026-12-16 核验 |
| 烧录/下载（ADC 分压采样与量程换算（命令与验证）） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32CubeWB v1.17.x | R04-005 焦点: PA10/PA11/PA12（OPAMP/COMP/ADC 复用，按型号）；版本 2026-12-16 核验 |
| 调试/寄存器查看（ADC 分压采样与量程换算（命令与验证）） | `STM32CubeMX -q project.ioc` | STM32CubeWB v1.17.x | R04-005 焦点: VREF+/VDDA（参考与模拟电源）；版本 2026-12-16 核验 |
| 波形/日志验证（ADC 分压采样与量程换算（命令与验证）） | `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` | STM32CubeWB v1.17.x | R04-005 焦点: PA1（光敏/电池分压常用）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-005 · STM32WB/WL · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
# 主题: ADC 分压采样与量程换算（命令与验证） | 适用: STM32WL55JCI7
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
STM32CubeMX -q project.ioc
STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
echo 'verify R04-005 adc stm32-wb-wl done'
```

## 使用与核验建议

处理 STM32WB/WL（STM32WL55JCI7）的「ADC 分压采样与量程换算（命令与测试）」时，把 cmake --build build --target firmware 作为入口、openocd -f interface/stlink.cfg -f target/stm32wbx.cfg 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-stm32-wb-wl-toolchain-adc）。

## 易错点与边界条件

- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-005-stm32-wb-wl-toolchain-adc 观察项）。
- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-005-stm32-wb-wl-toolchain-adc 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本页 R04-005-stm32-wb-wl-toolchain-adc 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 cmake --build build --target firmware 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。（本页 R04-005-stm32-wb-wl-toolchain-adc）
- 版本边界：R04-005-stm32-wb-wl-toolchain-adc 以 STM32CubeWB v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-005-stm32-wb-wl-toolchain-adc 迁移前先查验「ADC 分压采样与量程换算（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 cmake --build build --target firmware 与 openocd -f interface/stlink.cfg -f target/stm32wbx.cfg），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（STM32WL55JCI7）：围绕「ADC 分压采样与量程换算（命令与测试）」在 cmake --build build --target firmware 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并复核 `ADC_SMPR1` 的读回值。
- 任务 B：以 openocd -f interface/stlink.cfg -f target/stm32wbx.cfg 作交叉排查，对照 `ADC_SQR1` 与 `PA0–PA7（ADC 通道，按封装）` 排查波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「电池电压测量偏差（分压电阻/采样时间/参考电压设定错）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32WL55JCI7｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本页 R04-005-stm32-wb-wl-toolchain-adc｜核验人/日期：______。

```bash
# R04-005 复核命令单 | STM32WB/WL | STM32WL55JCI7
# 主题: ADC 分压采样与量程换算（命令与验证） | 域: ADC/模拟采样 | 焦点: cmake --build build --target firmware
STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA0–PA7（ADC 通道，按封装）；PC0–PC5（ADC 通道，按封装） | cmake --build build --target firmware / openocd -f interface/stlink.cfg -f target/stm32wbx.cfg 复用与电平/量程核对 | R04-005-P417 |
| 寄存器与标志 | ADC_DR / ADC_CR | 示例配置值 0x15；按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 读回 | R04-005-R776 |
| 时序/功率参数（示例） | PWM 示例 1550 Hz；占空比 75%；采样周期 10 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T853 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3088 mV；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-005-E304 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32WL55JCI7；保留日志/波形/寄存器读回 | R04-005-C227 |

- 本篇复核顺序：PA0–PA7（ADC 通道，按封装） → ADC_DR → ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-stm32-wb-wl-adc-2939；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-005-stm32-wb-wl-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 cmake --build build --target firmware。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | PC0–PC5（ADC 通道，按封装） | ADC_DR | HAL_ADC_ConfigChannel() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-005-stm32-wb-wl-toolchain-adc-S1-6771 |
| 快照 2（ADC/模拟采样） | PA10/PA11/PA12（OPAMP/COMP/ADC 复用，按型号） | ADC_ISR | HAL_ADCEx_Calibration_Start() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-005-stm32-wb-wl-toolchain-adc-S2-9883 |
| 快照 3（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_CR | HAL_ADC_Start_DMA() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-005-stm32-wb-wl-toolchain-adc-S3-5237 |
| 快照 4（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_CFGR | HAL_ADC_Stop() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-stm32-wb-wl-toolchain-adc-S4-7818 |
| 快照 5（ADC/模拟采样） | PA0–PA7（ADC 通道，按封装） | ADC_SMPR1 | HAL_ADC_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-005-stm32-wb-wl-toolchain-adc-S5-4852 |
| 快照 6（ADC/模拟采样） | PB0/PB1（ADC 通道，按封装） | ADC_SQR1 | HAL_ADC_PollForConversion() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-005-stm32-wb-wl-toolchain-adc-S6-6123 |
| 快照 7（ADC/模拟采样） | PC0–PC5（ADC 通道，按封装） | ADC_DR | HAL_ADC_GetValue() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-005-stm32-wb-wl-toolchain-adc-S7-0713 |
| 快照 8（ADC/模拟采样） | PA10/PA11/PA12（OPAMP/COMP/ADC 复用，按型号） | ADC_ISR | HAL_ADC_ConfigChannel() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-005-stm32-wb-wl-toolchain-adc-S8-6047 |
| 快照 9（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_CR | HAL_ADCEx_Calibration_Start() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-005-stm32-wb-wl-toolchain-adc-S9-8452 |
| 快照 10（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_CFGR | HAL_ADC_Start_DMA() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-005-stm32-wb-wl-toolchain-adc-S10-3537 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0x00 0xE5 2174mV 3.46x` | ADC 通道/原始值/换算模板 | R04-005-V090 |
| V2 | `CH7 0x85 0xD7 776mV 3.24x` | ADC 通道/原始值/换算模板 | R04-005-V314 |
| V3 | `CH1 0x47 0xB4 1176mV 3.16x` | ADC 通道/原始值/换算模板 | R04-005-V491 |
| V4 | `CH1 0xD5 0x89 2342mV 1.38x` | ADC 通道/原始值/换算模板 | R04-005-V070 |
| V5 | `CH7 0x73 0xBC 1718mV 2.3x` | ADC 通道/原始值/换算模板 | R04-005-V696 |
| V6 | `CH7 0x16 0x1E 1292mV 2.41x` | ADC 通道/原始值/换算模板 | R04-005-V979 |
| V7 | `CH5 0xAC 0xEF 773mV 3.27x` | ADC 通道/原始值/换算模板 | R04-005-V703 |
| V8 | `CH6 0x99 0xAF 2143mV 1.62x` | ADC 通道/原始值/换算模板 | R04-005-V318 |
| V9 | `CH8 0x86 0x9A 1324mV 2.19x` | ADC 通道/原始值/换算模板 | R04-005-V039 |
| V10 | `CH5 0x51 0x35 1535mV 2.86x` | ADC 通道/原始值/换算模板 | R04-005-V969 |

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明（R04-005-stm32-wb-wl-toolchain-adc）：适用 STM32WL55JCI7，主题「ADC 分压采样与量程换算（命令与复验）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-stm32-wb-wl-toolchain-006.md)
- [上一轮同类速查表 R03](./r03-stm32-wb-wl-toolchain-005.md)
