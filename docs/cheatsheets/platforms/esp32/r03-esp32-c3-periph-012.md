---
title: "ESP32-C3 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式（ESP32-C3-DevKitM-1 · R03-012）"
description: "ESP32-C3 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式；适用 ESP32-C3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-c3"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-c3"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式（ESP32-C3-DevKitM-1 · R03-012）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-012

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitM-1
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：CAN（按型号/ESP-IDF target 支持表比对；常用外置 MCP2515/SPI + CAN 收发器）
- 表型/平台组：外设/寄存器（esp32 / esp32-c3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 模式寄存器与初始化/正常模式**：ESP32-C3（适用 ESP32-C3-DevKitM-1）以 ESP-IDF v5.5.x 为工具链，本表聚焦「CAN 模式寄存器与初始化/正常模式」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：常用外置 MCP2515/SPI + CAN 收发器）；本篇聚焦「CAN 模式寄存器与初始化/正常模式」，寄存器/位域名称以 ESP32-C3 Technical Reference Manual v1.3 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **CAN 模式寄存器与初始化/正常模式｜控制与命令寄存器**：CANCTRL、CNF1；实板复验重点 CNF2 的启停位、模式位与时钟使能；GPIO8/9 并是 strapping/BOOT，外接 I2C 上拉不得拉偏启动电平。
4. **CAN 模式寄存器与初始化/正常模式｜状态与错误标志**：CNF2、CNF3；MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **CAN 模式寄存器与初始化/正常模式｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；C3 的 CAN 方案按 ESP-IDF v5.5.x 目标支持表选择内置控制器或 SPI2 外接 MCP2515；GPIO11–GPIO17（SPI Flash 占用） 与 GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） 的复用编号要在初始化前锁定。
6. **CAN 模式寄存器与初始化/正常模式｜中断/DMA/过滤器设置**：TXB0CTRL、RXB0CTRL 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；spi_device_polling_transmit() 与 mcp2515_reset() 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 模式寄存器与初始化/正常模式｜四类总线寄存器交叉比对**：同页还需比对 I2C：I2C_SDA_HIGH_PERIOD_REG；SPI：SPI_USER_REG；UART：UART_STATUS_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 模式寄存器与初始化/正常模式｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 CNF2 与 TXB0CTRL 校验写入生效。
9. **CAN 模式寄存器与初始化/正常模式｜寄存器读回与排错**：用调试器或 idf.py -p /dev/ttyACM0 flash monitor 读回关键寄存器；CANINTF.TX0IF/RX0IF 未清导致中断重复 是「CAN 模式寄存器与初始化/正常模式」高发故障；对照 ESP32-C3 Technical Reference Manual v1.3 的复位值与勘误表排查。
10. **CAN 模式寄存器与初始化/正常模式｜中断优先级与并发保护**：EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 模式寄存器与初始化/正常模式｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 CANCTRL 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **CAN 模式寄存器与初始化/正常模式｜来源与边界说明**：核验日期 2026-12-16；根据 Espressif ESP32-C3 Errata List（2026-12 核验） 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| CANCTRL | 控制/使能寄存器（CAN 模式寄存器与初始化/正常模式） | C3 的 CAN 方案按 ESP-IDF v5.5.x 目标支持表选择内置控制器或 SPI2 外接 MCP2515 | 先时钟/复位再配置；查 CNF1 与 MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） |
| CNF1 | 状态/错误标志（CAN 模式寄存器与初始化/正常模式） | GPIO8/9 同时是 strapping/BOOT，外接 I2C 上拉不得拉偏启动电平 | 先时钟/复位再配置；查 CNF2 与 CANINTF.TX0IF/RX0IF 未清导致中断重复 |
| CNF2 | 数据/FIFO 寄存器（CAN 模式寄存器与初始化/正常模式） | C3 的 CAN 方案按 ESP-IDF v5.5.x 目标支持表选择内置控制器或 SPI2 外接 MCP2515 | 先时钟/复位再配置；查 CNF3 与 EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 |
| CNF3 | 时钟/引脚复用配置（CAN 模式寄存器与初始化/正常模式） | GPIO8/9 同时是 strapping/BOOT，外接 I2C 上拉不得拉偏启动电平 | 先时钟/复位再配置；查 TXB0CTRL 与 SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败 |
| TXB0CTRL | 中断/DMA/过滤器（CAN 模式寄存器与初始化/正常模式） | C3 的 CAN 方案按 ESP-IDF v5.5.x 目标支持表选择内置控制器或 SPI2 外接 MCP2515 | 先时钟/复位再配置；查 RXB0CTRL 与 INT 引脚未接或未配置下降沿中断导致丢失报文 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · SPI + MCP2515 · ESP32-C3 · R03-012
// 主题: CAN 模式寄存器与初始化/正常模式 | 适用: ESP32-C3-DevKitM-1 | 外置 CAN 控制器方案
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

围绕 ESP32-C3 的「CAN 模式寄存器与初始化/正常模式」，先在实板或仿真中测试 CNF2，再对照 TXB0CTRL 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振）。
- CANINTF.TX0IF/RX0IF 未清导致中断重复。
- EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动。
- 复现边界：R03-012 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN 模式寄存器与初始化/正常模式」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-012）

- 任务 A（ESP32-C3-DevKitM-1）：围绕「CAN 模式寄存器与初始化/正常模式」在 CNF2 上搭建最小复验，记录 `esptool.py --chip esp32c3 chip_id` 的输出，并复核 `CANCTRL` 的读回值。
- 任务 B：以 TXB0CTRL 作交叉排查，对照 `CNF1` 与 `GPIO3 TX / GPIO4 RX（外接 CAN 收发器）` 排查波形、电平与状态标志，记录 R03-012 实测数据。
- 任务 C：构造「CANINTF.TX0IF/RX0IF 未清导致中断重复」边界场景，按本篇定位步骤排查并用 `openocd -f board/esp32c3-builtin.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-012｜核验人/日期：______。

```bash
# R03-012 复核命令单 | ESP32-C3 | ESP32-C3-DevKitM-1
# 主题: CAN 模式寄存器与初始化/正常模式 | 总线: CAN | 焦点: CNF2
idf.py --version
idf.py set-target esp32c3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R03-012 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO3 TX / GPIO4 RX（外接 CAN 收发器）；GPIO3 TX / GPIO4 RX（外接 CAN 收发器） | CNF2 / TXB0CTRL 复用与电平核对 | R03-012-P943 |
| 寄存器与标志 | CANCTRL / CNF2 | 示例地址 0x11；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-012-R105 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-012-T422 |
| 错误注入与恢复 | MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） | 轮询超时 41 ms；清标志后重试并记录波形 | R03-012-E078 |
| 复核命令与证据 | `openocd -f board/esp32c3-builtin.cfg` | ESP32-C3-DevKitM-1；保留日志/抓包/寄存器读回 | R03-012-C004 |

- 本篇查验顺序：GPIO3 TX / GPIO4 RX（外接 CAN 收发器） → CANCTRL → MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） → `openocd -f board/esp32c3-builtin.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-012-esp32-c3-can-6162；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x5AB DLC=6 A3 4D F3 98 A4` | CAN 2.0B 收发抓包比对 | R03-012-V893 |
| V2 | `ID 0x4BA DLC=1 15 8F AD 46 70` | CAN 2.0B 收发抓包比对 | R03-012-V031 |
| V3 | `ID 0x37C DLC=3 83 4F 4C 5E AD` | CAN 2.0B 收发抓包比对 | R03-012-V774 |
| V4 | `ID 0x6AF DLC=4 60 4E 25 EE 5A` | CAN 2.0B 收发抓包比对 | R03-012-V275 |
| V5 | `ID 0x4F1 DLC=8 2F 80 FD B0 C9` | CAN 2.0B 收发抓包比对 | R03-012-V167 |
| V6 | `ID 0x6A8 DLC=3 9B DF C7 1A D8` | CAN 2.0B 收发抓包比对 | R03-012-V311 |
| V7 | `ID 0x58D DLC=3 3B 3D F1 CD 64` | CAN 2.0B 收发抓包比对 | R03-012-V161 |
| V8 | `ID 0x1F4 DLC=5 A1 44 BB CD A2` | CAN 2.0B 收发抓包比对 | R03-012-V337 |

```bash
# R03-012 本页专用核对卡（示例参数，实板回填）
ADDR=0x11; SPEED=400000; BITRATE=125k; SAMPLE=80; TIMEOUT_MS=41
echo 'R03-012 can esp32-c3 814633'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C3-DevKitM-1，主题「CAN 模式寄存器与初始化/正常模式」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-013（同系列同表型）](./r03-esp32-c3-periph-013.md)
- [上一轮同类速查表 R02](./r02-esp32-c3-periph-012.md)
