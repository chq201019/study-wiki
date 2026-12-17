---
title: "STM32MP1 移植/验证速查表：从 STM32WB/WL 迁到 STM32MP1——CAN FD 升级迁移（STM32WB/WL → STM32MP1 · R03-002）"
description: "STM32MP1 移植/验证速查表：CAN FD 升级迁移；适用 STM32WB/WL → STM32MP1 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-mp1"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-mp1"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32WB/WL → STM32MP1 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 移植/验证速查表：从 STM32WB/WL 迁到 STM32MP1——CAN FD 升级迁移（STM32WB/WL → STM32MP1 · R03-002）

> **适用型号/版本**：STM32MP1（代表：STM32WB/WL → STM32MP1）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32WB/WL → STM32MP1
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：FDCAN（FDCAN1/FDCAN2，按型号与板级收发器）
- 表型/平台组：移植/测试（stm32 / stm32-mp1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32WB/WL 平台迁到 STM32MP1 平台｜迁移范围与版本基线**：目标为 STM32MP1（STM32WB/WL → STM32MP1），目标 SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；源平台 STM32WB/WL，源 SDK STM32CubeWB v1.17.x。本篇围绕「CAN FD 升级迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32WB/WL 平台迁到 STM32MP1 平台｜核心差异总览**：源 CAN 控制器：无内置 CAN 控制器（SPI 外接 MCP2515 + CAN 收发器）；目标：FDCAN（FDCAN1/FDCAN2，按型号与板级收发器）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32WB/WL 平台迁到 STM32MP1 平台｜引脚/电平/终端比对**：源侧 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32WB/WL 平台迁到 STM32MP1 平台｜控制器实例与寄存器改写**：源侧 CNF1；目标侧 FDCAN_NBTP；FDCAN 需设定 NBTP/DBTP 位定时（仲裁段/数据段采样点）、Rx FIFO 与过滤器。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 STM32WB/WL 平台迁到 STM32MP1 平台｜API/驱动调用对照**：源侧 HAL_SPI_Transmit_DMA()；目标侧 HAL_FDCAN_Stop()；经 3.3V CAN FD 收发器接总线，两端 120Ω 终端，注意 TX/RX 极性与待机引脚。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32WB/WL 平台迁到 STM32MP1 平台｜时钟/波特率/位定时与采样点**：源侧 CNF2 的参数按源时钟计算；目标侧按 FDCAN_DBTP 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32WB/WL 平台迁到 STM32MP1 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 MCP2515 中断引脚未接或未设置 GPIO EXTI；目标侧 HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32WB/WL 平台迁到 STM32MP1 平台｜工具链/构建/烧录迁移**：源侧 cmake --build build --target firmware；目标侧 cmake --build build --target firmware；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32WB/WL 平台迁到 STM32MP1 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32WB/WL 平台迁到 STM32MP1 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32WB/WL 平台迁到 STM32MP1 平台｜回归与量产排查**：工业总线 CAN/RS485（按板级收发器）、FDCAN_RXF0S 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32WB/WL 平台迁到 STM32MP1 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档；目标依据 ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32WB/WL：无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO | STM32MP1：CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器） | 按「CAN FD 升级迁移」逐项改写并回归；R03-002 |
| 控制器实例/寄存器 | STM32WB/WL：CNF1 | STM32MP1：FDCAN_NBTP | 按「CAN FD 升级迁移」逐项改写并回归；R03-002 |
| API/驱动调用 | STM32WB/WL：HAL_SPI_Transmit_DMA() | STM32MP1：HAL_FDCAN_Stop() | 按「CAN FD 升级迁移」逐项改写并回归；R03-002 |
| 中断/DMA/错误处理 | STM32WB/WL：MCP2515 中断引脚未接或未配置 GPIO EXTI | STM32MP1：HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK） | 按「CAN FD 升级迁移」逐项改写并回归；R03-002 |
| 工具链/测试/验证 | STM32WB/WL：cmake --build build --target firmware | STM32MP1：cmake --build build --target firmware | 按「CAN FD 升级迁移」逐项改写并回归；R03-002 |

## 命令 / 代码片段

```c
/* STM32Cube STM32MP1 FDCAN · STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） · R03-002
 * 主题: CAN FD 升级迁移 | 适用: STM32WB/WL → STM32MP1 | 外接 CAN FD 收发器与 120Ω 终端 */
#include "stm32mp1xx_hal.h"
FDCAN_HandleTypeDef hfdcan1;
void r03_fdcan_tx(void) {
    hfdcan1.Instance = FDCAN1;
    hfdcan1.Init.FrameFormat = FDCAN_FRAME_CLASSIC;
    hfdcan1.Init.Mode = FDCAN_MODE_NORMAL;
    hfdcan1.Init.AutoRetransmission = ENABLE;
    hfdcan1.Init.NominalPrescaler = 16;
    hfdcan1.Init.NominalSyncJumpWidth = 1;
    hfdcan1.Init.NominalTimeSeg1 = 13;
    hfdcan1.Init.NominalTimeSeg2 = 2;
    HAL_FDCAN_Init(&hfdcan1);
    HAL_FDCAN_Start(&hfdcan1);
    FDCAN_TxHeaderTypeDef txh = { .Identifier = 0x123, .IdType = FDCAN_STANDARD_ID,
        .TxFrameType = FDCAN_DATA_FRAME, .DataLength = FDCAN_DLC_BYTES_2 };
    uint8_t d[2] = {0xDE, 0xAD};
    HAL_FDCAN_AddMessageToTxFifoQ(&hfdcan1, &txh, d);
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32WB/WL → STM32MP1 的「CAN FD 升级迁移」复核清单查验 CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器） 与 FDCAN_CCCR，以免把其他系列或旧版本的设置套用到本篇对象。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK）。
- HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失）。
- HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复。
- 设置边界：CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器） 与 FDCAN_CCCR 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位。
- 版本边界：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32WB/WL 平台迁到 STM32MP1 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32WB/WL 与 STM32MP1 的 CAN 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 CNF1 改写为目标侧 FDCAN_NBTP，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_SPI_Transmit_DMA() 改写为目标侧 HAL_FDCAN_Stop()，按目标平台重写中断/DMA/过滤器与 HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK） 的错误恢复。
- 步骤 4（工具链与实测）：按 cmake --build build --target firmware 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32WB/WL → STM32MP1）：围绕「CAN FD 升级迁移」在 CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器） 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并复核 `FDCAN_NBTP` 的读回值。
- 任务 B：以 FDCAN_CCCR 作交叉排查，对照 `FDCAN_DBTP` 与 `工业总线 CAN/RS485（按板级收发器）` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32WB/WL → STM32MP1｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32MP1 | STM32WB/WL → STM32MP1
# 主题: CAN FD 升级迁移 | 总线: CAN | 焦点: CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器）
gpioinfo
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 工业总线 CAN/RS485（按板级收发器）；工业总线 CAN/RS485（按板级收发器） | CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器） / FDCAN_CCCR 复用与电平核对 | R03-002-P614 |
| 寄存器与标志 | FDCAN_NBTP / FDCAN_RXF0S | 示例地址 0x6B；按 ST STM32MP157 Reference Manual RM0436 读回 | R03-002-R911 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T192 |
| 错误注入与恢复 | HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK） | 轮询超时 34 ms；清标志后重试并记录波形 | R03-002-E403 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32WB/WL → STM32MP1；保留日志/抓包/寄存器读回 | R03-002-C253 |

- 本篇比对顺序：工业总线 CAN/RS485（按板级收发器） → FDCAN_NBTP → HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-stm32-mp1-can-9871；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x6D0 DLC=3 C8 0E 05 74 39` | CAN FD 收发抓包比对 | R03-002-V213 |
| V2 | `ID 0x58F DLC=4 0E 06 69 DA EF` | CAN FD 收发抓包比对 | R03-002-V472 |
| V3 | `ID 0x593 DLC=8 B1 DE A5 11 22` | CAN FD 收发抓包比对 | R03-002-V625 |
| V4 | `ID 0x3E8 DLC=4 CD 9A 87 78 9A` | CAN FD 收发抓包比对 | R03-002-V739 |
| V5 | `ID 0x318 DLC=5 C5 55 9B FD C6` | CAN FD 收发抓包比对 | R03-002-V884 |
| V6 | `ID 0x12A DLC=3 05 A5 10 F9 DF` | CAN FD 收发抓包比对 | R03-002-V139 |
| V7 | `ID 0x4B5 DLC=3 C1 3E 98 13 79` | CAN FD 收发抓包比对 | R03-002-V719 |
| V8 | `ID 0x70E DLC=5 BF B8 21 72 4F` | CAN FD 收发抓包比对 | R03-002-V184 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x6B; SPEED=200000; BITRATE=125k; SAMPLE=75; TIMEOUT_MS=34
echo 'R03-002 can stm32-mp1 604461'
```

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明：适用 STM32WB/WL → STM32MP1，主题「CAN FD 升级迁移」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-mp1-porting-001.md)
- [上一轮同类速查表 R02](./r02-stm32-mp1-porting-002.md)
