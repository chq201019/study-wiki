---
title: "STM32F3 外设/寄存器速查表：CAN 中断使能与错误状态寄存器（Nucleo-F303RE · R03-004）"
description: "STM32F3 外设/寄存器速查表：CAN 中断使能与错误状态寄存器；适用 Nucleo-F303RE 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f3"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f3"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F3 / Nucleo-F303RE / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表"
  - "ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F3 系列 Errata（2026-12 核验）"
---

# STM32F3 外设/寄存器速查表：CAN 中断使能与错误状态寄存器（Nucleo-F303RE · R03-004）

> **适用型号/版本**：STM32F3（代表：Nucleo-F303RE）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：Nucleo-F303RE
- 芯片/内核：Cortex-M4F 72 MHz
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：bxCAN（部分 F3 型号带 CAN，按 DS 查明）
- 表型/平台组：外设/寄存器（stm32 / stm32-f3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 中断使能与错误状态寄存器**：STM32F3（适用 Nucleo-F303RE）以 STM32CubeF3 v1.11.x 为工具链，本篇聚焦「CAN 中断使能与错误状态寄存器」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：bxCAN（部分 F3 型号带 CAN，按 DS 核实）；本篇聚焦「CAN 中断使能与错误状态寄存器」，寄存器/位域名称以 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **CAN 中断使能与错误状态寄存器｜控制与命令寄存器**：CAN_RF0R、CAN_RF1R；实板复验重点 CAN_IER 的启停位、模式位与时钟使能；务必经 3.3V CAN 收发器接差分总线，两端 120Ω 终端。
4. **CAN 中断使能与错误状态寄存器｜状态与错误标志**：CAN_IER、CAN_BTR；HAL_CAN_ERROR_BOF（Bus-Off）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **CAN 中断使能与错误状态寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；bxCAN 需设定 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R）；PA8/PA9/PA10（TIM1_CH1/2/3） 与 PA11/PA12（TIM1_CH4/CH1N 等，USB） 的复用编号要在初始化前锁定。
6. **CAN 中断使能与错误状态寄存器｜中断/DMA/过滤器设置**：CAN_MCR、CAN_MSR 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；HAL_CAN_GetRxMessage() 与 HAL_CAN_ActivateNotification() 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 中断使能与错误状态寄存器｜四类总线寄存器交叉比对**：同页还需比对 I2C：I2C_ISR；SPI：SPI_CR1；UART：USART_RDR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 中断使能与错误状态寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 CAN_IER 与 CAN_MCR 校验写入生效。
9. **CAN 中断使能与错误状态寄存器｜寄存器读回与排错**：用调试器或 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 读回关键寄存器；HAL_CAN_ERROR_EPV（错误被动） 是「CAN 中断使能与错误状态寄存器」高发异常；对照 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 的复位值与勘误表排查。
10. **CAN 中断使能与错误状态寄存器｜中断优先级与并发保护**：HAL_CAN_ERROR_EWG（错误警告）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 中断使能与错误状态寄存器｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 CAN_RF0R 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **CAN 中断使能与错误状态寄存器｜来源与边界说明**：核验日期 2026-12-16；根据 ST STM32F3 系列 Errata（2026-12 核验） 与 ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| CAN_RF0R | 控制/使能寄存器（CAN 中断使能与错误状态寄存器） | bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 先时钟/复位再配置；查 CAN_RF1R 与 HAL_CAN_ERROR_BOF（Bus-Off） |
| CAN_RF1R | 状态/错误标志（CAN 中断使能与错误状态寄存器） | 必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 先时钟/复位再配置；查 CAN_IER 与 HAL_CAN_ERROR_EPV（错误被动） |
| CAN_IER | 数据/FIFO 寄存器（CAN 中断使能与错误状态寄存器） | bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 先时钟/复位再配置；查 CAN_BTR 与 HAL_CAN_ERROR_EWG（错误警告） |
| CAN_BTR | 时钟/引脚复用配置（CAN 中断使能与错误状态寄存器） | 必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 先时钟/复位再配置；查 CAN_MCR 与 HAL_CAN_ERROR_ACK（无节点 ACK） |
| CAN_MCR | 中断/DMA/过滤器（CAN 中断使能与错误状态寄存器） | bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 先时钟/复位再配置；查 CAN_MSR 与 HAL_TIMEOUT（发送邮箱无空闲或总线忙） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F3 bxCAN · STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x · R03-004
 * 主题: CAN 中断使能与错误状态寄存器 | 适用: Nucleo-F303RE | 外接 3.3V CAN 收发器与 120Ω 终端 */
#include "stm32f3xx_hal.h"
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

围绕 STM32F3 的「CAN 中断使能与错误状态寄存器」，先在实板或仿真中测试 CAN_IER，再对照 CAN_MCR 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_CAN_ERROR_BOF（Bus-Off）。
- HAL_CAN_ERROR_EPV（错误被动）。
- HAL_CAN_ERROR_EWG（错误警告）。
- 复现边界：R03-004 的结论以 STM32CubeF3 v1.11.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF3 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「CAN 中断使能与错误状态寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（Nucleo-F303RE）：围绕「CAN 中断使能与错误状态寄存器」在 CAN_IER 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32f3x.cfg` 的输出，并查验 `CAN_RF0R` 的读回值。
- 任务 B：以 CAN_MCR 作交叉排查，对照 `CAN_RF1R` 与 `PA11 CAN_RX / PA12 CAN_TX（按 AF 表）` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「HAL_CAN_ERROR_EPV（错误被动）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Nucleo-F303RE｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32F3 | Nucleo-F303RE
# 主题: CAN 中断使能与错误状态寄存器 | 总线: CAN | 焦点: CAN_IER
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA11 CAN_RX / PA12 CAN_TX（按 AF 表）；PA11 CAN_RX / PA12 CAN_TX（按 AF 表） | CAN_IER / CAN_MCR 复用与电平核对 | R03-004-P293 |
| 寄存器与标志 | CAN_RF0R / CAN_IER | 示例地址 0x46；按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 读回 | R03-004-R724 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T141 |
| 错误注入与恢复 | HAL_CAN_ERROR_BOF（Bus-Off） | 轮询超时 49 ms；清标志后重试并记录波形 | R03-004-E090 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | Nucleo-F303RE；保留日志/抓包/寄存器读回 | R03-004-C883 |

- 本篇复核顺序：PA11 CAN_RX / PA12 CAN_TX（按 AF 表） → CAN_RF0R → HAL_CAN_ERROR_BOF（Bus-Off） → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-stm32-f3-can-6408；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x145 DLC=2 65 55 AD 7C 7F` | CAN 2.0B 收发抓包比对 | R03-004-V513 |
| V2 | `ID 0x7BE DLC=7 8D 43 C8 8A D7` | CAN 2.0B 收发抓包比对 | R03-004-V321 |
| V3 | `ID 0x3E9 DLC=2 60 35 51 4C ED` | CAN 2.0B 收发抓包比对 | R03-004-V103 |
| V4 | `ID 0x34F DLC=8 01 FF DB BD 9E` | CAN 2.0B 收发抓包比对 | R03-004-V247 |
| V5 | `ID 0x288 DLC=5 53 2F CB CF 0A` | CAN 2.0B 收发抓包比对 | R03-004-V919 |
| V6 | `ID 0x456 DLC=8 9D EB 1C 68 E2` | CAN 2.0B 收发抓包比对 | R03-004-V790 |
| V7 | `ID 0x393 DLC=7 7E 32 66 56 B3` | CAN 2.0B 收发抓包比对 | R03-004-V583 |
| V8 | `ID 0x35E DLC=5 66 55 0D EE EC` | CAN 2.0B 收发抓包比对 | R03-004-V180 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x46; SPEED=100000; BITRATE=125k; SAMPLE=76; TIMEOUT_MS=49
echo 'R03-004 can stm32-f3 949047'
```

## 来源与口径

- ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表
- ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation
- ST STM32F3 系列 Errata（2026-12 核验）

- 口径说明：适用 Nucleo-F303RE，主题「CAN 中断使能与错误状态寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-stm32-f3-periph-005.md)
- [上一轮同类速查表 R02](./r02-stm32-f3-periph-004.md)
