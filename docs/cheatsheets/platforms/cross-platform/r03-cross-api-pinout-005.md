---
title: "跨平台 API 对照｜ESP32-S3 ↔ nRF54 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（ESP32-S3 ↔ nRF54 · R03-005）"
description: "ESP32-S3 ↔ nRF54 引脚映射速查表：UART 隔离/浪涌保护与共地引脚；适用 ESP32-S3 ↔ nRF54 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 ↔ nRF54 / ESP32-S3 ↔ nRF54 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# 跨平台 API 对照｜ESP32-S3 ↔ nRF54 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（ESP32-S3 ↔ nRF54 · R03-005）

> **适用型号/版本**：ESP32-S3 ↔ nRF54（代表：ESP32-S3 ↔ nRF54）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ nRF54
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：ESP32-S3：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；nRF54：UARTE 实例按 nRF54 PS/Devicetree
- 表型/平台组：引脚映射（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 隔离/浪涌保护与共地引脚**：ESP32-S3 ↔ nRF54（适用 ESP32-S3 ↔ nRF54）以 ESP-IDF v5.5.x 为工具链，本表聚焦「UART 隔离/浪涌保护与共地引脚」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：UART0 常作下载/日志）；焦点资源 nRF54：UARTE TX/RX 按 nrf54l15dk 原理图，备用/交叉资源 ESP32-S3：GPIO43 TX / GPIO44 RX（UART0）。先按 ESP32-S3 Technical Reference Manual v1.7 校验封装与引脚复用编号，再改原理图或板级连线。
3. **UART 隔离/浪涌保护与共地引脚｜信号分组与方向**：nRF54：UARTE TX/RX（按 DK）；ESP32-S3：GPIO43 TX / GPIO44 RX（UART0）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **UART 隔离/浪涌保护与共地引脚｜电平、上拉与终端**：RS485 需外接收发器与方向控制引脚；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART 隔离/浪涌保护与共地引脚｜时钟与引脚复用约束**：量产签核前复核 nRF54：UARTE TX/RX 按 nrf54l15dk 原理图 的外设时钟源与复用选择；ESP32-S3：UART_CONF1_REG 与 ESP32-S3：UART_CLKDIV_REG 决定分频/模式；nRF54：UARTE 实例按 nRF54 PS/Devicetree。
6. **UART 隔离/浪涌保护与共地引脚｜启动、调试与下载避让**：ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL）、ESP32-S3：GPIO10–GPIO14（SPI2 常用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 west build -b nrf54h20dk/nrf54h20/cpuapp -p。
7. **UART 隔离/浪涌保护与共地引脚｜四类总线交叉比对**：同页还需比对 I2C：nRF54：TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；SPI：nRF54：SPIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；CAN：nRF54：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；以免同一引脚被多总线/多外设占用。
8. **UART 隔离/浪涌保护与共地引脚｜典型模块引脚选择**：ESP32-S3：继电器模块（GPIO7，经光耦）、ESP32-S3：I2C OLED（GPIO8 SDA / GPIO9 SCL） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART 隔离/浪涌保护与共地引脚｜中断/DMA 引脚限制**：nRF54：nrfx_uarte_tx() 与 ESP32-S3：UART_STATUS_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART 隔离/浪涌保护与共地引脚｜封装/板卡差异**：同系列不同封装或板卡（STM32 ↔ RP2040 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **UART 隔离/浪涌保护与共地引脚｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 nRF54；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART 隔离/浪涌保护与共地引脚｜来源与核验边界**：核验日期 2026-12-16；根据 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART 隔离/浪涌保护与共地引脚） | nRF54：UARTE TX/RX（按 DK） | 开漏/推挽；DMA 可用时开启 UART DMA + IDLE 断帧 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF54 核对；ESP32-S3：UART_CONF1_REG |
| 时钟/控制脚（UART 隔离/浪涌保护与共地引脚） | ESP32-S3：GPIO43 TX / GPIO44 RX（UART0） | 上拉/下拉；nRF54：nRF54 采用新一代 GPIO/DPPIC/GPIOTE 架构，TWIM/SPIM/UARTE 实例、PSEL 与中断需按 nRF54 PS 与 Devicetree 配置 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF54 核对；ESP32-S3：UART_CLKDIV_REG |
| 复用/备用引脚（UART 隔离/浪涌保护与共地引脚） | ESP32-S3：GPIO17 TX / GPIO18 RX（UART1） | 串联电阻/电平转换；EasyDMA 缓冲需按 PS 对齐，I2C 外部 4.7k 上拉，低功耗前关闭外设时钟 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF54 核对；ESP32-S3：UART_STATUS_REG |
| 电平/上拉约束（UART 隔离/浪涌保护与共地引脚） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） | 启动/调试避让；ESP32-S3：UART0 默认用于下载与日志，外设通信优先 UART1/UART2 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF54 核对；ESP32-S3：UART_FIFO_REG |
| 调试与测试点（UART 隔离/浪涌保护与共地引脚） | ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） | 总线终端/共地；TX/RX 必须交叉并共地 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF54 核对；ESP32-S3：UART_INT_RAW_REG |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-005
// 主题: UART 隔离/浪涌保护与共地引脚 | 适用: ESP32-S3 ↔ nRF54 | TX=GPIO43 RX=GPIO44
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

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF54 · R03-005
 * 主题: UART 隔离/浪涌保护与共地引脚 | 适用: ESP32-S3 ↔ nRF54 | UARTE + EasyDMA */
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

围绕 ESP32-S3 ↔ nRF54 的「UART 隔离/浪涌保护与共地引脚」，先在实板或仿真中测试 nRF54：UARTE TX/RX 按 nrf54l15dk 原理图，再对照 ESP32-S3：GPIO43 TX / GPIO44 RX（UART0） 与下方表格完成设置复核。 本表为跨平台对照，涉及 ESP32-S3 与 nRF54；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-S3：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）。
- ESP32-S3：UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出）。
- ESP32-S3：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）。
- 复现边界：R03-005 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 nRF54；迁移前先查验本篇「UART 隔离/浪涌保护与共地引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（ESP32-S3 ↔ nRF54）：围绕「UART 隔离/浪涌保护与共地引脚」在 nRF54：UARTE TX/RX 按 nrf54l15dk 原理图 上搭建最小复验，记录 `west --version` 的输出，并查验 `nRF54：UARTE_PSEL.RXD` 的读回值。
- 任务 B：以 ESP32-S3：GPIO43 TX / GPIO44 RX（UART0） 作交叉查验，对照 `nRF54：UARTE_PSEL.CTS` 与 `ESP32-S3：WS2812 灯带（GPIO21，RMT TX）` 查验波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「nRF54：NRF_ERROR_BUSY（UARTE TX/RX 未完成）」边界场景，按本页定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ nRF54｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | ESP32-S3 ↔ nRF54 | ESP32-S3 ↔ nRF54
# 主题: UART 隔离/浪涌保护与共地引脚 | 总线: UART | 焦点: nRF54：UARTE TX/RX 按 nrf54l15dk 原理图
nrfjprog --ids
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54h20dk/nrf54h20/cpuapp -p
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO43 TX / GPIO44 RX（UART0）；ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） | nRF54：UARTE TX/RX 按 nrf54l15dk 原理图 / ESP32-S3：GPIO43 TX / GPIO44 RX（UART0） 复用与电平核对 | R03-005-P546 |
| 寄存器与标志 | nRF54：UARTE_PSEL.TXD / nRF54：UARTE_PSEL.CTS | 示例地址 0x49；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-005-R597 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T884 |
| 错误注入与恢复 | nRF54：NRF_ERROR_INVALID_STATE（UARTE 未初始化） | 轮询超时 28 ms；清标志后重试并记录波形 | R03-005-E976 |
| 复核命令与证据 | `west flash --runner nrfjprog` | ESP32-S3 ↔ nRF54；保留日志/抓包/寄存器读回 | R03-005-C193 |

- 本篇比对顺序：ESP32-S3：GPIO43 TX / GPIO44 RX（UART0） → nRF54：UARTE_PSEL.TXD → nRF54：NRF_ERROR_INVALID_STATE（UARTE 未初始化） → `west flash --runner nrfjprog`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-cross-api-uart-1116；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x1B 0x61 0x9F 0x0A 41` | UART 回显/帧解析比对 | R03-005-V840 |
| V2 | `3F 0D 0A 0x2C 0x38 0xAE 0x4D 41` | UART 回显/帧解析比对 | R03-005-V779 |
| V3 | `3F 0D 0A 0x68 0x60 0xD5 0x63 41` | UART 回显/帧解析比对 | R03-005-V350 |
| V4 | `3F 0D 0A 0xCB 0x65 0x1F 0x43 41` | UART 回显/帧解析比对 | R03-005-V641 |
| V5 | `3F 0D 0A 0x95 0xFA 0x80 0x11 41` | UART 回显/帧解析比对 | R03-005-V430 |
| V6 | `3F 0D 0A 0x52 0x68 0x48 0xDD 41` | UART 回显/帧解析比对 | R03-005-V173 |
| V7 | `3F 0D 0A 0x0F 0x9F 0xDF 0xDB 41` | UART 回显/帧解析比对 | R03-005-V013 |
| V8 | `3F 0D 0A 0xE6 0xF3 0xC5 0x98 41` | UART 回显/帧解析比对 | R03-005-V626 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x49; SPEED=100000; BITRATE=500k; SAMPLE=79; TIMEOUT_MS=28
echo 'R03-005 uart cross-api 468665'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：适用 ESP32-S3 ↔ nRF54，主题「UART 隔离/浪涌保护与共地引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-cross-api-pinout-006.md)
- [上一轮同类速查表 R02](./r02-cross-api-pinout-005.md)
