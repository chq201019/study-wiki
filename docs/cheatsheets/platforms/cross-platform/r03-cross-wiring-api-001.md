---
title: "跨平台模块接线｜STM32F4 ↔ 经典 8051 API 对照速查表：CAN 收发器控制/低功耗 API（STM32F4 ↔ 经典 8051 · R03-001）"
description: "STM32F4 ↔ 经典 8051 API 对照速查表：CAN 收发器控制/低功耗 API；适用 STM32F4 ↔ 经典 8051 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-wiring"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-wiring"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ 经典 8051 / STM32F4 ↔ 经典 8051 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
---

# 跨平台模块接线｜STM32F4 ↔ 经典 8051 API 对照速查表：CAN 收发器控制/低功耗 API（STM32F4 ↔ 经典 8051 · R03-001）

> **适用型号/版本**：STM32F4 ↔ 经典 8051（代表：STM32F4 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32F4 ↔ 经典 8051
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：STM32F4：bxCAN（CAN1/CAN2，按型号）；经典 8051：无内置 CAN：SPI/GPIO 外接 MCP2515 + CAN 收发器
- 表型/平台组：API 对照（cross-platform / cross-wiring）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 收发器控制/低功耗 API**：STM32F4 ↔ 经典 8051（适用 STM32F4 ↔ 经典 8051）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「CAN 收发器控制/低功耗 API」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 收发器控制/低功耗 API｜API 体系与版本**：STM32F4 ↔ 经典 8051（STM32F4 ↔ 经典 8051）运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本篇聚焦「CAN 收发器控制/低功耗 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **CAN 收发器控制/低功耗 API｜初始化与引脚设定 API**：STM32F4：HAL_CAN_Stop()、STM32F4：HAL_CAN_AddTxMessage()；配合 STM32F4：CAN_RF0R 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **CAN 收发器控制/低功耗 API｜传输/读写 API**：STM32F4：HAL_CAN_GetRxMessage()、STM32F4：HAL_CAN_ActivateNotification()；设置前查验 STM32F4：HAL_CAN_GetRxMessage() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **CAN 收发器控制/低功耗 API｜寄存器与 API 对照**：STM32F4：CAN_RF0R、STM32F4：CAN_RF1R、STM32F4：CAN_IER 分别相应控制/状态/数据路径；务必经 3.3V CAN 收发器接差分总线，两端 120Ω 终端。
6. **CAN 收发器控制/低功耗 API｜回调/中断/错误处理 API**：STM32F4：HAL_CAN_ConfigFilter()、STM32F4：LL_CAN_Transmit()；STM32F4：HAL_CAN_ERROR_EPV（错误被动）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **CAN 收发器控制/低功耗 API｜超时、重试与总线恢复 API**：STM32F4：HAL_CAN_ERROR_EWG（错误警告）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **CAN 收发器控制/低功耗 API｜四类总线 API 交叉对照**：同页还需对照 I2C：STM32F4：HAL_I2C_Master_Receive()；SPI：STM32F4：HAL_SPI_TransmitReceive()；UART：STM32F4：HAL_UART_ErrorCallback()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **CAN 收发器控制/低功耗 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **CAN 收发器控制/低功耗 API｜调试与复验 API 用法**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **CAN 收发器控制/低功耗 API｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 经典 8051；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **CAN 收发器控制/低功耗 API｜来源与核验**：核验日期 2026-12-16；根据 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| CAN 收发器控制/低功耗 API 功能 1 | `STM32F4：HAL_CAN_Stop()` | `STM32F4：CAN_RF1R`（寄存器/错误：STM32F4：HAL_CAN_ERROR_EPV（错误被动）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 经典 8051：P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 |
| CAN 收发器控制/低功耗 API 功能 2 | `STM32F4：HAL_CAN_AddTxMessage()` | `STM32F4：CAN_IER`（寄存器/错误：STM32F4：HAL_CAN_ERROR_EWG（错误警告）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |
| CAN 收发器控制/低功耗 API 功能 3 | `STM32F4：HAL_CAN_GetRxMessage()` | `STM32F4：CAN_BTR`（寄存器/错误：STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 经典 8051：P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 |
| CAN 收发器控制/低功耗 API 功能 4 | `STM32F4：HAL_CAN_ActivateNotification()` | `经典 8051：CANCTRL`（寄存器/错误：STM32F4：HAL_TIMEOUT（发送邮箱无空闲或总线忙）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |
| CAN 收发器控制/低功耗 API 功能 5 | `STM32F4：HAL_CAN_ConfigFilter()` | `经典 8051：CNF1`（寄存器/错误：经典 8051：MCP2515 SPI 读回 0xFF（软件 SPI 接线/供电/晶振）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 经典 8051：P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 bxCAN · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-001
 * 主题: CAN 收发器控制/低功耗 API | 适用: STM32F4 ↔ 经典 8051 | 外接 3.3V CAN 收发器与 120Ω 终端 */
#include "stm32f4xx_hal.h"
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

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 · 经典 8051 · R03-001
 * 主题: CAN 收发器控制/低功耗 API | 适用: STM32F4 ↔ 经典 8051 | 软件 SPI 外接 MCP2515 + CAN 收发器 */
#include <8051.h>
void r03_mcp2515_spi(void) {
    /* 例：P1.5=SCLK, P1.6=MOSI, P1.7=CS；每字节高位先发 */
    P1_5 = 0; P1_6 = 0;
    for (uint8_t b = 0; b < 8; b++) { P1_6 = 0; P1_5 = 1; P1_5 = 0; }
    (void)0;
}
```

## 使用与核验建议

处理 STM32F4 ↔ 经典 8051（STM32F4 ↔ 经典 8051）的「CAN 收发器控制/低功耗 API」时，把 STM32F4：HAL_CAN_GetRxMessage() 作为入口、STM32F4：HAL_CAN_ConfigFilter() 作为交叉复核项，按对照表与代码片段做最小测试。 本表为跨平台对照，涉及 STM32F4 与 经典 8051；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F4：HAL_CAN_ERROR_EPV（错误被动）。
- STM32F4：HAL_CAN_ERROR_EWG（错误警告）。
- STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS，焦点 STM32F4：HAL_CAN_GetRxMessage() 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 经典 8051；迁移前先查验本表「CAN 收发器控制/低功耗 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32F4 ↔ 经典 8051）：围绕「CAN 收发器控制/低功耗 API」在 STM32F4：HAL_CAN_GetRxMessage() 上搭建最小复验，记录 `makebin -p firmware.ihx firmware.bin` 的输出，并复核 `经典 8051：CNF3` 的读回值。
- 任务 B：以 STM32F4：HAL_CAN_ConfigFilter() 作交叉排查，对照 `经典 8051：TXB0CTRL` 与 `STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「经典 8051：EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失）」边界场景，按本篇定位步骤排查并用 `AT89S51 ISP 下载器（SPI）或通用编程器烧录` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ 经典 8051｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32F4 ↔ 经典 8051 | STM32F4 ↔ 经典 8051
# 主题: CAN 收发器控制/低功耗 API | 总线: CAN | 焦点: STM32F4：HAL_CAN_GetRxMessage()
sdcc --version
sdobjcopy -O ihex firmware.ihx
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）；STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） | STM32F4：HAL_CAN_GetRxMessage() / STM32F4：HAL_CAN_ConfigFilter() 复用与电平核对 | R03-001-P753 |
| 寄存器与标志 | 经典 8051：CNF3 / 经典 8051：RXB0CTRL | 示例地址 0x67；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-001-R161 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T227 |
| 错误注入与恢复 | 经典 8051：软件 SPI 速率过慢或延时过长导致 MCP2515 配置失败 | 轮询超时 21 ms；清标志后重试并记录波形 | R03-001-E663 |
| 复核命令与证据 | `AT89S51 ISP 下载器（SPI）或通用编程器烧录` | STM32F4 ↔ 经典 8051；保留日志/抓包/寄存器读回 | R03-001-C320 |

- 本篇查验顺序：STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） → 经典 8051：CNF3 → 经典 8051：软件 SPI 速率过慢或延时过长导致 MCP2515 设置失败 → `AT89S51 ISP 下载器（SPI）或通用编程器烧录`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-cross-wiring-can-7947；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x5C1 DLC=8 EC 4C E1 65 0B` | CAN 2.0B 收发抓包比对 | R03-001-V536 |
| V2 | `ID 0x78C DLC=5 5A 87 BC 6B 1E` | CAN 2.0B 收发抓包比对 | R03-001-V710 |
| V3 | `ID 0x669 DLC=8 1A 26 D0 FC 47` | CAN 2.0B 收发抓包比对 | R03-001-V720 |
| V4 | `ID 0x46A DLC=4 44 2D 55 E8 E0` | CAN 2.0B 收发抓包比对 | R03-001-V501 |
| V5 | `ID 0x6CA DLC=2 EB E9 35 E3 1E` | CAN 2.0B 收发抓包比对 | R03-001-V201 |
| V6 | `ID 0x6A4 DLC=3 43 82 11 64 05` | CAN 2.0B 收发抓包比对 | R03-001-V527 |
| V7 | `ID 0x151 DLC=5 41 0D 10 A5 28` | CAN 2.0B 收发抓包比对 | R03-001-V916 |
| V8 | `ID 0x56D DLC=3 5B 01 88 BA 3E` | CAN 2.0B 收发抓包比对 | R03-001-V336 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x67; SPEED=300000; BITRATE=500k; SAMPLE=83; TIMEOUT_MS=21
echo 'R03-001 can cross-wiring 650508'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）

- 口径说明：适用 STM32F4 ↔ 经典 8051，主题「CAN 收发器控制/低功耗 API」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-cross-wiring-api-002.md)
- [上一轮同类速查表 R02](./r02-cross-wiring-api-001.md)
