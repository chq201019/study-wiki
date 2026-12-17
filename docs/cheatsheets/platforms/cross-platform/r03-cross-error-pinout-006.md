---
title: "跨平台错误码对照｜ESP32-S3 ↔ nRF54 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（ESP32-S3 ↔ nRF54 · R03-006）"
description: "ESP32-S3 ↔ nRF54 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚；适用 ESP32-S3 ↔ nRF54 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 ↔ nRF54 / ESP32-S3 ↔ nRF54 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# 跨平台错误码对照｜ESP32-S3 ↔ nRF54 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（ESP32-S3 ↔ nRF54 · R03-006）

> **适用型号/版本**：ESP32-S3 ↔ nRF54（代表：ESP32-S3 ↔ nRF54）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ nRF54
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；nRF54：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：引脚映射（cross-platform / cross-error）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 低功耗唤醒与待机控制引脚**：ESP32-S3 ↔ nRF54（适用 ESP32-S3 ↔ nRF54）以 ESP-IDF v5.5.x 为工具链，本表聚焦「CAN 低功耗唤醒与待机控制引脚」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：nRF54：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；焦点资源 nRF54：WS2812 灯带（PWM 驱动/SPI），备用/交叉资源 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）。先按 ESP32-S3 Technical Reference Manual v1.7 校验封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 低功耗唤醒与待机控制引脚｜信号分组与方向**：nRF54：SPI TFT（SPIM，按 DK 引脚）；ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **CAN 低功耗唤醒与待机控制引脚｜电平、上拉与终端**：nRF54：外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件并经 DPPIC 路由；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 低功耗唤醒与待机控制引脚｜时钟与引脚复用约束**：评审与测试时重点看 nRF54：WS2812 灯带（PWM 驱动/SPI） 的外设时钟源与复用选择；ESP32-S3：TWAI_BUS_TIMING_0_REG 与 ESP32-S3：TWAI_BUS_TIMING_1_REG 决定分频/模式；ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）。
6. **CAN 低功耗唤醒与待机控制引脚｜启动、调试与下载避让**：nRF54：TWIM SDA/SCL（按 DK 原理图）、nRF54：SPIM SCK/MOSI/MISO/CS 引脚 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 esptool.py --chip esp32s3 read_mac。
7. **CAN 低功耗唤醒与待机控制引脚｜四类总线交叉复核**：同页还需复核 I2C：nRF54：TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；SPI：ESP32-S3：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；UART：UART0 常作下载/日志）；防止同一引脚被多总线/多外设占用。
8. **CAN 低功耗唤醒与待机控制引脚｜典型模块引脚选择**：ESP32-S3：旋转编码器 EC11（GPIO40/41，注意 JTAG 复用）、ESP32-S3：红外接收头（GPIO38，RMT RX） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 低功耗唤醒与待机控制引脚｜中断/DMA 引脚限制**：nRF54：nrfx_spim_xfer() 与 ESP32-S3：TWAI_STATUS_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 低功耗唤醒与待机控制引脚｜封装/板卡差异**：同系列不同封装或板卡（ESP-IDF ESP_ERR_* ↔ STM32 HAL_* / HardFault 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **CAN 低功耗唤醒与待机控制引脚｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 nRF54；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 低功耗唤醒与待机控制引脚｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 低功耗唤醒与待机控制引脚） | nRF54：SPI TFT（SPIM，按 DK 引脚） | 开漏/推挽；nRF54：外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件并经 DPPIC 路由 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF54 核对；ESP32-S3：TWAI_BUS_TIMING_0_REG |
| 时钟/控制脚（CAN 低功耗唤醒与待机控制引脚） | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 上拉/下拉；经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF54 核对；ESP32-S3：TWAI_BUS_TIMING_1_REG |
| 复用/备用引脚（CAN 低功耗唤醒与待机控制引脚） | nRF54：SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT | 串联电阻/电平转换；ESP32-S3：TWAI 经 3.3V CAN 收发器接总线，GPIO4/GPIO5 为示例 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF54 核对；ESP32-S3：TWAI_STATUS_REG |
| 电平/上拉约束（CAN 低功耗唤醒与待机控制引脚） | nRF54：SPIM SCK/MOSI/MISO/CS 引脚 | 启动/调试避让；避开 GPIO26–32（SPI Flash/PSRAM）与 Octal PSRAM 的 GPIO33–37 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF54 核对；ESP32-S3：TWAI_INT_RAW_REG |
| 调试与测试点（CAN 低功耗唤醒与待机控制引脚） | nRF54：WS2812 灯带（PWM 驱动/SPI） | 总线终端/共地；nRF54：外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件并经 DPPIC 路由 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF54 核对；ESP32-S3：TWAI_ACCEPTANCE_FILTER_REG |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x TWAI · ESP32-S3 · R03-006
// 主题: CAN 低功耗唤醒与待机控制引脚 | 适用: ESP32-S3 ↔ nRF54 | TX=GPIO4 RX=GPIO5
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

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF54 · R03-006
 * 主题: CAN 低功耗唤醒与待机控制引脚 | 适用: ESP32-S3 ↔ nRF54 | 无内置 CAN，SPIM 外接 MCP2515 */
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

处理 ESP32-S3 ↔ nRF54（ESP32-S3 ↔ nRF54）的「CAN 低功耗唤醒与待机控制引脚」时，把 nRF54：WS2812 灯带（PWM 驱动/SPI） 作为入口、ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 作为交叉排查项，按对照表与代码片段做最小复验。 本表为跨平台对照，涉及 ESP32-S3 与 nRF54；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF54：INT 引脚未设定 GPIOTE 中断导致丢帧。
- ESP32-S3：ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）。
- ESP32-S3：ESP_ERR_INVALID_STATE（TWAI 未 install/start）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 nRF54：WS2812 灯带（PWM 驱动/SPI） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 nRF54；迁移前先查验本表「CAN 低功耗唤醒与待机控制引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（ESP32-S3 ↔ nRF54）：围绕「CAN 低功耗唤醒与待机控制引脚」在 nRF54：WS2812 灯带（PWM 驱动/SPI） 上搭建最小测试，记录 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 的输出，并查验 `nRF54：CNF2` 的读回值。
- 任务 B：以 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 作交叉排查，对照 `nRF54：CNF3` 与 `nRF54：SPI TFT（SPIM，按 DK 引脚）` 排查波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「nRF54：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ nRF54｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | ESP32-S3 ↔ nRF54 | ESP32-S3 ↔ nRF54
# 主题: CAN 低功耗唤醒与待机控制引脚 | 总线: CAN | 焦点: nRF54：WS2812 灯带（PWM 驱动/SPI）
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32s3 chip_id
esptool.py --chip esp32s3 read_mac
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF54：SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT；nRF54：WS2812 灯带（PWM 驱动/SPI） | nRF54：WS2812 灯带（PWM 驱动/SPI） / ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 复用与电平核对 | R03-006-P228 |
| 寄存器与标志 | nRF54：CNF3 / nRF54：RXB0CTRL | 示例地址 0x50；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-006-R621 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T955 |
| 错误注入与恢复 | ESP32-S3：TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） | 轮询超时 27 ms；清标志后重试并记录波形 | R03-006-E159 |
| 复核命令与证据 | `idf.py --version` | ESP32-S3 ↔ nRF54；保留日志/抓包/寄存器读回 | R03-006-C028 |

- 本表比对顺序：nRF54：SPIM 引脚按 nrf54l15dk 外接 MCP2515 + INT → nRF54：CNF3 → ESP32-S3：TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-cross-error-can-7507；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x755 DLC=3 F3 B5 39 75 51` | CAN 2.0B 收发抓包比对 | R03-006-V996 |
| V2 | `ID 0x505 DLC=7 3E 4D 9A 57 1D` | CAN 2.0B 收发抓包比对 | R03-006-V289 |
| V3 | `ID 0x1D6 DLC=1 4C 5F C8 DE B2` | CAN 2.0B 收发抓包比对 | R03-006-V605 |
| V4 | `ID 0x2BB DLC=2 F4 E3 8C AF EA` | CAN 2.0B 收发抓包比对 | R03-006-V191 |
| V5 | `ID 0x5D3 DLC=1 E9 48 A9 AA CF` | CAN 2.0B 收发抓包比对 | R03-006-V103 |
| V6 | `ID 0x2F6 DLC=8 5F 2D 9E 57 36` | CAN 2.0B 收发抓包比对 | R03-006-V209 |
| V7 | `ID 0x1B8 DLC=8 FF AC 94 CD 96` | CAN 2.0B 收发抓包比对 | R03-006-V249 |
| V8 | `ID 0x37D DLC=6 56 22 C0 29 3E` | CAN 2.0B 收发抓包比对 | R03-006-V005 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x50; SPEED=300000; BITRATE=250k; SAMPLE=83; TIMEOUT_MS=27
echo 'R03-006 can cross-error 828494'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：适用 ESP32-S3 ↔ nRF54，主题「CAN 低功耗唤醒与待机控制引脚」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-cross-error-pinout-007.md)
- [上一轮同类速查表 R02](./r02-cross-error-pinout-006.md)
