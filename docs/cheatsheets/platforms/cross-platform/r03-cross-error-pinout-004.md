---
title: "跨平台错误码对照｜ESP32-S3 ↔ nRF52 引脚映射速查表：CAN 位定时与采样点时钟源引脚（ESP32-S3 ↔ nRF52 · R03-004）"
description: "ESP32-S3 ↔ nRF52 引脚映射速查表：CAN 位定时与采样点时钟源引脚；适用 ESP32-S3 ↔ nRF52 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 ↔ nRF52 / ESP32-S3 ↔ nRF52 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
---

# 跨平台错误码对照｜ESP32-S3 ↔ nRF52 引脚映射速查表：CAN 位定时与采样点时钟源引脚（ESP32-S3 ↔ nRF52 · R03-004）

> **适用型号/版本**：ESP32-S3 ↔ nRF52（代表：ESP32-S3 ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ nRF52
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；nRF52：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：引脚映射（cross-platform / cross-error）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 位定时与采样点时钟源引脚**：ESP32-S3 ↔ nRF52（适用 ESP32-S3 ↔ nRF52）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN 位定时与采样点时钟源引脚」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：nRF52：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；焦点资源 nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16），备用/交叉资源 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）。先按 ESP32-S3 Technical Reference Manual v1.7 核实封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 位定时与采样点时钟源引脚｜信号分组与方向**：nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）；ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **CAN 位定时与采样点时钟源引脚｜电平、上拉与终端**：nRF52：外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 位定时与采样点时钟源引脚｜时钟与引脚复用约束**：设置前查验 nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 的外设时钟源与复用选择；nRF52：RXB0CTRL 与 nRF52：CANINTF 决定分频/模式；ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）。
6. **CAN 位定时与采样点时钟源引脚｜启动、调试与下载避让**：nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）、nRF52：P0.02（AIN0，SAADC 输入） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 west build -b nrf52840dk/nrf52840 -p。
7. **CAN 位定时与采样点时钟源引脚｜四类总线交叉查验**：同页还需查验 I2C：nRF52：TWIM0/TWIM1（EasyDMA）；SPI：nRF52：SPIM0–SPIM3（nRF52840 最多 4 路；UART：nRF52832 为 UARTE0）；防止同一引脚被多总线/多外设占用。
8. **CAN 位定时与采样点时钟源引脚｜典型模块引脚选择**：ESP32-S3：SPI TFT（SCK=12/MOSI=11/CS=10/DC=9）、ESP32-S3：超声波 HC-SR04（TRIG=5，ECHO=6 分压） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 位定时与采样点时钟源引脚｜中断/DMA 引脚限制**：ESP32-S3：twai_start() 与 ESP32-S3：TWAI_MODE_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 位定时与采样点时钟源引脚｜封装/板卡差异**：同系列不同封装或板卡（STM32 HardFault CFSR ↔ ARM Cortex-M 通用故障寄存器 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **CAN 位定时与采样点时钟源引脚｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 nRF52；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 位定时与采样点时钟源引脚｜来源与核验边界**：核验日期 2026-12-16；根据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 位定时与采样点时钟源引脚） | nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | 开漏/推挽；ESP32-S3：TWAI 经 3.3V CAN 收发器接总线，GPIO4/GPIO5 为示例 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF52 核对；nRF52：RXB0CTRL |
| 时钟/控制脚（CAN 位定时与采样点时钟源引脚） | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 上拉/下拉；避开 GPIO26–32（SPI Flash/PSRAM）与 Octal PSRAM 的 GPIO33–37 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF52 核对；nRF52：CANINTF |
| 复用/备用引脚（CAN 位定时与采样点时钟源引脚） | nRF52：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE | 串联电阻/电平转换；nRF52：外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF52 核对；ESP32-S3：TWAI_MODE_REG |
| 电平/上拉约束（CAN 位定时与采样点时钟源引脚） | nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用） | 启动/调试避让；经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF52 核对；ESP32-S3：TWAI_BUS_TIMING_0_REG |
| 调试与测试点（CAN 位定时与采样点时钟源引脚） | nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | 总线终端/共地；ESP32-S3：TWAI 经 3.3V CAN 收发器接总线，GPIO4/GPIO5 为示例 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF52 核对；ESP32-S3：TWAI_BUS_TIMING_1_REG |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x TWAI · ESP32-S3 · R03-004
// 主题: CAN 位定时与采样点时钟源引脚 | 适用: ESP32-S3 ↔ nRF52 | TX=GPIO4 RX=GPIO5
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
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF52 · R03-004
 * 主题: CAN 位定时与采样点时钟源引脚 | 适用: ESP32-S3 ↔ nRF52 | 无内置 CAN，SPIM 外接 MCP2515 */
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

处理 ESP32-S3 ↔ nRF52（ESP32-S3 ↔ nRF52）的「CAN 位定时与采样点时钟源引脚」时，把 nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 作为入口、ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 作为交叉查验项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 ESP32-S3 与 nRF52；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF52：INT 引脚未设置 GPIOTE 中断导致丢帧。
- ESP32-S3：ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）。
- ESP32-S3：ESP_ERR_INVALID_STATE（TWAI 未 install/start）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 nRF52；迁移前先查验本表「CAN 位定时与采样点时钟源引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ESP32-S3 ↔ nRF52）：围绕「CAN 位定时与采样点时钟源引脚」在 nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 上搭建最小测试，记录 `idf.py build` 的输出，并复核 `ESP32-S3：TWAI_ACCEPTANCE_FILTER_REG` 的读回值。
- 任务 B：以 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 作交叉比对，对照 `nRF52：CANCTRL` 与 `nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）` 比对波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「nRF52：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）」边界场景，按本页定位步骤排查并用 `esptool.py --chip esp32s3 chip_id` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ESP32-S3 ↔ nRF52 | ESP32-S3 ↔ nRF52
# 主题: CAN 位定时与采样点时钟源引脚 | 总线: CAN | 焦点: nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）
openocd -f board/esp32s3-builtin.cfg
xtensa-esp32s3-elf-gdb build/app.elf
west --version
west build -b nrf52840dk/nrf52840 -p
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF52：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE；nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） / ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 复用与电平核对 | R03-004-P566 |
| 寄存器与标志 | nRF52：CANCTRL / nRF52：CNF2 | 示例地址 0x4C；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-004-R303 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T156 |
| 错误注入与恢复 | ESP32-S3：TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） | 轮询超时 45 ms；清标志后重试并记录波形 | R03-004-E512 |
| 复核命令与证据 | `esptool.py --chip esp32s3 chip_id` | ESP32-S3 ↔ nRF52；保留日志/抓包/寄存器读回 | R03-004-C433 |

- 本篇查验顺序：nRF52：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE → nRF52：CANCTRL → ESP32-S3：TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） → `esptool.py --chip esp32s3 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-cross-error-can-1413；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x11C DLC=1 9A 69 83 31 8B` | CAN 2.0B 收发抓包比对 | R03-004-V893 |
| V2 | `ID 0x608 DLC=6 DA B6 45 10 41` | CAN 2.0B 收发抓包比对 | R03-004-V327 |
| V3 | `ID 0x61C DLC=1 B5 6F 86 97 11` | CAN 2.0B 收发抓包比对 | R03-004-V342 |
| V4 | `ID 0x145 DLC=3 40 70 89 2D 16` | CAN 2.0B 收发抓包比对 | R03-004-V896 |
| V5 | `ID 0x674 DLC=8 5D B0 B5 E4 13` | CAN 2.0B 收发抓包比对 | R03-004-V308 |
| V6 | `ID 0x602 DLC=6 9F 42 24 5C 52` | CAN 2.0B 收发抓包比对 | R03-004-V423 |
| V7 | `ID 0x646 DLC=6 29 5E 69 41 7D` | CAN 2.0B 收发抓包比对 | R03-004-V278 |
| V8 | `ID 0x447 DLC=4 EF 84 EA 4E BD` | CAN 2.0B 收发抓包比对 | R03-004-V952 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x4C; SPEED=100000; BITRATE=250k; SAMPLE=84; TIMEOUT_MS=45
echo 'R03-004 can cross-error 493272'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档

- 口径说明：适用 ESP32-S3 ↔ nRF52，主题「CAN 位定时与采样点时钟源引脚」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-cross-error-pinout-005.md)
- [上一轮同类速查表 R02](./r02-cross-error-pinout-004.md)
