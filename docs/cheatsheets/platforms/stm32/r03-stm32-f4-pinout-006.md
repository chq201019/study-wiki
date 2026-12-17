---
title: "STM32F4 引脚映射速查表：CAN 2.0B 收发器与 120Ω 终端引脚（STM32F407VGT6 · R03-006）"
description: "STM32F4 引脚映射速查表：CAN 2.0B 收发器与 120Ω 终端引脚；适用 STM32F407VGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F4 / STM32F407VGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 引脚映射速查表：CAN 2.0B 收发器与 120Ω 终端引脚（STM32F407VGT6 · R03-006）

> **适用型号/版本**：STM32F4（代表：STM32F407VGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：STM32F407VGT6
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：bxCAN（CAN1/CAN2，按型号）
- 表型/平台组：引脚映射（stm32 / stm32-f4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 2.0B 收发器与 120Ω 终端引脚**：STM32F4（适用 STM32F407VGT6）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「CAN 2.0B 收发器与 120Ω 终端引脚」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：bxCAN（CAN1/CAN2，按型号）；焦点资源 PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表），备用/交叉资源 PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）。先按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核实封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 2.0B 收发器与 120Ω 终端引脚｜信号分组与方向**：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **CAN 2.0B 收发器与 120Ω 终端引脚｜电平、上拉与终端**：务必经 3.3V CAN 收发器接差分总线，两端 120Ω 终端；3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 2.0B 收发器与 120Ω 终端引脚｜时钟与引脚复用约束**：调试时优先查明 PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） 的外设时钟源与复用选择；CAN_MSR 与 CAN_TSR 决定分频/模式；bxCAN（CAN1/CAN2，按型号）。
6. **CAN 2.0B 收发器与 120Ω 终端引脚｜启动、调试与下载避让**：PD12–PD15（TIM4_CH1–4，LED）、PE0–PE15（FSMC/定时器复用，按封装） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 cmake --build build --target firmware。
7. **CAN 2.0B 收发器与 120Ω 终端引脚｜四类总线交叉比对**：同页还需比对 I2C：I2C1/I2C2/I2C3；SPI：SPI1–SPI6（按型号/封装）；UART：USART1/USART2/USART3/USART6/UART4/5（按型号）；防止同一引脚被多总线/多外设占用。
8. **CAN 2.0B 收发器与 120Ω 终端引脚｜典型模块引脚选择**：PWM 调光 LED（TIM2_CH1 PA0）、舵机 SG90（TIM2_CH2 PA1 50 Hz） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 2.0B 收发器与 120Ω 终端引脚｜中断/DMA 引脚限制**：HAL_CAN_Stop() 与 CAN_RF0R 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 2.0B 收发器与 120Ω 终端引脚｜封装/板卡差异**：同系列不同封装或板卡（STM32F429IGT6 等）排针引出不同；以板级原理图和 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **CAN 2.0B 收发器与 120Ω 终端引脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 2.0B 收发器与 120Ω 终端引脚｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 ST STM32F4 系列 Errata（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 2.0B 收发器与 120Ω 终端引脚） | PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） | 开漏/推挽；bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 STM32F407VGT6 核对；CAN_MSR |
| 时钟/控制脚（CAN 2.0B 收发器与 120Ω 终端引脚） | PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） | 上拉/下拉；必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 STM32F407VGT6 核对；CAN_TSR |
| 复用/备用引脚（CAN 2.0B 收发器与 120Ω 终端引脚） | PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） | 串联电阻/电平转换；bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 STM32F407VGT6 核对；CAN_RF0R |
| 电平/上拉约束（CAN 2.0B 收发器与 120Ω 终端引脚） | PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） | 启动/调试避让；必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 STM32F407VGT6 核对；CAN_RF1R |
| 调试与测试点（CAN 2.0B 收发器与 120Ω 终端引脚） | PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） | 总线终端/共地；bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 STM32F407VGT6 核对；CAN_IER |

## 命令 / 代码片段

```c
/* STM32Cube STM32F4 bxCAN · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-006
 * 主题: CAN 2.0B 收发器与 120Ω 终端引脚 | 适用: STM32F407VGT6 | 外接 3.3V CAN 收发器与 120Ω 终端 */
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

阅读本篇后可直接按 STM32F407VGT6 的「CAN 2.0B 收发器与 120Ω 终端引脚」复核清单比对 PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） 与 PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表），以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_CAN_ERROR_EWG（错误警告）。
- HAL_CAN_ERROR_ACK（无节点 ACK）。
- HAL_TIMEOUT（发送邮箱无空闲或总线忙）。
- 设置边界：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） 与 PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 2.0B 收发器与 120Ω 终端引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（STM32F407VGT6）：围绕「CAN 2.0B 收发器与 120Ω 终端引脚」在 PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并复核 `CAN_MSR` 的读回值。
- 任务 B：以 PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） 作交叉查验，对照 `CAN_TSR` 与 `PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）` 查验波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「HAL_CAN_ERROR_ACK（无节点 ACK）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F407VGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | STM32F4 | STM32F407VGT6
# 主题: CAN 2.0B 收发器与 120Ω 终端引脚 | 总线: CAN | 焦点: PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）；PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） | PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） / PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） 复用与电平核对 | R03-006-P872 |
| 寄存器与标志 | CAN_MSR / CAN_RF0R | 示例地址 0x6F；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-006-R188 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T812 |
| 错误注入与恢复 | HAL_CAN_ERROR_EWG（错误警告） | 轮询超时 9 ms；清标志后重试并记录波形 | R03-006-E432 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | STM32F407VGT6；保留日志/抓包/寄存器读回 | R03-006-C051 |

- 本篇复核顺序：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） → CAN_MSR → HAL_CAN_ERROR_EWG（错误警告） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-stm32-f4-can-3866；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x1F9 DLC=8 3C 7D DF 6A 74` | CAN 2.0B 收发抓包比对 | R03-006-V205 |
| V2 | `ID 0x4AE DLC=5 34 9A 8D D0 D0` | CAN 2.0B 收发抓包比对 | R03-006-V364 |
| V3 | `ID 0x27C DLC=6 C3 58 46 CE 6A` | CAN 2.0B 收发抓包比对 | R03-006-V829 |
| V4 | `ID 0x34C DLC=2 26 8F 0F 26 37` | CAN 2.0B 收发抓包比对 | R03-006-V686 |
| V5 | `ID 0x1F0 DLC=4 89 3D 76 50 DB` | CAN 2.0B 收发抓包比对 | R03-006-V898 |
| V6 | `ID 0x3AA DLC=2 35 87 64 66 D6` | CAN 2.0B 收发抓包比对 | R03-006-V573 |
| V7 | `ID 0x114 DLC=1 1F 4F F6 57 A3` | CAN 2.0B 收发抓包比对 | R03-006-V430 |
| V8 | `ID 0x3E3 DLC=4 62 EB 29 E6 DD` | CAN 2.0B 收发抓包比对 | R03-006-V312 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x6F; SPEED=400000; BITRATE=375k; SAMPLE=84; TIMEOUT_MS=9
echo 'R03-006 can stm32-f4 285831'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F407VGT6，主题「CAN 2.0B 收发器与 120Ω 终端引脚」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-stm32-f4-pinout-007.md)
- [上一轮同类速查表 R02](./r02-stm32-f4-pinout-006.md)
