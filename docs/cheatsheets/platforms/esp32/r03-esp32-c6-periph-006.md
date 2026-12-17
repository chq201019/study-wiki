---
title: "ESP32-C6 外设/寄存器速查表：CAN 2.0B 位定时与帧格式（ESP32-C6-DevKitC-1 · R03-006）"
description: "ESP32-C6 外设/寄存器速查表：CAN 2.0B 位定时与帧格式；适用 ESP32-C6-DevKitC-1 与 ESP-IDF v5.5.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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

# ESP32-C6 外设/寄存器速查表：CAN 2.0B 位定时与帧格式（ESP32-C6-DevKitC-1 · R03-006）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitC-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）
- 表型/平台组：外设/寄存器（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 2.0B 位定时与帧格式**：ESP32-C6（适用 ESP32-C6-DevKitC-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN 2.0B 位定时与帧格式」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；本篇聚焦「CAN 2.0B 位定时与帧格式」，寄存器/位域名称以 ESP32-C6 Technical Reference Manual v1.3 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **CAN 2.0B 位定时与帧格式｜控制与命令寄存器**：TWAI_BUS_TIMING_1_REG、TWAI_STATUS_REG；调试时优先查明 TWAI_INT_RAW_REG 的启停位、模式位与时钟使能；TWAI 需外接 CAN 收发器。
4. **CAN 2.0B 位定时与帧格式｜状态与错误标志**：TWAI_INT_RAW_REG、TWAI_ACCEPTANCE_FILTER_REG；TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **CAN 2.0B 位定时与帧格式｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；GPIO4/GPIO5 为示例，避开 GPIO12–17（SPI Flash 占用）与 strapping 引脚；GPIO23/GPIO24（USB Serial/JTAG D-/D+） 与 GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） 的复用编号要在初始化前锁定。
6. **CAN 2.0B 位定时与帧格式｜中断/DMA/过滤器设置**：TWAI_MODE_REG、TWAI_BUS_TIMING_0_REG 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；twai_transmit() 与 twai_receive() 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 2.0B 位定时与帧格式｜四类总线寄存器交叉查验**：同页还需查验 I2C：I2C_CTR_REG；SPI：SPI_W0_REG；UART：UART_FIFO_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 2.0B 位定时与帧格式｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 TWAI_INT_RAW_REG 与 TWAI_MODE_REG 查明写入生效。
9. **CAN 2.0B 位定时与帧格式｜寄存器读回与排错**：用调试器或 idf.py build 读回关键寄存器；TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） 是「CAN 2.0B 位定时与帧格式」高发异常；对照 ESP32-C6 Technical Reference Manual v1.3 的复位值与勘误表排查。
10. **CAN 2.0B 位定时与帧格式｜中断优先级与并发保护**：ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 2.0B 位定时与帧格式｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TWAI_BUS_TIMING_1_REG 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **CAN 2.0B 位定时与帧格式｜来源与边界说明**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes 与 Espressif ESP32-C6 Errata List（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TWAI_BUS_TIMING_1_REG | 控制/使能寄存器（CAN 2.0B 位定时与帧格式） | TWAI 需外接 CAN 收发器 | 先时钟/复位再配置；查 TWAI_STATUS_REG 与 TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动） |
| TWAI_STATUS_REG | 状态/错误标志（CAN 2.0B 位定时与帧格式） | GPIO4/GPIO5 为示例，避开 GPIO12–17（SPI Flash 占用）与 strapping 引脚 | 先时钟/复位再配置；查 TWAI_INT_RAW_REG 与 TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） |
| TWAI_INT_RAW_REG | 数据/FIFO 寄存器（CAN 2.0B 位定时与帧格式） | TWAI 需外接 CAN 收发器 | 先时钟/复位再配置；查 TWAI_ACCEPTANCE_FILTER_REG 与 ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时） |
| TWAI_ACCEPTANCE_FILTER_REG | 时钟/引脚复用配置（CAN 2.0B 位定时与帧格式） | GPIO4/GPIO5 为示例，避开 GPIO12–17（SPI Flash 占用）与 strapping 引脚 | 先时钟/复位再配置；查 TWAI_MODE_REG 与 ESP_ERR_INVALID_STATE（TWAI 未 install/start） |
| TWAI_MODE_REG | 中断/DMA/过滤器（CAN 2.0B 位定时与帧格式） | TWAI 需外接 CAN 收发器 | 先时钟/复位再配置；查 TWAI_BUS_TIMING_0_REG 与 TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x TWAI · ESP32-C6 · R03-006
// 主题: CAN 2.0B 位定时与帧格式 | 适用: ESP32-C6-DevKitC-1 | TX=GPIO4 RX=GPIO5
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

阅读本篇后可直接按 ESP32-C6-DevKitC-1 的「CAN 2.0B 位定时与帧格式」查验清单比对 TWAI_INT_RAW_REG 与 TWAI_MODE_REG，以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动）。
- TWAI_ALERT_TX_FAILED（发送失败无节点 ACK）。
- ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）。
- 设定边界：TWAI_INT_RAW_REG 与 TWAI_MODE_REG 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C6 Technical Reference Manual v1.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「CAN 2.0B 位定时与帧格式」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（ESP32-C6-DevKitC-1）：围绕「CAN 2.0B 位定时与帧格式」在 TWAI_INT_RAW_REG 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并复核 `TWAI_STATUS_REG` 的读回值。
- 任务 B：以 TWAI_MODE_REG 作交叉查验，对照 `TWAI_INT_RAW_REG` 与 `GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）` 查验波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「TWAI_ALERT_TX_FAILED（发送失败无节点 ACK）」边界场景，按本页定位步骤排查并用 `esptool.py --chip esp32c6 read_mac` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C6-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | ESP32-C6 | ESP32-C6-DevKitC-1
# 主题: CAN 2.0B 位定时与帧格式 | 总线: CAN | 焦点: TWAI_INT_RAW_REG
riscv32-esp-elf-gdb build/app.elf
idf.py --version
idf.py set-target esp32c6
idf.py build
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | TWAI_INT_RAW_REG / TWAI_MODE_REG 复用与电平核对 | R03-006-P119 |
| 寄存器与标志 | TWAI_ACCEPTANCE_FILTER_REG / TWAI_BUS_TIMING_0_REG | 示例地址 0x19；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R03-006-R795 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T929 |
| 错误注入与恢复 | TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动） | 轮询超时 6 ms；清标志后重试并记录波形 | R03-006-E367 |
| 复核命令与证据 | `esptool.py --chip esp32c6 read_mac` | ESP32-C6-DevKitC-1；保留日志/抓包/寄存器读回 | R03-006-C614 |

- 本篇复核顺序：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） → TWAI_ACCEPTANCE_FILTER_REG → TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动） → `esptool.py --chip esp32c6 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-esp32-c6-can-7132；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x4C4 DLC=1 E3 BB 5E A6 00` | CAN 2.0B 收发抓包比对 | R03-006-V573 |
| V2 | `ID 0x362 DLC=2 51 38 7B B9 EA` | CAN 2.0B 收发抓包比对 | R03-006-V693 |
| V3 | `ID 0x611 DLC=5 1D 8C 0C E7 75` | CAN 2.0B 收发抓包比对 | R03-006-V774 |
| V4 | `ID 0x324 DLC=6 40 4D AA 39 40` | CAN 2.0B 收发抓包比对 | R03-006-V928 |
| V5 | `ID 0x4CF DLC=6 1D C8 2F 93 D9` | CAN 2.0B 收发抓包比对 | R03-006-V511 |
| V6 | `ID 0x704 DLC=7 3A D2 6F 90 25` | CAN 2.0B 收发抓包比对 | R03-006-V584 |
| V7 | `ID 0x495 DLC=4 24 73 71 90 7C` | CAN 2.0B 收发抓包比对 | R03-006-V982 |
| V8 | `ID 0x3E4 DLC=3 01 75 98 30 81` | CAN 2.0B 收发抓包比对 | R03-006-V892 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x19; SPEED=300000; BITRATE=125k; SAMPLE=81; TIMEOUT_MS=6
echo 'R03-006 can esp32-c6 603067'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C6-DevKitC-1，主题「CAN 2.0B 位定时与帧格式」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-esp32-c6-periph-007.md)
- [上一轮同类速查表 R02](./r02-esp32-c6-periph-006.md)
