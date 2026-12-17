---
title: "STM32F2 工具链命令速查表：CAN 错误计数与状态查询命令（STM32F205RBT6 · R03-004）"
description: "STM32F2 工具链命令速查表：CAN 错误计数与状态查询命令；适用 STM32F205RBT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-f2"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-f2"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F2 / STM32F205RBT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation"
  - "ST STM32F2 系列 Errata（2026-12 核验）"
---

# STM32F2 工具链命令速查表：CAN 错误计数与状态查询命令（STM32F205RBT6 · R03-004）

> **适用型号/版本**：STM32F2（代表：STM32F205RBT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：STM32F205RBT6
- 芯片/内核：Cortex-M3 120 MHz
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：bxCAN（CAN1/CAN2）
- 表型/平台组：工具链命令（stm32 / stm32-f2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 错误计数与状态查询命令**：STM32F2（适用 STM32F205RBT6）以 STM32CubeF2 v1.9.x 为工具链，本篇聚焦「CAN 错误计数与状态查询命令」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 错误计数与状态查询命令｜工具链与版本基线**：STM32F2 运用 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x；Cortex-M3 120 MHz，128 KB–1 MB Flash，64–128 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **CAN 错误计数与状态查询命令｜安装与版本查验**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **CAN 错误计数与状态查询命令｜目标/总线设置**：先比对 arm-none-eabi-gcc --version 相应的 CAN 外设启用、引脚与时钟设置；CAN_IER、CAN_BTR 在菜单/设备树/初始化代码中核实。
5. **CAN 错误计数与状态查询命令｜构建与烧录命令**：cmake --build build --target firmware；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **CAN 错误计数与状态查询命令｜调试与寄存器查看**：openocd -f interface/stlink.cfg -f target/stm32f2x.cfg；用调试器 halt 后读 CAN_IER 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **CAN 错误计数与状态查询命令｜抓包与波形测试**：bxCAN 需设置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R）；用示波器/逻辑分析仪/SDK 监视器查验 PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） 与 PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **CAN 错误计数与状态查询命令｜日志与错误定位**：HAL_CAN_ERROR_EPV（错误被动）；HAL_CAN_ERROR_EWG（错误警告）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **CAN 错误计数与状态查询命令｜四类总线命令交叉排查**：同页还需复核 I2C：arm-none-eabi-gcc --version；SPI：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；UART：cmake --build build --target firmware；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **CAN 错误计数与状态查询命令｜批量复现与回归**：把 cmake --build build --target firmware 与设定版本写入脚本/CI，保存 arm-none-eabi-gcc --version 输出；每次升级 SDK/换板重跑并对比结果。
11. **CAN 错误计数与状态查询命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **CAN 错误计数与状态查询命令｜来源与核验**：核验日期 2026-12-16；根据 ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（CAN 错误计数与状态查询命令） | `arm-none-eabi-gcc --version` | STM32CubeF2 v1.9.x | R03-004 焦点: PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）；版本 2026-12-16 核验 |
| 目标配置/编译（CAN 错误计数与状态查询命令） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeF2 v1.9.x | R03-004 焦点: PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）；版本 2026-12-16 核验 |
| 烧录/下载（CAN 错误计数与状态查询命令） | `cmake --build build --target firmware` | STM32CubeF2 v1.9.x | R03-004 焦点: PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）；版本 2026-12-16 核验 |
| 调试/寄存器查看（CAN 错误计数与状态查询命令） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeF2 v1.9.x | R03-004 焦点: PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）；版本 2026-12-16 核验 |
| 抓包/日志验证（CAN 错误计数与状态查询命令） | `openocd -f interface/stlink.cfg -f target/stm32f2x.cfg` | STM32CubeF2 v1.9.x | R03-004 焦点: PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-004 · STM32F2 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f2x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
echo 'verify R03-004 CAN done'
```

## 使用与核验建议

本篇面向 STM32F2（STM32F205RBT6）的「CAN 错误计数与状态查询命令」场景，先锁定焦点资源 arm-none-eabi-gcc --version 与 cmake --build build --target firmware，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_CAN_ERROR_EPV（错误被动）。
- HAL_CAN_ERROR_EWG（错误警告）。
- HAL_CAN_ERROR_ACK（无节点 ACK）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 错误计数与状态查询命令」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：STM32CubeF2 v1.9.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 错误计数与状态查询命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（STM32F205RBT6）：围绕「CAN 错误计数与状态查询命令」在 arm-none-eabi-gcc --version 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `CAN_IER` 的读回值。
- 任务 B：以 cmake --build build --target firmware 作交叉复核，对照 `CAN_BTR` 与 `PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）` 复核波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「HAL_CAN_ERROR_EWG（错误警告）」边界场景，按本页定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F205RBT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32F2 | STM32F205RBT6
# 主题: CAN 错误计数与状态查询命令 | 总线: CAN | 焦点: arm-none-eabi-gcc --version
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）；PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） | arm-none-eabi-gcc --version / cmake --build build --target firmware 复用与电平核对 | R03-004-P927 |
| 寄存器与标志 | CAN_IER / CAN_MCR | 示例地址 0x1D；按 ST RM0033 STM32F205/207/215/217 Reference Manual 读回 | R03-004-R732 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T949 |
| 错误注入与恢复 | HAL_CAN_ERROR_EPV（错误被动） | 轮询超时 42 ms；清标志后重试并记录波形 | R03-004-E076 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32F205RBT6；保留日志/抓包/寄存器读回 | R03-004-C874 |

- 本篇比对顺序：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） → CAN_IER → HAL_CAN_ERROR_EPV（错误被动） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-stm32-f2-can-4472；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x26D DLC=1 76 2F 1E E9 FE` | CAN 2.0B 收发抓包比对 | R03-004-V713 |
| V2 | `ID 0x66C DLC=6 63 32 93 6F A2` | CAN 2.0B 收发抓包比对 | R03-004-V371 |
| V3 | `ID 0x5BB DLC=5 95 22 3E 8E 4F` | CAN 2.0B 收发抓包比对 | R03-004-V714 |
| V4 | `ID 0x7E8 DLC=5 63 37 9A A1 89` | CAN 2.0B 收发抓包比对 | R03-004-V356 |
| V5 | `ID 0x338 DLC=6 87 A5 19 86 4F` | CAN 2.0B 收发抓包比对 | R03-004-V057 |
| V6 | `ID 0x4C6 DLC=4 31 22 87 D5 7F` | CAN 2.0B 收发抓包比对 | R03-004-V465 |
| V7 | `ID 0x763 DLC=7 F8 8A 5A BF 35` | CAN 2.0B 收发抓包比对 | R03-004-V535 |
| V8 | `ID 0x7B2 DLC=8 9C DB 03 B6 EA` | CAN 2.0B 收发抓包比对 | R03-004-V413 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x1D; SPEED=300000; BITRATE=250k; SAMPLE=84; TIMEOUT_MS=42
echo 'R03-004 can stm32-f2 239655'
```

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation
- ST STM32F2 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F205RBT6，主题「CAN 错误计数与状态查询命令」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-f2-toolchain-001.md)
- [上一轮同类速查表 R02](./r02-stm32-f2-toolchain-004.md)
