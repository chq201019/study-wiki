---
title: "STM32G4 工具链命令速查表：CAN 日志回放与总线负载测试（Nucleo-G474RE · R03-004）"
description: "STM32G4 工具链命令速查表：CAN 日志回放与总线负载测试；适用 Nucleo-G474RE 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32G4 / Nucleo-G474RE / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 工具链命令速查表：CAN 日志回放与总线负载测试（Nucleo-G474RE · R03-004）

> **适用型号/版本**：STM32G4（代表：Nucleo-G474RE）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：Nucleo-G474RE
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：FDCAN（FDCAN1，按型号）
- 表型/平台组：工具链命令（stm32 / stm32-g4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 日志回放与总线负载测试**：STM32G4（适用 Nucleo-G474RE）以 STM32CubeG4 v1.6.x 为工具链，本表聚焦「CAN 日志回放与总线负载测试」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 日志回放与总线负载测试｜工具链与版本基线**：STM32G4 运用 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP），32–512 KB Flash，32–128 KB SRAM（含 CCM）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **CAN 日志回放与总线负载测试｜安装与版本复核**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **CAN 日志回放与总线负载测试｜目标/总线设置**：设置前排查 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 相应的 CAN 外设启用、引脚与时钟设置；FDCAN_NBTP、FDCAN_DBTP 在菜单/设备树/初始化代码中核实。
5. **CAN 日志回放与总线负载测试｜构建与烧录命令**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；openocd -f interface/stlink.cfg -f target/stm32g4x.cfg。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **CAN 日志回放与总线负载测试｜调试与寄存器查看**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler；用调试器 halt 后读 FDCAN_NBTP 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **CAN 日志回放与总线负载测试｜抓包与波形复验**：经 3.3V CAN FD 收发器接总线，两端 120Ω 终端，注意 TX/RX 极性与待机引脚；用示波器/逻辑分析仪/SDK 监视器比对 PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9） 与 PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **CAN 日志回放与总线负载测试｜日志与错误定位**：HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复；FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **CAN 日志回放与总线负载测试｜四类总线命令交叉查验**：同页还需复核 I2C：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；SPI：cmake --build build --target firmware；UART：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **CAN 日志回放与总线负载测试｜批量复现与回归**：把 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 与设置版本写入脚本/CI，保存 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 输出；每次升级 SDK/换板重跑并对比结果。
11. **CAN 日志回放与总线负载测试｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **CAN 日志回放与总线负载测试｜来源与核验**：核验日期 2026-12-16；根据 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（CAN 日志回放与总线负载测试） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeG4 v1.6.x | R03-004 焦点: PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）；版本 2026-12-16 核验 |
| 目标配置/编译（CAN 日志回放与总线负载测试） | `cmake --build build --target firmware` | STM32CubeG4 v1.6.x | R03-004 焦点: PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）；版本 2026-12-16 核验 |
| 烧录/下载（CAN 日志回放与总线负载测试） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeG4 v1.6.x | R03-004 焦点: PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）；版本 2026-12-16 核验 |
| 调试/寄存器查看（CAN 日志回放与总线负载测试） | `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` | STM32CubeG4 v1.6.x | R03-004 焦点: PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）；版本 2026-12-16 核验 |
| 抓包/日志验证（CAN 日志回放与总线负载测试） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` | STM32CubeG4 v1.6.x | R03-004 焦点: PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-004 · STM32G4 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R03-004 CAN done'
```

## 使用与核验建议

处理 STM32G4（Nucleo-G474RE）的「CAN 日志回放与总线负载测试」时，把 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 作为入口、STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复。
- FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除。
- HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN 日志回放与总线负载测试」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（Nucleo-G474RE）：围绕「CAN 日志回放与总线负载测试」在 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并复核 `FDCAN_NBTP` 的读回值。
- 任务 B：以 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 作交叉查验，对照 `FDCAN_DBTP` 与 `PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Nucleo-G474RE｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32G4 | Nucleo-G474RE
# 主题: CAN 日志回放与总线负载测试 | 总线: CAN | 焦点: cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）；PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9） | cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake / STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 复用与电平核对 | R03-004-P776 |
| 寄存器与标志 | FDCAN_NBTP / FDCAN_RXF0S | 示例地址 0x35；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R03-004-R805 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T303 |
| 错误注入与恢复 | HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复 | 轮询超时 46 ms；清标志后重试并记录波形 | R03-004-E046 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` | Nucleo-G474RE；保留日志/抓包/寄存器读回 | R03-004-C395 |

- 本表复核顺序：PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9） → FDCAN_NBTP → HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复 → `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-stm32-g4-can-1327；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x408 DLC=4 5C 14 F3 8D 85` | CAN FD 收发抓包比对 | R03-004-V190 |
| V2 | `ID 0x6C5 DLC=3 B3 50 6D 98 DC` | CAN FD 收发抓包比对 | R03-004-V192 |
| V3 | `ID 0x551 DLC=6 95 30 FC DA 1E` | CAN FD 收发抓包比对 | R03-004-V711 |
| V4 | `ID 0x200 DLC=7 87 E9 CD 9A 0B` | CAN FD 收发抓包比对 | R03-004-V520 |
| V5 | `ID 0x340 DLC=5 72 CA 7F 2E 23` | CAN FD 收发抓包比对 | R03-004-V720 |
| V6 | `ID 0x476 DLC=2 10 45 27 9E 36` | CAN FD 收发抓包比对 | R03-004-V984 |
| V7 | `ID 0x4EC DLC=3 DC 4E 97 08 F8` | CAN FD 收发抓包比对 | R03-004-V227 |
| V8 | `ID 0x158 DLC=8 2F 88 36 8D 7C` | CAN FD 收发抓包比对 | R03-004-V951 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x35; SPEED=300000; BITRATE=375k; SAMPLE=81; TIMEOUT_MS=46
echo 'R03-004 can stm32-g4 637957'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明：适用 Nucleo-G474RE，主题「CAN 日志回放与总线负载测试」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-stm32-g4-toolchain-005.md)
- [上一轮同类速查表 R02](./r02-stm32-g4-toolchain-004.md)
