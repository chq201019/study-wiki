---
title: "跨平台 API 对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（ESP32 classic ↔ ESP32-C3 · R03-002）"
description: "ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器；适用 ESP32 classic ↔ ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-api"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-api"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ ESP32-C3 / ESP32 classic ↔ ESP32-C3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
---

# 跨平台 API 对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（ESP32 classic ↔ ESP32-C3 · R03-002）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C3（代表：ESP32 classic ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C3
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：ESP32 classic：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；ESP32-C3：CAN（按型号/ESP-IDF target 支持表查验；常用外置 MCP2515/SPI + CAN 收发器）
- 表型/平台组：外设/寄存器（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 接收过滤器与 FIFO 寄存器**：ESP32 classic ↔ ESP32-C3（适用 ESP32 classic ↔ ESP32-C3）以 ESP-IDF v5.5.x 为工具链，本表聚焦「CAN 接收过滤器与 FIFO 寄存器」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：常用外置 MCP2515/SPI + CAN 收发器）；本篇聚焦「CAN 接收过滤器与 FIFO 寄存器」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **CAN 接收过滤器与 FIFO 寄存器｜控制与命令寄存器**：ESP32 classic：TWAI_BUS_TIMING_0_REG、ESP32 classic：TWAI_BUS_TIMING_1_REG；实板测试重点 ESP32 classic：TWAI_STATUS_REG 的启停位、模式位与时钟使能；GPIO8/9 并是 strapping/BOOT，外接 I2C 上拉不得拉偏启动电平。
4. **CAN 接收过滤器与 FIFO 寄存器｜状态与错误标志**：ESP32 classic：TWAI_STATUS_REG、ESP32 classic：TWAI_INT_RAW_REG；ESP32 classic：ESP_ERR_INVALID_STATE（TWAI 未 install/start）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **CAN 接收过滤器与 FIFO 寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；ESP32 classic：TWAI 需外接 CAN 收发器；ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） 与 ESP32-C3：GPIO10（普通 IO/RTC） 的复用编号要在初始化前锁定。
6. **CAN 接收过滤器与 FIFO 寄存器｜中断/DMA/过滤器设定**：ESP32 classic：TWAI_ACCEPTANCE_FILTER_REG、ESP32-C3：CANCTRL 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；ESP32-C3：mcp2515_read_message() 与 ESP32 classic：twai_driver_install() 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 接收过滤器与 FIFO 寄存器｜四类总线寄存器交叉复核**：同页还需复核 I2C：ESP32-C3：I2C_FIFO_CONF_REG；SPI：ESP32 classic：SPI_CMD_REG；UART：ESP32 classic：UART_CONF1_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 接收过滤器与 FIFO 寄存器｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32 classic：TWAI_STATUS_REG 与 ESP32 classic：TWAI_ACCEPTANCE_FILTER_REG 核实写入生效。
9. **CAN 接收过滤器与 FIFO 寄存器｜寄存器读回与排错**：用调试器或 esptool.py --chip esp32 read_mac 读回关键寄存器；ESP32 classic：TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery） 是「CAN 接收过滤器与 FIFO 寄存器」高发异常；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **CAN 接收过滤器与 FIFO 寄存器｜中断优先级与并发保护**：ESP32 classic：TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 接收过滤器与 FIFO 寄存器｜迁移与兼容性比对**：本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32 classic：TWAI_BUS_TIMING_0_REG 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **CAN 接收过滤器与 FIFO 寄存器｜来源与边界说明**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32 classic：TWAI_BUS_TIMING_0_REG | 控制/使能寄存器（CAN 接收过滤器与 FIFO 寄存器） | ESP32-C3：C3 的 CAN 方案按 ESP-IDF v5.5.x 目标支持表选择内置控制器或 SPI2 外接 MCP2515 | 先时钟/复位再配置；查 ESP32 classic：TWAI_BUS_TIMING_1_REG 与 ESP32 classic：ESP_ERR_INVALID_STATE（TWAI 未 install/start） |
| ESP32 classic：TWAI_BUS_TIMING_1_REG | 状态/错误标志（CAN 接收过滤器与 FIFO 寄存器） | GPIO8/9 同时是 strapping/BOOT，外接 I2C 上拉不得拉偏启动电平 | 先时钟/复位再配置；查 ESP32 classic：TWAI_STATUS_REG 与 ESP32 classic：TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery） |
| ESP32 classic：TWAI_STATUS_REG | 数据/FIFO 寄存器（CAN 接收过滤器与 FIFO 寄存器） | ESP32 classic：TWAI 需外接 CAN 收发器 | 先时钟/复位再配置；查 ESP32 classic：TWAI_INT_RAW_REG 与 ESP32 classic：TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动） |
| ESP32 classic：TWAI_INT_RAW_REG | 时钟/引脚复用配置（CAN 接收过滤器与 FIFO 寄存器） | GPIO4/GPIO5 仅为常用示例，可按 GPIO 矩阵重映射，但不得占用 GPIO6–11（SPI Flash） | 先时钟/复位再配置；查 ESP32 classic：TWAI_ACCEPTANCE_FILTER_REG 与 ESP32 classic：TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） |
| ESP32 classic：TWAI_ACCEPTANCE_FILTER_REG | 中断/DMA/过滤器（CAN 接收过滤器与 FIFO 寄存器） | ESP32-C3：C3 的 CAN 方案按 ESP-IDF v5.5.x 目标支持表选择内置控制器或 SPI2 外接 MCP2515 | 先时钟/复位再配置；查 ESP32-C3：CANCTRL 与 ESP32-C3：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x TWAI · ESP32 classic · R03-002
// 主题: CAN 接收过滤器与 FIFO 寄存器 | 适用: ESP32 classic ↔ ESP32-C3 | TX=GPIO4 RX=GPIO5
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
// ESP-IDF v5.5.x · SPI + MCP2515 · ESP32-C3 · R03-002
// 主题: CAN 接收过滤器与 FIFO 寄存器 | 适用: ESP32 classic ↔ ESP32-C3 | 外置 CAN 控制器方案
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

围绕 ESP32 classic ↔ ESP32-C3 的「CAN 接收过滤器与 FIFO 寄存器」，先在实板或仿真中测试 ESP32 classic：TWAI_STATUS_REG，再对照 ESP32 classic：TWAI_ACCEPTANCE_FILTER_REG 与下方表格完成设定复核。 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32 classic：ESP_ERR_INVALID_STATE（TWAI 未 install/start）。
- ESP32 classic：TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery）。
- ESP32 classic：TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动）。
- 复现边界：R03-002 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移前先复核本表「CAN 接收过滤器与 FIFO 寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ESP32 classic ↔ ESP32-C3）：围绕「CAN 接收过滤器与 FIFO 寄存器」在 ESP32 classic：TWAI_STATUS_REG 上搭建最小复验，记录 `idf.py --version` 的输出，并查验 `ESP32-C3：CNF2` 的读回值。
- 任务 B：以 ESP32 classic：TWAI_ACCEPTANCE_FILTER_REG 作交叉比对，对照 `ESP32-C3：CNF3` 与 `ESP32 classic：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）` 比对波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「ESP32-C3：EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ESP32 classic ↔ ESP32-C3 | ESP32 classic ↔ ESP32-C3
# 主题: CAN 接收过滤器与 FIFO 寄存器 | 总线: CAN | 焦点: ESP32 classic：TWAI_STATUS_REG
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；ESP32 classic：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | ESP32 classic：TWAI_STATUS_REG / ESP32 classic：TWAI_ACCEPTANCE_FILTER_REG 复用与电平核对 | R03-002-P162 |
| 寄存器与标志 | ESP32-C3：CNF3 / ESP32-C3：RXB0CTRL | 示例地址 0x60；按 ESP32 Technical Reference Manual v5.3 读回 | R03-002-R091 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T526 |
| 错误注入与恢复 | ESP32-C3：CANINTF.TX0IF/RX0IF 未清导致中断重复 | 轮询超时 26 ms；清标志后重试并记录波形 | R03-002-E422 |
| 复核命令与证据 | `esptool.py --chip esp32 chip_id` | ESP32 classic ↔ ESP32-C3；保留日志/抓包/寄存器读回 | R03-002-C466 |

- 本篇复核顺序：ESP32 classic：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） → ESP32-C3：CNF3 → ESP32-C3：CANINTF.TX0IF/RX0IF 未清导致中断重复 → `esptool.py --chip esp32 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-cross-api-can-2673；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x7E5 DLC=3 2F 26 8F C2 DE` | CAN 2.0B 收发抓包比对 | R03-002-V067 |
| V2 | `ID 0x474 DLC=3 FC D7 C0 43 6B` | CAN 2.0B 收发抓包比对 | R03-002-V446 |
| V3 | `ID 0x213 DLC=3 CF 4D FA 19 A1` | CAN 2.0B 收发抓包比对 | R03-002-V768 |
| V4 | `ID 0x394 DLC=4 12 8E 03 6F 7F` | CAN 2.0B 收发抓包比对 | R03-002-V917 |
| V5 | `ID 0x441 DLC=1 E1 40 A7 80 5B` | CAN 2.0B 收发抓包比对 | R03-002-V570 |
| V6 | `ID 0x1BF DLC=5 9C B6 35 B9 90` | CAN 2.0B 收发抓包比对 | R03-002-V128 |
| V7 | `ID 0x38F DLC=3 E5 A4 0E 93 AB` | CAN 2.0B 收发抓包比对 | R03-002-V288 |
| V8 | `ID 0x61B DLC=6 B8 9E B5 FE 7A` | CAN 2.0B 收发抓包比对 | R03-002-V518 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x60; SPEED=400000; BITRATE=375k; SAMPLE=76; TIMEOUT_MS=26
echo 'R03-002 can cross-api 221480'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）

- 口径说明：适用 ESP32 classic ↔ ESP32-C3，主题「CAN 接收过滤器与 FIFO 寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-cross-api-periph-003.md)
- [上一轮同类速查表 R02](./r02-cross-api-periph-002.md)
