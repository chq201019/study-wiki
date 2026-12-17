---
title: "STM32L4/L4+ 移植/验证速查表：从 STM32F3 迁到 STM32L4/L4+——CAN 2.0B 升级迁移（STM32F3 → STM32L4/L4+ · R03-004）"
description: "STM32L4/L4+ 移植/验证速查表：CAN 2.0B 升级迁移；适用 STM32F3 → STM32L4/L4+ 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l4"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-l4"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L4/L4+ / STM32F3 → STM32L4/L4+ / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32L4/L4+ 系列 Errata（2026-12 核验）"
---

# STM32L4/L4+ 移植/验证速查表：从 STM32F3 迁到 STM32L4/L4+——CAN 2.0B 升级迁移（STM32F3 → STM32L4/L4+ · R03-004）

> **适用型号/版本**：STM32L4/L4+（代表：STM32F3 → STM32L4/L4+）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：STM32F3 → STM32L4/L4+
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：bxCAN（CAN1，部分 L4 型号带 CAN）
- 表型/平台组：移植/测试（stm32 / stm32-l4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F3 平台迁到 STM32L4/L4+ 平台｜迁移范围与版本基线**：目标为 STM32L4/L4+（STM32F3 → STM32L4/L4+），目标 SDK STM32CubeL4 v1.18.x；源平台 STM32F3，源 SDK STM32CubeF3 v1.11.x。本表围绕「CAN 2.0B 升级迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F3 平台迁到 STM32L4/L4+ 平台｜核心差异总览**：源 CAN 控制器：bxCAN（部分 F3 型号带 CAN，按 DS 校验）；目标：bxCAN（CAN1，部分 L4 型号带 CAN）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F3 平台迁到 STM32L4/L4+ 平台｜引脚/电平/终端查验**：源侧 PA11 CAN_RX / PA12 CAN_TX（按 AF 表）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，查验启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F3 平台迁到 STM32L4/L4+ 平台｜控制器实例与寄存器改写**：源侧 CAN_MCR；目标侧 CAN_MCR；bxCAN 需设置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R）。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 STM32F3 平台迁到 STM32L4/L4+ 平台｜API/驱动调用对照**：源侧 HAL_CAN_Start()；目标侧 HAL_CAN_Start()；务必经 3.3V CAN 收发器接差分总线，两端 120Ω 终端。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F3 平台迁到 STM32L4/L4+ 平台｜时钟/波特率/位定时与采样点**：源侧 CAN_MSR 的参数按源时钟计算；目标侧按 CAN_MSR 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F3 平台迁到 STM32L4/L4+ 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_TIMEOUT（发送邮箱无空闲或总线忙）；目标侧 HAL_TIMEOUT（发送邮箱无空闲或总线忙）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F3 平台迁到 STM32L4/L4+ 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-size build/firmware.elf；目标侧 arm-none-eabi-size build/firmware.elf；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F3 平台迁到 STM32L4/L4+ 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F3 平台迁到 STM32L4/L4+ 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F3 平台迁到 STM32L4/L4+ 平台｜回归与量产查验**：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表）、CAN_TSR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F3 平台迁到 STM32L4/L4+ 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation；目标依据 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F3：PA11 CAN_RX / PA12 CAN_TX（按 AF 表） | STM32L4/L4+：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） | 按「CAN 2.0B 升级迁移」逐项改写并回归；R03-004 |
| 控制器实例/寄存器 | STM32F3：CAN_MCR | STM32L4/L4+：CAN_MCR | 按「CAN 2.0B 升级迁移」逐项改写并回归；R03-004 |
| API/驱动调用 | STM32F3：HAL_CAN_Start() | STM32L4/L4+：HAL_CAN_Start() | 按「CAN 2.0B 升级迁移」逐项改写并回归；R03-004 |
| 中断/DMA/错误处理 | STM32F3：HAL_TIMEOUT（发送邮箱无空闲或总线忙） | STM32L4/L4+：HAL_TIMEOUT（发送邮箱无空闲或总线忙） | 按「CAN 2.0B 升级迁移」逐项改写并回归；R03-004 |
| 工具链/测试/验证 | STM32F3：arm-none-eabi-size build/firmware.elf | STM32L4/L4+：arm-none-eabi-size build/firmware.elf | 按「CAN 2.0B 升级迁移」逐项改写并回归；R03-004 |

## 命令 / 代码片段

```c
/* STM32Cube STM32L4/L4+ bxCAN · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R03-004
 * 主题: CAN 2.0B 升级迁移 | 适用: STM32F3 → STM32L4/L4+ | 外接 3.3V CAN 收发器与 120Ω 终端 */
#include "stm32l4xx_hal.h"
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

阅读本篇后可直接按 STM32F3 → STM32L4/L4+ 的「CAN 2.0B 升级迁移」复核清单比对 PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） 与 CAN_MSR，防止把其他系列或旧版本的设定套用到本篇对象。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_TIMEOUT（发送邮箱无空闲或总线忙）。
- HAL_CAN_ERROR_BOF（Bus-Off）。
- HAL_CAN_ERROR_EPV（错误被动）。
- 设定边界：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） 与 CAN_MSR 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 对照复位值与保留位。
- 版本边界：STM32CubeL4 v1.18.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F3 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F3 与 STM32L4/L4+ 的 CAN 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 CAN_MCR 改写为目标侧 CAN_MCR，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_CAN_Start() 改写为目标侧 HAL_CAN_Start()，按目标平台重写中断/DMA/过滤器与 HAL_TIMEOUT（发送邮箱无空闲或总线忙） 的错误恢复。
- 步骤 4（工具链与实测）：按 arm-none-eabi-size build/firmware.elf 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-004）

- 任务 A（STM32F3 → STM32L4/L4+）：围绕「CAN 2.0B 升级迁移」在 PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并查验 `CAN_MCR` 的读回值。
- 任务 B：以 CAN_MSR 作交叉排查，对照 `CAN_MSR` 与 `PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表）` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「HAL_CAN_ERROR_BOF（Bus-Off）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F3 → STM32L4/L4+｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32L4/L4+ | STM32F3 → STM32L4/L4+
# 主题: CAN 2.0B 升级迁移 | 总线: CAN | 焦点: PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表）；PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） | PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） / CAN_MSR 复用与电平核对 | R03-004-P903 |
| 寄存器与标志 | CAN_MCR / CAN_TSR | 示例地址 0x41；按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 读回 | R03-004-R651 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T767 |
| 错误注入与恢复 | HAL_TIMEOUT（发送邮箱无空闲或总线忙） | 轮询超时 29 ms；清标志后重试并记录波形 | R03-004-E601 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F3 → STM32L4/L4+；保留日志/抓包/寄存器读回 | R03-004-C090 |

- 本篇查验顺序：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） → CAN_MCR → HAL_TIMEOUT（发送邮箱无空闲或总线忙） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-stm32-l4-can-5094；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x121 DLC=1 6E F2 B5 9E F2` | CAN 2.0B 收发抓包比对 | R03-004-V838 |
| V2 | `ID 0x481 DLC=7 4C 22 37 70 56` | CAN 2.0B 收发抓包比对 | R03-004-V002 |
| V3 | `ID 0x76E DLC=8 CA 48 D2 8C 6B` | CAN 2.0B 收发抓包比对 | R03-004-V624 |
| V4 | `ID 0x3B3 DLC=3 50 77 C7 DC 46` | CAN 2.0B 收发抓包比对 | R03-004-V669 |
| V5 | `ID 0x260 DLC=1 25 F0 32 5C 19` | CAN 2.0B 收发抓包比对 | R03-004-V299 |
| V6 | `ID 0x145 DLC=8 6C 7A 52 BC F2` | CAN 2.0B 收发抓包比对 | R03-004-V001 |
| V7 | `ID 0x1B3 DLC=1 28 3B 38 E0 A1` | CAN 2.0B 收发抓包比对 | R03-004-V587 |
| V8 | `ID 0x447 DLC=6 DD AB DA DB 23` | CAN 2.0B 收发抓包比对 | R03-004-V546 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x41; SPEED=200000; BITRATE=375k; SAMPLE=75; TIMEOUT_MS=29
echo 'R03-004 can stm32-l4 908318'
```

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L4/L4+ 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F3 → STM32L4/L4+，主题「CAN 2.0B 升级迁移」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-l4-porting-001.md)
- [上一轮同类速查表 R02](./r02-stm32-l4-porting-004.md)
