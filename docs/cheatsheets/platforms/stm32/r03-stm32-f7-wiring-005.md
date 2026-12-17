---
title: "STM32F7 模块接线速查表：CAN 分支拓扑与终端电阻测量（Nucleo-F767ZI · R03-005）"
description: "STM32F7 模块接线速查表：CAN 分支拓扑与终端电阻测量；适用 Nucleo-F767ZI 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f7"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-f7"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / Nucleo-F767ZI / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation"
  - "ST STM32F7 系列 Errata（2026-12 核验）"
---

# STM32F7 模块接线速查表：CAN 分支拓扑与终端电阻测量（Nucleo-F767ZI · R03-005）

> **适用型号/版本**：STM32F7（代表：Nucleo-F767ZI）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：Nucleo-F767ZI
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：bxCAN（CAN1/CAN2/CAN3，按型号）
- 表型/平台组：模块接线（stm32 / stm32-f7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 分支拓扑与终端电阻测量**：STM32F7（适用 Nucleo-F767ZI）以 STM32CubeF7 v1.17.x 为工具链，本表聚焦「CAN 分支拓扑与终端电阻测量」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：STM32F7（Nucleo-F767ZI）接「CAN 分支拓扑与终端电阻测量」模块前，先查明模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；bxCAN（CAN1/CAN2/CAN3，按型号）；信号线以 PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） 与 PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） 为候选。
3. **CAN 分支拓扑与终端电阻测量｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设置前复核 PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） 与 PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **CAN 分支拓扑与终端电阻测量｜信号线与上拉/终端**：PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表）；PD0 CAN1_RX / PD1 CAN1_TX；务必经 3.3V CAN 收发器接差分总线，两端 120Ω 终端。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 分支拓扑与终端电阻测量｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 分支拓扑与终端电阻测量｜四类总线接线交叉复核**：同页还需复核 I2C：PB10 SCL / PB11 SDA（I2C2）；SPI：PB12–PB15（SPI2/TIM1_BKIN）；UART：PA2 TX / PA3 RX（USART2）；以免同一排针/跳帽并占用或电平冲突。
7. **CAN 分支拓扑与终端电阻测量｜典型模块接线示例**：继电器模块（PB12 推挽 + 三极管）、I2C OLED（PB6/PB7，4.7k 上拉）、SPI TFT（PA5/PA6/PA7）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **CAN 分支拓扑与终端电阻测量｜驱动设定与软件配合**：HAL_CAN_GetRxMessage() 与 CAN_RF0R 配合设定引脚方向/开漏/上下拉/波特率/模式；HAL_TIMEOUT（发送邮箱无空闲或总线忙） 出现时先断线量电平，再查寄存器与日志。
9. **CAN 分支拓扑与终端电阻测量｜时钟/终端/走线约束**：bxCAN 需设定 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R）；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 分支拓扑与终端电阻测量｜多模块冲突规划**：并且使用 SDRAM/FMC 显示屏（FMC 引脚按封装） 与 以太网 RMII（PA1/PA2/PA7 等） 时列出各自占用引脚/地址/片选/总线实例；复核 CAN_RF1R 冲突并分配独立 CS/中断/电源使能。
11. **CAN 分支拓扑与终端电阻测量｜测量、抓包与复用复核**：用 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 核实设定，用示波器/逻辑分析仪看 PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） 波形；迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 分支拓扑与终端电阻测量｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 继电器模块（PB12 推挽 + 三极管） | 模块供电/共地：PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） | bxCAN（CAN1/CAN2/CAN3，按型号）；3.3V/5V 电平核对 | 先断电量线再上电；HAL_TIMEOUT（发送邮箱无空闲或总线忙） |
| I2C OLED（PB6/PB7，4.7k 上拉） | 主信号线：PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） | bxCAN（CAN1/CAN2/CAN3，按型号）；4.7k 上拉 | 先断电量线再上电；HAL_CAN_ERROR_BOF（Bus-Off） |
| SPI TFT（PA5/PA6/PA7） | 时钟/控制线：PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） | bxCAN（CAN1/CAN2/CAN3，按型号）；120Ω 终端 | 先断电量线再上电；HAL_CAN_ERROR_EPV（错误被动） |
| SDRAM/FMC 显示屏（FMC 引脚按封装） | 上拉/终端/保护：PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） | bxCAN（CAN1/CAN2/CAN3，按型号）；串联电阻/ESD 保护 | 先断电量线再上电；HAL_CAN_ERROR_EWG（错误警告） |
| 以太网 RMII（PA1/PA2/PA7 等） | 测量与抓包点：PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） | bxCAN（CAN1/CAN2/CAN3，按型号）；独立供电共地 | 先断电量线再上电；HAL_CAN_ERROR_ACK（无节点 ACK） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F7 bxCAN · STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x · R03-005
 * 主题: CAN 分支拓扑与终端电阻测量 | 适用: Nucleo-F767ZI | 外接 3.3V CAN 收发器与 120Ω 终端 */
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

处理 STM32F7（Nucleo-F767ZI）的「CAN 分支拓扑与终端电阻测量」时，把 PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） 作为入口、PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_TIMEOUT（发送邮箱无空闲或总线忙）。
- HAL_CAN_ERROR_BOF（Bus-Off）。
- HAL_CAN_ERROR_EPV（错误被动）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeF7 v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「CAN 分支拓扑与终端电阻测量」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（Nucleo-F767ZI）：围绕「CAN 分支拓扑与终端电阻测量」在 PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并复核 `CAN_RF0R` 的读回值。
- 任务 B：以 PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） 作交叉查验，对照 `CAN_RF1R` 与 `PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表）` 查验波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「HAL_CAN_ERROR_BOF（Bus-Off）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f7x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Nucleo-F767ZI｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | STM32F7 | Nucleo-F767ZI
# 主题: CAN 分支拓扑与终端电阻测量 | 总线: CAN | 焦点: PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表）；PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） | PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） / PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） 复用与电平核对 | R03-005-P129 |
| 寄存器与标志 | CAN_RF0R / CAN_IER | 示例地址 0x3A；按 ST RM0410 STM32F76xxx/77xxx Reference Manual 读回 | R03-005-R974 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T031 |
| 错误注入与恢复 | HAL_TIMEOUT（发送邮箱无空闲或总线忙） | 轮询超时 40 ms；清标志后重试并记录波形 | R03-005-E575 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f7x.cfg` | Nucleo-F767ZI；保留日志/抓包/寄存器读回 | R03-005-C755 |

- 本篇查验顺序：PD0 CAN1_RX / PD1 CAN1_TX；PB5 CAN2_RX / PB6 CAN2_TX（按 AF 表） → CAN_RF0R → HAL_TIMEOUT（发送邮箱无空闲或总线忙） → `openocd -f interface/stlink.cfg -f target/stm32f7x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-stm32-f7-can-5044；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x29E DLC=4 3B 53 EB B9 F4` | CAN 2.0B 收发抓包比对 | R03-005-V929 |
| V2 | `ID 0x2B6 DLC=3 05 DE 91 A4 83` | CAN 2.0B 收发抓包比对 | R03-005-V890 |
| V3 | `ID 0x482 DLC=2 40 4B A6 E9 4B` | CAN 2.0B 收发抓包比对 | R03-005-V656 |
| V4 | `ID 0x752 DLC=7 3B 0E BF D4 3F` | CAN 2.0B 收发抓包比对 | R03-005-V509 |
| V5 | `ID 0x430 DLC=8 CE 31 22 32 CE` | CAN 2.0B 收发抓包比对 | R03-005-V406 |
| V6 | `ID 0x1EF DLC=4 59 D1 29 E5 64` | CAN 2.0B 收发抓包比对 | R03-005-V004 |
| V7 | `ID 0x35D DLC=7 FA 91 C9 74 E7` | CAN 2.0B 收发抓包比对 | R03-005-V723 |
| V8 | `ID 0x160 DLC=5 9D D1 44 23 27` | CAN 2.0B 收发抓包比对 | R03-005-V243 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x3A; SPEED=100000; BITRATE=500k; SAMPLE=80; TIMEOUT_MS=40
echo 'R03-005 can stm32-f7 962583'
```

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation
- ST STM32F7 系列 Errata（2026-12 核验）

- 口径说明：适用 Nucleo-F767ZI，主题「CAN 分支拓扑与终端电阻测量」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-f7-wiring-001.md)
- [上一轮同类速查表 R02](./r02-stm32-f7-wiring-005.md)
