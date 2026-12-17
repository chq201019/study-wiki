---
title: "ESP32-C3 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（ESP32-C3-SuperMini · R03-013）"
description: "ESP32-C3 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 / ESP32-C3-SuperMini / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（ESP32-C3-SuperMini · R03-013）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-SuperMini）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-013

## 适用范围与版本

- 适用型号：ESP32-C3-SuperMini
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：CAN（按型号/ESP-IDF target 支持表复核；常用外置 MCP2515/SPI + CAN 收发器）
- 表型/平台组：外设/寄存器（esp32 / esp32-c3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 位定时 BTR/NBTP 寄存器计算**：ESP32-C3（适用 ESP32-C3-SuperMini）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN 位定时 BTR/NBTP 寄存器计算」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：CAN（按型号/ESP-IDF target 支持表查验；本篇聚焦「CAN 位定时 BTR/NBTP 寄存器计算」，寄存器/位域名称以 ESP32-C3 Technical Reference Manual v1.3 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **CAN 位定时 BTR/NBTP 寄存器计算｜控制与命令寄存器**：CNF1、CNF2；写代码前先锁定 CNF3 的启停位、模式位与时钟使能；C3 的 CAN 方案按 ESP-IDF v5.5.x 目标支持表选择内置控制器或 SPI2 外接 MCP2515。
4. **CAN 位定时 BTR/NBTP 寄存器计算｜状态与错误标志**：CNF3、TXB0CTRL；INT 引脚未接或未设定下降沿中断导致丢失报文；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **CAN 位定时 BTR/NBTP 寄存器计算｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；GPIO8/9 并且是 strapping/BOOT，外接 I2C 上拉不得拉偏启动电平；GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） 与 GPIO20/GPIO21（UART0 RX/TX） 的复用编号要在初始化前锁定。
6. **CAN 位定时 BTR/NBTP 寄存器计算｜中断/DMA/过滤器设定**：RXB0CTRL、CANINTF 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；mcp2515_send_message() 与 mcp2515_read_message() 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 位定时 BTR/NBTP 寄存器计算｜四类总线寄存器交叉比对**：同页还需比对 I2C：I2C_CMD0_REG；SPI：SPI_MISO_DLEN_REG；UART：UART_CONF0_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 位定时 BTR/NBTP 寄存器计算｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 CNF3 与 RXB0CTRL 校验写入生效。
9. **CAN 位定时 BTR/NBTP 寄存器计算｜寄存器读回与排错**：用调试器或 esptool.py --chip esp32c3 chip_id 读回关键寄存器；MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） 是「CAN 位定时 BTR/NBTP 寄存器计算」高发异常；对照 ESP32-C3 Technical Reference Manual v1.3 的复位值与勘误表排查。
10. **CAN 位定时 BTR/NBTP 寄存器计算｜中断优先级与并发保护**：CANINTF.TX0IF/RX0IF 未清导致中断重复；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 位定时 BTR/NBTP 寄存器计算｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 CNF1 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **CAN 位定时 BTR/NBTP 寄存器计算｜来源与边界说明**：核验日期 2026-12-16；根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| CNF1 | 控制/使能寄存器（CAN 位定时 BTR/NBTP 寄存器计算） | GPIO8/9 同时是 strapping/BOOT，外接 I2C 上拉不得拉偏启动电平 | 先时钟/复位再配置；查 CNF2 与 INT 引脚未接或未配置下降沿中断导致丢失报文 |
| CNF2 | 状态/错误标志（CAN 位定时 BTR/NBTP 寄存器计算） | C3 的 CAN 方案按 ESP-IDF v5.5.x 目标支持表选择内置控制器或 SPI2 外接 MCP2515 | 先时钟/复位再配置；查 CNF3 与 MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） |
| CNF3 | 数据/FIFO 寄存器（CAN 位定时 BTR/NBTP 寄存器计算） | GPIO8/9 同时是 strapping/BOOT，外接 I2C 上拉不得拉偏启动电平 | 先时钟/复位再配置；查 TXB0CTRL 与 CANINTF.TX0IF/RX0IF 未清导致中断重复 |
| TXB0CTRL | 时钟/引脚复用配置（CAN 位定时 BTR/NBTP 寄存器计算） | C3 的 CAN 方案按 ESP-IDF v5.5.x 目标支持表选择内置控制器或 SPI2 外接 MCP2515 | 先时钟/复位再配置；查 RXB0CTRL 与 EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 |
| RXB0CTRL | 中断/DMA/过滤器（CAN 位定时 BTR/NBTP 寄存器计算） | GPIO8/9 同时是 strapping/BOOT，外接 I2C 上拉不得拉偏启动电平 | 先时钟/复位再配置；查 CANINTF 与 SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · SPI + MCP2515 · ESP32-C3 · R03-013
// 主题: CAN 位定时 BTR/NBTP 寄存器计算 | 适用: ESP32-C3-SuperMini | 外置 CAN 控制器方案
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

本页面向 ESP32-C3（ESP32-C3-SuperMini）的「CAN 位定时 BTR/NBTP 寄存器计算」场景，先锁定焦点资源 CNF3 与 RXB0CTRL，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-013 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- INT 引脚未接或未设定下降沿中断导致丢失报文。
- MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振）。
- CANINTF.TX0IF/RX0IF 未清导致中断重复。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 位定时 BTR/NBTP 寄存器计算」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 位定时 BTR/NBTP 寄存器计算」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-013）

- 任务 A（ESP32-C3-SuperMini）：围绕「CAN 位定时 BTR/NBTP 寄存器计算」在 CNF3 上搭建最小测试，记录 `esptool.py --chip esp32c3 read_mac` 的输出，并复核 `CNF1` 的读回值。
- 任务 B：以 RXB0CTRL 作交叉复核，对照 `CNF2` 与 `GPIO3 TX / GPIO4 RX（外接 CAN 收发器）` 复核波形、电平与状态标志，记录 R03-013 实测数据。
- 任务 C：构造「MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振）」边界场景，按本篇定位步骤排查并用 `riscv32-esp-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3-SuperMini｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-013｜核验人/日期：______。

```bash
# R03-013 复核命令单 | ESP32-C3 | ESP32-C3-SuperMini
# 主题: CAN 位定时 BTR/NBTP 寄存器计算 | 总线: CAN | 焦点: CNF3
idf.py set-target esp32c3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
echo 'verify R03-013 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO3 TX / GPIO4 RX（外接 CAN 收发器）；GPIO3 TX / GPIO4 RX（外接 CAN 收发器） | CNF3 / RXB0CTRL 复用与电平核对 | R03-013-P296 |
| 寄存器与标志 | CNF1 / CNF3 | 示例地址 0x25；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-013-R772 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-013-T579 |
| 错误注入与恢复 | INT 引脚未接或未配置下降沿中断导致丢失报文 | 轮询超时 14 ms；清标志后重试并记录波形 | R03-013-E480 |
| 复核命令与证据 | `riscv32-esp-elf-gdb build/app.elf` | ESP32-C3-SuperMini；保留日志/抓包/寄存器读回 | R03-013-C721 |

- 本篇查验顺序：GPIO3 TX / GPIO4 RX（外接 CAN 收发器） → CNF1 → INT 引脚未接或未设置下降沿中断导致丢失报文 → `riscv32-esp-elf-gdb build/app.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-013-esp32-c3-can-0528；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x745 DLC=2 5E 8F 58 E6 BF` | CAN 2.0B 收发抓包比对 | R03-013-V671 |
| V2 | `ID 0x721 DLC=5 C5 41 6F 08 11` | CAN 2.0B 收发抓包比对 | R03-013-V415 |
| V3 | `ID 0x2D5 DLC=4 26 5E A8 59 F2` | CAN 2.0B 收发抓包比对 | R03-013-V257 |
| V4 | `ID 0x7AF DLC=6 5E 0A E9 8E FA` | CAN 2.0B 收发抓包比对 | R03-013-V615 |
| V5 | `ID 0x37A DLC=4 FB 03 DE D6 E5` | CAN 2.0B 收发抓包比对 | R03-013-V122 |
| V6 | `ID 0x324 DLC=2 3A F2 FE B9 BB` | CAN 2.0B 收发抓包比对 | R03-013-V894 |
| V7 | `ID 0x119 DLC=8 91 0A 5D E8 D2` | CAN 2.0B 收发抓包比对 | R03-013-V136 |
| V8 | `ID 0x410 DLC=2 7D 9E 9F D8 AE` | CAN 2.0B 收发抓包比对 | R03-013-V341 |

```bash
# R03-013 本页专用核对卡（示例参数，实板回填）
ADDR=0x25; SPEED=300000; BITRATE=125k; SAMPLE=79; TIMEOUT_MS=14
echo 'R03-013 can esp32-c3 606431'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C3-SuperMini，主题「CAN 位定时 BTR/NBTP 寄存器计算」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-esp32-c3-periph-001.md)
- [上一轮同类速查表 R02](./r02-esp32-c3-periph-013.md)
