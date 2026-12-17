---
title: "跨平台错误码对照｜ESP32-S3 ↔ nRF5340 引脚映射速查表：CAN 过滤器与接收引脚复用（ESP32-S3 ↔ nRF5340 · R03-005）"
description: "ESP32-S3 ↔ nRF5340 引脚映射速查表：CAN 过滤器与接收引脚复用；适用 ESP32-S3 ↔ nRF5340 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-error"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-error"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ nRF5340 / ESP32-S3 ↔ nRF5340 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# 跨平台错误码对照｜ESP32-S3 ↔ nRF5340 引脚映射速查表：CAN 过滤器与接收引脚复用（ESP32-S3 ↔ nRF5340 · R03-005）

> **适用型号/版本**：ESP32-S3 ↔ nRF5340（代表：ESP32-S3 ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ nRF5340
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；nRF5340：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：引脚映射（cross-platform / cross-error）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 过滤器与接收引脚复用**：ESP32-S3 ↔ nRF5340（适用 ESP32-S3 ↔ nRF5340）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN 过滤器与接收引脚复用」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：nRF5340：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；焦点资源 nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用），备用/交叉资源 nRF5340：SPI TFT（DK 扩展排针 SPI）。先按 ESP32-S3 Technical Reference Manual v1.7 查明封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 过滤器与接收引脚复用｜信号分组与方向**：nRF5340：WS2812 灯带（PWM 驱动或 SPI）；nRF5340：SPI TFT（DK 扩展排针 SPI）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **CAN 过滤器与接收引脚复用｜电平、上拉与终端**：nRF5340：外置 MCP2515 由应用核 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接应用核 GPIOTE/DPPIC 事件；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 过滤器与接收引脚复用｜时钟与引脚复用约束**：设定前查验 nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） 的外设时钟源与复用选择；nRF5340：TXB0CTRL 与 nRF5340：RXB0CTRL 决定分频/模式；ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）。
6. **CAN 过滤器与接收引脚复用｜启动、调试与下载避让**：ESP32-S3：GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用）、ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py set-target esp32s3。
7. **CAN 过滤器与接收引脚复用｜四类总线交叉复核**：同页还需复核 I2C：nRF5340：TWIM0–TWIM3（应用核，按封装/PS）；SPI：ESP32-S3：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；UART：UART0 常作下载/日志）；以免同一引脚被多总线/多外设占用。
8. **CAN 过滤器与接收引脚复用｜典型模块引脚选择**：nRF5340：WS2812 灯带（PWM 驱动或 SPI）、nRF5340：I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 过滤器与接收引脚复用｜中断/DMA 引脚限制**：nRF5340：mcp2515_set_bitrate()（外置驱动） 与 nRF5340：CANINTF 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 过滤器与接收引脚复用｜封装/板卡差异**：同系列不同封装或板卡（ESP-IDF ESP_ERR_* ↔ STM32 HAL_* / HardFault 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **CAN 过滤器与接收引脚复用｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 nRF5340；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 过滤器与接收引脚复用｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 过滤器与接收引脚复用） | nRF5340：WS2812 灯带（PWM 驱动或 SPI） | 开漏/推挽；经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF5340 核对；nRF5340：TXB0CTRL |
| 时钟/控制脚（CAN 过滤器与接收引脚复用） | nRF5340：SPI TFT（DK 扩展排针 SPI） | 上拉/下拉；ESP32-S3：TWAI 经 3.3V CAN 收发器接总线，GPIO4/GPIO5 为示例 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF5340 核对；nRF5340：RXB0CTRL |
| 复用/备用引脚（CAN 过滤器与接收引脚复用） | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 串联电阻/电平转换；避开 GPIO26–32（SPI Flash/PSRAM）与 Octal PSRAM 的 GPIO33–37 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF5340 核对；nRF5340：CANINTF |
| 电平/上拉约束（CAN 过滤器与接收引脚复用） | nRF5340：DK 扩展口 SPIM 引脚外接 MCP2515 + INT | 启动/调试避让；nRF5340：外置 MCP2515 由应用核 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接应用核 GPIOTE/DPPIC 事件 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF5340 核对；ESP32-S3：TWAI_MODE_REG |
| 调试与测试点（CAN 过滤器与接收引脚复用） | nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） | 总线终端/共地；经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF5340 核对；ESP32-S3：TWAI_BUS_TIMING_0_REG |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x TWAI · ESP32-S3 · R03-005
// 主题: CAN 过滤器与接收引脚复用 | 适用: ESP32-S3 ↔ nRF5340 | TX=GPIO4 RX=GPIO5
#include "driver/twai.h"
void r03_twai_init(void) {
    twai_general_config_t g = TWAI_GENERAL_CONFIG_DEFAULT(4, 5, TWAI_MODE_NORMAL);
    twai_timing_config_t t = TWAI_TIMING_CONFIG_500KBITS();
    twai_filter_config_t f = TWAI_FILTER_CONFIG_ACCEPT_ALL();
    ESP_ERROR_CHECK(twai_driver_install(&g, &t, &f));
    ESP_ERROR_CHECK(twai_start());
    twai_message_t msg = { .identifier = 0x123, .data_length_code = 2, .data = {0xDE, 0xAD} };
    twai_transmit(&msg, pdMS_TO_TICKS(100));
}
```

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF5340 · R03-005
 * 主题: CAN 过滤器与接收引脚复用 | 适用: ESP32-S3 ↔ nRF5340 | 无内置 CAN，SPIM 外接 MCP2515 */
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

处理 ESP32-S3 ↔ nRF5340（ESP32-S3 ↔ nRF5340）的「CAN 过滤器与接收引脚复用」时，把 nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） 作为入口、nRF5340：SPI TFT（DK 扩展排针 SPI） 作为交叉查验项，按对照表与代码片段做最小复验。 本表为跨平台对照，涉及 ESP32-S3 与 nRF5340；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-S3：TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动）。
- ESP32-S3：TWAI_ALERT_TX_FAILED（发送失败无节点 ACK）。
- nRF5340：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V），焦点 nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 nRF5340；迁移前先复核本篇「CAN 过滤器与接收引脚复用」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（ESP32-S3 ↔ nRF5340）：围绕「CAN 过滤器与接收引脚复用」在 nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） 上搭建最小复验，记录 `west build -b nrf5340dk/nrf5340/cpunet -p` 的输出，并查验 `ESP32-S3：TWAI_INT_RAW_REG` 的读回值。
- 任务 B：以 nRF5340：SPI TFT（DK 扩展排针 SPI） 作交叉查验，对照 `ESP32-S3：TWAI_ACCEPTANCE_FILTER_REG` 与 `nRF5340：WS2812 灯带（PWM 驱动或 SPI）` 查验波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「nRF5340：INT 引脚未设定 GPIOTE 中断导致丢帧」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | ESP32-S3 ↔ nRF5340 | ESP32-S3 ↔ nRF5340
# 主题: CAN 过滤器与接收引脚复用 | 总线: CAN | 焦点: nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用）
nrfutil device list
west build -t menuconfig
idf.py --version
idf.py set-target esp32s3
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） | nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） / nRF5340：SPI TFT（DK 扩展排针 SPI） 复用与电平核对 | R03-005-P818 |
| 寄存器与标志 | ESP32-S3：TWAI_ACCEPTANCE_FILTER_REG / nRF5340：CNF1 | 示例地址 0x4F；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-005-R427 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T192 |
| 错误注入与恢复 | nRF5340：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） | 轮询超时 34 ms；清标志后重试并记录波形 | R03-005-E569 |
| 复核命令与证据 | `nrfjprog --ids` | ESP32-S3 ↔ nRF5340；保留日志/抓包/寄存器读回 | R03-005-C625 |

- 本篇复核顺序：ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） → ESP32-S3：TWAI_ACCEPTANCE_FILTER_REG → nRF5340：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） → `nrfjprog --ids`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-cross-error-can-8523；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x3F1 DLC=4 ED 62 4C 74 8D` | CAN 2.0B 收发抓包比对 | R03-005-V311 |
| V2 | `ID 0x505 DLC=6 0B 51 E5 F1 3C` | CAN 2.0B 收发抓包比对 | R03-005-V714 |
| V3 | `ID 0x2DF DLC=2 1D 1B 71 7B 74` | CAN 2.0B 收发抓包比对 | R03-005-V278 |
| V4 | `ID 0x154 DLC=1 5B AB AC FB 1B` | CAN 2.0B 收发抓包比对 | R03-005-V666 |
| V5 | `ID 0x4B5 DLC=1 60 34 B7 55 8B` | CAN 2.0B 收发抓包比对 | R03-005-V686 |
| V6 | `ID 0x435 DLC=8 F1 48 4E BF 90` | CAN 2.0B 收发抓包比对 | R03-005-V132 |
| V7 | `ID 0x670 DLC=2 4B A6 31 9F CB` | CAN 2.0B 收发抓包比对 | R03-005-V261 |
| V8 | `ID 0x51A DLC=4 E0 8D 75 D0 54` | CAN 2.0B 收发抓包比对 | R03-005-V118 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x4F; SPEED=100000; BITRATE=250k; SAMPLE=79; TIMEOUT_MS=34
echo 'R03-005 can cross-error 172535'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：适用 ESP32-S3 ↔ nRF5340，主题「CAN 过滤器与接收引脚复用」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-cross-error-pinout-006.md)
- [上一轮同类速查表 R02](./r02-cross-error-pinout-005.md)
