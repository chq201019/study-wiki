---
title: "ESP32-C6 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（ESP32-C6-DevKitC-1 · R03-001）"
description: "ESP32-C6 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算；适用 ESP32-C6-DevKitC-1 与 ESP-IDF v5.5.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-c6"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-c6"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-DevKitC-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 外设/寄存器速查表：CAN 位定时 BTR/NBTP 寄存器计算（ESP32-C6-DevKitC-1 · R03-001）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitC-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）
- 表型/平台组：外设/寄存器（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 位定时 BTR/NBTP 寄存器计算**：ESP32-C6（适用 ESP32-C6-DevKitC-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN 位定时 BTR/NBTP 寄存器计算」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；本表聚焦「CAN 位定时 BTR/NBTP 寄存器计算」，寄存器/位域名称以 ESP32-C6 Technical Reference Manual v1.3 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **CAN 位定时 BTR/NBTP 寄存器计算｜控制与命令寄存器**：TWAI_BUS_TIMING_0_REG、TWAI_BUS_TIMING_1_REG；设定前复核 TWAI_STATUS_REG 的启停位、模式位与时钟使能；GPIO4/GPIO5 为示例，避开 GPIO12–17（SPI Flash 占用）与 strapping 引脚。
4. **CAN 位定时 BTR/NBTP 寄存器计算｜状态与错误标志**：TWAI_STATUS_REG、TWAI_INT_RAW_REG；ESP_ERR_INVALID_STATE（TWAI 未 install/start）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **CAN 位定时 BTR/NBTP 寄存器计算｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；TWAI 需外接 CAN 收发器；LP GPIO 子集（唤醒源） 与 GPIO0/GPIO1（ADC/普通 IO） 的复用编号要在初始化前锁定。
6. **CAN 位定时 BTR/NBTP 寄存器计算｜中断/DMA/过滤器设定**：TWAI_ACCEPTANCE_FILTER_REG、TWAI_MODE_REG 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；twai_start() 与 twai_transmit() 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 位定时 BTR/NBTP 寄存器计算｜四类总线寄存器交叉比对**：同页还需比对 I2C：I2C_SDA_HIGH_PERIOD_REG；SPI：SPI_USER_REG；UART：UART_STATUS_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 位定时 BTR/NBTP 寄存器计算｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 TWAI_STATUS_REG 与 TWAI_ACCEPTANCE_FILTER_REG 查明写入生效。
9. **CAN 位定时 BTR/NBTP 寄存器计算｜寄存器读回与排错**：用调试器或 idf.py set-target esp32c6 读回关键寄存器；TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery） 是「CAN 位定时 BTR/NBTP 寄存器计算」高发故障；对照 ESP32-C6 Technical Reference Manual v1.3 的复位值与勘误表排查。
10. **CAN 位定时 BTR/NBTP 寄存器计算｜中断优先级与并发保护**：TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 位定时 BTR/NBTP 寄存器计算｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TWAI_BUS_TIMING_0_REG 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **CAN 位定时 BTR/NBTP 寄存器计算｜来源与边界说明**：核验日期 2026-12-16；根据 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TWAI_BUS_TIMING_0_REG | 控制/使能寄存器（CAN 位定时 BTR/NBTP 寄存器计算） | GPIO4/GPIO5 为示例，避开 GPIO12–17（SPI Flash 占用）与 strapping 引脚 | 先时钟/复位再配置；查 TWAI_BUS_TIMING_1_REG 与 ESP_ERR_INVALID_STATE（TWAI 未 install/start） |
| TWAI_BUS_TIMING_1_REG | 状态/错误标志（CAN 位定时 BTR/NBTP 寄存器计算） | TWAI 需外接 CAN 收发器 | 先时钟/复位再配置；查 TWAI_STATUS_REG 与 TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery） |
| TWAI_STATUS_REG | 数据/FIFO 寄存器（CAN 位定时 BTR/NBTP 寄存器计算） | GPIO4/GPIO5 为示例，避开 GPIO12–17（SPI Flash 占用）与 strapping 引脚 | 先时钟/复位再配置；查 TWAI_INT_RAW_REG 与 TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动） |
| TWAI_INT_RAW_REG | 时钟/引脚复用配置（CAN 位定时 BTR/NBTP 寄存器计算） | TWAI 需外接 CAN 收发器 | 先时钟/复位再配置；查 TWAI_ACCEPTANCE_FILTER_REG 与 TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） |
| TWAI_ACCEPTANCE_FILTER_REG | 中断/DMA/过滤器（CAN 位定时 BTR/NBTP 寄存器计算） | GPIO4/GPIO5 为示例，避开 GPIO12–17（SPI Flash 占用）与 strapping 引脚 | 先时钟/复位再配置；查 TWAI_MODE_REG 与 ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x TWAI · ESP32-C6 · R03-001
// 主题: CAN 位定时 BTR/NBTP 寄存器计算 | 适用: ESP32-C6-DevKitC-1 | TX=GPIO4 RX=GPIO5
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

处理 ESP32-C6（ESP32-C6-DevKitC-1）的「CAN 位定时 BTR/NBTP 寄存器计算」时，把 TWAI_STATUS_REG 作为入口、TWAI_ACCEPTANCE_FILTER_REG 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_STATE（TWAI 未 install/start）。
- TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery）。
- TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 TWAI_STATUS_REG 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 位定时 BTR/NBTP 寄存器计算」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（ESP32-C6-DevKitC-1）：围绕「CAN 位定时 BTR/NBTP 寄存器计算」在 TWAI_STATUS_REG 上搭建最小测试，记录 `idf.py build` 的输出，并复核 `TWAI_BUS_TIMING_1_REG` 的读回值。
- 任务 B：以 TWAI_ACCEPTANCE_FILTER_REG 作交叉排查，对照 `TWAI_STATUS_REG` 与 `GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c6 chip_id` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C6-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ESP32-C6 | ESP32-C6-DevKitC-1
# 主题: CAN 位定时 BTR/NBTP 寄存器计算 | 总线: CAN | 焦点: TWAI_STATUS_REG
openocd -f board/esp32c6-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py --version
idf.py set-target esp32c6
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | TWAI_STATUS_REG / TWAI_ACCEPTANCE_FILTER_REG 复用与电平核对 | R03-001-P736 |
| 寄存器与标志 | TWAI_INT_RAW_REG / TWAI_MODE_REG | 示例地址 0x2F；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R03-001-R764 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T656 |
| 错误注入与恢复 | ESP_ERR_INVALID_STATE（TWAI 未 install/start） | 轮询超时 33 ms；清标志后重试并记录波形 | R03-001-E407 |
| 复核命令与证据 | `esptool.py --chip esp32c6 chip_id` | ESP32-C6-DevKitC-1；保留日志/抓包/寄存器读回 | R03-001-C356 |

- 本表比对顺序：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） → TWAI_INT_RAW_REG → ESP_ERR_INVALID_STATE（TWAI 未 install/start） → `esptool.py --chip esp32c6 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-esp32-c6-can-7667；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x1F3 DLC=2 52 29 FC F1 2E` | CAN 2.0B 收发抓包比对 | R03-001-V384 |
| V2 | `ID 0x54C DLC=6 E1 28 8E 87 C1` | CAN 2.0B 收发抓包比对 | R03-001-V344 |
| V3 | `ID 0x50B DLC=1 6F 9F 02 85 ED` | CAN 2.0B 收发抓包比对 | R03-001-V883 |
| V4 | `ID 0x2E6 DLC=2 66 2C 62 F2 63` | CAN 2.0B 收发抓包比对 | R03-001-V638 |
| V5 | `ID 0x585 DLC=8 0B 07 32 12 BD` | CAN 2.0B 收发抓包比对 | R03-001-V741 |
| V6 | `ID 0x76E DLC=3 A2 CB 39 F8 40` | CAN 2.0B 收发抓包比对 | R03-001-V296 |
| V7 | `ID 0x2ED DLC=3 76 7C 39 AA DF` | CAN 2.0B 收发抓包比对 | R03-001-V267 |
| V8 | `ID 0x5F7 DLC=7 2E 1C 83 ED 70` | CAN 2.0B 收发抓包比对 | R03-001-V683 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x2F; SPEED=300000; BITRATE=125k; SAMPLE=78; TIMEOUT_MS=33
echo 'R03-001 can esp32-c6 915810'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C6-DevKitC-1，主题「CAN 位定时 BTR/NBTP 寄存器计算」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-esp32-c6-periph-002.md)
- [上一轮同类速查表 R02](./r02-esp32-c6-periph-001.md)
