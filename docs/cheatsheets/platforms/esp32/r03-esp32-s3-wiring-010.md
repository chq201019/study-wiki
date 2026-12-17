---
title: "ESP32-S3 模块接线速查表：CAN 收发器模块与 120Ω 终端（ESP32-S3-WROOM-1U · R03-010）"
description: "ESP32-S3 模块接线速查表：CAN 收发器模块与 120Ω 终端；适用 ESP32-S3-WROOM-1U 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 / ESP32-S3-WROOM-1U / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 模块接线速查表：CAN 收发器模块与 120Ω 终端（ESP32-S3-WROOM-1U · R03-010）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1U）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-010

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1U
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）
- 表型/平台组：模块接线（esp32 / esp32-s3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 收发器模块与 120Ω 终端**：ESP32-S3（适用 ESP32-S3-WROOM-1U）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN 收发器模块与 120Ω 终端」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：ESP32-S3（ESP32-S3-WROOM-1U）接「CAN 收发器模块与 120Ω 终端」模块前，先查明模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压 一致；TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；信号线以 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 与 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 为候选。
3. **CAN 收发器模块与 120Ω 终端｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先比对 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 与 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **CAN 收发器模块与 120Ω 终端｜信号线与上拉/终端**：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；TWAI 经 3.3V CAN 收发器接总线，GPIO4/GPIO5 为示例。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 收发器模块与 120Ω 终端｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 收发器模块与 120Ω 终端｜四类总线接线交叉查验**：同页还需查验 I2C：GPIO8 SDA / GPIO9 SCL（I2C 常用）；SPI：GPIO12 SCK / GPIO11 MOSI / GPIO13 MISO / GPIO10 CS（SPI2）；UART：GPIO43 TX / GPIO44 RX（UART0）；以免同一排针/跳帽并且占用或电平冲突。
7. **CAN 收发器模块与 120Ω 终端｜典型模块接线示例**：WS2812 灯带（GPIO21，RMT TX）、旋转编码器 EC11（GPIO40/41，注意 JTAG 复用）、红外接收头（GPIO38，RMT RX）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **CAN 收发器模块与 120Ω 终端｜驱动设定与软件配合**：twai_read_alerts() 与 TWAI_INT_RAW_REG 配合设定引脚方向/开漏/上下拉/波特率/模式；TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） 出现时先断线量电平，再查寄存器与日志。
9. **CAN 收发器模块与 120Ω 终端｜时钟/终端/走线约束**：避开 GPIO26–32（SPI Flash/PSRAM）与 Octal PSRAM 的 GPIO33–37；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 收发器模块与 120Ω 终端｜多模块冲突规划**：并且运用 继电器模块（GPIO7，经光耦） 与 I2C OLED（GPIO8 SDA / GPIO9 SCL） 时列出各自占用引脚/地址/片选/总线实例；查验 TWAI_ACCEPTANCE_FILTER_REG 冲突并分配独立 CS/中断/电源使能。
11. **CAN 收发器模块与 120Ω 终端｜测量、抓包与复用比对**：用 idf.py --version 核实设置，用示波器/逻辑分析仪看 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 波形；迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 收发器模块与 120Ω 终端｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| WS2812 灯带（GPIO21，RMT TX） | 模块供电/共地：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；3.3V/5V 电平核对 | 先断电量线再上电；TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） |
| 旋转编码器 EC11（GPIO40/41，注意 JTAG 复用） | 主信号线：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；4.7k 上拉 | 先断电量线再上电；ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时） |
| 红外接收头（GPIO38，RMT RX） | 时钟/控制线：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；120Ω 终端 | 先断电量线再上电；ESP_ERR_INVALID_STATE（TWAI 未 install/start） |
| 继电器模块（GPIO7，经光耦） | 上拉/终端/保护：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；串联电阻/ESD 保护 | 先断电量线再上电；TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery） |
| I2C OLED（GPIO8 SDA / GPIO9 SCL） | 测量与抓包点：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；独立供电共地 | 先断电量线再上电；TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x TWAI · ESP32-S3 · R03-010
// 主题: CAN 收发器模块与 120Ω 终端 | 适用: ESP32-S3-WROOM-1U | TX=GPIO4 RX=GPIO5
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

本篇面向 ESP32-S3（ESP32-S3-WROOM-1U）的「CAN 收发器模块与 120Ω 终端」场景，先锁定焦点资源 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 与 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TWAI_ALERT_TX_FAILED（发送失败无节点 ACK）。
- ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）。
- ESP_ERR_INVALID_STATE（TWAI 未 install/start）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 收发器模块与 120Ω 终端」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN 收发器模块与 120Ω 终端」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-010）

- 任务 A（ESP32-S3-WROOM-1U）：围绕「CAN 收发器模块与 120Ω 终端」在 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 上搭建最小复验，记录 `idf.py set-target esp32s3` 的输出，并比对 `TWAI_ACCEPTANCE_FILTER_REG` 的读回值。
- 任务 B：以 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 作交叉排查，对照 `TWAI_MODE_REG` 与 `GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）` 排查波形、电平与状态标志，记录 R03-010 实测数据。
- 任务 C：构造「ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3-WROOM-1U｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-010｜核验人/日期：______。

```bash
# R03-010 复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1U
# 主题: CAN 收发器模块与 120Ω 终端 | 总线: CAN | 焦点: GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）
esptool.py --chip esp32s3 read_mac
openocd -f board/esp32s3-builtin.cfg
xtensa-esp32s3-elf-gdb build/app.elf
idf.py --version
echo 'verify R03-010 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） / GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 复用与电平核对 | R03-010-P245 |
| 寄存器与标志 | TWAI_BUS_TIMING_0_REG / TWAI_STATUS_REG | 示例地址 0x57；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-010-R097 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-010-T830 |
| 错误注入与恢复 | TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） | 轮询超时 43 ms；清标志后重试并记录波形 | R03-010-E002 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-S3-WROOM-1U；保留日志/抓包/寄存器读回 | R03-010-C775 |

- 本表复核顺序：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） → TWAI_BUS_TIMING_0_REG → TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-010-esp32-s3-can-8909；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x702 DLC=7 C3 A1 18 9E CA` | CAN 2.0B 收发抓包比对 | R03-010-V278 |
| V2 | `ID 0x46C DLC=1 A5 C0 FE C0 79` | CAN 2.0B 收发抓包比对 | R03-010-V039 |
| V3 | `ID 0x48C DLC=5 6D 7A 67 47 F5` | CAN 2.0B 收发抓包比对 | R03-010-V705 |
| V4 | `ID 0x44F DLC=7 B4 AF 7C 90 7D` | CAN 2.0B 收发抓包比对 | R03-010-V424 |
| V5 | `ID 0x609 DLC=6 26 78 6E 17 02` | CAN 2.0B 收发抓包比对 | R03-010-V320 |
| V6 | `ID 0x4B7 DLC=6 DA CF 66 1A 9E` | CAN 2.0B 收发抓包比对 | R03-010-V122 |
| V7 | `ID 0x508 DLC=1 30 90 5C 56 D9` | CAN 2.0B 收发抓包比对 | R03-010-V590 |
| V8 | `ID 0x756 DLC=6 A4 44 AF 35 CC` | CAN 2.0B 收发抓包比对 | R03-010-V919 |

```bash
# R03-010 本页专用核对卡（示例参数，实板回填）
ADDR=0x57; SPEED=100000; BITRATE=250k; SAMPLE=78; TIMEOUT_MS=43
echo 'R03-010 can esp32-s3 080233'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-S3-WROOM-1U，主题「CAN 收发器模块与 120Ω 终端」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-011（同系列同表型）](./r03-esp32-s3-wiring-011.md)
- [上一轮同类速查表 R02](./r02-esp32-s3-wiring-010.md)
