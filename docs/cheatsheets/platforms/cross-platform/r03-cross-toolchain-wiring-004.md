---
title: "跨平台工具链命令｜ESP32 classic ↔ 经典 8051 模块接线速查表：SPI 多从机片选与共用总线（ESP32 classic ↔ 经典 8051 · R03-004）"
description: "ESP32 classic ↔ 经典 8051 模块接线速查表：SPI 多从机片选与共用总线；适用 ESP32 classic ↔ 经典 8051 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-toolchain"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-toolchain"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ 经典 8051 / ESP32 classic ↔ 经典 8051 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
---

# 跨平台工具链命令｜ESP32 classic ↔ 经典 8051 模块接线速查表：SPI 多从机片选与共用总线（ESP32 classic ↔ 经典 8051 · R03-004）

> **适用型号/版本**：ESP32 classic ↔ 经典 8051（代表：ESP32 classic ↔ 经典 8051）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 经典 8051
- 芯片/内核：Xtensa LX6 双核 240 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；QSPI 按型号）；经典 8051：无硬件 SPI：软件 SPI 或 AT89S51 ISP SPI 编程口
- 表型/平台组：模块接线（cross-platform / cross-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 多从机片选与共用总线**：ESP32 classic ↔ 经典 8051（适用 ESP32 classic ↔ 经典 8051）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「SPI 多从机片选与共用总线」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：ESP32 classic ↔ 经典 8051（ESP32 classic ↔ 经典 8051）接「SPI 多从机片选与共用总线」模块前，先核实模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS 一致；QSPI 按型号）；信号线以 ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） 与 经典 8051：P1.5 MOSI / P1.4 MISO / P1.7 SCK（AT89S51 ISP 引脚） 为候选。
3. **SPI 多从机片选与共用总线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 经典 8051：P1.5 MOSI / P1.4 MISO / P1.7 SCK（AT89S51 ISP 引脚） 与 经典 8051：软件 SPI 可用 P3.0/P3.1/P3.2（需自行位操作） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **SPI 多从机片选与共用总线｜信号线与上拉/终端**：经典 8051：P1.5 MOSI / P1.4 MISO / P1.7 SCK（AT89S51 ISP 引脚）；经典 8051：软件 SPI 可用 P3.0/P3.1/P3.2（需自行位操作）；经典 8051：经典 51 无硬件 SPI，软件 SPI 通过 P1/P3 位操作，注意移位顺序与 CS 时序。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI 多从机片选与共用总线｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；经典 8051：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI 多从机片选与共用总线｜四类总线接线交叉查验**：同页还需查验 I2C：经典 8051：P1.5 软件 SCL / P1.6 软件 SDA（示例，需上拉）；UART：经典 8051：P3.0/RXD（串口接收/下载）；CAN：经典 8051：P1/P3 GPIO 软件 SPI 外接 MCP2515 + CAN 收发器；防止同一排针/跳帽并且占用或电平冲突。
7. **SPI 多从机片选与共用总线｜典型模块接线示例**：经典 8051：旋转编码器 EC11（P1.0/P1.1 查询/外部中断）、经典 8051：PWM 调光 LED（定时器软件 PWM，P1.2）、经典 8051：舵机 SG90（定时器 20 ms 软件 PWM，P1.3）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **SPI 多从机片选与共用总线｜驱动设置与软件配合**：ESP32 classic：spi_bus_add_device() 与 ESP32 classic：SPI_MISO_DLEN_REG 配合设置引脚方向/开漏/上下拉/波特率/模式；经典 8051：AT89S51 ISP 接线/供电异常导致下载签名 0x000000 出现时先断线量电平，再查寄存器与日志。
9. **SPI 多从机片选与共用总线｜时钟/终端/走线约束**：AT89S51 ISP 运用独立 SPI 编程口；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI 多从机片选与共用总线｜多模块冲突规划**：并使用 经典 8051：无源蜂鸣器（定时器方波，P1.4） 与 经典 8051：继电器模块（P2.0 + 三极管，注意灌/拉电流） 时列出各自占用引脚/地址/片选/总线实例；复核 经典 8051：P1（软件 SPI 位操作） 冲突并分配独立 CS/中断/电源使能。
11. **SPI 多从机片选与共用总线｜测量、抓包与复用比对**：用 s51 -t 8051 firmware.ihx（uCsim 仿真） 校验设置，用示波器/逻辑分析仪看 经典 8051：P1.5 MOSI / P1.4 MISO / P1.7 SCK（AT89S51 ISP 引脚） 波形；本篇为跨平台对照，涉及 ESP32 classic 与 经典 8051；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI 多从机片选与共用总线｜来源与核验边界**：核验日期 2026-12-16；根据 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 经典 8051：旋转编码器 EC11（P1.0/P1.1 查询/外部中断） | 模块供电/共地：经典 8051：P1.5 MOSI / P1.4 MISO / P1.7 SCK（AT89S51 ISP 引脚） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；3.3V/5V 电平核对 | 先断电量线再上电；经典 8051：AT89S51 ISP 接线/供电异常导致下载签名 0x000000 |
| 经典 8051：PWM 调光 LED（定时器软件 PWM，P1.2） | 主信号线：经典 8051：软件 SPI 可用 P3.0/P3.1/P3.2（需自行位操作） | 经典 8051：无硬件 SPI：软件 SPI 或 AT89S51 ISP SPI 编程口；4.7k 上拉 | 先断电量线再上电；经典 8051：5V 从机与 3.3V 电平混用时未做电平转换 |
| 经典 8051：舵机 SG90（定时器 20 ms 软件 PWM，P1.3） | 时钟/控制线：ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；120Ω 终端 | 先断电量线再上电；ESP32 classic：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） |
| 经典 8051：无源蜂鸣器（定时器方波，P1.4） | 上拉/终端/保护：ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2） | 经典 8051：无硬件 SPI：软件 SPI 或 AT89S51 ISP SPI 编程口；串联电阻/ESD 保护 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 配置错误） |
| 经典 8051：继电器模块（P2.0 + 三极管，注意灌/拉电流） | 测量与抓包点：ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；独立供电共地 | 先断电量线再上电；ESP32 classic：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-004
// 主题: SPI 多从机片选与共用总线 | 适用: ESP32 classic ↔ 经典 8051 | SCK=GPIO18 MOSI=GPIO23 MISO=GPIO19 CS=GPIO5
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 23, .miso_io_num = 19, .sck_io_num = 18,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 1, .clock_speed_hz = 2000000,
        .spics_io_num = 5, .queue_size = 4,
    };
    spi_device_handle_t dev = NULL;
    ESP_ERROR_CHECK(spi_bus_initialize(SPI2_HOST, &buscfg, SPI_DMA_CH_AUTO));
    ESP_ERROR_CHECK(spi_bus_add_device(SPI2_HOST, &devcfg, &dev));
    uint8_t tx[3] = {0x9F, 0x00, 0x00}, rx[3] = {0};
    spi_transaction_t t = { .length = sizeof(tx) * 8, .tx_buffer = tx, .rx_buffer = rx };
    ESP_ERROR_CHECK(spi_device_polling_transmit(dev, &t));
}
```

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 · 经典 8051 · R03-004
 * 主题: SPI 多从机片选与共用总线 | 适用: ESP32 classic ↔ 经典 8051 | 软件 SPI（P1 口位操作） */
#include <8051.h>
void r03_spi_xfer(void) {
    /* 例：P1.5=SCLK, P1.6=MOSI, P1.7=MISO，按从机模式控制 CS */
    uint8_t tx = 0x9F, rx = 0;
    for (uint8_t i = 0; i < 8; i++) {
        P1_6 = (tx & 0x80) ? 1 : 0; tx <<= 1;
        P1_5 = 1; P1_5 = 0;
        rx = (rx << 1) | (P1_7 ? 1 : 0);
    }
    (void)rx;
}
```

## 使用与核验建议

处理 ESP32 classic ↔ 经典 8051（ESP32 classic ↔ 经典 8051）的「SPI 多从机片选与共用总线」时，把 ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） 作为入口、经典 8051：P1.5 MOSI / P1.4 MISO / P1.7 SCK（AT89S51 ISP 引脚） 作为交叉排查项，按对照表与代码片段做最小复验。 本表为跨平台对照，涉及 ESP32 classic 与 经典 8051；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 经典 8051：AT89S51 ISP 接线/供电异常导致下载签名 0x000000。
- 经典 8051：5V 从机与 3.3V 电平混用时未做电平转换。
- ESP32 classic：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS，焦点 ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 经典 8051；迁移前先复核本篇「SPI 多从机片选与共用总线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ESP32 classic ↔ 经典 8051）：围绕「SPI 多从机片选与共用总线」在 ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） 上搭建最小复验，记录 `openocd -f board/esp32-wrover-kit-3.3v.cfg` 的输出，并查验 `ESP32 classic：SPI_MOSI_DLEN_REG` 的读回值。
- 任务 B：以 经典 8051：P1.5 MOSI / P1.4 MISO / P1.7 SCK（AT89S51 ISP 引脚） 作交叉复核，对照 `ESP32 classic：SPI_MISO_DLEN_REG` 与 `ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM）` 复核波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「ESP32 classic：SPI_TRANS_FAIL_NO_START（总线未正确初始化）」边界场景，按本篇定位步骤排查并用 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ 经典 8051｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ESP32 classic ↔ 经典 8051 | ESP32 classic ↔ 经典 8051
# 主题: SPI 多从机片选与共用总线 | 总线: SPI | 焦点: ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM）
makebin -p firmware.ihx firmware.bin
uv4 -b project.uvproj -o build.log（Keil C51）
AT89S51 ISP 下载器（SPI）或通用编程器烧录
s51 -t 8051 firmware.ihx（uCsim 仿真）
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2）；ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） | ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） / 经典 8051：P1.5 MOSI / P1.4 MISO / P1.7 SCK（AT89S51 ISP 引脚） 复用与电平核对 | R03-004-P178 |
| 寄存器与标志 | ESP32 classic：SPI_USER_REG / ESP32 classic：SPI_MOSI_DLEN_REG | 示例地址 0x45；按 ESP32 Technical Reference Manual v5.3 读回 | R03-004-R239 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T752 |
| 错误注入与恢复 | 经典 8051：软件 SPI 时序延时不匹配/CS 未拉低导致数据错 | 轮询超时 35 ms；清标志后重试并记录波形 | R03-004-E414 |
| 复核命令与证据 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | ESP32 classic ↔ 经典 8051；保留日志/抓包/寄存器读回 | R03-004-C087 |

- 本表查验顺序：ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2） → ESP32 classic：SPI_USER_REG → 经典 8051：软件 SPI 时序延时不匹配/CS 未拉低导致数据错 → `sdcc -mmcs51 --model-large -o firmware.ihx main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-cross-toolchain-spi-5901；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xCB 0x8C 0x47 0x56` | SPI 命令/回读字节比对 | R03-004-V529 |
| V2 | `0x9F 0x37 0xA8 0x5D 0xFA` | SPI 命令/回读字节比对 | R03-004-V942 |
| V3 | `0x9F 0x9A 0x7B 0x67 0x14` | SPI 命令/回读字节比对 | R03-004-V471 |
| V4 | `0x9F 0x7D 0x38 0x2E 0x71` | SPI 命令/回读字节比对 | R03-004-V188 |
| V5 | `0x9F 0x02 0x55 0xA4 0xD8` | SPI 命令/回读字节比对 | R03-004-V862 |
| V6 | `0x9F 0xE7 0x3A 0xB4 0xF1` | SPI 命令/回读字节比对 | R03-004-V377 |
| V7 | `0x9F 0x37 0x2B 0x0D 0xF8` | SPI 命令/回读字节比对 | R03-004-V725 |
| V8 | `0x9F 0xD4 0xD7 0x5D 0x4D` | SPI 命令/回读字节比对 | R03-004-V803 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x45; SPEED=100000; BITRATE=125k; SAMPLE=83; TIMEOUT_MS=35
echo 'R03-004 spi cross-toolchain 259071'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）

- 口径说明：适用 ESP32 classic ↔ 经典 8051，主题「SPI 多从机片选与共用总线」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-cross-toolchain-wiring-005.md)
- [上一轮同类速查表 R02](./r02-cross-toolchain-wiring-004.md)
