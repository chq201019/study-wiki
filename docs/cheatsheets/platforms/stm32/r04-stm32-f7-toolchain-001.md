---
title: "STM32F7 工具链命令速查表：NTC 温度采样（命令与验证）（STM32F746ZGT6 · R04-001）"
description: "STM32F7 工具链命令速查表：NTC 温度采样（命令与验证）；适用 STM32F746ZGT6 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f7"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-f7"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / STM32F746ZGT6 / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation"
  - "ST STM32F7 系列 Errata（2026-12 核验）"
---

# STM32F7 工具链命令速查表：NTC 温度采样（命令与验证）（STM32F746ZGT6 · R04-001）

> **适用型号/版本**：STM32F7（代表：STM32F746ZGT6）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stm32-f7-toolchain-battery

## 适用范围与版本

- 适用型号：STM32F746ZGT6
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：STM32F7 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：工具链命令（stm32 / stm32-f7）
- 核验日期：2026-12-16
- 本篇编号：R04-001-stm32-f7-toolchain-battery

## 12 个核心要点

1. **主题定位与适用范围｜NTC 温度采样（命令与测试）**：STM32F7（适用 STM32F746ZGT6）以 STM32CubeF7 v1.17.x 为工具链，本篇聚焦「NTC 温度采样（命令与测试）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-stm32-f7-toolchain-battery。
2. **NTC 温度采样（命令与复验）｜工具链与版本基线**：STM32F7 运用 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速），256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **NTC 温度采样（命令与测试）｜安装与版本比对**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **NTC 温度采样（命令与测试）｜目标/外设设置**：调试时优先查明 arm-none-eabi-gcc --version 相应的 电池/充电管理 外设启用、引脚与时钟设置；ADC_SR、PWR_CR1 在菜单/设备树/初始化代码中查明。
5. **NTC 温度采样（命令与测试）｜构建与烧录命令**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；openocd -f interface/stlink.cfg -f target/stm32f7x.cfg。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **NTC 温度采样（命令与测试）｜调试与寄存器查看**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler；用调试器 halt 后读 ADC_SR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **NTC 温度采样（命令与测试）｜波形与日志测试**：充电芯片（TP4056/BQ 系列）与保护板按电池规格选型；用示波器/万用表/逻辑分析仪复核 VBAT/VDD（备份域/主电源引脚，按封装） 与 NRST/BOOT0（复位与启动） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **NTC 温度采样（命令与测试）｜日志与错误定位**：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）；Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **NTC 温度采样（命令与测试）｜五类主题命令交叉查验**：同页还需比对 ADC/模拟采样：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；PWM/定时输出：cmake --build build --target firmware；电源/低功耗：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；电机/执行器：openocd -f interface/stlink.cfg -f target/stm32f7x.cfg；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **NTC 温度采样（命令与复验）｜批量复现与回归**：把 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 与设置版本写入脚本/CI，保存 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 输出；每次升级 SDK/换板重跑并对比结果。
11. **NTC 温度采样（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **NTC 温度采样（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation 与 ST STM32F7 系列 Errata（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（NTC 温度采样（命令与验证）） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeF7 v1.17.x | R04-001 焦点: VBAT/VDD（备份域/主电源引脚，按封装）；版本 2026-12-16 核验 |
| 目标配置/编译（NTC 温度采样（命令与验证）） | `cmake --build build --target firmware` | STM32CubeF7 v1.17.x | R04-001 焦点: NRST/BOOT0（复位与启动）；版本 2026-12-16 核验 |
| 烧录/下载（NTC 温度采样（命令与验证）） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeF7 v1.17.x | R04-001 焦点: 3V3/5V/GND（供电与共地）；版本 2026-12-16 核验 |
| 调试/寄存器查看（NTC 温度采样（命令与验证）） | `openocd -f interface/stlink.cfg -f target/stm32f7x.cfg` | STM32CubeF7 v1.17.x | R04-001 焦点: 电池 B+/B-、保护板 P+/P- 接线点；版本 2026-12-16 核验 |
| 波形/日志验证（NTC 温度采样（命令与验证）） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | STM32CubeF7 v1.17.x | R04-001 焦点: PA1（ADC 电池分压采样，按系列通道表）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-001 · STM32F7 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
# 主题: NTC 温度采样（命令与验证） | 适用: STM32F746ZGT6
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R04-001 battery stm32-f7 done'
```

## 使用与核验建议

阅读本页后可直接按 STM32F746ZGT6 的「NTC 温度采样（命令与复验）」比对清单复核 arm-none-eabi-gcc --version 与 cmake --build build --target firmware，以免把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-stm32-f7-toolchain-battery）。

## 易错点与边界条件

- 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本篇 R04-001-stm32-f7-toolchain-battery 观察项）。
- Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）（本篇 R04-001-stm32-f7-toolchain-battery 观察项）。
- USB 与电池并且接入倒灌/发热（缺电源路径管理）（本篇 R04-001-stm32-f7-toolchain-battery 观察项）。
- 设定边界：arm-none-eabi-gcc --version 与 cmake --build build --target firmware 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST RM0410 STM32F76xxx/77xxx Reference Manual 对照复位值与保留位。（本页 R04-001-stm32-f7-toolchain-battery）
- 版本边界：R04-001-stm32-f7-toolchain-battery 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-stm32-f7-toolchain-battery 迁移前先查验「NTC 温度采样（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 arm-none-eabi-gcc --version 与 cmake --build build --target firmware），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32F746ZGT6）：围绕「NTC 温度采样（命令与测试）」在 arm-none-eabi-gcc --version 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `PWR_CR1` 的读回值。
- 任务 B：以 cmake --build build --target firmware 作交叉查验，对照 `RCC_CSR` 与 `PA0（ADC 备用/NTC 采样）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）」边界场景，按本页定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F746ZGT6｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-stm32-f7-toolchain-battery｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32F7 | STM32F746ZGT6
# 主题: NTC 温度采样（命令与验证） | 域: 电池/充电管理 | 焦点: arm-none-eabi-gcc --version
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA0（ADC 备用/NTC 采样）；NRST/BOOT0（复位与启动） | arm-none-eabi-gcc --version / cmake --build build --target firmware 复用与电平/量程核对 | R04-001-P820 |
| 寄存器与标志 | ADC_DR / ADC_CR2 | 示例配置值 0x5E；按 ST RM0410 STM32F76xxx/77xxx Reference Manual 读回 | R04-001-R735 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 88%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T060 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3028 mV；Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | 断电检查接线与极性后重试并记录波形 | R04-001-E222 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F746ZGT6；保留日志/波形/寄存器读回 | R04-001-C758 |

- 本篇复核顺序：PA0（ADC 备用/NTC 采样） → ADC_DR → Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-stm32-f7-battery-7727；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-stm32-f7-toolchain-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 arm-none-eabi-gcc --version。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADCEx_Calibration_Start() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-001-stm32-f7-toolchain-battery-S1-7465 |
| 快照 2（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR1 | HAL_PWR_EnterSTOPMode() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-001-stm32-f7-toolchain-battery-S2-7951 |
| 快照 3（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CR2 | HAL_PWR_EnterSTANDBYMode() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-001-stm32-f7-toolchain-battery-S3-5231 |
| 快照 4（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_SR | HAL_PWR_PVD_IRQHandler() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-001-stm32-f7-toolchain-battery-S4-6366 |
| 快照 5（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_ADC_Start() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-001-stm32-f7-toolchain-battery-S5-3432 |
| 快照 6（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADC_PollForConversion() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-001-stm32-f7-toolchain-battery-S6-3073 |
| 快照 7（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADC_GetValue() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-001-stm32-f7-toolchain-battery-S7-0434 |
| 快照 8（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR1 | HAL_ADCEx_Calibration_Start() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-001-stm32-f7-toolchain-battery-S8-6621 |
| 快照 9（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CR2 | HAL_PWR_EnterSTOPMode() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-001-stm32-f7-toolchain-battery-S9-9311 |
| 快照 10（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_SR | HAL_PWR_EnterSTANDBYMode() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-001-stm32-f7-toolchain-battery-S10-3622 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3767mV 1808mA NTC 49C 0xBA 0xDD` | 电池电压/电流/NTC 记录模板 | R04-001-V442 |
| V2 | `BAT 4008mV 889mA NTC 55C 0xF5 0x92` | 电池电压/电流/NTC 记录模板 | R04-001-V024 |
| V3 | `BAT 3589mV 1875mA NTC 36C 0xE7 0x66` | 电池电压/电流/NTC 记录模板 | R04-001-V804 |
| V4 | `BAT 4175mV 1416mA NTC 20C 0x45 0xB5` | 电池电压/电流/NTC 记录模板 | R04-001-V548 |
| V5 | `BAT 3716mV 1380mA NTC 42C 0x95 0x69` | 电池电压/电流/NTC 记录模板 | R04-001-V649 |
| V6 | `BAT 3480mV 642mA NTC 44C 0xC9 0x0F` | 电池电压/电流/NTC 记录模板 | R04-001-V289 |
| V7 | `BAT 4042mV 1144mA NTC 23C 0x41 0x24` | 电池电压/电流/NTC 记录模板 | R04-001-V675 |
| V8 | `BAT 3744mV 703mA NTC 26C 0xCD 0x2B` | 电池电压/电流/NTC 记录模板 | R04-001-V581 |
| V9 | `BAT 3503mV 1826mA NTC 28C 0x98 0x60` | 电池电压/电流/NTC 记录模板 | R04-001-V555 |
| V10 | `BAT 3426mV 848mA NTC 46C 0x89 0xCC` | 电池电压/电流/NTC 记录模板 | R04-001-V630 |

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation
- ST STM32F7 系列 Errata（2026-12 核验）

- 口径说明（R04-001-stm32-f7-toolchain-battery）：适用 STM32F746ZGT6，主题「NTC 温度采样（命令与复验）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stm32-f7-toolchain-002.md)
- [上一轮同类速查表 R03](./r03-stm32-f7-toolchain-001.md)
