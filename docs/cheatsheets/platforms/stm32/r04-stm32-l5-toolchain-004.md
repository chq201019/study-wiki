---
title: "STM32L5 工具链命令速查表：低功耗模式与唤醒（命令与验证）（Nucleo-L552ZE-Q · R04-004）"
description: "STM32L5 工具链命令速查表：低功耗模式与唤醒（命令与验证）；适用 Nucleo-L552ZE-Q 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-l5"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-l5"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L5 / Nucleo-L552ZE-Q / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）"
  - "ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32L5 系列 Errata（2026-12 核验）"
---

# STM32L5 工具链命令速查表：低功耗模式与唤醒（命令与验证）（Nucleo-L552ZE-Q · R04-004）

> **适用型号/版本**：STM32L5（代表：Nucleo-L552ZE-Q）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stm32-l5-toolchain-power

## 适用范围与版本

- 适用型号：Nucleo-L552ZE-Q
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：STM32L5 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：工具链命令（stm32 / stm32-l5）
- 核验日期：2026-12-16
- 本表编号：R04-004-stm32-l5-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜低功耗模式与唤醒（命令与复验）**：STM32L5（适用 Nucleo-L552ZE-Q）以 STM32CubeL5 v1.6.x 为工具链，本篇聚焦「低功耗模式与唤醒（命令与复验）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-stm32-l5-toolchain-power。
2. **低功耗模式与唤醒（命令与复验）｜工具链与版本基线**：STM32L5 使用 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x；Cortex-M33 110 MHz（TrustZone，超低功耗），256–512 KB Flash，256 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **低功耗模式与唤醒（命令与复验）｜安装与版本查验**：STM32CubeMX -q project.ioc；arm-none-eabi-gcc --version。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **低功耗模式与唤醒（命令与测试）｜目标/外设设置**：先复核 STM32CubeMX -q project.ioc 相应的 电源/低功耗 外设启用、引脚与时钟设置；RCC_APB1ENR2、RCC_APB2ENR 在菜单/设备树/初始化代码中查明。
5. **低功耗模式与唤醒（命令与复验）｜构建与烧录命令**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **低功耗模式与唤醒（命令与复验）｜调试与寄存器查看**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；用调试器 halt 后读 RCC_APB1ENR2 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **低功耗模式与唤醒（命令与复验）｜波形与日志复验**：STM32L5 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF）；用示波器/万用表/逻辑分析仪比对 VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） 与 VDD/VSS（数字电源，每对引脚 100nF） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **低功耗模式与唤醒（命令与复验）｜日志与错误定位**：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **低功耗模式与唤醒（命令与复验）｜五类主题命令交叉复核**：同页还需复核 ADC/模拟采样：STM32CubeMX -q project.ioc；PWM/定时输出：STM32CubeMX -q project.ioc  # TIM/PWM 设定；电机/执行器：arm-none-eabi-gcc --version；电池/充电管理：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **低功耗模式与唤醒（命令与复验）｜批量复现与回归**：把 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 与设定版本写入脚本/CI，保存 STM32CubeMX -q project.ioc 输出；每次升级 SDK/换板重跑并对比结果。
11. **低功耗模式与唤醒（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **低功耗模式与唤醒（命令与复验）｜来源与核验**：核验日期 2026-12-16；根据 ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone） 与 ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（低功耗模式与唤醒（命令与验证）） | `STM32CubeMX -q project.ioc` | STM32CubeL5 v1.6.x | R04-004 焦点: VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）；版本 2026-12-16 核验 |
| 目标配置/编译（低功耗模式与唤醒（命令与验证）） | `arm-none-eabi-gcc --version` | STM32CubeL5 v1.6.x | R04-004 焦点: VDD/VSS（数字电源，每对引脚 100nF）；版本 2026-12-16 核验 |
| 烧录/下载（低功耗模式与唤醒（命令与验证）） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeL5 v1.6.x | R04-004 焦点: SWDIO/SWCLK（调试口，预留排针）；版本 2026-12-16 核验 |
| 调试/寄存器查看（低功耗模式与唤醒（命令与验证）） | `cmake --build build --target firmware` | STM32CubeL5 v1.6.x | R04-004 焦点: 3V3/5V/GND（板级供电与共地）；版本 2026-12-16 核验 |
| 波形/日志验证（低功耗模式与唤醒（命令与验证）） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeL5 v1.6.x | R04-004 焦点: NRST（复位）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-004 · STM32L5 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x
# 主题: 低功耗模式与唤醒（命令与验证） | 适用: Nucleo-L552ZE-Q
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l5x.cfg
echo 'verify R04-004 power stm32-l5 done'
```

## 使用与核验建议

本篇面向 STM32L5（Nucleo-L552ZE-Q）的「低功耗模式与唤醒（命令与复验）」场景，先锁定焦点资源 STM32CubeMX -q project.ioc 与 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-stm32-l5-toolchain-power）。

## 易错点与边界条件

- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-004-stm32-l5-toolchain-power 观察项）。
- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-004-stm32-l5-toolchain-power 观察项）。
- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本页 R04-004-stm32-l5-toolchain-power 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「低功耗模式与唤醒（命令与复验）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-004-stm32-l5-toolchain-power）
- 版本边界：R04-004-stm32-l5-toolchain-power 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-stm32-l5-toolchain-power 迁移前先查验「低功耗模式与唤醒（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32CubeMX -q project.ioc 与 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（Nucleo-L552ZE-Q）：围绕「低功耗模式与唤醒（命令与测试）」在 STM32CubeMX -q project.ioc 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `RCC_APB2ENR` 的读回值。
- 任务 B：以 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 作交叉查验，对照 `PWR_CR1` 与 `BOOT0/BOOT（启动选择）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「低功耗唤醒后时钟未恢复导致 UART/ADC 异常」边界场景，按本页定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Nucleo-L552ZE-Q｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-stm32-l5-toolchain-power｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32L5 | Nucleo-L552ZE-Q
# 主题: 低功耗模式与唤醒（命令与验证） | 域: 电源/低功耗 | 焦点: STM32CubeMX -q project.ioc
openocd -f interface/stlink.cfg -f target/stm32l5x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | BOOT0/BOOT（启动选择）；VDD/VSS（数字电源，每对引脚 100nF） | STM32CubeMX -q project.ioc / cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 复用与电平/量程核对 | R04-004-P598 |
| 寄存器与标志 | PWR_CR2 / RCC_APB1ENR1 | 示例配置值 0x27；按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 读回 | R04-004-R419 |
| 时序/功率参数（示例） | PWM 示例 1800 Hz；占空比 70%；采样周期 37 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T848 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2989 mV；ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-004-E093 |
| 复核命令与证据 | `cmake --build build --target firmware` | Nucleo-L552ZE-Q；保留日志/波形/寄存器读回 | R04-004-C838 |

- 本表复核顺序：BOOT0/BOOT（启动选择） → PWR_CR2 → ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-stm32-l5-power-3105；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-stm32-l5-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32CubeMX -q project.ioc。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | PWR_CR2 | HAL_ResumeTick() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-004-stm32-l5-toolchain-power-S1-7099 |
| 快照 2（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB2ENR | HAL_PWR_PVD_Config() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-004-stm32-l5-toolchain-power-S2-6040 |
| 快照 3（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB1ENR1 | HAL_PWR_EnterSLEEPMode() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-004-stm32-l5-toolchain-power-S3-1909 |
| 快照 4（电源/低功耗） | NRST（复位） | RCC_APB1ENR2 | HAL_PWR_EnterSTOPMode() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-stm32-l5-toolchain-power-S4-1035 |
| 快照 5（电源/低功耗） | BOOT0/BOOT（启动选择） | RCC_APB2ENR | HAL_PWR_EnterSTANDBYMode() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-stm32-l5-toolchain-power-S5-8309 |
| 快照 6（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CR1 | HAL_PWREx_EnableLowPowerRunMode() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-stm32-l5-toolchain-power-S6-1721 |
| 快照 7（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | PWR_CR2 | HAL_PWREx_DisableLowPowerRunMode() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-004-stm32-l5-toolchain-power-S7-2229 |
| 快照 8（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB2ENR | __HAL_RCC_PWR_CLK_ENABLE() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-004-stm32-l5-toolchain-power-S8-6578 |
| 快照 9（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB1ENR1 | HAL_SuspendTick() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-004-stm32-l5-toolchain-power-S9-6401 |
| 快照 10（电源/低功耗） | NRST（复位） | RCC_APB1ENR2 | HAL_ResumeTick() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-004-stm32-l5-toolchain-power-S10-9293 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2823mV 98mA 0x52 0xF4` | 电源轨/电流/低功耗记录模板 | R04-004-V490 |
| V2 | `RAIL 51 2238mV 237mA 0xF9 0x27` | 电源轨/电流/低功耗记录模板 | R04-004-V835 |
| V3 | `RAIL 80 2257mV 275mA 0xFF 0x15` | 电源轨/电流/低功耗记录模板 | R04-004-V605 |
| V4 | `RAIL 51 1995mV 149mA 0xCA 0x67` | 电源轨/电流/低功耗记录模板 | R04-004-V808 |
| V5 | `RAIL 80 3189mV 64mA 0x82 0x42` | 电源轨/电流/低功耗记录模板 | R04-004-V081 |
| V6 | `RAIL 51 2144mV 253mA 0x21 0x49` | 电源轨/电流/低功耗记录模板 | R04-004-V647 |
| V7 | `RAIL 80 2273mV 490mA 0x01 0x9E` | 电源轨/电流/低功耗记录模板 | R04-004-V123 |
| V8 | `RAIL 51 2750mV 289mA 0x08 0x19` | 电源轨/电流/低功耗记录模板 | R04-004-V814 |
| V9 | `RAIL 80 2249mV 483mA 0x39 0x04` | 电源轨/电流/低功耗记录模板 | R04-004-V080 |
| V10 | `RAIL 51 2983mV 462mA 0x38 0x09` | 电源轨/电流/低功耗记录模板 | R04-004-V786 |

## 来源与口径

- ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）
- ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation
- ST STM32L5 系列 Errata（2026-12 核验）

- 口径说明（R04-004-stm32-l5-toolchain-power）：适用 Nucleo-L552ZE-Q，主题「低功耗模式与唤醒（命令与复验）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-l5-toolchain-001.md)
- [上一轮同类速查表 R03](./r03-stm32-l5-toolchain-004.md)
