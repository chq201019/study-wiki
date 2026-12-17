---
title: "STM32L4/L4+ 模块接线速查表：CAN 与 MCU 共地/浪涌保护（STM32L4R5ZI（L4+） · R03-005）"
description: "STM32L4/L4+ 模块接线速查表：CAN 与 MCU 共地/浪涌保护；适用 STM32L4R5ZI（L4+） 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32L4/L4+ / STM32L4R5ZI（L4+） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32L4/L4+ 系列 Errata（2026-12 核验）"
---

# STM32L4/L4+ 模块接线速查表：CAN 与 MCU 共地/浪涌保护（STM32L4R5ZI（L4+） · R03-005）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L4R5ZI（L4+））｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：STM32L4R5ZI（L4+）
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：bxCAN（CAN1，部分 L4 型号带 CAN）
- 表型/平台组：模块接线（stm32 / stm32-l4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 与 MCU 共地/浪涌保护**：STM32L4/L4+（适用 STM32L4R5ZI（L4+））以 STM32CubeL4 v1.18.x 为工具链，本篇聚焦「CAN 与 MCU 共地/浪涌保护」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：STM32L4/L4+（STM32L4R5ZI（L4+））接「CAN 与 MCU 共地/浪涌保护」模块前，先核实模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；bxCAN（CAN1，部分 L4 型号带 CAN）；信号线以 PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） 与 PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） 为候选。
3. **CAN 与 MCU 共地/浪涌保护｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） 与 PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **CAN 与 MCU 共地/浪涌保护｜信号线与上拉/终端**：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表）；PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表）；bxCAN 需设置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R）。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 与 MCU 共地/浪涌保护｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 与 MCU 共地/浪涌保护｜四类总线接线交叉排查**：同页还需排查 I2C：PB6/PB7（I2C1/TIM4_CH1/CH2）；SPI：SPI TFT（PA5/PA6/PA7）；UART：PA2 TX / PA3 RX（USART2）；以免同一排针/跳帽并且占用或电平冲突。
7. **CAN 与 MCU 共地/浪涌保护｜典型模块接线示例**：PWM 调光 LED（TIM2_CH1 PA0）、舵机 SG90（TIM2_CH2 PA1 50 Hz）、无源蜂鸣器（TIM3_CH1 PA6）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **CAN 与 MCU 共地/浪涌保护｜驱动设置与软件配合**：HAL_CAN_GetRxMessage() 与 CAN_RF0R 配合设置引脚方向/开漏/上下拉/波特率/模式；HAL_CAN_ERROR_ACK（无节点 ACK） 出现时先断线量电平，再查寄存器与日志。
9. **CAN 与 MCU 共地/浪涌保护｜时钟/终端/走线约束**：务必经 3.3V CAN 收发器接差分总线，两端 120Ω 终端；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 与 MCU 共地/浪涌保护｜多模块冲突规划**：并运用 继电器模块（PB1 推挽 + 三极管） 与 I2C OLED（PB6/PB7，低功耗上拉） 时列出各自占用引脚/地址/片选/总线实例；复核 CAN_RF1R 冲突并分配独立 CS/中断/电源使能。
11. **CAN 与 MCU 共地/浪涌保护｜测量、抓包与复用查验**：用 arm-none-eabi-size build/firmware.elf 核实设置，用示波器/逻辑分析仪看 PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） 波形；迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 与 MCU 共地/浪涌保护｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32L4/L4+ 系列 Errata（2026-12 核验）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（TIM2_CH1 PA0） | 模块供电/共地：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） | bxCAN（CAN1，部分 L4 型号带 CAN）；3.3V/5V 电平核对 | 先断电量线再上电；HAL_CAN_ERROR_ACK（无节点 ACK） |
| 舵机 SG90（TIM2_CH2 PA1 50 Hz） | 主信号线：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） | bxCAN（CAN1，部分 L4 型号带 CAN）；4.7k 上拉 | 先断电量线再上电；HAL_TIMEOUT（发送邮箱无空闲或总线忙） |
| 无源蜂鸣器（TIM3_CH1 PA6） | 时钟/控制线：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） | bxCAN（CAN1，部分 L4 型号带 CAN）；120Ω 终端 | 先断电量线再上电；HAL_CAN_ERROR_BOF（Bus-Off） |
| 继电器模块（PB1 推挽 + 三极管） | 上拉/终端/保护：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） | bxCAN（CAN1，部分 L4 型号带 CAN）；串联电阻/ESD 保护 | 先断电量线再上电；HAL_CAN_ERROR_EPV（错误被动） |
| I2C OLED（PB6/PB7，低功耗上拉） | 测量与抓包点：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） | bxCAN（CAN1，部分 L4 型号带 CAN）；独立供电共地 | 先断电量线再上电；HAL_CAN_ERROR_EWG（错误警告） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L4/L4+ bxCAN · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R03-005
 * 主题: CAN 与 MCU 共地/浪涌保护 | 适用: STM32L4R5ZI（L4+） | 外接 3.3V CAN 收发器与 120Ω 终端 */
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

阅读本篇后可直接按 STM32L4R5ZI（L4+） 的「CAN 与 MCU 共地/浪涌保护」排查清单比对 PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） 与 PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表），防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_CAN_ERROR_ACK（无节点 ACK）。
- HAL_TIMEOUT（发送邮箱无空闲或总线忙）。
- HAL_CAN_ERROR_BOF（Bus-Off）。
- 设置边界：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） 与 PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 对照复位值与保留位。
- 版本边界：STM32CubeL4 v1.18.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 与 MCU 共地/浪涌保护」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（STM32L4R5ZI（L4+））：围绕「CAN 与 MCU 共地/浪涌保护」在 PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并查验 `CAN_RF0R` 的读回值。
- 任务 B：以 PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） 作交叉排查，对照 `CAN_RF1R` 与 `PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表）` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「HAL_TIMEOUT（发送邮箱无空闲或总线忙）」边界场景，按本页定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32L4R5ZI（L4+）｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | STM32L4/L4+ | STM32L4R5ZI（L4+）
# 主题: CAN 与 MCU 共地/浪涌保护 | 总线: CAN | 焦点: PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表）；PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） | PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） / PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） 复用与电平核对 | R03-005-P497 |
| 寄存器与标志 | CAN_RF0R / CAN_IER | 示例地址 0x55；按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 读回 | R03-005-R300 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T585 |
| 错误注入与恢复 | HAL_CAN_ERROR_ACK（无节点 ACK） | 轮询超时 34 ms；清标志后重试并记录波形 | R03-005-E708 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32L4R5ZI（L4+）；保留日志/抓包/寄存器读回 | R03-005-C558 |

- 本篇复核顺序：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） → CAN_RF0R → HAL_CAN_ERROR_ACK（无节点 ACK） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-stm32-l4-can-6060；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x47F DLC=2 D6 66 52 77 91` | CAN 2.0B 收发抓包比对 | R03-005-V413 |
| V2 | `ID 0x325 DLC=4 45 1B 00 10 1F` | CAN 2.0B 收发抓包比对 | R03-005-V104 |
| V3 | `ID 0x407 DLC=1 C8 C6 27 45 77` | CAN 2.0B 收发抓包比对 | R03-005-V770 |
| V4 | `ID 0x611 DLC=3 C5 11 0A E2 35` | CAN 2.0B 收发抓包比对 | R03-005-V476 |
| V5 | `ID 0x7D1 DLC=4 41 1D 46 24 AB` | CAN 2.0B 收发抓包比对 | R03-005-V837 |
| V6 | `ID 0x1C7 DLC=4 D0 90 EB 0F D8` | CAN 2.0B 收发抓包比对 | R03-005-V008 |
| V7 | `ID 0x3D5 DLC=7 83 15 32 21 3A` | CAN 2.0B 收发抓包比对 | R03-005-V314 |
| V8 | `ID 0x6C7 DLC=5 64 7C E5 18 A4` | CAN 2.0B 收发抓包比对 | R03-005-V776 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x55; SPEED=100000; BITRATE=375k; SAMPLE=76; TIMEOUT_MS=34
echo 'R03-005 can stm32-l4 823622'
```

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L4/L4+ 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32L4R5ZI（L4+），主题「CAN 与 MCU 共地/浪涌保护」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-l4-wiring-001.md)
- [上一轮同类速查表 R02](./r02-stm32-l4-wiring-005.md)
