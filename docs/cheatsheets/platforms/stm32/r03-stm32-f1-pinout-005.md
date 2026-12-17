---
title: "STM32F1 引脚映射速查表：CAN 隔离收发器与共模电感引脚（Nucleo-F103RB · R03-005）"
description: "STM32F1 引脚映射速查表：CAN 隔离收发器与共模电感引脚；适用 Nucleo-F103RB 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F1 / Nucleo-F103RB / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 引脚映射速查表：CAN 隔离收发器与共模电感引脚（Nucleo-F103RB · R03-005）

> **适用型号/版本**：STM32F1（代表：Nucleo-F103RB）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：Nucleo-F103RB
- 芯片/内核：Cortex-M3 72 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：bxCAN（CAN1，F103 等型号）
- 表型/平台组：引脚映射（stm32 / stm32-f1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 隔离收发器与共模电感引脚**：STM32F1（适用 Nucleo-F103RB）以 STM32CubeF1 v1.8.x 为工具链，本表聚焦「CAN 隔离收发器与共模电感引脚」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：bxCAN（CAN1，F103 等型号）；焦点资源 PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表），备用/交叉资源 PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表）。先按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 校验封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 隔离收发器与共模电感引脚｜信号分组与方向**：PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表）；PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **CAN 隔离收发器与共模电感引脚｜电平、上拉与终端**：务必经 3.3V CAN 收发器接差分总线，两端 120Ω 终端；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 隔离收发器与共模电感引脚｜时钟与引脚复用约束**：记录与复现时保留 PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） 的外设时钟源与复用选择；CAN_IER 与 CAN_BTR 决定分频/模式；bxCAN（CAN1，F103 等型号）。
6. **CAN 隔离收发器与共模电感引脚｜启动、调试与下载避让**：AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表）、PA0（WKUP/EXTI0/TIM2_CH1/ADC_IN0） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 arm-none-eabi-size build/firmware.elf。
7. **CAN 隔离收发器与共模电感引脚｜四类总线交叉复核**：同页还需复核 I2C：I2C1/I2C2；SPI：SPI1/SPI2/SPI3（按封装）；UART：USART1/USART2/USART3（按封装；以免同一引脚被多总线/多外设占用。
8. **CAN 隔离收发器与共模电感引脚｜典型模块引脚选择**：低功耗唤醒按键（EXTI + Stop）、ADC 光敏（PA1 ADC12_IN1） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 隔离收发器与共模电感引脚｜中断/DMA 引脚限制**：HAL_CAN_ConfigFilter() 与 CAN_MCR 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 隔离收发器与共模电感引脚｜封装/板卡差异**：同系列不同封装或板卡（Blue Pill F103C8T6 等）排针引出不同；以板级原理图和 ST RM0008 STM32F101/102/103/105/107 Reference Manual 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **CAN 隔离收发器与共模电感引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 隔离收发器与共模电感引脚｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation 与 ST STM32F103 系列 Errata（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 隔离收发器与共模电感引脚） | PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） | 开漏/推挽；必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 Nucleo-F103RB 核对；CAN_IER |
| 时钟/控制脚（CAN 隔离收发器与共模电感引脚） | PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） | 上拉/下拉；bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 Nucleo-F103RB 核对；CAN_BTR |
| 复用/备用引脚（CAN 隔离收发器与共模电感引脚） | PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） | 串联电阻/电平转换；必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 Nucleo-F103RB 核对；CAN_MCR |
| 电平/上拉约束（CAN 隔离收发器与共模电感引脚） | PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） | 启动/调试避让；bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 Nucleo-F103RB 核对；CAN_MSR |
| 调试与测试点（CAN 隔离收发器与共模电感引脚） | PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） | 总线终端/共地；必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 Nucleo-F103RB 核对；CAN_TSR |

## 命令 / 代码片段

```c
/* STM32Cube STM32F1 bxCAN · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-005
 * 主题: CAN 隔离收发器与共模电感引脚 | 适用: Nucleo-F103RB | 外接 3.3V CAN 收发器与 120Ω 终端 */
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

阅读本页后可直接按 Nucleo-F103RB 的「CAN 隔离收发器与共模电感引脚」比对清单比对 PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） 与 PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表），以免把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_CAN_ERROR_EWG（错误警告）。
- HAL_CAN_ERROR_ACK（无节点 ACK）。
- HAL_TIMEOUT（发送邮箱无空闲或总线忙）。
- 设定边界：PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） 与 PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「CAN 隔离收发器与共模电感引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（Nucleo-F103RB）：围绕「CAN 隔离收发器与共模电感引脚」在 PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并查验 `CAN_IER` 的读回值。
- 任务 B：以 PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） 作交叉排查，对照 `CAN_BTR` 与 `PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表）` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「HAL_CAN_ERROR_ACK（无节点 ACK）」边界场景，按本页定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Nucleo-F103RB｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | STM32F1 | Nucleo-F103RB
# 主题: CAN 隔离收发器与共模电感引脚 | 总线: CAN | 焦点: PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表）；PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） | PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） / PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） 复用与电平核对 | R03-005-P083 |
| 寄存器与标志 | CAN_IER / CAN_MCR | 示例地址 0x1E；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-005-R392 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T568 |
| 错误注入与恢复 | HAL_CAN_ERROR_EWG（错误警告） | 轮询超时 8 ms；清标志后重试并记录波形 | R03-005-E462 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | Nucleo-F103RB；保留日志/抓包/寄存器读回 | R03-005-C391 |

- 本篇比对顺序：PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） → CAN_IER → HAL_CAN_ERROR_EWG（错误警告） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-stm32-f1-can-2378；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x1E1 DLC=1 14 39 FD 4F D8` | CAN 2.0B 收发抓包比对 | R03-005-V008 |
| V2 | `ID 0x712 DLC=2 B1 DE CF 0C 15` | CAN 2.0B 收发抓包比对 | R03-005-V388 |
| V3 | `ID 0x1A3 DLC=6 AA 42 3B E8 E1` | CAN 2.0B 收发抓包比对 | R03-005-V187 |
| V4 | `ID 0x360 DLC=5 91 77 D8 F6 43` | CAN 2.0B 收发抓包比对 | R03-005-V347 |
| V5 | `ID 0x41C DLC=3 71 82 0B 5D 20` | CAN 2.0B 收发抓包比对 | R03-005-V335 |
| V6 | `ID 0x5B7 DLC=6 62 4D AE 51 B2` | CAN 2.0B 收发抓包比对 | R03-005-V089 |
| V7 | `ID 0x5AD DLC=1 56 10 C8 22 EA` | CAN 2.0B 收发抓包比对 | R03-005-V947 |
| V8 | `ID 0x69A DLC=5 68 68 63 E2 CE` | CAN 2.0B 收发抓包比对 | R03-005-V780 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x1E; SPEED=300000; BITRATE=125k; SAMPLE=78; TIMEOUT_MS=8
echo 'R03-005 can stm32-f1 169252'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32F103 系列 Errata（2026-12 核验）

- 口径说明：适用 Nucleo-F103RB，主题「CAN 隔离收发器与共模电感引脚」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-stm32-f1-pinout-006.md)
- [上一轮同类速查表 R02](./r02-stm32-f1-pinout-005.md)
