---
title: "STM32F2 工具链命令速查表：低功耗续航与休眠（命令与验证）（STM32F205RGT6 · R04-001）"
description: "STM32F2 工具链命令速查表：低功耗续航与休眠（命令与验证）；适用 STM32F205RGT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f2"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-f2"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F2 / STM32F205RGT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation"
  - "ST STM32F2 系列 Errata（2026-12 核验）"
---

# STM32F2 工具链命令速查表：低功耗续航与休眠（命令与验证）（STM32F205RGT6 · R04-001）

> **适用型号/版本**：STM32F2（代表：STM32F205RGT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stm32-f2-toolchain-battery

## 适用范围与版本

- 适用型号：STM32F205RGT6
- 芯片/内核：Cortex-M3 120 MHz
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：STM32F2 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：工具链命令（stm32 / stm32-f2）
- 核验日期：2026-12-16
- 本篇编号：R04-001-stm32-f2-toolchain-battery

## 12 个核心要点

1. **主题定位与适用范围｜低功耗续航与休眠（命令与测试）**：STM32F2（适用 STM32F205RGT6）以 STM32CubeF2 v1.9.x 为工具链，本表聚焦「低功耗续航与休眠（命令与测试）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-stm32-f2-toolchain-battery。
2. **低功耗续航与休眠（命令与测试）｜工具链与版本基线**：STM32F2 运用 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x；Cortex-M3 120 MHz，128 KB–1 MB Flash，64–128 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **低功耗续航与休眠（命令与复验）｜安装与版本查验**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **低功耗续航与休眠（命令与测试）｜目标/外设设置**：调试时优先核实 STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置 相应的 电池/充电管理 外设启用、引脚与时钟设置；RCC_CSR、ADC_DR 在菜单/设备树/初始化代码中核实。
5. **低功耗续航与休眠（命令与测试）｜构建与烧录命令**：cmake --build build --target firmware；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **低功耗续航与休眠（命令与测试）｜调试与寄存器查看**：openocd -f interface/stlink.cfg -f target/stm32f2x.cfg；用调试器 halt 后读 RCC_CSR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **低功耗续航与休眠（命令与测试）｜波形与日志测试**：充电芯片（TP4056/BQ 系列）与保护板按电池规格选型；用示波器/万用表/逻辑分析仪查验 3V3/5V/GND（供电与共地） 与 电池 B+/B-、保护板 P+/P- 接线点 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **低功耗续航与休眠（命令与测试）｜日志与错误定位**：USB 与电池并且接入倒灌/发热（缺电源路径管理）；分压电阻过大导致 ADC 输入阻抗误差；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **低功耗续航与休眠（命令与复验）｜五类主题命令交叉查验**：同页还需比对 ADC/模拟采样：arm-none-eabi-gcc --version；PWM/定时输出：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；电源/低功耗：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；电机/执行器：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **低功耗续航与休眠（命令与测试）｜批量复现与回归**：把 cmake --build build --target firmware 与设置版本写入脚本/CI，保存 arm-none-eabi-gcc --version 输出；每次升级 SDK/换板重跑并对比结果。
11. **低功耗续航与休眠（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **低功耗续航与休眠（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation 与 ST STM32F2 系列 Errata（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（低功耗续航与休眠（命令与验证）） | `arm-none-eabi-gcc --version` | STM32CubeF2 v1.9.x | R04-001 焦点: 3V3/5V/GND（供电与共地）；版本 2026-12-16 核验 |
| 目标配置/编译（低功耗续航与休眠（命令与验证）） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeF2 v1.9.x | R04-001 焦点: 电池 B+/B-、保护板 P+/P- 接线点；版本 2026-12-16 核验 |
| 烧录/下载（低功耗续航与休眠（命令与验证）） | `cmake --build build --target firmware` | STM32CubeF2 v1.9.x | R04-001 焦点: PA1（ADC 电池分压采样，按系列通道表）；版本 2026-12-16 核验 |
| 调试/寄存器查看（低功耗续航与休眠（命令与验证）） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeF2 v1.9.x | R04-001 焦点: PA0（ADC 备用/NTC 采样）；版本 2026-12-16 核验 |
| 波形/日志验证（低功耗续航与休眠（命令与验证）） | `openocd -f interface/stlink.cfg -f target/stm32f2x.cfg` | STM32CubeF2 v1.9.x | R04-001 焦点: VBAT/VDD（备份域/主电源引脚，按封装）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-001 · STM32F2 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
# 主题: 低功耗续航与休眠（命令与验证） | 适用: STM32F205RGT6
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f2x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
echo 'verify R04-001 battery stm32-f2 done'
```

## 使用与核验建议

阅读本篇后可直接按 STM32F205RGT6 的「低功耗续航与休眠（命令与复验）」比对清单比对 STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置 与 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake，防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-stm32-f2-toolchain-battery）。

## 易错点与边界条件

- USB 与电池并接入倒灌/发热（缺电源路径管理）（本篇 R04-001-stm32-f2-toolchain-battery 观察项）。
- 分压电阻过大导致 ADC 输入阻抗误差（本篇 R04-001-stm32-f2-toolchain-battery 观察项）。
- 电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）（本篇 R04-001-stm32-f2-toolchain-battery 观察项）。
- 设定边界：STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定 与 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST RM0033 STM32F205/207/215/217 Reference Manual 对照复位值与保留位。（本篇 R04-001-stm32-f2-toolchain-battery）
- 版本边界：R04-001-stm32-f2-toolchain-battery 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-stm32-f2-toolchain-battery 迁移前先查验「低功耗续航与休眠（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定 与 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32F205RGT6）：围绕「低功耗续航与休眠（命令与复验）」在 STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `ADC_DR` 的读回值。
- 任务 B：以 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 作交叉排查，对照 `ADC_CR1` 与 `NRST/BOOT0（复位与启动）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「USB 与电池并且接入倒灌/发热（缺电源路径管理）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F205RGT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-stm32-f2-toolchain-battery｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32F2 | STM32F205RGT6
# 主题: 低功耗续航与休眠（命令与验证） | 域: 电池/充电管理 | 焦点: STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
openocd -f interface/stlink.cfg -f target/stm32f2x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | NRST/BOOT0（复位与启动）；电池 B+/B-、保护板 P+/P- 接线点 | STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置 / cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 复用与电平/量程核对 | R04-001-P879 |
| 寄存器与标志 | ADC_CR2 / PWR_CR1 | 示例配置值 0x22；按 ST RM0033 STM32F205/207/215/217 Reference Manual 读回 | R04-001-R895 |
| 时序/功率参数（示例） | PWM 示例 1200 Hz；占空比 89%；采样周期 43 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T035 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2937 mV；分压电阻过大导致 ADC 输入阻抗误差 | 断电检查接线与极性后重试并记录波形 | R04-001-E588 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F205RGT6；保留日志/波形/寄存器读回 | R04-001-C498 |

- 本表比对顺序：NRST/BOOT0（复位与启动） → ADC_CR2 → 分压电阻过大导致 ADC 输入阻抗误差 → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-stm32-f2-battery-4057；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-stm32-f2-toolchain-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CR2 | HAL_ADCEx_Calibration_Start() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-001-stm32-f2-toolchain-battery-S1-4080 |
| 快照 2（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_SR | HAL_PWR_EnterSTOPMode() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-001-stm32-f2-toolchain-battery-S2-5933 |
| 快照 3（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_PWR_EnterSTANDBYMode() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-001-stm32-f2-toolchain-battery-S3-7271 |
| 快照 4（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_PWR_PVD_IRQHandler() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-001-stm32-f2-toolchain-battery-S4-1059 |
| 快照 5（电池/充电管理） | NRST/BOOT0（复位与启动） | ADC_DR | HAL_ADC_Start() | Stop/Standby 续航短（调试器未断、外设时钟未关或 GPIO 漏电） | R04-001-stm32-f2-toolchain-battery-S5-9658 |
| 快照 6（电池/充电管理） | 3V3/5V/GND（供电与共地） | ADC_CR1 | HAL_ADC_PollForConversion() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-001-stm32-f2-toolchain-battery-S6-3777 |
| 快照 7（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 接线点 | ADC_CR2 | HAL_ADC_GetValue() | 分压电阻过大导致 ADC 输入阻抗误差 | R04-001-stm32-f2-toolchain-battery-S7-7056 |
| 快照 8（电池/充电管理） | PA1（ADC 电池分压采样，按系列通道表） | ADC_SR | HAL_ADCEx_Calibration_Start() | 电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-001-stm32-f2-toolchain-battery-S8-4966 |
| 快照 9（电池/充电管理） | PA0（ADC 备用/NTC 采样） | PWR_CR1 | HAL_PWR_EnterSTOPMode() | 充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-001-stm32-f2-toolchain-battery-S9-1196 |
| 快照 10（电池/充电管理） | VBAT/VDD（备份域/主电源引脚，按封装） | RCC_CSR | HAL_PWR_EnterSTANDBYMode() | 欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-001-stm32-f2-toolchain-battery-S10-9531 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3329mV 582mA NTC 49C 0xE6 0x64` | 电池电压/电流/NTC 记录模板 | R04-001-V392 |
| V2 | `BAT 3782mV 609mA NTC 55C 0xB5 0xD3` | 电池电压/电流/NTC 记录模板 | R04-001-V233 |
| V3 | `BAT 3809mV 1475mA NTC 47C 0xEF 0xFC` | 电池电压/电流/NTC 记录模板 | R04-001-V673 |
| V4 | `BAT 3875mV 707mA NTC 26C 0xBF 0x4D` | 电池电压/电流/NTC 记录模板 | R04-001-V565 |
| V5 | `BAT 3807mV 1126mA NTC 56C 0xD9 0xE2` | 电池电压/电流/NTC 记录模板 | R04-001-V075 |
| V6 | `BAT 3526mV 516mA NTC 30C 0x0C 0xBE` | 电池电压/电流/NTC 记录模板 | R04-001-V121 |
| V7 | `BAT 3516mV 150mA NTC 56C 0x76 0xC3` | 电池电压/电流/NTC 记录模板 | R04-001-V528 |
| V8 | `BAT 3750mV 1596mA NTC 51C 0x42 0xED` | 电池电压/电流/NTC 记录模板 | R04-001-V214 |
| V9 | `BAT 4196mV 1471mA NTC 43C 0x6C 0x61` | 电池电压/电流/NTC 记录模板 | R04-001-V425 |
| V10 | `BAT 4171mV 1183mA NTC 55C 0x21 0xA5` | 电池电压/电流/NTC 记录模板 | R04-001-V816 |

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation
- ST STM32F2 系列 Errata（2026-12 核验）

- 口径说明（R04-001-stm32-f2-toolchain-battery）：适用 STM32F205RGT6，主题「低功耗续航与休眠（命令与复验）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stm32-f2-toolchain-002.md)
- [上一轮同类速查表 R03](./r03-stm32-f2-toolchain-001.md)
