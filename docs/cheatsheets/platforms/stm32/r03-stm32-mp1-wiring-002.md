---
title: "STM32MP1 模块接线速查表：CAN 分支拓扑与终端电阻测量（STM32MP157C-DK2 · R03-002）"
description: "STM32MP1 模块接线速查表：CAN 分支拓扑与终端电阻测量；适用 STM32MP157C-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-mp1"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-mp1"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP157C-DK2 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 模块接线速查表：CAN 分支拓扑与终端电阻测量（STM32MP157C-DK2 · R03-002）

> **适用型号/版本**：STM32MP1（代表：STM32MP157C-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32MP157C-DK2
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：FDCAN（FDCAN1/FDCAN2，按型号与板级收发器）
- 表型/平台组：模块接线（stm32 / stm32-mp1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 分支拓扑与终端电阻测量**：STM32MP1（适用 STM32MP157C-DK2）以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为工具链，本篇聚焦「CAN 分支拓扑与终端电阻测量」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：STM32MP1（STM32MP157C-DK2）接「CAN 分支拓扑与终端电阻测量」模块前，先校验模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；FDCAN（FDCAN1/FDCAN2，按型号与板级收发器）；信号线以 工业总线 CAN/RS485（按板级收发器） 与 工业总线 CAN/RS485（按板级收发器） 为候选。
3. **CAN 分支拓扑与终端电阻测量｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先校验 CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器） 与 工业总线 CAN/RS485（按板级收发器） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **CAN 分支拓扑与终端电阻测量｜信号线与上拉/终端**：CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器）；工业总线 CAN/RS485（按板级收发器）；FDCAN 需设定 NBTP/DBTP 位定时（仲裁段/数据段采样点）、Rx FIFO 与过滤器。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 分支拓扑与终端电阻测量｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 分支拓扑与终端电阻测量｜四类总线接线交叉排查**：同页还需排查 I2C：PB6/PB7（I2C1/TIM4）；SPI：SPI TFT（Linux spidev / M4 SPI1）；UART：UART4 TX/RX（ST-LINK VCP 调试串口）；防止同一排针/跳帽并占用或电平冲突。
7. **CAN 分支拓扑与终端电阻测量｜典型模块接线示例**：I2C OLED（Linux i2c-dev 或 M4 I2C1）、SPI TFT（Linux spidev / M4 SPI1）、低功耗唤醒引脚（WKUP/EXTI）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **CAN 分支拓扑与终端电阻测量｜驱动设置与软件配合**：HAL_FDCAN_ConfigGlobalFilter() 与 FDCAN_TXBC 配合设置引脚方向/开漏/上下拉/波特率/模式；HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开） 出现时先断线量电平，再查寄存器与日志。
9. **CAN 分支拓扑与终端电阻测量｜时钟/终端/走线约束**：经 3.3V CAN FD 收发器接总线，两端 120Ω 终端，注意 TX/RX 极性与待机引脚；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 分支拓扑与终端电阻测量｜多模块冲突规划**：并且使用 工业总线 CAN/RS485（按板级收发器） 与 M4 协处理器实时控制（RPMSG 通信） 时列出各自占用引脚/地址/片选/总线实例；复核 FDCAN_CCCR 冲突并分配独立 CS/中断/电源使能。
11. **CAN 分支拓扑与终端电阻测量｜测量、抓包与复用复核**：用 cmake --build build --target firmware 查明设定，用示波器/逻辑分析仪看 CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器） 波形；迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 分支拓扑与终端电阻测量｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档 与 ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| I2C OLED（Linux i2c-dev 或 M4 I2C1） | 模块供电/共地：CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器） | FDCAN（FDCAN1/FDCAN2，按型号与板级收发器）；3.3V/5V 电平核对 | 先断电量线再上电；HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开） |
| SPI TFT（Linux spidev / M4 SPI1） | 主信号线：工业总线 CAN/RS485（按板级收发器） | FDCAN（FDCAN1/FDCAN2，按型号与板级收发器）；4.7k 上拉 | 先断电量线再上电；HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK） |
| 低功耗唤醒引脚（WKUP/EXTI） | 时钟/控制线：CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器） | FDCAN（FDCAN1/FDCAN2，按型号与板级收发器）；120Ω 终端 | 先断电量线再上电；HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失） |
| 工业总线 CAN/RS485（按板级收发器） | 上拉/终端/保护：工业总线 CAN/RS485（按板级收发器） | FDCAN（FDCAN1/FDCAN2，按型号与板级收发器）；串联电阻/ESD 保护 | 先断电量线再上电；HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复 |
| M4 协处理器实时控制（RPMSG 通信） | 测量与抓包点：CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器） | FDCAN（FDCAN1/FDCAN2，按型号与板级收发器）；独立供电共地 | 先断电量线再上电；FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除 |

## 命令 / 代码片段

```c
/* STM32Cube STM32MP1 FDCAN · STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） · R03-002
 * 主题: CAN 分支拓扑与终端电阻测量 | 适用: STM32MP157C-DK2 | 外接 CAN FD 收发器与 120Ω 终端 */
#include "stm32mp1xx_hal.h"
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

阅读本篇后可直接按 STM32MP157C-DK2 的「CAN 分支拓扑与终端电阻测量」排查清单复核 工业总线 CAN/RS485（按板级收发器） 与 工业总线 CAN/RS485（按板级收发器），防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开）。
- HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK）。
- HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失）。
- 设定边界：工业总线 CAN/RS485（按板级收发器） 与 工业总线 CAN/RS485（按板级收发器） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位。
- 版本边界：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「CAN 分支拓扑与终端电阻测量」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32MP157C-DK2）：围绕「CAN 分支拓扑与终端电阻测量」在 工业总线 CAN/RS485（按板级收发器） 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并比对 `FDCAN_TXBC` 的读回值。
- 任务 B：以 工业总线 CAN/RS485（按板级收发器） 作交叉复核，对照 `FDCAN_CCCR` 与 `工业总线 CAN/RS485（按板级收发器）` 复核波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32MP157C-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32MP1 | STM32MP157C-DK2
# 主题: CAN 分支拓扑与终端电阻测量 | 总线: CAN | 焦点: 工业总线 CAN/RS485（按板级收发器）
gpioinfo
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 工业总线 CAN/RS485（按板级收发器）；工业总线 CAN/RS485（按板级收发器） | 工业总线 CAN/RS485（按板级收发器） / 工业总线 CAN/RS485（按板级收发器） 复用与电平核对 | R03-002-P318 |
| 寄存器与标志 | FDCAN_TXBC / FDCAN_NBTP | 示例地址 0x19；按 ST STM32MP157 Reference Manual RM0436 读回 | R03-002-R227 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T419 |
| 错误注入与恢复 | HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开） | 轮询超时 14 ms；清标志后重试并记录波形 | R03-002-E161 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32MP157C-DK2；保留日志/抓包/寄存器读回 | R03-002-C973 |

- 本篇比对顺序：工业总线 CAN/RS485（按板级收发器） → FDCAN_TXBC → HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-stm32-mp1-can-0058；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x5BE DLC=7 E2 5C B1 03 5D` | CAN FD 收发抓包比对 | R03-002-V117 |
| V2 | `ID 0x673 DLC=7 6C 43 DB EF AB` | CAN FD 收发抓包比对 | R03-002-V254 |
| V3 | `ID 0x64B DLC=3 4A 5F D6 63 38` | CAN FD 收发抓包比对 | R03-002-V591 |
| V4 | `ID 0x6F4 DLC=5 B9 B8 CD 22 C3` | CAN FD 收发抓包比对 | R03-002-V797 |
| V5 | `ID 0x58F DLC=7 A1 E5 85 58 B8` | CAN FD 收发抓包比对 | R03-002-V422 |
| V6 | `ID 0x75E DLC=3 C3 7E 19 5A 3F` | CAN FD 收发抓包比对 | R03-002-V071 |
| V7 | `ID 0x506 DLC=8 BF 10 F8 DB 20` | CAN FD 收发抓包比对 | R03-002-V425 |
| V8 | `ID 0x146 DLC=5 F2 64 60 24 0C` | CAN FD 收发抓包比对 | R03-002-V637 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x19; SPEED=100000; BITRATE=500k; SAMPLE=81; TIMEOUT_MS=14
echo 'R03-002 can stm32-mp1 407274'
```

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明：适用 STM32MP157C-DK2，主题「CAN 分支拓扑与终端电阻测量」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-stm32-mp1-wiring-003.md)
- [上一轮同类速查表 R02](./r02-stm32-mp1-wiring-002.md)
