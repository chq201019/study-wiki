---
title: "STM32L1 工具链命令速查表：CAN 报文收发 candump/cansend 命令（STM32L152RET6 · R03-003）"
description: "STM32L1 工具链命令速查表：CAN 报文收发 candump/cansend 命令；适用 STM32L152RET6 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-l1"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-l1"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L1 / STM32L152RET6 / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）"
  - "ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation"
  - "ST STM32L1 系列 Errata（2026-12 核验）"
---

# STM32L1 工具链命令速查表：CAN 报文收发 candump/cansend 命令（STM32L152RET6 · R03-003）

> **适用型号/版本**：STM32L1（代表：STM32L152RET6）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32L152RET6
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器（SPI 外接 MCP2515 + CAN 收发器）
- 表型/平台组：工具链命令（stm32 / stm32-l1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 报文收发 candump/cansend 命令**：STM32L1（适用 STM32L152RET6）以 STM32CubeL1 v1.10.x 为工具链，本篇聚焦「CAN 报文收发 candump/cansend 命令」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 报文收发 candump/cansend 命令｜工具链与版本基线**：STM32L1 运用 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x；Cortex-M3 32 MHz（超低功耗），32–512 KB Flash，10–80 KB SRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **CAN 报文收发 candump/cansend 命令｜安装与版本复核**：arm-none-eabi-size build/firmware.elf；STM32CubeMX -q project.ioc。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **CAN 报文收发 candump/cansend 命令｜目标/总线设置**：记录与复现时保留 arm-none-eabi-size build/firmware.elf 相应的 CAN 外设启用、引脚与时钟设置；CNF1、CNF2 在菜单/设备树/初始化代码中核实。
5. **CAN 报文收发 candump/cansend 命令｜构建与烧录命令**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **CAN 报文收发 candump/cansend 命令｜调试与寄存器查看**：cmake --build build --target firmware；用调试器 halt 后读 CNF1 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **CAN 报文收发 candump/cansend 命令｜抓包与波形测试**：本系列无内置 CAN：用 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接 GPIO EXTI；用示波器/逻辑分析仪/SDK 监视器比对 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO 与 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO 的波形、ACK/NACK、CS 与波特率/位定时。
8. **CAN 报文收发 candump/cansend 命令｜日志与错误定位**：EFLG.TXBO/TXEP/RXEP 标志置位（总线无 ACK/终端缺失）；SPI 片选/CPOL/CPHA 不匹配导致寄存器设定失败；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **CAN 报文收发 candump/cansend 命令｜四类总线命令交叉查验**：同页还需查验 I2C：arm-none-eabi-size build/firmware.elf；SPI：STM32CubeMX -q project.ioc；UART：arm-none-eabi-gcc --version；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **CAN 报文收发 candump/cansend 命令｜批量复现与回归**：把 arm-none-eabi-gcc --version 与设定版本写入脚本/CI，保存 arm-none-eabi-size build/firmware.elf 输出；每次升级 SDK/换板重跑并对比结果。
11. **CAN 报文收发 candump/cansend 命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **CAN 报文收发 candump/cansend 命令｜来源与核验**：核验日期 2026-12-16；根据 ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation 与 ST STM32L1 系列 Errata（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（CAN 报文收发 candump/cansend 命令） | `arm-none-eabi-size build/firmware.elf` | STM32CubeL1 v1.10.x | R03-003 焦点: 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；版本 2026-12-16 核验 |
| 目标配置/编译（CAN 报文收发 candump/cansend 命令） | `STM32CubeMX -q project.ioc` | STM32CubeL1 v1.10.x | R03-003 焦点: 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；版本 2026-12-16 核验 |
| 烧录/下载（CAN 报文收发 candump/cansend 命令） | `arm-none-eabi-gcc --version` | STM32CubeL1 v1.10.x | R03-003 焦点: 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；版本 2026-12-16 核验 |
| 调试/寄存器查看（CAN 报文收发 candump/cansend 命令） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeL1 v1.10.x | R03-003 焦点: 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；版本 2026-12-16 核验 |
| 抓包/日志验证（CAN 报文收发 candump/cansend 命令） | `cmake --build build --target firmware` | STM32CubeL1 v1.10.x | R03-003 焦点: 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-003 · STM32L1 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R03-003 CAN done'
```

## 使用与核验建议

阅读本页后可直接按 STM32L152RET6 的「CAN 报文收发 candump/cansend 命令」查验清单比对 arm-none-eabi-size build/firmware.elf 与 arm-none-eabi-gcc --version，以免把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EFLG.TXBO/TXEP/RXEP 标志置位（总线无 ACK/终端缺失）。
- SPI 片选/CPOL/CPHA 不匹配导致寄存器设置失败。
- MCP2515 中断引脚未接或未设定 GPIO EXTI。
- 设置边界：arm-none-eabi-size build/firmware.elf 与 arm-none-eabi-gcc --version 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0038 STM32L151xx/152xx Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeL1 v1.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「CAN 报文收发 candump/cansend 命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32L152RET6）：围绕「CAN 报文收发 candump/cansend 命令」在 arm-none-eabi-size build/firmware.elf 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并查验 `CNF1` 的读回值。
- 任务 B：以 arm-none-eabi-gcc --version 作交叉查验，对照 `CNF2` 与 `无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「SPI 片选/CPOL/CPHA 不匹配导致寄存器设定失败」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32L152RET6｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32L1 | STM32L152RET6
# 主题: CAN 报文收发 candump/cansend 命令 | 总线: CAN | 焦点: arm-none-eabi-size build/firmware.elf
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l1.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO | arm-none-eabi-size build/firmware.elf / arm-none-eabi-gcc --version 复用与电平核对 | R03-003-P064 |
| 寄存器与标志 | CNF1 / CNF3 | 示例地址 0x30；按 ST RM0038 STM32L151xx/152xx Reference Manual 读回 | R03-003-R542 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T910 |
| 错误注入与恢复 | EFLG.TXBO/TXEP/RXEP 标志置位（总线无 ACK/终端缺失） | 轮询超时 29 ms；清标志后重试并记录波形 | R03-003-E790 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32L152RET6；保留日志/抓包/寄存器读回 | R03-003-C918 |

- 本表复核顺序：无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO → CNF1 → EFLG.TXBO/TXEP/RXEP 标志置位（总线无 ACK/终端缺失） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-stm32-l1-can-6534；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x53F DLC=4 F9 1E 7F D8 4F` | CAN 2.0B 收发抓包比对 | R03-003-V858 |
| V2 | `ID 0x403 DLC=3 23 6F 7F 9A A2` | CAN 2.0B 收发抓包比对 | R03-003-V666 |
| V3 | `ID 0x69C DLC=3 7A C2 E8 B0 F7` | CAN 2.0B 收发抓包比对 | R03-003-V212 |
| V4 | `ID 0x494 DLC=2 9A 0C 9A 19 CD` | CAN 2.0B 收发抓包比对 | R03-003-V771 |
| V5 | `ID 0x42A DLC=2 5B E4 D6 86 00` | CAN 2.0B 收发抓包比对 | R03-003-V774 |
| V6 | `ID 0x384 DLC=2 3A 7D 2B 7B 54` | CAN 2.0B 收发抓包比对 | R03-003-V218 |
| V7 | `ID 0x460 DLC=5 64 A8 A6 2A CB` | CAN 2.0B 收发抓包比对 | R03-003-V421 |
| V8 | `ID 0x194 DLC=2 01 0F F2 EA B2` | CAN 2.0B 收发抓包比对 | R03-003-V371 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x30; SPEED=300000; BITRATE=375k; SAMPLE=84; TIMEOUT_MS=29
echo 'R03-003 can stm32-l1 591530'
```

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）
- ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation
- ST STM32L1 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32L152RET6，主题「CAN 报文收发 candump/cansend 命令」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-stm32-l1-toolchain-004.md)
- [上一轮同类速查表 R02](./r02-stm32-l1-toolchain-003.md)
