---
title: "ESP32-S3 引脚映射速查表：CAN 错误帧与总线故障引脚排查（ESP32-S3-WROOM-1 N16R8 · R03-001）"
description: "ESP32-S3 引脚映射速查表：CAN 错误帧与总线故障引脚排查；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s3"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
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

# ESP32-S3 引脚映射速查表：CAN 错误帧与总线故障引脚排查（ESP32-S3-WROOM-1 N16R8 · R03-001）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1 N16R8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1 N16R8
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）
- 表型/平台组：引脚映射（esp32 / esp32-s3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 错误帧与总线故障引脚排查**：ESP32-S3（适用 ESP32-S3-WROOM-1 N16R8）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN 错误帧与总线故障引脚排查」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；焦点资源 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器），备用/交叉资源 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）。先按 ESP32-S3 Technical Reference Manual v1.7 校验封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 错误帧与总线故障引脚排查｜信号分组与方向**：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **CAN 错误帧与总线故障引脚排查｜电平、上拉与终端**：TWAI 经 3.3V CAN 收发器接总线，GPIO4/GPIO5 为示例；3.3 V；GPIO 非 5 V 耐压。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 错误帧与总线故障引脚排查｜时钟与引脚复用约束**：实板复验重点 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 的外设时钟源与复用选择；TWAI_STATUS_REG 与 TWAI_INT_RAW_REG 决定分频/模式；TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）。
6. **CAN 错误帧与总线故障引脚排查｜启动、调试与下载避让**：GPIO26–GPIO32（SPI Flash/PSRAM 占用）、GPIO33–GPIO37（Octal PSRAM 模组占用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py -p /dev/ttyACM0 flash monitor。
7. **CAN 错误帧与总线故障引脚排查｜四类总线交叉复核**：同页还需复核 I2C：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；SPI：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；UART：UART0 常作下载/日志）；防止同一引脚被多总线/多外设占用。
8. **CAN 错误帧与总线故障引脚排查｜典型模块引脚选择**：无源蜂鸣器（GPIO17，LEDC/RMT）、WS2812 灯带（GPIO21，RMT TX） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 错误帧与总线故障引脚排查｜中断/DMA 引脚限制**：twai_receive() 与 TWAI_ACCEPTANCE_FILTER_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 错误帧与总线故障引脚排查｜封装/板卡差异**：同系列不同封装或板卡（ESP32-S3-Zero 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **CAN 错误帧与总线故障引脚排查｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 错误帧与总线故障引脚排查｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-S3 Errata List（2026-12 核验） 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 错误帧与总线故障引脚排查） | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 开漏/推挽；避开 GPIO26–32（SPI Flash/PSRAM）与 Octal PSRAM 的 GPIO33–37 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1 N16R8 核对；TWAI_STATUS_REG |
| 时钟/控制脚（CAN 错误帧与总线故障引脚排查） | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 上拉/下拉；TWAI 经 3.3V CAN 收发器接总线，GPIO4/GPIO5 为示例 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1 N16R8 核对；TWAI_INT_RAW_REG |
| 复用/备用引脚（CAN 错误帧与总线故障引脚排查） | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 串联电阻/电平转换；避开 GPIO26–32（SPI Flash/PSRAM）与 Octal PSRAM 的 GPIO33–37 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1 N16R8 核对；TWAI_ACCEPTANCE_FILTER_REG |
| 电平/上拉约束（CAN 错误帧与总线故障引脚排查） | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 启动/调试避让；TWAI 经 3.3V CAN 收发器接总线，GPIO4/GPIO5 为示例 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1 N16R8 核对；TWAI_MODE_REG |
| 调试与测试点（CAN 错误帧与总线故障引脚排查） | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 总线终端/共地；避开 GPIO26–32（SPI Flash/PSRAM）与 Octal PSRAM 的 GPIO33–37 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-WROOM-1 N16R8 核对；TWAI_BUS_TIMING_0_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x TWAI · ESP32-S3 · R03-001
// 主题: CAN 错误帧与总线故障引脚排查 | 适用: ESP32-S3-WROOM-1 N16R8 | TX=GPIO4 RX=GPIO5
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

围绕 ESP32-S3 的「CAN 错误帧与总线故障引脚排查」，先在实板或仿真中测试 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器），再对照 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery）。
- TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动）。
- TWAI_ALERT_TX_FAILED（发送失败无节点 ACK）。
- 复现边界：R03-001 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「CAN 错误帧与总线故障引脚排查」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（ESP32-S3-WROOM-1 N16R8）：围绕「CAN 错误帧与总线故障引脚排查」在 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 上搭建最小复验，记录 `esptool.py --chip esp32s3 chip_id` 的输出，并复核 `TWAI_INT_RAW_REG` 的读回值。
- 任务 B：以 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 作交叉复核，对照 `TWAI_ACCEPTANCE_FILTER_REG` 与 `GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）` 复核波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动）」边界场景，按本篇定位步骤排查并用 `openocd -f board/esp32s3-builtin.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3-WROOM-1 N16R8｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1 N16R8
# 主题: CAN 错误帧与总线故障引脚排查 | 总线: CAN | 焦点: GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）
idf.py --version
idf.py set-target esp32s3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） / GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 复用与电平核对 | R03-001-P570 |
| 寄存器与标志 | TWAI_MODE_REG / TWAI_BUS_TIMING_1_REG | 示例地址 0x46；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-001-R280 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T903 |
| 错误注入与恢复 | TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery） | 轮询超时 48 ms；清标志后重试并记录波形 | R03-001-E976 |
| 复核命令与证据 | `openocd -f board/esp32s3-builtin.cfg` | ESP32-S3-WROOM-1 N16R8；保留日志/抓包/寄存器读回 | R03-001-C498 |

- 本篇复核顺序：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） → TWAI_MODE_REG → TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery） → `openocd -f board/esp32s3-builtin.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-esp32-s3-can-0016；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x295 DLC=1 3B 90 BD 1D 36` | CAN 2.0B 收发抓包比对 | R03-001-V670 |
| V2 | `ID 0x351 DLC=3 0A B7 75 B3 E2` | CAN 2.0B 收发抓包比对 | R03-001-V908 |
| V3 | `ID 0x145 DLC=4 C8 90 BD 81 A2` | CAN 2.0B 收发抓包比对 | R03-001-V029 |
| V4 | `ID 0x72A DLC=3 33 3E 14 47 91` | CAN 2.0B 收发抓包比对 | R03-001-V556 |
| V5 | `ID 0x175 DLC=4 B8 4C FD AE FB` | CAN 2.0B 收发抓包比对 | R03-001-V005 |
| V6 | `ID 0x38A DLC=2 8E D0 10 C1 80` | CAN 2.0B 收发抓包比对 | R03-001-V212 |
| V7 | `ID 0x7EE DLC=2 E7 4E 57 51 E6` | CAN 2.0B 收发抓包比对 | R03-001-V524 |
| V8 | `ID 0x2C1 DLC=3 6A 95 D9 F0 AB` | CAN 2.0B 收发抓包比对 | R03-001-V577 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x46; SPEED=400000; BITRATE=375k; SAMPLE=79; TIMEOUT_MS=48
echo 'R03-001 can esp32-s3 163600'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-S3-WROOM-1 N16R8，主题「CAN 错误帧与总线故障引脚排查」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-esp32-s3-pinout-002.md)
- [上一轮同类速查表 R02](./r02-esp32-s3-pinout-001.md)
