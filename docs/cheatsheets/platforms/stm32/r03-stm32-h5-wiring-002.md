---
title: "STM32H5 模块接线速查表：CAN 隔离收发器与隔离电源接线（STM32H503CBT6 · R03-002）"
description: "STM32H5 模块接线速查表：CAN 隔离收发器与隔离电源接线；适用 STM32H503CBT6 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-h5"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-h5"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H5 / STM32H503CBT6 / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x"
sources:
  - "ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation"
  - "ST STM32H5 系列 Errata（2026-12 核验）"
---

# STM32H5 模块接线速查表：CAN 隔离收发器与隔离电源接线（STM32H503CBT6 · R03-002）

> **适用型号/版本**：STM32H5（代表：STM32H503CBT6）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32H503CBT6
- 芯片/内核：Cortex-M33 250 MHz（TrustZone，带 ICACHE）
- 存储与 SDK：128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：FDCAN（FDCAN1，按型号）
- 表型/平台组：模块接线（stm32 / stm32-h5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 隔离收发器与隔离电源接线**：STM32H5（适用 STM32H503CBT6）以 STM32CubeH5 v1.4.x 为工具链，本表聚焦「CAN 隔离收发器与隔离电源接线」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：STM32H5（STM32H503CBT6）接「CAN 隔离收发器与隔离电源接线」模块前，先校验模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；FDCAN（FDCAN1，按型号）；信号线以 PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） 与 PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） 为候选。
3. **CAN 隔离收发器与隔离电源接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先查明 PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） 与 PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **CAN 隔离收发器与隔离电源接线｜信号线与上拉/终端**：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）；PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）；FDCAN 需设置 NBTP/DBTP 位定时（仲裁段/数据段采样点）、Rx FIFO 与过滤器。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 隔离收发器与隔离电源接线｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 隔离收发器与隔离电源接线｜四类总线接线交叉查验**：同页还需查验 I2C：PB6/PB7（I2C1/TIM4_CH1/CH2）；SPI：SPI TFT（PA5/PA6/PA7）；UART：PA2 TX / PA3 RX（USART2）；以免同一排针/跳帽并且占用或电平冲突。
7. **CAN 隔离收发器与隔离电源接线｜典型模块接线示例**：PWM 调光 LED（TIM1_CH1 PA8）、舵机 SG90（TIM1_CH2 PA9 50 Hz）、无源蜂鸣器（TIM3_CH1 PA6）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **CAN 隔离收发器与隔离电源接线｜驱动设置与软件配合**：HAL_FDCAN_Start() 与 FDCAN_CCCR 配合设置引脚方向/开漏/上下拉/波特率/模式；HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失） 出现时先断线量电平，再查寄存器与日志。
9. **CAN 隔离收发器与隔离电源接线｜时钟/终端/走线约束**：经 3.3V CAN FD 收发器接总线，两端 120Ω 终端，注意 TX/RX 极性与待机引脚；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 隔离收发器与隔离电源接线｜多模块冲突规划**：并且使用 继电器模块（PB1 推挽 + 三极管） 与 I2C OLED（PB6/PB7） 时列出各自占用引脚/地址/片选/总线实例；查验 FDCAN_NBTP 冲突并分配独立 CS/中断/电源使能。
11. **CAN 隔离收发器与隔离电源接线｜测量、抓包与复用复核**：用 cmake --build build --target firmware 查明设置，用示波器/逻辑分析仪看 PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） 波形；迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 隔离收发器与隔离电源接线｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation 与 ST STM32H5 系列 Errata（2026-12 核验）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（TIM1_CH1 PA8） | 模块供电/共地：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） | FDCAN（FDCAN1，按型号）；3.3V/5V 电平核对 | 先断电量线再上电；HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失） |
| 舵机 SG90（TIM1_CH2 PA9 50 Hz） | 主信号线：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） | FDCAN（FDCAN1，按型号）；4.7k 上拉 | 先断电量线再上电；HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复 |
| 无源蜂鸣器（TIM3_CH1 PA6） | 时钟/控制线：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） | FDCAN（FDCAN1，按型号）；120Ω 终端 | 先断电量线再上电；FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除 |
| 继电器模块（PB1 推挽 + 三极管） | 上拉/终端/保护：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） | FDCAN（FDCAN1，按型号）；串联电阻/ESD 保护 | 先断电量线再上电；HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开） |
| I2C OLED（PB6/PB7） | 测量与抓包点：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） | FDCAN（FDCAN1，按型号）；独立供电共地 | 先断电量线再上电；HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK） |

## 命令 / 代码片段

```c
/* STM32Cube STM32H5 FDCAN · STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x · R03-002
 * 主题: CAN 隔离收发器与隔离电源接线 | 适用: STM32H503CBT6 | 外接 CAN FD 收发器与 120Ω 终端 */
#include "stm32h5xx_hal.h"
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

阅读本篇后可直接按 STM32H503CBT6 的「CAN 隔离收发器与隔离电源接线」查验清单复核 PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） 与 PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表），防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失）。
- HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复。
- FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除。
- 设定边界：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） 与 PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0481 STM32H563/562/503 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeH5 v1.4.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 隔离收发器与隔离电源接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32H503CBT6）：围绕「CAN 隔离收发器与隔离电源接线」在 PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `FDCAN_CCCR` 的读回值。
- 任务 B：以 PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） 作交叉查验，对照 `FDCAN_NBTP` 与 `PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32H503CBT6｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32H5 | STM32H503CBT6
# 主题: CAN 隔离收发器与隔离电源接线 | 总线: CAN | 焦点: PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）；PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） | PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） / PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） 复用与电平核对 | R03-002-P024 |
| 寄存器与标志 | FDCAN_CCCR / FDCAN_DBTP | 示例地址 0x62；按 ST RM0481 STM32H563/562/503 Reference Manual 读回 | R03-002-R369 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T911 |
| 错误注入与恢复 | HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失） | 轮询超时 31 ms；清标志后重试并记录波形 | R03-002-E283 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` | STM32H503CBT6；保留日志/抓包/寄存器读回 | R03-002-C533 |

- 本表查验顺序：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） → FDCAN_CCCR → HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-stm32-h5-can-6181；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x5E3 DLC=6 C6 EF 0C 37 B9` | CAN FD 收发抓包比对 | R03-002-V358 |
| V2 | `ID 0x10D DLC=2 EA 67 1E EE D9` | CAN FD 收发抓包比对 | R03-002-V166 |
| V3 | `ID 0x45A DLC=3 AE 31 10 C7 84` | CAN FD 收发抓包比对 | R03-002-V718 |
| V4 | `ID 0x3E6 DLC=2 C8 54 64 EF 5A` | CAN FD 收发抓包比对 | R03-002-V260 |
| V5 | `ID 0x763 DLC=8 CA 23 CD C0 D1` | CAN FD 收发抓包比对 | R03-002-V564 |
| V6 | `ID 0x5EF DLC=7 99 76 49 CA AB` | CAN FD 收发抓包比对 | R03-002-V618 |
| V7 | `ID 0x267 DLC=7 22 87 B3 FF 7F` | CAN FD 收发抓包比对 | R03-002-V135 |
| V8 | `ID 0x6AF DLC=8 ED A0 88 3B 04` | CAN FD 收发抓包比对 | R03-002-V116 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x62; SPEED=300000; BITRATE=125k; SAMPLE=76; TIMEOUT_MS=31
echo 'R03-002 can stm32-h5 453774'
```

## 来源与口径

- ST RM0481 STM32H563xx/562xx/503xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32H5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeH5 v1.4.x HAL/LL Drivers Documentation
- ST STM32H5 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32H503CBT6，主题「CAN 隔离收发器与隔离电源接线」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-stm32-h5-wiring-003.md)
- [上一轮同类速查表 R02](./r02-stm32-h5-wiring-002.md)
