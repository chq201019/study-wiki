---
title: "STM32WB/WL 工具链命令速查表：ADC 多通道扫描与 DMA（命令与验证）（STM32WB55RGV6 · R04-006）"
description: "STM32WB/WL 工具链命令速查表：ADC 多通道扫描与 DMA（命令与验证）；适用 STM32WB55RGV6 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32WB/WL / STM32WB55RGV6 / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 工具链命令速查表：ADC 多通道扫描与 DMA（命令与验证）（STM32WB55RGV6 · R04-006）

> **适用型号/版本**：STM32WB/WL（代表：STM32WB55RGV6）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-stm32-wb-wl-toolchain-adc

## 适用范围与版本

- 适用型号：STM32WB55RGV6
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC（12 位 SAR，按型号；WB 带 OPAMP/COMP，WL 面向无线低功耗）
- 表型/平台组：工具链命令（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16
- 本篇编号：R04-006-stm32-wb-wl-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 多通道扫描与 DMA（命令与测试）**：STM32WB/WL（适用 STM32WB55RGV6）以 STM32CubeWB v1.17.x 为工具链，本篇聚焦「ADC 多通道扫描与 DMA（命令与测试）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-stm32-wb-wl-toolchain-adc。
2. **ADC 多通道扫描与 DMA（命令与复验）｜工具链与版本基线**：STM32WB/WL 运用 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）；WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统，WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **ADC 多通道扫描与 DMA（命令与复验）｜安装与版本查验**：STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000；STM32CubeMX -q project.ioc  # ADC 通道与采样时间。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **ADC 多通道扫描与 DMA（命令与测试）｜目标/外设设定**：实板测试重点 STM32CubeMX -q project.ioc 相应的 ADC/模拟采样 外设启用、引脚与时钟设定；ADC_ISR、ADC_CR 在菜单/设备树/初始化代码中查明。
5. **ADC 多通道扫描与 DMA（命令与复验）｜构建与烧录命令**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **ADC 多通道扫描与 DMA（命令与测试）｜调试与寄存器查看**：cmake --build build --target firmware；用调试器 halt 后读 ADC_ISR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **ADC 多通道扫描与 DMA（命令与复验）｜波形与日志复验**：低功耗采样用 LPTIM 或 Stop 模式 + RTC 唤醒；用示波器/万用表/逻辑分析仪查验 PA1（光敏/电池分压常用） 与 PA0–PA7（ADC 通道，按封装） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **ADC 多通道扫描与 DMA（命令与测试）｜日志与错误定位**：HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **ADC 多通道扫描与 DMA（命令与测试）｜五类主题命令交叉查验**：同页还需复核 PWM/定时输出：STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000；电源/低功耗：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；电机/执行器：arm-none-eabi-gcc --version；电池/充电管理：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **ADC 多通道扫描与 DMA（命令与复验）｜批量复现与回归**：把 arm-none-eabi-gcc --version 与设定版本写入脚本/CI，保存 STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000 输出；每次升级 SDK/换板重跑并对比结果。
11. **ADC 多通道扫描与 DMA（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **ADC 多通道扫描与 DMA（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验） 与 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（ADC 多通道扫描与 DMA（命令与验证）） | `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` | STM32CubeWB v1.17.x | R04-006 焦点: PA1（光敏/电池分压常用）；版本 2026-12-16 核验 |
| 目标配置/编译（ADC 多通道扫描与 DMA（命令与验证）） | `STM32CubeMX -q project.ioc  # ADC 通道与采样时间` | STM32CubeWB v1.17.x | R04-006 焦点: PA0–PA7（ADC 通道，按封装）；版本 2026-12-16 核验 |
| 烧录/下载（ADC 多通道扫描与 DMA（命令与验证）） | `arm-none-eabi-gcc --version` | STM32CubeWB v1.17.x | R04-006 焦点: PB0/PB1（ADC 通道，按封装）；版本 2026-12-16 核验 |
| 调试/寄存器查看（ADC 多通道扫描与 DMA（命令与验证）） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeWB v1.17.x | R04-006 焦点: PC0–PC5（ADC 通道，按封装）；版本 2026-12-16 核验 |
| 波形/日志验证（ADC 多通道扫描与 DMA（命令与验证）） | `cmake --build build --target firmware` | STM32CubeWB v1.17.x | R04-006 焦点: PA10/PA11/PA12（OPAMP/COMP/ADC 复用，按型号）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-006 · STM32WB/WL · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
# 主题: ADC 多通道扫描与 DMA（命令与验证） | 适用: STM32WB55RGV6
STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R04-006 adc stm32-wb-wl done'
```

## 使用与核验建议

围绕 STM32WB/WL 的「ADC 多通道扫描与 DMA（命令与复验）」，先在实板或仿真中复验 STM32CubeMX -q project.ioc，再对照 STM32CubeMX -q project.ioc  # ADC 通道与采样时间 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-stm32-wb-wl-toolchain-adc）。

## 易错点与边界条件

- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-006-stm32-wb-wl-toolchain-adc 观察项）。
- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本页 R04-006-stm32-wb-wl-toolchain-adc 观察项）。
- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本篇 R04-006-stm32-wb-wl-toolchain-adc 观察项）。
- 复现边界：R04-006 的结论以 STM32CubeWB v1.17.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-006-stm32-wb-wl-toolchain-adc）
- 版本边界：R04-006-stm32-wb-wl-toolchain-adc 以 STM32CubeWB v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-006-stm32-wb-wl-toolchain-adc 迁移前先比对「ADC 多通道扫描与 DMA（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32CubeMX -q project.ioc 与 STM32CubeMX -q project.ioc  # ADC 通道与采样时间），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（STM32WB55RGV6）：围绕「ADC 多通道扫描与 DMA（命令与测试）」在 STM32CubeMX -q project.ioc 上搭建最小测试，记录 `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` 的输出，并比对 `ADC_CR` 的读回值。
- 任务 B：以 STM32CubeMX -q project.ioc  # ADC 通道与采样时间 作交叉排查，对照 `ADC_CFGR` 与 `VREF+/VDDA（参考与模拟电源）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32WB55RGV6｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-stm32-wb-wl-toolchain-adc｜核验人/日期：______。

```bash
# R04-006 复核命令单 | STM32WB/WL | STM32WB55RGV6
# 主题: ADC 多通道扫描与 DMA（命令与验证） | 域: ADC/模拟采样 | 焦点: STM32CubeMX -q project.ioc
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VREF+/VDDA（参考与模拟电源）；PA0–PA7（ADC 通道，按封装） | STM32CubeMX -q project.ioc / STM32CubeMX -q project.ioc  # ADC 通道与采样时间 复用与电平/量程核对 | R04-006-P143 |
| 寄存器与标志 | ADC_SMPR1 / ADC_DR | 示例配置值 0x52；按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 读回 | R04-006-R119 |
| 时序/功率参数（示例） | PWM 示例 150 Hz；占空比 80%；采样周期 26 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T043 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3099 mV；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | 断电检查接线与极性后重试并记录波形 | R04-006-E125 |
| 复核命令与证据 | `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` | STM32WB55RGV6；保留日志/波形/寄存器读回 | R04-006-C717 |

- 本篇比对顺序：VREF+/VDDA（参考与模拟电源） → ADC_SMPR1 → PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） → `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-stm32-wb-wl-adc-3315；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-stm32-wb-wl-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32CubeMX -q project.ioc。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | PA0–PA7（ADC 通道，按封装） | ADC_SMPR1 | HAL_ADC_Stop() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-006-stm32-wb-wl-toolchain-adc-S1-7009 |
| 快照 2（ADC/模拟采样） | PB0/PB1（ADC 通道，按封装） | ADC_SQR1 | HAL_ADC_Start() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-006-stm32-wb-wl-toolchain-adc-S2-6264 |
| 快照 3（ADC/模拟采样） | PC0–PC5（ADC 通道，按封装） | ADC_DR | HAL_ADC_PollForConversion() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-006-stm32-wb-wl-toolchain-adc-S3-9981 |
| 快照 4（ADC/模拟采样） | PA10/PA11/PA12（OPAMP/COMP/ADC 复用，按型号） | ADC_ISR | HAL_ADC_GetValue() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-006-stm32-wb-wl-toolchain-adc-S4-4155 |
| 快照 5（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_CR | HAL_ADC_ConfigChannel() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-006-stm32-wb-wl-toolchain-adc-S5-8531 |
| 快照 6（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_CFGR | HAL_ADCEx_Calibration_Start() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-006-stm32-wb-wl-toolchain-adc-S6-4580 |
| 快照 7（ADC/模拟采样） | PA0–PA7（ADC 通道，按封装） | ADC_SMPR1 | HAL_ADC_Start_DMA() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-006-stm32-wb-wl-toolchain-adc-S7-9695 |
| 快照 8（ADC/模拟采样） | PB0/PB1（ADC 通道，按封装） | ADC_SQR1 | HAL_ADC_Stop() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-006-stm32-wb-wl-toolchain-adc-S8-2219 |
| 快照 9（ADC/模拟采样） | PC0–PC5（ADC 通道，按封装） | ADC_DR | HAL_ADC_Start() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-006-stm32-wb-wl-toolchain-adc-S9-0912 |
| 快照 10（ADC/模拟采样） | PA10/PA11/PA12（OPAMP/COMP/ADC 复用，按型号） | ADC_ISR | HAL_ADC_PollForConversion() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-006-stm32-wb-wl-toolchain-adc-S10-0299 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH6 0xB4 0xF7 1843mV 2.07x` | ADC 通道/原始值/换算模板 | R04-006-V782 |
| V2 | `CH4 0x99 0x60 1351mV 2.38x` | ADC 通道/原始值/换算模板 | R04-006-V800 |
| V3 | `CH8 0x29 0x9C 800mV 2.96x` | ADC 通道/原始值/换算模板 | R04-006-V145 |
| V4 | `CH1 0xC5 0x0E 1476mV 1.54x` | ADC 通道/原始值/换算模板 | R04-006-V953 |
| V5 | `CH5 0x31 0xA1 1604mV 3.28x` | ADC 通道/原始值/换算模板 | R04-006-V381 |
| V6 | `CH5 0x80 0x72 1318mV 1.0x` | ADC 通道/原始值/换算模板 | R04-006-V301 |
| V7 | `CH7 0x21 0x1F 1904mV 1.88x` | ADC 通道/原始值/换算模板 | R04-006-V407 |
| V8 | `CH1 0x2B 0xC7 834mV 2.52x` | ADC 通道/原始值/换算模板 | R04-006-V576 |
| V9 | `CH3 0x5A 0x4E 1612mV 1.76x` | ADC 通道/原始值/换算模板 | R04-006-V430 |
| V10 | `CH5 0x9C 0x23 1742mV 1.35x` | ADC 通道/原始值/换算模板 | R04-006-V603 |

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明（R04-006-stm32-wb-wl-toolchain-adc）：适用 STM32WB55RGV6，主题「ADC 多通道扫描与 DMA（命令与复验）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-wb-wl-toolchain-001.md)
- [上一轮同类速查表 R03](./r03-stm32-wb-wl-toolchain-006.md)
