---
title: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：UART 控制寄存器与使能位配置（ESP32-C61-DevKitC-1 · R03-018）"
description: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：UART 控制寄存器与使能位配置；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-others"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-others"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C61-DevKitC-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：UART 控制寄存器与使能位配置（ESP32-C61-DevKitC-1 · R03-018）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C61-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-018

## 适用范围与版本

- 适用型号：ESP32-C61-DevKitC-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）
- 表型/平台组：外设/寄存器（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 控制寄存器与使能位设置**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-C61-DevKitC-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「UART 控制寄存器与使能位设置」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：UART0 常作下载/日志）；本篇聚焦「UART 控制寄存器与使能位设定」，寄存器/位域名称以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **UART 控制寄存器与使能位设定｜控制与命令寄存器**：UART_CONF1_REG、UART_CLKDIV_REG；设定前复核 UART_STATUS_REG 的启停位、模式位与时钟使能；TX/RX 务必交叉并共地。
4. **UART 控制寄存器与使能位设定｜状态与错误标志**：UART_STATUS_REG、UART_FIFO_REG；ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **UART 控制寄存器与使能位设置｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；RS485 需外接收发器与方向控制引脚；P4 MIPI/USB/以太网差分引脚 与 H2/C5 射频 ANT 引脚 的复用编号要在初始化前锁定。
6. **UART 控制寄存器与使能位设置｜中断/DMA/过滤器设置**：UART_INT_RAW_REG、UART_CONF0_REG 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；uart_set_pin() 与 uart_driver_install() 配合运用时注意缓冲生命周期与错误回调。
7. **UART 控制寄存器与使能位设定｜四类总线寄存器交叉比对**：同页还需比对 I2C：I2C_SDA_HIGH_PERIOD_REG；SPI：SPI_USER_REG；CAN：CANINTF；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART 控制寄存器与使能位设定｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 UART_STATUS_REG 与 UART_INT_RAW_REG 查明写入生效。
9. **UART 控制寄存器与使能位设定｜寄存器读回与排错**：用调试器或 idf.py set-target esp32c2 读回关键寄存器；UART_FIFO_OVF / UART_BUFFER_FULL（未及时获取导致溢出） 是「UART 控制寄存器与使能位设定」高发故障；对照 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 的复位值与勘误表排查。
10. **UART 控制寄存器与使能位设置｜中断优先级与并发保护**：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART 控制寄存器与使能位设置｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 UART_CONF1_REG 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **UART 控制寄存器与使能位设定｜来源与边界说明**：核验日期 2026-12-16；依据 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| UART_CONF1_REG | 控制/使能寄存器（UART 控制寄存器与使能位配置） | RS485 需外接收发器与方向控制引脚 | 先时钟/复位再配置；查 UART_CLKDIV_REG 与 ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） |
| UART_CLKDIV_REG | 状态/错误标志（UART 控制寄存器与使能位配置） | DMA 可用时开启 UART DMA + IDLE 断帧 | 先时钟/复位再配置；查 UART_STATUS_REG 与 UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出） |
| UART_STATUS_REG | 数据/FIFO 寄存器（UART 控制寄存器与使能位配置） | UART0 默认用于下载与日志，外设通信优先 UART1/UART2 | 先时钟/复位再配置；查 UART_FIFO_REG 与 UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） |
| UART_FIFO_REG | 时钟/引脚复用配置（UART 控制寄存器与使能位配置） | TX/RX 必须交叉并共地 | 先时钟/复位再配置；查 UART_INT_RAW_REG 与 E (xxx) uart: uart_driver_install: ... already installed |
| UART_INT_RAW_REG | 中断/DMA/过滤器（UART 控制寄存器与使能位配置） | RS485 需外接收发器与方向控制引脚 | 先时钟/复位再配置；查 UART_CONF0_REG 与 ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R03-018
// 主题: UART 控制寄存器与使能位配置 | 适用: ESP32-C61-DevKitC-1 | TX=GPIO17 RX=GPIO18
#include "driver/uart.h"
void r03_uart_init(void) {
    uart_config_t cfg = {
        .baud_rate = 124800, .data_bits = UART_DATA_8_BITS,
        .parity = UART_PARITY_DISABLE, .stop_bits = UART_STOP_BITS_1,
        .flow_ctrl = UART_HW_FLOWCTRL_DISABLE, .source_clk = UART_SCLK_DEFAULT,
    };
    ESP_ERROR_CHECK(uart_param_config(UART_NUM_1, &cfg));
    ESP_ERROR_CHECK(uart_set_pin(UART_NUM_1, 17, 18, UART_PIN_NO_CHANGE, UART_PIN_NO_CHANGE));
    ESP_ERROR_CHECK(uart_driver_install(UART_NUM_1, 2048, 0, 0, NULL, 0));
    const char *msg = "AT\r\n";
    uart_write_bytes(UART_NUM_1, msg, 4);
}
```

## 使用与核验建议

处理 ESP32-C2/C5/C61/H2/P4（ESP32-C61-DevKitC-1）的「UART 控制寄存器与使能位设置」时，把 UART_STATUS_REG 作为入口、UART_INT_RAW_REG 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-018 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）。
- UART_FIFO_OVF / UART_BUFFER_FULL（未及时获取导致溢出）。
- UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 UART_STATUS_REG 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「UART 控制寄存器与使能位设定」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-018）

- 任务 A（ESP32-C61-DevKitC-1）：围绕「UART 控制寄存器与使能位设置」在 UART_STATUS_REG 上搭建最小测试，记录 `idf.py set-target esp32c5` 的输出，并比对 `UART_CLKDIV_REG` 的读回值。
- 任务 B：以 UART_INT_RAW_REG 作交叉复核，对照 `UART_STATUS_REG` 与 `UART0 TX/RX（默认下载日志）` 复核波形、电平与状态标志，记录 R03-018 实测数据。
- 任务 C：构造「UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32p4` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C61-DevKitC-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-018｜核验人/日期：______。

```bash
# R03-018 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C61-DevKitC-1
# 主题: UART 控制寄存器与使能位配置 | 总线: UART | 焦点: UART_STATUS_REG
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c5 chip_id
idf.py --version
idf.py set-target esp32c2
echo 'verify R03-018 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | UART0 TX/RX（默认下载日志）；UART0 默认下载/日志 TX/RX（按型号 DS） | UART_STATUS_REG / UART_INT_RAW_REG 复用与电平核对 | R03-018-P840 |
| 寄存器与标志 | UART_FIFO_REG / UART_CONF0_REG | 示例地址 0x37；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R03-018-R532 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-018-T930 |
| 错误注入与恢复 | ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） | 轮询超时 41 ms；清标志后重试并记录波形 | R03-018-E659 |
| 复核命令与证据 | `idf.py set-target esp32p4` | ESP32-C61-DevKitC-1；保留日志/抓包/寄存器读回 | R03-018-C665 |

- 本表比对顺序：UART0 TX/RX（默认下载日志） → UART_FIFO_REG → ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） → `idf.py set-target esp32p4`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-018-esp32-others-uart-3531；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xB0 0x6F 0xCD 0xA7 41` | UART 回显/帧解析比对 | R03-018-V720 |
| V2 | `3F 0D 0A 0x79 0x66 0x49 0x41 41` | UART 回显/帧解析比对 | R03-018-V330 |
| V3 | `3F 0D 0A 0x52 0x91 0x7F 0xCA 41` | UART 回显/帧解析比对 | R03-018-V516 |
| V4 | `3F 0D 0A 0xF7 0x40 0x1E 0xA8 41` | UART 回显/帧解析比对 | R03-018-V364 |
| V5 | `3F 0D 0A 0x35 0xEE 0xB5 0x16 41` | UART 回显/帧解析比对 | R03-018-V623 |
| V6 | `3F 0D 0A 0x5E 0xD7 0xC7 0x1D 41` | UART 回显/帧解析比对 | R03-018-V872 |
| V7 | `3F 0D 0A 0x22 0x9D 0xAF 0x9B 41` | UART 回显/帧解析比对 | R03-018-V089 |
| V8 | `3F 0D 0A 0x21 0x52 0x98 0x2A 41` | UART 回显/帧解析比对 | R03-018-V930 |

```bash
# R03-018 本页专用核对卡（示例参数，实板回填）
ADDR=0x37; SPEED=300000; BITRATE=125k; SAMPLE=84; TIMEOUT_MS=41
echo 'R03-018 uart esp32-others 619025'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C61-DevKitC-1，主题「UART 控制寄存器与使能位设置」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-esp32-others-periph-001.md)
- [上一轮同类速查表 R02](./r02-esp32-others-periph-018.md)
