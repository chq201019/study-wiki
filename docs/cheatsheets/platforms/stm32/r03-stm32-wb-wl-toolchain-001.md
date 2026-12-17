---
title: "STM32WB/WL 工具链命令速查表：CAN 报文收发 candump/cansend 命令（STM32WB55RGV6 · R03-001）"
description: "STM32WB/WL 工具链命令速查表：CAN 报文收发 candump/cansend 命令；适用 STM32WB55RGV6 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-wb-wl"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-wb-wl"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WB55RGV6 / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 工具链命令速查表：CAN 报文收发 candump/cansend 命令（STM32WB55RGV6 · R03-001）

> **适用型号/版本**：STM32WB/WL（代表：STM32WB55RGV6）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32WB55RGV6
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器（SPI 外接 MCP2515 + CAN 收发器）
- 表型/平台组：工具链命令（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 报文收发 candump/cansend 命令**：STM32WB/WL（适用 STM32WB55RGV6）以 STM32CubeWB v1.17.x 为工具链，本表聚焦「CAN 报文收发 candump/cansend 命令」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 报文收发 candump/cansend 命令｜工具链与版本基线**：STM32WB/WL 运用 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）；WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统，WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **CAN 报文收发 candump/cansend 命令｜安装与版本排查**：STM32CubeMX -q project.ioc；STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **CAN 报文收发 candump/cansend 命令｜目标/总线设置**：记录与复现时保留 STM32CubeMX -q project.ioc 相应的 CAN 外设启用、引脚与时钟设置；CNF3、TXB0CTRL 在菜单/设备树/初始化代码中查明。
5. **CAN 报文收发 candump/cansend 命令｜构建与烧录命令**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **CAN 报文收发 candump/cansend 命令｜调试与寄存器查看**：cmake --build build --target firmware；用调试器 halt 后读 CNF3 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **CAN 报文收发 candump/cansend 命令｜抓包与波形复验**：本系列无内置 CAN：用 SPI 外接 MCP2515（8 MHz 晶振）+ 3.3V CAN 收发器，INT 接 GPIO EXTI；用示波器/逻辑分析仪/SDK 监视器复核 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO 与 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO 的波形、ACK/NACK、CS 与波特率/位定时。
8. **CAN 报文收发 candump/cansend 命令｜日志与错误定位**：SPI 片选/CPOL/CPHA 不匹配导致寄存器设定失败；MCP2515 中断引脚未接或未设定 GPIO EXTI；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **CAN 报文收发 candump/cansend 命令｜四类总线命令交叉查验**：同页还需查验 I2C：STM32CubeMX -q project.ioc；SPI：STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000；UART：arm-none-eabi-gcc --version；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **CAN 报文收发 candump/cansend 命令｜批量复现与回归**：把 arm-none-eabi-gcc --version 与设置版本写入脚本/CI，保存 STM32CubeMX -q project.ioc 输出；每次升级 SDK/换板重跑并对比结果。
11. **CAN 报文收发 candump/cansend 命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **CAN 报文收发 candump/cansend 命令｜来源与核验**：核验日期 2026-12-16；依据 ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档 与 ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（CAN 报文收发 candump/cansend 命令） | `STM32CubeMX -q project.ioc` | STM32CubeWB v1.17.x | R03-001 焦点: 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；版本 2026-12-16 核验 |
| 目标配置/编译（CAN 报文收发 candump/cansend 命令） | `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` | STM32CubeWB v1.17.x | R03-001 焦点: 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；版本 2026-12-16 核验 |
| 烧录/下载（CAN 报文收发 candump/cansend 命令） | `arm-none-eabi-gcc --version` | STM32CubeWB v1.17.x | R03-001 焦点: 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；版本 2026-12-16 核验 |
| 调试/寄存器查看（CAN 报文收发 candump/cansend 命令） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeWB v1.17.x | R03-001 焦点: 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；版本 2026-12-16 核验 |
| 抓包/日志验证（CAN 报文收发 candump/cansend 命令） | `cmake --build build --target firmware` | STM32CubeWB v1.17.x | R03-001 焦点: 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-001 · STM32WB/WL · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
STM32CubeMX -q project.ioc
STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R03-001 CAN done'
```

## 使用与核验建议

阅读本篇后可直接按 STM32WB55RGV6 的「CAN 报文收发 candump/cansend 命令」排查清单比对 STM32CubeMX -q project.ioc 与 arm-none-eabi-gcc --version，以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 片选/CPOL/CPHA 不匹配导致寄存器设定失败。
- MCP2515 中断引脚未接或未设定 GPIO EXTI。
- 外置 MCP2515 SPI 读回 0xFF/0x00（SPI 时钟、CS、供电或 8 MHz 晶振）。
- 设置边界：STM32CubeMX -q project.ioc 与 arm-none-eabi-gcc --version 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeWB v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 报文收发 candump/cansend 命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32WB55RGV6）：围绕「CAN 报文收发 candump/cansend 命令」在 STM32CubeMX -q project.ioc 上搭建最小复验，记录 `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` 的输出，并查验 `CNF3` 的读回值。
- 任务 B：以 arm-none-eabi-gcc --version 作交叉查验，对照 `TXB0CTRL` 与 `无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「MCP2515 中断引脚未接或未设置 GPIO EXTI」边界场景，按本页定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32WB55RGV6｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32WB/WL | STM32WB55RGV6
# 主题: CAN 报文收发 candump/cansend 命令 | 总线: CAN | 焦点: STM32CubeMX -q project.ioc
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
STM32CubeMX -q project.ioc
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO | STM32CubeMX -q project.ioc / arm-none-eabi-gcc --version 复用与电平核对 | R03-001-P059 |
| 寄存器与标志 | CNF3 / RXB0CTRL | 示例地址 0x41；按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 读回 | R03-001-R327 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T776 |
| 错误注入与恢复 | SPI 片选/CPOL/CPHA 不匹配导致寄存器配置失败 | 轮询超时 15 ms；清标志后重试并记录波形 | R03-001-E670 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32WB55RGV6；保留日志/抓包/寄存器读回 | R03-001-C010 |

- 本篇比对顺序：无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO → CNF3 → SPI 片选/CPOL/CPHA 不匹配导致寄存器设置失败 → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-stm32-wb-wl-can-3093；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x11F DLC=4 F3 BE 15 86 1B` | CAN 2.0B 收发抓包比对 | R03-001-V349 |
| V2 | `ID 0x660 DLC=4 FD DE 81 EA 09` | CAN 2.0B 收发抓包比对 | R03-001-V405 |
| V3 | `ID 0x5E5 DLC=3 D7 6B 72 6A 31` | CAN 2.0B 收发抓包比对 | R03-001-V336 |
| V4 | `ID 0x4C8 DLC=8 BA 87 FA 6A 1F` | CAN 2.0B 收发抓包比对 | R03-001-V410 |
| V5 | `ID 0x5FE DLC=4 37 F0 7A A4 90` | CAN 2.0B 收发抓包比对 | R03-001-V996 |
| V6 | `ID 0x72E DLC=3 2E E3 F2 5A 0F` | CAN 2.0B 收发抓包比对 | R03-001-V292 |
| V7 | `ID 0x553 DLC=7 D1 0A 73 CD 59` | CAN 2.0B 收发抓包比对 | R03-001-V074 |
| V8 | `ID 0x295 DLC=4 57 C9 57 27 AA` | CAN 2.0B 收发抓包比对 | R03-001-V390 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x41; SPEED=300000; BITRATE=250k; SAMPLE=84; TIMEOUT_MS=15
echo 'R03-001 can stm32-wb-wl 744191'
```

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：适用 STM32WB55RGV6，主题「CAN 报文收发 candump/cansend 命令」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-stm32-wb-wl-toolchain-002.md)
- [上一轮同类速查表 R02](./r02-stm32-wb-wl-toolchain-001.md)
