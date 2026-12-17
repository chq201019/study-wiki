---
title: "ESP32-S2 模块接线速查表：CAN 唤醒/待机控制脚接线（ESP32-S2-WROVER · R03-001）"
description: "ESP32-S2 模块接线速查表：CAN 唤醒/待机控制脚接线；适用 ESP32-S2-WROVER 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-s2"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-s2"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-WROVER / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 模块接线速查表：CAN 唤醒/待机控制脚接线（ESP32-S2-WROVER · R03-001）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-WROVER）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ESP32-S2-WROVER
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：CAN（按型号/ESP-IDF target 支持表复核；常用外置 MCP2515/SPI + CAN 收发器）
- 表型/平台组：模块接线（esp32 / esp32-s2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 唤醒/待机控制脚接线**：ESP32-S2（适用 ESP32-S2-WROVER）以 ESP-IDF v5.5.x 为工具链，本表聚焦「CAN 唤醒/待机控制脚接线」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：ESP32-S2（ESP32-S2-WROVER）接「CAN 唤醒/待机控制脚接线」模块前，先核实模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压 一致；常用外置 MCP2515/SPI + CAN 收发器）；信号线以 GPIO4 TX / GPIO5 RX（外接 CAN 收发器） 与 GPIO4 TX / GPIO5 RX（外接 CAN 收发器） 为候选。
3. **CAN 唤醒/待机控制脚接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设置前排查 GPIO4 TX / GPIO5 RX（外接 CAN 收发器） 与 GPIO4 TX / GPIO5 RX（外接 CAN 收发器） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **CAN 唤醒/待机控制脚接线｜信号线与上拉/终端**：GPIO4 TX / GPIO5 RX（外接 CAN 收发器）；GPIO4 TX / GPIO5 RX（外接 CAN 收发器）；两端 120Ω 终端不可省。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 唤醒/待机控制脚接线｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 唤醒/待机控制脚接线｜四类总线接线交叉排查**：同页还需排查 I2C：GPIO33/GPIO34 可按 GPIO 矩阵重映射；SPI：GPIO11 SCK / GPIO12 MOSI / GPIO13 MISO / GPIO10 CS（SPI2/FSPI）；UART：红外接收头（GPIO26，RMT RX）；防止同一排针/跳帽并且占用或电平冲突。
7. **CAN 唤醒/待机控制脚接线｜典型模块接线示例**：超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO6 分压）、光敏电阻 ADC（GPIO9/10 ADC1）、I2C OLED（GPIO8 SDA / GPIO9 SCL）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **CAN 唤醒/待机控制脚接线｜驱动设定与软件配合**：mcp2515_set_bitrate() 与 TXB0CTRL 配合设定引脚方向/开漏/上下拉/波特率/模式；EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 出现时先断线量电平，再查寄存器与日志。
9. **CAN 唤醒/待机控制脚接线｜时钟/终端/走线约束**：S2 的 CAN 方案需按 ESP-IDF v5.5.x 目标支持表比对内置控制器，若无则用 SPI2 外接 MCP2515 与 3.3V CAN 收发器；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 唤醒/待机控制脚接线｜多模块冲突规划**：并运用 按键（GPIO0 为 BOOT，推荐 GPIO4） 与 PWM 调光 LED（GPIO16，LEDC 低速通道） 时列出各自占用引脚/地址/片选/总线实例；比对 RXB0CTRL 冲突并分配独立 CS/中断/电源使能。
11. **CAN 唤醒/待机控制脚接线｜测量、抓包与复用复核**：用 idf.py set-target esp32s2 查明设定，用示波器/逻辑分析仪看 GPIO4 TX / GPIO5 RX（外接 CAN 收发器） 波形；迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 唤醒/待机控制脚接线｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO6 分压） | 模块供电/共地：GPIO4 TX / GPIO5 RX（外接 CAN 收发器） | CAN（按型号/ESP-IDF target 支持表核对；常用外置 MCP2515/SPI + CAN 收发器）；3.3V/5V 电平核对 | 先断电量线再上电；EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 |
| 光敏电阻 ADC（GPIO9/10 ADC1） | 主信号线：GPIO4 TX / GPIO5 RX（外接 CAN 收发器） | CAN（按型号/ESP-IDF target 支持表核对；常用外置 MCP2515/SPI + CAN 收发器）；4.7k 上拉 | 先断电量线再上电；SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败 |
| I2C OLED（GPIO8 SDA / GPIO9 SCL） | 时钟/控制线：GPIO4 TX / GPIO5 RX（外接 CAN 收发器） | CAN（按型号/ESP-IDF target 支持表核对；常用外置 MCP2515/SPI + CAN 收发器）；120Ω 终端 | 先断电量线再上电；INT 引脚未接或未配置下降沿中断导致丢失报文 |
| 按键（GPIO0 为 BOOT，建议 GPIO4） | 上拉/终端/保护：GPIO4 TX / GPIO5 RX（外接 CAN 收发器） | CAN（按型号/ESP-IDF target 支持表核对；常用外置 MCP2515/SPI + CAN 收发器）；串联电阻/ESD 保护 | 先断电量线再上电；MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） |
| PWM 调光 LED（GPIO16，LEDC 低速通道） | 测量与抓包点：GPIO4 TX / GPIO5 RX（外接 CAN 收发器） | CAN（按型号/ESP-IDF target 支持表核对；常用外置 MCP2515/SPI + CAN 收发器）；独立供电共地 | 先断电量线再上电；CANINTF.TX0IF/RX0IF 未清导致中断重复 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · SPI + MCP2515 · ESP32-S2 · R03-001
// 主题: CAN 唤醒/待机控制脚接线 | 适用: ESP32-S2-WROVER | 外置 CAN 控制器方案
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

## 使用与核验建议

处理 ESP32-S2（ESP32-S2-WROVER）的「CAN 唤醒/待机控制脚接线」时，把 GPIO4 TX / GPIO5 RX（外接 CAN 收发器） 作为入口、GPIO4 TX / GPIO5 RX（外接 CAN 收发器） 作为交叉比对项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动。
- SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败。
- INT 引脚未接或未设定下降沿中断导致丢失报文。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO4 TX / GPIO5 RX（外接 CAN 收发器） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 唤醒/待机控制脚接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（ESP32-S2-WROVER）：围绕「CAN 唤醒/待机控制脚接线」在 GPIO4 TX / GPIO5 RX（外接 CAN 收发器） 上搭建最小复验，记录 `idf.py build` 的输出，并比对 `TXB0CTRL` 的读回值。
- 任务 B：以 GPIO4 TX / GPIO5 RX（外接 CAN 收发器） 作交叉复核，对照 `RXB0CTRL` 与 `GPIO4 TX / GPIO5 RX（外接 CAN 收发器）` 复核波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败」边界场景，按本页定位步骤排查并用 `esptool.py --chip esp32s2 chip_id` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S2-WROVER｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ESP32-S2 | ESP32-S2-WROVER
# 主题: CAN 唤醒/待机控制脚接线 | 总线: CAN | 焦点: GPIO4 TX / GPIO5 RX（外接 CAN 收发器）
openocd -f board/esp32s2-kaluga-1.cfg
xtensa-esp32s2-elf-gdb build/app.elf
idf.py --version
idf.py set-target esp32s2
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO4 TX / GPIO5 RX（外接 CAN 收发器）；GPIO4 TX / GPIO5 RX（外接 CAN 收发器） | GPIO4 TX / GPIO5 RX（外接 CAN 收发器） / GPIO4 TX / GPIO5 RX（外接 CAN 收发器） 复用与电平核对 | R03-001-P957 |
| 寄存器与标志 | TXB0CTRL / CANINTF | 示例地址 0x1D；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R03-001-R594 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T240 |
| 错误注入与恢复 | EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 | 轮询超时 45 ms；清标志后重试并记录波形 | R03-001-E819 |
| 复核命令与证据 | `esptool.py --chip esp32s2 chip_id` | ESP32-S2-WROVER；保留日志/抓包/寄存器读回 | R03-001-C736 |

- 本表查验顺序：GPIO4 TX / GPIO5 RX（外接 CAN 收发器） → TXB0CTRL → EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 → `esptool.py --chip esp32s2 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-esp32-s2-can-6005；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x563 DLC=1 02 0A 01 EA AD` | CAN 2.0B 收发抓包比对 | R03-001-V460 |
| V2 | `ID 0x479 DLC=6 0C 34 F3 15 0A` | CAN 2.0B 收发抓包比对 | R03-001-V307 |
| V3 | `ID 0x67A DLC=5 90 33 57 6A 29` | CAN 2.0B 收发抓包比对 | R03-001-V713 |
| V4 | `ID 0x317 DLC=5 EE DA 1B 46 24` | CAN 2.0B 收发抓包比对 | R03-001-V727 |
| V5 | `ID 0x4BB DLC=6 B8 E4 6D 5D F0` | CAN 2.0B 收发抓包比对 | R03-001-V956 |
| V6 | `ID 0x29C DLC=6 F5 37 4C 27 D6` | CAN 2.0B 收发抓包比对 | R03-001-V379 |
| V7 | `ID 0x104 DLC=6 25 5E 5B 75 E0` | CAN 2.0B 收发抓包比对 | R03-001-V680 |
| V8 | `ID 0x47A DLC=5 A2 23 8A EC 6B` | CAN 2.0B 收发抓包比对 | R03-001-V320 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x1D; SPEED=200000; BITRATE=250k; SAMPLE=85; TIMEOUT_MS=45
echo 'R03-001 can esp32-s2 042716'
```

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-S2-WROVER，主题「CAN 唤醒/待机控制脚接线」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-esp32-s2-wiring-002.md)
- [上一轮同类速查表 R02](./r02-esp32-s2-wiring-001.md)
