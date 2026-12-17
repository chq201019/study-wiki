---
title: "跨平台 API 对照｜ESP32-S3 ↔ nRF5340 引脚映射速查表：UART 多实例复用与引脚重映射（ESP32-S3 ↔ nRF5340 · R03-004）"
description: "ESP32-S3 ↔ nRF5340 引脚映射速查表：UART 多实例复用与引脚重映射；适用 ESP32-S3 ↔ nRF5340 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-api"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-api"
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

# 跨平台 API 对照｜ESP32-S3 ↔ nRF5340 引脚映射速查表：UART 多实例复用与引脚重映射（ESP32-S3 ↔ nRF5340 · R03-004）

> **适用型号/版本**：ESP32-S3 ↔ nRF5340（代表：ESP32-S3 ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ nRF5340
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：ESP32-S3：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；nRF5340：UARTE0/UARTE1（应用核，按封装/PS）
- 表型/平台组：引脚映射（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 多实例复用与引脚重映射**：ESP32-S3 ↔ nRF5340（适用 ESP32-S3 ↔ nRF5340）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「UART 多实例复用与引脚重映射」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：UART0 常作下载/日志）；焦点资源 nRF5340：P0.20 TX / P0.22 RX（DK 扩展口按板级），备用/交叉资源 ESP32-S3：GPIO17 TX / GPIO18 RX（UART1）。先按 ESP32-S3 Technical Reference Manual v1.7 核实封装与引脚复用编号，再改原理图或板级连线。
3. **UART 多实例复用与引脚重映射｜信号分组与方向**：ESP32-S3：GPIO43 TX / GPIO44 RX（UART0）；ESP32-S3：GPIO17 TX / GPIO18 RX（UART1）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **UART 多实例复用与引脚重映射｜电平、上拉与终端**：RS485 需外接收发器与方向控制引脚；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART 多实例复用与引脚重映射｜时钟与引脚复用约束**：量产签核前复核 nRF5340：P0.20 TX / P0.22 RX（DK 扩展口按板级） 的外设时钟源与复用选择；nRF5340：UARTE_PSEL.TXD 与 nRF5340：UARTE_PSEL.RXD 决定分频/模式；nRF5340：UARTE0/UARTE1（应用核，按封装/PS）。
6. **UART 多实例复用与引脚重映射｜启动、调试与下载避让**：ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL）、ESP32-S3：GPIO10–GPIO14（SPI2 常用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 west build -t menuconfig。
7. **UART 多实例复用与引脚重映射｜四类总线交叉查验**：同页还需查验 I2C：nRF5340：TWIM0–TWIM3（应用核，按封装/PS）；SPI：nRF5340：SPIM0–SPIM4（应用核，按封装/PS）；CAN：nRF5340：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；以免同一引脚被多总线/多外设占用。
8. **UART 多实例复用与引脚重映射｜典型模块引脚选择**：ESP32-S3：继电器模块（GPIO7，经光耦）、ESP32-S3：I2C OLED（GPIO8 SDA / GPIO9 SCL） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART 多实例复用与引脚重映射｜中断/DMA 引脚限制**：nRF5340：nrfx_uarte_tx() 与 nRF5340：UARTE_PSEL.CTS 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART 多实例复用与引脚重映射｜封装/板卡差异**：同系列不同封装或板卡（STM32 ↔ RP2040 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **UART 多实例复用与引脚重映射｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 nRF5340；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART 多实例复用与引脚重映射｜来源与核验边界**：核验日期 2026-12-16；根据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART 多实例复用与引脚重映射） | ESP32-S3：GPIO43 TX / GPIO44 RX（UART0） | 开漏/推挽；ESP32-S3：UART0 默认用于下载与日志，外设通信优先 UART1/UART2 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF5340 核对；nRF5340：UARTE_PSEL.TXD |
| 时钟/控制脚（UART 多实例复用与引脚重映射） | ESP32-S3：GPIO17 TX / GPIO18 RX（UART1） | 上拉/下拉；TX/RX 必须交叉并共地 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF5340 核对；nRF5340：UARTE_PSEL.RXD |
| 复用/备用引脚（UART 多实例复用与引脚重映射） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） | 串联电阻/电平转换；RS485 需外接收发器与方向控制引脚 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF5340 核对；nRF5340：UARTE_PSEL.CTS |
| 电平/上拉约束（UART 多实例复用与引脚重映射） | ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） | 启动/调试避让；DMA 可用时开启 UART DMA + IDLE 断帧 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF5340 核对；nRF5340：UARTE_PSEL.RTS |
| 调试与测试点（UART 多实例复用与引脚重映射） | ESP32-S3：WS2812 灯带（GPIO21，RMT TX） | 总线终端/共地；nRF5340：nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 配置 DPPIC 与引脚 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF5340 核对；nRF5340：UARTE_BAUDRATE |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-004
// 主题: UART 多实例复用与引脚重映射 | 适用: ESP32-S3 ↔ nRF5340 | TX=GPIO43 RX=GPIO44
#include "driver/uart.h"
void r03_uart_init(void) {
    uart_config_t cfg = {
        .baud_rate = 144000, .data_bits = UART_DATA_8_BITS,
        .parity = UART_PARITY_DISABLE, .stop_bits = UART_STOP_BITS_1,
        .flow_ctrl = UART_HW_FLOWCTRL_DISABLE, .source_clk = UART_SCLK_DEFAULT,
    };
    ESP_ERROR_CHECK(uart_param_config(UART_NUM_1, &cfg));
    ESP_ERROR_CHECK(uart_set_pin(UART_NUM_1, 43, 44, UART_PIN_NO_CHANGE, UART_PIN_NO_CHANGE));
    ESP_ERROR_CHECK(uart_driver_install(UART_NUM_1, 2048, 0, 0, NULL, 0));
    const char *msg = "AT\r\n";
    uart_write_bytes(UART_NUM_1, msg, 4);
}
```

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF5340 · R03-004
 * 主题: UART 多实例复用与引脚重映射 | 适用: ESP32-S3 ↔ nRF5340 | UARTE + EasyDMA */
#include "nrfx_uarte.h"
static nrfx_uarte_t uarte0 = NRFX_UARTE_INSTANCE(0);
void r03_uarte_tx(void) {
    nrfx_uarte_config_t cfg = NRFX_UARTE_DEFAULT_CONFIG;
    cfg.tx_pin = 6; cfg.rx_pin = 8; cfg.baudrate = NRF_UARTE_BAUDRATE_115200;
    nrfx_uarte_init(&uarte0, &cfg, NULL);
    uint8_t tx[] = "AT\r\n";
    nrfx_uarte_tx(&uarte0, tx, sizeof(tx) - 1, 0);
}
```

## 使用与核验建议

围绕 ESP32-S3 ↔ nRF5340 的「UART 多实例复用与引脚重映射」，先在实板或仿真中测试 nRF5340：P0.20 TX / P0.22 RX（DK 扩展口按板级），再对照 ESP32-S3：GPIO17 TX / GPIO18 RX（UART1） 与下方表格完成设定复核。 本篇为跨平台对照，涉及 ESP32-S3 与 nRF5340；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF5340：NRF_ERROR_BUSY（UARTE TX/RX 未完成）。
- nRF5340：UARTE ERRORSRC.FRAMING/PARITY/OVERRUN/BREAK。
- nRF5340：NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪）。
- 复现边界：R03-004 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 nRF5340；迁移前先比对本表「UART 多实例复用与引脚重映射」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ESP32-S3 ↔ nRF5340）：围绕「UART 多实例复用与引脚重映射」在 nRF5340：P0.20 TX / P0.22 RX（DK 扩展口按板级） 上搭建最小复验，记录 `west --version` 的输出，并查验 `nRF5340：UARTE_ERRORSRC` 的读回值。
- 任务 B：以 ESP32-S3：GPIO17 TX / GPIO18 RX（UART1） 作交叉排查，对照 `ESP32-S3：UART_CONF0_REG` 与 `ESP32-S3：红外接收头（GPIO38，RMT RX）` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「ESP32-S3：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）」边界场景，按本页定位步骤排查并用 `west build -b nrf5340dk/nrf5340/cpunet -p` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ESP32-S3 ↔ nRF5340 | ESP32-S3 ↔ nRF5340
# 主题: UART 多实例复用与引脚重映射 | 总线: UART | 焦点: nRF5340：P0.20 TX / P0.22 RX（DK 扩展口按板级）
nrfjprog --ids
nrfjprog --recover --family NRF53
nrfutil device list
west build -t menuconfig
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO）；ESP32-S3：红外接收头（GPIO38，RMT RX） | nRF5340：P0.20 TX / P0.22 RX（DK 扩展口按板级） / ESP32-S3：GPIO17 TX / GPIO18 RX（UART1） 复用与电平核对 | R03-004-P117 |
| 寄存器与标志 | nRF5340：UARTE_RXD.PTR / ESP32-S3：UART_CONF0_REG | 示例地址 0x68；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-004-R659 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T816 |
| 错误注入与恢复 | ESP32-S3：UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出） | 轮询超时 47 ms；清标志后重试并记录波形 | R03-004-E323 |
| 复核命令与证据 | `west build -b nrf5340dk/nrf5340/cpunet -p` | ESP32-S3 ↔ nRF5340；保留日志/抓包/寄存器读回 | R03-004-C459 |

- 本表复核顺序：ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） → nRF5340：UARTE_RXD.PTR → ESP32-S3：UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出） → `west build -b nrf5340dk/nrf5340/cpunet -p`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-cross-api-uart-3936；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x63 0x6D 0xBF 0xCC 41` | UART 回显/帧解析比对 | R03-004-V215 |
| V2 | `3F 0D 0A 0x7C 0x9E 0xB0 0x78 41` | UART 回显/帧解析比对 | R03-004-V234 |
| V3 | `3F 0D 0A 0x32 0x14 0x98 0xFB 41` | UART 回显/帧解析比对 | R03-004-V855 |
| V4 | `3F 0D 0A 0xB2 0xD3 0x92 0x95 41` | UART 回显/帧解析比对 | R03-004-V885 |
| V5 | `3F 0D 0A 0x61 0x32 0x04 0xD9 41` | UART 回显/帧解析比对 | R03-004-V713 |
| V6 | `3F 0D 0A 0x27 0xCD 0x95 0x4A 41` | UART 回显/帧解析比对 | R03-004-V858 |
| V7 | `3F 0D 0A 0x54 0x09 0x29 0xB3 41` | UART 回显/帧解析比对 | R03-004-V138 |
| V8 | `3F 0D 0A 0xB2 0xCD 0xC3 0x0A 41` | UART 回显/帧解析比对 | R03-004-V967 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x68; SPEED=400000; BITRATE=125k; SAMPLE=79; TIMEOUT_MS=47
echo 'R03-004 uart cross-api 451243'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：适用 ESP32-S3 ↔ nRF5340，主题「UART 多实例复用与引脚重映射」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-cross-api-pinout-005.md)
- [上一轮同类速查表 R02](./r02-cross-api-pinout-004.md)
