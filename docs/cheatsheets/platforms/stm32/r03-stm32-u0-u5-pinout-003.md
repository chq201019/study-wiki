---
title: "STM32U0/U5 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（STM32U575ZIT6 · R03-003）"
description: "STM32U0/U5 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚；适用 STM32U575ZIT6 与 STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-u0-u5"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-u0-u5"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / STM32U575ZIT6 / STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）"
sources:
  - "ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation"
  - "ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32U0/U5 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（STM32U575ZIT6 · R03-003）

> **适用型号/版本**：STM32U0/U5（代表：STM32U575ZIT6）｜ **SDK/工具链**：STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32U575ZIT6
- 芯片/内核：Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone）
- 存储与 SDK：U0 16–256 KB Flash/20–64 KB SRAM；U5 256 KB–4 MB Flash/数百 KB SRAM（按型号）；STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）
- 文档版本：ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：FDCAN（U5；U0 按 DS 校验）
- 表型/平台组：引脚映射（stm32 / stm32-u0-u5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 低功耗唤醒与待机控制引脚**：STM32U0/U5（适用 STM32U575ZIT6）以 STM32CubeU0 v1.2.x 为工具链，本表聚焦「CAN 低功耗唤醒与待机控制引脚」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：FDCAN（U5；焦点资源 PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS），备用/交叉资源 PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS）。先按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册 核实封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 低功耗唤醒与待机控制引脚｜信号分组与方向**：PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS）；PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **CAN 低功耗唤醒与待机控制引脚｜电平、上拉与终端**：经 3.3V CAN FD 收发器接总线，两端 120Ω 终端，注意 TX/RX 极性与待机引脚；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 低功耗唤醒与待机控制引脚｜时钟与引脚复用约束**：记录与复现时保留 PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS） 的外设时钟源与复用选择；FDCAN_CCCR 与 FDCAN_NBTP 决定分频/模式；U0 按 DS 查明）。
6. **CAN 低功耗唤醒与待机控制引脚｜启动、调试与下载避让**：PA1/PA2/PA3（TIM2/TIM5/USART2/ADC）、PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 arm-none-eabi-size build/firmware.elf。
7. **CAN 低功耗唤醒与待机控制引脚｜四类总线交叉查验**：同页还需查验 I2C：I2C1–I2C4（U5；SPI：SPI1–SPI3（按型号）；UART：USART1–USART3/UART4/LPUART1（按型号）；以免同一引脚被多总线/多外设占用。
8. **CAN 低功耗唤醒与待机控制引脚｜典型模块引脚选择**：PWM 调光 LED（TIM1_CH1 PA8）、舵机 SG90（TIM1_CH2 PA9 50 Hz） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 低功耗唤醒与待机控制引脚｜中断/DMA 引脚限制**：HAL_FDCAN_Start() 与 FDCAN_DBTP 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 低功耗唤醒与待机控制引脚｜封装/板卡差异**：同系列不同封装或板卡（STM32U575ZIT6 等）排针引出不同；以板级原理图和 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **CAN 低功耗唤醒与待机控制引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 低功耗唤醒与待机控制引脚｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation 与 ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 低功耗唤醒与待机控制引脚） | PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS） | 开漏/推挽；经 3.3V CAN FD 收发器接总线，两端 120Ω 终端，注意 TX/RX 极性与待机引脚 | 按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 对应数据手册 与 STM32U575ZIT6 核对；FDCAN_CCCR |
| 时钟/控制脚（CAN 低功耗唤醒与待机控制引脚） | PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS） | 上拉/下拉；FDCAN 需配置 NBTP/DBTP 位定时（仲裁段/数据段采样点）、Rx FIFO 与过滤器 | 按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 对应数据手册 与 STM32U575ZIT6 核对；FDCAN_NBTP |
| 复用/备用引脚（CAN 低功耗唤醒与待机控制引脚） | PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS） | 串联电阻/电平转换；经 3.3V CAN FD 收发器接总线，两端 120Ω 终端，注意 TX/RX 极性与待机引脚 | 按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 对应数据手册 与 STM32U575ZIT6 核对；FDCAN_DBTP |
| 电平/上拉约束（CAN 低功耗唤醒与待机控制引脚） | PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS） | 启动/调试避让；FDCAN 需配置 NBTP/DBTP 位定时（仲裁段/数据段采样点）、Rx FIFO 与过滤器 | 按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 对应数据手册 与 STM32U575ZIT6 核对；FDCAN_RXF0S |
| 调试与测试点（CAN 低功耗唤醒与待机控制引脚） | PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS） | 总线终端/共地；经 3.3V CAN FD 收发器接总线，两端 120Ω 终端，注意 TX/RX 极性与待机引脚 | 按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 对应数据手册 与 STM32U575ZIT6 核对；FDCAN_TXFQS |

## 命令 / 代码片段

```c
/* STM32Cube STM32U0/U5 FDCAN · STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） · R03-003
 * 主题: CAN 低功耗唤醒与待机控制引脚 | 适用: STM32U575ZIT6 | 外接 CAN FD 收发器与 120Ω 终端 */
#include "stm32u5xx_hal.h"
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

阅读本页后可直接按 STM32U575ZIT6 的「CAN 低功耗唤醒与待机控制引脚」排查清单复核 PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS） 与 PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS），以免把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复。
- FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除。
- HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开）。
- 设定边界：PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS） 与 PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册 对照复位值与保留位。
- 版本边界：STM32CubeU0 v1.2.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「CAN 低功耗唤醒与待机控制引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32U575ZIT6）：围绕「CAN 低功耗唤醒与待机控制引脚」在 PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS） 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并查验 `FDCAN_CCCR` 的读回值。
- 任务 B：以 PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS） 作交叉排查，对照 `FDCAN_NBTP` 与 `PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32U575ZIT6｜SDK STM32CubeU0 v1.2.x｜文档 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32U0/U5 | STM32U575ZIT6
# 主题: CAN 低功耗唤醒与待机控制引脚 | 总线: CAN | 焦点: PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32u5x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS）；PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS） | PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS） / PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS） 复用与电平核对 | R03-003-P178 |
| 寄存器与标志 | FDCAN_CCCR / FDCAN_DBTP | 示例地址 0x5D；按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 对应数据手册 读回 | R03-003-R103 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T541 |
| 错误注入与恢复 | HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复 | 轮询超时 10 ms；清标志后重试并记录波形 | R03-003-E592 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32U575ZIT6；保留日志/抓包/寄存器读回 | R03-003-C166 |

- 本篇比对顺序：PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS） → FDCAN_CCCR → HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复 → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-stm32-u0-u5-can-3052；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x384 DLC=6 77 FB EA 85 C1` | CAN FD 收发抓包比对 | R03-003-V643 |
| V2 | `ID 0x2ED DLC=2 82 9D 03 91 39` | CAN FD 收发抓包比对 | R03-003-V113 |
| V3 | `ID 0x413 DLC=8 FD B7 AE FD 67` | CAN FD 收发抓包比对 | R03-003-V012 |
| V4 | `ID 0x70C DLC=5 DC 5B AE 23 91` | CAN FD 收发抓包比对 | R03-003-V867 |
| V5 | `ID 0x60C DLC=4 15 5A E8 A9 55` | CAN FD 收发抓包比对 | R03-003-V239 |
| V6 | `ID 0x6ED DLC=4 83 02 98 80 CC` | CAN FD 收发抓包比对 | R03-003-V621 |
| V7 | `ID 0x2B8 DLC=2 B9 6C 17 9C BF` | CAN FD 收发抓包比对 | R03-003-V075 |
| V8 | `ID 0x348 DLC=5 81 0D 74 F5 04` | CAN FD 收发抓包比对 | R03-003-V436 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x5D; SPEED=100000; BITRATE=125k; SAMPLE=75; TIMEOUT_MS=10
echo 'R03-003 can stm32-u0-u5 781003'
```

## 来源与口径

- ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）
- ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation
- ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：适用 STM32U575ZIT6，主题「CAN 低功耗唤醒与待机控制引脚」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-stm32-u0-u5-pinout-004.md)
- [上一轮同类速查表 R02](./r02-stm32-u0-u5-pinout-003.md)
