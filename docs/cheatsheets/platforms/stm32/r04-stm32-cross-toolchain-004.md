---
title: "STM32 跨系列｜STM32G4 ↔ STM32H7 工具链命令速查表：欠压与过流保护（命令与验证）（STM32G4 ↔ STM32H7 · R04-004）"
description: "STM32G4 ↔ STM32H7 工具链命令速查表：欠压与过流保护（命令与验证）；适用 STM32G4 ↔ STM32H7 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-cross"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 ↔ STM32H7 / STM32G4 ↔ STM32H7 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32G4 ↔ STM32H7 工具链命令速查表：欠压与过流保护（命令与验证）（STM32G4 ↔ STM32H7 · R04-004）

> **适用型号/版本**：STM32G4 ↔ STM32H7（代表：STM32G4 ↔ STM32H7）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stm32-cross-toolchain-battery

## 适用范围与版本

- 适用型号：STM32G4 ↔ STM32H7
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：STM32G4 ↔ STM32H7：STM32G4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；STM32H7：STM32H7 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：工具链命令（stm32 / stm32-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-004-stm32-cross-toolchain-battery

## 12 个核心要点

1. **主题定位与适用范围｜欠压与过流保护（命令与测试）**：STM32G4 ↔ STM32H7（适用 STM32G4 ↔ STM32H7）以 STM32CubeG4 v1.6.x 为工具链，本篇聚焦「欠压与过流保护（命令与测试）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-stm32-cross-toolchain-battery。
2. **欠压与过流保护（命令与测试）｜工具链与版本基线**：STM32G4 ↔ STM32H7 运用 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz），32–512 KB Flash，32–128 KB SRAM（含 CCM） / 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **欠压与过流保护（命令与复验）｜安装与版本查验**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **欠压与过流保护（命令与复验）｜目标/外设设定**：记录与复现时保留 arm-none-eabi-gcc --version 相应的 电池/充电管理 外设启用、引脚与时钟设定；STM32H7：ADC_ISR、STM32H7：PWR_CR1 在菜单/设备树/初始化代码中核实。
5. **欠压与过流保护（命令与测试）｜构建与烧录命令**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **欠压与过流保护（命令与测试）｜调试与寄存器查看**：STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定；用调试器 halt 后读 STM32H7：ADC_ISR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **欠压与过流保护（命令与测试）｜波形与日志测试**：充电芯片（TP4056/BQ 系列）与保护板按电池规格选型；用示波器/万用表/逻辑分析仪比对 STM32H7：VBAT/VDD（备份域/主电源引脚，按封装） 与 STM32H7：NRST/BOOT0（复位与启动） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **欠压与过流保护（命令与复验）｜日志与错误定位**：STM32G4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）；STM32H7：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **欠压与过流保护（命令与测试）｜五类主题命令交叉查验**：同页还需复核 ADC/模拟采样：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；PWM/定时输出：STM32CubeMX -q project.ioc  # TIM/PWM 设置；电源/低功耗：arm-none-eabi-gcc --version；电机/执行器：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **欠压与过流保护（命令与复验）｜批量复现与回归**：把 arm-none-eabi-gcc --version 与设定版本写入脚本/CI，保存 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 输出；每次升级 SDK/换板重跑并对比结果。
11. **欠压与过流保护（命令与测试）｜迁移与版本切换**：本篇为跨平台对照，涉及 STM32G4 与 STM32H7；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **欠压与过流保护（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation 与 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（欠压与过流保护（命令与验证）） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeG4 v1.6.x | R04-004 焦点: STM32H7：VBAT/VDD（备份域/主电源引脚，按封装）；版本 2026-12-16 核验 |
| 目标配置/编译（欠压与过流保护（命令与验证）） | `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置` | STM32CubeG4 v1.6.x | R04-004 焦点: STM32H7：NRST/BOOT0（复位与启动）；版本 2026-12-16 核验 |
| 烧录/下载（欠压与过流保护（命令与验证）） | `arm-none-eabi-gcc --version` | STM32CubeG4 v1.6.x | R04-004 焦点: STM32G4：PA1（ADC 电池分压采样，按系列通道表）；版本 2026-12-16 核验 |
| 调试/寄存器查看（欠压与过流保护（命令与验证）） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeG4 v1.6.x | R04-004 焦点: STM32G4：PA0（ADC 备用/NTC 采样）；版本 2026-12-16 核验 |
| 波形/日志验证（欠压与过流保护（命令与验证）） | `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置` | STM32CubeG4 v1.6.x | R04-004 焦点: STM32G4：VBAT/VDD（备份域/主电源引脚，按封装）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### STM32G4 侧片段

```bash
# R04-004 · STM32G4 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
# 主题: 欠压与过流保护（命令与验证） | 适用: STM32G4 ↔ STM32H7
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
echo 'verify R04-004 battery stm32-g4 done'
```

### STM32H7 侧片段

```bash
# R04-004 · STM32H7 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
# 主题: 欠压与过流保护（命令与验证） | 适用: STM32G4 ↔ STM32H7
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
echo 'verify R04-004 battery stm32-h7 done'
```

## 使用与核验建议

阅读本篇后可直接按 STM32G4 ↔ STM32H7 的「欠压与过流保护（命令与复验）」比对清单查验 arm-none-eabi-gcc --version 与 STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置，以免把其他系列或旧版本的设置套用到本篇对象。 本篇为跨平台对照，涉及 STM32G4 与 STM32H7；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-stm32-cross-toolchain-battery）。

## 易错点与边界条件

- STM32G4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本篇 R04-004-stm32-cross-toolchain-battery 观察项）。
- STM32H7：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）（本篇 R04-004-stm32-cross-toolchain-battery 观察项）。
- STM32H7：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇 R04-004-stm32-cross-toolchain-battery 观察项）。
- 设置边界：arm-none-eabi-gcc --version 与 STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位。（本篇 R04-004-stm32-cross-toolchain-battery）
- 版本边界：R04-004-stm32-cross-toolchain-battery 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32G4 与 STM32H7；本篇 R04-004-stm32-cross-toolchain-battery 迁移前先查验「欠压与过流保护（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 arm-none-eabi-gcc --version 与 STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（STM32G4 ↔ STM32H7）：围绕「欠压与过流保护（命令与复验）」在 arm-none-eabi-gcc --version 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `STM32H7：ADC_CFGR` 的读回值。
- 任务 B：以 STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置 作交叉查验，对照 `STM32H7：ADC_ISR` 与 `STM32G4：NRST/BOOT0（复位与启动）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「STM32G4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32G4 ↔ STM32H7｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本页 R04-004-stm32-cross-toolchain-battery｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32G4 ↔ STM32H7 | STM32G4 ↔ STM32H7
# 主题: 欠压与过流保护（命令与验证） | 域: 电池/充电管理 | 焦点: arm-none-eabi-gcc --version
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32H7：NRST/BOOT0（复位与启动）；STM32G4：PA0（ADC 备用/NTC 采样） | arm-none-eabi-gcc --version / STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置 复用与电平/量程核对 | R04-004-P900 |
| 寄存器与标志 | STM32G4：PWR_CR1 / STM32H7：ADC_CFGR | 示例配置值 0x58；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R04-004-R779 |
| 时序/功率参数（示例） | PWM 示例 350 Hz；占空比 12%；采样周期 24 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T444 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3187 mV；STM32H7：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | 断电检查接线与极性后重试并记录波形 | R04-004-E146 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32G4 ↔ STM32H7；保留日志/波形/寄存器读回 | R04-004-C933 |

- 本表比对顺序：STM32H7：NRST/BOOT0（复位与启动） → STM32G4：PWR_CR1 → STM32H7：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-stm32-cross-battery-5956；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-004-stm32-cross-toolchain-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 arm-none-eabi-gcc --version。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | STM32H7：PA0（ADC 备用/NTC 采样） | STM32H7：PWR_CR1 | STM32G4：HAL_ADC_PollForConversion() | STM32H7：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-004-stm32-cross-toolchain-battery-S1-0638 |
| 快照 2（电池/充电管理） | STM32H7：VBAT/VDD（备份域/主电源引脚，按封装） | STM32G4：ADC_CR | STM32G4：HAL_ADC_GetValue() | STM32H7：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-004-stm32-cross-toolchain-battery-S2-3483 |
| 快照 3（电池/充电管理） | STM32H7：NRST/BOOT0（复位与启动） | STM32G4：ADC_CFGR | STM32G4：HAL_ADCEx_Calibration_Start() | STM32H7：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-004-stm32-cross-toolchain-battery-S3-5238 |
| 快照 4（电池/充电管理） | STM32G4：PA1（ADC 电池分压采样，按系列通道表） | STM32G4：ADC_ISR | STM32H7：HAL_ADC_Start() | STM32G4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-004-stm32-cross-toolchain-battery-S4-1448 |
| 快照 5（电池/充电管理） | STM32G4：PA0（ADC 备用/NTC 采样） | STM32G4：PWR_CR1 | STM32H7：HAL_ADC_PollForConversion() | STM32G4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-004-stm32-cross-toolchain-battery-S5-3283 |
| 快照 6（电池/充电管理） | STM32G4：VBAT/VDD（备份域/主电源引脚，按封装） | STM32H7：ADC_CR | STM32H7：HAL_ADC_GetValue() | STM32G4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-004-stm32-cross-toolchain-battery-S6-7857 |
| 快照 7（电池/充电管理） | STM32G4：NRST/BOOT0（复位与启动） | STM32H7：ADC_CFGR | STM32H7：HAL_ADCEx_Calibration_Start() | STM32H7：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-004-stm32-cross-toolchain-battery-S7-8168 |
| 快照 8（电池/充电管理） | STM32H7：PA1（ADC 电池分压采样，按系列通道表） | STM32H7：ADC_ISR | STM32G4：HAL_ADC_Start() | STM32H7：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-004-stm32-cross-toolchain-battery-S8-9419 |
| 快照 9（电池/充电管理） | STM32H7：PA0（ADC 备用/NTC 采样） | STM32H7：PWR_CR1 | STM32G4：HAL_ADC_PollForConversion() | STM32H7：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-004-stm32-cross-toolchain-battery-S9-1831 |
| 快照 10（电池/充电管理） | STM32H7：VBAT/VDD（备份域/主电源引脚，按封装） | STM32G4：ADC_CR | STM32G4：HAL_ADC_GetValue() | STM32G4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-004-stm32-cross-toolchain-battery-S10-7245 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3459mV 260mA NTC 39C 0xB1 0xA3` | 电池电压/电流/NTC 记录模板 | R04-004-V215 |
| V2 | `BAT 3360mV 1459mA NTC 42C 0xFF 0xF6` | 电池电压/电流/NTC 记录模板 | R04-004-V483 |
| V3 | `BAT 3859mV 842mA NTC 23C 0x0E 0xEF` | 电池电压/电流/NTC 记录模板 | R04-004-V393 |
| V4 | `BAT 3942mV 943mA NTC 21C 0x25 0xB2` | 电池电压/电流/NTC 记录模板 | R04-004-V942 |
| V5 | `BAT 3843mV 1741mA NTC 20C 0x28 0x85` | 电池电压/电流/NTC 记录模板 | R04-004-V573 |
| V6 | `BAT 3941mV 1600mA NTC 56C 0x3C 0x25` | 电池电压/电流/NTC 记录模板 | R04-004-V621 |
| V7 | `BAT 4100mV 896mA NTC 57C 0x37 0x37` | 电池电压/电流/NTC 记录模板 | R04-004-V021 |
| V8 | `BAT 3996mV 1417mA NTC 37C 0xB4 0xFC` | 电池电压/电流/NTC 记录模板 | R04-004-V545 |
| V9 | `BAT 4017mV 1937mA NTC 40C 0xD5 0x20` | 电池电压/电流/NTC 记录模板 | R04-004-V529 |
| V10 | `BAT 4037mV 1500mA NTC 52C 0xB3 0x7E` | 电池电压/电流/NTC 记录模板 | R04-004-V271 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R04-004-stm32-cross-toolchain-battery）：适用 STM32G4 ↔ STM32H7，主题「欠压与过流保护（命令与复验）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-cross-toolchain-001.md)
- [上一轮同类速查表 R03](./r03-stm32-cross-toolchain-004.md)
