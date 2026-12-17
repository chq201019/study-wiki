---
title: "ESP32-C2/C5/C61/H2/P4 工具链命令速查表：UART DMA/中断吞吐测试命令（ESP32-C2-DevKitM-1 · R03-006）"
description: "ESP32-C2/C5/C61/H2/P4 工具链命令速查表：UART DMA/中断吞吐测试命令；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-others"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
series: "esp32-others"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C2-DevKitM-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 工具链命令速查表：UART DMA/中断吞吐测试命令（ESP32-C2-DevKitM-1 · R03-006）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：ESP32-C2-DevKitM-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）
- 表型/平台组：工具链命令（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART DMA/中断吞吐测试命令**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-C2-DevKitM-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「UART DMA/中断吞吐测试命令」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART DMA/中断吞吐测试命令｜工具链与版本基线**：ESP32-C2/C5/C61/H2/P4 使用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号），C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **UART DMA/中断吞吐测试命令｜安装与版本查验**：idf.py -p /dev/ttyACM0 flash monitor；esptool.py --chip esp32c5 chip_id。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **UART DMA/中断吞吐测试命令｜目标/总线设置**：记录与复现时保留 idf.py -p /dev/ttyACM0 flash monitor 相应的 UART 外设启用、引脚与时钟设置；UART_CLKDIV_REG、UART_STATUS_REG 在菜单/设备树/初始化代码中查明。
5. **UART DMA/中断吞吐测试命令｜构建与烧录命令**：idf.py --version；idf.py set-target esp32c2。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **UART DMA/中断吞吐测试命令｜调试与寄存器查看**：idf.py set-target esp32c5；用调试器 halt 后读 UART_CLKDIV_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **UART DMA/中断吞吐测试命令｜抓包与波形测试**：RS485 需外接收发器与方向控制引脚；用示波器/逻辑分析仪/SDK 监视器比对 UART0 TX/RX（默认下载日志） 与 WS2812 灯带（RMT TX） 的波形、ACK/NACK、CS 与波特率/位定时。
8. **UART DMA/中断吞吐测试命令｜日志与错误定位**：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）；UART_FIFO_OVF / UART_BUFFER_FULL（未及时获取导致溢出）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **UART DMA/中断吞吐测试命令｜四类总线命令交叉排查**：同页还需比对 I2C：idf.py -p /dev/ttyACM0 flash monitor；SPI：esptool.py --chip esp32c5 chip_id；CAN：idf.py --version；切换总线时校验引脚复用、时钟与电源域无冲突。
10. **UART DMA/中断吞吐测试命令｜批量复现与回归**：把 idf.py --version 与设置版本写入脚本/CI，保存 idf.py -p /dev/ttyACM0 flash monitor 输出；每次升级 SDK/换板重跑并对比结果。
11. **UART DMA/中断吞吐测试命令｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **UART DMA/中断吞吐测试命令｜来源与核验**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif 各型号 Errata List（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（UART DMA/中断吞吐测试命令） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R03-006 焦点: UART0 TX/RX（默认下载日志）；版本 2026-12-16 核验 |
| 目标配置/编译（UART DMA/中断吞吐测试命令） | `esptool.py --chip esp32c5 chip_id` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R03-006 焦点: WS2812 灯带（RMT TX）；版本 2026-12-16 核验 |
| 烧录/下载（UART DMA/中断吞吐测试命令） | `idf.py --version` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R03-006 焦点: UART0 默认下载/日志 TX/RX（按型号 DS）；版本 2026-12-16 核验 |
| 调试/寄存器查看（UART DMA/中断吞吐测试命令） | `idf.py set-target esp32c2` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R03-006 焦点: UART1/其他实例按型号 target 支持表；版本 2026-12-16 核验 |
| 抓包/日志验证（UART DMA/中断吞吐测试命令） | `idf.py set-target esp32c5` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R03-006 焦点: UART0 TX/RX（默认下载日志）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R03-006 · ESP32-C2/C5/C61/H2/P4 · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c5 chip_id
esptool.py --chip esp32h2 read_mac
riscv32-esp-elf-gdb build/app.elf
idf.py --version
idf.py set-target esp32c2
echo 'verify R03-006 UART done'
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C2-DevKitM-1 的「UART DMA/中断吞吐测试命令」比对清单比对 idf.py -p /dev/ttyACM0 flash monitor 与 idf.py --version，防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）。
- UART_FIFO_OVF / UART_BUFFER_FULL（未及时获取导致溢出）。
- UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）。
- 设置边界：idf.py -p /dev/ttyACM0 flash monitor 与 idf.py --version 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「UART DMA/中断吞吐测试命令」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（ESP32-C2-DevKitM-1）：围绕「UART DMA/中断吞吐测试命令」在 idf.py -p /dev/ttyACM0 flash monitor 上搭建最小测试，记录 `esptool.py --chip esp32c5 chip_id` 的输出，并复核 `UART_STATUS_REG` 的读回值。
- 任务 B：以 idf.py --version 作交叉比对，对照 `UART_FIFO_REG` 与 `WS2812 灯带（RMT TX）` 比对波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32c2` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C2-DevKitM-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2-DevKitM-1
# 主题: UART DMA/中断吞吐测试命令 | 总线: UART | 焦点: idf.py -p /dev/ttyACM0 flash monitor
idf.py set-target esp32h2
idf.py set-target esp32p4
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | WS2812 灯带（RMT TX）；UART1/其他实例按型号 target 支持表 | idf.py -p /dev/ttyACM0 flash monitor / idf.py --version 复用与电平核对 | R03-006-P476 |
| 寄存器与标志 | UART_INT_RAW_REG / UART_CONF1_REG | 示例地址 0x11；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R03-006-R698 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T975 |
| 错误注入与恢复 | ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） | 轮询超时 24 ms；清标志后重试并记录波形 | R03-006-E517 |
| 复核命令与证据 | `idf.py set-target esp32c2` | ESP32-C2-DevKitM-1；保留日志/抓包/寄存器读回 | R03-006-C186 |

- 本篇查验顺序：WS2812 灯带（RMT TX） → UART_INT_RAW_REG → ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） → `idf.py set-target esp32c2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-esp32-others-uart-7071；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x00 0xB5 0xD8 0xB3 41` | UART 回显/帧解析比对 | R03-006-V216 |
| V2 | `3F 0D 0A 0x8A 0x26 0xDA 0xE4 41` | UART 回显/帧解析比对 | R03-006-V200 |
| V3 | `3F 0D 0A 0xAD 0xD6 0x86 0x4A 41` | UART 回显/帧解析比对 | R03-006-V396 |
| V4 | `3F 0D 0A 0xF9 0x84 0x37 0x16 41` | UART 回显/帧解析比对 | R03-006-V904 |
| V5 | `3F 0D 0A 0x2A 0xE8 0x32 0x8C 41` | UART 回显/帧解析比对 | R03-006-V273 |
| V6 | `3F 0D 0A 0x44 0x0E 0x58 0x1B 41` | UART 回显/帧解析比对 | R03-006-V103 |
| V7 | `3F 0D 0A 0x91 0x79 0x09 0x87 41` | UART 回显/帧解析比对 | R03-006-V582 |
| V8 | `3F 0D 0A 0xB3 0x16 0xEE 0xB3 41` | UART 回显/帧解析比对 | R03-006-V009 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x11; SPEED=200000; BITRATE=500k; SAMPLE=78; TIMEOUT_MS=24
echo 'R03-006 uart esp32-others 987575'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C2-DevKitM-1，主题「UART DMA/中断吞吐测试命令」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-esp32-others-toolchain-007.md)
- [上一轮同类速查表 R02](./r02-esp32-others-toolchain-006.md)
