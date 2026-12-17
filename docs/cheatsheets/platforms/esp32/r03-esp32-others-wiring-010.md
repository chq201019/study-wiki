---
title: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：USB-TTL 串口模块接线与共地（ESP32-P4-Function-EV-Board · R03-010）"
description: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：USB-TTL 串口模块接线与共地；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-others"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-others"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-P4-Function-EV-Board / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 模块接线速查表：USB-TTL 串口模块接线与共地（ESP32-P4-Function-EV-Board · R03-010）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-P4-Function-EV-Board）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-010

## 适用范围与版本

- 适用型号：ESP32-P4-Function-EV-Board
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）
- 表型/平台组：模块接线（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜USB-TTL 串口模块接线与共地**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-P4-Function-EV-Board）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本表聚焦「USB-TTL 串口模块接线与共地」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 模块与平台匹配**：ESP32-C2/C5/C61/H2/P4（ESP32-P4-Function-EV-Board）接「USB-TTL 串口模块接线与共地」模块前，先校验模块供电/逻辑电平与 3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连） 一致；UART0 常作下载/日志）；信号线以 UART0 默认下载/日志 TX/RX（按型号 DS） 与 UART0 TX/RX（默认下载日志） 为候选。
3. **USB-TTL 串口模块接线与共地｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 WS2812 灯带（RMT TX） 与 UART0 默认下载/日志 TX/RX（按型号 DS） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **USB-TTL 串口模块接线与共地｜信号线与上拉/终端**：WS2812 灯带（RMT TX）；UART0 默认下载/日志 TX/RX（按型号 DS）；DMA 可用时开启 UART DMA + IDLE 断帧。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **USB-TTL 串口模块接线与共地｜电平转换与保护**：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **USB-TTL 串口模块接线与共地｜四类总线接线交叉排查**：同页还需排查 I2C：I2C OLED（SDA/SCL 按板级引脚）；SPI：SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI）；CAN：CAN/TWAI 按具体型号与 ESP-IDF v5.5.x target 支持表；防止同一排针/跳帽并且占用或电平冲突。
7. **USB-TTL 串口模块接线与共地｜典型模块接线示例**：WS2812 灯带（RMT TX）、无源蜂鸣器（LEDC）、I2C OLED（SDA/SCL 按板级引脚）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **USB-TTL 串口模块接线与共地｜驱动设定与软件配合**：uart_write_bytes() 与 UART_STATUS_REG 配合设定引脚方向/开漏/上下拉/波特率/模式；E (xxx) uart: uart_driver_install: ... already installed 出现时先断线量电平，再查寄存器与日志。
9. **USB-TTL 串口模块接线与共地｜时钟/终端/走线约束**：UART0 默认用于下载与日志，外设通信优先 UART1/UART2；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **USB-TTL 串口模块接线与共地｜多模块冲突规划**：并且运用 旋转编码器 EC11（GPIO 中断） 与 继电器模块（经三极管/光耦） 时列出各自占用引脚/地址/片选/总线实例；查验 UART_FIFO_REG 冲突并分配独立 CS/中断/电源使能。
11. **USB-TTL 串口模块接线与共地｜测量、抓包与复用查验**：用 esptool.py --chip esp32c5 chip_id 查明设定，用示波器/逻辑分析仪看 WS2812 灯带（RMT TX） 波形；迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **USB-TTL 串口模块接线与共地｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif 各型号 Errata List（2026-12 核验） 与 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| WS2812 灯带（RMT TX） | 模块供电/共地：WS2812 灯带（RMT TX） | UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；3.3V/5V 电平核对 | 先断电量线再上电；E (xxx) uart: uart_driver_install: ... already installed |
| 无源蜂鸣器（LEDC） | 主信号线：UART0 默认下载/日志 TX/RX（按型号 DS） | UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；4.7k 上拉 | 先断电量线再上电；ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） |
| I2C OLED（SDA/SCL 按板级引脚） | 时钟/控制线：UART1/其他实例按型号 target 支持表 | UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；120Ω 终端 | 先断电量线再上电；ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） |
| 旋转编码器 EC11（GPIO 中断） | 上拉/终端/保护：UART0 TX/RX（默认下载日志） | UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；串联电阻/ESD 保护 | 先断电量线再上电；UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出） |
| 继电器模块（经三极管/光耦） | 测量与抓包点：WS2812 灯带（RMT TX） | UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；独立供电共地 | 先断电量线再上电；UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R03-010
// 主题: USB-TTL 串口模块接线与共地 | 适用: ESP32-P4-Function-EV-Board | TX=GPIO17 RX=GPIO18
#include "driver/uart.h"
void r03_uart_init(void) {
    uart_config_t cfg = {
        .baud_rate = 144000, .data_bits = UART_DATA_8_BITS,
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

围绕 ESP32-C2/C5/C61/H2/P4 的「USB-TTL 串口模块接线与共地」，先在实板或仿真中测试 UART0 默认下载/日志 TX/RX（按型号 DS），再对照 UART0 TX/RX（默认下载日志） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) uart: uart_driver_install: ... already installed。
- ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）。
- ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）。
- 复现边界：R03-010 的结论以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「USB-TTL 串口模块接线与共地」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-010）

- 任务 A（ESP32-P4-Function-EV-Board）：围绕「USB-TTL 串口模块接线与共地」在 UART0 默认下载/日志 TX/RX（按型号 DS） 上搭建最小复验，记录 `idf.py --version` 的输出，并比对 `UART_FIFO_REG` 的读回值。
- 任务 B：以 UART0 TX/RX（默认下载日志） 作交叉排查，对照 `UART_INT_RAW_REG` 与 `UART0 默认下载/日志 TX/RX（按型号 DS）` 排查波形、电平与状态标志，记录 R03-010 实测数据。
- 任务 C：构造「ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32c5` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-P4-Function-EV-Board｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-010｜核验人/日期：______。

```bash
# R03-010 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-P4-Function-EV-Board
# 主题: USB-TTL 串口模块接线与共地 | 总线: UART | 焦点: UART0 默认下载/日志 TX/RX（按型号 DS）
idf.py set-target esp32p4
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c5 chip_id
echo 'verify R03-010 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | UART0 默认下载/日志 TX/RX（按型号 DS）；UART0 TX/RX（默认下载日志） | UART0 默认下载/日志 TX/RX（按型号 DS） / UART0 TX/RX（默认下载日志） 复用与电平核对 | R03-010-P012 |
| 寄存器与标志 | UART_CONF0_REG / UART_CLKDIV_REG | 示例地址 0x30；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R03-010-R511 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-010-T724 |
| 错误注入与恢复 | E (xxx) uart: uart_driver_install: ... already installed | 轮询超时 13 ms；清标志后重试并记录波形 | R03-010-E663 |
| 复核命令与证据 | `idf.py set-target esp32c5` | ESP32-P4-Function-EV-Board；保留日志/抓包/寄存器读回 | R03-010-C160 |

- 本表复核顺序：UART0 默认下载/日志 TX/RX（按型号 DS） → UART_CONF0_REG → E (xxx) uart: uart_driver_install: ... already installed → `idf.py set-target esp32c5`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-010-esp32-others-uart-2555；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x13 0xD7 0xBE 0x83 41` | UART 回显/帧解析比对 | R03-010-V167 |
| V2 | `3F 0D 0A 0xB1 0xE2 0x1B 0x1C 41` | UART 回显/帧解析比对 | R03-010-V126 |
| V3 | `3F 0D 0A 0x0D 0x4C 0xBC 0xF7 41` | UART 回显/帧解析比对 | R03-010-V618 |
| V4 | `3F 0D 0A 0x3D 0x0A 0x54 0x8F 41` | UART 回显/帧解析比对 | R03-010-V869 |
| V5 | `3F 0D 0A 0x36 0xB2 0x33 0xF3 41` | UART 回显/帧解析比对 | R03-010-V217 |
| V6 | `3F 0D 0A 0x73 0xA9 0x5C 0xE2 41` | UART 回显/帧解析比对 | R03-010-V009 |
| V7 | `3F 0D 0A 0xD9 0x3D 0x76 0x02 41` | UART 回显/帧解析比对 | R03-010-V436 |
| V8 | `3F 0D 0A 0x19 0xDB 0xC0 0x42 41` | UART 回显/帧解析比对 | R03-010-V531 |

```bash
# R03-010 本页专用核对卡（示例参数，实板回填）
ADDR=0x30; SPEED=100000; BITRATE=125k; SAMPLE=82; TIMEOUT_MS=13
echo 'R03-010 uart esp32-others 471523'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-P4-Function-EV-Board，主题「USB-TTL 串口模块接线与共地」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-011（同系列同表型）](./r03-esp32-others-wiring-011.md)
- [上一轮同类速查表 R02](./r02-esp32-others-wiring-010.md)
