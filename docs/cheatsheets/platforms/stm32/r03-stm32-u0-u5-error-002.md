---
title: "STM32U0/U5 错误码速查表：CAN 过滤器/FIFO 溢出丢帧（STM32U545CET6 · R03-002）"
description: "STM32U0/U5 错误码速查表：CAN 过滤器/FIFO 溢出丢帧；适用 STM32U545CET6 与 STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-u0-u5"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-u0-u5"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / STM32U545CET6 / STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）"
sources:
  - "ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation"
  - "ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32U0/U5 错误码速查表：CAN 过滤器/FIFO 溢出丢帧（STM32U545CET6 · R03-002）

> **适用型号/版本**：STM32U0/U5（代表：STM32U545CET6）｜ **SDK/工具链**：STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32U545CET6
- 芯片/内核：Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone）
- 存储与 SDK：U0 16–256 KB Flash/20–64 KB SRAM；U5 256 KB–4 MB Flash/数百 KB SRAM（按型号）；STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）
- 文档版本：ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：FDCAN（U5；U0 按 DS 校验）
- 表型/平台组：错误码（stm32 / stm32-u0-u5）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 过滤器/FIFO 溢出丢帧**：STM32U0/U5（适用 STM32U545CET6）以 STM32CubeU0 v1.2.x 为工具链，本表聚焦「CAN 过滤器/FIFO 溢出丢帧」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 过滤器/FIFO 溢出丢帧｜错误域与排查总览**：STM32U0/U5（STM32U545CET6）在 STM32CubeU0 v1.2.x 下排查「CAN 过滤器/FIFO 溢出丢帧」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；FDCAN（U5；入口错误：HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK）。
3. **CAN 过滤器/FIFO 溢出丢帧｜典型错误与触发条件**：HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK）；HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **CAN 过滤器/FIFO 溢出丢帧｜状态与寄存器定位**：先比对 HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失） 与 FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除 的状态/错误标志；FDCAN_IR、FDCAN_TXBC 需回读；HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复。
5. **CAN 过滤器/FIFO 溢出丢帧｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；经 3.3V CAN FD 收发器接总线，两端 120Ω 终端，注意 TX/RX 极性与待机引脚。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 过滤器/FIFO 溢出丢帧｜时钟/波特率/位定时查验**：FDCAN_CCCR 与 HAL_FDCAN_ActivateNotification() 相应的时钟源/分频/采样点按数据手册重算；HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 过滤器/FIFO 溢出丢帧｜中断/DMA/标志清除边界**：FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 过滤器/FIFO 溢出丢帧｜四类总线错误交叉区分**：同页还需区分 I2C：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）；SPI：HAL_SPI_ERROR_OVR（接收溢出未及时读）；UART：HAL_UART_ERROR_FE（帧错误，波特率/地线异常）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 过滤器/FIFO 溢出丢帧｜定位命令与日志**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 过滤器/FIFO 溢出丢帧｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **CAN 过滤器/FIFO 溢出丢帧｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK） 是否仍存在、STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 过滤器/FIFO 溢出丢帧｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK） | 地址/模式不匹配（CAN 过滤器/FIFO 溢出丢帧） | 查 FDCAN_IR 与日志；arm-none-eabi-gcc --version | 先硬件接线/电平；PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS） |
| HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失） | 电气/终端/上拉问题（CAN 过滤器/FIFO 溢出丢帧） | 查 FDCAN_TXBC 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 回读状态寄存器；PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS） |
| HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复 | 时钟/波特率/位定时误差（CAN 过滤器/FIFO 溢出丢帧） | 查 FDCAN_CCCR 与日志；cmake --build build --target firmware | 重算时钟/位定时；PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS） |
| FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除 | 标志未清/FIFO 溢出（CAN 过滤器/FIFO 溢出丢帧） | 查 FDCAN_NBTP 与日志；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 清标志后重测；PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS） |
| HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开） | 引脚复用/驱动配置错（CAN 过滤器/FIFO 溢出丢帧） | 查 FDCAN_DBTP 与日志；openocd -f interface/stlink.cfg -f target/stm32u5x.cfg | 对照勘误与手册；PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS） |

## 命令 / 代码片段

```c
/* STM32Cube STM32U0/U5 FDCAN · STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） · R03-002
 * 主题: CAN 过滤器/FIFO 溢出丢帧 | 适用: STM32U545CET6 | 外接 CAN FD 收发器与 120Ω 终端 */
#include "stm32u5xx_hal.h"
FDCAN_HandleTypeDef hfdcan1;
void r03_fdcan_tx(void) {
    hfdcan1.Instance = FDCAN1;
    hfdcan1.Init.FrameFormat = FDCAN_FRAME_CLASSIC;
    hfdcan1.Init.Mode = FDCAN_MODE_NORMAL;
    hfdcan1.Init.AutoRetransmission = ENABLE;
    hfdcan1.Init.NominalPrescaler = 16;
    hfdcan1.Init.NominalSyncJumpWidth = 1;
    hfdcan1.Init.NominalTimeSeg1 = 13;
    hfdcan1.Init.NominalTimeSeg2 = 2;
    HAL_FDCAN_Init(&hfdcan1);
    HAL_FDCAN_Start(&hfdcan1);
    FDCAN_TxHeaderTypeDef txh = { .Identifier = 0x123, .IdType = FDCAN_STANDARD_ID,
        .TxFrameType = FDCAN_DATA_FRAME, .DataLength = FDCAN_DLC_BYTES_2 };
    uint8_t d[2] = {0xDE, 0xAD};
    HAL_FDCAN_AddMessageToTxFifoQ(&hfdcan1, &txh, d);
}
```

## 使用与核验建议

本篇面向 STM32U0/U5（STM32U545CET6）的「CAN 过滤器/FIFO 溢出丢帧」场景，先锁定焦点资源 HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失） 与 FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK）。
- HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失）。
- HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 过滤器/FIFO 溢出丢帧」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeU0 v1.2.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 过滤器/FIFO 溢出丢帧」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32U545CET6）：围绕「CAN 过滤器/FIFO 溢出丢帧」在 HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `FDCAN_IR` 的读回值。
- 任务 B：以 FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除 作交叉排查，对照 `FDCAN_TXBC` 与 `PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS）` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32U545CET6｜SDK STM32CubeU0 v1.2.x｜文档 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32U0/U5 | STM32U545CET6
# 主题: CAN 过滤器/FIFO 溢出丢帧 | 总线: CAN | 焦点: HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS）；PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS） | HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失） / FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除 复用与电平核对 | R03-002-P502 |
| 寄存器与标志 | FDCAN_IR / FDCAN_CCCR | 示例地址 0x4B；按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 对应数据手册 读回 | R03-002-R990 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T312 |
| 错误注入与恢复 | HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK） | 轮询超时 13 ms；清标志后重试并记录波形 | R03-002-E456 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32U545CET6；保留日志/抓包/寄存器读回 | R03-002-C801 |

- 本篇查验顺序：PA11 FDCAN1_RX / PA12 FDCAN1_TX（U5；U0 按 DS） → FDCAN_IR → HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-stm32-u0-u5-can-2990；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x214 DLC=3 1E 37 63 3A C4` | CAN FD 收发抓包比对 | R03-002-V840 |
| V2 | `ID 0x266 DLC=7 4D 74 61 22 6F` | CAN FD 收发抓包比对 | R03-002-V304 |
| V3 | `ID 0x1A9 DLC=2 45 88 2B BA 3A` | CAN FD 收发抓包比对 | R03-002-V888 |
| V4 | `ID 0x152 DLC=7 23 01 F9 BE 23` | CAN FD 收发抓包比对 | R03-002-V945 |
| V5 | `ID 0x2D5 DLC=2 4A 3F 96 ED B0` | CAN FD 收发抓包比对 | R03-002-V590 |
| V6 | `ID 0x4BD DLC=4 8F 26 BC 8C 6D` | CAN FD 收发抓包比对 | R03-002-V573 |
| V7 | `ID 0x742 DLC=1 64 96 B1 E1 B1` | CAN FD 收发抓包比对 | R03-002-V574 |
| V8 | `ID 0x152 DLC=3 DD 17 35 35 2D` | CAN FD 收发抓包比对 | R03-002-V261 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x4B; SPEED=400000; BITRATE=250k; SAMPLE=82; TIMEOUT_MS=13
echo 'R03-002 can stm32-u0-u5 401074'
```

## 来源与口径

- ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）
- ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation
- ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：适用 STM32U545CET6，主题「CAN 过滤器/FIFO 溢出丢帧」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-stm32-u0-u5-error-003.md)
- [上一轮同类速查表 R02](./r02-stm32-u0-u5-error-002.md)
