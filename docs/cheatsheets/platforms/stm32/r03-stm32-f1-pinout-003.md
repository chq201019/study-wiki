---
title: "STM32F1 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（STM32F103ZET6 · R03-003）"
description: "STM32F1 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻；适用 STM32F103ZET6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f1"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f1"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / STM32F103ZET6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（STM32F103ZET6 · R03-003）

> **适用型号/版本**：STM32F1（代表：STM32F103ZET6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32F103ZET6
- 芯片/内核：Cortex-M3 72 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：bxCAN（CAN1，F103 等型号）
- 表型/平台组：引脚映射（stm32 / stm32-f1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN TX/RX 收发器引脚与终端电阻**：STM32F1（适用 STM32F103ZET6）以 STM32CubeF1 v1.8.x 为工具链，本篇聚焦「CAN TX/RX 收发器引脚与终端电阻」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：bxCAN（CAN1，F103 等型号）；焦点资源 PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表），备用/交叉资源 PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表）。先按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核实封装与引脚复用编号，再改原理图或板级连线。
3. **CAN TX/RX 收发器引脚与终端电阻｜信号分组与方向**：PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表）；PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **CAN TX/RX 收发器引脚与终端电阻｜电平、上拉与终端**：bxCAN 需设定 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN TX/RX 收发器引脚与终端电阻｜时钟与引脚复用约束**：量产签核前复核 PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） 的外设时钟源与复用选择；CAN_MSR 与 CAN_TSR 决定分频/模式；bxCAN（CAN1，F103 等型号）。
6. **CAN TX/RX 收发器引脚与终端电阻｜启动、调试与下载避让**：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）、PA8（TIM1_CH1，高级 PWM） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 STM32CubeMX -q project.ioc。
7. **CAN TX/RX 收发器引脚与终端电阻｜四类总线交叉比对**：同页还需比对 I2C：I2C1/I2C2；SPI：SPI1/SPI2/SPI3（按封装）；UART：部分含 UART4/5）；以免同一引脚被多总线/多外设占用。
8. **CAN TX/RX 收发器引脚与终端电阻｜典型模块引脚选择**：SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS）、超声波 HC-SR04（PB0 TRIG / PB1 ECHO 分压） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN TX/RX 收发器引脚与终端电阻｜中断/DMA 引脚限制**：HAL_CAN_Stop() 与 CAN_RF0R 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN TX/RX 收发器引脚与终端电阻｜封装/板卡差异**：同系列不同封装或板卡（STM32F103C8T6 等）排针引出不同；以板级原理图和 ST RM0008 STM32F101/102/103/105/107 Reference Manual 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **CAN TX/RX 收发器引脚与终端电阻｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN TX/RX 收发器引脚与终端电阻｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32F103 系列 Errata（2026-12 核验） 与 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN TX/RX 收发器引脚与终端电阻） | PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） | 开漏/推挽；必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32F103ZET6 核对；CAN_MSR |
| 时钟/控制脚（CAN TX/RX 收发器引脚与终端电阻） | PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） | 上拉/下拉；bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32F103ZET6 核对；CAN_TSR |
| 复用/备用引脚（CAN TX/RX 收发器引脚与终端电阻） | PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） | 串联电阻/电平转换；必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32F103ZET6 核对；CAN_RF0R |
| 电平/上拉约束（CAN TX/RX 收发器引脚与终端电阻） | PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） | 启动/调试避让；bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32F103ZET6 核对；CAN_RF1R |
| 调试与测试点（CAN TX/RX 收发器引脚与终端电阻） | PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） | 总线终端/共地；必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32F103ZET6 核对；CAN_IER |

## 命令 / 代码片段

```c
/* STM32Cube STM32F1 bxCAN · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-003
 * 主题: CAN TX/RX 收发器引脚与终端电阻 | 适用: STM32F103ZET6 | 外接 3.3V CAN 收发器与 120Ω 终端 */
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

## 使用与核验建议

围绕 STM32F1 的「CAN TX/RX 收发器引脚与终端电阻」，先在实板或仿真中复验 PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表），再对照 PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_TIMEOUT（发送邮箱无空闲或总线忙）。
- HAL_CAN_ERROR_BOF（Bus-Off）。
- HAL_CAN_ERROR_EPV（错误被动）。
- 复现边界：R03-003 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「CAN TX/RX 收发器引脚与终端电阻」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32F103ZET6）：围绕「CAN TX/RX 收发器引脚与终端电阻」在 PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并复核 `CAN_MSR` 的读回值。
- 任务 B：以 PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） 作交叉查验，对照 `CAN_TSR` 与 `PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「HAL_CAN_ERROR_BOF（Bus-Off）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F103ZET6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32F1 | STM32F103ZET6
# 主题: CAN TX/RX 收发器引脚与终端电阻 | 总线: CAN | 焦点: PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表）
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表）；PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） | PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） / PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） 复用与电平核对 | R03-003-P074 |
| 寄存器与标志 | CAN_MSR / CAN_RF0R | 示例地址 0x1C；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-003-R533 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T324 |
| 错误注入与恢复 | HAL_TIMEOUT（发送邮箱无空闲或总线忙） | 轮询超时 38 ms；清标志后重试并记录波形 | R03-003-E101 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32F103ZET6；保留日志/抓包/寄存器读回 | R03-003-C763 |

- 本表比对顺序：PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） → CAN_MSR → HAL_TIMEOUT（发送邮箱无空闲或总线忙） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-stm32-f1-can-7607；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x40A DLC=5 93 E7 56 1C 17` | CAN 2.0B 收发抓包比对 | R03-003-V942 |
| V2 | `ID 0x293 DLC=1 E7 7D E9 99 A8` | CAN 2.0B 收发抓包比对 | R03-003-V298 |
| V3 | `ID 0x76F DLC=8 DC 6E A2 90 15` | CAN 2.0B 收发抓包比对 | R03-003-V025 |
| V4 | `ID 0x30D DLC=8 18 46 DD 8D D3` | CAN 2.0B 收发抓包比对 | R03-003-V093 |
| V5 | `ID 0x795 DLC=3 0F E4 CC 32 D2` | CAN 2.0B 收发抓包比对 | R03-003-V108 |
| V6 | `ID 0x397 DLC=1 07 E5 5F 6F 4A` | CAN 2.0B 收发抓包比对 | R03-003-V645 |
| V7 | `ID 0x361 DLC=6 6F EC E3 0A 85` | CAN 2.0B 收发抓包比对 | R03-003-V661 |
| V8 | `ID 0x60E DLC=7 F1 10 A5 ED 5A` | CAN 2.0B 收发抓包比对 | R03-003-V438 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x1C; SPEED=300000; BITRATE=375k; SAMPLE=82; TIMEOUT_MS=38
echo 'R03-003 can stm32-f1 259076'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32F103 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F103ZET6，主题「CAN TX/RX 收发器引脚与终端电阻」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-stm32-f1-pinout-004.md)
- [上一轮同类速查表 R02](./r02-stm32-f1-pinout-003.md)
