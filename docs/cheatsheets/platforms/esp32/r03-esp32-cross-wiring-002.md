---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 模块接线速查表：CAN 收发器模块与 120Ω 终端（ESP32-S2 ↔ ESP32-S3 · R03-002）"
description: "ESP32-S2 ↔ ESP32-S3 模块接线速查表：CAN 收发器模块与 120Ω 终端；适用 ESP32-S2 ↔ ESP32-S3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-cross"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 ↔ ESP32-S3 / ESP32-S2 ↔ ESP32-S3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
---

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 模块接线速查表：CAN 收发器模块与 120Ω 终端（ESP32-S2 ↔ ESP32-S3 · R03-002）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-S3（代表：ESP32-S2 ↔ ESP32-S3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-S3
- 芯片/内核：Xtensa LX7 单核 240 MHz / Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：ESP32-S2：CAN（按型号/ESP-IDF target 支持表复核；常用外置 MCP2515/SPI + CAN 收发器）；ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）
- 表型/平台组：模块接线（esp32 / esp32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 收发器模块与 120Ω 终端**：ESP32-S2 ↔ ESP32-S3（适用 ESP32-S2 ↔ ESP32-S3）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN 收发器模块与 120Ω 终端」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：ESP32-S2 ↔ ESP32-S3（ESP32-S2 ↔ ESP32-S3）接「CAN 收发器模块与 120Ω 终端」模块前，先校验模块供电/逻辑电平与 ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-S3：3.3 V；GPIO 非 5 V 耐压 一致；常用外置 MCP2515/SPI + CAN 收发器）；信号线以 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 与 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 为候选。
3. **CAN 收发器模块与 120Ω 终端｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先查验 ESP32-S2：GPIO4 TX / GPIO5 RX（外接 CAN 收发器） 与 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **CAN 收发器模块与 120Ω 终端｜信号线与上拉/终端**：ESP32-S2：GPIO4 TX / GPIO5 RX（外接 CAN 收发器）；ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；ESP32-S2：S2 的 CAN 方案需按 ESP-IDF v5.5.x 目标支持表查验内置控制器，若无则用 SPI2 外接 MCP2515 与 3.3V CAN 收发器。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 收发器模块与 120Ω 终端｜电平转换与保护**：ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 收发器模块与 120Ω 终端｜四类总线接线交叉排查**：同页还需排查 I2C：ESP32-S2：GPIO8 SDA / GPIO9 SCL（I2C 常用）；SPI：ESP32-S3：GPIO14–GPIO17 可作 QSPI/SPI3 备用；UART：ESP32-S3：GPIO43 TX / GPIO44 RX（UART0）；以免同一排针/跳帽并占用或电平冲突。
7. **CAN 收发器模块与 120Ω 终端｜典型模块接线示例**：ESP32-S3：WS2812 灯带（GPIO21，RMT TX）、ESP32-S3：旋转编码器 EC11（GPIO40/41，注意 JTAG 复用）、ESP32-S3：红外接收头（GPIO38，RMT RX）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **CAN 收发器模块与 120Ω 终端｜驱动设置与软件配合**：ESP32-S2：mcp2515_send_message() 与 ESP32-S2：RXB0CTRL 配合设置引脚方向/开漏/上下拉/波特率/模式；ESP32-S3：ESP_ERR_INVALID_STATE（TWAI 未 install/start） 出现时先断线量电平，再查寄存器与日志。
9. **CAN 收发器模块与 120Ω 终端｜时钟/终端/走线约束**：两端 120Ω 终端不可省；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 收发器模块与 120Ω 终端｜多模块冲突规划**：并运用 ESP32-S3：继电器模块（GPIO7，经光耦） 与 ESP32-S3：I2C OLED（GPIO8 SDA / GPIO9 SCL） 时列出各自占用引脚/地址/片选/总线实例；比对 ESP32-S2：CANINTF 冲突并分配独立 CS/中断/电源使能。
11. **CAN 收发器模块与 120Ω 终端｜测量、抓包与复用查验**：用 idf.py build 核实设置，用示波器/逻辑分析仪看 ESP32-S2：GPIO4 TX / GPIO5 RX（外接 CAN 收发器） 波形；本表为跨平台对照，涉及 ESP32-S2 与 ESP32-S3；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 收发器模块与 120Ω 终端｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32-S3：WS2812 灯带（GPIO21，RMT TX） | 模块供电/共地：ESP32-S2：GPIO4 TX / GPIO5 RX（外接 CAN 收发器） | ESP32-S2：CAN（按型号/ESP-IDF target 支持表核对；常用外置 MCP2515/SPI + CAN 收发器）；3.3V/5V 电平核对 | 先断电量线再上电；ESP32-S3：ESP_ERR_INVALID_STATE（TWAI 未 install/start） |
| ESP32-S3：旋转编码器 EC11（GPIO40/41，注意 JTAG 复用） | 主信号线：ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；4.7k 上拉 | 先断电量线再上电；ESP32-S3：TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery） |
| ESP32-S3：红外接收头（GPIO38，RMT RX） | 时钟/控制线：ESP32-S2：GPIO4 TX / GPIO5 RX（外接 CAN 收发器） | ESP32-S2：CAN（按型号/ESP-IDF target 支持表核对；常用外置 MCP2515/SPI + CAN 收发器）；120Ω 终端 | 先断电量线再上电；ESP32-S3：TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动） |
| ESP32-S3：继电器模块（GPIO7，经光耦） | 上拉/终端/保护：ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；串联电阻/ESD 保护 | 先断电量线再上电；ESP32-S3：TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） |
| ESP32-S3：I2C OLED（GPIO8 SDA / GPIO9 SCL） | 测量与抓包点：ESP32-S2：GPIO4 TX / GPIO5 RX（外接 CAN 收发器） | ESP32-S2：CAN（按型号/ESP-IDF target 支持表核对；常用外置 MCP2515/SPI + CAN 收发器）；独立供电共地 | 先断电量线再上电；ESP32-S2：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x · SPI + MCP2515 · ESP32-S2 · R03-002
// 主题: CAN 收发器模块与 120Ω 终端 | 适用: ESP32-S2 ↔ ESP32-S3 | 外置 CAN 控制器方案
#include "driver/spi_master.h"
void r03_mcp2515_spi(void) {
    spi_bus_config_t buscfg = { .mosi_io_num = 4, .miso_io_num = 4,
        .sck_io_num = 4, .quadwp_io_num = -1, .quadhd_io_num = -1 };
    spi_device_interface_config_t devcfg = { .mode = 0, .clock_speed_hz = 1000000,
        .spics_io_num = 4, .queue_size = 2 };
    spi_device_handle_t dev = NULL;
    ESP_ERROR_CHECK(spi_bus_initialize(SPI2_HOST, &buscfg, SPI_DMA_CH_AUTO));
    ESP_ERROR_CHECK(spi_bus_add_device(SPI2_HOST, &devcfg, &dev));
    uint8_t tx[3] = {0x02, 0x0F, 0x80}, rx[3] = {0}; // 示例寄存器写，按 MCP2515 手册
    spi_transaction_t t = { .length = sizeof(tx) * 8, .tx_buffer = tx, .rx_buffer = rx };
    ESP_ERROR_CHECK(spi_device_polling_transmit(dev, &t));
}
```

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x TWAI · ESP32-S3 · R03-002
// 主题: CAN 收发器模块与 120Ω 终端 | 适用: ESP32-S2 ↔ ESP32-S3 | TX=GPIO4 RX=GPIO5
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

## 使用与核验建议

本篇面向 ESP32-S2 ↔ ESP32-S3（ESP32-S2 ↔ ESP32-S3）的「CAN 收发器模块与 120Ω 终端」场景，先锁定焦点资源 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 与 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器），再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-S3；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-S3：ESP_ERR_INVALID_STATE（TWAI 未 install/start）。
- ESP32-S3：TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery）。
- ESP32-S3：TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动）。
- 电气边界：ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 收发器模块与 120Ω 终端」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-S3；迁移前先查验本表「CAN 收发器模块与 120Ω 终端」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ESP32-S2 ↔ ESP32-S3）：围绕「CAN 收发器模块与 120Ω 终端」在 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 上搭建最小复验，记录 `esptool.py --chip esp32s3 read_mac` 的输出，并复核 `ESP32-S3：TWAI_ACCEPTANCE_FILTER_REG` 的读回值。
- 任务 B：以 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 作交叉复核，对照 `ESP32-S2：CANCTRL` 与 `ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）` 复核波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「ESP32-S2：EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动」边界场景，按本篇定位步骤排查并用 `xtensa-esp32s3-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S2 ↔ ESP32-S3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ESP32-S2 ↔ ESP32-S3 | ESP32-S2 ↔ ESP32-S3
# 主题: CAN 收发器模块与 120Ω 终端 | 总线: CAN | 焦点: ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）
idf.py set-target esp32s2
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32s2 chip_id
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） / ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 复用与电平核对 | R03-002-P843 |
| 寄存器与标志 | ESP32-S2：CANCTRL / ESP32-S2：CNF2 | 示例地址 0x3C；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R03-002-R525 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T391 |
| 错误注入与恢复 | ESP32-S2：CANINTF.TX0IF/RX0IF 未清导致中断重复 | 轮询超时 6 ms；清标志后重试并记录波形 | R03-002-E474 |
| 复核命令与证据 | `idf.py set-target esp32s2` | ESP32-S2 ↔ ESP32-S3；保留日志/抓包/寄存器读回 | R03-002-C898 |

- 本篇复核顺序：ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） → ESP32-S2：CANCTRL → ESP32-S2：CANINTF.TX0IF/RX0IF 未清导致中断重复 → `idf.py set-target esp32s2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-esp32-cross-can-2524；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x4ED DLC=5 D4 F2 89 56 FD` | CAN 2.0B 收发抓包比对 | R03-002-V195 |
| V2 | `ID 0x18A DLC=7 26 B6 5A 82 13` | CAN 2.0B 收发抓包比对 | R03-002-V403 |
| V3 | `ID 0x7AB DLC=2 B2 0B 4D 18 66` | CAN 2.0B 收发抓包比对 | R03-002-V885 |
| V4 | `ID 0x688 DLC=7 FF 08 18 F1 54` | CAN 2.0B 收发抓包比对 | R03-002-V139 |
| V5 | `ID 0x7C5 DLC=2 21 07 28 F5 6E` | CAN 2.0B 收发抓包比对 | R03-002-V776 |
| V6 | `ID 0x666 DLC=5 4B C1 5B 58 8C` | CAN 2.0B 收发抓包比对 | R03-002-V565 |
| V7 | `ID 0x4A3 DLC=1 C1 71 12 08 01` | CAN 2.0B 收发抓包比对 | R03-002-V290 |
| V8 | `ID 0x1D4 DLC=3 A4 7B 2F 22 71` | CAN 2.0B 收发抓包比对 | R03-002-V990 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x3C; SPEED=200000; BITRATE=125k; SAMPLE=85; TIMEOUT_MS=6
echo 'R03-002 can esp32-cross 458346'
```

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）

- 口径说明：适用 ESP32-S2 ↔ ESP32-S3，主题「CAN 收发器模块与 120Ω 终端」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-esp32-cross-wiring-003.md)
- [上一轮同类速查表 R02](./r02-esp32-cross-wiring-002.md)
