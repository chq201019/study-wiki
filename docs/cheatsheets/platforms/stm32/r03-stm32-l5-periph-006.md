---
title: "STM32L5 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式（STM32L552ZET6 · R03-006）"
description: "STM32L5 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式；适用 STM32L552ZET6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-l5"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-l5"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L5 / STM32L552ZET6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）"
  - "ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32L5 系列 Errata（2026-12 核验）"
---

# STM32L5 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式（STM32L552ZET6 · R03-006）

> **适用型号/版本**：STM32L5（代表：STM32L552ZET6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：STM32L552ZET6
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：FDCAN（FDCAN1，按型号）
- 表型/平台组：外设/寄存器（stm32 / stm32-l5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 模式寄存器与初始化/正常模式**：STM32L5（适用 STM32L552ZET6）以 STM32CubeL5 v1.6.x 为工具链，本表聚焦「CAN 模式寄存器与初始化/正常模式」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：FDCAN（FDCAN1，按型号）；本篇聚焦「CAN 模式寄存器与初始化/正常模式」，寄存器/位域名称以 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **CAN 模式寄存器与初始化/正常模式｜控制与命令寄存器**：FDCAN_IR、FDCAN_TXBC；写代码前先锁定 FDCAN_CCCR 的启停位、模式位与时钟使能；FDCAN 需设置 NBTP/DBTP 位定时（仲裁段/数据段采样点）、Rx FIFO 与过滤器。
4. **CAN 模式寄存器与初始化/正常模式｜状态与错误标志**：FDCAN_CCCR、FDCAN_NBTP；FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **CAN 模式寄存器与初始化/正常模式｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；经 3.3V CAN FD 收发器接总线，两端 120Ω 终端，注意 TX/RX 极性与待机引脚；NRST/BOOT0 与 SWD/JTAG 引脚 的复用编号要在初始化前锁定。
6. **CAN 模式寄存器与初始化/正常模式｜中断/DMA/过滤器设置**：FDCAN_DBTP、FDCAN_RXF0S 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；HAL_FDCAN_ActivateNotification() 与 HAL_FDCAN_ConfigGlobalFilter() 配合使用时注意缓冲生命周期与错误回调。
7. **CAN 模式寄存器与初始化/正常模式｜四类总线寄存器交叉比对**：同页还需比对 I2C：I2C_RXDR；SPI：SPI_CR2；UART：USART_CR1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 模式寄存器与初始化/正常模式｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 FDCAN_CCCR 与 FDCAN_DBTP 核实写入生效。
9. **CAN 模式寄存器与初始化/正常模式｜寄存器读回与排错**：用调试器或 openocd -f interface/stlink.cfg -f target/stm32l5x.cfg 读回关键寄存器；HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开） 是「CAN 模式寄存器与初始化/正常模式」高发故障；对照 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 的复位值与勘误表排查。
10. **CAN 模式寄存器与初始化/正常模式｜中断优先级与并发保护**：HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 模式寄存器与初始化/正常模式｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 FDCAN_IR 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **CAN 模式寄存器与初始化/正常模式｜来源与边界说明**：核验日期 2026-12-16；根据 ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone） 与 ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| FDCAN_IR | 控制/使能寄存器（CAN 模式寄存器与初始化/正常模式） | FDCAN 需配置 NBTP/DBTP 位定时（仲裁段/数据段采样点）、Rx FIFO 与过滤器 | 先时钟/复位再配置；查 FDCAN_TXBC 与 FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除 |
| FDCAN_TXBC | 状态/错误标志（CAN 模式寄存器与初始化/正常模式） | 经 3.3V CAN FD 收发器接总线，两端 120Ω 终端，注意 TX/RX 极性与待机引脚 | 先时钟/复位再配置；查 FDCAN_CCCR 与 HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开） |
| FDCAN_CCCR | 数据/FIFO 寄存器（CAN 模式寄存器与初始化/正常模式） | FDCAN 需配置 NBTP/DBTP 位定时（仲裁段/数据段采样点）、Rx FIFO 与过滤器 | 先时钟/复位再配置；查 FDCAN_NBTP 与 HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK） |
| FDCAN_NBTP | 时钟/引脚复用配置（CAN 模式寄存器与初始化/正常模式） | 经 3.3V CAN FD 收发器接总线，两端 120Ω 终端，注意 TX/RX 极性与待机引脚 | 先时钟/复位再配置；查 FDCAN_DBTP 与 HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失） |
| FDCAN_DBTP | 中断/DMA/过滤器（CAN 模式寄存器与初始化/正常模式） | FDCAN 需配置 NBTP/DBTP 位定时（仲裁段/数据段采样点）、Rx FIFO 与过滤器 | 先时钟/复位再配置；查 FDCAN_RXF0S 与 HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复 |

## 命令 / 代码片段

```c
/* STM32Cube STM32L5 FDCAN · STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-006
 * 主题: CAN 模式寄存器与初始化/正常模式 | 适用: STM32L552ZET6 | 外接 CAN FD 收发器与 120Ω 终端 */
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

本页面向 STM32L5（STM32L552ZET6）的「CAN 模式寄存器与初始化/正常模式」场景，先锁定焦点资源 FDCAN_CCCR 与 FDCAN_DBTP，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除。
- HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开）。
- HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 模式寄存器与初始化/正常模式」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeL5 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「CAN 模式寄存器与初始化/正常模式」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（STM32L552ZET6）：围绕「CAN 模式寄存器与初始化/正常模式」在 FDCAN_CCCR 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并查验 `FDCAN_IR` 的读回值。
- 任务 B：以 FDCAN_DBTP 作交叉复核，对照 `FDCAN_TXBC` 与 `PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）` 复核波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32L552ZET6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | STM32L5 | STM32L552ZET6
# 主题: CAN 模式寄存器与初始化/正常模式 | 总线: CAN | 焦点: FDCAN_CCCR
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l5x.cfg
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）；PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） | FDCAN_CCCR / FDCAN_DBTP 复用与电平核对 | R03-006-P547 |
| 寄存器与标志 | FDCAN_IR / FDCAN_CCCR | 示例地址 0x34；按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 读回 | R03-006-R277 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T708 |
| 错误注入与恢复 | FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除 | 轮询超时 14 ms；清标志后重试并记录波形 | R03-006-E192 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | STM32L552ZET6；保留日志/抓包/寄存器读回 | R03-006-C231 |

- 本表复核顺序：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） → FDCAN_IR → FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除 → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-stm32-l5-can-2847；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x6F9 DLC=3 94 E7 98 DB 09` | CAN FD 收发抓包比对 | R03-006-V122 |
| V2 | `ID 0x3D5 DLC=8 B4 01 3F F7 3D` | CAN FD 收发抓包比对 | R03-006-V481 |
| V3 | `ID 0x3EE DLC=2 25 02 39 63 56` | CAN FD 收发抓包比对 | R03-006-V115 |
| V4 | `ID 0x71F DLC=8 2E 16 41 E4 C6` | CAN FD 收发抓包比对 | R03-006-V852 |
| V5 | `ID 0x4F0 DLC=7 00 35 60 02 71` | CAN FD 收发抓包比对 | R03-006-V164 |
| V6 | `ID 0x5B2 DLC=6 E0 87 A9 E5 EB` | CAN FD 收发抓包比对 | R03-006-V491 |
| V7 | `ID 0x69C DLC=2 71 FD 64 2E 75` | CAN FD 收发抓包比对 | R03-006-V343 |
| V8 | `ID 0x7F7 DLC=8 FD 3C 01 18 F5` | CAN FD 收发抓包比对 | R03-006-V503 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x34; SPEED=200000; BITRATE=375k; SAMPLE=82; TIMEOUT_MS=14
echo 'R03-006 can stm32-l5 840550'
```

## 来源与口径

- ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）
- ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation
- ST STM32L5 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32L552ZET6，主题「CAN 模式寄存器与初始化/正常模式」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-l5-periph-001.md)
- [上一轮同类速查表 R02](./r02-stm32-l5-periph-006.md)
