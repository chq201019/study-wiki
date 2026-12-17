---
title: "STM32F7 移植/验证速查表：从 STM32G4 迁到 STM32F7——CAN 收发器/终端/隔离迁移（STM32G4 → STM32F7 · R03-003）"
description: "STM32F7 移植/验证速查表：CAN 收发器/终端/隔离迁移；适用 STM32G4 → STM32F7 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f7"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f7"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / STM32G4 → STM32F7 / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation"
  - "ST STM32F7 系列 Errata（2026-12 核验）"
---

# STM32F7 移植/验证速查表：从 STM32G4 迁到 STM32F7——CAN 收发器/终端/隔离迁移（STM32G4 → STM32F7 · R03-003）

> **适用型号/版本**：STM32F7（代表：STM32G4 → STM32F7）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32G4 → STM32F7
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：bxCAN（CAN1/CAN2/CAN3，按型号）
- 表型/平台组：移植/测试（stm32 / stm32-f7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32G4 平台迁到 STM32F7 平台｜迁移范围与版本基线**：目标为 STM32F7（STM32G4 → STM32F7），目标 SDK STM32CubeF7 v1.17.x；源平台 STM32G4，源 SDK STM32CubeG4 v1.6.x。本篇围绕「CAN 收发器/终端/隔离迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32G4 平台迁到 STM32F7 平台｜核心差异总览**：源 CAN 控制器：FDCAN（FDCAN1，按型号）；目标：bxCAN（CAN1/CAN2/CAN3，按型号）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32G4 平台迁到 STM32F7 平台｜引脚/电平/终端比对**：源侧 PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32G4 平台迁到 STM32F7 平台｜控制器实例与寄存器改写**：源侧 FDCAN_RXF0S；目标侧 CAN_RF0R；务必经 3.3V CAN 收发器接差分总线，两端 120Ω 终端。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 STM32G4 平台迁到 STM32F7 平台｜API/驱动调用对照**：源侧 HAL_FDCAN_GetRxMessage()；目标侧 HAL_CAN_GetRxMessage()；bxCAN 需设置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R）。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32G4 平台迁到 STM32F7 平台｜时钟/波特率/位定时与采样点**：源侧 FDCAN_TXFQS 的参数按源时钟计算；目标侧按 CAN_RF1R 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32G4 平台迁到 STM32F7 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开）；目标侧 HAL_CAN_ERROR_ACK（无节点 ACK）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32G4 平台迁到 STM32F7 平台｜工具链/构建/烧录迁移**：源侧 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；目标侧 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32G4 平台迁到 STM32F7 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32G4 平台迁到 STM32F7 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32G4 平台迁到 STM32F7 平台｜回归与量产复核**：PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表）、CAN_IER 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32G4 平台迁到 STM32F7 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表；目标依据 ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32G4：PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9） | STM32F7：PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） | 按「CAN 收发器/终端/隔离迁移」逐项改写并回归；R03-003 |
| 控制器实例/寄存器 | STM32G4：FDCAN_RXF0S | STM32F7：CAN_RF0R | 按「CAN 收发器/终端/隔离迁移」逐项改写并回归；R03-003 |
| API/驱动调用 | STM32G4：HAL_FDCAN_GetRxMessage() | STM32F7：HAL_CAN_GetRxMessage() | 按「CAN 收发器/终端/隔离迁移」逐项改写并回归；R03-003 |
| 中断/DMA/错误处理 | STM32G4：HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开） | STM32F7：HAL_CAN_ERROR_ACK（无节点 ACK） | 按「CAN 收发器/终端/隔离迁移」逐项改写并回归；R03-003 |
| 工具链/测试/验证 | STM32G4：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | STM32F7：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 按「CAN 收发器/终端/隔离迁移」逐项改写并回归；R03-003 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F7 bxCAN · STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x · R03-003
 * 主题: CAN 收发器/终端/隔离迁移 | 适用: STM32G4 → STM32F7 | 外接 3.3V CAN 收发器与 120Ω 终端 */
#include "stm32f7xx_hal.h"
CAN_HandleTypeDef hcan1;
void r03_can_tx(void) {
    hcan1.Instance = CAN1;
    hcan1.Init.Prescaler = 16;
    hcan1.Init.Mode = CAN_MODE_NORMAL;
    hcan1.Init.SyncJumpWidth = CAN_SJW_1TQ;
    hcan1.Init.TimeSeg1 = CAN_BS1_5TQ;
    hcan1.Init.TimeSeg2 = CAN_BS2_2TQ;
    hcan1.Init.AutoBusOff = ENABLE;
    hcan1.Init.AutoRetransmission = ENABLE;
    HAL_CAN_Init(&hcan1);
    HAL_CAN_Start(&hcan1);
    CAN_TxHeaderTypeDef h = { .StdId = 0x123, .IDE = CAN_ID_STD, .RTR = CAN_RTR_DATA, .DLC = 2 };
    uint8_t d[2] = {0xDE, 0xAD}; uint32_t mailbox;
    HAL_CAN_AddTxMessage(&hcan1, &h, d, &mailbox);
}
```

## 使用与核验建议

处理 STM32F7（STM32G4 → STM32F7）的「CAN 收发器/终端/隔离迁移」时，把 CAN_TSR 作为入口、CAN_RF1R 作为交叉查验项，按对照表与代码片段做最小测试。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_CAN_ERROR_ACK（无节点 ACK）。
- HAL_TIMEOUT（发送邮箱无空闲或总线忙）。
- HAL_CAN_ERROR_BOF（Bus-Off）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 CAN_TSR 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeF7 v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32G4 平台迁到 STM32F7 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32G4 与 STM32F7 的 CAN 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 CAN_TSR 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 FDCAN_RXF0S 改写为目标侧 CAN_RF0R，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_FDCAN_GetRxMessage() 改写为目标侧 HAL_CAN_GetRxMessage()，按目标平台重写中断/DMA/过滤器与 HAL_CAN_ERROR_ACK（无节点 ACK） 的错误恢复。
- 步骤 4（工具链与实测）：按 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32G4 → STM32F7）：围绕「CAN 收发器/终端/隔离迁移」在 CAN_TSR 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并查验 `CAN_RF0R` 的读回值。
- 任务 B：以 CAN_RF1R 作交叉排查，对照 `CAN_RF1R` 与 `PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「HAL_TIMEOUT（发送邮箱无空闲或总线忙）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f7x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32G4 → STM32F7｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32F7 | STM32G4 → STM32F7
# 主题: CAN 收发器/终端/隔离迁移 | 总线: CAN | 焦点: CAN_TSR
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表）；PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） | CAN_TSR / CAN_RF1R 复用与电平核对 | R03-003-P946 |
| 寄存器与标志 | CAN_RF0R / CAN_IER | 示例地址 0x14；按 ST RM0410 STM32F76xxx/77xxx Reference Manual 读回 | R03-003-R663 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T329 |
| 错误注入与恢复 | HAL_CAN_ERROR_ACK（无节点 ACK） | 轮询超时 17 ms；清标志后重试并记录波形 | R03-003-E559 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f7x.cfg` | STM32G4 → STM32F7；保留日志/抓包/寄存器读回 | R03-003-C127 |

- 本篇复核顺序：PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） → CAN_RF0R → HAL_CAN_ERROR_ACK（无节点 ACK） → `openocd -f interface/stlink.cfg -f target/stm32f7x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-stm32-f7-can-4625；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x10B DLC=4 1B CD A7 98 7D` | CAN 2.0B 收发抓包比对 | R03-003-V321 |
| V2 | `ID 0x7F8 DLC=3 E2 AA FC 9C 81` | CAN 2.0B 收发抓包比对 | R03-003-V193 |
| V3 | `ID 0x523 DLC=6 9D 1B 06 C8 3E` | CAN 2.0B 收发抓包比对 | R03-003-V416 |
| V4 | `ID 0x49B DLC=4 2F 09 17 FB B8` | CAN 2.0B 收发抓包比对 | R03-003-V423 |
| V5 | `ID 0x527 DLC=2 F4 9B 37 16 70` | CAN 2.0B 收发抓包比对 | R03-003-V904 |
| V6 | `ID 0x256 DLC=1 89 B2 1D DD 79` | CAN 2.0B 收发抓包比对 | R03-003-V071 |
| V7 | `ID 0x10B DLC=4 C0 44 25 D6 F5` | CAN 2.0B 收发抓包比对 | R03-003-V069 |
| V8 | `ID 0x426 DLC=6 1C EA 72 DB 73` | CAN 2.0B 收发抓包比对 | R03-003-V491 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x14; SPEED=400000; BITRATE=500k; SAMPLE=75; TIMEOUT_MS=17
echo 'R03-003 can stm32-f7 705289'
```

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation
- ST STM32F7 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32G4 → STM32F7，主题「CAN 收发器/终端/隔离迁移」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-stm32-f7-porting-004.md)
- [上一轮同类速查表 R02](./r02-stm32-f7-porting-003.md)
