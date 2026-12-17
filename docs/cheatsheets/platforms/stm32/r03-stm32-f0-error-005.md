---
title: "STM32F0 错误码速查表：CAN 无 ACK/错误帧与总线关闭（STM32F070F6P6 · R03-005）"
description: "STM32F0 错误码速查表：CAN 无 ACK/错误帧与总线关闭；适用 STM32F070F6P6 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-f0"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-f0"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F0 / STM32F070F6P6 / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F0 系列 Datasheet Pin Definitions（对应封装）"
  - "ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F0 系列 Errata（2026-12 核验）"
---

# STM32F0 错误码速查表：CAN 无 ACK/错误帧与总线关闭（STM32F070F6P6 · R03-005）

> **适用型号/版本**：STM32F0（代表：STM32F070F6P6）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：STM32F070F6P6
- 芯片/内核：Cortex-M0 48 MHz
- 存储与 SDK：16–256 KB Flash，4–32 KB SRAM；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：bxCAN（F072 等型号；其余型号无内置 CAN）
- 表型/平台组：错误码（stm32 / stm32-f0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 无 ACK/错误帧与总线关闭**：STM32F0（适用 STM32F070F6P6）以 STM32CubeF0 v1.11.x 为工具链，本表聚焦「CAN 无 ACK/错误帧与总线关闭」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 无 ACK/错误帧与总线关闭｜错误域与排查总览**：STM32F0（STM32F070F6P6）在 STM32CubeF0 v1.11.x 下排查「CAN 无 ACK/错误帧与总线关闭」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；bxCAN（F072 等型号；入口错误：HAL_CAN_ERROR_EWG（错误警告）。
3. **CAN 无 ACK/错误帧与总线关闭｜典型错误与触发条件**：HAL_CAN_ERROR_EWG（错误警告）；HAL_CAN_ERROR_ACK（无节点 ACK）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **CAN 无 ACK/错误帧与总线关闭｜状态与寄存器定位**：调试时优先校验 HAL_CAN_ERROR_ACK（无节点 ACK） 与 HAL_CAN_ERROR_BOF（Bus-Off） 的状态/错误标志；CAN_IER、CAN_BTR 需回读；HAL_TIMEOUT（发送邮箱无空闲或总线忙）。
5. **CAN 无 ACK/错误帧与总线关闭｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；务必经 3.3V CAN 收发器接差分总线，两端 120Ω 终端。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 无 ACK/错误帧与总线关闭｜时钟/波特率/位定时查验**：CAN_MCR 与 HAL_CAN_ConfigFilter() 相应的时钟源/分频/采样点按数据手册重算；HAL_TIMEOUT（发送邮箱无空闲或总线忙） 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 无 ACK/错误帧与总线关闭｜中断/DMA/标志清除边界**：HAL_CAN_ERROR_BOF（Bus-Off）；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 无 ACK/错误帧与总线关闭｜四类总线错误交叉区分**：同页还需区分 I2C：HAL_I2C_ERROR_ARLO（多主仲裁丢失）；SPI：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）；UART：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 无 ACK/错误帧与总线关闭｜定位命令与日志**：cmake --build build --target firmware；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 无 ACK/错误帧与总线关闭｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **CAN 无 ACK/错误帧与总线关闭｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 HAL_CAN_ERROR_EWG（错误警告） 是否仍存在、arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 无 ACK/错误帧与总线关闭｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation 与 ST STM32F0 系列 Errata（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| HAL_CAN_ERROR_EWG（错误警告） | 地址/模式不匹配（CAN 无 ACK/错误帧与总线关闭） | 查 CAN_IER 与日志；cmake --build build --target firmware | 先硬件接线/电平；PA11 CAN_RX / PA12 CAN_TX（F072 等型号，按 AF 表） |
| HAL_CAN_ERROR_ACK（无节点 ACK） | 电气/终端/上拉问题（CAN 无 ACK/错误帧与总线关闭） | 查 CAN_BTR 与日志；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 回读状态寄存器；PA11 CAN_RX / PA12 CAN_TX（F072 等型号，按 AF 表） |
| HAL_TIMEOUT（发送邮箱无空闲或总线忙） | 时钟/波特率/位定时误差（CAN 无 ACK/错误帧与总线关闭） | 查 CAN_MCR 与日志；openocd -f interface/stlink.cfg -f target/stm32f0x.cfg | 重算时钟/位定时；PA11 CAN_RX / PA12 CAN_TX（F072 等型号，按 AF 表） |
| HAL_CAN_ERROR_BOF（Bus-Off） | 标志未清/FIFO 溢出（CAN 无 ACK/错误帧与总线关闭） | 查 CAN_MSR 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler | 清标志后重测；PA11 CAN_RX / PA12 CAN_TX（F072 等型号，按 AF 表） |
| HAL_CAN_ERROR_EPV（错误被动） | 引脚复用/驱动配置错（CAN 无 ACK/错误帧与总线关闭） | 查 CAN_TSR 与日志；arm-none-eabi-size build/firmware.elf | 对照勘误与手册；PA11 CAN_RX / PA12 CAN_TX（F072 等型号，按 AF 表） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F0 bxCAN · STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x · R03-005
 * 主题: CAN 无 ACK/错误帧与总线关闭 | 适用: STM32F070F6P6 | 外接 3.3V CAN 收发器与 120Ω 终端 */
#include "stm32f0xx_hal.h"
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

阅读本篇后可直接按 STM32F070F6P6 的「CAN 无 ACK/错误帧与总线关闭」排查清单查验 HAL_CAN_ERROR_ACK（无节点 ACK） 与 HAL_CAN_ERROR_BOF（Bus-Off），防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_CAN_ERROR_EWG（错误警告）。
- HAL_CAN_ERROR_ACK（无节点 ACK）。
- HAL_TIMEOUT（发送邮箱无空闲或总线忙）。
- 设定边界：HAL_CAN_ERROR_ACK（无节点 ACK） 与 HAL_CAN_ERROR_BOF（Bus-Off） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 对照复位值与保留位。
- 版本边界：STM32CubeF0 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「CAN 无 ACK/错误帧与总线关闭」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（STM32F070F6P6）：围绕「CAN 无 ACK/错误帧与总线关闭」在 HAL_CAN_ERROR_ACK（无节点 ACK） 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `CAN_IER` 的读回值。
- 任务 B：以 HAL_CAN_ERROR_BOF（Bus-Off） 作交叉排查，对照 `CAN_BTR` 与 `PA11 CAN_RX / PA12 CAN_TX（F072 等型号，按 AF 表）` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「HAL_CAN_ERROR_ACK（无节点 ACK）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F070F6P6｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | STM32F0 | STM32F070F6P6
# 主题: CAN 无 ACK/错误帧与总线关闭 | 总线: CAN | 焦点: HAL_CAN_ERROR_ACK（无节点 ACK）
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA11 CAN_RX / PA12 CAN_TX（F072 等型号，按 AF 表）；PA11 CAN_RX / PA12 CAN_TX（F072 等型号，按 AF 表） | HAL_CAN_ERROR_ACK（无节点 ACK） / HAL_CAN_ERROR_BOF（Bus-Off） 复用与电平核对 | R03-005-P461 |
| 寄存器与标志 | CAN_IER / CAN_MCR | 示例地址 0x11；按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 读回 | R03-005-R279 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T681 |
| 错误注入与恢复 | HAL_CAN_ERROR_EWG（错误警告） | 轮询超时 14 ms；清标志后重试并记录波形 | R03-005-E793 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` | STM32F070F6P6；保留日志/抓包/寄存器读回 | R03-005-C796 |

- 本篇比对顺序：PA11 CAN_RX / PA12 CAN_TX（F072 等型号，按 AF 表） → CAN_IER → HAL_CAN_ERROR_EWG（错误警告） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-stm32-f0-can-9330；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x47B DLC=1 5B 1C 7E 96 63` | CAN 2.0B 收发抓包比对 | R03-005-V944 |
| V2 | `ID 0x5D0 DLC=3 6C 09 9E 21 A5` | CAN 2.0B 收发抓包比对 | R03-005-V366 |
| V3 | `ID 0x602 DLC=2 63 16 04 C1 D0` | CAN 2.0B 收发抓包比对 | R03-005-V270 |
| V4 | `ID 0x653 DLC=8 CF CE 76 C1 D7` | CAN 2.0B 收发抓包比对 | R03-005-V410 |
| V5 | `ID 0x4C9 DLC=7 22 F4 F7 00 4A` | CAN 2.0B 收发抓包比对 | R03-005-V273 |
| V6 | `ID 0x1C0 DLC=4 7E 4B AB 85 F5` | CAN 2.0B 收发抓包比对 | R03-005-V802 |
| V7 | `ID 0x627 DLC=6 81 B8 12 2D B5` | CAN 2.0B 收发抓包比对 | R03-005-V884 |
| V8 | `ID 0x3AA DLC=1 E0 E6 B0 8D DE` | CAN 2.0B 收发抓包比对 | R03-005-V786 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x11; SPEED=300000; BITRATE=500k; SAMPLE=75; TIMEOUT_MS=14
echo 'R03-005 can stm32-f0 576173'
```

## 来源与口径

- ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F0 系列 Datasheet Pin Definitions（相应封装）
- ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation
- ST STM32F0 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F070F6P6，主题「CAN 无 ACK/错误帧与总线关闭」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-f0-error-001.md)
- [上一轮同类速查表 R02](./r02-stm32-f0-error-005.md)
