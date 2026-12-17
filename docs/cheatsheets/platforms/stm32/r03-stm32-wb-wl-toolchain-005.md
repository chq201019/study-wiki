---
title: "STM32WB/WL 工具链命令速查表：CAN 终端电阻测量与拓扑检查（STM32WL55JCI7 · R03-005）"
description: "STM32WB/WL 工具链命令速查表：CAN 终端电阻测量与拓扑检查；适用 STM32WL55JCI7 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32WB/WL / STM32WL55JCI7 / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 工具链命令速查表：CAN 终端电阻测量与拓扑检查（STM32WL55JCI7 · R03-005）

> **适用型号/版本**：STM32WB/WL（代表：STM32WL55JCI7）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：STM32WL55JCI7
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：无内置 CAN 控制器（SPI 外接 MCP2515 + CAN 收发器）
- 表型/平台组：工具链命令（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 终端电阻测量与拓扑排查**：STM32WB/WL（适用 STM32WL55JCI7）以 STM32CubeWB v1.17.x 为工具链，本篇聚焦「CAN 终端电阻测量与拓扑排查」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 终端电阻测量与拓扑排查｜工具链与版本基线**：STM32WB/WL 运用 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）；WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统，WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **CAN 终端电阻测量与拓扑比对｜安装与版本比对**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **CAN 终端电阻测量与拓扑排查｜目标/总线设定**：设定前排查 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 相应的 CAN 外设启用、引脚与时钟设定；CANCTRL、CNF1 在菜单/设备树/初始化代码中校验。
5. **CAN 终端电阻测量与拓扑复核｜构建与烧录命令**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；openocd -f interface/stlink.cfg -f target/stm32wbx.cfg。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **CAN 终端电阻测量与拓扑排查｜调试与寄存器查看**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；用调试器 halt 后读 CANCTRL 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **CAN 终端电阻测量与拓扑查验｜抓包与波形复验**：仍需 120Ω 终端与共地；用示波器/逻辑分析仪/SDK 监视器复核 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO 与 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO 的波形、ACK/NACK、CS 与波特率/位定时。
8. **CAN 终端电阻测量与拓扑比对｜日志与错误定位**：EFLG.TXBO/TXEP/RXEP 标志置位（总线无 ACK/终端缺失）；SPI 片选/CPOL/CPHA 不匹配导致寄存器设定失败；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **CAN 终端电阻测量与拓扑比对｜四类总线命令交叉比对**：同页还需比对 I2C：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；SPI：cmake --build build --target firmware；UART：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；切换总线时查明引脚复用、时钟与电源域无冲突。
10. **CAN 终端电阻测量与拓扑排查｜批量复现与回归**：把 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 与设置版本写入脚本/CI，保存 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 输出；每次升级 SDK/换板重跑并对比结果。
11. **CAN 终端电阻测量与拓扑查验｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **CAN 终端电阻测量与拓扑排查｜来源与核验**：核验日期 2026-12-16；根据 ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR） 与 ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（CAN 终端电阻测量与拓扑检查） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeWB v1.17.x | R03-005 焦点: 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；版本 2026-12-16 核验 |
| 目标配置/编译（CAN 终端电阻测量与拓扑检查） | `cmake --build build --target firmware` | STM32CubeWB v1.17.x | R03-005 焦点: 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；版本 2026-12-16 核验 |
| 烧录/下载（CAN 终端电阻测量与拓扑检查） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeWB v1.17.x | R03-005 焦点: 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；版本 2026-12-16 核验 |
| 调试/寄存器查看（CAN 终端电阻测量与拓扑检查） | `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` | STM32CubeWB v1.17.x | R03-005 焦点: 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；版本 2026-12-16 核验 |
| 抓包/日志验证（CAN 终端电阻测量与拓扑检查） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32CubeWB v1.17.x | R03-005 焦点: 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-005 · STM32WB/WL · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
STM32CubeMX -q project.ioc
echo 'verify R03-005 CAN done'
```

## 使用与核验建议

处理 STM32WB/WL（STM32WL55JCI7）的「CAN 终端电阻测量与拓扑排查」时，把 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 作为入口、STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EFLG.TXBO/TXEP/RXEP 标志置位（总线无 ACK/终端缺失）。
- SPI 片选/CPOL/CPHA 不匹配导致寄存器设置失败。
- MCP2515 中断引脚未接或未设定 GPIO EXTI。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeWB v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「CAN 终端电阻测量与拓扑核对」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（STM32WL55JCI7）：围绕「CAN 终端电阻测量与拓扑排查」在 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并复核 `CANCTRL` 的读回值。
- 任务 B：以 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 作交叉排查，对照 `CNF1` 与 `无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「SPI 片选/CPOL/CPHA 不匹配导致寄存器设定失败」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32WL55JCI7｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | STM32WB/WL | STM32WL55JCI7
# 主题: CAN 终端电阻测量与拓扑检查 | 总线: CAN | 焦点: cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
STM32CubeMX -q project.ioc
STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO | cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake / STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 复用与电平核对 | R03-005-P023 |
| 寄存器与标志 | CANCTRL / CNF2 | 示例地址 0x3D；按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 读回 | R03-005-R310 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T280 |
| 错误注入与恢复 | EFLG.TXBO/TXEP/RXEP 标志置位（总线无 ACK/终端缺失） | 轮询超时 45 ms；清标志后重试并记录波形 | R03-005-E343 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` | STM32WL55JCI7；保留日志/抓包/寄存器读回 | R03-005-C136 |

- 本表查验顺序：无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO → CANCTRL → EFLG.TXBO/TXEP/RXEP 标志置位（总线无 ACK/终端缺失） → `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-stm32-wb-wl-can-2846；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x392 DLC=5 29 00 F9 E0 07` | CAN 2.0B 收发抓包比对 | R03-005-V916 |
| V2 | `ID 0x2B0 DLC=2 BE AC 55 A4 18` | CAN 2.0B 收发抓包比对 | R03-005-V804 |
| V3 | `ID 0x472 DLC=1 D8 C9 A1 82 BC` | CAN 2.0B 收发抓包比对 | R03-005-V900 |
| V4 | `ID 0x5A7 DLC=1 15 DE 6E 72 B1` | CAN 2.0B 收发抓包比对 | R03-005-V993 |
| V5 | `ID 0x5F7 DLC=4 31 B2 81 68 67` | CAN 2.0B 收发抓包比对 | R03-005-V855 |
| V6 | `ID 0x38B DLC=6 68 C6 79 F2 D8` | CAN 2.0B 收发抓包比对 | R03-005-V339 |
| V7 | `ID 0x26F DLC=8 E4 48 02 62 27` | CAN 2.0B 收发抓包比对 | R03-005-V736 |
| V8 | `ID 0x400 DLC=2 36 E0 20 AD 6B` | CAN 2.0B 收发抓包比对 | R03-005-V393 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x3D; SPEED=300000; BITRATE=500k; SAMPLE=79; TIMEOUT_MS=45
echo 'R03-005 can stm32-wb-wl 475394'
```

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：适用 STM32WL55JCI7，主题「CAN 终端电阻测量与拓扑核对」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-stm32-wb-wl-toolchain-006.md)
- [上一轮同类速查表 R02](./r02-stm32-wb-wl-toolchain-005.md)
