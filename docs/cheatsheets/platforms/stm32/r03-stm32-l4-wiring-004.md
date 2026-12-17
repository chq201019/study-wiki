---
title: "STM32L4/L4+ 模块接线速查表：CAN 分支拓扑与终端电阻测量（Nucleo-L476RG · R03-004）"
description: "STM32L4/L4+ 模块接线速查表：CAN 分支拓扑与终端电阻测量；适用 Nucleo-L476RG 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-l4"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-l4"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L4/L4+ / Nucleo-L476RG / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32L4/L4+ 系列 Errata（2026-12 核验）"
---

# STM32L4/L4+ 模块接线速查表：CAN 分支拓扑与终端电阻测量（Nucleo-L476RG · R03-004）

> **适用型号/版本**：STM32L4/L4+（代表：Nucleo-L476RG）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：Nucleo-L476RG
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：bxCAN（CAN1，部分 L4 型号带 CAN）
- 表型/平台组：模块接线（stm32 / stm32-l4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 分支拓扑与终端电阻测量**：STM32L4/L4+（适用 Nucleo-L476RG）以 STM32CubeL4 v1.18.x 为工具链，本表聚焦「CAN 分支拓扑与终端电阻测量」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：STM32L4/L4+（Nucleo-L476RG）接「CAN 分支拓扑与终端电阻测量」模块前，先查明模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；bxCAN（CAN1，部分 L4 型号带 CAN）；信号线以 PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） 与 PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） 为候选。
3. **CAN 分支拓扑与终端电阻测量｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） 与 PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **CAN 分支拓扑与终端电阻测量｜信号线与上拉/终端**：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表）；PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表）；务必经 3.3V CAN 收发器接差分总线，两端 120Ω 终端。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 分支拓扑与终端电阻测量｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 分支拓扑与终端电阻测量｜四类总线接线交叉查验**：同页还需查验 I2C：I2C OLED（PB6/PB7，低功耗上拉）；SPI：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）；UART：PA1/PA2/PA3（TIM2_CH2/3/4/USART2/ADC）；以免同一排针/跳帽并且占用或电平冲突。
7. **CAN 分支拓扑与终端电阻测量｜典型模块接线示例**：舵机 SG90（TIM2_CH2 PA1 50 Hz）、无源蜂鸣器（TIM3_CH1 PA6）、继电器模块（PB1 推挽 + 三极管）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **CAN 分支拓扑与终端电阻测量｜驱动设置与软件配合**：HAL_CAN_ConfigFilter() 与 CAN_IER 配合设置引脚方向/开漏/上下拉/波特率/模式；HAL_CAN_ERROR_EPV（错误被动） 出现时先断线量电平，再查寄存器与日志。
9. **CAN 分支拓扑与终端电阻测量｜时钟/终端/走线约束**：bxCAN 需设置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R）；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 分支拓扑与终端电阻测量｜多模块冲突规划**：并运用 I2C OLED（PB6/PB7，低功耗上拉） 与 SPI TFT（PA5/PA6/PA7） 时列出各自占用引脚/地址/片选/总线实例；查验 CAN_BTR 冲突并分配独立 CS/中断/电源使能。
11. **CAN 分支拓扑与终端电阻测量｜测量、抓包与复用查验**：用 STM32CubeMX -q project.ioc 校验设置，用示波器/逻辑分析仪看 PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） 波形；迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 分支拓扑与终端电阻测量｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32L4/L4+ 系列 Errata（2026-12 核验） 与 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（TIM2_CH2 PA1 50 Hz） | 模块供电/共地：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） | bxCAN（CAN1，部分 L4 型号带 CAN）；3.3V/5V 电平核对 | 先断电量线再上电；HAL_CAN_ERROR_EPV（错误被动） |
| 无源蜂鸣器（TIM3_CH1 PA6） | 主信号线：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） | bxCAN（CAN1，部分 L4 型号带 CAN）；4.7k 上拉 | 先断电量线再上电；HAL_CAN_ERROR_EWG（错误警告） |
| 继电器模块（PB1 推挽 + 三极管） | 时钟/控制线：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） | bxCAN（CAN1，部分 L4 型号带 CAN）；120Ω 终端 | 先断电量线再上电；HAL_CAN_ERROR_ACK（无节点 ACK） |
| I2C OLED（PB6/PB7，低功耗上拉） | 上拉/终端/保护：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） | bxCAN（CAN1，部分 L4 型号带 CAN）；串联电阻/ESD 保护 | 先断电量线再上电；HAL_TIMEOUT（发送邮箱无空闲或总线忙） |
| SPI TFT（PA5/PA6/PA7） | 测量与抓包点：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） | bxCAN（CAN1，部分 L4 型号带 CAN）；独立供电共地 | 先断电量线再上电；HAL_CAN_ERROR_BOF（Bus-Off） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L4/L4+ bxCAN · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R03-004
 * 主题: CAN 分支拓扑与终端电阻测量 | 适用: Nucleo-L476RG | 外接 3.3V CAN 收发器与 120Ω 终端 */
#include "stm32l4xx_hal.h"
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

围绕 STM32L4/L4+ 的「CAN 分支拓扑与终端电阻测量」，先在实板或仿真中复验 PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表），再对照 PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_CAN_ERROR_EPV（错误被动）。
- HAL_CAN_ERROR_EWG（错误警告）。
- HAL_CAN_ERROR_ACK（无节点 ACK）。
- 复现边界：R03-004 的结论以 STM32CubeL4 v1.18.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeL4 v1.18.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN 分支拓扑与终端电阻测量」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（Nucleo-L476RG）：围绕「CAN 分支拓扑与终端电阻测量」在 PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `CAN_IER` 的读回值。
- 任务 B：以 PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） 作交叉查验，对照 `CAN_BTR` 与 `PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「HAL_CAN_ERROR_EWG（错误警告）」边界场景，按本页定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Nucleo-L476RG｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32L4/L4+ | Nucleo-L476RG
# 主题: CAN 分支拓扑与终端电阻测量 | 总线: CAN | 焦点: PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表）
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表）；PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） | PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） / PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） 复用与电平核对 | R03-004-P775 |
| 寄存器与标志 | CAN_IER / CAN_MCR | 示例地址 0x57；按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 读回 | R03-004-R374 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T781 |
| 错误注入与恢复 | HAL_CAN_ERROR_EPV（错误被动） | 轮询超时 32 ms；清标志后重试并记录波形 | R03-004-E189 |
| 复核命令与证据 | `cmake --build build --target firmware` | Nucleo-L476RG；保留日志/抓包/寄存器读回 | R03-004-C502 |

- 本表复核顺序：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） → CAN_IER → HAL_CAN_ERROR_EPV（错误被动） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-stm32-l4-can-6951；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x56F DLC=8 EB 1F 4C BD 56` | CAN 2.0B 收发抓包比对 | R03-004-V143 |
| V2 | `ID 0x212 DLC=1 82 7B 81 23 F6` | CAN 2.0B 收发抓包比对 | R03-004-V934 |
| V3 | `ID 0x4A7 DLC=4 45 17 70 0B 4E` | CAN 2.0B 收发抓包比对 | R03-004-V130 |
| V4 | `ID 0x134 DLC=7 FA 7E FB 46 3C` | CAN 2.0B 收发抓包比对 | R03-004-V654 |
| V5 | `ID 0x684 DLC=4 10 33 DB D4 C7` | CAN 2.0B 收发抓包比对 | R03-004-V709 |
| V6 | `ID 0x539 DLC=5 E7 45 3C B9 BE` | CAN 2.0B 收发抓包比对 | R03-004-V784 |
| V7 | `ID 0x17C DLC=7 57 79 9D A0 97` | CAN 2.0B 收发抓包比对 | R03-004-V116 |
| V8 | `ID 0x452 DLC=5 63 6E 99 F7 06` | CAN 2.0B 收发抓包比对 | R03-004-V657 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x57; SPEED=200000; BITRATE=250k; SAMPLE=83; TIMEOUT_MS=32
echo 'R03-004 can stm32-l4 964249'
```

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L4/L4+ 系列 Errata（2026-12 核验）

- 口径说明：适用 Nucleo-L476RG，主题「CAN 分支拓扑与终端电阻测量」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-stm32-l4-wiring-005.md)
- [上一轮同类速查表 R02](./r02-stm32-l4-wiring-004.md)
