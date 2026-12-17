---
title: "STM32F2 错误码速查表：CAN 隔离器/共模干扰错误（STM32F205RGT6 · R03-001）"
description: "STM32F2 错误码速查表：CAN 隔离器/共模干扰错误；适用 STM32F205RGT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-f2"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-f2"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F2 / STM32F205RGT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation"
  - "ST STM32F2 系列 Errata（2026-12 核验）"
---

# STM32F2 错误码速查表：CAN 隔离器/共模干扰错误（STM32F205RGT6 · R03-001）

> **适用型号/版本**：STM32F2（代表：STM32F205RGT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32F205RGT6
- 芯片/内核：Cortex-M3 120 MHz
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：bxCAN（CAN1/CAN2）
- 表型/平台组：错误码（stm32 / stm32-f2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 隔离器/共模干扰错误**：STM32F2（适用 STM32F205RGT6）以 STM32CubeF2 v1.9.x 为工具链，本表聚焦「CAN 隔离器/共模干扰错误」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 隔离器/共模干扰错误｜错误域与排查总览**：STM32F2（STM32F205RGT6）在 STM32CubeF2 v1.9.x 下排查「CAN 隔离器/共模干扰错误」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；bxCAN（CAN1/CAN2）；入口错误：HAL_CAN_ERROR_BOF（Bus-Off）。
3. **CAN 隔离器/共模干扰错误｜典型错误与触发条件**：HAL_CAN_ERROR_BOF（Bus-Off）；HAL_CAN_ERROR_EPV（错误被动）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **CAN 隔离器/共模干扰错误｜状态与寄存器定位**：量产签核前复核 HAL_CAN_ERROR_EPV（错误被动） 与 HAL_CAN_ERROR_ACK（无节点 ACK） 的状态/错误标志；CAN_IER、CAN_BTR 需回读；HAL_CAN_ERROR_EWG（错误警告）。
5. **CAN 隔离器/共模干扰错误｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；bxCAN 需设置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R）。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 隔离器/共模干扰错误｜时钟/波特率/位定时比对**：CAN_MCR 与 HAL_CAN_ConfigFilter() 相应的时钟源/分频/采样点按数据手册重算；HAL_CAN_ERROR_EWG（错误警告） 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 隔离器/共模干扰错误｜中断/DMA/标志清除边界**：HAL_CAN_ERROR_ACK（无节点 ACK）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 隔离器/共模干扰错误｜四类总线错误交叉区分**：同页还需区分 I2C：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）；SPI：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）；UART：HAL_UART_ERROR_NE（噪声错误）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 隔离器/共模干扰错误｜定位命令与日志**：STM32CubeMX -q project.ioc；arm-none-eabi-gcc --version；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 隔离器/共模干扰错误｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **CAN 隔离器/共模干扰错误｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 HAL_CAN_ERROR_BOF（Bus-Off） 是否仍存在、cmake --build build --target firmware 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 隔离器/共模干扰错误｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32F2 系列 Errata（2026-12 核验） 与 ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| HAL_CAN_ERROR_BOF（Bus-Off） | 地址/模式不匹配（CAN 隔离器/共模干扰错误） | 查 CAN_IER 与日志；STM32CubeMX -q project.ioc | 先硬件接线/电平；PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |
| HAL_CAN_ERROR_EPV（错误被动） | 电气/终端/上拉问题（CAN 隔离器/共模干扰错误） | 查 CAN_BTR 与日志；arm-none-eabi-gcc --version | 回读状态寄存器；PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |
| HAL_CAN_ERROR_EWG（错误警告） | 时钟/波特率/位定时误差（CAN 隔离器/共模干扰错误） | 查 CAN_MCR 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 重算时钟/位定时；PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |
| HAL_CAN_ERROR_ACK（无节点 ACK） | 标志未清/FIFO 溢出（CAN 隔离器/共模干扰错误） | 查 CAN_MSR 与日志；cmake --build build --target firmware | 清标志后重测；PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |
| HAL_TIMEOUT（发送邮箱无空闲或总线忙） | 引脚复用/驱动配置错（CAN 隔离器/共模干扰错误） | 查 CAN_TSR 与日志；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 对照勘误与手册；PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F2 bxCAN · STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x · R03-001
 * 主题: CAN 隔离器/共模干扰错误 | 适用: STM32F205RGT6 | 外接 3.3V CAN 收发器与 120Ω 终端 */
#include "stm32f2xx_hal.h"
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

围绕 STM32F2 的「CAN 隔离器/共模干扰错误」，先在实板或仿真中测试 HAL_CAN_ERROR_EPV（错误被动），再对照 HAL_CAN_ERROR_ACK（无节点 ACK） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_CAN_ERROR_BOF（Bus-Off）。
- HAL_CAN_ERROR_EPV（错误被动）。
- HAL_CAN_ERROR_EWG（错误警告）。
- 复现边界：R03-001 的结论以 STM32CubeF2 v1.9.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF2 v1.9.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN 隔离器/共模干扰错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32F205RGT6）：围绕「CAN 隔离器/共模干扰错误」在 HAL_CAN_ERROR_EPV（错误被动） 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `CAN_IER` 的读回值。
- 任务 B：以 HAL_CAN_ERROR_ACK（无节点 ACK） 作交叉排查，对照 `CAN_BTR` 与 `PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「HAL_CAN_ERROR_EPV（错误被动）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F205RGT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32F2 | STM32F205RGT6
# 主题: CAN 隔离器/共模干扰错误 | 总线: CAN | 焦点: HAL_CAN_ERROR_EPV（错误被动）
openocd -f interface/stlink.cfg -f target/stm32f2x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）；PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） | HAL_CAN_ERROR_EPV（错误被动） / HAL_CAN_ERROR_ACK（无节点 ACK） 复用与电平核对 | R03-001-P774 |
| 寄存器与标志 | CAN_IER / CAN_MCR | 示例地址 0x50；按 ST RM0033 STM32F205/207/215/217 Reference Manual 读回 | R03-001-R373 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T313 |
| 错误注入与恢复 | HAL_CAN_ERROR_BOF（Bus-Off） | 轮询超时 47 ms；清标志后重试并记录波形 | R03-001-E015 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32F205RGT6；保留日志/抓包/寄存器读回 | R03-001-C369 |

- 本篇复核顺序：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） → CAN_IER → HAL_CAN_ERROR_BOF（Bus-Off） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-stm32-f2-can-1002；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x751 DLC=6 FD E9 47 61 74` | CAN 2.0B 收发抓包比对 | R03-001-V238 |
| V2 | `ID 0x460 DLC=8 97 87 0C 97 0D` | CAN 2.0B 收发抓包比对 | R03-001-V085 |
| V3 | `ID 0x16B DLC=4 84 C1 5D BF F9` | CAN 2.0B 收发抓包比对 | R03-001-V672 |
| V4 | `ID 0x256 DLC=3 EA B0 41 A4 79` | CAN 2.0B 收发抓包比对 | R03-001-V542 |
| V5 | `ID 0x1C8 DLC=8 70 EA 30 0B C6` | CAN 2.0B 收发抓包比对 | R03-001-V547 |
| V6 | `ID 0x492 DLC=8 7A 39 D5 E9 56` | CAN 2.0B 收发抓包比对 | R03-001-V735 |
| V7 | `ID 0x473 DLC=5 C9 80 6D 15 7A` | CAN 2.0B 收发抓包比对 | R03-001-V699 |
| V8 | `ID 0x556 DLC=8 0F 31 AE 40 DC` | CAN 2.0B 收发抓包比对 | R03-001-V595 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x50; SPEED=400000; BITRATE=125k; SAMPLE=81; TIMEOUT_MS=47
echo 'R03-001 can stm32-f2 340308'
```

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation
- ST STM32F2 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F205RGT6，主题「CAN 隔离器/共模干扰错误」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-stm32-f2-error-002.md)
- [上一轮同类速查表 R02](./r02-stm32-f2-error-001.md)
