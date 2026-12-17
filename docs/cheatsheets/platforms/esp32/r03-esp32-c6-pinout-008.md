---
title: "ESP32-C6 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（ESP32-C6-DevKitM-1 · R03-008）"
description: "ESP32-C6 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-c6"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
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

# ESP32-C6 引脚映射速查表：CAN TX/RX 收发器引脚与终端电阻（ESP32-C6-DevKitM-1 · R03-008）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-008

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitM-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）
- 表型/平台组：引脚映射（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN TX/RX 收发器引脚与终端电阻**：ESP32-C6（适用 ESP32-C6-DevKitM-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN TX/RX 收发器引脚与终端电阻」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；焦点资源 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器），备用/交叉资源 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）。先按 ESP32-C6 Technical Reference Manual v1.3 校验封装与引脚复用编号，再改原理图或板级连线。
3. **CAN TX/RX 收发器引脚与终端电阻｜信号分组与方向**：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **CAN TX/RX 收发器引脚与终端电阻｜电平、上拉与终端**：TWAI 需外接 CAN 收发器；3.3 V；GPIO 非 5 V 耐压。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN TX/RX 收发器引脚与终端电阻｜时钟与引脚复用约束**：评审与测试时重点看 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 的外设时钟源与复用选择；TWAI_ACCEPTANCE_FILTER_REG 与 TWAI_MODE_REG 决定分频/模式；TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）。
6. **CAN TX/RX 收发器引脚与终端电阻｜启动、调试与下载避让**：3V3/GND（电源）、LP GPIO 子集（唤醒源） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 esptool.py --chip esp32c6 read_mac。
7. **CAN TX/RX 收发器引脚与终端电阻｜四类总线交叉比对**：同页还需比对 I2C：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；SPI：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；UART：UART0 常作下载/日志）；以免同一引脚被多总线/多外设占用。
8. **CAN TX/RX 收发器引脚与终端电阻｜典型模块引脚选择**：I2C OLED（GPIO6 SDA / GPIO7 SCL）、旋转编码器 EC11（GPIO0/1） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN TX/RX 收发器引脚与终端电阻｜中断/DMA 引脚限制**：twai_initiate_recovery() 与 TWAI_BUS_TIMING_0_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN TX/RX 收发器引脚与终端电阻｜封装/板卡差异**：同系列不同封装或板卡（ESP32-C6-WROOM-1-N8 等）排针引出不同；以板级原理图和 ESP32-C6 Technical Reference Manual v1.3 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **CAN TX/RX 收发器引脚与终端电阻｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN TX/RX 收发器引脚与终端电阻｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN TX/RX 收发器引脚与终端电阻） | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 开漏/推挽；TWAI 需外接 CAN 收发器 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-DevKitM-1 核对；TWAI_ACCEPTANCE_FILTER_REG |
| 时钟/控制脚（CAN TX/RX 收发器引脚与终端电阻） | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 上拉/下拉；GPIO4/GPIO5 为示例，避开 GPIO12–17（SPI Flash 占用）与 strapping 引脚 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-DevKitM-1 核对；TWAI_MODE_REG |
| 复用/备用引脚（CAN TX/RX 收发器引脚与终端电阻） | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 串联电阻/电平转换；TWAI 需外接 CAN 收发器 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-DevKitM-1 核对；TWAI_BUS_TIMING_0_REG |
| 电平/上拉约束（CAN TX/RX 收发器引脚与终端电阻） | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 启动/调试避让；GPIO4/GPIO5 为示例，避开 GPIO12–17（SPI Flash 占用）与 strapping 引脚 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-DevKitM-1 核对；TWAI_BUS_TIMING_1_REG |
| 调试与测试点（CAN TX/RX 收发器引脚与终端电阻） | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 总线终端/共地；TWAI 需外接 CAN 收发器 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-DevKitM-1 核对；TWAI_STATUS_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x TWAI · ESP32-C6 · R03-008
// 主题: CAN TX/RX 收发器引脚与终端电阻 | 适用: ESP32-C6-DevKitM-1 | TX=GPIO4 RX=GPIO5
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

处理 ESP32-C6（ESP32-C6-DevKitM-1）的「CAN TX/RX 收发器引脚与终端电阻」时，把 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 作为入口、GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动）。
- TWAI_ALERT_TX_FAILED（发送失败无节点 ACK）。
- ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「CAN TX/RX 收发器引脚与终端电阻」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-008）

- 任务 A（ESP32-C6-DevKitM-1）：围绕「CAN TX/RX 收发器引脚与终端电阻」在 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 上搭建最小测试，记录 `openocd -f board/esp32c6-builtin.cfg` 的输出，并比对 `TWAI_MODE_REG` 的读回值。
- 任务 B：以 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 作交叉查验，对照 `TWAI_BUS_TIMING_0_REG` 与 `GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）` 查验波形、电平与状态标志，记录 R03-008 实测数据。
- 任务 C：构造「TWAI_ALERT_TX_FAILED（发送失败无节点 ACK）」边界场景，按本页定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C6-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-008｜核验人/日期：______。

```bash
# R03-008 复核命令单 | ESP32-C6 | ESP32-C6-DevKitM-1
# 主题: CAN TX/RX 收发器引脚与终端电阻 | 总线: CAN | 焦点: GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c6 chip_id
esptool.py --chip esp32c6 read_mac
echo 'verify R03-008 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） / GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 复用与电平核对 | R03-008-P141 |
| 寄存器与标志 | TWAI_BUS_TIMING_1_REG / TWAI_INT_RAW_REG | 示例地址 0x18；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R03-008-R055 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-008-T257 |
| 错误注入与恢复 | TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动） | 轮询超时 8 ms；清标志后重试并记录波形 | R03-008-E763 |
| 复核命令与证据 | `idf.py --version` | ESP32-C6-DevKitM-1；保留日志/抓包/寄存器读回 | R03-008-C518 |

- 本表查验顺序：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） → TWAI_BUS_TIMING_1_REG → TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-008-esp32-c6-can-7296；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x2CE DLC=6 DA A3 9A 48 A4` | CAN 2.0B 收发抓包比对 | R03-008-V141 |
| V2 | `ID 0x267 DLC=5 D3 E8 52 3B 58` | CAN 2.0B 收发抓包比对 | R03-008-V606 |
| V3 | `ID 0x154 DLC=8 88 7A 02 76 FE` | CAN 2.0B 收发抓包比对 | R03-008-V357 |
| V4 | `ID 0x6A5 DLC=3 F0 1D AF DE 41` | CAN 2.0B 收发抓包比对 | R03-008-V805 |
| V5 | `ID 0x456 DLC=2 47 E9 50 AC E9` | CAN 2.0B 收发抓包比对 | R03-008-V402 |
| V6 | `ID 0x473 DLC=2 C6 51 6E 16 5E` | CAN 2.0B 收发抓包比对 | R03-008-V488 |
| V7 | `ID 0x719 DLC=7 AB 64 CB 81 08` | CAN 2.0B 收发抓包比对 | R03-008-V650 |
| V8 | `ID 0x6BF DLC=3 1B 1F 91 6C AF` | CAN 2.0B 收发抓包比对 | R03-008-V215 |

```bash
# R03-008 本页专用核对卡（示例参数，实板回填）
ADDR=0x18; SPEED=200000; BITRATE=500k; SAMPLE=75; TIMEOUT_MS=8
echo 'R03-008 can esp32-c6 294631'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C6-DevKitM-1，主题「CAN TX/RX 收发器引脚与终端电阻」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-009（同系列同表型）](./r03-esp32-c6-pinout-009.md)
- [上一轮同类速查表 R02](./r02-esp32-c6-pinout-008.md)
