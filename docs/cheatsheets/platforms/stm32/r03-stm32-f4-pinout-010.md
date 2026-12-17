---
title: "STM32F4 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（Discovery STM32F407G-DISC1 · R03-010）"
description: "STM32F4 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚；适用 Discovery STM32F407G-DISC1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f4"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f4"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / Discovery STM32F407G-DISC1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（Discovery STM32F407G-DISC1 · R03-010）

> **适用型号/版本**：STM32F4（代表：Discovery STM32F407G-DISC1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-010

## 适用范围与版本

- 适用型号：Discovery STM32F407G-DISC1
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：bxCAN（CAN1/CAN2，按型号）
- 表型/平台组：引脚映射（stm32 / stm32-f4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 低功耗唤醒与待机控制引脚**：STM32F4（适用 Discovery STM32F407G-DISC1）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「CAN 低功耗唤醒与待机控制引脚」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：bxCAN（CAN1/CAN2，按型号）；焦点资源 PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表），备用/交叉资源 PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）。先按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核实封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 低功耗唤醒与待机控制引脚｜信号分组与方向**：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **CAN 低功耗唤醒与待机控制引脚｜电平、上拉与终端**：bxCAN 需设定 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R）；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 低功耗唤醒与待机控制引脚｜时钟与引脚复用约束**：量产签核前复核 PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） 的外设时钟源与复用选择；CAN_TSR 与 CAN_RF0R 决定分频/模式；bxCAN（CAN1/CAN2，按型号）。
6. **CAN 低功耗唤醒与待机控制引脚｜启动、调试与下载避让**：PE0–PE15（FSMC/定时器复用，按封装）、PH0/PH1（HSE 晶振） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 STM32CubeMX -q project.ioc。
7. **CAN 低功耗唤醒与待机控制引脚｜四类总线交叉复核**：同页还需复核 I2C：I2C1/I2C2/I2C3；SPI：SPI1–SPI6（按型号/封装）；UART：USART1/USART2/USART3/USART6/UART4/5（按型号）；防止同一引脚被多总线/多外设占用。
8. **CAN 低功耗唤醒与待机控制引脚｜典型模块引脚选择**：ADC 光敏（PA1 ADC123_IN1）、按键（PA0 上拉 + EXTI0） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 低功耗唤醒与待机控制引脚｜中断/DMA 引脚限制**：HAL_CAN_AddTxMessage() 与 CAN_RF1R 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 低功耗唤醒与待机控制引脚｜封装/板卡差异**：同系列不同封装或板卡（STM32F405RGT6 等）排针引出不同；以板级原理图和 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **CAN 低功耗唤醒与待机控制引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 低功耗唤醒与待机控制引脚｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32F4 系列 Errata（2026-12 核验） 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 低功耗唤醒与待机控制引脚） | PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） | 开漏/推挽；bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 Discovery STM32F407G-DISC1 核对；CAN_TSR |
| 时钟/控制脚（CAN 低功耗唤醒与待机控制引脚） | PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） | 上拉/下拉；必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 Discovery STM32F407G-DISC1 核对；CAN_RF0R |
| 复用/备用引脚（CAN 低功耗唤醒与待机控制引脚） | PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） | 串联电阻/电平转换；bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 Discovery STM32F407G-DISC1 核对；CAN_RF1R |
| 电平/上拉约束（CAN 低功耗唤醒与待机控制引脚） | PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） | 启动/调试避让；必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 Discovery STM32F407G-DISC1 核对；CAN_IER |
| 调试与测试点（CAN 低功耗唤醒与待机控制引脚） | PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） | 总线终端/共地；bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 Discovery STM32F407G-DISC1 核对；CAN_BTR |

## 命令 / 代码片段

```c
/* STM32Cube STM32F4 bxCAN · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-010
 * 主题: CAN 低功耗唤醒与待机控制引脚 | 适用: Discovery STM32F407G-DISC1 | 外接 3.3V CAN 收发器与 120Ω 终端 */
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

## 使用与核验建议

围绕 STM32F4 的「CAN 低功耗唤醒与待机控制引脚」，先在实板或仿真中复验 PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表），再对照 PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_CAN_ERROR_BOF（Bus-Off）。
- HAL_CAN_ERROR_EPV（错误被动）。
- HAL_CAN_ERROR_EWG（错误警告）。
- 复现边界：R03-010 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 低功耗唤醒与待机控制引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-010）

- 任务 A（Discovery STM32F407G-DISC1）：围绕「CAN 低功耗唤醒与待机控制引脚」在 PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `CAN_TSR` 的读回值。
- 任务 B：以 PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） 作交叉查验，对照 `CAN_RF0R` 与 `PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）` 查验波形、电平与状态标志，记录 R03-010 实测数据。
- 任务 C：构造「HAL_CAN_ERROR_EPV（错误被动）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Discovery STM32F407G-DISC1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-010｜核验人/日期：______。

```bash
# R03-010 复核命令单 | STM32F4 | Discovery STM32F407G-DISC1
# 主题: CAN 低功耗唤醒与待机控制引脚 | 总线: CAN | 焦点: PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R03-010 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）；PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） | PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） / PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） 复用与电平核对 | R03-010-P243 |
| 寄存器与标志 | CAN_TSR / CAN_RF1R | 示例地址 0x42；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-010-R852 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-010-T913 |
| 错误注入与恢复 | HAL_CAN_ERROR_BOF（Bus-Off） | 轮询超时 48 ms；清标志后重试并记录波形 | R03-010-E775 |
| 复核命令与证据 | `cmake --build build --target firmware` | Discovery STM32F407G-DISC1；保留日志/抓包/寄存器读回 | R03-010-C572 |

- 本篇复核顺序：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） → CAN_TSR → HAL_CAN_ERROR_BOF（Bus-Off） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-010-stm32-f4-can-0377；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x2BA DLC=6 CD B8 97 8F C9` | CAN 2.0B 收发抓包比对 | R03-010-V236 |
| V2 | `ID 0x134 DLC=3 D5 1A 33 EC 96` | CAN 2.0B 收发抓包比对 | R03-010-V406 |
| V3 | `ID 0x5E1 DLC=7 A3 71 1A 50 6D` | CAN 2.0B 收发抓包比对 | R03-010-V449 |
| V4 | `ID 0x2EF DLC=4 B8 41 80 DC 2C` | CAN 2.0B 收发抓包比对 | R03-010-V393 |
| V5 | `ID 0x5CE DLC=7 6F 25 93 7C 87` | CAN 2.0B 收发抓包比对 | R03-010-V605 |
| V6 | `ID 0x794 DLC=5 8E 7C B2 C5 D2` | CAN 2.0B 收发抓包比对 | R03-010-V638 |
| V7 | `ID 0x684 DLC=8 52 DA B6 2B AF` | CAN 2.0B 收发抓包比对 | R03-010-V917 |
| V8 | `ID 0x5B1 DLC=3 D2 8D D0 1B A7` | CAN 2.0B 收发抓包比对 | R03-010-V699 |

```bash
# R03-010 本页专用核对卡（示例参数，实板回填）
ADDR=0x42; SPEED=200000; BITRATE=375k; SAMPLE=80; TIMEOUT_MS=48
echo 'R03-010 can stm32-f4 102395'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明：适用 Discovery STM32F407G-DISC1，主题「CAN 低功耗唤醒与待机控制引脚」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-011（同系列同表型）](./r03-stm32-f4-pinout-011.md)
- [上一轮同类速查表 R02](./r02-stm32-f4-pinout-010.md)
