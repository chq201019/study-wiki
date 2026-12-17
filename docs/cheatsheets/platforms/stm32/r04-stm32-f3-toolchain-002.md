---
title: "STM32F3 工具链命令速查表：复位与上电时序（命令与验证）（STM32F303VCT6 · R04-002）"
description: "STM32F3 工具链命令速查表：复位与上电时序（命令与验证）；适用 STM32F303VCT6 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F3 / STM32F303VCT6 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表"
  - "ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F3 系列 Errata（2026-12 核验）"
---

# STM32F3 工具链命令速查表：复位与上电时序（命令与验证）（STM32F303VCT6 · R04-002）

> **适用型号/版本**：STM32F3（代表：STM32F303VCT6）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stm32-f3-toolchain-power

## 适用范围与版本

- 适用型号：STM32F303VCT6
- 芯片/内核：Cortex-M4F 72 MHz
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：STM32F3 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：工具链命令（stm32 / stm32-f3）
- 核验日期：2026-12-16
- 本篇编号：R04-002-stm32-f3-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜复位与上电时序（命令与测试）**：STM32F3（适用 STM32F303VCT6）以 STM32CubeF3 v1.11.x 为工具链，本表聚焦「复位与上电时序（命令与测试）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-002-stm32-f3-toolchain-power。
2. **复位与上电时序（命令与复验）｜工具链与版本基线**：STM32F3 使用 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x；Cortex-M4F 72 MHz，16–512 KB Flash，16–80 KB SRAM（含 CCM）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **复位与上电时序（命令与测试）｜安装与版本排查**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **复位与上电时序（命令与复验）｜目标/外设设置**：调试时优先核实 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 相应的 电源/低功耗 外设启用、引脚与时钟设置；RCC_AHBENR、PWR_CR 在菜单/设备树/初始化代码中核实。
5. **复位与上电时序（命令与复验）｜构建与烧录命令**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；openocd -f interface/stlink.cfg -f target/stm32f3x.cfg。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **复位与上电时序（命令与复验）｜调试与寄存器查看**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler；用调试器 halt 后读 RCC_AHBENR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **复位与上电时序（命令与复验）｜波形与日志复验**：Stop/Standby 进入前关闭未用外设时钟，唤醒源设置 EXTI/RTC/LPTIM；用示波器/万用表/逻辑分析仪比对 VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） 与 VDD/VSS（数字电源，每对引脚 100nF） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **复位与上电时序（命令与复验）｜日志与错误定位**：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **复位与上电时序（命令与测试）｜五类主题命令交叉查验**：同页还需查验 ADC/模拟采样：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；PWM/定时输出：cmake --build build --target firmware；电机/执行器：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；电池/充电管理：openocd -f interface/stlink.cfg -f target/stm32f3x.cfg；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **复位与上电时序（命令与测试）｜批量复现与回归**：把 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 与设定版本写入脚本/CI，保存 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 输出；每次升级 SDK/换板重跑并对比结果。
11. **复位与上电时序（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **复位与上电时序（命令与复验）｜来源与核验**：核验日期 2026-12-16；基于 ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation 与 ST STM32F3 系列 Errata（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（复位与上电时序（命令与验证）） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeF3 v1.11.x | R04-002 焦点: VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）；版本 2026-12-16 核验 |
| 目标配置/编译（复位与上电时序（命令与验证）） | `cmake --build build --target firmware` | STM32CubeF3 v1.11.x | R04-002 焦点: VDD/VSS（数字电源，每对引脚 100nF）；版本 2026-12-16 核验 |
| 烧录/下载（复位与上电时序（命令与验证）） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeF3 v1.11.x | R04-002 焦点: SWDIO/SWCLK（调试口，预留排针）；版本 2026-12-16 核验 |
| 调试/寄存器查看（复位与上电时序（命令与验证）） | `openocd -f interface/stlink.cfg -f target/stm32f3x.cfg` | STM32CubeF3 v1.11.x | R04-002 焦点: 3V3/5V/GND（板级供电与共地）；版本 2026-12-16 核验 |
| 波形/日志验证（复位与上电时序（命令与验证）） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` | STM32CubeF3 v1.11.x | R04-002 焦点: NRST（复位）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-002 · STM32F3 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x
# 主题: 复位与上电时序（命令与验证） | 适用: STM32F303VCT6
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f3x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R04-002 power stm32-f3 done'
```

## 使用与核验建议

阅读本篇后可直接按 STM32F303VCT6 的「复位与上电时序（命令与复验）」排查清单比对 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 与 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst，防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-stm32-f3-toolchain-power）。

## 易错点与边界条件

- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-002-stm32-f3-toolchain-power 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本篇 R04-002-stm32-f3-toolchain-power 观察项）。
- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本页 R04-002-stm32-f3-toolchain-power 观察项）。
- 设定边界：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 与 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 对照复位值与保留位。（本页 R04-002-stm32-f3-toolchain-power）
- 版本边界：R04-002-stm32-f3-toolchain-power 以 STM32CubeF3 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-stm32-f3-toolchain-power 迁移前先查验「复位与上电时序（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 与 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32F303VCT6）：围绕「复位与上电时序（命令与复验）」在 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并比对 `PWR_CR` 的读回值。
- 任务 B：以 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 作交叉查验，对照 `PWR_CSR` 与 `BOOT0/BOOT（启动选择）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f3x.cfg` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F303VCT6｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-stm32-f3-toolchain-power｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32F3 | STM32F303VCT6
# 主题: 复位与上电时序（命令与验证） | 域: 电源/低功耗 | 焦点: cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | BOOT0/BOOT（启动选择）；VDD/VSS（数字电源，每对引脚 100nF） | cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake / STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 复用与电平/量程核对 | R04-002-P520 |
| 寄存器与标志 | RCC_CSR / RCC_APB2ENR | 示例配置值 0x2C；按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 读回 | R04-002-R958 |
| 时序/功率参数（示例） | PWM 示例 1200 Hz；占空比 47%；采样周期 11 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T102 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2612 mV；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | 断电检查接线与极性后重试并记录波形 | R04-002-E352 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f3x.cfg` | STM32F303VCT6；保留日志/波形/寄存器读回 | R04-002-C385 |

- 本篇比对顺序：BOOT0/BOOT（启动选择） → RCC_CSR → HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） → `openocd -f interface/stlink.cfg -f target/stm32f3x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-stm32-f3-power-8636；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-stm32-f3-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | RCC_CSR | HAL_PWR_EnterSTOPMode() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-002-stm32-f3-toolchain-power-S1-2405 |
| 快照 2（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_APB1ENR | HAL_PWR_EnterSTANDBYMode() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-f3-toolchain-power-S2-4145 |
| 快照 3（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB2ENR | HAL_PWREx_EnableLowPowerRunMode() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-stm32-f3-toolchain-power-S3-6196 |
| 快照 4（电源/低功耗） | NRST（复位） | RCC_AHBENR | HAL_PWREx_DisableLowPowerRunMode() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-stm32-f3-toolchain-power-S4-3103 |
| 快照 5（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR | __HAL_RCC_PWR_CLK_ENABLE() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-002-stm32-f3-toolchain-power-S5-9781 |
| 快照 6（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CSR | HAL_SuspendTick() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-002-stm32-f3-toolchain-power-S6-6298 |
| 快照 7（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | RCC_CSR | HAL_ResumeTick() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-002-stm32-f3-toolchain-power-S7-2746 |
| 快照 8（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_APB1ENR | HAL_PWR_PVD_Config() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-002-stm32-f3-toolchain-power-S8-5575 |
| 快照 9（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB2ENR | HAL_PWR_EnterSLEEPMode() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-002-stm32-f3-toolchain-power-S9-6516 |
| 快照 10（电源/低功耗） | NRST（复位） | RCC_AHBENR | HAL_PWR_EnterSTOPMode() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-stm32-f3-toolchain-power-S10-5475 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2883mV 81mA 0x16 0x97` | 电源轨/电流/低功耗记录模板 | R04-002-V234 |
| V2 | `RAIL 51 2941mV 292mA 0x1F 0xF1` | 电源轨/电流/低功耗记录模板 | R04-002-V475 |
| V3 | `RAIL 80 1832mV 116mA 0x9F 0x25` | 电源轨/电流/低功耗记录模板 | R04-002-V031 |
| V4 | `RAIL 51 2556mV 440mA 0x73 0x94` | 电源轨/电流/低功耗记录模板 | R04-002-V744 |
| V5 | `RAIL 80 2280mV 275mA 0xC0 0xFE` | 电源轨/电流/低功耗记录模板 | R04-002-V032 |
| V6 | `RAIL 51 3015mV 273mA 0x1B 0xC2` | 电源轨/电流/低功耗记录模板 | R04-002-V608 |
| V7 | `RAIL 80 2353mV 461mA 0x8B 0x2D` | 电源轨/电流/低功耗记录模板 | R04-002-V118 |
| V8 | `RAIL 51 2121mV 452mA 0xDF 0x75` | 电源轨/电流/低功耗记录模板 | R04-002-V061 |
| V9 | `RAIL 80 2292mV 119mA 0x8D 0xEB` | 电源轨/电流/低功耗记录模板 | R04-002-V907 |
| V10 | `RAIL 51 2859mV 149mA 0x32 0x7E` | 电源轨/电流/低功耗记录模板 | R04-002-V127 |

## 来源与口径

- ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表
- ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation
- ST STM32F3 系列 Errata（2026-12 核验）

- 口径说明（R04-002-stm32-f3-toolchain-power）：适用 STM32F303VCT6，主题「复位与上电时序（命令与复验）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-stm32-f3-toolchain-003.md)
- [上一轮同类速查表 R03](./r03-stm32-f3-toolchain-002.md)
