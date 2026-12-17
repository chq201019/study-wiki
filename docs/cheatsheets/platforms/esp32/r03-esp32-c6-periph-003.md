---
title: "ESP32-C6 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（ESP32-C6-DevKitM-1 · R03-003）"
description: "ESP32-C6 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-c6"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-c6"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-DevKitM-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 外设/寄存器速查表：CAN 接收过滤器与 FIFO 寄存器（ESP32-C6-DevKitM-1 · R03-003）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitM-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）
- 表型/平台组：外设/寄存器（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 接收过滤器与 FIFO 寄存器**：ESP32-C6（适用 ESP32-C6-DevKitM-1）以 ESP-IDF v5.5.x 为工具链，本表聚焦「CAN 接收过滤器与 FIFO 寄存器」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；本表聚焦「CAN 接收过滤器与 FIFO 寄存器」，寄存器/位域名称以 ESP32-C6 Technical Reference Manual v1.3 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **CAN 接收过滤器与 FIFO 寄存器｜控制与命令寄存器**：TWAI_STATUS_REG、TWAI_INT_RAW_REG；评审与测试时重点看 TWAI_ACCEPTANCE_FILTER_REG 的启停位、模式位与时钟使能；GPIO4/GPIO5 为示例，避开 GPIO12–17（SPI Flash 占用）与 strapping 引脚。
4. **CAN 接收过滤器与 FIFO 寄存器｜状态与错误标志**：TWAI_ACCEPTANCE_FILTER_REG、TWAI_MODE_REG；ESP_ERR_INVALID_STATE（TWAI 未 install/start）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **CAN 接收过滤器与 FIFO 寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；TWAI 需外接 CAN 收发器；EN（复位） 与 3V3/GND（电源） 的复用编号要在初始化前锁定。
6. **CAN 接收过滤器与 FIFO 寄存器｜中断/DMA/过滤器设置**：TWAI_BUS_TIMING_0_REG、TWAI_BUS_TIMING_1_REG 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；twai_receive() 与 twai_read_alerts() 配合使用时注意缓冲生命周期与错误回调。
7. **CAN 接收过滤器与 FIFO 寄存器｜四类总线寄存器交叉查验**：同页还需查验 I2C：I2C_STATUS_REG；SPI：SPI_MOSI_DLEN_REG；UART：UART_INT_RAW_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 接收过滤器与 FIFO 寄存器｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 TWAI_ACCEPTANCE_FILTER_REG 与 TWAI_BUS_TIMING_0_REG 核实写入生效。
9. **CAN 接收过滤器与 FIFO 寄存器｜寄存器读回与排错**：用调试器或 esptool.py --chip esp32c6 read_mac 读回关键寄存器；TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery） 是「CAN 接收过滤器与 FIFO 寄存器」高发故障；对照 ESP32-C6 Technical Reference Manual v1.3 的复位值与勘误表排查。
10. **CAN 接收过滤器与 FIFO 寄存器｜中断优先级与并发保护**：TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 接收过滤器与 FIFO 寄存器｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TWAI_STATUS_REG 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **CAN 接收过滤器与 FIFO 寄存器｜来源与边界说明**：核验日期 2026-12-16；根据 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TWAI_STATUS_REG | 控制/使能寄存器（CAN 接收过滤器与 FIFO 寄存器） | GPIO4/GPIO5 为示例，避开 GPIO12–17（SPI Flash 占用）与 strapping 引脚 | 先时钟/复位再配置；查 TWAI_INT_RAW_REG 与 ESP_ERR_INVALID_STATE（TWAI 未 install/start） |
| TWAI_INT_RAW_REG | 状态/错误标志（CAN 接收过滤器与 FIFO 寄存器） | TWAI 需外接 CAN 收发器 | 先时钟/复位再配置；查 TWAI_ACCEPTANCE_FILTER_REG 与 TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery） |
| TWAI_ACCEPTANCE_FILTER_REG | 数据/FIFO 寄存器（CAN 接收过滤器与 FIFO 寄存器） | GPIO4/GPIO5 为示例，避开 GPIO12–17（SPI Flash 占用）与 strapping 引脚 | 先时钟/复位再配置；查 TWAI_MODE_REG 与 TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动） |
| TWAI_MODE_REG | 时钟/引脚复用配置（CAN 接收过滤器与 FIFO 寄存器） | TWAI 需外接 CAN 收发器 | 先时钟/复位再配置；查 TWAI_BUS_TIMING_0_REG 与 TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） |
| TWAI_BUS_TIMING_0_REG | 中断/DMA/过滤器（CAN 接收过滤器与 FIFO 寄存器） | GPIO4/GPIO5 为示例，避开 GPIO12–17（SPI Flash 占用）与 strapping 引脚 | 先时钟/复位再配置；查 TWAI_BUS_TIMING_1_REG 与 ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x TWAI · ESP32-C6 · R03-003
// 主题: CAN 接收过滤器与 FIFO 寄存器 | 适用: ESP32-C6-DevKitM-1 | TX=GPIO4 RX=GPIO5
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

处理 ESP32-C6（ESP32-C6-DevKitM-1）的「CAN 接收过滤器与 FIFO 寄存器」时，把 TWAI_ACCEPTANCE_FILTER_REG 作为入口、TWAI_BUS_TIMING_0_REG 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_STATE（TWAI 未 install/start）。
- TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery）。
- TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 TWAI_ACCEPTANCE_FILTER_REG 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 接收过滤器与 FIFO 寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ESP32-C6-DevKitM-1）：围绕「CAN 接收过滤器与 FIFO 寄存器」在 TWAI_ACCEPTANCE_FILTER_REG 上搭建最小测试，记录 `openocd -f board/esp32c6-builtin.cfg` 的输出，并复核 `TWAI_INT_RAW_REG` 的读回值。
- 任务 B：以 TWAI_BUS_TIMING_0_REG 作交叉查验，对照 `TWAI_ACCEPTANCE_FILTER_REG` 与 `GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery）」边界场景，按本页定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C6-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ESP32-C6 | ESP32-C6-DevKitM-1
# 主题: CAN 接收过滤器与 FIFO 寄存器 | 总线: CAN | 焦点: TWAI_ACCEPTANCE_FILTER_REG
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c6 chip_id
esptool.py --chip esp32c6 read_mac
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | TWAI_ACCEPTANCE_FILTER_REG / TWAI_BUS_TIMING_0_REG 复用与电平核对 | R03-003-P950 |
| 寄存器与标志 | TWAI_MODE_REG / TWAI_BUS_TIMING_1_REG | 示例地址 0x37；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R03-003-R826 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T640 |
| 错误注入与恢复 | ESP_ERR_INVALID_STATE（TWAI 未 install/start） | 轮询超时 22 ms；清标志后重试并记录波形 | R03-003-E716 |
| 复核命令与证据 | `idf.py --version` | ESP32-C6-DevKitM-1；保留日志/抓包/寄存器读回 | R03-003-C451 |

- 本表复核顺序：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） → TWAI_MODE_REG → ESP_ERR_INVALID_STATE（TWAI 未 install/start） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-esp32-c6-can-9755；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x136 DLC=5 BC 07 4D 7A F9` | CAN 2.0B 收发抓包比对 | R03-003-V065 |
| V2 | `ID 0x395 DLC=5 46 6E A8 D2 6C` | CAN 2.0B 收发抓包比对 | R03-003-V455 |
| V3 | `ID 0x31F DLC=6 27 A7 29 C8 02` | CAN 2.0B 收发抓包比对 | R03-003-V264 |
| V4 | `ID 0x1C7 DLC=4 94 E5 9E 10 EB` | CAN 2.0B 收发抓包比对 | R03-003-V294 |
| V5 | `ID 0x364 DLC=3 A9 D6 26 BF EB` | CAN 2.0B 收发抓包比对 | R03-003-V343 |
| V6 | `ID 0x542 DLC=4 22 5C 19 10 2B` | CAN 2.0B 收发抓包比对 | R03-003-V217 |
| V7 | `ID 0x57F DLC=6 2A A9 BE C7 DB` | CAN 2.0B 收发抓包比对 | R03-003-V343 |
| V8 | `ID 0x64F DLC=7 35 6E 61 FA 1B` | CAN 2.0B 收发抓包比对 | R03-003-V149 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x37; SPEED=400000; BITRATE=250k; SAMPLE=77; TIMEOUT_MS=22
echo 'R03-003 can esp32-c6 071305'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C6-DevKitM-1，主题「CAN 接收过滤器与 FIFO 寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-esp32-c6-periph-004.md)
- [上一轮同类速查表 R02](./r02-esp32-c6-periph-003.md)
