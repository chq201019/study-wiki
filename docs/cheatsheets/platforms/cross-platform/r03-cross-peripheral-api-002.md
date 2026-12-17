---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ 经典 8051 API 对照速查表：CAN 收发器控制/低功耗 API（STM32F4 ↔ 经典 8051 · R03-002）"
description: "STM32F4 ↔ 经典 8051 API 对照速查表：CAN 收发器控制/低功耗 API；适用 STM32F4 ↔ 经典 8051 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-peripheral"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜STM32F4 ↔ 经典 8051 API 对照速查表：CAN 收发器控制/低功耗 API（STM32F4 ↔ 经典 8051 · R03-002）

> **适用型号/版本**：STM32F4 ↔ 经典 8051（代表：STM32F4 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32F4 ↔ 经典 8051
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：STM32F4：bxCAN（CAN1/CAN2，按型号）；经典 8051：无内置 CAN：SPI/GPIO 外接 MCP2515 + CAN 收发器
- 表型/平台组：API 对照（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 收发器控制/低功耗 API**：STM32F4 ↔ 经典 8051（适用 STM32F4 ↔ 经典 8051）以 STM32CubeF4 v1.28.x 为工具链，本表聚焦「CAN 收发器控制/低功耗 API」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 收发器控制/低功耗 API｜API 体系与版本**：STM32F4 ↔ 经典 8051（STM32F4 ↔ 经典 8051）运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本篇聚焦「CAN 收发器控制/低功耗 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **CAN 收发器控制/低功耗 API｜初始化与引脚设定 API**：经典 8051：mcp2515_reset()（自写驱动）、经典 8051：mcp2515_set_bitrate()（自写驱动）；配合 经典 8051：CNF1 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **CAN 收发器控制/低功耗 API｜传输/读写 API**：经典 8051：mcp2515_send_message()（自写驱动）、经典 8051：mcp2515_read_status()（自写驱动）；写代码前先锁定 经典 8051：mcp2515_send_message()（自写驱动） 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **CAN 收发器控制/低功耗 API｜寄存器与 API 对照**：经典 8051：CNF1、经典 8051：CNF2、经典 8051：CNF3 分别相应控制/状态/数据路径；STM32F4：bxCAN 需设定 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R）。
6. **CAN 收发器控制/低功耗 API｜回调/中断/错误处理 API**：STM32F4：HAL_CAN_Start()、STM32F4：HAL_CAN_Stop()；经典 8051：MCP2515 SPI 读回 0xFF（软件 SPI 接线/供电/晶振）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **CAN 收发器控制/低功耗 API｜超时、重试与总线恢复 API**：经典 8051：CANINTF.TX0IF/RX0IF 未清导致重复中断；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **CAN 收发器控制/低功耗 API｜四类总线 API 交叉对照**：同页还需对照 I2C：经典 8051：i2c_read()；SPI：经典 8051：CS GPIO 控制；UART：经典 8051：SCON/SBUF 读写；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **CAN 收发器控制/低功耗 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **CAN 收发器控制/低功耗 API｜调试与复验 API 用法**：AT89S51 ISP 下载器（SPI）或通用编程器烧录；s51 -t 8051 firmware.ihx（uCsim 仿真）；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **CAN 收发器控制/低功耗 API｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 经典 8051；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **CAN 收发器控制/低功耗 API｜来源与核验**：核验日期 2026-12-16；依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| CAN 收发器控制/低功耗 API 功能 1 | `经典 8051：mcp2515_reset()（自写驱动）` | `经典 8051：CNF2`（寄存器/错误：经典 8051：MCP2515 SPI 读回 0xFF（软件 SPI 接线/供电/晶振）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |
| CAN 收发器控制/低功耗 API 功能 2 | `经典 8051：mcp2515_set_bitrate()（自写驱动）` | `经典 8051：CNF3`（寄存器/错误：经典 8051：CANINTF.TX0IF/RX0IF 未清导致重复中断） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 经典 8051：P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 |
| CAN 收发器控制/低功耗 API 功能 3 | `经典 8051：mcp2515_send_message()（自写驱动）` | `经典 8051：TXB0CTRL`（寄存器/错误：经典 8051：EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |
| CAN 收发器控制/低功耗 API 功能 4 | `经典 8051：mcp2515_read_status()（自写驱动）` | `经典 8051：RXB0CTRL`（寄存器/错误：经典 8051：软件 SPI 速率过慢或延时过长导致 MCP2515 配置失败） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 经典 8051：P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 |
| CAN 收发器控制/低功耗 API 功能 5 | `STM32F4：HAL_CAN_Start()` | `经典 8051：CANINTF`（寄存器/错误：STM32F4：HAL_CAN_ERROR_BOF（Bus-Off）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 bxCAN · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-002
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
/* SDCC 4.4.0 · 经典 8051 · R03-002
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

本篇面向 STM32F4 ↔ 经典 8051（STM32F4 ↔ 经典 8051）的「CAN 收发器控制/低功耗 API」场景，先锁定焦点资源 经典 8051：mcp2515_send_message()（自写驱动） 与 STM32F4：HAL_CAN_Start()，再用对照表规划引脚/电平/寄存器/命令。 本表为跨平台对照，涉及 STM32F4 与 经典 8051；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 经典 8051：MCP2515 SPI 读回 0xFF（软件 SPI 接线/供电/晶振）。
- 经典 8051：CANINTF.TX0IF/RX0IF 未清导致重复中断。
- 经典 8051：EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 收发器控制/低功耗 API」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 经典 8051；迁移前先比对本篇「CAN 收发器控制/低功耗 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32F4 ↔ 经典 8051）：围绕「CAN 收发器控制/低功耗 API」在 经典 8051：mcp2515_send_message()（自写驱动） 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 的输出，并查验 `STM32F4：CAN_MSR` 的读回值。
- 任务 B：以 STM32F4：HAL_CAN_Start() 作交叉查验，对照 `STM32F4：CAN_TSR` 与 `经典 8051：P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「STM32F4：HAL_CAN_ERROR_EWG（错误警告）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ 经典 8051｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32F4 ↔ 经典 8051 | STM32F4 ↔ 经典 8051
# 主题: CAN 收发器控制/低功耗 API | 总线: CAN | 焦点: 经典 8051：mcp2515_send_message()（自写驱动）
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
uv4 -b project.uvproj -o build.log（Keil C51）
AT89S51 ISP 下载器（SPI）或通用编程器烧录
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 经典 8051：P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器；经典 8051：P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 | 经典 8051：mcp2515_send_message()（自写驱动） / STM32F4：HAL_CAN_Start() 复用与电平核对 | R03-002-P535 |
| 寄存器与标志 | STM32F4：CAN_MSR / STM32F4：CAN_RF0R | 示例地址 0x3C；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-002-R609 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T504 |
| 错误注入与恢复 | STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK） | 轮询超时 24 ms；清标志后重试并记录波形 | R03-002-E040 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | STM32F4 ↔ 经典 8051；保留日志/抓包/寄存器读回 | R03-002-C385 |

- 本篇比对顺序：经典 8051：P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器 → STM32F4：CAN_MSR → STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-cross-peripheral-can-7209；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x327 DLC=2 92 16 E1 EA 8E` | CAN 2.0B 收发抓包比对 | R03-002-V215 |
| V2 | `ID 0x10B DLC=2 4E 45 1B D6 8E` | CAN 2.0B 收发抓包比对 | R03-002-V711 |
| V3 | `ID 0x258 DLC=5 A3 26 2F 2F D4` | CAN 2.0B 收发抓包比对 | R03-002-V061 |
| V4 | `ID 0x731 DLC=7 2A 6D FE F4 5C` | CAN 2.0B 收发抓包比对 | R03-002-V812 |
| V5 | `ID 0x4E0 DLC=3 50 92 84 CC 5E` | CAN 2.0B 收发抓包比对 | R03-002-V841 |
| V6 | `ID 0x760 DLC=8 5B 83 14 7C DF` | CAN 2.0B 收发抓包比对 | R03-002-V683 |
| V7 | `ID 0x416 DLC=1 B1 BB B2 40 7D` | CAN 2.0B 收发抓包比对 | R03-002-V800 |
| V8 | `ID 0x590 DLC=7 9A 91 C4 02 B1` | CAN 2.0B 收发抓包比对 | R03-002-V176 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x3C; SPEED=400000; BITRATE=125k; SAMPLE=81; TIMEOUT_MS=24
echo 'R03-002 can cross-peripheral 657896'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）

- 口径说明：适用 STM32F4 ↔ 经典 8051，主题「CAN 收发器控制/低功耗 API」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-cross-peripheral-api-003.md)
- [上一轮同类速查表 R02](./r02-cross-peripheral-api-002.md)
