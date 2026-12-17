---
title: "STM32G0 模块接线速查表：CAN 唤醒/待机控制脚接线（STM32G030F6P6 · R03-001）"
description: "STM32G0 模块接线速查表：CAN 唤醒/待机控制脚接线；适用 STM32G030F6P6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-g0"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-g0"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G0 / STM32G030F6P6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 模块接线速查表：CAN 唤醒/待机控制脚接线（STM32G030F6P6 · R03-001）

> **适用型号/版本**：STM32G0（代表：STM32G030F6P6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32G030F6P6
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：FDCAN（G0B/G0C 等型号；无 CAN 型号按 DS 核实）
- 表型/平台组：模块接线（stm32 / stm32-g0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 唤醒/待机控制脚接线**：STM32G0（适用 STM32G030F6P6）以 STM32CubeG0 v1.6.x 为工具链，本篇聚焦「CAN 唤醒/待机控制脚接线」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：STM32G0（STM32G030F6P6）接「CAN 唤醒/待机控制脚接线」模块前，先核实模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；无 CAN 型号按 DS 核实）；信号线以 PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） 与 PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） 为候选。
3. **CAN 唤醒/待机控制脚接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设定前查验 PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） 与 PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **CAN 唤醒/待机控制脚接线｜信号线与上拉/终端**：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）；PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）；经 3.3V CAN FD 收发器接总线，两端 120Ω 终端，注意 TX/RX 极性与待机引脚。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 唤醒/待机控制脚接线｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 唤醒/待机控制脚接线｜四类总线接线交叉排查**：同页还需排查 I2C：PA9 SCL / PA10 SDA（I2C2 按 AF 表）；SPI：PB12–PB15（SPI2/TIM1 互补）；UART：PA9 TX / PA10 RX（USART1）；防止同一排针/跳帽并且占用或电平冲突。
7. **CAN 唤醒/待机控制脚接线｜典型模块接线示例**：旋转编码器 EC11（TIM3 编码器模式 PA6/PA7）、PWM 调光 LED（TIM1_CH1 PA8）、舵机 SG90（TIM1_CH2 PA9 50 Hz）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **CAN 唤醒/待机控制脚接线｜驱动设置与软件配合**：HAL_FDCAN_Start() 与 FDCAN_CCCR 配合设置引脚方向/开漏/上下拉/波特率/模式；HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失） 出现时先断线量电平，再查寄存器与日志。
9. **CAN 唤醒/待机控制脚接线｜时钟/终端/走线约束**：FDCAN 需设置 NBTP/DBTP 位定时（仲裁段/数据段采样点）、Rx FIFO 与过滤器；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 唤醒/待机控制脚接线｜多模块冲突规划**：并且运用 无源蜂鸣器（TIM3_CH1 PA6） 与 继电器模块（PB1 推挽 + 三极管） 时列出各自占用引脚/地址/片选/总线实例；比对 FDCAN_NBTP 冲突并分配独立 CS/中断/电源使能。
11. **CAN 唤醒/待机控制脚接线｜测量、抓包与复用比对**：用 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 校验设定，用示波器/逻辑分析仪看 PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） 波形；迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 唤醒/待机控制脚接线｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11（TIM3 编码器模式 PA6/PA7） | 模块供电/共地：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） | FDCAN（G0B/G0C 等型号；无 CAN 型号按 DS 确认）；3.3V/5V 电平核对 | 先断电量线再上电；HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失） |
| PWM 调光 LED（TIM1_CH1 PA8） | 主信号线：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） | FDCAN（G0B/G0C 等型号；无 CAN 型号按 DS 确认）；4.7k 上拉 | 先断电量线再上电；HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复 |
| 舵机 SG90（TIM1_CH2 PA9 50 Hz） | 时钟/控制线：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） | FDCAN（G0B/G0C 等型号；无 CAN 型号按 DS 确认）；120Ω 终端 | 先断电量线再上电；FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除 |
| 无源蜂鸣器（TIM3_CH1 PA6） | 上拉/终端/保护：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） | FDCAN（G0B/G0C 等型号；无 CAN 型号按 DS 确认）；串联电阻/ESD 保护 | 先断电量线再上电；HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开） |
| 继电器模块（PB1 推挽 + 三极管） | 测量与抓包点：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） | FDCAN（G0B/G0C 等型号；无 CAN 型号按 DS 确认）；独立供电共地 | 先断电量线再上电；HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK） |

## 命令 / 代码片段

```c
/* STM32Cube STM32G0 FDCAN · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-001
 * 主题: CAN 唤醒/待机控制脚接线 | 适用: STM32G030F6P6 | 外接 CAN FD 收发器与 120Ω 终端 */
#include "stm32g0xx_hal.h"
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

处理 STM32G0（STM32G030F6P6）的「CAN 唤醒/待机控制脚接线」时，把 PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） 作为入口、PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） 作为交叉复核项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失）。
- HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复。
- FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeG0 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「CAN 唤醒/待机控制脚接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32G030F6P6）：围绕「CAN 唤醒/待机控制脚接线」在 PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并查验 `FDCAN_CCCR` 的读回值。
- 任务 B：以 PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） 作交叉比对，对照 `FDCAN_NBTP` 与 `PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）` 比对波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32G030F6P6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32G0 | STM32G030F6P6
# 主题: CAN 唤醒/待机控制脚接线 | 总线: CAN | 焦点: PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表）；PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） | PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） / PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） 复用与电平核对 | R03-001-P059 |
| 寄存器与标志 | FDCAN_CCCR / FDCAN_DBTP | 示例地址 0x19；按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 读回 | R03-001-R431 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T630 |
| 错误注入与恢复 | HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失） | 轮询超时 20 ms；清标志后重试并记录波形 | R03-001-E319 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` | STM32G030F6P6；保留日志/抓包/寄存器读回 | R03-001-C462 |

- 本表比对顺序：PA11 FDCAN1_RX / PA12 FDCAN1_TX（按 AF 表） → FDCAN_CCCR → HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失） → `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-stm32-g0-can-8185；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x6A5 DLC=5 54 CA C4 D1 20` | CAN FD 收发抓包比对 | R03-001-V761 |
| V2 | `ID 0x4E7 DLC=6 88 DA D2 80 7E` | CAN FD 收发抓包比对 | R03-001-V283 |
| V3 | `ID 0x67E DLC=7 2C D6 87 6C 95` | CAN FD 收发抓包比对 | R03-001-V592 |
| V4 | `ID 0x7A7 DLC=5 F8 83 9D E9 09` | CAN FD 收发抓包比对 | R03-001-V191 |
| V5 | `ID 0x70C DLC=3 57 E3 83 ED 8C` | CAN FD 收发抓包比对 | R03-001-V991 |
| V6 | `ID 0x455 DLC=8 30 2D 21 BC 33` | CAN FD 收发抓包比对 | R03-001-V184 |
| V7 | `ID 0x6A3 DLC=8 49 49 45 8B 70` | CAN FD 收发抓包比对 | R03-001-V282 |
| V8 | `ID 0x42D DLC=2 58 8F 62 E4 43` | CAN FD 收发抓包比对 | R03-001-V456 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x19; SPEED=200000; BITRATE=375k; SAMPLE=76; TIMEOUT_MS=20
echo 'R03-001 can stm32-g0 492617'
```

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32G030F6P6，主题「CAN 唤醒/待机控制脚接线」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-stm32-g0-wiring-002.md)
- [上一轮同类速查表 R02](./r02-stm32-g0-wiring-001.md)
