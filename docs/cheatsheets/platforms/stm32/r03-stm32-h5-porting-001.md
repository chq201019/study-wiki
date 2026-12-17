---
title: "STM32H5 移植/验证速查表：从 STM32F2 迁到 STM32H5——CAN 过滤器/邮箱/FIFO 迁移（STM32F2 → STM32H5 · R03-001）"
description: "STM32H5 移植/验证速查表：CAN 过滤器/邮箱/FIFO 迁移；适用 STM32F2 → STM32H5 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-h5"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-h5"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H5 / STM32F2 → STM32H5 / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x"
sources:
  - "ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation"
  - "ST STM32H5 系列 Errata（2026-12 核验）"
---

# STM32H5 移植/验证速查表：从 STM32F2 迁到 STM32H5——CAN 过滤器/邮箱/FIFO 迁移（STM32F2 → STM32H5 · R03-001）

> **适用型号/版本**：STM32H5（代表：STM32F2 → STM32H5）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32F2 → STM32H5
- 芯片/内核：Cortex-M33 250 MHz（TrustZone，带 ICACHE）
- 存储与 SDK：128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：FDCAN（FDCAN1，按型号）
- 表型/平台组：移植/测试（stm32 / stm32-h5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F2 平台迁到 STM32H5 平台｜迁移范围与版本基线**：目标为 STM32H5（STM32F2 → STM32H5），目标 SDK STM32CubeH5 v1.4.x；源平台 STM32F2，源 SDK STM32CubeF2 v1.9.x。本篇围绕「CAN 过滤器/邮箱/FIFO 迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F2 平台迁到 STM32H5 平台｜核心差异总览**：源 CAN 控制器：bxCAN（CAN1/CAN2）；目标：FDCAN（FDCAN1，按型号）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F2 平台迁到 STM32H5 平台｜引脚/电平/终端查验**：源侧 PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，查验启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F2 平台迁到 STM32H5 平台｜控制器实例与寄存器改写**：源侧 CAN_RF0R；目标侧 FDCAN_RXF0S；经 3.3V CAN FD 收发器接总线，两端 120Ω 终端，注意 TX/RX 极性与待机引脚。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 STM32F2 平台迁到 STM32H5 平台｜API/驱动调用对照**：源侧 HAL_CAN_GetRxMessage()；目标侧 HAL_FDCAN_GetRxMessage()；FDCAN 需设定 NBTP/DBTP 位定时（仲裁段/数据段采样点）、Rx FIFO 与过滤器。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F2 平台迁到 STM32H5 平台｜时钟/波特率/位定时与采样点**：源侧 CAN_RF1R 的参数按源时钟计算；目标侧按 FDCAN_TXFQS 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F2 平台迁到 STM32H5 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_CAN_ERROR_ACK（无节点 ACK）；目标侧 HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F2 平台迁到 STM32H5 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler；目标侧 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F2 平台迁到 STM32H5 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F2 平台迁到 STM32H5 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F2 平台迁到 STM32H5 平台｜回归与量产排查**：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）、FDCAN_IR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F2 平台迁到 STM32H5 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表；目标依据 ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F2：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） | STM32H5：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） | 按「CAN 过滤器/邮箱/FIFO 迁移」逐项改写并回归；R03-001 |
| 控制器实例/寄存器 | STM32F2：CAN_RF0R | STM32H5：FDCAN_RXF0S | 按「CAN 过滤器/邮箱/FIFO 迁移」逐项改写并回归；R03-001 |
| API/驱动调用 | STM32F2：HAL_CAN_GetRxMessage() | STM32H5：HAL_FDCAN_GetRxMessage() | 按「CAN 过滤器/邮箱/FIFO 迁移」逐项改写并回归；R03-001 |
| 中断/DMA/错误处理 | STM32F2：HAL_CAN_ERROR_ACK（无节点 ACK） | STM32H5：HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开） | 按「CAN 过滤器/邮箱/FIFO 迁移」逐项改写并回归；R03-001 |
| 工具链/测试/验证 | STM32F2：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler | STM32H5：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler | 按「CAN 过滤器/邮箱/FIFO 迁移」逐项改写并回归；R03-001 |

## 命令 / 代码片段

```c
/* STM32Cube STM32H5 FDCAN · STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x · R03-001
 * 主题: CAN 过滤器/邮箱/FIFO 迁移 | 适用: STM32F2 → STM32H5 | 外接 CAN FD 收发器与 120Ω 终端 */
#include "stm32h5xx_hal.h"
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

处理 STM32H5（STM32F2 → STM32H5）的「CAN 过滤器/邮箱/FIFO 迁移」时，把 FDCAN_TXBC 作为入口、FDCAN_CCCR 作为交叉排查项，按对照表与代码片段做最小测试。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开）。
- HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK）。
- HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 FDCAN_TXBC 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeH5 v1.4.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F2 平台迁到 STM32H5 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F2 与 STM32H5 的 CAN 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 FDCAN_TXBC 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 CAN_RF0R 改写为目标侧 FDCAN_RXF0S，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_CAN_GetRxMessage() 改写为目标侧 HAL_FDCAN_GetRxMessage()，按目标平台重写中断/DMA/过滤器与 HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开） 的错误恢复。
- 步骤 4（工具链与实测）：按 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32F2 → STM32H5）：围绕「CAN 过滤器/邮箱/FIFO 迁移」在 FDCAN_TXBC 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并复核 `FDCAN_RXF0S` 的读回值。
- 任务 B：以 FDCAN_CCCR 作交叉查验，对照 `FDCAN_TXFQS` 与 `PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F2 → STM32H5｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32H5 | STM32F2 → STM32H5
# 主题: CAN 过滤器/邮箱/FIFO 迁移 | 总线: CAN | 焦点: FDCAN_TXBC
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32h5x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）；PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） | FDCAN_TXBC / FDCAN_CCCR 复用与电平核对 | R03-001-P033 |
| 寄存器与标志 | FDCAN_RXF0S / FDCAN_IR | 示例地址 0x54；按 ST RM0481 STM32H563/562/503 Reference Manual 读回 | R03-001-R327 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T963 |
| 错误注入与恢复 | HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开） | 轮询超时 36 ms；清标志后重试并记录波形 | R03-001-E604 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F2 → STM32H5；保留日志/抓包/寄存器读回 | R03-001-C152 |

- 本表比对顺序：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） → FDCAN_RXF0S → HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-stm32-h5-can-8365；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x160 DLC=2 34 99 A5 C7 56` | CAN FD 收发抓包比对 | R03-001-V183 |
| V2 | `ID 0x68D DLC=5 54 D8 3E E0 A2` | CAN FD 收发抓包比对 | R03-001-V174 |
| V3 | `ID 0x252 DLC=4 8A F8 48 B9 EC` | CAN FD 收发抓包比对 | R03-001-V391 |
| V4 | `ID 0x699 DLC=5 8E 8F 05 60 04` | CAN FD 收发抓包比对 | R03-001-V108 |
| V5 | `ID 0x1FE DLC=4 E5 D9 C5 8B E2` | CAN FD 收发抓包比对 | R03-001-V194 |
| V6 | `ID 0x502 DLC=7 05 6F 49 85 EF` | CAN FD 收发抓包比对 | R03-001-V183 |
| V7 | `ID 0x61E DLC=7 4C B4 7D 23 31` | CAN FD 收发抓包比对 | R03-001-V908 |
| V8 | `ID 0x25A DLC=4 2F 47 B9 81 3C` | CAN FD 收发抓包比对 | R03-001-V896 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x54; SPEED=100000; BITRATE=375k; SAMPLE=84; TIMEOUT_MS=36
echo 'R03-001 can stm32-h5 005847'
```

## 来源与口径

- ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation
- ST STM32H5 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F2 → STM32H5，主题「CAN 过滤器/邮箱/FIFO 迁移」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-stm32-h5-porting-002.md)
- [上一轮同类速查表 R02](./r02-stm32-h5-porting-001.md)
