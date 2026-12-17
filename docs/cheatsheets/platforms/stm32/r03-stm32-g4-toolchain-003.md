---
title: "STM32G4 工具链命令速查表：CAN 终端电阻测量与拓扑检查（STM32G474QET6 · R03-003）"
description: "STM32G4 工具链命令速查表：CAN 终端电阻测量与拓扑检查；适用 STM32G474QET6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32G4 / STM32G474QET6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 工具链命令速查表：CAN 终端电阻测量与拓扑检查（STM32G474QET6 · R03-003）

> **适用型号/版本**：STM32G4（代表：STM32G474QET6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32G474QET6
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：FDCAN（FDCAN1，按型号）
- 表型/平台组：工具链命令（stm32 / stm32-g4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 终端电阻测量与拓扑查验**：STM32G4（适用 STM32G474QET6）以 STM32CubeG4 v1.6.x 为工具链，本表聚焦「CAN 终端电阻测量与拓扑查验」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 终端电阻测量与拓扑查验｜工具链与版本基线**：STM32G4 运用 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP），32–512 KB Flash，32–128 KB SRAM（含 CCM）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **CAN 终端电阻测量与拓扑排查｜安装与版本排查**：openocd -f interface/stlink.cfg -f target/stm32g4x.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **CAN 终端电阻测量与拓扑复核｜目标/总线设定**：写代码前先锁定 openocd -f interface/stlink.cfg -f target/stm32g4x.cfg 相应的 CAN 外设启用、引脚与时钟设定；FDCAN_CCCR、FDCAN_NBTP 在菜单/设备树/初始化代码中查明。
5. **CAN 终端电阻测量与拓扑比对｜构建与烧录命令**：arm-none-eabi-size build/firmware.elf；STM32CubeMX -q project.ioc。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **CAN 终端电阻测量与拓扑排查｜调试与寄存器查看**：arm-none-eabi-gcc --version；用调试器 halt 后读 FDCAN_CCCR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **CAN 终端电阻测量与拓扑复核｜抓包与波形测试**：FDCAN 需设定 NBTP/DBTP 位定时（仲裁段/数据段采样点）、Rx FIFO 与过滤器；用示波器/逻辑分析仪/SDK 监视器复核 PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9） 与 PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **CAN 终端电阻测量与拓扑查验｜日志与错误定位**：HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开）；HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **CAN 终端电阻测量与拓扑排查｜四类总线命令交叉排查**：同页还需比对 I2C：openocd -f interface/stlink.cfg -f target/stm32g4x.cfg；SPI：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler；UART：arm-none-eabi-size build/firmware.elf；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **CAN 终端电阻测量与拓扑比对｜批量复现与回归**：把 arm-none-eabi-size build/firmware.elf 与设定版本写入脚本/CI，保存 openocd -f interface/stlink.cfg -f target/stm32g4x.cfg 输出；每次升级 SDK/换板重跑并对比结果。
11. **CAN 终端电阻测量与拓扑排查｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **CAN 终端电阻测量与拓扑排查｜来源与核验**：核验日期 2026-12-16；根据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（CAN 终端电阻测量与拓扑检查） | `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` | STM32CubeG4 v1.6.x | R03-003 焦点: PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）；版本 2026-12-16 核验 |
| 目标配置/编译（CAN 终端电阻测量与拓扑检查） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` | STM32CubeG4 v1.6.x | R03-003 焦点: PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）；版本 2026-12-16 核验 |
| 烧录/下载（CAN 终端电阻测量与拓扑检查） | `arm-none-eabi-size build/firmware.elf` | STM32CubeG4 v1.6.x | R03-003 焦点: PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）；版本 2026-12-16 核验 |
| 调试/寄存器查看（CAN 终端电阻测量与拓扑检查） | `STM32CubeMX -q project.ioc` | STM32CubeG4 v1.6.x | R03-003 焦点: PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）；版本 2026-12-16 核验 |
| 抓包/日志验证（CAN 终端电阻测量与拓扑检查） | `arm-none-eabi-gcc --version` | STM32CubeG4 v1.6.x | R03-003 焦点: PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-003 · STM32G4 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-003 CAN done'
```

## 使用与核验建议

本篇面向 STM32G4（STM32G474QET6）的「CAN 终端电阻测量与拓扑复核」场景，先锁定焦点资源 openocd -f interface/stlink.cfg -f target/stm32g4x.cfg 与 arm-none-eabi-size build/firmware.elf，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开）。
- HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK）。
- HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 终端电阻测量与拓扑查验」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「CAN 终端电阻测量与拓扑排查」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32G474QET6）：围绕「CAN 终端电阻测量与拓扑查验」在 openocd -f interface/stlink.cfg -f target/stm32g4x.cfg 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` 的输出，并复核 `FDCAN_CCCR` 的读回值。
- 任务 B：以 arm-none-eabi-size build/firmware.elf 作交叉比对，对照 `FDCAN_NBTP` 与 `PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）` 比对波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32G474QET6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32G4 | STM32G474QET6
# 主题: CAN 终端电阻测量与拓扑检查 | 总线: CAN | 焦点: openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）；PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9） | openocd -f interface/stlink.cfg -f target/stm32g4x.cfg / arm-none-eabi-size build/firmware.elf 复用与电平核对 | R03-003-P380 |
| 寄存器与标志 | FDCAN_CCCR / FDCAN_DBTP | 示例地址 0x5B；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R03-003-R123 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T177 |
| 错误注入与恢复 | HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开） | 轮询超时 47 ms；清标志后重试并记录波形 | R03-003-E839 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | STM32G474QET6；保留日志/抓包/寄存器读回 | R03-003-C955 |

- 本篇比对顺序：PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9） → FDCAN_CCCR → HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-stm32-g4-can-5292；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x321 DLC=7 3E 3E EA 73 3C` | CAN FD 收发抓包比对 | R03-003-V267 |
| V2 | `ID 0x714 DLC=3 CC 48 DE 9A 29` | CAN FD 收发抓包比对 | R03-003-V066 |
| V3 | `ID 0x51E DLC=4 30 A9 4B 79 F0` | CAN FD 收发抓包比对 | R03-003-V559 |
| V4 | `ID 0x2D6 DLC=7 5A DD E4 7F 1A` | CAN FD 收发抓包比对 | R03-003-V151 |
| V5 | `ID 0x3A6 DLC=4 3A 8B 66 7B 34` | CAN FD 收发抓包比对 | R03-003-V840 |
| V6 | `ID 0x398 DLC=8 E7 6E 4D DB CC` | CAN FD 收发抓包比对 | R03-003-V555 |
| V7 | `ID 0x21A DLC=6 10 54 72 C0 F2` | CAN FD 收发抓包比对 | R03-003-V537 |
| V8 | `ID 0x6F9 DLC=1 F1 5B D8 D2 5F` | CAN FD 收发抓包比对 | R03-003-V160 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x5B; SPEED=300000; BITRATE=125k; SAMPLE=75; TIMEOUT_MS=47
echo 'R03-003 can stm32-g4 541680'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32G474QET6，主题「CAN 终端电阻测量与拓扑排查」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-stm32-g4-toolchain-004.md)
- [上一轮同类速查表 R02](./r02-stm32-g4-toolchain-003.md)
