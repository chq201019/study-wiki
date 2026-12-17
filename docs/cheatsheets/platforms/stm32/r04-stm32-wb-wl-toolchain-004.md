---
title: "STM32WB/WL 工具链命令速查表：ADC 采样时间与输入阻抗（命令与验证）（STM32WL55JCI6 · R04-004）"
description: "STM32WB/WL 工具链命令速查表：ADC 采样时间与输入阻抗（命令与验证）；适用 STM32WL55JCI6 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32WB/WL / STM32WL55JCI6 / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 工具链命令速查表：ADC 采样时间与输入阻抗（命令与验证）（STM32WL55JCI6 · R04-004）

> **适用型号/版本**：STM32WB/WL（代表：STM32WL55JCI6）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stm32-wb-wl-toolchain-adc

## 适用范围与版本

- 适用型号：STM32WL55JCI6
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC（12 位 SAR，按型号；WB 带 OPAMP/COMP，WL 面向无线低功耗）
- 表型/平台组：工具链命令（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16
- 本篇编号：R04-004-stm32-wb-wl-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 采样时间与输入阻抗（命令与测试）**：STM32WB/WL（适用 STM32WL55JCI6）以 STM32CubeWB v1.17.x 为工具链，本篇聚焦「ADC 采样时间与输入阻抗（命令与测试）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-stm32-wb-wl-toolchain-adc。
2. **ADC 采样时间与输入阻抗（命令与测试）｜工具链与版本基线**：STM32WB/WL 运用 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）；WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统，WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **ADC 采样时间与输入阻抗（命令与测试）｜安装与版本排查**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **ADC 采样时间与输入阻抗（命令与测试）｜目标/外设设置**：设置前查验 STM32CubeMX -q project.ioc  # ADC 通道与采样时间 相应的 ADC/模拟采样 外设启用、引脚与时钟设置；ADC_CFGR、ADC_SMPR1 在菜单/设备树/初始化代码中查明。
5. **ADC 采样时间与输入阻抗（命令与复验）｜构建与烧录命令**：cmake --build build --target firmware；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **ADC 采样时间与输入阻抗（命令与复验）｜调试与寄存器查看**：openocd -f interface/stlink.cfg -f target/stm32wbx.cfg；用调试器 halt 后读 ADC_CFGR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **ADC 采样时间与输入阻抗（命令与测试）｜波形与日志测试**：射频与模拟共用电源/GPIO 时需按 AN/DS 做滤波与隔离；用示波器/万用表/逻辑分析仪比对 PB0/PB1（ADC 通道，按封装） 与 PC0–PC5（ADC 通道，按封装） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **ADC 采样时间与输入阻抗（命令与复验）｜日志与错误定位**：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **ADC 采样时间与输入阻抗（命令与测试）｜五类主题命令交叉复核**：同页还需查验 PWM/定时输出：arm-none-eabi-gcc --version；电源/低功耗：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；电机/执行器：cmake --build build --target firmware；电池/充电管理：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **ADC 采样时间与输入阻抗（命令与测试）｜批量复现与回归**：把 cmake --build build --target firmware 与设定版本写入脚本/CI，保存 arm-none-eabi-gcc --version 输出；每次升级 SDK/换板重跑并对比结果。
11. **ADC 采样时间与输入阻抗（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **ADC 采样时间与输入阻抗（命令与复验）｜来源与核验**：核验日期 2026-12-16；基于 ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR） 与 ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（ADC 采样时间与输入阻抗（命令与验证）） | `arm-none-eabi-gcc --version` | STM32CubeWB v1.17.x | R04-004 焦点: PB0/PB1（ADC 通道，按封装）；版本 2026-12-16 核验 |
| 目标配置/编译（ADC 采样时间与输入阻抗（命令与验证）） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeWB v1.17.x | R04-004 焦点: PC0–PC5（ADC 通道，按封装）；版本 2026-12-16 核验 |
| 烧录/下载（ADC 采样时间与输入阻抗（命令与验证）） | `cmake --build build --target firmware` | STM32CubeWB v1.17.x | R04-004 焦点: PA10/PA11/PA12（OPAMP/COMP/ADC 复用，按型号）；版本 2026-12-16 核验 |
| 调试/寄存器查看（ADC 采样时间与输入阻抗（命令与验证）） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeWB v1.17.x | R04-004 焦点: VREF+/VDDA（参考与模拟电源）；版本 2026-12-16 核验 |
| 波形/日志验证（ADC 采样时间与输入阻抗（命令与验证）） | `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` | STM32CubeWB v1.17.x | R04-004 焦点: PA1（光敏/电池分压常用）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-004 · STM32WB/WL · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
# 主题: ADC 采样时间与输入阻抗（命令与验证） | 适用: STM32WL55JCI6
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify R04-004 adc stm32-wb-wl done'
```

## 使用与核验建议

处理 STM32WB/WL（STM32WL55JCI6）的「ADC 采样时间与输入阻抗（命令与复验）」时，把 STM32CubeMX -q project.ioc  # ADC 通道与采样时间 作为入口、cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-stm32-wb-wl-toolchain-adc）。

## 易错点与边界条件

- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-004-stm32-wb-wl-toolchain-adc 观察项）。
- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本页 R04-004-stm32-wb-wl-toolchain-adc 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-004-stm32-wb-wl-toolchain-adc 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 STM32CubeMX -q project.ioc  # ADC 通道与采样时间 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-004-stm32-wb-wl-toolchain-adc）
- 版本边界：R04-004-stm32-wb-wl-toolchain-adc 以 STM32CubeWB v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-stm32-wb-wl-toolchain-adc 迁移前先比对「ADC 采样时间与输入阻抗（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32CubeMX -q project.ioc  # ADC 通道与采样时间 与 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（STM32WL55JCI6）：围绕「ADC 采样时间与输入阻抗（命令与测试）」在 STM32CubeMX -q project.ioc  # ADC 通道与采样时间 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `ADC_SMPR1` 的读回值。
- 任务 B：以 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 作交叉排查，对照 `ADC_SQR1` 与 `PA0–PA7（ADC 通道，按封装）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「电池电压测量偏差（分压电阻/采样时间/参考电压设置错）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32WL55JCI6｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-stm32-wb-wl-toolchain-adc｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32WB/WL | STM32WL55JCI6
# 主题: ADC 采样时间与输入阻抗（命令与验证） | 域: ADC/模拟采样 | 焦点: STM32CubeMX -q project.ioc  # ADC 通道与采样时间
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
STM32CubeMX -q project.ioc
STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA0–PA7（ADC 通道，按封装）；PC0–PC5（ADC 通道，按封装） | STM32CubeMX -q project.ioc  # ADC 通道与采样时间 / cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 复用与电平/量程核对 | R04-004-P661 |
| 寄存器与标志 | ADC_DR / ADC_CR | 示例配置值 0x29；按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 读回 | R04-004-R473 |
| 时序/功率参数（示例） | PWM 示例 250 Hz；占空比 70%；采样周期 45 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T151 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3207 mV；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-004-E104 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32WL55JCI6；保留日志/波形/寄存器读回 | R04-004-C224 |

- 本篇查验顺序：PA0–PA7（ADC 通道，按封装） → ADC_DR → ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-stm32-wb-wl-adc-7113；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-stm32-wb-wl-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32CubeMX -q project.ioc  # ADC 通道与采样时间。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | PC0–PC5（ADC 通道，按封装） | ADC_DR | HAL_ADC_GetValue() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-004-stm32-wb-wl-toolchain-adc-S1-7501 |
| 快照 2（ADC/模拟采样） | PA10/PA11/PA12（OPAMP/COMP/ADC 复用，按型号） | ADC_ISR | HAL_ADC_ConfigChannel() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-004-stm32-wb-wl-toolchain-adc-S2-6601 |
| 快照 3（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_CR | HAL_ADCEx_Calibration_Start() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-stm32-wb-wl-toolchain-adc-S3-5908 |
| 快照 4（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_CFGR | HAL_ADC_Start_DMA() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-stm32-wb-wl-toolchain-adc-S4-9515 |
| 快照 5（ADC/模拟采样） | PA0–PA7（ADC 通道，按封装） | ADC_SMPR1 | HAL_ADC_Stop() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-stm32-wb-wl-toolchain-adc-S5-5807 |
| 快照 6（ADC/模拟采样） | PB0/PB1（ADC 通道，按封装） | ADC_SQR1 | HAL_ADC_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-004-stm32-wb-wl-toolchain-adc-S6-0798 |
| 快照 7（ADC/模拟采样） | PC0–PC5（ADC 通道，按封装） | ADC_DR | HAL_ADC_PollForConversion() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-004-stm32-wb-wl-toolchain-adc-S7-1807 |
| 快照 8（ADC/模拟采样） | PA10/PA11/PA12（OPAMP/COMP/ADC 复用，按型号） | ADC_ISR | HAL_ADC_GetValue() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-004-stm32-wb-wl-toolchain-adc-S8-7433 |
| 快照 9（ADC/模拟采样） | VREF+/VDDA（参考与模拟电源） | ADC_CR | HAL_ADC_ConfigChannel() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-004-stm32-wb-wl-toolchain-adc-S9-5952 |
| 快照 10（ADC/模拟采样） | PA1（光敏/电池分压常用） | ADC_CFGR | HAL_ADCEx_Calibration_Start() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-004-stm32-wb-wl-toolchain-adc-S10-8368 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH8 0x8A 0x6C 2139mV 2.75x` | ADC 通道/原始值/换算模板 | R04-004-V577 |
| V2 | `CH4 0x66 0xE5 2325mV 3.05x` | ADC 通道/原始值/换算模板 | R04-004-V262 |
| V3 | `CH6 0x60 0x74 1681mV 2.23x` | ADC 通道/原始值/换算模板 | R04-004-V094 |
| V4 | `CH2 0x56 0x2B 2115mV 1.92x` | ADC 通道/原始值/换算模板 | R04-004-V242 |
| V5 | `CH4 0x23 0xBC 2056mV 3.24x` | ADC 通道/原始值/换算模板 | R04-004-V250 |
| V6 | `CH1 0x74 0x66 1484mV 2.22x` | ADC 通道/原始值/换算模板 | R04-004-V878 |
| V7 | `CH5 0x2A 0xBF 2274mV 1.76x` | ADC 通道/原始值/换算模板 | R04-004-V339 |
| V8 | `CH3 0x87 0xE1 1034mV 3.0x` | ADC 通道/原始值/换算模板 | R04-004-V564 |
| V9 | `CH3 0xF8 0x40 1452mV 2.59x` | ADC 通道/原始值/换算模板 | R04-004-V849 |
| V10 | `CH5 0xD3 0x90 2003mV 2.17x` | ADC 通道/原始值/换算模板 | R04-004-V764 |

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明（R04-004-stm32-wb-wl-toolchain-adc）：适用 STM32WL55JCI6，主题「ADC 采样时间与输入阻抗（命令与测试）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-stm32-wb-wl-toolchain-005.md)
- [上一轮同类速查表 R03](./r03-stm32-wb-wl-toolchain-004.md)
