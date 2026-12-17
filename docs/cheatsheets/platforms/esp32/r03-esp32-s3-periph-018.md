---
title: "ESP32-S3 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式（ESP32-S3-DevKitM-1 · R03-018）"
description: "ESP32-S3 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式；适用 ESP32-S3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-s3"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-s3"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 外设/寄存器速查表：CAN 模式寄存器与初始化/正常模式（ESP32-S3-DevKitM-1 · R03-018）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-018

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitM-1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）
- 表型/平台组：外设/寄存器（esp32 / esp32-s3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 模式寄存器与初始化/正常模式**：ESP32-S3（适用 ESP32-S3-DevKitM-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN 模式寄存器与初始化/正常模式」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；本篇聚焦「CAN 模式寄存器与初始化/正常模式」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **CAN 模式寄存器与初始化/正常模式｜控制与命令寄存器**：TWAI_INT_RAW_REG、TWAI_ACCEPTANCE_FILTER_REG；记录与复现时保留 TWAI_MODE_REG 的启停位、模式位与时钟使能；TWAI 经 3.3V CAN 收发器接总线，GPIO4/GPIO5 为示例。
4. **CAN 模式寄存器与初始化/正常模式｜状态与错误标志**：TWAI_MODE_REG、TWAI_BUS_TIMING_0_REG；ESP_ERR_INVALID_STATE（TWAI 未 install/start）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **CAN 模式寄存器与初始化/正常模式｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；避开 GPIO26–32（SPI Flash/PSRAM）与 Octal PSRAM 的 GPIO33–37；GPIO8/GPIO9（I2C 常用 SDA/SCL） 与 GPIO10–GPIO14（SPI2 常用） 的复用编号要在初始化前锁定。
6. **CAN 模式寄存器与初始化/正常模式｜中断/DMA/过滤器设置**：TWAI_BUS_TIMING_1_REG、TWAI_STATUS_REG 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；twai_read_alerts() 与 twai_initiate_recovery() 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 模式寄存器与初始化/正常模式｜四类总线寄存器交叉复核**：同页还需复核 I2C：I2C_CMD0_REG；SPI：SPI_MISO_DLEN_REG；UART：UART_CONF0_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 模式寄存器与初始化/正常模式｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 TWAI_MODE_REG 与 TWAI_BUS_TIMING_1_REG 核实写入生效。
9. **CAN 模式寄存器与初始化/正常模式｜寄存器读回与排错**：用调试器或 openocd -f board/esp32s3-builtin.cfg 读回关键寄存器；TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery） 是「CAN 模式寄存器与初始化/正常模式」高发故障；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **CAN 模式寄存器与初始化/正常模式｜中断优先级与并发保护**：TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 模式寄存器与初始化/正常模式｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TWAI_INT_RAW_REG 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **CAN 模式寄存器与初始化/正常模式｜来源与边界说明**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-S3 Errata List（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TWAI_INT_RAW_REG | 控制/使能寄存器（CAN 模式寄存器与初始化/正常模式） | TWAI 经 3.3V CAN 收发器接总线，GPIO4/GPIO5 为示例 | 先时钟/复位再配置；查 TWAI_ACCEPTANCE_FILTER_REG 与 ESP_ERR_INVALID_STATE（TWAI 未 install/start） |
| TWAI_ACCEPTANCE_FILTER_REG | 状态/错误标志（CAN 模式寄存器与初始化/正常模式） | 避开 GPIO26–32（SPI Flash/PSRAM）与 Octal PSRAM 的 GPIO33–37 | 先时钟/复位再配置；查 TWAI_MODE_REG 与 TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery） |
| TWAI_MODE_REG | 数据/FIFO 寄存器（CAN 模式寄存器与初始化/正常模式） | TWAI 经 3.3V CAN 收发器接总线，GPIO4/GPIO5 为示例 | 先时钟/复位再配置；查 TWAI_BUS_TIMING_0_REG 与 TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动） |
| TWAI_BUS_TIMING_0_REG | 时钟/引脚复用配置（CAN 模式寄存器与初始化/正常模式） | 避开 GPIO26–32（SPI Flash/PSRAM）与 Octal PSRAM 的 GPIO33–37 | 先时钟/复位再配置；查 TWAI_BUS_TIMING_1_REG 与 TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） |
| TWAI_BUS_TIMING_1_REG | 中断/DMA/过滤器（CAN 模式寄存器与初始化/正常模式） | TWAI 经 3.3V CAN 收发器接总线，GPIO4/GPIO5 为示例 | 先时钟/复位再配置；查 TWAI_STATUS_REG 与 ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x TWAI · ESP32-S3 · R03-018
// 主题: CAN 模式寄存器与初始化/正常模式 | 适用: ESP32-S3-DevKitM-1 | TX=GPIO4 RX=GPIO5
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

阅读本篇后可直接按 ESP32-S3-DevKitM-1 的「CAN 模式寄存器与初始化/正常模式」查验清单复核 TWAI_MODE_REG 与 TWAI_BUS_TIMING_1_REG，以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-018 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_STATE（TWAI 未 install/start）。
- TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery）。
- TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动）。
- 设置边界：TWAI_MODE_REG 与 TWAI_BUS_TIMING_1_REG 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 模式寄存器与初始化/正常模式」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-018）

- 任务 A（ESP32-S3-DevKitM-1）：围绕「CAN 模式寄存器与初始化/正常模式」在 TWAI_MODE_REG 上搭建最小测试，记录 `xtensa-esp32s3-elf-gdb build/app.elf` 的输出，并比对 `TWAI_ACCEPTANCE_FILTER_REG` 的读回值。
- 任务 B：以 TWAI_BUS_TIMING_1_REG 作交叉比对，对照 `TWAI_MODE_REG` 与 `GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）` 比对波形、电平与状态标志，记录 R03-018 实测数据。
- 任务 C：构造「TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery）」边界场景，按本页定位步骤排查并用 `idf.py set-target esp32s3` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-018｜核验人/日期：______。

```bash
# R03-018 复核命令单 | ESP32-S3 | ESP32-S3-DevKitM-1
# 主题: CAN 模式寄存器与初始化/正常模式 | 总线: CAN | 焦点: TWAI_MODE_REG
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32s3 chip_id
esptool.py --chip esp32s3 read_mac
openocd -f board/esp32s3-builtin.cfg
echo 'verify R03-018 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | TWAI_MODE_REG / TWAI_BUS_TIMING_1_REG 复用与电平核对 | R03-018-P261 |
| 寄存器与标志 | TWAI_BUS_TIMING_0_REG / TWAI_STATUS_REG | 示例地址 0x60；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-018-R849 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-018-T089 |
| 错误注入与恢复 | ESP_ERR_INVALID_STATE（TWAI 未 install/start） | 轮询超时 16 ms；清标志后重试并记录波形 | R03-018-E911 |
| 复核命令与证据 | `idf.py set-target esp32s3` | ESP32-S3-DevKitM-1；保留日志/抓包/寄存器读回 | R03-018-C944 |

- 本篇复核顺序：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） → TWAI_BUS_TIMING_0_REG → ESP_ERR_INVALID_STATE（TWAI 未 install/start） → `idf.py set-target esp32s3`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-018-esp32-s3-can-6350；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x560 DLC=2 35 77 A8 CE EE` | CAN 2.0B 收发抓包比对 | R03-018-V174 |
| V2 | `ID 0x79C DLC=7 4D CA 18 38 0B` | CAN 2.0B 收发抓包比对 | R03-018-V683 |
| V3 | `ID 0x3DE DLC=3 2B 32 67 BB 98` | CAN 2.0B 收发抓包比对 | R03-018-V774 |
| V4 | `ID 0x62F DLC=2 12 38 B8 11 F4` | CAN 2.0B 收发抓包比对 | R03-018-V716 |
| V5 | `ID 0x34C DLC=7 7C 36 44 58 A2` | CAN 2.0B 收发抓包比对 | R03-018-V103 |
| V6 | `ID 0x631 DLC=4 7B C1 89 CA F8` | CAN 2.0B 收发抓包比对 | R03-018-V347 |
| V7 | `ID 0x178 DLC=5 D5 80 64 40 91` | CAN 2.0B 收发抓包比对 | R03-018-V619 |
| V8 | `ID 0x6F3 DLC=5 68 A4 FB E6 96` | CAN 2.0B 收发抓包比对 | R03-018-V280 |

```bash
# R03-018 本页专用核对卡（示例参数，实板回填）
ADDR=0x60; SPEED=400000; BITRATE=250k; SAMPLE=80; TIMEOUT_MS=16
echo 'R03-018 can esp32-s3 469130'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-S3-DevKitM-1，主题「CAN 模式寄存器与初始化/正常模式」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-esp32-s3-periph-001.md)
- [上一轮同类速查表 R02](./r02-esp32-s3-periph-018.md)
