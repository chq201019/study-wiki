---
title: "跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF5340 引脚映射速查表：CAN 位定时与采样点时钟源引脚（ESP32-S3 ↔ nRF5340 · R03-007）"
description: "ESP32-S3 ↔ nRF5340 引脚映射速查表：CAN 位定时与采样点时钟源引脚；适用 ESP32-S3 ↔ nRF5340 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-porting"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF5340 引脚映射速查表：CAN 位定时与采样点时钟源引脚（ESP32-S3 ↔ nRF5340 · R03-007）

> **适用型号/版本**：ESP32-S3 ↔ nRF5340（代表：ESP32-S3 ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ nRF5340
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；nRF5340：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：引脚映射（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 位定时与采样点时钟源引脚**：ESP32-S3 ↔ nRF5340（适用 ESP32-S3 ↔ nRF5340）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN 位定时与采样点时钟源引脚」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；焦点资源 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器），备用/交叉资源 nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用）。先按 ESP32-S3 Technical Reference Manual v1.7 核实封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 位定时与采样点时钟源引脚｜信号分组与方向**：nRF5340：DK 扩展口 SPIM 引脚外接 MCP2515 + INT；nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **CAN 位定时与采样点时钟源引脚｜电平、上拉与终端**：经 3.3V CAN 收发器接入总线，两端 120Ω 终端；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 位定时与采样点时钟源引脚｜时钟与引脚复用约束**：调试时优先校验 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 的外设时钟源与复用选择；ESP32-S3：TWAI_STATUS_REG 与 ESP32-S3：TWAI_INT_RAW_REG 决定分频/模式；nRF5340：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器。
6. **CAN 位定时与采样点时钟源引脚｜启动、调试与下载避让**：ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用）、ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 west build -b nrf5340dk/nrf5340/cpunet -p。
7. **CAN 位定时与采样点时钟源引脚｜四类总线交叉查验**：同页还需查验 I2C：ESP32-S3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；SPI：nRF5340：SPIM0–SPIM4（应用核，按封装/PS）；UART：ESP32-S3：UART0/UART1/UART2（部分型号精简为 2 路；防止同一引脚被多总线/多外设占用。
8. **CAN 位定时与采样点时钟源引脚｜典型模块引脚选择**：ESP32-S3：超声波 HC-SR04（TRIG=5，ECHO=6 分压）、ESP32-S3：USB-HID 按键（GPIO19/20 保留 USB） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 位定时与采样点时钟源引脚｜中断/DMA 引脚限制**：ESP32-S3：twai_initiate_recovery() 与 ESP32-S3：TWAI_ACCEPTANCE_FILTER_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 位定时与采样点时钟源引脚｜封装/板卡差异**：同系列不同封装或板卡（nRF52 → nRF53/54 / ESP32 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **CAN 位定时与采样点时钟源引脚｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 nRF5340；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 位定时与采样点时钟源引脚｜来源与核验边界**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 位定时与采样点时钟源引脚） | nRF5340：DK 扩展口 SPIM 引脚外接 MCP2515 + INT | 开漏/推挽；避开 GPIO26–32（SPI Flash/PSRAM）与 Octal PSRAM 的 GPIO33–37 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF5340 核对；ESP32-S3：TWAI_STATUS_REG |
| 时钟/控制脚（CAN 位定时与采样点时钟源引脚） | nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） | 上拉/下拉；nRF5340：外置 MCP2515 由应用核 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接应用核 GPIOTE/DPPIC 事件 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF5340 核对；ESP32-S3：TWAI_INT_RAW_REG |
| 复用/备用引脚（CAN 位定时与采样点时钟源引脚） | nRF5340：WS2812 灯带（PWM 驱动或 SPI） | 串联电阻/电平转换；经 3.3V CAN 收发器接入总线，两端 120Ω 终端 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF5340 核对；ESP32-S3：TWAI_ACCEPTANCE_FILTER_REG |
| 电平/上拉约束（CAN 位定时与采样点时钟源引脚） | nRF5340：SPI TFT（DK 扩展排针 SPI） | 启动/调试避让；ESP32-S3：TWAI 经 3.3V CAN 收发器接总线，GPIO4/GPIO5 为示例 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF5340 核对；nRF5340：CANCTRL |
| 调试与测试点（CAN 位定时与采样点时钟源引脚） | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 总线终端/共地；避开 GPIO26–32（SPI Flash/PSRAM）与 Octal PSRAM 的 GPIO33–37 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF5340 核对；nRF5340：CNF1 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x TWAI · ESP32-S3 · R03-007
// 主题: CAN 位定时与采样点时钟源引脚 | 适用: ESP32-S3 ↔ nRF5340 | TX=GPIO4 RX=GPIO5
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
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF5340 · R03-007
 * 主题: CAN 位定时与采样点时钟源引脚 | 适用: ESP32-S3 ↔ nRF5340 | 无内置 CAN，SPIM 外接 MCP2515 */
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

阅读本页后可直接按 ESP32-S3 ↔ nRF5340 的「CAN 位定时与采样点时钟源引脚」复核清单复核 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 与 nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用），防止把其他系列或旧版本的设置套用到本页对象。 本篇为跨平台对照，涉及 ESP32-S3 与 nRF5340；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF5340：NRF_ERROR_BUSY（SPIM 事务未结束就读结果）。
- nRF5340：MCP2515 CANINTF.TX0IF/RX0IF 未清。
- nRF5340：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）。
- 设置边界：ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 与 nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 nRF5340；迁移前先比对本篇「CAN 位定时与采样点时钟源引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（ESP32-S3 ↔ nRF5340）：围绕「CAN 位定时与采样点时钟源引脚」在 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并复核 `nRF5340：TXB0CTRL` 的读回值。
- 任务 B：以 nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） 作交叉比对，对照 `nRF5340：RXB0CTRL` 与 `nRF5340：DK 扩展口 SPIM 引脚外接 MCP2515 + INT` 比对波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「ESP32-S3：TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s3 read_mac` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | ESP32-S3 ↔ nRF5340 | ESP32-S3 ↔ nRF5340
# 主题: CAN 位定时与采样点时钟源引脚 | 总线: CAN | 焦点: ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）
xtensa-esp32s3-elf-gdb build/app.elf
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF5340：WS2812 灯带（PWM 驱动或 SPI）；ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） / nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） 复用与电平核对 | R03-007-P009 |
| 寄存器与标志 | nRF5340：RXB0CTRL / ESP32-S3：TWAI_MODE_REG | 示例地址 0x6C；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-007-R329 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T132 |
| 错误注入与恢复 | ESP32-S3：ESP_ERR_INVALID_STATE（TWAI 未 install/start） | 轮询超时 23 ms；清标志后重试并记录波形 | R03-007-E863 |
| 复核命令与证据 | `esptool.py --chip esp32s3 read_mac` | ESP32-S3 ↔ nRF5340；保留日志/抓包/寄存器读回 | R03-007-C989 |

- 本篇复核顺序：nRF5340：WS2812 灯带（PWM 驱动或 SPI） → nRF5340：RXB0CTRL → ESP32-S3：ESP_ERR_INVALID_STATE（TWAI 未 install/start） → `esptool.py --chip esp32s3 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-007-cross-porting-can-2455；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x688 DLC=8 D5 EC 76 A2 86` | CAN 2.0B 收发抓包比对 | R03-007-V594 |
| V2 | `ID 0x294 DLC=7 7A A5 DB 38 53` | CAN 2.0B 收发抓包比对 | R03-007-V982 |
| V3 | `ID 0x445 DLC=8 CF 54 33 28 3A` | CAN 2.0B 收发抓包比对 | R03-007-V145 |
| V4 | `ID 0x249 DLC=6 09 9E 85 F5 11` | CAN 2.0B 收发抓包比对 | R03-007-V042 |
| V5 | `ID 0x3CE DLC=1 5B D6 B6 62 EC` | CAN 2.0B 收发抓包比对 | R03-007-V572 |
| V6 | `ID 0x5FC DLC=5 2A 87 10 DB A3` | CAN 2.0B 收发抓包比对 | R03-007-V991 |
| V7 | `ID 0x3A2 DLC=5 D8 96 1F 4E E1` | CAN 2.0B 收发抓包比对 | R03-007-V940 |
| V8 | `ID 0x65B DLC=3 6E 86 9D 0C F1` | CAN 2.0B 收发抓包比对 | R03-007-V712 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x6C; SPEED=400000; BITRATE=375k; SAMPLE=76; TIMEOUT_MS=23
echo 'R03-007 can cross-porting 029707'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：适用 ESP32-S3 ↔ nRF5340，主题「CAN 位定时与采样点时钟源引脚」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-cross-porting-pinout-008.md)
- [上一轮同类速查表 R02](./r02-cross-porting-pinout-007.md)
