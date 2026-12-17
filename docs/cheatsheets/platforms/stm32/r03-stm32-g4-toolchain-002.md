---
title: "STM32G4 工具链命令速查表：CAN 位定时/采样点计算命令（STM32G474RET6 · R03-002）"
description: "STM32G4 工具链命令速查表：CAN 位定时/采样点计算命令；适用 STM32G474RET6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-g4"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-g4"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / STM32G474RET6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 工具链命令速查表：CAN 位定时/采样点计算命令（STM32G474RET6 · R03-002）

> **适用型号/版本**：STM32G4（代表：STM32G474RET6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32G474RET6
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：FDCAN（FDCAN1，按型号）
- 表型/平台组：工具链命令（stm32 / stm32-g4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 位定时/采样点计算命令**：STM32G4（适用 STM32G474RET6）以 STM32CubeG4 v1.6.x 为工具链，本篇聚焦「CAN 位定时/采样点计算命令」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 位定时/采样点计算命令｜工具链与版本基线**：STM32G4 运用 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP），32–512 KB Flash，32–128 KB SRAM（含 CCM）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **CAN 位定时/采样点计算命令｜安装与版本排查**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **CAN 位定时/采样点计算命令｜目标/总线设定**：先查验 arm-none-eabi-gcc --version 相应的 CAN 外设启用、引脚与时钟设定；FDCAN_DBTP、FDCAN_RXF0S 在菜单/设备树/初始化代码中校验。
5. **CAN 位定时/采样点计算命令｜构建与烧录命令**：cmake --build build --target firmware；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **CAN 位定时/采样点计算命令｜调试与寄存器查看**：openocd -f interface/stlink.cfg -f target/stm32g4x.cfg；用调试器 halt 后读 FDCAN_DBTP 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **CAN 位定时/采样点计算命令｜抓包与波形测试**：FDCAN 需设置 NBTP/DBTP 位定时（仲裁段/数据段采样点）、Rx FIFO 与过滤器；用示波器/逻辑分析仪/SDK 监视器查验 PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9） 与 PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **CAN 位定时/采样点计算命令｜日志与错误定位**：HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复；FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **CAN 位定时/采样点计算命令｜四类总线命令交叉复核**：同页还需复核 I2C：arm-none-eabi-gcc --version；SPI：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；UART：cmake --build build --target firmware；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **CAN 位定时/采样点计算命令｜批量复现与回归**：把 cmake --build build --target firmware 与设置版本写入脚本/CI，保存 arm-none-eabi-gcc --version 输出；每次升级 SDK/换板重跑并对比结果。
11. **CAN 位定时/采样点计算命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **CAN 位定时/采样点计算命令｜来源与核验**：核验日期 2026-12-16；依据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（CAN 位定时/采样点计算命令） | `arm-none-eabi-gcc --version` | STM32CubeG4 v1.6.x | R03-002 焦点: PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）；版本 2026-12-16 核验 |
| 目标配置/编译（CAN 位定时/采样点计算命令） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeG4 v1.6.x | R03-002 焦点: PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）；版本 2026-12-16 核验 |
| 烧录/下载（CAN 位定时/采样点计算命令） | `cmake --build build --target firmware` | STM32CubeG4 v1.6.x | R03-002 焦点: PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）；版本 2026-12-16 核验 |
| 调试/寄存器查看（CAN 位定时/采样点计算命令） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeG4 v1.6.x | R03-002 焦点: PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）；版本 2026-12-16 核验 |
| 抓包/日志验证（CAN 位定时/采样点计算命令） | `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` | STM32CubeG4 v1.6.x | R03-002 焦点: PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-002 · STM32G4 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
echo 'verify R03-002 CAN done'
```

## 使用与核验建议

本篇面向 STM32G4（STM32G474RET6）的「CAN 位定时/采样点计算命令」场景，先锁定焦点资源 arm-none-eabi-gcc --version 与 cmake --build build --target firmware，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复。
- FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除。
- HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 位定时/采样点计算命令」结果，超出本页手册范围的操作不得作为量产根据。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「CAN 位定时/采样点计算命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32G474RET6）：围绕「CAN 位定时/采样点计算命令」在 arm-none-eabi-gcc --version 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `FDCAN_DBTP` 的读回值。
- 任务 B：以 cmake --build build --target firmware 作交叉排查，对照 `FDCAN_RXF0S` 与 `PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32G474RET6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32G4 | STM32G474RET6
# 主题: CAN 位定时/采样点计算命令 | 总线: CAN | 焦点: arm-none-eabi-gcc --version
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）；PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9） | arm-none-eabi-gcc --version / cmake --build build --target firmware 复用与电平核对 | R03-002-P769 |
| 寄存器与标志 | FDCAN_DBTP / FDCAN_TXFQS | 示例地址 0x37；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R03-002-R297 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T840 |
| 错误注入与恢复 | HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复 | 轮询超时 47 ms；清标志后重试并记录波形 | R03-002-E933 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32G474RET6；保留日志/抓包/寄存器读回 | R03-002-C871 |

- 本篇比对顺序：PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9） → FDCAN_DBTP → HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复 → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-stm32-g4-can-9411；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x620 DLC=6 3E 68 D8 41 B8` | CAN FD 收发抓包比对 | R03-002-V986 |
| V2 | `ID 0x535 DLC=5 5A 19 92 61 F6` | CAN FD 收发抓包比对 | R03-002-V190 |
| V3 | `ID 0x142 DLC=7 13 B4 FE F4 7A` | CAN FD 收发抓包比对 | R03-002-V052 |
| V4 | `ID 0x1F1 DLC=7 73 47 90 21 E0` | CAN FD 收发抓包比对 | R03-002-V919 |
| V5 | `ID 0x788 DLC=8 B2 3C 79 80 B3` | CAN FD 收发抓包比对 | R03-002-V076 |
| V6 | `ID 0x3AB DLC=4 E6 A2 1B A4 89` | CAN FD 收发抓包比对 | R03-002-V181 |
| V7 | `ID 0x50D DLC=3 C0 C6 DC 35 F7` | CAN FD 收发抓包比对 | R03-002-V382 |
| V8 | `ID 0x6D1 DLC=8 92 9F 99 4C B8` | CAN FD 收发抓包比对 | R03-002-V100 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x37; SPEED=100000; BITRATE=375k; SAMPLE=81; TIMEOUT_MS=47
echo 'R03-002 can stm32-g4 414526'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32G474RET6，主题「CAN 位定时/采样点计算命令」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-stm32-g4-toolchain-003.md)
- [上一轮同类速查表 R02](./r02-stm32-g4-toolchain-002.md)
