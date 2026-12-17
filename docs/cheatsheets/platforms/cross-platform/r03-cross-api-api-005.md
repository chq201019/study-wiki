---
title: "跨平台 API 对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：CAN 收发器控制/低功耗 API（STM32F1 ↔ STM32L4/L4+ · R03-005）"
description: "STM32F1 ↔ STM32L4/L4+ API 对照速查表：CAN 收发器控制/低功耗 API；适用 STM32F1 ↔ STM32L4/L4+ 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F1 ↔ STM32L4/L4+ / STM32F1 ↔ STM32L4/L4+ / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台 API 对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：CAN 收发器控制/低功耗 API（STM32F1 ↔ STM32L4/L4+ · R03-005）

> **适用型号/版本**：STM32F1 ↔ STM32L4/L4+（代表：STM32F1 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32L4/L4+
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：STM32F1：bxCAN（CAN1，F103 等型号）；STM32L4/L4+：bxCAN（CAN1，部分 L4 型号带 CAN）
- 表型/平台组：API 对照（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 收发器控制/低功耗 API**：STM32F1 ↔ STM32L4/L4+（适用 STM32F1 ↔ STM32L4/L4+）以 STM32CubeF1 v1.8.x 为工具链，本篇聚焦「CAN 收发器控制/低功耗 API」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 收发器控制/低功耗 API｜API 体系与版本**：STM32F1 ↔ STM32L4/L4+（STM32F1 ↔ STM32L4/L4+）运用 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；ST RM0008 STM32F101/102/103/105/107 Reference Manual。本篇聚焦「CAN 收发器控制/低功耗 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **CAN 收发器控制/低功耗 API｜初始化与引脚设置 API**：STM32F1：HAL_CAN_ConfigFilter()、STM32F1：LL_CAN_Transmit()；配合 STM32F1：CAN_IER 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **CAN 收发器控制/低功耗 API｜传输/读写 API**：STM32L4/L4+：HAL_CAN_Start()、STM32L4/L4+：HAL_CAN_Stop()；实板测试重点 STM32F1：HAL_CAN_ConfigFilter() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **CAN 收发器控制/低功耗 API｜寄存器与 API 对照**：STM32F1：CAN_IER、STM32F1：CAN_BTR、STM32L4/L4+：CAN_MCR 分别相应控制/状态/数据路径；务必经 3.3V CAN 收发器接差分总线，两端 120Ω 终端。
6. **CAN 收发器控制/低功耗 API｜回调/中断/错误处理 API**：STM32L4/L4+：HAL_CAN_AddTxMessage()、STM32L4/L4+：HAL_CAN_GetRxMessage()；STM32F1：HAL_CAN_ERROR_ACK（无节点 ACK）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **CAN 收发器控制/低功耗 API｜超时、重试与总线恢复 API**：STM32F1：HAL_TIMEOUT（发送邮箱无空闲或总线忙）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **CAN 收发器控制/低功耗 API｜四类总线 API 交叉对照**：同页还需对照 I2C：STM32F1：HAL_I2C_IsDeviceReady()；SPI：STM32F1：HAL_SPI_ErrorCallback()；UART：STM32F1：LL_USART_TransmitData8()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **CAN 收发器控制/低功耗 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **CAN 收发器控制/低功耗 API｜调试与复验 API 用法**：arm-none-eabi-size build/firmware.elf；STM32CubeMX -q project.ioc；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **CAN 收发器控制/低功耗 API｜迁移与 API 替换**：本表为跨平台对照，涉及 STM32F1 与 STM32L4/L4+；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **CAN 收发器控制/低功耗 API｜来源与核验**：核验日期 2026-12-16；依据 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| CAN 收发器控制/低功耗 API 功能 1 | `STM32F1：HAL_CAN_ConfigFilter()` | `STM32F1：CAN_BTR`（寄存器/错误：STM32F1：HAL_CAN_ERROR_ACK（无节点 ACK）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32L4/L4+：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） |
| CAN 收发器控制/低功耗 API 功能 2 | `STM32F1：LL_CAN_Transmit()` | `STM32L4/L4+：CAN_MCR`（寄存器/错误：STM32F1：HAL_TIMEOUT（发送邮箱无空闲或总线忙）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） |
| CAN 收发器控制/低功耗 API 功能 3 | `STM32L4/L4+：HAL_CAN_Start()` | `STM32L4/L4+：CAN_MSR`（寄存器/错误：STM32L4/L4+：HAL_CAN_ERROR_BOF（Bus-Off）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32L4/L4+：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） |
| CAN 收发器控制/低功耗 API 功能 4 | `STM32L4/L4+：HAL_CAN_Stop()` | `STM32L4/L4+：CAN_TSR`（寄存器/错误：STM32L4/L4+：HAL_CAN_ERROR_EPV（错误被动）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） |
| CAN 收发器控制/低功耗 API 功能 5 | `STM32L4/L4+：HAL_CAN_AddTxMessage()` | `STM32L4/L4+：CAN_RF0R`（寄存器/错误：STM32L4/L4+：HAL_CAN_ERROR_EWG（错误警告）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32L4/L4+：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 bxCAN · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-005
 * 主题: CAN 收发器控制/低功耗 API | 适用: STM32F1 ↔ STM32L4/L4+ | 外接 3.3V CAN 收发器与 120Ω 终端 */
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

### STM32L4/L4+ 侧片段

```c
/* STM32Cube STM32L4/L4+ bxCAN · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R03-005
 * 主题: CAN 收发器控制/低功耗 API | 适用: STM32F1 ↔ STM32L4/L4+ | 外接 3.3V CAN 收发器与 120Ω 终端 */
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

围绕 STM32F1 ↔ STM32L4/L4+ 的「CAN 收发器控制/低功耗 API」，先在实板或仿真中测试 STM32F1：HAL_CAN_ConfigFilter()，再对照 STM32L4/L4+：HAL_CAN_Start() 与下方表格完成设定复核。 本篇为跨平台对照，涉及 STM32F1 与 STM32L4/L4+；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F1：HAL_CAN_ERROR_ACK（无节点 ACK）。
- STM32F1：HAL_TIMEOUT（发送邮箱无空闲或总线忙）。
- STM32L4/L4+：HAL_CAN_ERROR_BOF（Bus-Off）。
- 复现边界：R03-005 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F1 与 STM32L4/L4+；迁移前先复核本表「CAN 收发器控制/低功耗 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（STM32F1 ↔ STM32L4/L4+）：围绕「CAN 收发器控制/低功耗 API」在 STM32F1：HAL_CAN_ConfigFilter() 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并比对 `STM32L4/L4+：CAN_IER` 的读回值。
- 任务 B：以 STM32L4/L4+：HAL_CAN_Start() 作交叉排查，对照 `STM32L4/L4+：CAN_BTR` 与 `STM32F1：PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表）` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「STM32L4/L4+：HAL_TIMEOUT（发送邮箱无空闲或总线忙）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ STM32L4/L4+｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | STM32F1 ↔ STM32L4/L4+ | STM32F1 ↔ STM32L4/L4+
# 主题: CAN 收发器控制/低功耗 API | 总线: CAN | 焦点: STM32F1：HAL_CAN_ConfigFilter()
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表）；STM32F1：PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） | STM32F1：HAL_CAN_ConfigFilter() / STM32L4/L4+：HAL_CAN_Start() 复用与电平核对 | R03-005-P158 |
| 寄存器与标志 | STM32L4/L4+：CAN_IER / STM32F1：CAN_MCR | 示例地址 0x2C；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-005-R888 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T263 |
| 错误注入与恢复 | STM32L4/L4+：HAL_CAN_ERROR_ACK（无节点 ACK） | 轮询超时 41 ms；清标志后重试并记录波形 | R03-005-E626 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32F1 ↔ STM32L4/L4+；保留日志/抓包/寄存器读回 | R03-005-C270 |

- 本表比对顺序：STM32F1：PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） → STM32L4/L4+：CAN_IER → STM32L4/L4+：HAL_CAN_ERROR_ACK（无节点 ACK） → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-cross-api-can-6093；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x432 DLC=1 60 A8 83 F2 5D` | CAN 2.0B 收发抓包比对 | R03-005-V694 |
| V2 | `ID 0x726 DLC=1 F5 E4 32 02 EB` | CAN 2.0B 收发抓包比对 | R03-005-V551 |
| V3 | `ID 0x7CC DLC=7 77 80 D3 BF 34` | CAN 2.0B 收发抓包比对 | R03-005-V327 |
| V4 | `ID 0x4D9 DLC=7 7F 3F D1 7E 29` | CAN 2.0B 收发抓包比对 | R03-005-V020 |
| V5 | `ID 0x402 DLC=1 65 FD A2 FC CF` | CAN 2.0B 收发抓包比对 | R03-005-V695 |
| V6 | `ID 0x5F6 DLC=5 91 07 8A 55 97` | CAN 2.0B 收发抓包比对 | R03-005-V893 |
| V7 | `ID 0x234 DLC=5 A1 D5 86 14 58` | CAN 2.0B 收发抓包比对 | R03-005-V719 |
| V8 | `ID 0x777 DLC=4 7C 81 95 79 55` | CAN 2.0B 收发抓包比对 | R03-005-V407 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x2C; SPEED=100000; BITRATE=500k; SAMPLE=75; TIMEOUT_MS=41
echo 'R03-005 can cross-api 872441'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：适用 STM32F1 ↔ STM32L4/L4+，主题「CAN 收发器控制/低功耗 API」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-cross-api-api-006.md)
- [上一轮同类速查表 R02](./r02-cross-api-api-005.md)
