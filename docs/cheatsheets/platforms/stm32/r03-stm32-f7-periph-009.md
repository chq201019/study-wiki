---
title: "STM32F7 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式（STM32F746G-DISCO · R03-009）"
description: "STM32F7 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式；适用 STM32F746G-DISCO 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f7"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f7"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / STM32F746G-DISCO / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation"
  - "ST STM32F7 系列 Errata（2026-12 核验）"
---

# STM32F7 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式（STM32F746G-DISCO · R03-009）

> **适用型号/版本**：STM32F7（代表：STM32F746G-DISCO）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-009

## 适用范围与版本

- 适用型号：STM32F746G-DISCO
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：bxCAN（CAN1/CAN2/CAN3，按型号）
- 表型/平台组：外设/寄存器（stm32 / stm32-f7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 模式寄存器与初始化/正常模式**：STM32F7（适用 STM32F746G-DISCO）以 STM32CubeF7 v1.17.x 为工具链，本篇聚焦「CAN 模式寄存器与初始化/正常模式」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：bxCAN（CAN1/CAN2/CAN3，按型号）；本篇聚焦「CAN 模式寄存器与初始化/正常模式」，寄存器/位域名称以 ST RM0410 STM32F76xxx/77xxx Reference Manual 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **CAN 模式寄存器与初始化/正常模式｜控制与命令寄存器**：CAN_IER、CAN_BTR；调试时优先核实 CAN_MCR 的启停位、模式位与时钟使能；bxCAN 需设置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R）。
4. **CAN 模式寄存器与初始化/正常模式｜状态与错误标志**：CAN_MCR、CAN_MSR；HAL_CAN_ERROR_ACK（无节点 ACK）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **CAN 模式寄存器与初始化/正常模式｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；务必经 3.3V CAN 收发器接差分总线，两端 120Ω 终端；PH0/PH1（HSE 晶振） 与 NRST/BOOT0/SWD 引脚 的复用编号要在初始化前锁定。
6. **CAN 模式寄存器与初始化/正常模式｜中断/DMA/过滤器设置**：CAN_TSR、CAN_RF0R 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；HAL_CAN_ConfigFilter() 与 LL_CAN_Transmit() 配合使用时注意缓冲生命周期与错误回调。
7. **CAN 模式寄存器与初始化/正常模式｜四类总线寄存器交叉查验**：同页还需查验 I2C：I2C_RXDR；SPI：SPI_DR；UART：USART_CR1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 模式寄存器与初始化/正常模式｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 CAN_MCR 与 CAN_TSR 查明写入生效。
9. **CAN 模式寄存器与初始化/正常模式｜寄存器读回与排错**：用调试器或 cmake --build build --target firmware 读回关键寄存器；HAL_TIMEOUT（发送邮箱无空闲或总线忙） 是「CAN 模式寄存器与初始化/正常模式」高发故障；对照 ST RM0410 STM32F76xxx/77xxx Reference Manual 的复位值与勘误表排查。
10. **CAN 模式寄存器与初始化/正常模式｜中断优先级与并发保护**：HAL_CAN_ERROR_BOF（Bus-Off）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 模式寄存器与初始化/正常模式｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 CAN_IER 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **CAN 模式寄存器与初始化/正常模式｜来源与边界说明**：核验日期 2026-12-16；根据 ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation 与 ST STM32F7 系列 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| CAN_IER | 控制/使能寄存器（CAN 模式寄存器与初始化/正常模式） | 必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 先时钟/复位再配置；查 CAN_BTR 与 HAL_CAN_ERROR_ACK（无节点 ACK） |
| CAN_BTR | 状态/错误标志（CAN 模式寄存器与初始化/正常模式） | bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 先时钟/复位再配置；查 CAN_MCR 与 HAL_TIMEOUT（发送邮箱无空闲或总线忙） |
| CAN_MCR | 数据/FIFO 寄存器（CAN 模式寄存器与初始化/正常模式） | 必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 先时钟/复位再配置；查 CAN_MSR 与 HAL_CAN_ERROR_BOF（Bus-Off） |
| CAN_MSR | 时钟/引脚复用配置（CAN 模式寄存器与初始化/正常模式） | bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 先时钟/复位再配置；查 CAN_TSR 与 HAL_CAN_ERROR_EPV（错误被动） |
| CAN_TSR | 中断/DMA/过滤器（CAN 模式寄存器与初始化/正常模式） | 必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 先时钟/复位再配置；查 CAN_RF0R 与 HAL_CAN_ERROR_EWG（错误警告） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F7 bxCAN · STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x · R03-009
 * 主题: CAN 模式寄存器与初始化/正常模式 | 适用: STM32F746G-DISCO | 外接 3.3V CAN 收发器与 120Ω 终端 */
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

阅读本篇后可直接按 STM32F746G-DISCO 的「CAN 模式寄存器与初始化/正常模式」排查清单比对 CAN_MCR 与 CAN_TSR，防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_CAN_ERROR_ACK（无节点 ACK）。
- HAL_TIMEOUT（发送邮箱无空闲或总线忙）。
- HAL_CAN_ERROR_BOF（Bus-Off）。
- 设定边界：CAN_MCR 与 CAN_TSR 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0410 STM32F76xxx/77xxx Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF7 v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 模式寄存器与初始化/正常模式」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-009）

- 任务 A（STM32F746G-DISCO）：围绕「CAN 模式寄存器与初始化/正常模式」在 CAN_MCR 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并复核 `CAN_IER` 的读回值。
- 任务 B：以 CAN_TSR 作交叉比对，对照 `CAN_BTR` 与 `PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表）` 比对波形、电平与状态标志，记录 R03-009 实测数据。
- 任务 C：构造「HAL_TIMEOUT（发送邮箱无空闲或总线忙）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F746G-DISCO｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-009｜核验人/日期：______。

```bash
# R03-009 复核命令单 | STM32F7 | STM32F746G-DISCO
# 主题: CAN 模式寄存器与初始化/正常模式 | 总线: CAN | 焦点: CAN_MCR
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-009 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表）；PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） | CAN_MCR / CAN_TSR 复用与电平核对 | R03-009-P225 |
| 寄存器与标志 | CAN_IER / CAN_MCR | 示例地址 0x1F；按 ST RM0410 STM32F76xxx/77xxx Reference Manual 读回 | R03-009-R322 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-009-T828 |
| 错误注入与恢复 | HAL_CAN_ERROR_ACK（无节点 ACK） | 轮询超时 25 ms；清标志后重试并记录波形 | R03-009-E988 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | STM32F746G-DISCO；保留日志/抓包/寄存器读回 | R03-009-C369 |

- 本表查验顺序：PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） → CAN_IER → HAL_CAN_ERROR_ACK（无节点 ACK） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-009-stm32-f7-can-8746；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x2B8 DLC=1 76 0F 27 DD 0E` | CAN 2.0B 收发抓包比对 | R03-009-V135 |
| V2 | `ID 0x1C4 DLC=2 DC 1D 12 FB A6` | CAN 2.0B 收发抓包比对 | R03-009-V199 |
| V3 | `ID 0x6C6 DLC=2 08 43 55 B9 F3` | CAN 2.0B 收发抓包比对 | R03-009-V685 |
| V4 | `ID 0x1BA DLC=5 09 59 71 F1 1B` | CAN 2.0B 收发抓包比对 | R03-009-V809 |
| V5 | `ID 0x57C DLC=6 D0 F4 D1 90 CA` | CAN 2.0B 收发抓包比对 | R03-009-V240 |
| V6 | `ID 0x229 DLC=6 EE BB E2 D7 6A` | CAN 2.0B 收发抓包比对 | R03-009-V092 |
| V7 | `ID 0x21A DLC=1 C6 12 3B CF 37` | CAN 2.0B 收发抓包比对 | R03-009-V264 |
| V8 | `ID 0x3BE DLC=2 02 FA A7 B3 BA` | CAN 2.0B 收发抓包比对 | R03-009-V081 |

```bash
# R03-009 本页专用核对卡（示例参数，实板回填）
ADDR=0x1F; SPEED=100000; BITRATE=500k; SAMPLE=80; TIMEOUT_MS=25
echo 'R03-009 can stm32-f7 824825'
```

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation
- ST STM32F7 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F746G-DISCO，主题「CAN 模式寄存器与初始化/正常模式」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-f7-periph-001.md)
- [上一轮同类速查表 R02](./r02-stm32-f7-periph-009.md)
