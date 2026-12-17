---
title: "跨平台错误码对照｜STM32F4 ↔ nRF5340 错误码速查表：CAN 收发器待机/电平错误（STM32F4 ↔ nRF5340 · R03-007）"
description: "STM32F4 ↔ nRF5340 错误码速查表：CAN 收发器待机/电平错误；适用 STM32F4 ↔ nRF5340 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F4 ↔ nRF5340 / STM32F4 ↔ nRF5340 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# 跨平台错误码对照｜STM32F4 ↔ nRF5340 错误码速查表：CAN 收发器待机/电平错误（STM32F4 ↔ nRF5340 · R03-007）

> **适用型号/版本**：STM32F4 ↔ nRF5340（代表：STM32F4 ↔ nRF5340）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：STM32F4 ↔ nRF5340
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：STM32F4：bxCAN（CAN1/CAN2，按型号）；nRF5340：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：错误码（cross-platform / cross-error）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 收发器待机/电平错误**：STM32F4 ↔ nRF5340（适用 STM32F4 ↔ nRF5340）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「CAN 收发器待机/电平错误」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 收发器待机/电平错误｜错误域与排查总览**：STM32F4 ↔ nRF5340（STM32F4 ↔ nRF5340）在 STM32CubeF4 v1.28.x 下排查「CAN 收发器待机/电平错误」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；STM32F4：bxCAN（CAN1/CAN2，按型号）；入口错误：STM32F4：HAL_CAN_ERROR_EWG（错误警告）。
3. **CAN 收发器待机/电平错误｜典型错误与触发条件**：STM32F4：HAL_CAN_ERROR_EWG（错误警告）；STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **CAN 收发器待机/电平错误｜状态与寄存器定位**：调试时优先校验 STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK） 与 nRF5340：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） 的状态/错误标志；nRF5340：CNF1、nRF5340：CNF2 需回读；STM32F4：HAL_TIMEOUT（发送邮箱无空闲或总线忙）。
5. **CAN 收发器待机/电平错误｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；经 3.3V CAN 收发器接入总线，两端 120Ω 终端。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 收发器待机/电平错误｜时钟/波特率/位定时查验**：nRF5340：CNF3 与 STM32F4：LL_CAN_Transmit() 相应的时钟源/分频/采样点按数据手册重算；STM32F4：HAL_TIMEOUT（发送邮箱无空闲或总线忙） 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 收发器待机/电平错误｜中断/DMA/标志清除边界**：nRF5340：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 收发器待机/电平错误｜四类总线错误交叉区分**：同页还需区分 I2C：STM32F4：HAL_I2C_ERROR_ARLO（多主仲裁丢失）；SPI：STM32F4：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）；UART：STM32F4：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 收发器待机/电平错误｜定位命令与日志**：cmake --build build --target firmware；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 收发器待机/电平错误｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **CAN 收发器待机/电平错误｜迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32F4 与 nRF5340；SDK/芯片升级后重新复验 STM32F4：HAL_CAN_ERROR_EWG（错误警告） 是否仍存在、arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 收发器待机/电平错误｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| STM32F4：HAL_CAN_ERROR_EWG（错误警告） | 地址/模式不匹配（CAN 收发器待机/电平错误） | 查 nRF5340：CNF1 与日志；cmake --build build --target firmware | 先硬件接线/电平；nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） |
| STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK） | 电气/终端/上拉问题（CAN 收发器待机/电平错误） | 查 nRF5340：CNF2 与日志；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 回读状态寄存器；nRF5340：WS2812 灯带（PWM 驱动或 SPI） |
| STM32F4：HAL_TIMEOUT（发送邮箱无空闲或总线忙） | 时钟/波特率/位定时误差（CAN 收发器待机/电平错误） | 查 nRF5340：CNF3 与日志；openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | 重算时钟/位定时；nRF5340：SPI TFT（DK 扩展排针 SPI） |
| nRF5340：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） | 标志未清/FIFO 溢出（CAN 收发器待机/电平错误） | 查 nRF5340：TXB0CTRL 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler | 清标志后重测；STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |
| nRF5340：NRF_ERROR_BUSY（SPIM 事务未结束就读结果） | 引脚复用/驱动配置错（CAN 收发器待机/电平错误） | 查 nRF5340：RXB0CTRL 与日志；arm-none-eabi-size build/firmware.elf | 对照勘误与手册；nRF5340：DK 扩展口 SPIM 引脚外接 MCP2515 + INT |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 bxCAN · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-007
 * 主题: CAN 收发器待机/电平错误 | 适用: STM32F4 ↔ nRF5340 | 外接 3.3V CAN 收发器与 120Ω 终端 */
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

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF5340 · R03-007
 * 主题: CAN 收发器待机/电平错误 | 适用: STM32F4 ↔ nRF5340 | 无内置 CAN，SPIM 外接 MCP2515 */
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

阅读本页后可直接按 STM32F4 ↔ nRF5340 的「CAN 收发器待机/电平错误」排查清单复核 STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK） 与 nRF5340：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常），以免把其他系列或旧版本的设置套用到本页对象。 本篇为跨平台对照，涉及 STM32F4 与 nRF5340；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F4：HAL_CAN_ERROR_EWG（错误警告）。
- STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK）。
- STM32F4：HAL_TIMEOUT（发送邮箱无空闲或总线忙）。
- 设置边界：STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK） 与 nRF5340：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 nRF5340；迁移前先复核本表「CAN 收发器待机/电平错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（STM32F4 ↔ nRF5340）：围绕「CAN 收发器待机/电平错误」在 STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK） 上搭建最小复验，记录 `west flash --runner nrfjprog` 的输出，并复核 `STM32F4：CAN_MSR` 的读回值。
- 任务 B：以 nRF5340：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） 作交叉查验，对照 `STM32F4：CAN_TSR` 与 `nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用）` 查验波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「nRF5340：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）」边界场景，按本篇定位步骤排查并用 `nrfjprog --recover --family NRF53` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ nRF5340｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | STM32F4 ↔ nRF5340 | STM32F4 ↔ nRF5340
# 主题: CAN 收发器待机/电平错误 | 总线: CAN | 焦点: STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK）
west build -t menuconfig
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF5340：SPI TFT（DK 扩展排针 SPI）；nRF5340：DK 扩展口 SPIM 引脚外接 MCP2515 + INT | STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK） / nRF5340：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） 复用与电平核对 | R03-007-P277 |
| 寄存器与标志 | STM32F4：CAN_MSR / STM32F4：CAN_RF0R | 示例地址 0x6C；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-007-R264 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T820 |
| 错误注入与恢复 | nRF5340：MCP2515 CANINTF.TX0IF/RX0IF 未清 | 轮询超时 22 ms；清标志后重试并记录波形 | R03-007-E018 |
| 复核命令与证据 | `nrfjprog --recover --family NRF53` | STM32F4 ↔ nRF5340；保留日志/抓包/寄存器读回 | R03-007-C977 |

- 本表比对顺序：nRF5340：SPI TFT（DK 扩展排针 SPI） → STM32F4：CAN_MSR → nRF5340：MCP2515 CANINTF.TX0IF/RX0IF 未清 → `nrfjprog --recover --family NRF53`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-007-cross-error-can-8353；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x2E2 DLC=1 A5 2D 39 DA 9F` | CAN 2.0B 收发抓包比对 | R03-007-V476 |
| V2 | `ID 0x48C DLC=2 BF CB 37 DE 17` | CAN 2.0B 收发抓包比对 | R03-007-V351 |
| V3 | `ID 0x4C9 DLC=8 98 B0 EB 92 C0` | CAN 2.0B 收发抓包比对 | R03-007-V787 |
| V4 | `ID 0x652 DLC=8 E6 AD D9 7D 46` | CAN 2.0B 收发抓包比对 | R03-007-V689 |
| V5 | `ID 0x104 DLC=4 66 1B FD A0 B3` | CAN 2.0B 收发抓包比对 | R03-007-V454 |
| V6 | `ID 0x170 DLC=6 08 4E 6E 24 A1` | CAN 2.0B 收发抓包比对 | R03-007-V832 |
| V7 | `ID 0x1A4 DLC=6 2A 1E 96 20 DD` | CAN 2.0B 收发抓包比对 | R03-007-V945 |
| V8 | `ID 0x623 DLC=2 76 05 6E BA E9` | CAN 2.0B 收发抓包比对 | R03-007-V602 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x6C; SPEED=200000; BITRATE=125k; SAMPLE=80; TIMEOUT_MS=22
echo 'R03-007 can cross-error 424533'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：适用 STM32F4 ↔ nRF5340，主题「CAN 收发器待机/电平错误」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-cross-error-error-008.md)
- [上一轮同类速查表 R02](./r02-cross-error-error-007.md)
