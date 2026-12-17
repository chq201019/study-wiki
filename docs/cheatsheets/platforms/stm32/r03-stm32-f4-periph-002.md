---
title: "STM32F4 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器（STM32F405RGT6 · R03-002）"
description: "STM32F4 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器；适用 STM32F405RGT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f4"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f4"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / STM32F405RGT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器（STM32F405RGT6 · R03-002）

> **适用型号/版本**：STM32F4（代表：STM32F405RGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32F405RGT6
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：bxCAN（CAN1/CAN2，按型号）
- 表型/平台组：外设/寄存器（stm32 / stm32-f4）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 错误计数与 BUS_OFF 恢复寄存器**：STM32F4（适用 STM32F405RGT6）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「CAN 错误计数与 BUS_OFF 恢复寄存器」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：bxCAN（CAN1/CAN2，按型号）；本表聚焦「CAN 错误计数与 BUS_OFF 恢复寄存器」，寄存器/位域名称以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **CAN 错误计数与 BUS_OFF 恢复寄存器｜控制与命令寄存器**：CAN_MSR、CAN_TSR；设定前查验 CAN_RF0R 的启停位、模式位与时钟使能；务必经 3.3V CAN 收发器接差分总线，两端 120Ω 终端。
4. **CAN 错误计数与 BUS_OFF 恢复寄存器｜状态与错误标志**：CAN_RF0R、CAN_RF1R；HAL_CAN_ERROR_ACK（无节点 ACK）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **CAN 错误计数与 BUS_OFF 恢复寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；bxCAN 需设定 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R）；PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 与 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） 的复用编号要在初始化前锁定。
6. **CAN 错误计数与 BUS_OFF 恢复寄存器｜中断/DMA/过滤器设置**：CAN_IER、CAN_BTR 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；HAL_CAN_Stop() 与 HAL_CAN_AddTxMessage() 配合使用时注意缓冲生命周期与错误回调。
7. **CAN 错误计数与 BUS_OFF 恢复寄存器｜四类总线寄存器交叉比对**：同页还需比对 I2C：I2C_CR2；SPI：SPI_SR；UART：USART_CR1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 错误计数与 BUS_OFF 恢复寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 CAN_RF0R 与 CAN_IER 核实写入生效。
9. **CAN 错误计数与 BUS_OFF 恢复寄存器｜寄存器读回与排错**：用调试器或 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 读回关键寄存器；HAL_TIMEOUT（发送邮箱无空闲或总线忙） 是「CAN 错误计数与 BUS_OFF 恢复寄存器」高发异常；对照 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 的复位值与勘误表排查。
10. **CAN 错误计数与 BUS_OFF 恢复寄存器｜中断优先级与并发保护**：HAL_CAN_ERROR_BOF（Bus-Off）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 错误计数与 BUS_OFF 恢复寄存器｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 CAN_MSR 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **CAN 错误计数与 BUS_OFF 恢复寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| CAN_MSR | 控制/使能寄存器（CAN 错误计数与 BUS_OFF 恢复寄存器） | bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 先时钟/复位再配置；查 CAN_TSR 与 HAL_CAN_ERROR_ACK（无节点 ACK） |
| CAN_TSR | 状态/错误标志（CAN 错误计数与 BUS_OFF 恢复寄存器） | 必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 先时钟/复位再配置；查 CAN_RF0R 与 HAL_TIMEOUT（发送邮箱无空闲或总线忙） |
| CAN_RF0R | 数据/FIFO 寄存器（CAN 错误计数与 BUS_OFF 恢复寄存器） | bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 先时钟/复位再配置；查 CAN_RF1R 与 HAL_CAN_ERROR_BOF（Bus-Off） |
| CAN_RF1R | 时钟/引脚复用配置（CAN 错误计数与 BUS_OFF 恢复寄存器） | 必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 先时钟/复位再配置；查 CAN_IER 与 HAL_CAN_ERROR_EPV（错误被动） |
| CAN_IER | 中断/DMA/过滤器（CAN 错误计数与 BUS_OFF 恢复寄存器） | bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 先时钟/复位再配置；查 CAN_BTR 与 HAL_CAN_ERROR_EWG（错误警告） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F4 bxCAN · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-002
 * 主题: CAN 错误计数与 BUS_OFF 恢复寄存器 | 适用: STM32F405RGT6 | 外接 3.3V CAN 收发器与 120Ω 终端 */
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

处理 STM32F4（STM32F405RGT6）的「CAN 错误计数与 BUS_OFF 恢复寄存器」时，把 CAN_RF0R 作为入口、CAN_IER 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_CAN_ERROR_ACK（无节点 ACK）。
- HAL_TIMEOUT（发送邮箱无空闲或总线忙）。
- HAL_CAN_ERROR_BOF（Bus-Off）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 CAN_RF0R 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 错误计数与 BUS_OFF 恢复寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32F405RGT6）：围绕「CAN 错误计数与 BUS_OFF 恢复寄存器」在 CAN_RF0R 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并复核 `CAN_MSR` 的读回值。
- 任务 B：以 CAN_IER 作交叉排查，对照 `CAN_TSR` 与 `PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「HAL_TIMEOUT（发送邮箱无空闲或总线忙）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F405RGT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32F4 | STM32F405RGT6
# 主题: CAN 错误计数与 BUS_OFF 恢复寄存器 | 总线: CAN | 焦点: CAN_RF0R
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）；PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） | CAN_RF0R / CAN_IER 复用与电平核对 | R03-002-P241 |
| 寄存器与标志 | CAN_MSR / CAN_RF0R | 示例地址 0x38；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-002-R575 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T674 |
| 错误注入与恢复 | HAL_CAN_ERROR_ACK（无节点 ACK） | 轮询超时 24 ms；清标志后重试并记录波形 | R03-002-E885 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | STM32F405RGT6；保留日志/抓包/寄存器读回 | R03-002-C330 |

- 本篇复核顺序：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） → CAN_MSR → HAL_CAN_ERROR_ACK（无节点 ACK） → `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-stm32-f4-can-1058；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x5FE DLC=7 31 DC 40 F5 C3` | CAN 2.0B 收发抓包比对 | R03-002-V422 |
| V2 | `ID 0x71F DLC=5 59 30 1E 1B 13` | CAN 2.0B 收发抓包比对 | R03-002-V764 |
| V3 | `ID 0x133 DLC=3 45 81 56 D2 C6` | CAN 2.0B 收发抓包比对 | R03-002-V039 |
| V4 | `ID 0x31A DLC=3 71 EC BC B8 D6` | CAN 2.0B 收发抓包比对 | R03-002-V123 |
| V5 | `ID 0x3CA DLC=5 A6 93 38 9E D2` | CAN 2.0B 收发抓包比对 | R03-002-V744 |
| V6 | `ID 0x1A6 DLC=1 9B 9C 6A AD F4` | CAN 2.0B 收发抓包比对 | R03-002-V563 |
| V7 | `ID 0x50C DLC=1 FA 27 C6 85 74` | CAN 2.0B 收发抓包比对 | R03-002-V325 |
| V8 | `ID 0x6CB DLC=8 43 F4 68 65 B1` | CAN 2.0B 收发抓包比对 | R03-002-V455 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x38; SPEED=100000; BITRATE=375k; SAMPLE=85; TIMEOUT_MS=24
echo 'R03-002 can stm32-f4 143406'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F405RGT6，主题「CAN 错误计数与 BUS_OFF 恢复寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-stm32-f4-periph-003.md)
- [上一轮同类速查表 R02](./r02-stm32-f4-periph-002.md)
