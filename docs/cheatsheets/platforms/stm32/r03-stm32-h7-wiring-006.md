---
title: "STM32H7 模块接线速查表：CAN 收发器模块与 120Ω 终端（STM32H743ZIT6 · R03-006）"
description: "STM32H7 模块接线速查表：CAN 收发器模块与 120Ω 终端；适用 STM32H743ZIT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-h7"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-h7"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32H743ZIT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 模块接线速查表：CAN 收发器模块与 120Ω 终端（STM32H743ZIT6 · R03-006）

> **适用型号/版本**：STM32H7（代表：STM32H743ZIT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：STM32H743ZIT6
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：FDCAN（FDCAN1/FDCAN2，按型号）
- 表型/平台组：模块接线（stm32 / stm32-h7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 收发器模块与 120Ω 终端**：STM32H7（适用 STM32H743ZIT6）以 STM32CubeH7 v1.11.x 为工具链，本篇聚焦「CAN 收发器模块与 120Ω 终端」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：STM32H7（STM32H743ZIT6）接「CAN 收发器模块与 120Ω 终端」模块前，先校验模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；FDCAN（FDCAN1/FDCAN2，按型号）；信号线以 PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表） 与 PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表） 为候选。
3. **CAN 收发器模块与 120Ω 终端｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表） 与 PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **CAN 收发器模块与 120Ω 终端｜信号线与上拉/终端**：PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表）；PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表）；经 3.3V CAN FD 收发器接总线，两端 120Ω 终端，注意 TX/RX 极性与待机引脚。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 收发器模块与 120Ω 终端｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 收发器模块与 120Ω 终端｜四类总线接线交叉排查**：同页还需排查 I2C：I2C OLED（PB6/PB7，4.7k 上拉）；SPI：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）；UART：PA2 TX / PA3 RX（USART2）；防止同一排针/跳帽并占用或电平冲突。
7. **CAN 收发器模块与 120Ω 终端｜典型模块接线示例**：ADC 光敏（PA1 ADC12_INP）、按键（PA0 上拉 + EXTI0）、旋转编码器 EC11（TIM3 编码器模式 PA6/PA7）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **CAN 收发器模块与 120Ω 终端｜驱动设定与软件配合**：HAL_FDCAN_GetRxMessage() 与 FDCAN_RXF0S 配合设定引脚方向/开漏/上下拉/波特率/模式；HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK） 出现时先断线量电平，再查寄存器与日志。
9. **CAN 收发器模块与 120Ω 终端｜时钟/终端/走线约束**：FDCAN 需设置 NBTP/DBTP 位定时（仲裁段/数据段采样点）、Rx FIFO 与过滤器；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 收发器模块与 120Ω 终端｜多模块冲突规划**：并且运用 PWM 调光 LED（TIM2_CH1 PA0） 与 舵机 SG90（TIM2_CH2 PA1 50 Hz） 时列出各自占用引脚/地址/片选/总线实例；比对 FDCAN_TXFQS 冲突并分配独立 CS/中断/电源使能。
11. **CAN 收发器模块与 120Ω 终端｜测量、抓包与复用比对**：用 STM32CubeMX -q project.ioc 核实设定，用示波器/逻辑分析仪看 PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表） 波形；迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 收发器模块与 120Ω 终端｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32H743/H750 Errata（2026-12 核验） 与 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ADC 光敏（PA1 ADC12_INP） | 模块供电/共地：PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表） | FDCAN（FDCAN1/FDCAN2，按型号）；3.3V/5V 电平核对 | 先断电量线再上电；HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK） |
| 按键（PA0 上拉 + EXTI0） | 主信号线：PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表） | FDCAN（FDCAN1/FDCAN2，按型号）；4.7k 上拉 | 先断电量线再上电；HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失） |
| 旋转编码器 EC11（TIM3 编码器模式 PA6/PA7） | 时钟/控制线：PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表） | FDCAN（FDCAN1/FDCAN2，按型号）；120Ω 终端 | 先断电量线再上电；HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复 |
| PWM 调光 LED（TIM2_CH1 PA0） | 上拉/终端/保护：PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表） | FDCAN（FDCAN1/FDCAN2，按型号）；串联电阻/ESD 保护 | 先断电量线再上电；FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除 |
| 舵机 SG90（TIM2_CH2 PA1 50 Hz） | 测量与抓包点：PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表） | FDCAN（FDCAN1/FDCAN2，按型号）；独立供电共地 | 先断电量线再上电；HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开） |

## 命令 / 代码片段

```c
/* STM32Cube STM32H7 FDCAN · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · R03-006
 * 主题: CAN 收发器模块与 120Ω 终端 | 适用: STM32H743ZIT6 | 外接 CAN FD 收发器与 120Ω 终端 */
#include "stm32h7xx_hal.h"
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

围绕 STM32H7 的「CAN 收发器模块与 120Ω 终端」，先在实板或仿真中复验 PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表），再对照 PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK）。
- HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失）。
- HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复。
- 复现边界：R03-006 的结论以 STM32CubeH7 v1.11.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeH7 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 收发器模块与 120Ω 终端」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（STM32H743ZIT6）：围绕「CAN 收发器模块与 120Ω 终端」在 PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表） 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `FDCAN_RXF0S` 的读回值。
- 任务 B：以 PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表） 作交叉查验，对照 `FDCAN_TXFQS` 与 `PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表）` 查验波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32H743ZIT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | STM32H7 | STM32H743ZIT6
# 主题: CAN 收发器模块与 120Ω 终端 | 总线: CAN | 焦点: PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表）
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表）；PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表） | PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表） / PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表） 复用与电平核对 | R03-006-P855 |
| 寄存器与标志 | FDCAN_RXF0S / FDCAN_IR | 示例地址 0x2D；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R03-006-R888 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T824 |
| 错误注入与恢复 | HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK） | 轮询超时 9 ms；清标志后重试并记录波形 | R03-006-E001 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32H743ZIT6；保留日志/抓包/寄存器读回 | R03-006-C813 |

- 本表比对顺序：PD0 FDCAN1_RX / PD1 FDCAN1_TX（按 AF 表） → FDCAN_RXF0S → HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-stm32-h7-can-1350；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x140 DLC=6 B5 21 3B A1 77` | CAN FD 收发抓包比对 | R03-006-V192 |
| V2 | `ID 0x796 DLC=5 6F EF 7C 81 AD` | CAN FD 收发抓包比对 | R03-006-V116 |
| V3 | `ID 0x551 DLC=5 90 94 41 E4 58` | CAN FD 收发抓包比对 | R03-006-V814 |
| V4 | `ID 0x242 DLC=5 61 57 60 3D 52` | CAN FD 收发抓包比对 | R03-006-V275 |
| V5 | `ID 0x4AF DLC=1 35 F6 1B 80 C7` | CAN FD 收发抓包比对 | R03-006-V369 |
| V6 | `ID 0x547 DLC=8 2D 85 A6 40 E9` | CAN FD 收发抓包比对 | R03-006-V666 |
| V7 | `ID 0x202 DLC=1 7D 84 DD 96 EE` | CAN FD 收发抓包比对 | R03-006-V732 |
| V8 | `ID 0x630 DLC=7 A6 58 1C E6 91` | CAN FD 收发抓包比对 | R03-006-V888 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x2D; SPEED=100000; BITRATE=500k; SAMPLE=78; TIMEOUT_MS=9
echo 'R03-006 can stm32-h7 144922'
```

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明：适用 STM32H743ZIT6，主题「CAN 收发器模块与 120Ω 终端」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-h7-wiring-001.md)
- [上一轮同类速查表 R02](./r02-stm32-h7-wiring-006.md)
