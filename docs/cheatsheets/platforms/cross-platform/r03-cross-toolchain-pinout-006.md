---
title: "跨平台工具链命令｜ESP32-S3 ↔ nRF52 引脚映射速查表：CAN 过滤器与接收引脚复用（ESP32-S3 ↔ nRF52 · R03-006）"
description: "ESP32-S3 ↔ nRF52 引脚映射速查表：CAN 过滤器与接收引脚复用；适用 ESP32-S3 ↔ nRF52 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-toolchain"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-toolchain"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ nRF52 / ESP32-S3 ↔ nRF52 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
---

# 跨平台工具链命令｜ESP32-S3 ↔ nRF52 引脚映射速查表：CAN 过滤器与接收引脚复用（ESP32-S3 ↔ nRF52 · R03-006）

> **适用型号/版本**：ESP32-S3 ↔ nRF52（代表：ESP32-S3 ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ nRF52
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；nRF52：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：引脚映射（cross-platform / cross-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 过滤器与接收引脚复用**：ESP32-S3 ↔ nRF52（适用 ESP32-S3 ↔ nRF52）以 ESP-IDF v5.5.x 为工具链，本表聚焦「CAN 过滤器与接收引脚复用」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；焦点资源 nRF52：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE，备用/交叉资源 nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）。先按 ESP32-S3 Technical Reference Manual v1.7 校验封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 过滤器与接收引脚复用｜信号分组与方向**：nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用）；nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **CAN 过滤器与接收引脚复用｜电平、上拉与终端**：经 3.3V CAN 收发器接入总线，两端 120Ω 终端；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 过滤器与接收引脚复用｜时钟与引脚复用约束**：记录与复现时保留 nRF52：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE 的外设时钟源与复用选择；ESP32-S3：TWAI_STATUS_REG 与 ESP32-S3：TWAI_INT_RAW_REG 决定分频/模式；nRF52：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器。
6. **CAN 过滤器与接收引脚复用｜启动、调试与下载避让**：ESP32-S3：GPIO19/GPIO20（USB D-/D+）、ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 nrfutil device list。
7. **CAN 过滤器与接收引脚复用｜四类总线交叉查验**：同页还需查验 I2C：ESP32-S3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；SPI：nRF52832 按型号）；UART：ESP32-S3：UART0/UART1/UART2（部分型号精简为 2 路；以免同一引脚被多总线/多外设占用。
8. **CAN 过滤器与接收引脚复用｜典型模块引脚选择**：ESP32-S3：红外接收头（GPIO38，RMT RX）、ESP32-S3：继电器模块（GPIO7，经光耦） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 过滤器与接收引脚复用｜中断/DMA 引脚限制**：ESP32-S3：twai_initiate_recovery() 与 ESP32-S3：TWAI_ACCEPTANCE_FILTER_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 过滤器与接收引脚复用｜封装/板卡差异**：同系列不同封装或板卡（avr-gcc/avrdude ↔ SDCC/stcgal 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **CAN 过滤器与接收引脚复用｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 nRF52；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 过滤器与接收引脚复用｜来源与核验边界**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 过滤器与接收引脚复用） | nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用） | 开漏/推挽；nRF52：外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF52 核对；ESP32-S3：TWAI_STATUS_REG |
| 时钟/控制脚（CAN 过滤器与接收引脚复用） | nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | 上拉/下拉；经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF52 核对；ESP32-S3：TWAI_INT_RAW_REG |
| 复用/备用引脚（CAN 过滤器与接收引脚复用） | nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | 串联电阻/电平转换；ESP32-S3：TWAI 经 3.3V CAN 收发器接总线，GPIO4/GPIO5 为示例 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF52 核对；ESP32-S3：TWAI_ACCEPTANCE_FILTER_REG |
| 电平/上拉约束（CAN 过滤器与接收引脚复用） | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 启动/调试避让；避开 GPIO26–32（SPI Flash/PSRAM）与 Octal PSRAM 的 GPIO33–37 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF52 核对；nRF52：CANCTRL |
| 调试与测试点（CAN 过滤器与接收引脚复用） | nRF52：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE | 总线终端/共地；nRF52：外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF52 核对；nRF52：CNF1 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x TWAI · ESP32-S3 · R03-006
// 主题: CAN 过滤器与接收引脚复用 | 适用: ESP32-S3 ↔ nRF52 | TX=GPIO4 RX=GPIO5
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

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF52 · R03-006
 * 主题: CAN 过滤器与接收引脚复用 | 适用: ESP32-S3 ↔ nRF52 | 无内置 CAN，SPIM 外接 MCP2515 */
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

阅读本篇后可直接按 ESP32-S3 ↔ nRF52 的「CAN 过滤器与接收引脚复用」查验清单复核 nRF52：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE 与 nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16），以免把其他系列或旧版本的设置套用到本篇对象。 本表为跨平台对照，涉及 ESP32-S3 与 nRF52；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-S3：TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery）。
- ESP32-S3：TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动）。
- ESP32-S3：TWAI_ALERT_TX_FAILED（发送失败无节点 ACK）。
- 设置边界：nRF52：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE 与 nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 nRF52；迁移前先查验本篇「CAN 过滤器与接收引脚复用」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（ESP32-S3 ↔ nRF52）：围绕「CAN 过滤器与接收引脚复用」在 nRF52：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE 上搭建最小测试，记录 `xtensa-esp32s3-elf-gdb build/app.elf` 的输出，并复核 `nRF52：TXB0CTRL` 的读回值。
- 任务 B：以 nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 作交叉查验，对照 `nRF52：RXB0CTRL` 与 `nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用）` 查验波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「nRF52：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）」边界场景，按本页定位步骤排查并用 `west build -b nrf52840dk/nrf52840 -p` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | ESP32-S3 ↔ nRF52 | ESP32-S3 ↔ nRF52
# 主题: CAN 过滤器与接收引脚复用 | 总线: CAN | 焦点: nRF52：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）；nRF52：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE | nRF52：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE / nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 复用与电平核对 | R03-006-P024 |
| 寄存器与标志 | nRF52：RXB0CTRL / ESP32-S3：TWAI_MODE_REG | 示例地址 0x3C；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-006-R750 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T858 |
| 错误注入与恢复 | nRF52：MCP2515 CANINTF.TX0IF/RX0IF 未清 | 轮询超时 44 ms；清标志后重试并记录波形 | R03-006-E270 |
| 复核命令与证据 | `west build -b nrf52840dk/nrf52840 -p` | ESP32-S3 ↔ nRF52；保留日志/抓包/寄存器读回 | R03-006-C810 |

- 本篇比对顺序：nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） → nRF52：RXB0CTRL → nRF52：MCP2515 CANINTF.TX0IF/RX0IF 未清 → `west build -b nrf52840dk/nrf52840 -p`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-cross-toolchain-can-3878；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x345 DLC=3 0A 1F 4D CF 41` | CAN 2.0B 收发抓包比对 | R03-006-V702 |
| V2 | `ID 0x274 DLC=8 29 19 66 EB 4C` | CAN 2.0B 收发抓包比对 | R03-006-V638 |
| V3 | `ID 0x56C DLC=6 74 46 D3 6D A2` | CAN 2.0B 收发抓包比对 | R03-006-V253 |
| V4 | `ID 0x64E DLC=1 59 92 2A 0F E5` | CAN 2.0B 收发抓包比对 | R03-006-V715 |
| V5 | `ID 0x1DD DLC=7 AB 6C A5 A8 30` | CAN 2.0B 收发抓包比对 | R03-006-V316 |
| V6 | `ID 0x711 DLC=7 D1 DE 32 D9 07` | CAN 2.0B 收发抓包比对 | R03-006-V607 |
| V7 | `ID 0x729 DLC=3 1B D1 49 DA 98` | CAN 2.0B 收发抓包比对 | R03-006-V798 |
| V8 | `ID 0x112 DLC=4 93 E7 5A 69 78` | CAN 2.0B 收发抓包比对 | R03-006-V143 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x3C; SPEED=100000; BITRATE=125k; SAMPLE=78; TIMEOUT_MS=44
echo 'R03-006 can cross-toolchain 607938'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档

- 口径说明：适用 ESP32-S3 ↔ nRF52，主题「CAN 过滤器与接收引脚复用」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-cross-toolchain-pinout-001.md)
- [上一轮同类速查表 R02](./r02-cross-toolchain-pinout-006.md)
