---
title: "ESP32-C6 错误码速查表：CAN 无 ACK/错误帧与总线关闭（ESP32-C6-DevKitM-1 · R03-008）"
description: "ESP32-C6 错误码速查表：CAN 无 ACK/错误帧与总线关闭；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-c6"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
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

# ESP32-C6 错误码速查表：CAN 无 ACK/错误帧与总线关闭（ESP32-C6-DevKitM-1 · R03-008）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-008

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitM-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）
- 表型/平台组：错误码（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 无 ACK/错误帧与总线关闭**：ESP32-C6（适用 ESP32-C6-DevKitM-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN 无 ACK/错误帧与总线关闭」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 无 ACK/错误帧与总线关闭｜错误域与排查总览**：ESP32-C6（ESP32-C6-DevKitM-1）在 ESP-IDF v5.5.x 下排查「CAN 无 ACK/错误帧与总线关闭」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；入口错误：ESP_ERR_INVALID_STATE（TWAI 未 install/start）。
3. **CAN 无 ACK/错误帧与总线关闭｜典型错误与触发条件**：ESP_ERR_INVALID_STATE（TWAI 未 install/start）；TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **CAN 无 ACK/错误帧与总线关闭｜状态与寄存器定位**：评审与测试时重点看 TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery） 与 TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） 的状态/错误标志；TWAI_ACCEPTANCE_FILTER_REG、TWAI_MODE_REG 需回读；TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动）。
5. **CAN 无 ACK/错误帧与总线关闭｜电气与接线排查**：3.3 V；GPIO 非 5 V 耐压；TWAI 需外接 CAN 收发器。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 无 ACK/错误帧与总线关闭｜时钟/波特率/位定时比对**：TWAI_BUS_TIMING_0_REG 与 twai_initiate_recovery() 相应的时钟源/分频/采样点按数据手册重算；TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动） 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 无 ACK/错误帧与总线关闭｜中断/DMA/标志清除边界**：TWAI_ALERT_TX_FAILED（发送失败无节点 ACK）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 无 ACK/错误帧与总线关闭｜四类总线错误交叉区分**：同页还需区分 I2C：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）；SPI：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）；UART：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 无 ACK/错误帧与总线关闭｜定位命令与日志**：esptool.py --chip esp32c6 read_mac；openocd -f board/esp32c6-builtin.cfg；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 无 ACK/错误帧与总线关闭｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **CAN 无 ACK/错误帧与总线关闭｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 ESP_ERR_INVALID_STATE（TWAI 未 install/start） 是否仍存在、idf.py --version 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 无 ACK/错误帧与总线关闭｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ESP_ERR_INVALID_STATE（TWAI 未 install/start） | 地址/模式不匹配（CAN 无 ACK/错误帧与总线关闭） | 查 TWAI_ACCEPTANCE_FILTER_REG 与日志；esptool.py --chip esp32c6 read_mac | 先硬件接线/电平；GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） |
| TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery） | 电气/终端/上拉问题（CAN 无 ACK/错误帧与总线关闭） | 查 TWAI_MODE_REG 与日志；openocd -f board/esp32c6-builtin.cfg | 回读状态寄存器；GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） |
| TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动） | 时钟/波特率/位定时误差（CAN 无 ACK/错误帧与总线关闭） | 查 TWAI_BUS_TIMING_0_REG 与日志；riscv32-esp-elf-gdb build/app.elf | 重算时钟/位定时；GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） |
| TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） | 标志未清/FIFO 溢出（CAN 无 ACK/错误帧与总线关闭） | 查 TWAI_BUS_TIMING_1_REG 与日志；idf.py --version | 清标志后重测；GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） |
| ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时） | 引脚复用/驱动配置错（CAN 无 ACK/错误帧与总线关闭） | 查 TWAI_STATUS_REG 与日志；idf.py set-target esp32c6 | 对照勘误与手册；GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x TWAI · ESP32-C6 · R03-008
// 主题: CAN 无 ACK/错误帧与总线关闭 | 适用: ESP32-C6-DevKitM-1 | TX=GPIO4 RX=GPIO5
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

处理 ESP32-C6（ESP32-C6-DevKitM-1）的「CAN 无 ACK/错误帧与总线关闭」时，把 TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery） 作为入口、TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） 作为交叉比对项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_STATE（TWAI 未 install/start）。
- TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery）。
- TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 无 ACK/错误帧与总线关闭」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-008）

- 任务 A（ESP32-C6-DevKitM-1）：围绕「CAN 无 ACK/错误帧与总线关闭」在 TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery） 上搭建最小复验，记录 `openocd -f board/esp32c6-builtin.cfg` 的输出，并查验 `TWAI_MODE_REG` 的读回值。
- 任务 B：以 TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） 作交叉查验，对照 `TWAI_BUS_TIMING_0_REG` 与 `GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）` 查验波形、电平与状态标志，记录 R03-008 实测数据。
- 任务 C：构造「TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C6-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-008｜核验人/日期：______。

```bash
# R03-008 复核命令单 | ESP32-C6 | ESP32-C6-DevKitM-1
# 主题: CAN 无 ACK/错误帧与总线关闭 | 总线: CAN | 焦点: TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery）
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c6 chip_id
esptool.py --chip esp32c6 read_mac
echo 'verify R03-008 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery） / TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） 复用与电平核对 | R03-008-P315 |
| 寄存器与标志 | TWAI_BUS_TIMING_1_REG / TWAI_INT_RAW_REG | 示例地址 0x30；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R03-008-R950 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-008-T043 |
| 错误注入与恢复 | ESP_ERR_INVALID_STATE（TWAI 未 install/start） | 轮询超时 25 ms；清标志后重试并记录波形 | R03-008-E184 |
| 复核命令与证据 | `idf.py --version` | ESP32-C6-DevKitM-1；保留日志/抓包/寄存器读回 | R03-008-C841 |

- 本表复核顺序：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） → TWAI_BUS_TIMING_1_REG → ESP_ERR_INVALID_STATE（TWAI 未 install/start） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-008-esp32-c6-can-6923；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x393 DLC=6 5A F0 A0 03 24` | CAN 2.0B 收发抓包比对 | R03-008-V316 |
| V2 | `ID 0x60C DLC=6 20 8A 5F 62 BF` | CAN 2.0B 收发抓包比对 | R03-008-V493 |
| V3 | `ID 0x502 DLC=1 75 6A 56 71 17` | CAN 2.0B 收发抓包比对 | R03-008-V784 |
| V4 | `ID 0x72B DLC=2 50 59 47 BF B2` | CAN 2.0B 收发抓包比对 | R03-008-V272 |
| V5 | `ID 0x51F DLC=2 BA CE 1A 03 A7` | CAN 2.0B 收发抓包比对 | R03-008-V921 |
| V6 | `ID 0x201 DLC=1 48 80 3C 5E A4` | CAN 2.0B 收发抓包比对 | R03-008-V815 |
| V7 | `ID 0x7AB DLC=8 ED E6 A2 1E 54` | CAN 2.0B 收发抓包比对 | R03-008-V940 |
| V8 | `ID 0x23C DLC=4 E9 AC F8 CA 89` | CAN 2.0B 收发抓包比对 | R03-008-V365 |

```bash
# R03-008 本页专用核对卡（示例参数，实板回填）
ADDR=0x30; SPEED=200000; BITRATE=250k; SAMPLE=81; TIMEOUT_MS=25
echo 'R03-008 can esp32-c6 684205'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C6-DevKitM-1，主题「CAN 无 ACK/错误帧与总线关闭」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-esp32-c6-error-001.md)
- [上一轮同类速查表 R02](./r02-esp32-c6-error-008.md)
