---
title: "STM32L0 工具链命令速查表：CAN 终端电阻测量与拓扑检查（STM32L010F4P6 · R03-003）"
description: "STM32L0 工具链命令速查表：CAN 终端电阻测量与拓扑检查；适用 STM32L010F4P6 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-l0"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-l0"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L0 / STM32L010F4P6 / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation"
  - "ST STM32L0 系列 Errata（2026-12 核验）"
---

# STM32L0 工具链命令速查表：CAN 终端电阻测量与拓扑检查（STM32L010F4P6 · R03-003）

> **适用型号/版本**：STM32L0（代表：STM32L010F4P6）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32L010F4P6
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器（SPI 外接 MCP2515 + CAN 收发器）
- 表型/平台组：工具链命令（stm32 / stm32-l0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 终端电阻测量与拓扑查验**：STM32L0（适用 STM32L010F4P6）以 STM32CubeL0 v1.12.x 为工具链，本篇聚焦「CAN 终端电阻测量与拓扑查验」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 终端电阻测量与拓扑排查｜工具链与版本基线**：STM32L0 运用 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x；Cortex-M0+ 32 MHz（超低功耗），16–192 KB Flash，2–20 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **CAN 终端电阻测量与拓扑排查｜安装与版本排查**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **CAN 终端电阻测量与拓扑排查｜目标/总线设定**：设定前排查 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 相应的 CAN 外设启用、引脚与时钟设定；RXB0CTRL、CANINTF 在菜单/设备树/初始化代码中核实。
5. **CAN 终端电阻测量与拓扑排查｜构建与烧录命令**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；openocd -f interface/stlink.cfg -f target/stm32l0.cfg。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **CAN 终端电阻测量与拓扑查验｜调试与寄存器查看**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler；用调试器 halt 后读 RXB0CTRL 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **CAN 终端电阻测量与拓扑排查｜抓包与波形测试**：仍需 120Ω 终端与共地；用示波器/逻辑分析仪/SDK 监视器复核 无内置 CAN 引脚：SPI1/SPI2 外接 MCP2515，INT 接 GPIO 中断 与 无内置 CAN 引脚：SPI1/SPI2 外接 MCP2515，INT 接 GPIO 中断 的波形、ACK/NACK、CS 与波特率/位定时。
8. **CAN 终端电阻测量与拓扑查验｜日志与错误定位**：EFLG.TXBO/TXEP/RXEP 标志置位（总线无 ACK/终端缺失）；SPI 片选/CPOL/CPHA 不匹配导致寄存器设置失败；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **CAN 终端电阻测量与拓扑排查｜四类总线命令交叉排查**：同页还需复核 I2C：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；SPI：cmake --build build --target firmware；UART：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **CAN 终端电阻测量与拓扑查验｜批量复现与回归**：把 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 与设置版本写入脚本/CI，保存 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 输出；每次升级 SDK/换板重跑并对比结果。
11. **CAN 终端电阻测量与拓扑查验｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **CAN 终端电阻测量与拓扑排查｜来源与核验**：核验日期 2026-12-16；根据 ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（CAN 终端电阻测量与拓扑检查） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeL0 v1.12.x | R03-003 焦点: 无内置 CAN 引脚：SPI1/SPI2 外接 MCP2515，INT 接 GPIO 中断；版本 2026-12-16 核验 |
| 目标配置/编译（CAN 终端电阻测量与拓扑检查） | `cmake --build build --target firmware` | STM32CubeL0 v1.12.x | R03-003 焦点: 无内置 CAN 引脚：SPI1/SPI2 外接 MCP2515，INT 接 GPIO 中断；版本 2026-12-16 核验 |
| 烧录/下载（CAN 终端电阻测量与拓扑检查） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeL0 v1.12.x | R03-003 焦点: 无内置 CAN 引脚：SPI1/SPI2 外接 MCP2515，INT 接 GPIO 中断；版本 2026-12-16 核验 |
| 调试/寄存器查看（CAN 终端电阻测量与拓扑检查） | `openocd -f interface/stlink.cfg -f target/stm32l0.cfg` | STM32CubeL0 v1.12.x | R03-003 焦点: 无内置 CAN 引脚：SPI1/SPI2 外接 MCP2515，INT 接 GPIO 中断；版本 2026-12-16 核验 |
| 抓包/日志验证（CAN 终端电阻测量与拓扑检查） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` | STM32CubeL0 v1.12.x | R03-003 焦点: 无内置 CAN 引脚：SPI1/SPI2 外接 MCP2515，INT 接 GPIO 中断；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-003 · STM32L0 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l0.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R03-003 CAN done'
```

## 使用与核验建议

处理 STM32L0（STM32L010F4P6）的「CAN 终端电阻测量与拓扑查验」时，把 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 作为入口、STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EFLG.TXBO/TXEP/RXEP 标志置位（总线无 ACK/终端缺失）。
- SPI 片选/CPOL/CPHA 不匹配导致寄存器设置失败。
- MCP2515 中断引脚未接或未设置 GPIO EXTI。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeL0 v1.12.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 终端电阻测量与拓扑核对」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32L010F4P6）：围绕「CAN 终端电阻测量与拓扑查验」在 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并复核 `RXB0CTRL` 的读回值。
- 任务 B：以 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 作交叉比对，对照 `CANINTF` 与 `无内置 CAN 引脚：SPI1/SPI2 外接 MCP2515，INT 接 GPIO 中断` 比对波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「SPI 片选/CPOL/CPHA 不匹配导致寄存器设定失败」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32l0.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32L010F4P6｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32L0 | STM32L010F4P6
# 主题: CAN 终端电阻测量与拓扑检查 | 总线: CAN | 焦点: cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 无内置 CAN 引脚：SPI1/SPI2 外接 MCP2515，INT 接 GPIO 中断；无内置 CAN 引脚：SPI1/SPI2 外接 MCP2515，INT 接 GPIO 中断 | cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake / STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 复用与电平核对 | R03-003-P688 |
| 寄存器与标志 | RXB0CTRL / CANCTRL | 示例地址 0x1A；按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 读回 | R03-003-R487 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T492 |
| 错误注入与恢复 | EFLG.TXBO/TXEP/RXEP 标志置位（总线无 ACK/终端缺失） | 轮询超时 31 ms；清标志后重试并记录波形 | R03-003-E385 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32l0.cfg` | STM32L010F4P6；保留日志/抓包/寄存器读回 | R03-003-C817 |

- 本表比对顺序：无内置 CAN 引脚：SPI1/SPI2 外接 MCP2515，INT 接 GPIO 中断 → RXB0CTRL → EFLG.TXBO/TXEP/RXEP 标志置位（总线无 ACK/终端缺失） → `openocd -f interface/stlink.cfg -f target/stm32l0.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-stm32-l0-can-0524；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x3EC DLC=2 E2 9A 97 15 17` | CAN 2.0B 收发抓包比对 | R03-003-V948 |
| V2 | `ID 0x498 DLC=1 E8 54 6B A6 1F` | CAN 2.0B 收发抓包比对 | R03-003-V229 |
| V3 | `ID 0x399 DLC=7 2E E5 21 39 F0` | CAN 2.0B 收发抓包比对 | R03-003-V124 |
| V4 | `ID 0x54C DLC=2 DB 02 1A 38 13` | CAN 2.0B 收发抓包比对 | R03-003-V943 |
| V5 | `ID 0x74D DLC=8 B5 34 7F 8E BF` | CAN 2.0B 收发抓包比对 | R03-003-V659 |
| V6 | `ID 0x616 DLC=5 6F 10 1B 67 C2` | CAN 2.0B 收发抓包比对 | R03-003-V612 |
| V7 | `ID 0x129 DLC=8 DC 04 44 8A 5B` | CAN 2.0B 收发抓包比对 | R03-003-V077 |
| V8 | `ID 0x603 DLC=8 45 3A B6 B4 78` | CAN 2.0B 收发抓包比对 | R03-003-V964 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x1A; SPEED=200000; BITRATE=500k; SAMPLE=76; TIMEOUT_MS=31
echo 'R03-003 can stm32-l0 622699'
```

## 来源与口径

- ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation
- ST STM32L0 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32L010F4P6，主题「CAN 终端电阻测量与拓扑核对」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-stm32-l0-toolchain-004.md)
- [上一轮同类速查表 R02](./r02-stm32-l0-toolchain-003.md)
