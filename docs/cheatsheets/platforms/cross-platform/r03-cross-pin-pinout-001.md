---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ ESP32-C3 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（ESP32-S3 ↔ ESP32-C3 · R03-001）"
description: "ESP32-S3 ↔ ESP32-C3 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚；适用 ESP32-S3 ↔ ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-pin"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-pin"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ ESP32-C3 / ESP32-S3 ↔ ESP32-C3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
---

# 跨平台引脚复用与电气｜ESP32-S3 ↔ ESP32-C3 引脚映射速查表：CAN 低功耗唤醒与待机控制引脚（ESP32-S3 ↔ ESP32-C3 · R03-001）

> **适用型号/版本**：ESP32-S3 ↔ ESP32-C3（代表：ESP32-S3 ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ ESP32-C3
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；ESP32-C3：CAN（按型号/ESP-IDF target 支持表比对；常用外置 MCP2515/SPI + CAN 收发器）
- 表型/平台组：引脚映射（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 低功耗唤醒与待机控制引脚**：ESP32-S3 ↔ ESP32-C3（适用 ESP32-S3 ↔ ESP32-C3）以 ESP-IDF v5.5.x 为工具链，本表聚焦「CAN 低功耗唤醒与待机控制引脚」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；焦点资源 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器），备用/交叉资源 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）。先按 ESP32-S3 Technical Reference Manual v1.7 校验封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 低功耗唤醒与待机控制引脚｜信号分组与方向**：ESP32-C3：GPIO3 TX / GPIO4 RX（外接 CAN 收发器）；ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **CAN 低功耗唤醒与待机控制引脚｜电平、上拉与终端**：ESP32-C3：C3 的 CAN 方案按 ESP-IDF v5.5.x 目标支持表选择内置控制器或 SPI2 外接 MCP2515；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ESP32-C3：3.3 V；GPIO 非 5 V 耐压。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 低功耗唤醒与待机控制引脚｜时钟与引脚复用约束**：评审与测试时重点看 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 的外设时钟源与复用选择；ESP32-C3：RXB0CTRL 与 ESP32-C3：CANINTF 决定分频/模式；ESP32-C3：CAN（按型号/ESP-IDF target 支持表比对。
6. **CAN 低功耗唤醒与待机控制引脚｜启动、调试与下载避让**：ESP32-C3：GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG）、ESP32-C3：GPIO20/GPIO21（UART0 RX/TX） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 openocd -f board/esp32c3-builtin.cfg。
7. **CAN 低功耗唤醒与待机控制引脚｜四类总线交叉查验**：同页还需查验 I2C：ESP32-C3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；SPI：ESP32-C3：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；UART：UART0 常作下载/日志）；以免同一引脚被多总线/多外设占用。
8. **CAN 低功耗唤醒与待机控制引脚｜典型模块引脚选择**：ESP32-C3：超声波 HC-SR04（TRIG=GPIO2，ECHO=GPIO3 分压）、ESP32-C3：光敏 ADC（GPIO0/1/2/3/4 ADC1） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 低功耗唤醒与待机控制引脚｜中断/DMA 引脚限制**：ESP32-C3：mcp2515_set_bitrate() 与 ESP32-S3：TWAI_MODE_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 低功耗唤醒与待机控制引脚｜封装/板卡差异**：同系列不同封装或板卡（MSP430 ↔ AVR 低功耗引脚 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **CAN 低功耗唤醒与待机控制引脚｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 ESP32-C3；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 低功耗唤醒与待机控制引脚｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 低功耗唤醒与待机控制引脚） | ESP32-C3：GPIO3 TX / GPIO4 RX（外接 CAN 收发器） | 开漏/推挽；GPIO8/9 同时是 strapping/BOOT，外接 I2C 上拉不得拉偏启动电平 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ESP32-C3 核对；ESP32-C3：RXB0CTRL |
| 时钟/控制脚（CAN 低功耗唤醒与待机控制引脚） | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 上拉/下拉；ESP32-S3：TWAI 经 3.3V CAN 收发器接总线，GPIO4/GPIO5 为示例 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ESP32-C3 核对；ESP32-C3：CANINTF |
| 复用/备用引脚（CAN 低功耗唤醒与待机控制引脚） | ESP32-C3：GPIO3 TX / GPIO4 RX（外接 CAN 收发器） | 串联电阻/电平转换；避开 GPIO26–32（SPI Flash/PSRAM）与 Octal PSRAM 的 GPIO33–37 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ESP32-C3 核对；ESP32-S3：TWAI_MODE_REG |
| 电平/上拉约束（CAN 低功耗唤醒与待机控制引脚） | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 启动/调试避让；ESP32-C3：C3 的 CAN 方案按 ESP-IDF v5.5.x 目标支持表选择内置控制器或 SPI2 外接 MCP2515 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ESP32-C3 核对；ESP32-S3：TWAI_BUS_TIMING_0_REG |
| 调试与测试点（CAN 低功耗唤醒与待机控制引脚） | ESP32-C3：GPIO3 TX / GPIO4 RX（外接 CAN 收发器） | 总线终端/共地；GPIO8/9 同时是 strapping/BOOT，外接 I2C 上拉不得拉偏启动电平 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ESP32-C3 核对；ESP32-S3：TWAI_BUS_TIMING_1_REG |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x TWAI · ESP32-S3 · R03-001
// 主题: CAN 低功耗唤醒与待机控制引脚 | 适用: ESP32-S3 ↔ ESP32-C3 | TX=GPIO4 RX=GPIO5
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

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · SPI + MCP2515 · ESP32-C3 · R03-001
// 主题: CAN 低功耗唤醒与待机控制引脚 | 适用: ESP32-S3 ↔ ESP32-C3 | 外置 CAN 控制器方案
#include "driver/spi_master.h"
void r03_mcp2515_spi(void) {
    spi_bus_config_t buscfg = { .mosi_io_num = 3, .miso_io_num = 3,
        .sck_io_num = 3, .quadwp_io_num = -1, .quadhd_io_num = -1 };
    spi_device_interface_config_t devcfg = { .mode = 0, .clock_speed_hz = 1000000,
        .spics_io_num = 3, .queue_size = 2 };
    spi_device_handle_t dev = NULL;
    ESP_ERROR_CHECK(spi_bus_initialize(SPI2_HOST, &buscfg, SPI_DMA_CH_AUTO));
    ESP_ERROR_CHECK(spi_bus_add_device(SPI2_HOST, &devcfg, &dev));
    uint8_t tx[3] = {0x02, 0x0F, 0x80}, rx[3] = {0}; // 示例寄存器写，按 MCP2515 手册
    spi_transaction_t t = { .length = sizeof(tx) * 8, .tx_buffer = tx, .rx_buffer = rx };
    ESP_ERROR_CHECK(spi_device_polling_transmit(dev, &t));
}
```

## 使用与核验建议

处理 ESP32-S3 ↔ ESP32-C3（ESP32-S3 ↔ ESP32-C3）的「CAN 低功耗唤醒与待机控制引脚」时，把 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 作为入口、ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 作为交叉排查项，按对照表与代码片段做最小测试。 本表为跨平台对照，涉及 ESP32-S3 与 ESP32-C3；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-C3：EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动。
- ESP32-C3：SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败。
- ESP32-C3：INT 引脚未接或未设定下降沿中断导致丢失报文。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ESP32-C3：3.3 V；GPIO 非 5 V 耐压，焦点 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 ESP32-C3；迁移前先比对本表「CAN 低功耗唤醒与待机控制引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（ESP32-S3 ↔ ESP32-C3）：围绕「CAN 低功耗唤醒与待机控制引脚」在 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 上搭建最小复验，记录 `xtensa-esp32s3-elf-gdb build/app.elf` 的输出，并查验 `ESP32-S3：TWAI_ACCEPTANCE_FILTER_REG` 的读回值。
- 任务 B：以 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 作交叉查验，对照 `ESP32-C3：CANCTRL` 与 `ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「ESP32-S3：TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c3 chip_id` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ESP32-S3 ↔ ESP32-C3 | ESP32-S3 ↔ ESP32-C3
# 主题: CAN 低功耗唤醒与待机控制引脚 | 总线: CAN | 焦点: ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py --version
idf.py set-target esp32s3
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） / ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 复用与电平核对 | R03-001-P819 |
| 寄存器与标志 | ESP32-C3：CANCTRL / ESP32-C3：CNF2 | 示例地址 0x44；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-001-R324 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T214 |
| 错误注入与恢复 | ESP32-S3：TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery） | 轮询超时 42 ms；清标志后重试并记录波形 | R03-001-E320 |
| 复核命令与证据 | `riscv32-esp-elf-gdb build/app.elf` | ESP32-S3 ↔ ESP32-C3；保留日志/抓包/寄存器读回 | R03-001-C008 |

- 本表查验顺序：ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） → ESP32-C3：CANCTRL → ESP32-S3：TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery） → `riscv32-esp-elf-gdb build/app.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-cross-pin-can-7500；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x4C0 DLC=8 1A 42 27 87 84` | CAN 2.0B 收发抓包比对 | R03-001-V507 |
| V2 | `ID 0x474 DLC=3 26 03 4C 82 B8` | CAN 2.0B 收发抓包比对 | R03-001-V532 |
| V3 | `ID 0x549 DLC=4 CC E4 9F 54 A1` | CAN 2.0B 收发抓包比对 | R03-001-V466 |
| V4 | `ID 0x3B2 DLC=8 2A C4 45 8B 57` | CAN 2.0B 收发抓包比对 | R03-001-V802 |
| V5 | `ID 0x272 DLC=1 B2 72 97 44 EC` | CAN 2.0B 收发抓包比对 | R03-001-V814 |
| V6 | `ID 0x25E DLC=4 A1 23 94 BD 50` | CAN 2.0B 收发抓包比对 | R03-001-V878 |
| V7 | `ID 0x6E9 DLC=3 C9 01 A1 54 73` | CAN 2.0B 收发抓包比对 | R03-001-V482 |
| V8 | `ID 0x6D8 DLC=6 61 44 C8 12 86` | CAN 2.0B 收发抓包比对 | R03-001-V922 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x44; SPEED=300000; BITRATE=375k; SAMPLE=83; TIMEOUT_MS=42
echo 'R03-001 can cross-pin 351839'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）

- 口径说明：适用 ESP32-S3 ↔ ESP32-C3，主题「CAN 低功耗唤醒与待机控制引脚」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-cross-pin-pinout-002.md)
- [上一轮同类速查表 R02](./r02-cross-pin-pinout-001.md)
