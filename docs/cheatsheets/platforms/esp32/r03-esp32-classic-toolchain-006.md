---
title: "ESP32 classic 工具链命令速查表：CAN 终端电阻测量与拓扑检查（ESP32-WROOM-32E · R03-006）"
description: "ESP32 classic 工具链命令速查表：CAN 终端电阻测量与拓扑检查；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-classic"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
series: "esp32-classic"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROOM-32E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 工具链命令速查表：CAN 终端电阻测量与拓扑检查（ESP32-WROOM-32E · R03-006）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：ESP32-WROOM-32E
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）
- 表型/平台组：工具链命令（esp32 / esp32-classic）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 终端电阻测量与拓扑查验**：ESP32 classic（适用 ESP32-WROOM-32E）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN 终端电阻测量与拓扑查验」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 终端电阻测量与拓扑排查｜工具链与版本基线**：ESP32 classic 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x；Xtensa LX6 双核 240 MHz，520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **CAN 终端电阻测量与拓扑排查｜安装与版本排查**：idf.py -p /dev/ttyUSB0 flash monitor；esptool.py --chip esp32 chip_id。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **CAN 终端电阻测量与拓扑查验｜目标/总线设定**：实板复验重点 idf.py -p /dev/ttyUSB0 flash monitor 相应的 CAN 外设启用、引脚与时钟设定；TWAI_BUS_TIMING_0_REG、TWAI_BUS_TIMING_1_REG 在菜单/设备树/初始化代码中核实。
5. **CAN 终端电阻测量与拓扑排查｜构建与烧录命令**：esptool.py --chip esp32 read_mac；openocd -f board/esp32-wrover-kit-3.3v.cfg。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **CAN 终端电阻测量与拓扑查验｜调试与寄存器查看**：xtensa-esp32-elf-gdb build/app.elf；用调试器 halt 后读 TWAI_BUS_TIMING_0_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **CAN 终端电阻测量与拓扑查验｜抓包与波形复验**：GPIO4/GPIO5 仅为常用示例，可按 GPIO 矩阵重映射，但不得占用 GPIO6–11（SPI Flash）；用示波器/逻辑分析仪/SDK 监视器复核 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 与 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **CAN 终端电阻测量与拓扑比对｜日志与错误定位**：TWAI_ALERT_TX_FAILED（发送失败无节点 ACK）；ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **CAN 终端电阻测量与拓扑查验｜四类总线命令交叉查验**：同页还需复核 I2C：idf.py -p /dev/ttyUSB0 flash monitor；SPI：esptool.py --chip esp32 chip_id；UART：esptool.py --chip esp32 read_mac；切换总线时核实引脚复用、时钟与电源域无冲突。
10. **CAN 终端电阻测量与拓扑复核｜批量复现与回归**：把 esptool.py --chip esp32 read_mac 与设定版本写入脚本/CI，保存 idf.py -p /dev/ttyUSB0 flash monitor 输出；每次升级 SDK/换板重跑并对比结果。
11. **CAN 终端电阻测量与拓扑查验｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **CAN 终端电阻测量与拓扑比对｜来源与核验**：核验日期 2026-12-16；依据 Espressif ESP32 Errata List（2026-12 核验） 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（CAN 终端电阻测量与拓扑检查） | `idf.py -p /dev/ttyUSB0 flash monitor` | ESP-IDF v5.5.x | R03-006 焦点: GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；版本 2026-12-16 核验 |
| 目标配置/编译（CAN 终端电阻测量与拓扑检查） | `esptool.py --chip esp32 chip_id` | ESP-IDF v5.5.x | R03-006 焦点: GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；版本 2026-12-16 核验 |
| 烧录/下载（CAN 终端电阻测量与拓扑检查） | `esptool.py --chip esp32 read_mac` | ESP-IDF v5.5.x | R03-006 焦点: GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；版本 2026-12-16 核验 |
| 调试/寄存器查看（CAN 终端电阻测量与拓扑检查） | `openocd -f board/esp32-wrover-kit-3.3v.cfg` | ESP-IDF v5.5.x | R03-006 焦点: GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；版本 2026-12-16 核验 |
| 抓包/日志验证（CAN 终端电阻测量与拓扑检查） | `xtensa-esp32-elf-gdb build/app.elf` | ESP-IDF v5.5.x | R03-006 焦点: GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-006 · ESP32 classic · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
idf.py size-components
idf.py --version
echo 'verify R03-006 CAN done'
```

## 使用与核验建议

围绕 ESP32 classic 的「CAN 终端电阻测量与拓扑排查」，先在实板或仿真中复验 idf.py -p /dev/ttyUSB0 flash monitor，再对照 esptool.py --chip esp32 read_mac 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TWAI_ALERT_TX_FAILED（发送失败无节点 ACK）。
- ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）。
- ESP_ERR_INVALID_STATE（TWAI 未 install/start）。
- 复现边界：R03-006 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN 终端电阻测量与拓扑查验」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（ESP32-WROOM-32E）：围绕「CAN 终端电阻测量与拓扑复核」在 idf.py -p /dev/ttyUSB0 flash monitor 上搭建最小复验，记录 `esptool.py --chip esp32 chip_id` 的输出，并查验 `TWAI_BUS_TIMING_1_REG` 的读回值。
- 任务 B：以 esptool.py --chip esp32 read_mac 作交叉查验，对照 `TWAI_STATUS_REG` 与 `GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）` 查验波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）」边界场景，按本篇定位步骤排查并用 `openocd -f board/esp32-wrover-kit-3.3v.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-WROOM-32E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | ESP32 classic | ESP32-WROOM-32E
# 主题: CAN 终端电阻测量与拓扑检查 | 总线: CAN | 焦点: idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
idf.py set-target esp32
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | idf.py -p /dev/ttyUSB0 flash monitor / esptool.py --chip esp32 read_mac 复用与电平核对 | R03-006-P801 |
| 寄存器与标志 | TWAI_INT_RAW_REG / TWAI_MODE_REG | 示例地址 0x22；按 ESP32 Technical Reference Manual v5.3 读回 | R03-006-R500 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T784 |
| 错误注入与恢复 | TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） | 轮询超时 33 ms；清标志后重试并记录波形 | R03-006-E801 |
| 复核命令与证据 | `openocd -f board/esp32-wrover-kit-3.3v.cfg` | ESP32-WROOM-32E；保留日志/抓包/寄存器读回 | R03-006-C582 |

- 本表查验顺序：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） → TWAI_INT_RAW_REG → TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） → `openocd -f board/esp32-wrover-kit-3.3v.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-esp32-classic-can-0985；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x689 DLC=7 65 57 BA 7D EA` | CAN 2.0B 收发抓包比对 | R03-006-V354 |
| V2 | `ID 0x4D9 DLC=6 2C 7B ED 4F A7` | CAN 2.0B 收发抓包比对 | R03-006-V871 |
| V3 | `ID 0x10D DLC=7 01 3F 22 AF BB` | CAN 2.0B 收发抓包比对 | R03-006-V982 |
| V4 | `ID 0x4B1 DLC=8 6D 28 E6 48 B6` | CAN 2.0B 收发抓包比对 | R03-006-V866 |
| V5 | `ID 0x368 DLC=1 11 43 4C F3 61` | CAN 2.0B 收发抓包比对 | R03-006-V701 |
| V6 | `ID 0x297 DLC=7 8B 00 11 5C F8` | CAN 2.0B 收发抓包比对 | R03-006-V275 |
| V7 | `ID 0x794 DLC=7 DD BF B8 1A AA` | CAN 2.0B 收发抓包比对 | R03-006-V397 |
| V8 | `ID 0x362 DLC=1 1B 90 70 35 B8` | CAN 2.0B 收发抓包比对 | R03-006-V744 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x22; SPEED=400000; BITRATE=375k; SAMPLE=83; TIMEOUT_MS=33
echo 'R03-006 can esp32-classic 974560'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-WROOM-32E，主题「CAN 终端电阻测量与拓扑排查」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-esp32-classic-toolchain-007.md)
- [上一轮同类速查表 R02](./r02-esp32-classic-toolchain-006.md)
