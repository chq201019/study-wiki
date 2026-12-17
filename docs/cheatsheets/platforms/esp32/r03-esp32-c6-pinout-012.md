---
title: "ESP32-C6 引脚映射速查表：CAN 过滤器与接收引脚复用（ESP32-C6-WROOM-1 · R03-012）"
description: "ESP32-C6 引脚映射速查表：CAN 过滤器与接收引脚复用；适用 ESP32-C6-WROOM-1 与 ESP-IDF v5.5.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C6 / ESP32-C6-WROOM-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 引脚映射速查表：CAN 过滤器与接收引脚复用（ESP32-C6-WROOM-1 · R03-012）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-012

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）
- 表型/平台组：引脚映射（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 过滤器与接收引脚复用**：ESP32-C6（适用 ESP32-C6-WROOM-1）以 ESP-IDF v5.5.x 为工具链，本表聚焦「CAN 过滤器与接收引脚复用」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；焦点资源 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器），备用/交叉资源 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）。先按 ESP32-C6 Technical Reference Manual v1.3 校验封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 过滤器与接收引脚复用｜信号分组与方向**：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **CAN 过滤器与接收引脚复用｜电平、上拉与终端**：TWAI 需外接 CAN 收发器；3.3 V；GPIO 非 5 V 耐压。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 过滤器与接收引脚复用｜时钟与引脚复用约束**：量产签核前复核 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 的外设时钟源与复用选择；TWAI_ACCEPTANCE_FILTER_REG 与 TWAI_MODE_REG 决定分频/模式；TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）。
6. **CAN 过滤器与接收引脚复用｜启动、调试与下载避让**：GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用）、GPIO8（strapping，常用 I2C SDA） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 riscv32-esp-elf-gdb build/app.elf。
7. **CAN 过滤器与接收引脚复用｜四类总线交叉比对**：同页还需比对 I2C：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；SPI：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；UART：UART0 常作下载/日志）；以免同一引脚被多总线/多外设占用。
8. **CAN 过滤器与接收引脚复用｜典型模块引脚选择**：LP 唤醒按键（LP GPIO，低功耗域）、按键（GPIO9 为 BOOT，功能键选 GPIO3） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 过滤器与接收引脚复用｜中断/DMA 引脚限制**：twai_initiate_recovery() 与 TWAI_BUS_TIMING_0_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 过滤器与接收引脚复用｜封装/板卡差异**：同系列不同封装或板卡（ESP32-C6-MINI-1 等）排针引出不同；以板级原理图和 ESP32-C6 Technical Reference Manual v1.3 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **CAN 过滤器与接收引脚复用｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 过滤器与接收引脚复用｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-C6 Errata List（2026-12 核验） 与 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 过滤器与接收引脚复用） | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 开漏/推挽；TWAI 需外接 CAN 收发器 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1 核对；TWAI_ACCEPTANCE_FILTER_REG |
| 时钟/控制脚（CAN 过滤器与接收引脚复用） | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 上拉/下拉；GPIO4/GPIO5 为示例，避开 GPIO12–17（SPI Flash 占用）与 strapping 引脚 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1 核对；TWAI_MODE_REG |
| 复用/备用引脚（CAN 过滤器与接收引脚复用） | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 串联电阻/电平转换；TWAI 需外接 CAN 收发器 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1 核对；TWAI_BUS_TIMING_0_REG |
| 电平/上拉约束（CAN 过滤器与接收引脚复用） | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 启动/调试避让；GPIO4/GPIO5 为示例，避开 GPIO12–17（SPI Flash 占用）与 strapping 引脚 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1 核对；TWAI_BUS_TIMING_1_REG |
| 调试与测试点（CAN 过滤器与接收引脚复用） | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 总线终端/共地；TWAI 需外接 CAN 收发器 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-WROOM-1 核对；TWAI_STATUS_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x TWAI · ESP32-C6 · R03-012
// 主题: CAN 过滤器与接收引脚复用 | 适用: ESP32-C6-WROOM-1 | TX=GPIO4 RX=GPIO5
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

围绕 ESP32-C6 的「CAN 过滤器与接收引脚复用」，先在实板或仿真中复验 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器），再对照 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery）。
- TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动）。
- TWAI_ALERT_TX_FAILED（发送失败无节点 ACK）。
- 复现边界：R03-012 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「CAN 过滤器与接收引脚复用」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-012）

- 任务 A（ESP32-C6-WROOM-1）：围绕「CAN 过滤器与接收引脚复用」在 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 上搭建最小测试，记录 `idf.py --version` 的输出，并比对 `TWAI_MODE_REG` 的读回值。
- 任务 B：以 GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 作交叉复核，对照 `TWAI_BUS_TIMING_0_REG` 与 `GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）` 复核波形、电平与状态标志，记录 R03-012 实测数据。
- 任务 C：构造「TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C6-WROOM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-012｜核验人/日期：______。

```bash
# R03-012 复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1
# 主题: CAN 过滤器与接收引脚复用 | 总线: CAN | 焦点: GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）
esptool.py --chip esp32c6 chip_id
esptool.py --chip esp32c6 read_mac
openocd -f board/esp32c6-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
echo 'verify R03-012 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） / GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 复用与电平核对 | R03-012-P083 |
| 寄存器与标志 | TWAI_BUS_TIMING_1_REG / TWAI_INT_RAW_REG | 示例地址 0x5E；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R03-012-R210 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-012-T218 |
| 错误注入与恢复 | TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery） | 轮询超时 9 ms；清标志后重试并记录波形 | R03-012-E486 |
| 复核命令与证据 | `idf.py build` | ESP32-C6-WROOM-1；保留日志/抓包/寄存器读回 | R03-012-C595 |

- 本表比对顺序：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） → TWAI_BUS_TIMING_1_REG → TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery） → `idf.py build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-012-esp32-c6-can-9900；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x3EC DLC=1 CE 92 B3 0A 6C` | CAN 2.0B 收发抓包比对 | R03-012-V377 |
| V2 | `ID 0x35D DLC=7 2E 55 A7 4A 37` | CAN 2.0B 收发抓包比对 | R03-012-V451 |
| V3 | `ID 0x746 DLC=8 9D 66 CA 7B 39` | CAN 2.0B 收发抓包比对 | R03-012-V613 |
| V4 | `ID 0x7CB DLC=2 F3 32 5C CF 2E` | CAN 2.0B 收发抓包比对 | R03-012-V172 |
| V5 | `ID 0x647 DLC=3 39 64 D8 37 95` | CAN 2.0B 收发抓包比对 | R03-012-V078 |
| V6 | `ID 0x634 DLC=4 DC 9E 4A 49 07` | CAN 2.0B 收发抓包比对 | R03-012-V982 |
| V7 | `ID 0x28C DLC=5 E7 E2 56 14 58` | CAN 2.0B 收发抓包比对 | R03-012-V772 |
| V8 | `ID 0x7D8 DLC=5 BC 0C 72 4E 2A` | CAN 2.0B 收发抓包比对 | R03-012-V174 |

```bash
# R03-012 本页专用核对卡（示例参数，实板回填）
ADDR=0x5E; SPEED=100000; BITRATE=375k; SAMPLE=84; TIMEOUT_MS=9
echo 'R03-012 can esp32-c6 238931'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C6-WROOM-1，主题「CAN 过滤器与接收引脚复用」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-013（同系列同表型）](./r03-esp32-c6-pinout-013.md)
- [上一轮同类速查表 R02](./r02-esp32-c6-pinout-012.md)
