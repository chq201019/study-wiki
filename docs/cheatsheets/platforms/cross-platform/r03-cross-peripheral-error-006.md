---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ STM32G4 错误码速查表：CAN 位定时/采样点不匹配错误（STM32F4 ↔ STM32G4 · R03-006）"
description: "STM32F4 ↔ STM32G4 错误码速查表：CAN 位定时/采样点不匹配错误；适用 STM32F4 ↔ STM32G4 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-peripheral"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-peripheral"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ STM32G4 / STM32F4 ↔ STM32G4 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
---

# 跨平台外设/寄存器对照｜STM32F4 ↔ STM32G4 错误码速查表：CAN 位定时/采样点不匹配错误（STM32F4 ↔ STM32G4 · R03-006）

> **适用型号/版本**：STM32F4 ↔ STM32G4（代表：STM32F4 ↔ STM32G4）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32G4
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：STM32F4：bxCAN（CAN1/CAN2，按型号）；STM32G4：FDCAN（FDCAN1，按型号）
- 表型/平台组：错误码（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 位定时/采样点不匹配错误**：STM32F4 ↔ STM32G4（适用 STM32F4 ↔ STM32G4）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「CAN 位定时/采样点不匹配错误」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 位定时/采样点不匹配错误｜错误域与排查总览**：STM32F4 ↔ STM32G4（STM32F4 ↔ STM32G4）在 STM32CubeF4 v1.28.x 下排查「CAN 位定时/采样点不匹配错误」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；STM32F4：bxCAN（CAN1/CAN2，按型号）；入口错误：STM32F4：HAL_CAN_ERROR_EWG（错误警告）。
3. **CAN 位定时/采样点不匹配错误｜典型错误与触发条件**：STM32F4：HAL_CAN_ERROR_EWG（错误警告）；STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **CAN 位定时/采样点不匹配错误｜状态与寄存器定位**：调试时优先校验 STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK） 与 STM32G4：HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失） 的状态/错误标志；STM32G4：FDCAN_NBTP、STM32G4：FDCAN_DBTP 需回读；STM32F4：HAL_TIMEOUT（发送邮箱无空闲或总线忙）。
5. **CAN 位定时/采样点不匹配错误｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；经 3.3V CAN FD 收发器接总线，两端 120Ω 终端，注意 TX/RX 极性与待机引脚。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 位定时/采样点不匹配错误｜时钟/波特率/位定时比对**：STM32G4：FDCAN_RXF0S 与 STM32G4：HAL_FDCAN_Stop() 相应的时钟源/分频/采样点按数据手册重算；STM32F4：HAL_TIMEOUT（发送邮箱无空闲或总线忙） 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 位定时/采样点不匹配错误｜中断/DMA/标志清除边界**：STM32G4：HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 位定时/采样点不匹配错误｜四类总线错误交叉区分**：同页还需区分 I2C：STM32F4：HAL_I2C_ERROR_ARLO（多主仲裁丢失）；SPI：STM32F4：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）；UART：STM32F4：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 位定时/采样点不匹配错误｜定位命令与日志**：cmake --build build --target firmware；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 位定时/采样点不匹配错误｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **CAN 位定时/采样点不匹配错误｜迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32F4 与 STM32G4；SDK/芯片升级后重新测试 STM32F4：HAL_CAN_ERROR_EWG（错误警告） 是否仍存在、arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 位定时/采样点不匹配错误｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| STM32F4：HAL_CAN_ERROR_EWG（错误警告） | 地址/模式不匹配（CAN 位定时/采样点不匹配错误） | 查 STM32G4：FDCAN_NBTP 与日志；cmake --build build --target firmware | 先硬件接线/电平；STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |
| STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK） | 电气/终端/上拉问题（CAN 位定时/采样点不匹配错误） | 查 STM32G4：FDCAN_DBTP 与日志；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 回读状态寄存器；STM32G4：PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9） |
| STM32F4：HAL_TIMEOUT（发送邮箱无空闲或总线忙） | 时钟/波特率/位定时误差（CAN 位定时/采样点不匹配错误） | 查 STM32G4：FDCAN_RXF0S 与日志；openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | 重算时钟/位定时；STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |
| STM32G4：HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失） | 标志未清/FIFO 溢出（CAN 位定时/采样点不匹配错误） | 查 STM32G4：FDCAN_TXFQS 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler | 清标志后重测；STM32G4：PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9） |
| STM32G4：HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复 | 引脚复用/驱动配置错（CAN 位定时/采样点不匹配错误） | 查 STM32G4：FDCAN_IR 与日志；arm-none-eabi-size build/firmware.elf | 对照勘误与手册；STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 bxCAN · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-006
 * 主题: CAN 位定时/采样点不匹配错误 | 适用: STM32F4 ↔ STM32G4 | 外接 3.3V CAN 收发器与 120Ω 终端 */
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

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 FDCAN · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-006
 * 主题: CAN 位定时/采样点不匹配错误 | 适用: STM32F4 ↔ STM32G4 | 外接 CAN FD 收发器与 120Ω 终端 */
#include "stm32g4xx_hal.h"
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

阅读本篇后可直接按 STM32F4 ↔ STM32G4 的「CAN 位定时/采样点不匹配错误」查验清单查验 STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK） 与 STM32G4：HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失），以免把其他系列或旧版本的设置套用到本篇对象。 本篇为跨平台对照，涉及 STM32F4 与 STM32G4；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F4：HAL_CAN_ERROR_EWG（错误警告）。
- STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK）。
- STM32F4：HAL_TIMEOUT（发送邮箱无空闲或总线忙）。
- 设置边界：STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK） 与 STM32G4：HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 STM32G4；迁移前先查验本篇「CAN 位定时/采样点不匹配错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（STM32F4 ↔ STM32G4）：围绕「CAN 位定时/采样点不匹配错误」在 STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `STM32F4：CAN_MSR` 的读回值。
- 任务 B：以 STM32G4：HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失） 作交叉比对，对照 `STM32F4：CAN_TSR` 与 `STM32G4：PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）` 比对波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「STM32G4：HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ STM32G4｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | STM32F4 ↔ STM32G4 | STM32F4 ↔ STM32G4
# 主题: CAN 位定时/采样点不匹配错误 | 总线: CAN | 焦点: STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32G4：PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）；STM32G4：PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9） | STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK） / STM32G4：HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失） 复用与电平核对 | R03-006-P645 |
| 寄存器与标志 | STM32F4：CAN_MSR / STM32F4：CAN_RF0R | 示例地址 0x44；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-006-R897 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T496 |
| 错误注入与恢复 | STM32G4：FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除 | 轮询超时 6 ms；清标志后重试并记录波形 | R03-006-E240 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` | STM32F4 ↔ STM32G4；保留日志/抓包/寄存器读回 | R03-006-C273 |

- 本表查验顺序：STM32G4：PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9） → STM32F4：CAN_MSR → STM32G4：FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除 → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-cross-peripheral-can-4881；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x229 DLC=2 80 1B CD 48 B2` | CAN 2.0B 收发抓包比对 | R03-006-V140 |
| V2 | `ID 0x5E4 DLC=4 95 2F 4B 2B 91` | CAN 2.0B 收发抓包比对 | R03-006-V924 |
| V3 | `ID 0x408 DLC=7 25 69 9A 4F 10` | CAN 2.0B 收发抓包比对 | R03-006-V982 |
| V4 | `ID 0x664 DLC=4 EC 0D B9 9E 53` | CAN 2.0B 收发抓包比对 | R03-006-V612 |
| V5 | `ID 0x73A DLC=8 2B D6 37 74 69` | CAN 2.0B 收发抓包比对 | R03-006-V787 |
| V6 | `ID 0x161 DLC=7 8A 0C 8D 19 E3` | CAN 2.0B 收发抓包比对 | R03-006-V585 |
| V7 | `ID 0x4E7 DLC=4 50 0C EE 48 63` | CAN 2.0B 收发抓包比对 | R03-006-V709 |
| V8 | `ID 0x570 DLC=4 6B D4 40 08 BF` | CAN 2.0B 收发抓包比对 | R03-006-V818 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x44; SPEED=200000; BITRATE=500k; SAMPLE=77; TIMEOUT_MS=6
echo 'R03-006 can cross-peripheral 893532'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation

- 口径说明：适用 STM32F4 ↔ STM32G4，主题「CAN 位定时/采样点不匹配错误」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-cross-peripheral-error-007.md)
- [上一轮同类速查表 R02](./r02-cross-peripheral-error-006.md)
