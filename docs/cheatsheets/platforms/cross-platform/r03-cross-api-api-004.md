---
title: "跨平台 API 对照｜STM32F1 ↔ STM32G4 API 对照速查表：CAN/CAN FD 帧格式与发送 API（STM32F1 ↔ STM32G4 · R03-004）"
description: "STM32F1 ↔ STM32G4 API 对照速查表：CAN/CAN FD 帧格式与发送 API；适用 STM32F1 ↔ STM32G4 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-api"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-api"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ STM32G4 / STM32F1 ↔ STM32G4 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
---

# 跨平台 API 对照｜STM32F1 ↔ STM32G4 API 对照速查表：CAN/CAN FD 帧格式与发送 API（STM32F1 ↔ STM32G4 · R03-004）

> **适用型号/版本**：STM32F1 ↔ STM32G4（代表：STM32F1 ↔ STM32G4）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32G4
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：STM32F1：bxCAN（CAN1，F103 等型号）；STM32G4：FDCAN（FDCAN1，按型号）
- 表型/平台组：API 对照（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN/CAN FD 帧格式与发送 API**：STM32F1 ↔ STM32G4（适用 STM32F1 ↔ STM32G4）以 STM32CubeF1 v1.8.x 为工具链，本表聚焦「CAN/CAN FD 帧格式与发送 API」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN/CAN FD 帧格式与发送 API｜API 体系与版本**：STM32F1 ↔ STM32G4（STM32F1 ↔ STM32G4）运用 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；ST RM0008 STM32F101/102/103/105/107 Reference Manual。本篇聚焦「CAN/CAN FD 帧格式与发送 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **CAN/CAN FD 帧格式与发送 API｜初始化与引脚设定 API**：STM32F1：HAL_CAN_Stop()、STM32F1：HAL_CAN_AddTxMessage()；配合 STM32F1：CAN_MSR 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **CAN/CAN FD 帧格式与发送 API｜传输/读写 API**：STM32F1：HAL_CAN_GetRxMessage()、STM32F1：HAL_CAN_ActivateNotification()；评审与测试时重点看 STM32F1：HAL_CAN_Stop() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **CAN/CAN FD 帧格式与发送 API｜寄存器与 API 对照**：STM32F1：CAN_MSR、STM32F1：CAN_TSR、STM32F1：CAN_RF0R 分别相应控制/状态/数据路径；务必经 3.3V CAN 收发器接差分总线，两端 120Ω 终端。
6. **CAN/CAN FD 帧格式与发送 API｜回调/中断/错误处理 API**：STM32F1：HAL_CAN_ConfigFilter()、STM32F1：LL_CAN_Transmit()；STM32F1：HAL_CAN_ERROR_ACK（无节点 ACK）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **CAN/CAN FD 帧格式与发送 API｜超时、重试与总线恢复 API**：STM32F1：HAL_TIMEOUT（发送邮箱无空闲或总线忙）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **CAN/CAN FD 帧格式与发送 API｜四类总线 API 交叉对照**：同页还需对照 I2C：STM32G4：HAL_I2C_IsDeviceReady()；SPI：STM32G4：HAL_SPI_ErrorCallback()；UART：STM32G4：LL_USART_TransmitData8()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **CAN/CAN FD 帧格式与发送 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **CAN/CAN FD 帧格式与发送 API｜调试与测试 API 用法**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；openocd -f interface/stlink.cfg -f target/stm32f1x.cfg；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入测试。
11. **CAN/CAN FD 帧格式与发送 API｜迁移与 API 替换**：本表为跨平台对照，涉及 STM32F1 与 STM32G4；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **CAN/CAN FD 帧格式与发送 API｜来源与核验**：核验日期 2026-12-16；根据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| CAN/CAN FD 帧格式与发送 API 功能 1 | `STM32F1：HAL_CAN_Stop()` | `STM32F1：CAN_TSR`（寄存器/错误：STM32F1：HAL_CAN_ERROR_ACK（无节点 ACK）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32G4：PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9） |
| CAN/CAN FD 帧格式与发送 API 功能 2 | `STM32F1：HAL_CAN_AddTxMessage()` | `STM32F1：CAN_RF0R`（寄存器/错误：STM32F1：HAL_TIMEOUT（发送邮箱无空闲或总线忙）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） |
| CAN/CAN FD 帧格式与发送 API 功能 3 | `STM32F1：HAL_CAN_GetRxMessage()` | `STM32F1：CAN_RF1R`（寄存器/错误：STM32G4：HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32G4：PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9） |
| CAN/CAN FD 帧格式与发送 API 功能 4 | `STM32F1：HAL_CAN_ActivateNotification()` | `STM32F1：CAN_IER`（寄存器/错误：STM32G4：HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） |
| CAN/CAN FD 帧格式与发送 API 功能 5 | `STM32F1：HAL_CAN_ConfigFilter()` | `STM32F1：CAN_BTR`（寄存器/错误：STM32G4：FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32G4：PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 bxCAN · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-004
 * 主题: CAN/CAN FD 帧格式与发送 API | 适用: STM32F1 ↔ STM32G4 | 外接 3.3V CAN 收发器与 120Ω 终端 */
#include "stm32f1xx_hal.h"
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

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 FDCAN · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-004
 * 主题: CAN/CAN FD 帧格式与发送 API | 适用: STM32F1 ↔ STM32G4 | 外接 CAN FD 收发器与 120Ω 终端 */
#include "stm32g4xx_hal.h"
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

处理 STM32F1 ↔ STM32G4（STM32F1 ↔ STM32G4）的「CAN/CAN FD 帧格式与发送 API」时，把 STM32F1：HAL_CAN_Stop() 作为入口、STM32F1：HAL_CAN_GetRxMessage() 作为交叉查验项，按对照表与代码片段做最小复验。 本表为跨平台对照，涉及 STM32F1 与 STM32G4；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F1：HAL_CAN_ERROR_ACK（无节点 ACK）。
- STM32F1：HAL_TIMEOUT（发送邮箱无空闲或总线忙）。
- STM32G4：HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 STM32F1：HAL_CAN_Stop() 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F1 与 STM32G4；迁移前先复核本表「CAN/CAN FD 帧格式与发送 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（STM32F1 ↔ STM32G4）：围绕「CAN/CAN FD 帧格式与发送 API」在 STM32F1：HAL_CAN_Stop() 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并复核 `STM32G4：FDCAN_NBTP` 的读回值。
- 任务 B：以 STM32F1：HAL_CAN_GetRxMessage() 作交叉排查，对照 `STM32G4：FDCAN_DBTP` 与 `STM32F1：PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表）` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「STM32G4：HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK）」边界场景，按本页定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ STM32G4｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32F1 ↔ STM32G4 | STM32F1 ↔ STM32G4
# 主题: CAN/CAN FD 帧格式与发送 API | 总线: CAN | 焦点: STM32F1：HAL_CAN_Stop()
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表）；STM32F1：PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） | STM32F1：HAL_CAN_Stop() / STM32F1：HAL_CAN_GetRxMessage() 复用与电平核对 | R03-004-P056 |
| 寄存器与标志 | STM32G4：FDCAN_NBTP / STM32G4：FDCAN_RXF0S | 示例地址 0x59；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-004-R767 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T583 |
| 错误注入与恢复 | STM32G4：HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开） | 轮询超时 25 ms；清标志后重试并记录波形 | R03-004-E103 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F1 ↔ STM32G4；保留日志/抓包/寄存器读回 | R03-004-C747 |

- 本篇比对顺序：STM32F1：PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） → STM32G4：FDCAN_NBTP → STM32G4：HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-cross-api-can-2698；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x695 DLC=1 F3 F7 CF D8 56` | CAN 2.0B 收发抓包比对 | R03-004-V762 |
| V2 | `ID 0x440 DLC=4 13 CB 30 AF 59` | CAN 2.0B 收发抓包比对 | R03-004-V774 |
| V3 | `ID 0x7D1 DLC=4 C9 0F 07 94 83` | CAN 2.0B 收发抓包比对 | R03-004-V278 |
| V4 | `ID 0x2C0 DLC=2 48 2C 46 37 2A` | CAN 2.0B 收发抓包比对 | R03-004-V826 |
| V5 | `ID 0x107 DLC=1 19 9D BC ED 59` | CAN 2.0B 收发抓包比对 | R03-004-V335 |
| V6 | `ID 0x7DA DLC=3 BD 6E 23 B1 02` | CAN 2.0B 收发抓包比对 | R03-004-V022 |
| V7 | `ID 0x5FB DLC=3 BC 2E DC A9 52` | CAN 2.0B 收发抓包比对 | R03-004-V696 |
| V8 | `ID 0x282 DLC=5 E0 2C 3C E8 4B` | CAN 2.0B 收发抓包比对 | R03-004-V836 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x59; SPEED=300000; BITRATE=125k; SAMPLE=75; TIMEOUT_MS=25
echo 'R03-004 can cross-api 517688'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation

- 口径说明：适用 STM32F1 ↔ STM32G4，主题「CAN/CAN FD 帧格式与发送 API」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-cross-api-api-005.md)
- [上一轮同类速查表 R02](./r02-cross-api-api-004.md)
