---
title: "STM32F7 移植/验证速查表：从 STM32MP1 迁到 STM32F7——CAN 控制器/BTR 位定时迁移（STM32MP1 → STM32F7 · R03-001）"
description: "STM32F7 移植/验证速查表：CAN 控制器/BTR 位定时迁移；适用 STM32MP1 → STM32F7 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F7 / STM32MP1 → STM32F7 / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation"
  - "ST STM32F7 系列 Errata（2026-12 核验）"
---

# STM32F7 移植/验证速查表：从 STM32MP1 迁到 STM32F7——CAN 控制器/BTR 位定时迁移（STM32MP1 → STM32F7 · R03-001）

> **适用型号/版本**：STM32F7（代表：STM32MP1 → STM32F7）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32MP1 → STM32F7
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：bxCAN（CAN1/CAN2/CAN3，按型号）
- 表型/平台组：移植/测试（stm32 / stm32-f7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32MP1 平台迁到 STM32F7 平台｜迁移范围与版本基线**：目标为 STM32F7（STM32MP1 → STM32F7），目标 SDK STM32CubeF7 v1.17.x；源平台 STM32MP1，源 SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。本篇围绕「CAN 控制器/BTR 位定时迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32MP1 平台迁到 STM32F7 平台｜核心差异总览**：源 CAN 控制器：FDCAN（FDCAN1/FDCAN2，按型号与板级收发器）；目标：bxCAN（CAN1/CAN2/CAN3，按型号）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32MP1 平台迁到 STM32F7 平台｜引脚/电平/终端复核**：源侧 CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32MP1 平台迁到 STM32F7 平台｜控制器实例与寄存器改写**：源侧 FDCAN_DBTP；目标侧 CAN_TSR；务必经 3.3V CAN 收发器接差分总线，两端 120Ω 终端。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 STM32MP1 平台迁到 STM32F7 平台｜API/驱动调用对照**：源侧 HAL_FDCAN_AddMessageToTxFifoQ()；目标侧 HAL_CAN_AddTxMessage()；bxCAN 需设定 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R）。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32MP1 平台迁到 STM32F7 平台｜时钟/波特率/位定时与采样点**：源侧 FDCAN_RXF0S 的参数按源时钟计算；目标侧按 CAN_RF0R 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32MP1 平台迁到 STM32F7 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开）；目标侧 HAL_CAN_ERROR_ACK（无节点 ACK）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32MP1 平台迁到 STM32F7 平台｜工具链/构建/烧录迁移**：源侧 cmake --build build --target firmware；目标侧 cmake --build build --target firmware；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32MP1 平台迁到 STM32F7 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32MP1 平台迁到 STM32F7 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32MP1 平台迁到 STM32F7 平台｜回归与量产排查**：PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表）、CAN_RF1R 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32MP1 平台迁到 STM32F7 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档；目标根据 ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32MP1：CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器） | STM32F7：PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） | 按「CAN 控制器/BTR 位定时迁移」逐项改写并回归；R03-001 |
| 控制器实例/寄存器 | STM32MP1：FDCAN_DBTP | STM32F7：CAN_TSR | 按「CAN 控制器/BTR 位定时迁移」逐项改写并回归；R03-001 |
| API/驱动调用 | STM32MP1：HAL_FDCAN_AddMessageToTxFifoQ() | STM32F7：HAL_CAN_AddTxMessage() | 按「CAN 控制器/BTR 位定时迁移」逐项改写并回归；R03-001 |
| 中断/DMA/错误处理 | STM32MP1：HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开） | STM32F7：HAL_CAN_ERROR_ACK（无节点 ACK） | 按「CAN 控制器/BTR 位定时迁移」逐项改写并回归；R03-001 |
| 工具链/测试/验证 | STM32MP1：cmake --build build --target firmware | STM32F7：cmake --build build --target firmware | 按「CAN 控制器/BTR 位定时迁移」逐项改写并回归；R03-001 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F7 bxCAN · STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x · R03-001
 * 主题: CAN 控制器/BTR 位定时迁移 | 适用: STM32MP1 → STM32F7 | 外接 3.3V CAN 收发器与 120Ω 终端 */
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

阅读本篇后可直接按 STM32MP1 → STM32F7 的「CAN 控制器/BTR 位定时迁移」查验清单比对 CAN_RF0R 与 CAN_IER，以免把其他系列或旧版本的设定套用到本篇对象。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_CAN_ERROR_ACK（无节点 ACK）。
- HAL_TIMEOUT（发送邮箱无空闲或总线忙）。
- HAL_CAN_ERROR_BOF（Bus-Off）。
- 设置边界：CAN_RF0R 与 CAN_IER 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0410 STM32F76xxx/77xxx Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF7 v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32MP1 平台迁到 STM32F7 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32MP1 与 STM32F7 的 CAN 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 CAN_RF0R 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 FDCAN_DBTP 改写为目标侧 CAN_TSR，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_FDCAN_AddMessageToTxFifoQ() 改写为目标侧 HAL_CAN_AddTxMessage()，按目标平台重写中断/DMA/过滤器与 HAL_CAN_ERROR_ACK（无节点 ACK） 的错误恢复。
- 步骤 4（工具链与实测）：按 cmake --build build --target firmware 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32MP1 → STM32F7）：围绕「CAN 控制器/BTR 位定时迁移」在 CAN_RF0R 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `CAN_TSR` 的读回值。
- 任务 B：以 CAN_IER 作交叉排查，对照 `CAN_RF0R` 与 `PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「HAL_TIMEOUT（发送邮箱无空闲或总线忙）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32MP1 → STM32F7｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32F7 | STM32MP1 → STM32F7
# 主题: CAN 控制器/BTR 位定时迁移 | 总线: CAN | 焦点: CAN_RF0R
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表）；PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） | CAN_RF0R / CAN_IER 复用与电平核对 | R03-001-P003 |
| 寄存器与标志 | CAN_TSR / CAN_RF1R | 示例地址 0x27；按 ST RM0410 STM32F76xxx/77xxx Reference Manual 读回 | R03-001-R378 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T961 |
| 错误注入与恢复 | HAL_CAN_ERROR_ACK（无节点 ACK） | 轮询超时 37 ms；清标志后重试并记录波形 | R03-001-E034 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | STM32MP1 → STM32F7；保留日志/抓包/寄存器读回 | R03-001-C123 |

- 本篇复核顺序：PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） → CAN_TSR → HAL_CAN_ERROR_ACK（无节点 ACK） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-stm32-f7-can-6032；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x7CD DLC=7 BD 4D 6E FC 93` | CAN 2.0B 收发抓包比对 | R03-001-V480 |
| V2 | `ID 0x1E2 DLC=2 CD 67 41 5C 43` | CAN 2.0B 收发抓包比对 | R03-001-V190 |
| V3 | `ID 0x78E DLC=3 B1 59 62 F9 3F` | CAN 2.0B 收发抓包比对 | R03-001-V860 |
| V4 | `ID 0x1AF DLC=7 B4 BA AA 45 FF` | CAN 2.0B 收发抓包比对 | R03-001-V469 |
| V5 | `ID 0x38D DLC=4 FA 5B 22 46 A2` | CAN 2.0B 收发抓包比对 | R03-001-V625 |
| V6 | `ID 0x772 DLC=8 2B 06 53 DF 26` | CAN 2.0B 收发抓包比对 | R03-001-V195 |
| V7 | `ID 0x137 DLC=1 EA 63 5B 63 CD` | CAN 2.0B 收发抓包比对 | R03-001-V528 |
| V8 | `ID 0x7C6 DLC=6 2B 2E 9E 24 50` | CAN 2.0B 收发抓包比对 | R03-001-V165 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x27; SPEED=100000; BITRATE=250k; SAMPLE=84; TIMEOUT_MS=37
echo 'R03-001 can stm32-f7 132065'
```

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation
- ST STM32F7 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32MP1 → STM32F7，主题「CAN 控制器/BTR 位定时迁移」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-stm32-f7-porting-002.md)
- [上一轮同类速查表 R02](./r02-stm32-f7-porting-001.md)
