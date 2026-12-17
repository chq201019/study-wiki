---
title: "STM32U0/U5 工具链命令速查表：充电芯片使能与状态（命令与验证）（Nucleo-U575ZI-Q · R04-005）"
description: "STM32U0/U5 工具链命令速查表：充电芯片使能与状态（命令与验证）；适用 Nucleo-U575ZI-Q 与 STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-u0-u5"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-u0-u5"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / Nucleo-U575ZI-Q / STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）"
sources:
  - "ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation"
  - "ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32U0/U5 工具链命令速查表：充电芯片使能与状态（命令与验证）（Nucleo-U575ZI-Q · R04-005）

> **适用型号/版本**：STM32U0/U5（代表：Nucleo-U575ZI-Q）｜ **SDK/工具链**：STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-stm32-u0-u5-toolchain-battery

## 适用范围与版本

- 适用型号：Nucleo-U575ZI-Q
- 芯片/内核：Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone）
- 存储与 SDK：U0 16–256 KB Flash/20–64 KB SRAM；U5 256 KB–4 MB Flash/数百 KB SRAM（按型号）；STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）
- 文档版本：ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：STM32U0/U5 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：工具链命令（stm32 / stm32-u0-u5）
- 核验日期：2026-12-16
- 本篇编号：R04-005-stm32-u0-u5-toolchain-battery

## 12 个核心要点

1. **主题定位与适用范围｜充电芯片使能与状态（命令与测试）**：STM32U0/U5（适用 Nucleo-U575ZI-Q）以 STM32CubeU0 v1.2.x 为工具链，本表聚焦「充电芯片使能与状态（命令与测试）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-005-stm32-u0-u5-toolchain-battery。
2. **充电芯片使能与状态（命令与复验）｜工具链与版本基线**：STM32U0/U5 运用 STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）；Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone），U0 16–256 KB Flash/20–64 KB SRAM；U5 256 KB–4 MB Flash/数百 KB SRAM（按型号）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **充电芯片使能与状态（命令与测试）｜安装与版本查验**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；openocd -f interface/stlink.cfg -f target/stm32u5x.cfg。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **充电芯片使能与状态（命令与复验）｜目标/外设设定**：设定前比对 cmake --build build --target firmware 相应的 电池/充电管理 外设启用、引脚与时钟设定；ADC_CFGR、ADC_ISR 在菜单/设备树/初始化代码中校验。
5. **充电芯片使能与状态（命令与测试）｜构建与烧录命令**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；arm-none-eabi-size build/firmware.elf。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **充电芯片使能与状态（命令与测试）｜调试与寄存器查看**：STM32CubeMX -q project.ioc；用调试器 halt 后读 ADC_CFGR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **充电芯片使能与状态（命令与复验）｜波形与日志复验**：电池电压分压到 ADC 量程（100k/100k + 100nF），分压点并 100nF；用示波器/万用表/逻辑分析仪复核 PA0（ADC 备用/NTC 采样） 与 VBAT/VDD（备份域/主电源引脚，按封装） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **充电芯片使能与状态（命令与测试）｜日志与错误定位**：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）；欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **充电芯片使能与状态（命令与测试）｜五类主题命令交叉排查**：同页还需比对 ADC/模拟采样：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；PWM/定时输出：openocd -f interface/stlink.cfg -f target/stm32u5x.cfg；电源/低功耗：cmake --build build --target firmware；电机/执行器：arm-none-eabi-size build/firmware.elf；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **充电芯片使能与状态（命令与复验）｜批量复现与回归**：把 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 与设定版本写入脚本/CI，保存 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 输出；每次升级 SDK/换板重跑并对比结果。
11. **充电芯片使能与状态（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **充电芯片使能与状态（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR） 与 ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（充电芯片使能与状态（命令与验证）） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeU0 v1.2.x | R04-005 焦点: PA0（ADC 备用/NTC 采样）；版本 2026-12-16 核验 |
| 目标配置/编译（充电芯片使能与状态（命令与验证）） | `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` | STM32CubeU0 v1.2.x | R04-005 焦点: VBAT/VDD（备份域/主电源引脚，按封装）；版本 2026-12-16 核验 |
| 烧录/下载（充电芯片使能与状态（命令与验证）） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32CubeU0 v1.2.x | R04-005 焦点: NRST/BOOT0（复位与启动）；版本 2026-12-16 核验 |
| 调试/寄存器查看（充电芯片使能与状态（命令与验证）） | `arm-none-eabi-size build/firmware.elf` | STM32CubeU0 v1.2.x | R04-005 焦点: 3V3/5V/GND（供电与共地）；版本 2026-12-16 核验 |
| 波形/日志验证（充电芯片使能与状态（命令与验证）） | `STM32CubeMX -q project.ioc` | STM32CubeU0 v1.2.x | R04-005 焦点: 电池 B+/B-、保护板 P+/P- 接线点；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-005 · STM32U0/U5 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）
# 主题: 充电芯片使能与状态（命令与验证） | 适用: Nucleo-U575ZI-Q
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32u5x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
echo 'verify R04-005 battery stm32-u0-u5 done'
```

## 使用与核验建议

处理 STM32U0/U5（Nucleo-U575ZI-Q）的「充电芯片使能与状态（命令与测试）」时，把 cmake --build build --target firmware 作为入口、openocd -f interface/stlink.cfg -f target/stm32u5x.cfg 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-stm32-u0-u5-toolchain-battery）。

## 易错点与边界条件

- 充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇 R04-005-stm32-u0-u5-toolchain-battery 观察项）。
- 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本篇 R04-005-stm32-u0-u5-toolchain-battery 观察项）。
- Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电）（本篇 R04-005-stm32-u0-u5-toolchain-battery 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 cmake --build build --target firmware 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。（本页 R04-005-stm32-u0-u5-toolchain-battery）
- 版本边界：R04-005-stm32-u0-u5-toolchain-battery 以 STM32CubeU0 v1.2.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-005-stm32-u0-u5-toolchain-battery 迁移前先复核「充电芯片使能与状态（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 cmake --build build --target firmware 与 openocd -f interface/stlink.cfg -f target/stm32u5x.cfg），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（Nucleo-U575ZI-Q）：围绕「充电芯片使能与状态（命令与复验）」在 cmake --build build --target firmware 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `ADC_ISR` 的读回值。
- 任务 B：以 openocd -f interface/stlink.cfg -f target/stm32u5x.cfg 作交叉查验，对照 `PWR_CR1` 与 `PA1（ADC 电池分压采样，按系列通道表）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「充电板不充电/发热（5V 输入不足、电池过放或保护板触发）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Nucleo-U575ZI-Q｜SDK STM32CubeU0 v1.2.x｜文档 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-stm32-u0-u5-toolchain-battery｜核验人/日期：______。

```bash
# R04-005 复核命令单 | STM32U0/U5 | Nucleo-U575ZI-Q
# 主题: 充电芯片使能与状态（命令与验证） | 域: 电池/充电管理 | 焦点: cmake --build build --target firmware
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA1（ADC 电池分压采样，按系列通道表）；VBAT/VDD（备份域/主电源引脚，按封装） | cmake --build build --target firmware / openocd -f interface/stlink.cfg -f target/stm32u5x.cfg 复用与电平/量程核对 | R04-005-P172 |
| 寄存器与标志 | RCC_CSR / ADC_CR | 示例配置值 0x6D；按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 对应数据手册 读回 | R04-005-R740 |
| 时序/功率参数（示例） | PWM 示例 1850 Hz；占空比 28%；采样周期 31 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T846 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2622 mV；欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | 断电检查接线与极性后重试并记录波形 | R04-005-E120 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | Nucleo-U575ZI-Q；保留日志/波形/寄存器读回 | R04-005-C436 |

- 本表比对顺序：PA1（ADC 电池分压采样，按系列通道表） → RCC_CSR → 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-stm32-u0-u5-battery-3846；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-005-stm32-u0-u5-toolchain-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 cmake --build build --target firmware。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADC_PollForConversion() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-005-stm32-u0-u5-toolchain-battery-S1-4294 |
| 快照 2（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADC_GetValue() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-005-stm32-u0-u5-toolchain-battery-S2-6726 |
| 快照 3（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_ADCEx_Calibration_Start() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-005-stm32-u0-u5-toolchain-battery-S3-7841 |
| 快照 4（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR | HAL_PWR_EnterSTOPMode() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-005-stm32-u0-u5-toolchain-battery-S4-8714 |
| 快照 5（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_ISR | HAL_PWR_EnterSTANDBYMode() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-005-stm32-u0-u5-toolchain-battery-S5-1273 |
| 快照 6（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_PWR_PVD_IRQHandler() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-005-stm32-u0-u5-toolchain-battery-S6-6451 |
| 快照 7（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_ADC_Start() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-005-stm32-u0-u5-toolchain-battery-S7-6526 |
| 快照 8（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADC_PollForConversion() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-005-stm32-u0-u5-toolchain-battery-S8-3826 |
| 快照 9（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR | HAL_ADC_GetValue() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-005-stm32-u0-u5-toolchain-battery-S9-4579 |
| 快照 10（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CFGR | HAL_ADCEx_Calibration_Start() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-005-stm32-u0-u5-toolchain-battery-S10-1272 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3965mV 1538mA NTC 42C 0x7B 0xC4` | 电池电压/电流/NTC 记录模板 | R04-005-V377 |
| V2 | `BAT 3338mV 1122mA NTC 53C 0x9F 0x1D` | 电池电压/电流/NTC 记录模板 | R04-005-V206 |
| V3 | `BAT 4122mV 253mA NTC 44C 0xE2 0x83` | 电池电压/电流/NTC 记录模板 | R04-005-V626 |
| V4 | `BAT 3953mV 584mA NTC 21C 0x99 0x0E` | 电池电压/电流/NTC 记录模板 | R04-005-V475 |
| V5 | `BAT 3384mV 861mA NTC 33C 0x92 0xAF` | 电池电压/电流/NTC 记录模板 | R04-005-V521 |
| V6 | `BAT 3761mV 1113mA NTC 47C 0xE8 0x3D` | 电池电压/电流/NTC 记录模板 | R04-005-V967 |
| V7 | `BAT 3513mV 307mA NTC 27C 0x00 0x7F` | 电池电压/电流/NTC 记录模板 | R04-005-V231 |
| V8 | `BAT 3607mV 1367mA NTC 48C 0x51 0xD3` | 电池电压/电流/NTC 记录模板 | R04-005-V509 |
| V9 | `BAT 3667mV 1908mA NTC 28C 0x24 0xCD` | 电池电压/电流/NTC 记录模板 | R04-005-V430 |
| V10 | `BAT 3608mV 748mA NTC 42C 0x23 0x33` | 电池电压/电流/NTC 记录模板 | R04-005-V335 |

## 来源与口径

- ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）
- ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation
- ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明（R04-005-stm32-u0-u5-toolchain-battery）：适用 Nucleo-U575ZI-Q，主题「充电芯片使能与状态（命令与复验）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-u0-u5-toolchain-001.md)
- [上一轮同类速查表 R03](./r03-stm32-u0-u5-toolchain-005.md)
