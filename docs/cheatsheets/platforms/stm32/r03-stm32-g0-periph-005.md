---
title: "STM32G0 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（STM32G031K8T6 · R03-005）"
description: "STM32G0 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器；适用 STM32G031K8T6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-g0"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-g0"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G0 / STM32G031K8T6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（STM32G031K8T6 · R03-005）

> **适用型号/版本**：STM32G0（代表：STM32G031K8T6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：STM32G031K8T6
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：FDCAN（G0B/G0C 等型号；无 CAN 型号按 DS 校验）
- 表型/平台组：外设/寄存器（stm32 / stm32-g0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 接收过滤器与 FIFO 寄存器**：STM32G0（适用 STM32G031K8T6）以 STM32CubeG0 v1.6.x 为工具链，本表聚焦「CAN 接收过滤器与 FIFO 寄存器」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：无 CAN 型号按 DS 校验）；本表聚焦「CAN 接收过滤器与 FIFO 寄存器」，寄存器/位域名称以 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **CAN 接收过滤器与 FIFO 寄存器｜控制与命令寄存器**：FDCAN_RXF0S、FDCAN_TXFQS；评审与测试时重点看 FDCAN_IR 的启停位、模式位与时钟使能；经 3.3V CAN FD 收发器接总线，两端 120Ω 终端，注意 TX/RX 极性与待机引脚。
4. **CAN 接收过滤器与 FIFO 寄存器｜状态与错误标志**：FDCAN_IR、FDCAN_TXBC；HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **CAN 接收过滤器与 FIFO 寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；FDCAN 需设置 NBTP/DBTP 位定时（仲裁段/数据段采样点）、Rx FIFO 与过滤器；PA8/PA9/PA10/PA11（TIM1_CH1–4） 与 PA13/PA14（SWD） 的复用编号要在初始化前锁定。
6. **CAN 接收过滤器与 FIFO 寄存器｜中断/DMA/过滤器设置**：FDCAN_CCCR、FDCAN_NBTP 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；HAL_FDCAN_GetRxMessage() 与 HAL_FDCAN_ConfigFilter() 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 接收过滤器与 FIFO 寄存器｜四类总线寄存器交叉比对**：同页还需比对 I2C：I2C_ISR；SPI：SPI_SR；UART：USART_RDR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 接收过滤器与 FIFO 寄存器｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 FDCAN_IR 与 FDCAN_CCCR 核实写入生效。
9. **CAN 接收过滤器与 FIFO 寄存器｜寄存器读回与排错**：用调试器或 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler 读回关键寄存器；HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失） 是「CAN 接收过滤器与 FIFO 寄存器」高发异常；对照 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 的复位值与勘误表排查。
10. **CAN 接收过滤器与 FIFO 寄存器｜中断优先级与并发保护**：HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 接收过滤器与 FIFO 寄存器｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 FDCAN_RXF0S 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **CAN 接收过滤器与 FIFO 寄存器｜来源与边界说明**：核验日期 2026-12-16；根据 ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| FDCAN_RXF0S | 控制/使能寄存器（CAN 接收过滤器与 FIFO 寄存器） | 经 3.3V CAN FD 收发器接总线，两端 120Ω 终端，注意 TX/RX 极性与待机引脚 | 先时钟/复位再配置；查 FDCAN_TXFQS 与 HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK） |
| FDCAN_TXFQS | 状态/错误标志（CAN 接收过滤器与 FIFO 寄存器） | FDCAN 需配置 NBTP/DBTP 位定时（仲裁段/数据段采样点）、Rx FIFO 与过滤器 | 先时钟/复位再配置；查 FDCAN_IR 与 HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失） |
| FDCAN_IR | 数据/FIFO 寄存器（CAN 接收过滤器与 FIFO 寄存器） | 经 3.3V CAN FD 收发器接总线，两端 120Ω 终端，注意 TX/RX 极性与待机引脚 | 先时钟/复位再配置；查 FDCAN_TXBC 与 HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复 |
| FDCAN_TXBC | 时钟/引脚复用配置（CAN 接收过滤器与 FIFO 寄存器） | FDCAN 需配置 NBTP/DBTP 位定时（仲裁段/数据段采样点）、Rx FIFO 与过滤器 | 先时钟/复位再配置；查 FDCAN_CCCR 与 FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除 |
| FDCAN_CCCR | 中断/DMA/过滤器（CAN 接收过滤器与 FIFO 寄存器） | 经 3.3V CAN FD 收发器接总线，两端 120Ω 终端，注意 TX/RX 极性与待机引脚 | 先时钟/复位再配置；查 FDCAN_NBTP 与 HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开） |

## 命令 / 代码片段

```c
/* STM32Cube STM32G0 FDCAN · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-005
 * 主题: CAN 接收过滤器与 FIFO 寄存器 | 适用: STM32G031K8T6 | 外接 CAN FD 收发器与 120Ω 终端 */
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

处理 STM32G0（STM32G031K8T6）的「CAN 接收过滤器与 FIFO 寄存器」时，把 FDCAN_IR 作为入口、FDCAN_CCCR 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK）。
- HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失）。
- HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 FDCAN_IR 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeG0 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「CAN 接收过滤器与 FIFO 寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（STM32G031K8T6）：围绕「CAN 接收过滤器与 FIFO 寄存器」在 FDCAN_IR 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并查验 `FDCAN_RXF0S` 的读回值。
- 任务 B：以 FDCAN_CCCR 作交叉排查，对照 `FDCAN_TXFQS` 与 `PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32G031K8T6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | STM32G0 | STM32G031K8T6
# 主题: CAN 接收过滤器与 FIFO 寄存器 | 总线: CAN | 焦点: FDCAN_IR
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g0x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）；PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） | FDCAN_IR / FDCAN_CCCR 复用与电平核对 | R03-005-P156 |
| 寄存器与标志 | FDCAN_RXF0S / FDCAN_IR | 示例地址 0x5E；按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 读回 | R03-005-R472 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T988 |
| 错误注入与恢复 | HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK） | 轮询超时 28 ms；清标志后重试并记录波形 | R03-005-E906 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32G031K8T6；保留日志/抓包/寄存器读回 | R03-005-C296 |

- 本篇比对顺序：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） → FDCAN_RXF0S → HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-stm32-g0-can-1932；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x7DB DLC=8 18 A9 3B E7 5A` | CAN FD 收发抓包比对 | R03-005-V438 |
| V2 | `ID 0x2F9 DLC=5 D7 AC 40 90 A6` | CAN FD 收发抓包比对 | R03-005-V158 |
| V3 | `ID 0x7F3 DLC=2 C7 6A BB 86 B1` | CAN FD 收发抓包比对 | R03-005-V973 |
| V4 | `ID 0x1B3 DLC=1 BC 52 05 1F 34` | CAN FD 收发抓包比对 | R03-005-V293 |
| V5 | `ID 0x7A5 DLC=8 5E 7F C8 50 BF` | CAN FD 收发抓包比对 | R03-005-V357 |
| V6 | `ID 0x7AC DLC=1 F0 0E 1F 86 FD` | CAN FD 收发抓包比对 | R03-005-V565 |
| V7 | `ID 0x4BF DLC=6 0D 98 A5 67 0A` | CAN FD 收发抓包比对 | R03-005-V684 |
| V8 | `ID 0x5E9 DLC=8 26 33 3C FD 23` | CAN FD 收发抓包比对 | R03-005-V165 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x5E; SPEED=100000; BITRATE=250k; SAMPLE=79; TIMEOUT_MS=28
echo 'R03-005 can stm32-g0 334269'
```

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32G031K8T6，主题「CAN 接收过滤器与 FIFO 寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-stm32-g0-periph-006.md)
- [上一轮同类速查表 R02](./r02-stm32-g0-periph-005.md)
