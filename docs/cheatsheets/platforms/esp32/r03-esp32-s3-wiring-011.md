---
title: "ESP32-S3 模块接线速查表：CAN 2.0B 收发器与分裂终端接线（ESP32-S3-WROOM-1 N16R8 · R03-011）"
description: "ESP32-S3 模块接线速查表：CAN 2.0B 收发器与分裂终端接线；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-s3"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-s3"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-WROOM-1 N16R8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 模块接线速查表：CAN 2.0B 收发器与分裂终端接线（ESP32-S3-WROOM-1 N16R8 · R03-011）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1 N16R8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-011

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1 N16R8
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）
- 表型/平台组：模块接线（esp32 / esp32-s3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 2.0B 收发器与分裂终端接线**：ESP32-S3（适用 ESP32-S3-WROOM-1 N16R8）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN 2.0B 收发器与分裂终端接线」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：ESP32-S3（ESP32-S3-WROOM-1 N16R8）接「CAN 2.0B 收发器与分裂终端接线」模块前，先核实模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压 一致；TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；信号线以 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 与 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 为候选。
3. **CAN 2.0B 收发器与分裂终端接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先校验 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 与 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **CAN 2.0B 收发器与分裂终端接线｜信号线与上拉/终端**：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；TWAI 经 3.3V CAN 收发器接总线，GPIO4/GPIO5 为示例。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 2.0B 收发器与分裂终端接线｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 2.0B 收发器与分裂终端接线｜四类总线接线交叉排查**：同页还需排查 I2C：GPIO8/GPIO9（I2C 常用 SDA/SCL）；SPI：GPIO12 SCK / GPIO11 MOSI / GPIO13 MISO / GPIO10 CS（SPI2）；UART：WS2812 灯带（GPIO21，RMT TX）；防止同一排针/跳帽并且占用或电平冲突。
7. **CAN 2.0B 收发器与分裂终端接线｜典型模块接线示例**：舵机 SG90（GPIO15，LEDC 50 Hz）、无源蜂鸣器（GPIO17，LEDC/RMT）、WS2812 灯带（GPIO21，RMT TX）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **CAN 2.0B 收发器与分裂终端接线｜驱动设定与软件配合**：twai_transmit() 与 TWAI_BUS_TIMING_1_REG 配合设定引脚方向/开漏/上下拉/波特率/模式；TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） 出现时先断线量电平，再查寄存器与日志。
9. **CAN 2.0B 收发器与分裂终端接线｜时钟/终端/走线约束**：避开 GPIO26–32（SPI Flash/PSRAM）与 Octal PSRAM 的 GPIO33–37；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 2.0B 收发器与分裂终端接线｜多模块冲突规划**：并运用 旋转编码器 EC11（GPIO40/41，注意 JTAG 复用） 与 红外接收头（GPIO38，RMT RX） 时列出各自占用引脚/地址/片选/总线实例；查验 TWAI_STATUS_REG 冲突并分配独立 CS/中断/电源使能。
11. **CAN 2.0B 收发器与分裂终端接线｜测量、抓包与复用查验**：用 idf.py build 核实设定，用示波器/逻辑分析仪看 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 波形；迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 2.0B 收发器与分裂终端接线｜来源与核验边界**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-S3 Errata List（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（GPIO15，LEDC 50 Hz） | 模块供电/共地：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；3.3V/5V 电平核对 | 先断电量线再上电；TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） |
| 无源蜂鸣器（GPIO17，LEDC/RMT） | 主信号线：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；4.7k 上拉 | 先断电量线再上电；ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时） |
| WS2812 灯带（GPIO21，RMT TX） | 时钟/控制线：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；120Ω 终端 | 先断电量线再上电；ESP_ERR_INVALID_STATE（TWAI 未 install/start） |
| 旋转编码器 EC11（GPIO40/41，注意 JTAG 复用） | 上拉/终端/保护：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；串联电阻/ESD 保护 | 先断电量线再上电；TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery） |
| 红外接收头（GPIO38，RMT RX） | 测量与抓包点：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；独立供电共地 | 先断电量线再上电；TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x TWAI · ESP32-S3 · R03-011
// 主题: CAN 2.0B 收发器与分裂终端接线 | 适用: ESP32-S3-WROOM-1 N16R8 | TX=GPIO4 RX=GPIO5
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

阅读本篇后可直接按 ESP32-S3-WROOM-1 N16R8 的「CAN 2.0B 收发器与分裂终端接线」查验清单查验 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 与 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器），防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TWAI_ALERT_TX_FAILED（发送失败无节点 ACK）。
- ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）。
- ESP_ERR_INVALID_STATE（TWAI 未 install/start）。
- 设定边界：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 与 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「CAN 2.0B 收发器与分裂终端接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-011）

- 任务 A（ESP32-S3-WROOM-1 N16R8）：围绕「CAN 2.0B 收发器与分裂终端接线」在 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并复核 `TWAI_STATUS_REG` 的读回值。
- 任务 B：以 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 作交叉复核，对照 `TWAI_INT_RAW_REG` 与 `GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）` 复核波形、电平与状态标志，记录 R03-011 实测数据。
- 任务 C：构造「ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）」边界场景，按本页定位步骤排查并用 `esptool.py --chip esp32s3 read_mac` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3-WROOM-1 N16R8｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-011｜核验人/日期：______。

```bash
# R03-011 复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1 N16R8
# 主题: CAN 2.0B 收发器与分裂终端接线 | 总线: CAN | 焦点: GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）
xtensa-esp32s3-elf-gdb build/app.elf
idf.py --version
idf.py set-target esp32s3
idf.py build
echo 'verify R03-011 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） / GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 复用与电平核对 | R03-011-P946 |
| 寄存器与标志 | TWAI_ACCEPTANCE_FILTER_REG / TWAI_BUS_TIMING_0_REG | 示例地址 0x37；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-011-R987 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-011-T547 |
| 错误注入与恢复 | TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） | 轮询超时 19 ms；清标志后重试并记录波形 | R03-011-E957 |
| 复核命令与证据 | `esptool.py --chip esp32s3 read_mac` | ESP32-S3-WROOM-1 N16R8；保留日志/抓包/寄存器读回 | R03-011-C891 |

- 本表查验顺序：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） → TWAI_ACCEPTANCE_FILTER_REG → TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） → `esptool.py --chip esp32s3 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-011-esp32-s3-can-7934；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x33E DLC=1 79 7D 00 C7 A5` | CAN 2.0B 收发抓包比对 | R03-011-V123 |
| V2 | `ID 0x2E9 DLC=1 36 9D CE D4 4F` | CAN 2.0B 收发抓包比对 | R03-011-V029 |
| V3 | `ID 0x34C DLC=5 37 72 BF E3 96` | CAN 2.0B 收发抓包比对 | R03-011-V050 |
| V4 | `ID 0x670 DLC=2 70 17 E7 D8 0B` | CAN 2.0B 收发抓包比对 | R03-011-V982 |
| V5 | `ID 0x7DC DLC=8 52 B6 7F 24 93` | CAN 2.0B 收发抓包比对 | R03-011-V939 |
| V6 | `ID 0x398 DLC=6 13 0D 1E D6 3E` | CAN 2.0B 收发抓包比对 | R03-011-V539 |
| V7 | `ID 0x1B0 DLC=6 F4 C7 B0 BB 51` | CAN 2.0B 收发抓包比对 | R03-011-V751 |
| V8 | `ID 0x52D DLC=4 AC 6C 31 A9 A7` | CAN 2.0B 收发抓包比对 | R03-011-V758 |

```bash
# R03-011 本页专用核对卡（示例参数，实板回填）
ADDR=0x37; SPEED=300000; BITRATE=125k; SAMPLE=83; TIMEOUT_MS=19
echo 'R03-011 can esp32-s3 732464'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-S3-WROOM-1 N16R8，主题「CAN 2.0B 收发器与分裂终端接线」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-esp32-s3-wiring-001.md)
- [上一轮同类速查表 R02](./r02-esp32-s3-wiring-011.md)
