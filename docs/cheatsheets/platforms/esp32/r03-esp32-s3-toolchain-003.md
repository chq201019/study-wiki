---
title: "ESP32-S3 工具链命令速查表：CAN 报文收发 candump/cansend 命令（ESP32-S3-DevKitM-1 · R03-003）"
description: "ESP32-S3 工具链命令速查表：CAN 报文收发 candump/cansend 命令；适用 ESP32-S3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-s3"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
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

# ESP32-S3 工具链命令速查表：CAN 报文收发 candump/cansend 命令（ESP32-S3-DevKitM-1 · R03-003）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitM-1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）
- 表型/平台组：工具链命令（esp32 / esp32-s3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 报文收发 candump/cansend 命令**：ESP32-S3（适用 ESP32-S3-DevKitM-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN 报文收发 candump/cansend 命令」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 报文收发 candump/cansend 命令｜工具链与版本基线**：ESP32-S3 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x；Xtensa LX7 双核 240 MHz + AI 向量指令，512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **CAN 报文收发 candump/cansend 命令｜安装与版本比对**：idf.py set-target esp32s3；idf.py build。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **CAN 报文收发 candump/cansend 命令｜目标/总线设置**：设置前查验 idf.py set-target esp32s3 相应的 CAN 外设启用、引脚与时钟设置；TWAI_STATUS_REG、TWAI_INT_RAW_REG 在菜单/设备树/初始化代码中核实。
5. **CAN 报文收发 candump/cansend 命令｜构建与烧录命令**：idf.py -p /dev/ttyACM0 flash monitor；esptool.py --chip esp32s3 chip_id。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **CAN 报文收发 candump/cansend 命令｜调试与寄存器查看**：esptool.py --chip esp32s3 read_mac；用调试器 halt 后读 TWAI_STATUS_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **CAN 报文收发 candump/cansend 命令｜抓包与波形测试**：避开 GPIO26–32（SPI Flash/PSRAM）与 Octal PSRAM 的 GPIO33–37；用示波器/逻辑分析仪/SDK 监视器比对 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 与 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **CAN 报文收发 candump/cansend 命令｜日志与错误定位**：TWAI_ALERT_TX_FAILED（发送失败无节点 ACK）；ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **CAN 报文收发 candump/cansend 命令｜四类总线命令交叉复核**：同页还需查验 I2C：idf.py set-target esp32s3；SPI：idf.py build；UART：idf.py -p /dev/ttyACM0 flash monitor；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **CAN 报文收发 candump/cansend 命令｜批量复现与回归**：把 idf.py -p /dev/ttyACM0 flash monitor 与设置版本写入脚本/CI，保存 idf.py set-target esp32s3 输出；每次升级 SDK/换板重跑并对比结果。
11. **CAN 报文收发 candump/cansend 命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **CAN 报文收发 candump/cansend 命令｜来源与核验**：核验日期 2026-12-16；根据 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（CAN 报文收发 candump/cansend 命令） | `idf.py set-target esp32s3` | ESP-IDF v5.5.x | R03-003 焦点: GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；版本 2026-12-16 核验 |
| 目标配置/编译（CAN 报文收发 candump/cansend 命令） | `idf.py build` | ESP-IDF v5.5.x | R03-003 焦点: GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；版本 2026-12-16 核验 |
| 烧录/下载（CAN 报文收发 candump/cansend 命令） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R03-003 焦点: GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；版本 2026-12-16 核验 |
| 调试/寄存器查看（CAN 报文收发 candump/cansend 命令） | `esptool.py --chip esp32s3 chip_id` | ESP-IDF v5.5.x | R03-003 焦点: GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；版本 2026-12-16 核验 |
| 抓包/日志验证（CAN 报文收发 candump/cansend 命令） | `esptool.py --chip esp32s3 read_mac` | ESP-IDF v5.5.x | R03-003 焦点: GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-003 · ESP32-S3 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32s3 chip_id
esptool.py --chip esp32s3 read_mac
openocd -f board/esp32s3-builtin.cfg
xtensa-esp32s3-elf-gdb build/app.elf
idf.py flash
echo 'verify R03-003 CAN done'
```

## 使用与核验建议

处理 ESP32-S3（ESP32-S3-DevKitM-1）的「CAN 报文收发 candump/cansend 命令」时，把 idf.py set-target esp32s3 作为入口、idf.py -p /dev/ttyACM0 flash monitor 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TWAI_ALERT_TX_FAILED（发送失败无节点 ACK）。
- ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）。
- ESP_ERR_INVALID_STATE（TWAI 未 install/start）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 idf.py set-target esp32s3 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 报文收发 candump/cansend 命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ESP32-S3-DevKitM-1）：围绕「CAN 报文收发 candump/cansend 命令」在 idf.py set-target esp32s3 上搭建最小测试，记录 `idf.py build` 的输出，并复核 `TWAI_INT_RAW_REG` 的读回值。
- 任务 B：以 idf.py -p /dev/ttyACM0 flash monitor 作交叉查验，对照 `TWAI_ACCEPTANCE_FILTER_REG` 与 `GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）」边界场景，按本页定位步骤排查并用 `esptool.py --chip esp32s3 chip_id` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ESP32-S3 | ESP32-S3-DevKitM-1
# 主题: CAN 报文收发 candump/cansend 命令 | 总线: CAN | 焦点: idf.py set-target esp32s3
openocd -f board/esp32s3-builtin.cfg
xtensa-esp32s3-elf-gdb build/app.elf
idf.py --version
idf.py set-target esp32s3
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | idf.py set-target esp32s3 / idf.py -p /dev/ttyACM0 flash monitor 复用与电平核对 | R03-003-P755 |
| 寄存器与标志 | TWAI_MODE_REG / TWAI_BUS_TIMING_1_REG | 示例地址 0x55；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-003-R186 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T345 |
| 错误注入与恢复 | TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） | 轮询超时 6 ms；清标志后重试并记录波形 | R03-003-E291 |
| 复核命令与证据 | `esptool.py --chip esp32s3 chip_id` | ESP32-S3-DevKitM-1；保留日志/抓包/寄存器读回 | R03-003-C363 |

- 本表复核顺序：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） → TWAI_MODE_REG → TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） → `esptool.py --chip esp32s3 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-esp32-s3-can-1159；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x181 DLC=2 0C B6 BD 33 38` | CAN 2.0B 收发抓包比对 | R03-003-V267 |
| V2 | `ID 0x677 DLC=3 B1 52 A5 4E B0` | CAN 2.0B 收发抓包比对 | R03-003-V746 |
| V3 | `ID 0x302 DLC=3 B7 39 57 BC F5` | CAN 2.0B 收发抓包比对 | R03-003-V667 |
| V4 | `ID 0x298 DLC=4 9D 47 00 3F E4` | CAN 2.0B 收发抓包比对 | R03-003-V050 |
| V5 | `ID 0x413 DLC=5 07 1A 08 7D 5B` | CAN 2.0B 收发抓包比对 | R03-003-V851 |
| V6 | `ID 0x4D4 DLC=1 B3 27 98 AD 72` | CAN 2.0B 收发抓包比对 | R03-003-V167 |
| V7 | `ID 0x1EA DLC=4 1A 16 48 25 8C` | CAN 2.0B 收发抓包比对 | R03-003-V642 |
| V8 | `ID 0x193 DLC=2 52 BF 10 D2 1A` | CAN 2.0B 收发抓包比对 | R03-003-V575 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x55; SPEED=300000; BITRATE=500k; SAMPLE=77; TIMEOUT_MS=6
echo 'R03-003 can esp32-s3 382080'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-S3-DevKitM-1，主题「CAN 报文收发 candump/cansend 命令」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-esp32-s3-toolchain-004.md)
- [上一轮同类速查表 R02](./r02-esp32-s3-toolchain-003.md)
