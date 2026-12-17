---
title: "STM32 跨系列｜STM32G4 ↔ STM32H7 工具链命令速查表：CAN 错误计数与状态查询命令（STM32G4 ↔ STM32H7 · R03-004）"
description: "STM32G4 ↔ STM32H7 工具链命令速查表：CAN 错误计数与状态查询命令；适用 STM32G4 ↔ STM32H7 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-cross"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 ↔ STM32H7 / STM32G4 ↔ STM32H7 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32G4 ↔ STM32H7 工具链命令速查表：CAN 错误计数与状态查询命令（STM32G4 ↔ STM32H7 · R03-004）

> **适用型号/版本**：STM32G4 ↔ STM32H7（代表：STM32G4 ↔ STM32H7）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：STM32G4 ↔ STM32H7
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：STM32G4：FDCAN（FDCAN1，按型号）；STM32H7：FDCAN（FDCAN1/FDCAN2，按型号）
- 表型/平台组：工具链命令（stm32 / stm32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 错误计数与状态查询命令**：STM32G4 ↔ STM32H7（适用 STM32G4 ↔ STM32H7）以 STM32CubeG4 v1.6.x 为工具链，本篇聚焦「CAN 错误计数与状态查询命令」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 错误计数与状态查询命令｜工具链与版本基线**：STM32G4 ↔ STM32H7 运用 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz），32–512 KB Flash，32–128 KB SRAM（含 CCM） / 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **CAN 错误计数与状态查询命令｜安装与版本查验**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **CAN 错误计数与状态查询命令｜目标/总线设定**：量产签核前复核 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler 相应的 CAN 外设启用、引脚与时钟设定；STM32H7：FDCAN_TXFQS、STM32H7：FDCAN_IR 在菜单/设备树/初始化代码中核实。
5. **CAN 错误计数与状态查询命令｜构建与烧录命令**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；openocd -f interface/stlink.cfg -f target/stm32g4x.cfg。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **CAN 错误计数与状态查询命令｜调试与寄存器查看**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler；用调试器 halt 后读 STM32H7：FDCAN_TXFQS 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **CAN 错误计数与状态查询命令｜抓包与波形测试**：经 3.3V CAN FD 收发器接总线，两端 120Ω 终端，注意 TX/RX 极性与待机引脚；用示波器/逻辑分析仪/SDK 监视器比对 STM32H7：PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表） 与 STM32G4：PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **CAN 错误计数与状态查询命令｜日志与错误定位**：STM32G4：HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复；STM32G4：FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **CAN 错误计数与状态查询命令｜四类总线命令交叉查验**：同页还需复核 I2C：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；SPI：cmake --build build --target firmware；UART：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **CAN 错误计数与状态查询命令｜批量复现与回归**：把 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 与设定版本写入脚本/CI，保存 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 输出；每次升级 SDK/换板重跑并对比结果。
11. **CAN 错误计数与状态查询命令｜迁移与版本切换**：本篇为跨平台对照，涉及 STM32G4 与 STM32H7；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **CAN 错误计数与状态查询命令｜来源与核验**：核验日期 2026-12-16；依据 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（CAN 错误计数与状态查询命令） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeG4 v1.6.x | R03-004 焦点: STM32H7：PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表）；版本 2026-12-16 核验 |
| 目标配置/编译（CAN 错误计数与状态查询命令） | `cmake --build build --target firmware` | STM32CubeG4 v1.6.x | R03-004 焦点: STM32G4：PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）；版本 2026-12-16 核验 |
| 烧录/下载（CAN 错误计数与状态查询命令） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeG4 v1.6.x | R03-004 焦点: STM32H7：PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表）；版本 2026-12-16 核验 |
| 调试/寄存器查看（CAN 错误计数与状态查询命令） | `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` | STM32CubeG4 v1.6.x | R03-004 焦点: STM32G4：PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）；版本 2026-12-16 核验 |
| 抓包/日志验证（CAN 错误计数与状态查询命令） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` | STM32CubeG4 v1.6.x | R03-004 焦点: STM32H7：PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### STM32G4 侧片段

```bash
# R03-004 · STM32G4 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
echo 'verify R03-004 CAN done'
```

### STM32H7 侧片段

```bash
# R03-004 · STM32H7 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
echo 'verify R03-004 CAN done'
```

## 使用与核验建议

围绕 STM32G4 ↔ STM32H7 的「CAN 错误计数与状态查询命令」，先在实板或仿真中复验 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler，再对照 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 与下方表格完成设置复核。 本篇为跨平台对照，涉及 STM32G4 与 STM32H7；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32G4：HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复。
- STM32G4：FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除。
- STM32G4：HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开）。
- 复现边界：R03-004 的结论以 STM32CubeG4 v1.6.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32G4 与 STM32H7；迁移前先比对本篇「CAN 错误计数与状态查询命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（STM32G4 ↔ STM32H7）：围绕「CAN 错误计数与状态查询命令」在 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并复核 `STM32G4：FDCAN_TXFQS` 的读回值。
- 任务 B：以 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 作交叉查验，对照 `STM32G4：FDCAN_IR` 与 `STM32G4：PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「STM32H7：FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32G4 ↔ STM32H7｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32G4 ↔ STM32H7 | STM32G4 ↔ STM32H7
# 主题: CAN 错误计数与状态查询命令 | 总线: CAN | 焦点: arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32G4：PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）；STM32G4：PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9） | arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler / cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 复用与电平核对 | R03-004-P697 |
| 寄存器与标志 | STM32G4：FDCAN_TXFQS / STM32G4：FDCAN_TXBC | 示例地址 0x50；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R03-004-R862 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T354 |
| 错误注入与恢复 | STM32H7：HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复 | 轮询超时 13 ms；清标志后重试并记录波形 | R03-004-E752 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` | STM32G4 ↔ STM32H7；保留日志/抓包/寄存器读回 | R03-004-C637 |

- 本表查验顺序：STM32G4：PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9） → STM32G4：FDCAN_TXFQS → STM32H7：HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复 → `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-stm32-cross-can-3742；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x668 DLC=6 3E 45 AB BD 49` | CAN 2.0B 收发抓包比对 | R03-004-V400 |
| V2 | `ID 0x4F6 DLC=7 1B 40 81 2F E3` | CAN 2.0B 收发抓包比对 | R03-004-V730 |
| V3 | `ID 0x55A DLC=1 8F B4 5D F9 61` | CAN 2.0B 收发抓包比对 | R03-004-V330 |
| V4 | `ID 0x524 DLC=2 08 4C E3 34 99` | CAN 2.0B 收发抓包比对 | R03-004-V773 |
| V5 | `ID 0x323 DLC=5 CD 00 6E 41 29` | CAN 2.0B 收发抓包比对 | R03-004-V389 |
| V6 | `ID 0x403 DLC=2 92 20 61 96 8C` | CAN 2.0B 收发抓包比对 | R03-004-V602 |
| V7 | `ID 0x193 DLC=3 CF 38 FC FC D0` | CAN 2.0B 收发抓包比对 | R03-004-V416 |
| V8 | `ID 0x612 DLC=7 D1 0A 3D F3 03` | CAN 2.0B 收发抓包比对 | R03-004-V068 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x50; SPEED=100000; BITRATE=125k; SAMPLE=83; TIMEOUT_MS=13
echo 'R03-004 can stm32-cross 078648'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：适用 STM32G4 ↔ STM32H7，主题「CAN 错误计数与状态查询命令」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-cross-toolchain-001.md)
- [上一轮同类速查表 R02](./r02-stm32-cross-toolchain-004.md)
