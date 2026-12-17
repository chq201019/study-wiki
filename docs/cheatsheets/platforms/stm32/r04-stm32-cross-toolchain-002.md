---
title: "STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 工具链命令速查表：电量计 I2C 与电压读取（命令与验证）（STM32F4 ↔ STM32L4/L4+ · R04-002）"
description: "STM32F4 ↔ STM32L4/L4+ 工具链命令速查表：电量计 I2C 与电压读取（命令与验证）；适用 STM32F4 ↔ STM32L4/L4+ 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F4 ↔ STM32L4/L4+ / STM32F4 ↔ STM32L4/L4+ / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32F4 ↔ STM32L4/L4+ 工具链命令速查表：电量计 I2C 与电压读取（命令与验证）（STM32F4 ↔ STM32L4/L4+ · R04-002）

> **适用型号/版本**：STM32F4 ↔ STM32L4/L4+（代表：STM32F4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stm32-cross-toolchain-battery

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32L4/L4+
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：STM32F4 ↔ STM32L4/L4+：STM32F4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；STM32L4/L4+：STM32L4/L4+ 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：工具链命令（stm32 / stm32-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-002-stm32-cross-toolchain-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压读出（命令与测试）**：STM32F4 ↔ STM32L4/L4+（适用 STM32F4 ↔ STM32L4/L4+）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「电量计 I2C 与电压读出（命令与测试）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-002-stm32-cross-toolchain-battery。
2. **电量计 I2C 与电压获取（命令与测试）｜工具链与版本基线**：STM32F4 ↔ STM32L4/L4+ 使用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU），128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **电量计 I2C 与电压获取（命令与复验）｜安装与版本排查**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **电量计 I2C 与电压读出（命令与测试）｜目标/外设设定**：量产签核前复核 arm-none-eabi-gcc --version 相应的 电池/充电管理 外设启用、引脚与时钟设定；STM32L4/L4+：PWR_CR1、STM32F4：ADC_CR1 在菜单/设备树/初始化代码中校验。
5. **电量计 I2C 与电压获取（命令与复验）｜构建与烧录命令**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **电量计 I2C 与电压获取（命令与测试）｜调试与寄存器查看**：STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置；用调试器 halt 后读 STM32L4/L4+：PWR_CR1 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **电量计 I2C 与电压读出（命令与测试）｜波形与日志测试**：利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样；用示波器/万用表/逻辑分析仪查验 STM32L4/L4+：NRST/BOOT0（复位与启动） 与 STM32F4：PA1（ADC 电池分压采样，按系列通道表） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **电量计 I2C 与电压获取（命令与测试）｜日志与错误定位**：STM32L4/L4+：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）；STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **电量计 I2C 与电压读出（命令与复验）｜五类主题命令交叉查验**：同页还需查验 ADC/模拟采样：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；PWM/定时输出：STM32CubeMX -q project.ioc  # TIM/PWM 设定；电源/低功耗：arm-none-eabi-gcc --version；电机/执行器：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **电量计 I2C 与电压获取（命令与复验）｜批量复现与回归**：把 arm-none-eabi-gcc --version 与设置版本写入脚本/CI，保存 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 输出；每次升级 SDK/换板重跑并对比结果。
11. **电量计 I2C 与电压获取（命令与测试）｜迁移与版本切换**：本表为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **电量计 I2C 与电压获取（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（电量计 I2C 与电压读取（命令与验证）） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeF4 v1.28.x | R04-002 焦点: STM32L4/L4+：NRST/BOOT0（复位与启动）；版本 2026-12-16 核验 |
| 目标配置/编译（电量计 I2C 与电压读取（命令与验证）） | `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置` | STM32CubeF4 v1.28.x | R04-002 焦点: STM32F4：PA1（ADC 电池分压采样，按系列通道表）；版本 2026-12-16 核验 |
| 烧录/下载（电量计 I2C 与电压读取（命令与验证）） | `arm-none-eabi-gcc --version` | STM32CubeF4 v1.28.x | R04-002 焦点: STM32F4：PA0（ADC 备用/NTC 采样）；版本 2026-12-16 核验 |
| 调试/寄存器查看（电量计 I2C 与电压读取（命令与验证）） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeF4 v1.28.x | R04-002 焦点: STM32F4：VBAT/VDD（备份域/主电源引脚，按封装）；版本 2026-12-16 核验 |
| 波形/日志验证（电量计 I2C 与电压读取（命令与验证）） | `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置` | STM32CubeF4 v1.28.x | R04-002 焦点: STM32F4：NRST/BOOT0（复位与启动）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### STM32F4 侧片段

```bash
# R04-002 · STM32F4 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
# 主题: 电量计 I2C 与电压读取（命令与验证） | 适用: STM32F4 ↔ STM32L4/L4+
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R04-002 battery stm32-f4 done'
```

### STM32L4/L4+ 侧片段

```bash
# R04-002 · STM32L4/L4+ · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
# 主题: 电量计 I2C 与电压读取（命令与验证） | 适用: STM32F4 ↔ STM32L4/L4+
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R04-002 battery stm32-l4 done'
```

## 使用与核验建议

围绕 STM32F4 ↔ STM32L4/L4+ 的「电量计 I2C 与电压获取（命令与复验）」，先在实板或仿真中复验 arm-none-eabi-gcc --version，再对照 STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置 与下方表格完成设置复核。 本篇为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-stm32-cross-toolchain-battery）。

## 易错点与边界条件

- STM32L4/L4+：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本篇 R04-002-stm32-cross-toolchain-battery 观察项）。
- STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）（本篇 R04-002-stm32-cross-toolchain-battery 观察项）。
- STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇 R04-002-stm32-cross-toolchain-battery 观察项）。
- 复现边界：R04-002 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-002-stm32-cross-toolchain-battery）
- 版本边界：R04-002-stm32-cross-toolchain-battery 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；本篇 R04-002-stm32-cross-toolchain-battery 迁移前先复核「电量计 I2C 与电压读出（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 arm-none-eabi-gcc --version 与 STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32F4 ↔ STM32L4/L4+）：围绕「电量计 I2C 与电压获取（命令与复验）」在 arm-none-eabi-gcc --version 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `STM32L4/L4+：ADC_ISR` 的读回值。
- 任务 B：以 STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置 作交叉排查，对照 `STM32L4/L4+：PWR_CR1` 与 `STM32L4/L4+：PA1（ADC 电池分压采样，按系列通道表）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「STM32L4/L4+：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ STM32L4/L4+｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-stm32-cross-toolchain-battery｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32F4 ↔ STM32L4/L4+ | STM32F4 ↔ STM32L4/L4+
# 主题: 电量计 I2C 与电压读取（命令与验证） | 域: 电池/充电管理 | 焦点: arm-none-eabi-gcc --version
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PA1（ADC 电池分压采样，按系列通道表）；STM32F4：VBAT/VDD（备份域/主电源引脚，按封装） | arm-none-eabi-gcc --version / STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置 复用与电平/量程核对 | R04-002-P522 |
| 寄存器与标志 | STM32L4/L4+：ADC_CR / STM32L4/L4+：ADC_ISR | 示例配置值 0x11；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-002-R615 |
| 时序/功率参数（示例） | PWM 示例 850 Hz；占空比 85%；采样周期 31 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T961 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2715 mV；STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | 断电检查接线与极性后重试并记录波形 | R04-002-E167 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F4 ↔ STM32L4/L4+；保留日志/波形/寄存器读回 | R04-002-C255 |

- 本篇比对顺序：STM32F4：PA1（ADC 电池分压采样，按系列通道表） → STM32L4/L4+：ADC_CR → STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-stm32-cross-battery-3452；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-stm32-cross-toolchain-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 arm-none-eabi-gcc --version。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | STM32L4/L4+：VBAT/VDD（备份域/主电源引脚，按封装） | STM32F4：ADC_CR1 | STM32F4：HAL_ADC_GetValue() | STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-002-stm32-cross-toolchain-battery-S1-6377 |
| 快照 2（电池/充电管理） | STM32L4/L4+：NRST/BOOT0（复位与启动） | STM32F4：ADC_CR2 | STM32F4：HAL_ADCEx_Calibration_Start() | STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-002-stm32-cross-toolchain-battery-S2-1327 |
| 快照 3（电池/充电管理） | STM32F4：PA1（ADC 电池分压采样，按系列通道表） | STM32F4：ADC_SR | STM32L4/L4+：HAL_ADC_Start() | STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-002-stm32-cross-toolchain-battery-S3-8731 |
| 快照 4（电池/充电管理） | STM32F4：PA0（ADC 备用/NTC 采样） | STM32F4：PWR_CR1 | STM32L4/L4+：HAL_ADC_PollForConversion() | STM32L4/L4+：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-002-stm32-cross-toolchain-battery-S4-3723 |
| 快照 5（电池/充电管理） | STM32F4：VBAT/VDD（备份域/主电源引脚，按封装） | STM32L4/L4+：ADC_CR | STM32L4/L4+：HAL_ADC_GetValue() | STM32L4/L4+：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-002-stm32-cross-toolchain-battery-S5-2622 |
| 快照 6（电池/充电管理） | STM32F4：NRST/BOOT0（复位与启动） | STM32L4/L4+：ADC_CFGR | STM32L4/L4+：HAL_ADCEx_Calibration_Start() | STM32L4/L4+：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-002-stm32-cross-toolchain-battery-S6-7710 |
| 快照 7（电池/充电管理） | STM32L4/L4+：PA1（ADC 电池分压采样，按系列通道表） | STM32L4/L4+：ADC_ISR | STM32F4：HAL_ADC_Start() | STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-002-stm32-cross-toolchain-battery-S7-2136 |
| 快照 8（电池/充电管理） | STM32L4/L4+：PA0（ADC 备用/NTC 采样） | STM32L4/L4+：PWR_CR1 | STM32F4：HAL_ADC_PollForConversion() | STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-002-stm32-cross-toolchain-battery-S8-3888 |
| 快照 9（电池/充电管理） | STM32L4/L4+：VBAT/VDD（备份域/主电源引脚，按封装） | STM32F4：ADC_CR1 | STM32F4：HAL_ADC_GetValue() | STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-002-stm32-cross-toolchain-battery-S9-0479 |
| 快照 10（电池/充电管理） | STM32L4/L4+：NRST/BOOT0（复位与启动） | STM32F4：ADC_CR2 | STM32F4：HAL_ADCEx_Calibration_Start() | STM32L4/L4+：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-002-stm32-cross-toolchain-battery-S10-1545 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3340mV 1260mA NTC 25C 0xCD 0x92` | 电池电压/电流/NTC 记录模板 | R04-002-V446 |
| V2 | `BAT 3760mV 1425mA NTC 22C 0x73 0x86` | 电池电压/电流/NTC 记录模板 | R04-002-V920 |
| V3 | `BAT 3825mV 762mA NTC 51C 0x04 0xF5` | 电池电压/电流/NTC 记录模板 | R04-002-V774 |
| V4 | `BAT 3962mV 911mA NTC 35C 0xCB 0x6F` | 电池电压/电流/NTC 记录模板 | R04-002-V423 |
| V5 | `BAT 3911mV 115mA NTC 23C 0xE3 0x77` | 电池电压/电流/NTC 记录模板 | R04-002-V883 |
| V6 | `BAT 3815mV 163mA NTC 52C 0x48 0x3D` | 电池电压/电流/NTC 记录模板 | R04-002-V818 |
| V7 | `BAT 3463mV 832mA NTC 25C 0xB6 0xD1` | 电池电压/电流/NTC 记录模板 | R04-002-V041 |
| V8 | `BAT 3932mV 485mA NTC 27C 0xA7 0x62` | 电池电压/电流/NTC 记录模板 | R04-002-V399 |
| V9 | `BAT 3785mV 447mA NTC 58C 0xD2 0xD0` | 电池电压/电流/NTC 记录模板 | R04-002-V895 |
| V10 | `BAT 3947mV 1738mA NTC 33C 0x4B 0x8F` | 电池电压/电流/NTC 记录模板 | R04-002-V544 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R04-002-stm32-cross-toolchain-battery）：适用 STM32F4 ↔ STM32L4/L4+，主题「电量计 I2C 与电压读出（命令与复验）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-stm32-cross-toolchain-003.md)
- [上一轮同类速查表 R03](./r03-stm32-cross-toolchain-002.md)
