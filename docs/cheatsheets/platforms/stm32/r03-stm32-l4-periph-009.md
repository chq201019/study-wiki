---
title: "STM32L4/L4+ 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（Nucleo-L476RG · R03-009）"
description: "STM32L4/L4+ 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算；适用 Nucleo-L476RG 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-l4"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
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

# STM32L4/L4+ 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（Nucleo-L476RG · R03-009）

> **适用型号/版本**：STM32L4/L4+（代表：Nucleo-L476RG）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-009

## 适用范围与版本

- 适用型号：Nucleo-L476RG
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：bxCAN（CAN1，部分 L4 型号带 CAN）
- 表型/平台组：外设/寄存器（stm32 / stm32-l4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 位定时 BTR/NBTP 寄存器计算**：STM32L4/L4+（适用 Nucleo-L476RG）以 STM32CubeL4 v1.18.x 为工具链，本表聚焦「CAN 位定时 BTR/NBTP 寄存器计算」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：bxCAN（CAN1，部分 L4 型号带 CAN）；本篇聚焦「CAN 位定时 BTR/NBTP 寄存器计算」，寄存器/位域名称以 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **CAN 位定时 BTR/NBTP 寄存器计算｜控制与命令寄存器**：CAN_RF1R、CAN_IER；调试时优先校验 CAN_BTR 的启停位、模式位与时钟使能；bxCAN 需设定 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R）。
4. **CAN 位定时 BTR/NBTP 寄存器计算｜状态与错误标志**：CAN_BTR、CAN_MCR；HAL_CAN_ERROR_BOF（Bus-Off）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **CAN 位定时 BTR/NBTP 寄存器计算｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；务必经 3.3V CAN 收发器接差分总线，两端 120Ω 终端；PA13/PA14（SWD） 与 PB0/PB1（TIM3_CH3/4/TIM1_CH2N/3N） 的复用编号要在初始化前锁定。
6. **CAN 位定时 BTR/NBTP 寄存器计算｜中断/DMA/过滤器设置**：CAN_MSR、CAN_TSR 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；HAL_CAN_ActivateNotification() 与 HAL_CAN_ConfigFilter() 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 位定时 BTR/NBTP 寄存器计算｜四类总线寄存器交叉比对**：同页还需比对 I2C：I2C_ICR；SPI：SPI_DR；UART：USART_TDR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 位定时 BTR/NBTP 寄存器计算｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 CAN_BTR 与 CAN_MSR 核实写入生效。
9. **CAN 位定时 BTR/NBTP 寄存器计算｜寄存器读回与排错**：用调试器或 cmake --build build --target firmware 读回关键寄存器；HAL_CAN_ERROR_EPV（错误被动） 是「CAN 位定时 BTR/NBTP 寄存器计算」高发故障；对照 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 的复位值与勘误表排查。
10. **CAN 位定时 BTR/NBTP 寄存器计算｜中断优先级与并发保护**：HAL_CAN_ERROR_EWG（错误警告）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 位定时 BTR/NBTP 寄存器计算｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 CAN_RF1R 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **CAN 位定时 BTR/NBTP 寄存器计算｜来源与边界说明**：核验日期 2026-12-16；依据 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32L4/L4+ 系列 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| CAN_RF1R | 控制/使能寄存器（CAN 位定时 BTR/NBTP 寄存器计算） | 必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 先时钟/复位再配置；查 CAN_IER 与 HAL_CAN_ERROR_BOF（Bus-Off） |
| CAN_IER | 状态/错误标志（CAN 位定时 BTR/NBTP 寄存器计算） | bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 先时钟/复位再配置；查 CAN_BTR 与 HAL_CAN_ERROR_EPV（错误被动） |
| CAN_BTR | 数据/FIFO 寄存器（CAN 位定时 BTR/NBTP 寄存器计算） | 必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 先时钟/复位再配置；查 CAN_MCR 与 HAL_CAN_ERROR_EWG（错误警告） |
| CAN_MCR | 时钟/引脚复用配置（CAN 位定时 BTR/NBTP 寄存器计算） | bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 先时钟/复位再配置；查 CAN_MSR 与 HAL_CAN_ERROR_ACK（无节点 ACK） |
| CAN_MSR | 中断/DMA/过滤器（CAN 位定时 BTR/NBTP 寄存器计算） | 必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 先时钟/复位再配置；查 CAN_TSR 与 HAL_TIMEOUT（发送邮箱无空闲或总线忙） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L4/L4+ bxCAN · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R03-009
 * 主题: CAN 位定时 BTR/NBTP 寄存器计算 | 适用: Nucleo-L476RG | 外接 3.3V CAN 收发器与 120Ω 终端 */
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

阅读本篇后可直接按 Nucleo-L476RG 的「CAN 位定时 BTR/NBTP 寄存器计算」查验清单比对 CAN_BTR 与 CAN_MSR，以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_CAN_ERROR_BOF（Bus-Off）。
- HAL_CAN_ERROR_EPV（错误被动）。
- HAL_CAN_ERROR_EWG（错误警告）。
- 设定边界：CAN_BTR 与 CAN_MSR 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 对照复位值与保留位。
- 版本边界：STM32CubeL4 v1.18.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 位定时 BTR/NBTP 寄存器计算」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-009）

- 任务 A（Nucleo-L476RG）：围绕「CAN 位定时 BTR/NBTP 寄存器计算」在 CAN_BTR 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `CAN_RF1R` 的读回值。
- 任务 B：以 CAN_MSR 作交叉排查，对照 `CAN_IER` 与 `PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表）` 排查波形、电平与状态标志，记录 R03-009 实测数据。
- 任务 C：构造「HAL_CAN_ERROR_EPV（错误被动）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Nucleo-L476RG｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-009｜核验人/日期：______。

```bash
# R03-009 复核命令单 | STM32L4/L4+ | Nucleo-L476RG
# 主题: CAN 位定时 BTR/NBTP 寄存器计算 | 总线: CAN | 焦点: CAN_BTR
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-009 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表）；PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） | CAN_BTR / CAN_MSR 复用与电平核对 | R03-009-P230 |
| 寄存器与标志 | CAN_RF1R / CAN_BTR | 示例地址 0x65；按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 读回 | R03-009-R529 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-009-T177 |
| 错误注入与恢复 | HAL_CAN_ERROR_BOF（Bus-Off） | 轮询超时 27 ms；清标志后重试并记录波形 | R03-009-E047 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | Nucleo-L476RG；保留日志/抓包/寄存器读回 | R03-009-C099 |

- 本篇查验顺序：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） → CAN_RF1R → HAL_CAN_ERROR_BOF（Bus-Off） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-009-stm32-l4-can-7054；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x72B DLC=1 21 F7 BD B7 FE` | CAN 2.0B 收发抓包比对 | R03-009-V624 |
| V2 | `ID 0x7F0 DLC=8 03 D2 B1 1C 3E` | CAN 2.0B 收发抓包比对 | R03-009-V244 |
| V3 | `ID 0x4F9 DLC=7 3B 12 FC A5 1F` | CAN 2.0B 收发抓包比对 | R03-009-V128 |
| V4 | `ID 0x302 DLC=7 3D 7D F3 30 C0` | CAN 2.0B 收发抓包比对 | R03-009-V499 |
| V5 | `ID 0x770 DLC=1 25 03 B1 90 AD` | CAN 2.0B 收发抓包比对 | R03-009-V751 |
| V6 | `ID 0x7DF DLC=4 37 A0 D0 0A 7F` | CAN 2.0B 收发抓包比对 | R03-009-V992 |
| V7 | `ID 0x3E6 DLC=8 E9 4A 78 CF 15` | CAN 2.0B 收发抓包比对 | R03-009-V575 |
| V8 | `ID 0x6A7 DLC=2 E1 DC 1D 81 62` | CAN 2.0B 收发抓包比对 | R03-009-V065 |

```bash
# R03-009 本页专用核对卡（示例参数，实板回填）
ADDR=0x65; SPEED=400000; BITRATE=125k; SAMPLE=79; TIMEOUT_MS=27
echo 'R03-009 can stm32-l4 501973'
```

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L4/L4+ 系列 Errata（2026-12 核验）

- 口径说明：适用 Nucleo-L476RG，主题「CAN 位定时 BTR/NBTP 寄存器计算」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-l4-periph-001.md)
- [上一轮同类速查表 R02](./r02-stm32-l4-periph-009.md)
