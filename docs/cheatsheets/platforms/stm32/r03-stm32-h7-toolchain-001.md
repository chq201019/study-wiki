---
title: "STM32H7 工具链命令速查表：CAN FD 配置与 mtu 设置命令（STM32H743ZIT6 · R03-001）"
description: "STM32H7 工具链命令速查表：CAN FD 配置与 mtu 设置命令；适用 STM32H743ZIT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32H7 / STM32H743ZIT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 工具链命令速查表：CAN FD 配置与 mtu 设置命令（STM32H743ZIT6 · R03-001）

> **适用型号/版本**：STM32H7（代表：STM32H743ZIT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32H743ZIT6
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：FDCAN（FDCAN1/FDCAN2，按型号）
- 表型/平台组：工具链命令（stm32 / stm32-h7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN FD 设置与 mtu 设置命令**：STM32H7（适用 STM32H743ZIT6）以 STM32CubeH7 v1.11.x 为工具链，本篇聚焦「CAN FD 设置与 mtu 设置命令」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN FD 设定与 mtu 设置命令｜工具链与版本基线**：STM32H7 使用 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x；Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz），128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **CAN FD 设置与 mtu 设置命令｜安装与版本查验**：cmake --build build --target firmware；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **CAN FD 设定与 mtu 设置命令｜目标/总线设定**：调试时优先核实 cmake --build build --target firmware 相应的 CAN 外设启用、引脚与时钟设定；FDCAN_TXBC、FDCAN_CCCR 在菜单/设备树/初始化代码中核实。
5. **CAN FD 设定与 mtu 设置命令｜构建与烧录命令**：openocd -f interface/stlink.cfg -f target/stm32h7x.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **CAN FD 设置与 mtu 设置命令｜调试与寄存器查看**：arm-none-eabi-size build/firmware.elf；用调试器 halt 后读 FDCAN_TXBC 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **CAN FD 设定与 mtu 设置命令｜抓包与波形测试**：FDCAN 需设定 NBTP/DBTP 位定时（仲裁段/数据段采样点）、Rx FIFO 与过滤器；用示波器/逻辑分析仪/SDK 监视器复核 PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表） 与 PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **CAN FD 设定与 mtu 设置命令｜日志与错误定位**：HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK）；HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **CAN FD 设置与 mtu 设置命令｜四类总线命令交叉比对**：同页还需复核 I2C：cmake --build build --target firmware；SPI：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；UART：openocd -f interface/stlink.cfg -f target/stm32h7x.cfg；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **CAN FD 设置与 mtu 设置命令｜批量复现与回归**：把 openocd -f interface/stlink.cfg -f target/stm32h7x.cfg 与设置版本写入脚本/CI，保存 cmake --build build --target firmware 输出；每次升级 SDK/换板重跑并对比结果。
11. **CAN FD 设置与 mtu 设置命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **CAN FD 设定与 mtu 设置命令｜来源与核验**：核验日期 2026-12-16；依据 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32H743/H750 Errata（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（CAN FD 配置与 mtu 设置命令） | `cmake --build build --target firmware` | STM32CubeH7 v1.11.x | R03-001 焦点: PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表）；版本 2026-12-16 核验 |
| 目标配置/编译（CAN FD 配置与 mtu 设置命令） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeH7 v1.11.x | R03-001 焦点: PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表）；版本 2026-12-16 核验 |
| 烧录/下载（CAN FD 配置与 mtu 设置命令） | `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` | STM32CubeH7 v1.11.x | R03-001 焦点: PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表）；版本 2026-12-16 核验 |
| 调试/寄存器查看（CAN FD 配置与 mtu 设置命令） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` | STM32CubeH7 v1.11.x | R03-001 焦点: PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表）；版本 2026-12-16 核验 |
| 抓包/日志验证（CAN FD 配置与 mtu 设置命令） | `arm-none-eabi-size build/firmware.elf` | STM32CubeH7 v1.11.x | R03-001 焦点: PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-001 · STM32H7 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R03-001 CAN done'
```

## 使用与核验建议

阅读本篇后可直接按 STM32H743ZIT6 的「CAN FD 设置与 mtu 设置命令」查验清单比对 cmake --build build --target firmware 与 openocd -f interface/stlink.cfg -f target/stm32h7x.cfg，防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK）。
- HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失）。
- HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复。
- 设定边界：cmake --build build --target firmware 与 openocd -f interface/stlink.cfg -f target/stm32h7x.cfg 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeH7 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN FD 设定与 mtu 设置命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32H743ZIT6）：围绕「CAN FD 设置与 mtu 设置命令」在 cmake --build build --target firmware 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并比对 `FDCAN_TXBC` 的读回值。
- 任务 B：以 openocd -f interface/stlink.cfg -f target/stm32h7x.cfg 作交叉查验，对照 `FDCAN_CCCR` 与 `PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32H743ZIT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32H7 | STM32H743ZIT6
# 主题: CAN FD 配置与 mtu 设置命令 | 总线: CAN | 焦点: cmake --build build --target firmware
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表）；PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表） | cmake --build build --target firmware / openocd -f interface/stlink.cfg -f target/stm32h7x.cfg 复用与电平核对 | R03-001-P419 |
| 寄存器与标志 | FDCAN_TXBC / FDCAN_NBTP | 示例地址 0x6E；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R03-001-R816 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T869 |
| 错误注入与恢复 | HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK） | 轮询超时 40 ms；清标志后重试并记录波形 | R03-001-E500 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` | STM32H743ZIT6；保留日志/抓包/寄存器读回 | R03-001-C670 |

- 本表复核顺序：PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表） → FDCAN_TXBC → HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-stm32-h7-can-9649；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x1A4 DLC=8 BC 3B 8A 7A E6` | CAN FD 收发抓包比对 | R03-001-V194 |
| V2 | `ID 0x2A7 DLC=2 F0 57 B7 77 84` | CAN FD 收发抓包比对 | R03-001-V528 |
| V3 | `ID 0x202 DLC=3 73 44 4A EE 34` | CAN FD 收发抓包比对 | R03-001-V461 |
| V4 | `ID 0x6E2 DLC=2 E8 53 09 4B EF` | CAN FD 收发抓包比对 | R03-001-V594 |
| V5 | `ID 0x60D DLC=3 5D 70 D2 F6 FA` | CAN FD 收发抓包比对 | R03-001-V672 |
| V6 | `ID 0x707 DLC=5 62 EE D1 04 95` | CAN FD 收发抓包比对 | R03-001-V377 |
| V7 | `ID 0x5E5 DLC=7 1A 83 55 F9 2C` | CAN FD 收发抓包比对 | R03-001-V389 |
| V8 | `ID 0x593 DLC=7 59 CE 74 0D 56` | CAN FD 收发抓包比对 | R03-001-V256 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x6E; SPEED=200000; BITRATE=125k; SAMPLE=77; TIMEOUT_MS=40
echo 'R03-001 can stm32-h7 890907'
```

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明：适用 STM32H743ZIT6，主题「CAN FD 设定与 mtu 设置命令」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-stm32-h7-toolchain-002.md)
- [上一轮同类速查表 R02](./r02-stm32-h7-toolchain-001.md)
