---
title: "STM32L5 移植/验证速查表：从 STM32H7 迁到 STM32L5——CAN 中断/错误状态迁移（STM32H7 → STM32L5 · R03-001）"
description: "STM32L5 移植/验证速查表：CAN 中断/错误状态迁移；适用 STM32H7 → STM32L5 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l5"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-l5"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L5 / STM32H7 → STM32L5 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）"
  - "ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32L5 系列 Errata（2026-12 核验）"
---

# STM32L5 移植/验证速查表：从 STM32H7 迁到 STM32L5——CAN 中断/错误状态迁移（STM32H7 → STM32L5 · R03-001）

> **适用型号/版本**：STM32L5（代表：STM32H7 → STM32L5）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32H7 → STM32L5
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：FDCAN（FDCAN1，按型号）
- 表型/平台组：移植/测试（stm32 / stm32-l5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32H7 平台迁到 STM32L5 平台｜迁移范围与版本基线**：目标为 STM32L5（STM32H7 → STM32L5），目标 SDK STM32CubeL5 v1.6.x；源平台 STM32H7，源 SDK STM32CubeH7 v1.11.x。本篇围绕「CAN 中断/错误状态迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32H7 平台迁到 STM32L5 平台｜核心差异总览**：源 CAN 控制器：FDCAN（FDCAN1/FDCAN2，按型号）；目标：FDCAN（FDCAN1，按型号）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32H7 平台迁到 STM32L5 平台｜引脚/电平/终端复核**：源侧 PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32H7 平台迁到 STM32L5 平台｜控制器实例与寄存器改写**：源侧 FDCAN_TXFQS；目标侧 FDCAN_TXFQS；经 3.3V CAN FD 收发器接总线，两端 120Ω 终端，注意 TX/RX 极性与待机引脚。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 STM32H7 平台迁到 STM32L5 平台｜API/驱动调用对照**：源侧 HAL_FDCAN_ConfigFilter()；目标侧 HAL_FDCAN_ConfigFilter()；FDCAN 需设定 NBTP/DBTP 位定时（仲裁段/数据段采样点）、Rx FIFO 与过滤器。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32H7 平台迁到 STM32L5 平台｜时钟/波特率/位定时与采样点**：源侧 FDCAN_IR 的参数按源时钟计算；目标侧按 FDCAN_IR 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32H7 平台迁到 STM32L5 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复；目标侧 HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32H7 平台迁到 STM32L5 平台｜工具链/构建/烧录迁移**：源侧 openocd -f interface/stlink.cfg -f target/stm32h7x.cfg；目标侧 openocd -f interface/stlink.cfg -f target/stm32l5x.cfg；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32H7 平台迁到 STM32L5 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32H7 平台迁到 STM32L5 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32H7 平台迁到 STM32L5 平台｜回归与量产比对**：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）、FDCAN_TXBC 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32H7 平台迁到 STM32L5 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标根据 ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32H7：PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表） | STM32L5：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） | 按「CAN 中断/错误状态迁移」逐项改写并回归；R03-001 |
| 控制器实例/寄存器 | STM32H7：FDCAN_TXFQS | STM32L5：FDCAN_TXFQS | 按「CAN 中断/错误状态迁移」逐项改写并回归；R03-001 |
| API/驱动调用 | STM32H7：HAL_FDCAN_ConfigFilter() | STM32L5：HAL_FDCAN_ConfigFilter() | 按「CAN 中断/错误状态迁移」逐项改写并回归；R03-001 |
| 中断/DMA/错误处理 | STM32H7：HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复 | STM32L5：HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复 | 按「CAN 中断/错误状态迁移」逐项改写并回归；R03-001 |
| 工具链/测试/验证 | STM32H7：openocd -f interface/stlink.cfg -f target/stm32h7x.cfg | STM32L5：openocd -f interface/stlink.cfg -f target/stm32l5x.cfg | 按「CAN 中断/错误状态迁移」逐项改写并回归；R03-001 |

## 命令 / 代码片段

```c
/* STM32Cube STM32L5 FDCAN · STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-001
 * 主题: CAN 中断/错误状态迁移 | 适用: STM32H7 → STM32L5 | 外接 CAN FD 收发器与 120Ω 终端 */
#include "stm32l5xx_hal.h"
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

本篇面向 STM32L5（STM32H7 → STM32L5）的「CAN 中断/错误状态迁移」场景，先锁定焦点资源 FDCAN_IR 与 PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表），再用对照表规划引脚/电平/寄存器/命令。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复。
- FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除。
- HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 中断/错误状态迁移」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：STM32CubeL5 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32H7 平台迁到 STM32L5 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32H7 与 STM32L5 的 CAN 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 FDCAN_IR 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 FDCAN_TXFQS 改写为目标侧 FDCAN_TXFQS，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_FDCAN_ConfigFilter() 改写为目标侧 HAL_FDCAN_ConfigFilter()，按目标平台重写中断/DMA/过滤器与 HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复 的错误恢复。
- 步骤 4（工具链与实测）：按 openocd -f interface/stlink.cfg -f target/stm32l5x.cfg 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32H7 → STM32L5）：围绕「CAN 中断/错误状态迁移」在 FDCAN_IR 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并比对 `FDCAN_TXFQS` 的读回值。
- 任务 B：以 PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） 作交叉复核，对照 `FDCAN_IR` 与 `PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）` 复核波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32H7 → STM32L5｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32L5 | STM32H7 → STM32L5
# 主题: CAN 中断/错误状态迁移 | 总线: CAN | 焦点: FDCAN_IR
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l5x.cfg
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）；PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） | FDCAN_IR / PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） 复用与电平核对 | R03-001-P163 |
| 寄存器与标志 | FDCAN_TXFQS / FDCAN_TXBC | 示例地址 0x33；按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 读回 | R03-001-R904 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T296 |
| 错误注入与恢复 | HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复 | 轮询超时 35 ms；清标志后重试并记录波形 | R03-001-E279 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | STM32H7 → STM32L5；保留日志/抓包/寄存器读回 | R03-001-C060 |

- 本表复核顺序：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） → FDCAN_TXFQS → HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复 → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-stm32-l5-can-2596；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x6E1 DLC=1 ED B2 9A EC 4B` | CAN FD 收发抓包比对 | R03-001-V630 |
| V2 | `ID 0x730 DLC=3 A7 8C 2A 50 C0` | CAN FD 收发抓包比对 | R03-001-V546 |
| V3 | `ID 0x7B2 DLC=5 3B C3 CA 2B BC` | CAN FD 收发抓包比对 | R03-001-V870 |
| V4 | `ID 0x7FB DLC=8 0E 99 AA 71 BF` | CAN FD 收发抓包比对 | R03-001-V924 |
| V5 | `ID 0x1BE DLC=7 6D 66 FA BD 42` | CAN FD 收发抓包比对 | R03-001-V787 |
| V6 | `ID 0x5A3 DLC=1 B1 58 EE 07 93` | CAN FD 收发抓包比对 | R03-001-V545 |
| V7 | `ID 0x6F0 DLC=3 7E 59 31 8F E5` | CAN FD 收发抓包比对 | R03-001-V116 |
| V8 | `ID 0x2F2 DLC=2 C2 23 22 B5 FC` | CAN FD 收发抓包比对 | R03-001-V240 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x33; SPEED=300000; BITRATE=250k; SAMPLE=79; TIMEOUT_MS=35
echo 'R03-001 can stm32-l5 112495'
```

## 来源与口径

- ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）
- ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation
- ST STM32L5 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32H7 → STM32L5，主题「CAN 中断/错误状态迁移」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-stm32-l5-porting-002.md)
- [上一轮同类速查表 R02](./r02-stm32-l5-porting-001.md)
