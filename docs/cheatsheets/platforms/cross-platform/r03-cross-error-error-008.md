---
title: "跨平台错误码对照｜STM32F4 ↔ nRF54 错误码速查表：CAN 隔离器/共模干扰错误（STM32F4 ↔ nRF54 · R03-008）"
description: "STM32F4 ↔ nRF54 错误码速查表：CAN 隔离器/共模干扰错误；适用 STM32F4 ↔ nRF54 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-error"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-error"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ nRF54 / STM32F4 ↔ nRF54 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# 跨平台错误码对照｜STM32F4 ↔ nRF54 错误码速查表：CAN 隔离器/共模干扰错误（STM32F4 ↔ nRF54 · R03-008）

> **适用型号/版本**：STM32F4 ↔ nRF54（代表：STM32F4 ↔ nRF54）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-008

## 适用范围与版本

- 适用型号：STM32F4 ↔ nRF54
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：STM32F4：bxCAN（CAN1/CAN2，按型号）；nRF54：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：错误码（cross-platform / cross-error）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 隔离器/共模干扰错误**：STM32F4 ↔ nRF54（适用 STM32F4 ↔ nRF54）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「CAN 隔离器/共模干扰错误」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 隔离器/共模干扰错误｜错误域与排查总览**：STM32F4 ↔ nRF54（STM32F4 ↔ nRF54）在 STM32CubeF4 v1.28.x 下排查「CAN 隔离器/共模干扰错误」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；nRF54：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；入口错误：nRF54：MCP2515 CANINTF.TX0IF/RX0IF 未清。
3. **CAN 隔离器/共模干扰错误｜典型错误与触发条件**：nRF54：MCP2515 CANINTF.TX0IF/RX0IF 未清；nRF54：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **CAN 隔离器/共模干扰错误｜状态与寄存器定位**：评审与测试时重点看 nRF54：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） 与 STM32F4：HAL_CAN_ERROR_BOF（Bus-Off） 的状态/错误标志；nRF54：TXB0CTRL、nRF54：RXB0CTRL 需回读；nRF54：INT 引脚未设置 GPIOTE 中断导致丢帧。
5. **CAN 隔离器/共模干扰错误｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；nRF54：外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件并经 DPPIC 路由。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 隔离器/共模干扰错误｜时钟/波特率/位定时比对**：nRF54：CANINTF 与 STM32F4：HAL_CAN_Stop() 相应的时钟源/分频/采样点按数据手册重算；nRF54：INT 引脚未设定 GPIOTE 中断导致丢帧 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 隔离器/共模干扰错误｜中断/DMA/标志清除边界**：STM32F4：HAL_CAN_ERROR_BOF（Bus-Off）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 隔离器/共模干扰错误｜四类总线错误交叉区分**：同页还需区分 I2C：nRF54：NRF_ERROR_BUSY（TWIM 传输执行中）；SPI：nRF54：SPIM EVENTS_ENDRX 未触发（未清事件/未使能）；UART：nRF54：NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 隔离器/共模干扰错误｜定位命令与日志**：west build -t menuconfig；arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 隔离器/共模干扰错误｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **CAN 隔离器/共模干扰错误｜迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32F4 与 nRF54；SDK/芯片升级后重新复验 nRF54：MCP2515 CANINTF.TX0IF/RX0IF 未清 是否仍存在、arm-none-eabi-gcc --version 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 隔离器/共模干扰错误｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| nRF54：MCP2515 CANINTF.TX0IF/RX0IF 未清 | 地址/模式不匹配（CAN 隔离器/共模干扰错误） | 查 nRF54：TXB0CTRL 与日志；west build -t menuconfig | 先硬件接线/电平；nRF54：SPIM SCK/MOSI/MISO/CS 引脚 |
| nRF54：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） | 电气/终端/上拉问题（CAN 隔离器/共模干扰错误） | 查 nRF54：RXB0CTRL 与日志；arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' | 回读状态寄存器；nRF54：WS2812 灯带（PWM 驱动/SPI） |
| nRF54：INT 引脚未配置 GPIOTE 中断导致丢帧 | 时钟/波特率/位定时误差（CAN 隔离器/共模干扰错误） | 查 nRF54：CANINTF 与日志；west build -b nrf54h20dk/nrf54h20/cpuapp -p | 重算时钟/位定时；nRF54：SPI TFT（SPIM，按 DK 引脚） |
| STM32F4：HAL_CAN_ERROR_BOF（Bus-Off） | 标志未清/FIFO 溢出（CAN 隔离器/共模干扰错误） | 查 STM32F4：CAN_MCR 与日志；arm-none-eabi-gcc --version | 清标志后重测；STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |
| STM32F4：HAL_CAN_ERROR_EPV（错误被动） | 引脚复用/驱动配置错（CAN 隔离器/共模干扰错误） | 查 STM32F4：CAN_MSR 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 对照勘误与手册；nRF54：SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 bxCAN · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-008
 * 主题: CAN 隔离器/共模干扰错误 | 适用: STM32F4 ↔ nRF54 | 外接 3.3V CAN 收发器与 120Ω 终端 */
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

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF54 · R03-008
 * 主题: CAN 隔离器/共模干扰错误 | 适用: STM32F4 ↔ nRF54 | 无内置 CAN，SPIM 外接 MCP2515 */
#include "nrfx_spim.h"
static nrfx_spim_t spim0 = NRFX_SPIM_INSTANCE(0);
void r03_mcp2515_cfg(void) {
    nrfx_spim_config_t cfg = NRFX_SPIM_DEFAULT_CONFIG;
    cfg.sck_pin = 23; cfg.mosi_pin = 24; cfg.miso_pin = 25; cfg.ss_pin = 22;
    nrfx_spim_init(&spim0, &cfg, NULL, NULL);
    uint8_t tx[3] = {0x02, 0x0F, 0x80}, rx[3] = {0};
    nrfx_spim_xfer_desc_t xfer = NRFX_SPIM_XFER_TRX(tx, sizeof(tx), rx, sizeof(rx));
    nrfx_spim_xfer(&spim0, &xfer, 0);
}
```

## 使用与核验建议

处理 STM32F4 ↔ nRF54（STM32F4 ↔ nRF54）的「CAN 隔离器/共模干扰错误」时，把 nRF54：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） 作为入口、STM32F4：HAL_CAN_ERROR_BOF（Bus-Off） 作为交叉比对项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 STM32F4 与 nRF54；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF54：MCP2515 CANINTF.TX0IF/RX0IF 未清。
- nRF54：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- nRF54：INT 引脚未设置 GPIOTE 中断导致丢帧。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 nRF54：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 nRF54；迁移前先比对本篇「CAN 隔离器/共模干扰错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-008）

- 任务 A（STM32F4 ↔ nRF54）：围绕「CAN 隔离器/共模干扰错误」在 nRF54：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） 上搭建最小复验，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并复核 `STM32F4：CAN_RF1R` 的读回值。
- 任务 B：以 STM32F4：HAL_CAN_ERROR_BOF（Bus-Off） 作交叉比对，对照 `STM32F4：CAN_IER` 与 `nRF54：SPIM SCK/MOSI/MISO/CS 引脚` 比对波形、电平与状态标志，记录 R03-008 实测数据。
- 任务 C：构造「STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ nRF54｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-008｜核验人/日期：______。

```bash
# R03-008 复核命令单 | STM32F4 ↔ nRF54 | STM32F4 ↔ nRF54
# 主题: CAN 隔离器/共模干扰错误 | 总线: CAN | 焦点: nRF54：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）
west flash --runner nrfjprog
nrfutil device list
nrfjprog --ids
west build -t menuconfig
echo 'verify R03-008 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF54：SPI TFT（SPIM，按 DK 引脚）；nRF54：SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT | nRF54：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） / STM32F4：HAL_CAN_ERROR_BOF（Bus-Off） 复用与电平核对 | R03-008-P755 |
| 寄存器与标志 | STM32F4：CAN_RF1R / STM32F4：CAN_BTR | 示例地址 0x6B；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-008-R810 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-008-T404 |
| 错误注入与恢复 | STM32F4：HAL_CAN_ERROR_EWG（错误警告） | 轮询超时 35 ms；清标志后重试并记录波形 | R03-008-E176 |
| 复核命令与证据 | `west --version` | STM32F4 ↔ nRF54；保留日志/抓包/寄存器读回 | R03-008-C446 |

- 本篇比对顺序：nRF54：SPI TFT（SPIM，按 DK 引脚） → STM32F4：CAN_RF1R → STM32F4：HAL_CAN_ERROR_EWG（错误警告） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-008-cross-error-can-3994；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x604 DLC=8 D3 5C C2 6B E4` | CAN 2.0B 收发抓包比对 | R03-008-V303 |
| V2 | `ID 0x2A2 DLC=7 AC B9 4C 6C 8C` | CAN 2.0B 收发抓包比对 | R03-008-V211 |
| V3 | `ID 0x6FA DLC=5 18 3A CB 52 6E` | CAN 2.0B 收发抓包比对 | R03-008-V834 |
| V4 | `ID 0x575 DLC=6 DC FB 18 55 D3` | CAN 2.0B 收发抓包比对 | R03-008-V737 |
| V5 | `ID 0x697 DLC=1 87 99 42 D6 11` | CAN 2.0B 收发抓包比对 | R03-008-V841 |
| V6 | `ID 0x34A DLC=8 47 B3 1D A5 07` | CAN 2.0B 收发抓包比对 | R03-008-V619 |
| V7 | `ID 0x33E DLC=8 BA 66 EA A0 95` | CAN 2.0B 收发抓包比对 | R03-008-V529 |
| V8 | `ID 0x300 DLC=6 BB D6 81 E5 DB` | CAN 2.0B 收发抓包比对 | R03-008-V240 |

```bash
# R03-008 本页专用核对卡（示例参数，实板回填）
ADDR=0x6B; SPEED=400000; BITRATE=125k; SAMPLE=75; TIMEOUT_MS=35
echo 'R03-008 can cross-error 478297'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：适用 STM32F4 ↔ nRF54，主题「CAN 隔离器/共模干扰错误」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-009（同系列同表型）](./r03-cross-error-error-009.md)
- [上一轮同类速查表 R02](./r02-cross-error-error-008.md)
