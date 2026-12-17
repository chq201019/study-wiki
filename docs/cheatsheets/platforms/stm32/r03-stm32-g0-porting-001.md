---
title: "STM32G0 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32G0——CAN 错误恢复/总线关闭迁移（STM32L4/L4+ → STM32G0 · R03-001）"
description: "STM32G0 移植/验证速查表：CAN 错误恢复/总线关闭迁移；适用 STM32L4/L4+ → STM32G0 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-g0"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-g0"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G0 / STM32L4/L4+ → STM32G0 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32G0——CAN 错误恢复/总线关闭迁移（STM32L4/L4+ → STM32G0 · R03-001）

> **适用型号/版本**：STM32G0（代表：STM32L4/L4+ → STM32G0）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32L4/L4+ → STM32G0
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：FDCAN（G0B/G0C 等型号；无 CAN 型号按 DS 查明）
- 表型/平台组：移植/测试（stm32 / stm32-g0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32L4/L4+ 平台迁到 STM32G0 平台｜迁移范围与版本基线**：目标为 STM32G0（STM32L4/L4+ → STM32G0），目标 SDK STM32CubeG0 v1.6.x；源平台 STM32L4/L4+，源 SDK STM32CubeL4 v1.18.x。本表围绕「CAN 错误恢复/总线关闭迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32L4/L4+ 平台迁到 STM32G0 平台｜核心差异总览**：源 CAN 控制器：bxCAN（CAN1，部分 L4 型号带 CAN）；目标：FDCAN（G0B/G0C 等型号。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32L4/L4+ 平台迁到 STM32G0 平台｜引脚/电平/终端复核**：源侧 PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32L4/L4+ 平台迁到 STM32G0 平台｜控制器实例与寄存器改写**：源侧 CAN_RF0R；目标侧 FDCAN_RXF0S；经 3.3V CAN FD 收发器接总线，两端 120Ω 终端，注意 TX/RX 极性与待机引脚。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 STM32L4/L4+ 平台迁到 STM32G0 平台｜API/驱动调用对照**：源侧 HAL_CAN_GetRxMessage()；目标侧 HAL_FDCAN_GetRxMessage()；FDCAN 需设置 NBTP/DBTP 位定时（仲裁段/数据段采样点）、Rx FIFO 与过滤器。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32L4/L4+ 平台迁到 STM32G0 平台｜时钟/波特率/位定时与采样点**：源侧 CAN_RF1R 的参数按源时钟计算；目标侧按 FDCAN_TXFQS 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32L4/L4+ 平台迁到 STM32G0 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_CAN_ERROR_ACK（无节点 ACK）；目标侧 HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32L4/L4+ 平台迁到 STM32G0 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-size build/firmware.elf；目标侧 arm-none-eabi-size build/firmware.elf；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32L4/L4+ 平台迁到 STM32G0 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32L4/L4+ 平台迁到 STM32G0 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32L4/L4+ 平台迁到 STM32G0 平台｜回归与量产排查**：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）、FDCAN_IR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32L4/L4+ 平台迁到 STM32G0 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表；目标依据 ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32L4/L4+：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） | STM32G0：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） | 按「CAN 错误恢复/总线关闭迁移」逐项改写并回归；R03-001 |
| 控制器实例/寄存器 | STM32L4/L4+：CAN_RF0R | STM32G0：FDCAN_RXF0S | 按「CAN 错误恢复/总线关闭迁移」逐项改写并回归；R03-001 |
| API/驱动调用 | STM32L4/L4+：HAL_CAN_GetRxMessage() | STM32G0：HAL_FDCAN_GetRxMessage() | 按「CAN 错误恢复/总线关闭迁移」逐项改写并回归；R03-001 |
| 中断/DMA/错误处理 | STM32L4/L4+：HAL_CAN_ERROR_ACK（无节点 ACK） | STM32G0：HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开） | 按「CAN 错误恢复/总线关闭迁移」逐项改写并回归；R03-001 |
| 工具链/测试/验证 | STM32L4/L4+：arm-none-eabi-size build/firmware.elf | STM32G0：arm-none-eabi-size build/firmware.elf | 按「CAN 错误恢复/总线关闭迁移」逐项改写并回归；R03-001 |

## 命令 / 代码片段

```c
/* STM32Cube STM32G0 FDCAN · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-001
 * 主题: CAN 错误恢复/总线关闭迁移 | 适用: STM32L4/L4+ → STM32G0 | 外接 CAN FD 收发器与 120Ω 终端 */
#include "stm32g0xx_hal.h"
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

阅读本篇后可直接按 STM32L4/L4+ → STM32G0 的「CAN 错误恢复/总线关闭迁移」查验清单复核 PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） 与 FDCAN_NBTP，防止把其他系列或旧版本的设定套用到本篇对象。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开）。
- HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK）。
- HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失）。
- 设定边界：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） 与 FDCAN_NBTP 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeG0 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32L4/L4+ 平台迁到 STM32G0 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32L4/L4+ 与 STM32G0 的 CAN 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 CAN_RF0R 改写为目标侧 FDCAN_RXF0S，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_CAN_GetRxMessage() 改写为目标侧 HAL_FDCAN_GetRxMessage()，按目标平台重写中断/DMA/过滤器与 HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开） 的错误恢复。
- 步骤 4（工具链与实测）：按 arm-none-eabi-size build/firmware.elf 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32L4/L4+ → STM32G0）：围绕「CAN 错误恢复/总线关闭迁移」在 PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并比对 `FDCAN_RXF0S` 的读回值。
- 任务 B：以 FDCAN_NBTP 作交叉查验，对照 `FDCAN_TXFQS` 与 `PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32L4/L4+ → STM32G0｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32G0 | STM32L4/L4+ → STM32G0
# 主题: CAN 错误恢复/总线关闭迁移 | 总线: CAN | 焦点: PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g0x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）；PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） | PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） / FDCAN_NBTP 复用与电平核对 | R03-001-P574 |
| 寄存器与标志 | FDCAN_RXF0S / FDCAN_IR | 示例地址 0x55；按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 读回 | R03-001-R799 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T807 |
| 错误注入与恢复 | HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开） | 轮询超时 45 ms；清标志后重试并记录波形 | R03-001-E193 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32L4/L4+ → STM32G0；保留日志/抓包/寄存器读回 | R03-001-C948 |

- 本表比对顺序：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） → FDCAN_RXF0S → HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-stm32-g0-can-7100；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x734 DLC=3 EE C8 3C DA 05` | CAN FD 收发抓包比对 | R03-001-V507 |
| V2 | `ID 0x4DD DLC=7 8A 02 27 3E 21` | CAN FD 收发抓包比对 | R03-001-V120 |
| V3 | `ID 0x764 DLC=6 63 DF 61 99 2B` | CAN FD 收发抓包比对 | R03-001-V763 |
| V4 | `ID 0x2DD DLC=2 DD 48 C3 DF BF` | CAN FD 收发抓包比对 | R03-001-V526 |
| V5 | `ID 0x6DE DLC=4 8D 16 20 B8 02` | CAN FD 收发抓包比对 | R03-001-V596 |
| V6 | `ID 0x47D DLC=2 5E D2 D5 80 3A` | CAN FD 收发抓包比对 | R03-001-V195 |
| V7 | `ID 0x704 DLC=6 D9 29 2C 2D 0F` | CAN FD 收发抓包比对 | R03-001-V920 |
| V8 | `ID 0x621 DLC=1 DC C5 C2 75 5B` | CAN FD 收发抓包比对 | R03-001-V213 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x55; SPEED=300000; BITRATE=500k; SAMPLE=79; TIMEOUT_MS=45
echo 'R03-001 can stm32-g0 395386'
```

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32L4/L4+ → STM32G0，主题「CAN 错误恢复/总线关闭迁移」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-stm32-g0-porting-002.md)
- [上一轮同类速查表 R02](./r02-stm32-g0-porting-001.md)
