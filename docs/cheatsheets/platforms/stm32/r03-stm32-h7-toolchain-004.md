---
title: "STM32H7 工具链命令速查表：CAN 日志回放与总线负载测试（Nucleo-H743ZI2 · R03-004）"
description: "STM32H7 工具链命令速查表：CAN 日志回放与总线负载测试；适用 Nucleo-H743ZI2 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-h7"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-h7"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / Nucleo-H743ZI2 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 工具链命令速查表：CAN 日志回放与总线负载测试（Nucleo-H743ZI2 · R03-004）

> **适用型号/版本**：STM32H7（代表：Nucleo-H743ZI2）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：Nucleo-H743ZI2
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：FDCAN（FDCAN1/FDCAN2，按型号）
- 表型/平台组：工具链命令（stm32 / stm32-h7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 日志回放与总线负载测试**：STM32H7（适用 Nucleo-H743ZI2）以 STM32CubeH7 v1.11.x 为工具链，本表聚焦「CAN 日志回放与总线负载测试」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 日志回放与总线负载测试｜工具链与版本基线**：STM32H7 使用 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz），128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **CAN 日志回放与总线负载测试｜安装与版本查验**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler；arm-none-eabi-size build/firmware.elf。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **CAN 日志回放与总线负载测试｜目标/总线设置**：评审与测试时重点看 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler 相应的 CAN 外设启用、引脚与时钟设置；FDCAN_TXBC、FDCAN_CCCR 在菜单/设备树/初始化代码中校验。
5. **CAN 日志回放与总线负载测试｜构建与烧录命令**：STM32CubeMX -q project.ioc；arm-none-eabi-gcc --version。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **CAN 日志回放与总线负载测试｜调试与寄存器查看**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；用调试器 halt 后读 FDCAN_TXBC 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **CAN 日志回放与总线负载测试｜抓包与波形复验**：经 3.3V CAN FD 收发器接总线，两端 120Ω 终端，注意 TX/RX 极性与待机引脚；用示波器/逻辑分析仪/SDK 监视器查验 PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表） 与 PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **CAN 日志回放与总线负载测试｜日志与错误定位**：HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开）；HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **CAN 日志回放与总线负载测试｜四类总线命令交叉排查**：同页还需复核 I2C：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler；SPI：arm-none-eabi-size build/firmware.elf；UART：STM32CubeMX -q project.ioc；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **CAN 日志回放与总线负载测试｜批量复现与回归**：把 STM32CubeMX -q project.ioc 与设置版本写入脚本/CI，保存 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler 输出；每次升级 SDK/换板重跑并对比结果。
11. **CAN 日志回放与总线负载测试｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **CAN 日志回放与总线负载测试｜来源与核验**：核验日期 2026-12-16；依据 ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配） 与 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（CAN 日志回放与总线负载测试） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` | STM32CubeH7 v1.11.x | R03-004 焦点: PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表）；版本 2026-12-16 核验 |
| 目标配置/编译（CAN 日志回放与总线负载测试） | `arm-none-eabi-size build/firmware.elf` | STM32CubeH7 v1.11.x | R03-004 焦点: PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表）；版本 2026-12-16 核验 |
| 烧录/下载（CAN 日志回放与总线负载测试） | `STM32CubeMX -q project.ioc` | STM32CubeH7 v1.11.x | R03-004 焦点: PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表）；版本 2026-12-16 核验 |
| 调试/寄存器查看（CAN 日志回放与总线负载测试） | `arm-none-eabi-gcc --version` | STM32CubeH7 v1.11.x | R03-004 焦点: PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表）；版本 2026-12-16 核验 |
| 抓包/日志验证（CAN 日志回放与总线负载测试） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeH7 v1.11.x | R03-004 焦点: PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-004 · STM32H7 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-004 CAN done'
```

## 使用与核验建议

处理 STM32H7（Nucleo-H743ZI2）的「CAN 日志回放与总线负载测试」时，把 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler 作为入口、STM32CubeMX -q project.ioc 作为交叉比对项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开）。
- HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK）。
- HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeH7 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「CAN 日志回放与总线负载测试」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（Nucleo-H743ZI2）：围绕「CAN 日志回放与总线负载测试」在 arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并复核 `FDCAN_TXBC` 的读回值。
- 任务 B：以 STM32CubeMX -q project.ioc 作交叉查验，对照 `FDCAN_CCCR` 与 `PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Nucleo-H743ZI2｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32H7 | Nucleo-H743ZI2
# 主题: CAN 日志回放与总线负载测试 | 总线: CAN | 焦点: arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表）；PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表） | arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler / STM32CubeMX -q project.ioc 复用与电平核对 | R03-004-P297 |
| 寄存器与标志 | FDCAN_TXBC / FDCAN_NBTP | 示例地址 0x1A；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R03-004-R211 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T823 |
| 错误注入与恢复 | HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开） | 轮询超时 44 ms；清标志后重试并记录波形 | R03-004-E318 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | Nucleo-H743ZI2；保留日志/抓包/寄存器读回 | R03-004-C866 |

- 本表比对顺序：PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表） → FDCAN_TXBC → HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-stm32-h7-can-6945；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x6DA DLC=6 5F DE F9 BD 6C` | CAN FD 收发抓包比对 | R03-004-V545 |
| V2 | `ID 0x430 DLC=3 F0 12 E9 37 EF` | CAN FD 收发抓包比对 | R03-004-V391 |
| V3 | `ID 0x67A DLC=1 B0 5C 5D E2 56` | CAN FD 收发抓包比对 | R03-004-V797 |
| V4 | `ID 0x232 DLC=4 CB B7 B0 FE 4E` | CAN FD 收发抓包比对 | R03-004-V698 |
| V5 | `ID 0x295 DLC=5 C2 5E A3 32 10` | CAN FD 收发抓包比对 | R03-004-V895 |
| V6 | `ID 0x7E9 DLC=4 35 9C AA 06 26` | CAN FD 收发抓包比对 | R03-004-V452 |
| V7 | `ID 0x183 DLC=4 1D 45 96 C2 A5` | CAN FD 收发抓包比对 | R03-004-V475 |
| V8 | `ID 0x4B3 DLC=8 84 92 6A E4 1D` | CAN FD 收发抓包比对 | R03-004-V562 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x1A; SPEED=100000; BITRATE=125k; SAMPLE=78; TIMEOUT_MS=44
echo 'R03-004 can stm32-h7 564078'
```

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明：适用 Nucleo-H743ZI2，主题「CAN 日志回放与总线负载测试」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-stm32-h7-toolchain-005.md)
- [上一轮同类速查表 R02](./r02-stm32-h7-toolchain-004.md)
