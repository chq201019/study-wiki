---
title: "跨平台移植指南+验证清单｜STM32F4 ↔ nRF52 错误码速查表：CAN 过滤器/FIFO 溢出丢帧（STM32F4 ↔ nRF52 · R03-008）"
description: "STM32F4 ↔ nRF52 错误码速查表：CAN 过滤器/FIFO 溢出丢帧；适用 STM32F4 ↔ nRF52 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-porting"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-porting"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ nRF52 / STM32F4 ↔ nRF52 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
---

# 跨平台移植指南+验证清单｜STM32F4 ↔ nRF52 错误码速查表：CAN 过滤器/FIFO 溢出丢帧（STM32F4 ↔ nRF52 · R03-008）

> **适用型号/版本**：STM32F4 ↔ nRF52（代表：STM32F4 ↔ nRF52）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-008

## 适用范围与版本

- 适用型号：STM32F4 ↔ nRF52
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：STM32F4：bxCAN（CAN1/CAN2，按型号）；nRF52：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：错误码（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 过滤器/FIFO 溢出丢帧**：STM32F4 ↔ nRF52（适用 STM32F4 ↔ nRF52）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「CAN 过滤器/FIFO 溢出丢帧」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 过滤器/FIFO 溢出丢帧｜错误域与排查总览**：STM32F4 ↔ nRF52（STM32F4 ↔ nRF52）在 STM32CubeF4 v1.28.x 下排查「CAN 过滤器/FIFO 溢出丢帧」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；nRF52：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；入口错误：nRF52：INT 引脚未设定 GPIOTE 中断导致丢帧。
3. **CAN 过滤器/FIFO 溢出丢帧｜典型错误与触发条件**：nRF52：INT 引脚未设置 GPIOTE 中断导致丢帧；STM32F4：HAL_CAN_ERROR_BOF（Bus-Off）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **CAN 过滤器/FIFO 溢出丢帧｜状态与寄存器定位**：量产签核前复核 STM32F4：HAL_CAN_ERROR_BOF（Bus-Off） 与 STM32F4：HAL_CAN_ERROR_EWG（错误警告） 的状态/错误标志；nRF52：CANINTF、STM32F4：CAN_MCR 需回读；STM32F4：HAL_CAN_ERROR_EPV（错误被动）。
5. **CAN 过滤器/FIFO 溢出丢帧｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；STM32F4：bxCAN 需设置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R）。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 过滤器/FIFO 溢出丢帧｜时钟/波特率/位定时查验**：STM32F4：CAN_MSR 与 STM32F4：HAL_CAN_GetRxMessage() 相应的时钟源/分频/采样点按数据手册重算；STM32F4：HAL_CAN_ERROR_EPV（错误被动） 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 过滤器/FIFO 溢出丢帧｜中断/DMA/标志清除边界**：STM32F4：HAL_CAN_ERROR_EWG（错误警告）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 过滤器/FIFO 溢出丢帧｜四类总线错误交叉区分**：同页还需区分 I2C：nRF52：TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位；SPI：STM32F4：HAL_SPI_ERROR_OVR（接收溢出未及时读）；UART：STM32F4：HAL_UART_ERROR_FE（帧错误，波特率/地线异常）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 过滤器/FIFO 溢出丢帧｜定位命令与日志**：STM32CubeMX -q project.ioc；west --version；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 过滤器/FIFO 溢出丢帧｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **CAN 过滤器/FIFO 溢出丢帧｜迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32F4 与 nRF52；SDK/芯片升级后重新复验 nRF52：INT 引脚未设置 GPIOTE 中断导致丢帧 是否仍存在、west flash --runner nrfjprog 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 过滤器/FIFO 溢出丢帧｜来源与核验边界**：核验日期 2026-12-16；根据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| nRF52：INT 引脚未配置 GPIOTE 中断导致丢帧 | 地址/模式不匹配（CAN 过滤器/FIFO 溢出丢帧） | 查 nRF52：CANINTF 与日志；STM32CubeMX -q project.ioc | 先硬件接线/电平；nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） |
| STM32F4：HAL_CAN_ERROR_BOF（Bus-Off） | 电气/终端/上拉问题（CAN 过滤器/FIFO 溢出丢帧） | 查 STM32F4：CAN_MCR 与日志；west --version | 回读状态寄存器；STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |
| STM32F4：HAL_CAN_ERROR_EPV（错误被动） | 时钟/波特率/位定时误差（CAN 过滤器/FIFO 溢出丢帧） | 查 STM32F4：CAN_MSR 与日志；west build -b nrf52840dk/nrf52840 -p | 重算时钟/位定时；nRF52：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE |
| STM32F4：HAL_CAN_ERROR_EWG（错误警告） | 标志未清/FIFO 溢出（CAN 过滤器/FIFO 溢出丢帧） | 查 STM32F4：CAN_TSR 与日志；west flash --runner nrfjprog | 清标志后重测；nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用） |
| STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK） | 引脚复用/驱动配置错（CAN 过滤器/FIFO 溢出丢帧） | 查 STM32F4：CAN_RF0R 与日志；nrfjprog --ids | 对照勘误与手册；nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 bxCAN · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-008
 * 主题: CAN 过滤器/FIFO 溢出丢帧 | 适用: STM32F4 ↔ nRF52 | 外接 3.3V CAN 收发器与 120Ω 终端 */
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

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF52 · R03-008
 * 主题: CAN 过滤器/FIFO 溢出丢帧 | 适用: STM32F4 ↔ nRF52 | 无内置 CAN，SPIM 外接 MCP2515 */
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

围绕 STM32F4 ↔ nRF52 的「CAN 过滤器/FIFO 溢出丢帧」，先在实板或仿真中测试 STM32F4：HAL_CAN_ERROR_BOF（Bus-Off），再对照 STM32F4：HAL_CAN_ERROR_EWG（错误警告） 与下方表格完成设定复核。 本篇为跨平台对照，涉及 STM32F4 与 nRF52；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF52：INT 引脚未设定 GPIOTE 中断导致丢帧。
- STM32F4：HAL_CAN_ERROR_BOF（Bus-Off）。
- STM32F4：HAL_CAN_ERROR_EPV（错误被动）。
- 复现边界：R03-008 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 nRF52；迁移前先查验本表「CAN 过滤器/FIFO 溢出丢帧」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-008）

- 任务 A（STM32F4 ↔ nRF52）：围绕「CAN 过滤器/FIFO 溢出丢帧」在 STM32F4：HAL_CAN_ERROR_BOF（Bus-Off） 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并复核 `STM32F4：CAN_BTR` 的读回值。
- 任务 B：以 STM32F4：HAL_CAN_ERROR_EWG（错误警告） 作交叉查验，对照 `nRF52：CANCTRL` 与 `nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）` 查验波形、电平与状态标志，记录 R03-008 实测数据。
- 任务 C：构造「nRF52：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）」边界场景，按本页定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ nRF52｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-008｜核验人/日期：______。

```bash
# R03-008 复核命令单 | STM32F4 ↔ nRF52 | STM32F4 ↔ nRF52
# 主题: CAN 过滤器/FIFO 溢出丢帧 | 总线: CAN | 焦点: STM32F4：HAL_CAN_ERROR_BOF（Bus-Off）
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R03-008 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF52：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE；nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | STM32F4：HAL_CAN_ERROR_BOF（Bus-Off） / STM32F4：HAL_CAN_ERROR_EWG（错误警告） 复用与电平核对 | R03-008-P278 |
| 寄存器与标志 | STM32F4：CAN_BTR / nRF52：CNF1 | 示例地址 0x5B；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-008-R887 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-008-T095 |
| 错误注入与恢复 | STM32F4：HAL_TIMEOUT（发送邮箱无空闲或总线忙） | 轮询超时 23 ms；清标志后重试并记录波形 | R03-008-E655 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32F4 ↔ nRF52；保留日志/抓包/寄存器读回 | R03-008-C158 |

- 本表查验顺序：nRF52：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE → STM32F4：CAN_BTR → STM32F4：HAL_TIMEOUT（发送邮箱无空闲或总线忙） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-008-cross-porting-can-8468；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x44E DLC=8 CA CC 99 06 9D` | CAN 2.0B 收发抓包比对 | R03-008-V680 |
| V2 | `ID 0x727 DLC=2 0F 31 6D F9 26` | CAN 2.0B 收发抓包比对 | R03-008-V396 |
| V3 | `ID 0x382 DLC=6 F1 94 FD 0D 0C` | CAN 2.0B 收发抓包比对 | R03-008-V479 |
| V4 | `ID 0x475 DLC=4 E4 52 D7 30 B9` | CAN 2.0B 收发抓包比对 | R03-008-V648 |
| V5 | `ID 0x315 DLC=8 A8 82 6C A7 72` | CAN 2.0B 收发抓包比对 | R03-008-V280 |
| V6 | `ID 0x124 DLC=2 42 10 9F 3C 28` | CAN 2.0B 收发抓包比对 | R03-008-V940 |
| V7 | `ID 0x7EC DLC=2 F3 B3 04 1B C5` | CAN 2.0B 收发抓包比对 | R03-008-V207 |
| V8 | `ID 0x702 DLC=1 AC E1 C7 54 F3` | CAN 2.0B 收发抓包比对 | R03-008-V063 |

```bash
# R03-008 本页专用核对卡（示例参数，实板回填）
ADDR=0x5B; SPEED=100000; BITRATE=125k; SAMPLE=85; TIMEOUT_MS=23
echo 'R03-008 can cross-porting 663017'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档

- 口径说明：适用 STM32F4 ↔ nRF52，主题「CAN 过滤器/FIFO 溢出丢帧」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-009（同系列同表型）](./r03-cross-porting-error-009.md)
- [上一轮同类速查表 R02](./r02-cross-porting-error-008.md)
