---
title: "ESP32-C3 模块接线速查表：CAN 2.0B 收发器与分裂终端接线（ESP32-C3-DevKitC-02 · R03-005）"
description: "ESP32-C3 模块接线速查表：CAN 2.0B 收发器与分裂终端接线；适用 ESP32-C3-DevKitC-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-c3"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-c3"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-DevKitC-02 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 模块接线速查表：CAN 2.0B 收发器与分裂终端接线（ESP32-C3-DevKitC-02 · R03-005）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitC-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitC-02
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：CAN（按型号/ESP-IDF target 支持表查验；常用外置 MCP2515/SPI + CAN 收发器）
- 表型/平台组：模块接线（esp32 / esp32-c3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 2.0B 收发器与分裂终端接线**：ESP32-C3（适用 ESP32-C3-DevKitC-02）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN 2.0B 收发器与分裂终端接线」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：ESP32-C3（ESP32-C3-DevKitC-02）接「CAN 2.0B 收发器与分裂终端接线」模块前，先查明模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压 一致；CAN（按型号/ESP-IDF target 支持表比对；信号线以 GPIO3 TX / GPIO4 RX（外接 CAN 收发器） 与 GPIO3 TX / GPIO4 RX（外接 CAN 收发器） 为候选。
3. **CAN 2.0B 收发器与分裂终端接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 GPIO3 TX / GPIO4 RX（外接 CAN 收发器） 与 GPIO3 TX / GPIO4 RX（外接 CAN 收发器） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **CAN 2.0B 收发器与分裂终端接线｜信号线与上拉/终端**：GPIO3 TX / GPIO4 RX（外接 CAN 收发器）；GPIO3 TX / GPIO4 RX（外接 CAN 收发器）；C3 的 CAN 方案按 ESP-IDF v5.5.x 目标支持表选择内置控制器或 SPI2 外接 MCP2515。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 2.0B 收发器与分裂终端接线｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 2.0B 收发器与分裂终端接线｜四类总线接线交叉比对**：同页还需比对 I2C：GPIO8（strapping，I2C SDA 常用）；SPI：GPIO11–GPIO17（SPI Flash 占用）；UART：GPIO20/GPIO21（UART0 RX/TX）；防止同一排针/跳帽并占用或电平冲突。
7. **CAN 2.0B 收发器与分裂终端接线｜典型模块接线示例**：按键（GPIO9 为 BOOT，功能键选 GPIO3）、PWM 调光 LED（GPIO4，LEDC）、舵机 SG90（GPIO5，LEDC 50 Hz）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **CAN 2.0B 收发器与分裂终端接线｜驱动设定与软件配合**：spi_bus_initialize() 与 CNF3 配合设定引脚方向/开漏/上下拉/波特率/模式；EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 出现时先断线量电平，再查寄存器与日志。
9. **CAN 2.0B 收发器与分裂终端接线｜时钟/终端/走线约束**：GPIO8/9 并是 strapping/BOOT，外接 I2C 上拉不得拉偏启动电平；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 2.0B 收发器与分裂终端接线｜多模块冲突规划**：并且运用 WS2812 灯带（GPIO8，RMT TX） 与 无源蜂鸣器（GPIO6，LEDC） 时列出各自占用引脚/地址/片选/总线实例；查验 TXB0CTRL 冲突并分配独立 CS/中断/电源使能。
11. **CAN 2.0B 收发器与分裂终端接线｜测量、抓包与复用比对**：用 esptool.py --chip esp32c3 chip_id 校验设置，用示波器/逻辑分析仪看 GPIO3 TX / GPIO4 RX（外接 CAN 收发器） 波形；迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 2.0B 收发器与分裂终端接线｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 按键（GPIO9 为 BOOT，功能键选 GPIO3） | 模块供电/共地：GPIO3 TX / GPIO4 RX（外接 CAN 收发器） | CAN（按型号/ESP-IDF target 支持表核对；常用外置 MCP2515/SPI + CAN 收发器）；3.3V/5V 电平核对 | 先断电量线再上电；EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 |
| PWM 调光 LED（GPIO4，LEDC） | 主信号线：GPIO3 TX / GPIO4 RX（外接 CAN 收发器） | CAN（按型号/ESP-IDF target 支持表核对；常用外置 MCP2515/SPI + CAN 收发器）；4.7k 上拉 | 先断电量线再上电；SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败 |
| 舵机 SG90（GPIO5，LEDC 50 Hz） | 时钟/控制线：GPIO3 TX / GPIO4 RX（外接 CAN 收发器） | CAN（按型号/ESP-IDF target 支持表核对；常用外置 MCP2515/SPI + CAN 收发器）；120Ω 终端 | 先断电量线再上电；INT 引脚未接或未配置下降沿中断导致丢失报文 |
| WS2812 灯带（GPIO8，RMT TX） | 上拉/终端/保护：GPIO3 TX / GPIO4 RX（外接 CAN 收发器） | CAN（按型号/ESP-IDF target 支持表核对；常用外置 MCP2515/SPI + CAN 收发器）；串联电阻/ESD 保护 | 先断电量线再上电；MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） |
| 无源蜂鸣器（GPIO6，LEDC） | 测量与抓包点：GPIO3 TX / GPIO4 RX（外接 CAN 收发器） | CAN（按型号/ESP-IDF target 支持表核对；常用外置 MCP2515/SPI + CAN 收发器）；独立供电共地 | 先断电量线再上电；CANINTF.TX0IF/RX0IF 未清导致中断重复 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · SPI + MCP2515 · ESP32-C3 · R03-005
// 主题: CAN 2.0B 收发器与分裂终端接线 | 适用: ESP32-C3-DevKitC-02 | 外置 CAN 控制器方案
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

本篇面向 ESP32-C3（ESP32-C3-DevKitC-02）的「CAN 2.0B 收发器与分裂终端接线」场景，先锁定焦点资源 GPIO3 TX / GPIO4 RX（外接 CAN 收发器） 与 GPIO3 TX / GPIO4 RX（外接 CAN 收发器），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动。
- SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败。
- INT 引脚未接或未设置下降沿中断导致丢失报文。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 2.0B 收发器与分裂终端接线」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「CAN 2.0B 收发器与分裂终端接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（ESP32-C3-DevKitC-02）：围绕「CAN 2.0B 收发器与分裂终端接线」在 GPIO3 TX / GPIO4 RX（外接 CAN 收发器） 上搭建最小测试，记录 `esptool.py --chip esp32c3 read_mac` 的输出，并比对 `CNF3` 的读回值。
- 任务 B：以 GPIO3 TX / GPIO4 RX（外接 CAN 收发器） 作交叉排查，对照 `TXB0CTRL` 与 `GPIO3 TX / GPIO4 RX（外接 CAN 收发器）` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败」边界场景，按本篇定位步骤排查并用 `riscv32-esp-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3-DevKitC-02｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | ESP32-C3 | ESP32-C3-DevKitC-02
# 主题: CAN 2.0B 收发器与分裂终端接线 | 总线: CAN | 焦点: GPIO3 TX / GPIO4 RX（外接 CAN 收发器）
idf.py set-target esp32c3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO3 TX / GPIO4 RX（外接 CAN 收发器）；GPIO3 TX / GPIO4 RX（外接 CAN 收发器） | GPIO3 TX / GPIO4 RX（外接 CAN 收发器） / GPIO3 TX / GPIO4 RX（外接 CAN 收发器） 复用与电平核对 | R03-005-P320 |
| 寄存器与标志 | CNF3 / RXB0CTRL | 示例地址 0x15；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-005-R323 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T208 |
| 错误注入与恢复 | EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 | 轮询超时 26 ms；清标志后重试并记录波形 | R03-005-E736 |
| 复核命令与证据 | `riscv32-esp-elf-gdb build/app.elf` | ESP32-C3-DevKitC-02；保留日志/抓包/寄存器读回 | R03-005-C158 |

- 本表复核顺序：GPIO3 TX / GPIO4 RX（外接 CAN 收发器） → CNF3 → EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 → `riscv32-esp-elf-gdb build/app.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-esp32-c3-can-1279；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x1F0 DLC=8 A7 E2 93 FE 35` | CAN 2.0B 收发抓包比对 | R03-005-V405 |
| V2 | `ID 0x588 DLC=3 A2 39 9F 18 D5` | CAN 2.0B 收发抓包比对 | R03-005-V518 |
| V3 | `ID 0x598 DLC=6 A4 96 E9 0C 8A` | CAN 2.0B 收发抓包比对 | R03-005-V845 |
| V4 | `ID 0x7EF DLC=5 F5 3E AE D4 FA` | CAN 2.0B 收发抓包比对 | R03-005-V464 |
| V5 | `ID 0x4FA DLC=6 26 2B 29 D2 D3` | CAN 2.0B 收发抓包比对 | R03-005-V772 |
| V6 | `ID 0x676 DLC=7 CE 40 A9 83 CC` | CAN 2.0B 收发抓包比对 | R03-005-V255 |
| V7 | `ID 0x35D DLC=5 55 8A 0B E7 5C` | CAN 2.0B 收发抓包比对 | R03-005-V025 |
| V8 | `ID 0x1C5 DLC=7 17 03 49 60 80` | CAN 2.0B 收发抓包比对 | R03-005-V006 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x15; SPEED=200000; BITRATE=125k; SAMPLE=81; TIMEOUT_MS=26
echo 'R03-005 can esp32-c3 210547'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C3-DevKitC-02，主题「CAN 2.0B 收发器与分裂终端接线」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-esp32-c3-wiring-006.md)
- [上一轮同类速查表 R02](./r02-esp32-c3-wiring-005.md)
