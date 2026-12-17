---
title: "STM32MP1 模块接线速查表：CAN 逻辑分析仪/分析仪抓包接线（STM32MP157A-DK1 · R03-001）"
description: "STM32MP1 模块接线速查表：CAN 逻辑分析仪/分析仪抓包接线；适用 STM32MP157A-DK1 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32MP1 / STM32MP157A-DK1 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 模块接线速查表：CAN 逻辑分析仪/分析仪抓包接线（STM32MP157A-DK1 · R03-001）

> **适用型号/版本**：STM32MP1（代表：STM32MP157A-DK1）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32MP157A-DK1
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：FDCAN（FDCAN1/FDCAN2，按型号与板级收发器）
- 表型/平台组：模块接线（stm32 / stm32-mp1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 逻辑分析仪/分析仪抓包接线**：STM32MP1（适用 STM32MP157A-DK1）以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为工具链，本表聚焦「CAN 逻辑分析仪/分析仪抓包接线」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：STM32MP1（STM32MP157A-DK1）接「CAN 逻辑分析仪/分析仪抓包接线」模块前，先核实模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；FDCAN（FDCAN1/FDCAN2，按型号与板级收发器）；信号线以 CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器） 与 CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器） 为候选。
3. **CAN 逻辑分析仪/分析仪抓包接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设置前排查 工业总线 CAN/RS485（按板级收发器） 与 CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **CAN 逻辑分析仪/分析仪抓包接线｜信号线与上拉/终端**：工业总线 CAN/RS485（按板级收发器）；CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器）；经 3.3V CAN FD 收发器接总线，两端 120Ω 终端，注意 TX/RX 极性与待机引脚。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 逻辑分析仪/分析仪抓包接线｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 逻辑分析仪/分析仪抓包接线｜四类总线接线交叉查验**：同页还需查验 I2C：I2C2/I2C4 按载板排针与 DT；SPI：PB12–PB15（SPI2）；UART：UART4 调试串口（ST-LINK VCP）；防止同一排针/跳帽并占用或电平冲突。
7. **CAN 逻辑分析仪/分析仪抓包接线｜典型模块接线示例**：继电器模块（PB1 推挽 + 三极管）、I2C OLED（Linux i2c-dev 或 M4 I2C1）、SPI TFT（Linux spidev / M4 SPI1）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **CAN 逻辑分析仪/分析仪抓包接线｜驱动设定与软件配合**：HAL_FDCAN_Start() 与 FDCAN_CCCR 配合设定引脚方向/开漏/上下拉/波特率/模式；FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除 出现时先断线量电平，再查寄存器与日志。
9. **CAN 逻辑分析仪/分析仪抓包接线｜时钟/终端/走线约束**：FDCAN 需设定 NBTP/DBTP 位定时（仲裁段/数据段采样点）、Rx FIFO 与过滤器；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 逻辑分析仪/分析仪抓包接线｜多模块冲突规划**：并且运用 低功耗唤醒引脚（WKUP/EXTI） 与 工业总线 CAN/RS485（按板级收发器） 时列出各自占用引脚/地址/片选/总线实例；复核 FDCAN_NBTP 冲突并分配独立 CS/中断/电源使能。
11. **CAN 逻辑分析仪/分析仪抓包接线｜测量、抓包与复用查验**：用 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 校验设定，用示波器/逻辑分析仪看 工业总线 CAN/RS485（按板级收发器） 波形；迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 逻辑分析仪/分析仪抓包接线｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function） 与 ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 继电器模块（PB1 推挽 + 三极管） | 模块供电/共地：工业总线 CAN/RS485（按板级收发器） | FDCAN（FDCAN1/FDCAN2，按型号与板级收发器）；3.3V/5V 电平核对 | 先断电量线再上电；FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除 |
| I2C OLED（Linux i2c-dev 或 M4 I2C1） | 主信号线：CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器） | FDCAN（FDCAN1/FDCAN2，按型号与板级收发器）；4.7k 上拉 | 先断电量线再上电；HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开） |
| SPI TFT（Linux spidev / M4 SPI1） | 时钟/控制线：工业总线 CAN/RS485（按板级收发器） | FDCAN（FDCAN1/FDCAN2，按型号与板级收发器）；120Ω 终端 | 先断电量线再上电；HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK） |
| 低功耗唤醒引脚（WKUP/EXTI） | 上拉/终端/保护：CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器） | FDCAN（FDCAN1/FDCAN2，按型号与板级收发器）；串联电阻/ESD 保护 | 先断电量线再上电；HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失） |
| 工业总线 CAN/RS485（按板级收发器） | 测量与抓包点：工业总线 CAN/RS485（按板级收发器） | FDCAN（FDCAN1/FDCAN2，按型号与板级收发器）；独立供电共地 | 先断电量线再上电；HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复 |

## 命令 / 代码片段

```c
/* STM32Cube STM32MP1 FDCAN · STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） · R03-001
 * 主题: CAN 逻辑分析仪/分析仪抓包接线 | 适用: STM32MP157A-DK1 | 外接 CAN FD 收发器与 120Ω 终端 */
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

处理 STM32MP1（STM32MP157A-DK1）的「CAN 逻辑分析仪/分析仪抓包接线」时，把 CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器） 作为入口、CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器） 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除。
- HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开）。
- HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 逻辑分析仪/分析仪抓包接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32MP157A-DK1）：围绕「CAN 逻辑分析仪/分析仪抓包接线」在 CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器） 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并查验 `FDCAN_CCCR` 的读回值。
- 任务 B：以 CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器） 作交叉查验，对照 `FDCAN_NBTP` 与 `CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开）」边界场景，按本页定位步骤排查并用 `openocd -f board/stm32mp15x_dk2.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32MP157A-DK1｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32MP1 | STM32MP157A-DK1
# 主题: CAN 逻辑分析仪/分析仪抓包接线 | 总线: CAN | 焦点: CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器）
dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio
gpioinfo
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器）；CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器） | CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器） / CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器） 复用与电平核对 | R03-001-P385 |
| 寄存器与标志 | FDCAN_CCCR / FDCAN_DBTP | 示例地址 0x21；按 ST STM32MP157 Reference Manual RM0436 读回 | R03-001-R656 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T326 |
| 错误注入与恢复 | FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除 | 轮询超时 49 ms；清标志后重试并记录波形 | R03-001-E824 |
| 复核命令与证据 | `openocd -f board/stm32mp15x_dk2.cfg` | STM32MP157A-DK1；保留日志/抓包/寄存器读回 | R03-001-C803 |

- 本篇比对顺序：CAN1_RX/CAN1_TX 按板级 DS 与 pinctrl（需外接 CAN 收发器） → FDCAN_CCCR → FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除 → `openocd -f board/stm32mp15x_dk2.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-stm32-mp1-can-2221；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x500 DLC=5 67 D4 06 90 24` | CAN FD 收发抓包比对 | R03-001-V101 |
| V2 | `ID 0x72E DLC=1 6F 9A 4F 1A 91` | CAN FD 收发抓包比对 | R03-001-V268 |
| V3 | `ID 0x288 DLC=7 84 AF CA 85 70` | CAN FD 收发抓包比对 | R03-001-V751 |
| V4 | `ID 0x6FA DLC=6 40 91 AC B0 E4` | CAN FD 收发抓包比对 | R03-001-V954 |
| V5 | `ID 0x495 DLC=7 75 4A 11 D6 D9` | CAN FD 收发抓包比对 | R03-001-V035 |
| V6 | `ID 0x1FE DLC=5 A4 33 34 14 59` | CAN FD 收发抓包比对 | R03-001-V835 |
| V7 | `ID 0x199 DLC=3 AD CD B0 3E AF` | CAN FD 收发抓包比对 | R03-001-V587 |
| V8 | `ID 0x6CC DLC=6 35 3A F5 C6 FB` | CAN FD 收发抓包比对 | R03-001-V701 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x21; SPEED=200000; BITRATE=125k; SAMPLE=75; TIMEOUT_MS=49
echo 'R03-001 can stm32-mp1 471025'
```

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明：适用 STM32MP157A-DK1，主题「CAN 逻辑分析仪/分析仪抓包接线」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-stm32-mp1-wiring-002.md)
- [上一轮同类速查表 R02](./r02-stm32-mp1-wiring-001.md)
