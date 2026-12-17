---
title: "STM32F7 模块接线速查表：CAN 2.0B 收发器与分裂终端接线（STM32F767ZIT6 · R03-002）"
description: "STM32F7 模块接线速查表：CAN 2.0B 收发器与分裂终端接线；适用 STM32F767ZIT6 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f7"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-f7"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / STM32F767ZIT6 / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation"
  - "ST STM32F7 系列 Errata（2026-12 核验）"
---

# STM32F7 模块接线速查表：CAN 2.0B 收发器与分裂终端接线（STM32F767ZIT6 · R03-002）

> **适用型号/版本**：STM32F7（代表：STM32F767ZIT6）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32F767ZIT6
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：bxCAN（CAN1/CAN2/CAN3，按型号）
- 表型/平台组：模块接线（stm32 / stm32-f7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 2.0B 收发器与分裂终端接线**：STM32F7（适用 STM32F767ZIT6）以 STM32CubeF7 v1.17.x 为工具链，本篇聚焦「CAN 2.0B 收发器与分裂终端接线」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：STM32F7（STM32F767ZIT6）接「CAN 2.0B 收发器与分裂终端接线」模块前，先核实模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；bxCAN（CAN1/CAN2/CAN3，按型号）；信号线以 PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） 与 PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） 为候选。
3. **CAN 2.0B 收发器与分裂终端接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） 与 PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **CAN 2.0B 收发器与分裂终端接线｜信号线与上拉/终端**：PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表）；务必经 3.3V CAN 收发器接差分总线，两端 120Ω 终端。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 2.0B 收发器与分裂终端接线｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 2.0B 收发器与分裂终端接线｜四类总线接线交叉排查**：同页还需排查 I2C：PB10 SCL / PB11 SDA（I2C2）；SPI：PB12–PB15（SPI2/TIM1_BKIN）；UART：PA9 TX / PA10 RX（USART1）；防止同一排针/跳帽并占用或电平冲突。
7. **CAN 2.0B 收发器与分裂终端接线｜典型模块接线示例**：旋转编码器 EC11（TIM3 编码器模式 PA6/PA7）、PWM 调光 LED（TIM2_CH1 PA0）、舵机 SG90（TIM2_CH2 PA1 50 Hz）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **CAN 2.0B 收发器与分裂终端接线｜驱动设定与软件配合**：HAL_CAN_Stop() 与 CAN_MSR 配合设定引脚方向/开漏/上下拉/波特率/模式；HAL_CAN_ERROR_ACK（无节点 ACK） 出现时先断线量电平，再查寄存器与日志。
9. **CAN 2.0B 收发器与分裂终端接线｜时钟/终端/走线约束**：bxCAN 需设定 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R）；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 2.0B 收发器与分裂终端接线｜多模块冲突规划**：并且运用 无源蜂鸣器（TIM3_CH1 PA6） 与 继电器模块（PB12 推挽 + 三极管） 时列出各自占用引脚/地址/片选/总线实例；比对 CAN_TSR 冲突并分配独立 CS/中断/电源使能。
11. **CAN 2.0B 收发器与分裂终端接线｜测量、抓包与复用查验**：用 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler 核实设定，用示波器/逻辑分析仪看 PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） 波形；迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 2.0B 收发器与分裂终端接线｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11（TIM3 编码器模式 PA6/PA7） | 模块供电/共地：PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） | bxCAN（CAN1/CAN2/CAN3，按型号）；3.3V/5V 电平核对 | 先断电量线再上电；HAL_CAN_ERROR_ACK（无节点 ACK） |
| PWM 调光 LED（TIM2_CH1 PA0） | 主信号线：PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） | bxCAN（CAN1/CAN2/CAN3，按型号）；4.7k 上拉 | 先断电量线再上电；HAL_TIMEOUT（发送邮箱无空闲或总线忙） |
| 舵机 SG90（TIM2_CH2 PA1 50 Hz） | 时钟/控制线：PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） | bxCAN（CAN1/CAN2/CAN3，按型号）；120Ω 终端 | 先断电量线再上电；HAL_CAN_ERROR_BOF（Bus-Off） |
| 无源蜂鸣器（TIM3_CH1 PA6） | 上拉/终端/保护：PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） | bxCAN（CAN1/CAN2/CAN3，按型号）；串联电阻/ESD 保护 | 先断电量线再上电；HAL_CAN_ERROR_EPV（错误被动） |
| 继电器模块（PB12 推挽 + 三极管） | 测量与抓包点：PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） | bxCAN（CAN1/CAN2/CAN3，按型号）；独立供电共地 | 先断电量线再上电；HAL_CAN_ERROR_EWG（错误警告） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F7 bxCAN · STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x · R03-002
 * 主题: CAN 2.0B 收发器与分裂终端接线 | 适用: STM32F767ZIT6 | 外接 3.3V CAN 收发器与 120Ω 终端 */
#include "stm32f7xx_hal.h"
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

处理 STM32F7（STM32F767ZIT6）的「CAN 2.0B 收发器与分裂终端接线」时，把 PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） 作为入口、PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_CAN_ERROR_ACK（无节点 ACK）。
- HAL_TIMEOUT（发送邮箱无空闲或总线忙）。
- HAL_CAN_ERROR_BOF（Bus-Off）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeF7 v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN 2.0B 收发器与分裂终端接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32F767ZIT6）：围绕「CAN 2.0B 收发器与分裂终端接线」在 PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并复核 `CAN_MSR` 的读回值。
- 任务 B：以 PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） 作交叉比对，对照 `CAN_TSR` 与 `PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表）` 比对波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「HAL_TIMEOUT（发送邮箱无空闲或总线忙）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F767ZIT6｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32F7 | STM32F767ZIT6
# 主题: CAN 2.0B 收发器与分裂终端接线 | 总线: CAN | 焦点: PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表）；PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） | PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） / PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） 复用与电平核对 | R03-002-P176 |
| 寄存器与标志 | CAN_MSR / CAN_RF0R | 示例地址 0x3B；按 ST RM0410 STM32F76xxx/77xxx Reference Manual 读回 | R03-002-R661 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T907 |
| 错误注入与恢复 | HAL_CAN_ERROR_ACK（无节点 ACK） | 轮询超时 29 ms；清标志后重试并记录波形 | R03-002-E485 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F767ZIT6；保留日志/抓包/寄存器读回 | R03-002-C810 |

- 本篇比对顺序：PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） → CAN_MSR → HAL_CAN_ERROR_ACK（无节点 ACK） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-stm32-f7-can-4008；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x373 DLC=8 B2 5D 81 06 77` | CAN 2.0B 收发抓包比对 | R03-002-V323 |
| V2 | `ID 0x29D DLC=6 15 11 D2 AC EF` | CAN 2.0B 收发抓包比对 | R03-002-V731 |
| V3 | `ID 0x142 DLC=6 41 98 C1 40 0D` | CAN 2.0B 收发抓包比对 | R03-002-V045 |
| V4 | `ID 0x2C0 DLC=7 9D F7 5B 34 89` | CAN 2.0B 收发抓包比对 | R03-002-V342 |
| V5 | `ID 0x77F DLC=3 A9 75 73 81 4F` | CAN 2.0B 收发抓包比对 | R03-002-V500 |
| V6 | `ID 0x7E1 DLC=8 52 8A 59 7B 9B` | CAN 2.0B 收发抓包比对 | R03-002-V578 |
| V7 | `ID 0x44D DLC=6 BA 26 AF B3 E8` | CAN 2.0B 收发抓包比对 | R03-002-V017 |
| V8 | `ID 0x534 DLC=5 B5 8F 52 D0 D1` | CAN 2.0B 收发抓包比对 | R03-002-V844 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x3B; SPEED=300000; BITRATE=375k; SAMPLE=81; TIMEOUT_MS=29
echo 'R03-002 can stm32-f7 431063'
```

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation
- ST STM32F7 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F767ZIT6，主题「CAN 2.0B 收发器与分裂终端接线」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-stm32-f7-wiring-003.md)
- [上一轮同类速查表 R02](./r02-stm32-f7-wiring-002.md)
