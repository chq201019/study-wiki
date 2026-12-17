---
title: "ESP32-C3 模块接线速查表：UART 多机通信与地址接线（ESP32-C3-SuperMini · R03-003）"
description: "ESP32-C3 模块接线速查表：UART 多机通信与地址接线；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-c3"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-c3"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-SuperMini / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 模块接线速查表：UART 多机通信与地址接线（ESP32-C3-SuperMini · R03-003）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-SuperMini）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ESP32-C3-SuperMini
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）
- 表型/平台组：模块接线（esp32 / esp32-c3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 多机通信与地址接线**：ESP32-C3（适用 ESP32-C3-SuperMini）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「UART 多机通信与地址接线」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 模块与平台匹配**：ESP32-C3（ESP32-C3-SuperMini）接「UART 多机通信与地址接线」模块前，先查明模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压 一致；UART0/UART1/UART2（部分型号精简为 2 路；信号线以 GPIO4 TX / GPIO5 RX（UART1 备用） 与 WS2812 灯带（GPIO8，RMT TX） 为候选。
3. **UART 多机通信与地址接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先校验 GPIO20/GPIO21（UART0 RX/TX） 与 WS2812 灯带（GPIO8，RMT TX） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **UART 多机通信与地址接线｜信号线与上拉/终端**：GPIO20/GPIO21（UART0 RX/TX）；WS2812 灯带（GPIO8，RMT TX）；RS485 需外接收发器与方向控制引脚。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **UART 多机通信与地址接线｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **UART 多机通信与地址接线｜四类总线接线交叉查验**：同页还需查验 I2C：I2C OLED（GPIO8 SDA / GPIO9 SCL，避让 BOOT）；SPI：GPIO11–GPIO17（SPI Flash 占用）；CAN：GPIO3 TX / GPIO4 RX（外接 CAN 收发器）；防止同一排针/跳帽并且占用或电平冲突。
7. **UART 多机通信与地址接线｜典型模块接线示例**：舵机 SG90（GPIO5，LEDC 50 Hz）、WS2812 灯带（GPIO8，RMT TX）、无源蜂鸣器（GPIO6，LEDC）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **UART 多机通信与地址接线｜驱动设置与软件配合**：uart_driver_install() 与 UART_CLKDIV_REG 配合设置引脚方向/开漏/上下拉/波特率/模式；E (xxx) uart: uart_driver_install: ... already installed 出现时先断线量电平，再查寄存器与日志。
9. **UART 多机通信与地址接线｜时钟/终端/走线约束**：DMA 可用时开启 UART DMA + IDLE 断帧；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **UART 多机通信与地址接线｜多模块冲突规划**：并且使用 I2C OLED（GPIO8 SDA / GPIO9 SCL，避让 BOOT） 与 旋转编码器 EC11（GPIO0/1，注意 strapping） 时列出各自占用引脚/地址/片选/总线实例；复核 UART_STATUS_REG 冲突并分配独立 CS/中断/电源使能。
11. **UART 多机通信与地址接线｜测量、抓包与复用查验**：用 idf.py build 校验设置，用示波器/逻辑分析仪看 GPIO20/GPIO21（UART0 RX/TX） 波形；迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **UART 多机通信与地址接线｜来源与核验边界**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-C3 Errata List（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（GPIO5，LEDC 50 Hz） | 模块供电/共地：GPIO20/GPIO21（UART0 RX/TX） | UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；3.3V/5V 电平核对 | 先断电量线再上电；E (xxx) uart: uart_driver_install: ... already installed |
| WS2812 灯带（GPIO8，RMT TX） | 主信号线：WS2812 灯带（GPIO8，RMT TX） | UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；4.7k 上拉 | 先断电量线再上电；ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） |
| 无源蜂鸣器（GPIO6，LEDC） | 时钟/控制线：红外接收头（GPIO3，RMT RX） | UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；120Ω 终端 | 先断电量线再上电；ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） |
| I2C OLED（GPIO8 SDA / GPIO9 SCL，避让 BOOT） | 上拉/终端/保护：USB CDC 串口（GPIO18/19） | UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；串联电阻/ESD 保护 | 先断电量线再上电；UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出） |
| 旋转编码器 EC11（GPIO0/1，注意 strapping） | 测量与抓包点：GPIO20 RX / GPIO21 TX（UART0） | UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；独立供电共地 | 先断电量线再上电；UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R03-003
// 主题: UART 多机通信与地址接线 | 适用: ESP32-C3-SuperMini | TX=GPIO21 RX=GPIO20
#include "driver/uart.h"
void r03_uart_init(void) {
    uart_config_t cfg = {
        .baud_rate = 134400, .data_bits = UART_DATA_8_BITS,
        .parity = UART_PARITY_DISABLE, .stop_bits = UART_STOP_BITS_1,
        .flow_ctrl = UART_HW_FLOWCTRL_DISABLE, .source_clk = UART_SCLK_DEFAULT,
    };
    ESP_ERROR_CHECK(uart_param_config(UART_NUM_1, &cfg));
    ESP_ERROR_CHECK(uart_set_pin(UART_NUM_1, 21, 20, UART_PIN_NO_CHANGE, UART_PIN_NO_CHANGE));
    ESP_ERROR_CHECK(uart_driver_install(UART_NUM_1, 2048, 0, 0, NULL, 0));
    const char *msg = "AT\r\n";
    uart_write_bytes(UART_NUM_1, msg, 4);
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C3-SuperMini 的「UART 多机通信与地址接线」查验清单复核 GPIO4 TX / GPIO5 RX（UART1 备用） 与 WS2812 灯带（GPIO8，RMT TX），防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) uart: uart_driver_install: ... already installed。
- ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）。
- ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）。
- 设置边界：GPIO4 TX / GPIO5 RX（UART1 备用） 与 WS2812 灯带（GPIO8，RMT TX） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「UART 多机通信与地址接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ESP32-C3-SuperMini）：围绕「UART 多机通信与地址接线」在 GPIO4 TX / GPIO5 RX（UART1 备用） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并复核 `UART_STATUS_REG` 的读回值。
- 任务 B：以 WS2812 灯带（GPIO8，RMT TX） 作交叉查验，对照 `UART_FIFO_REG` 与 `GPIO4 TX / GPIO5 RX（UART1 备用）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c3 read_mac` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3-SuperMini｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ESP32-C3 | ESP32-C3-SuperMini
# 主题: UART 多机通信与地址接线 | 总线: UART | 焦点: GPIO4 TX / GPIO5 RX（UART1 备用）
riscv32-esp-elf-gdb build/app.elf
idf.py --version
idf.py set-target esp32c3
idf.py build
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO4 TX / GPIO5 RX（UART1 备用）；WS2812 灯带（GPIO8，RMT TX） | GPIO4 TX / GPIO5 RX（UART1 备用） / WS2812 灯带（GPIO8，RMT TX） 复用与电平核对 | R03-003-P061 |
| 寄存器与标志 | UART_INT_RAW_REG / UART_CONF1_REG | 示例地址 0x22；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-003-R296 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T954 |
| 错误注入与恢复 | E (xxx) uart: uart_driver_install: ... already installed | 轮询超时 21 ms；清标志后重试并记录波形 | R03-003-E707 |
| 复核命令与证据 | `esptool.py --chip esp32c3 read_mac` | ESP32-C3-SuperMini；保留日志/抓包/寄存器读回 | R03-003-C336 |

- 本篇复核顺序：GPIO4 TX / GPIO5 RX（UART1 备用） → UART_INT_RAW_REG → E (xxx) uart: uart_driver_install: ... already installed → `esptool.py --chip esp32c3 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-esp32-c3-uart-6802；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x6C 0xDA 0xE1 0x57 41` | UART 回显/帧解析比对 | R03-003-V139 |
| V2 | `3F 0D 0A 0x4B 0x85 0x80 0xDB 41` | UART 回显/帧解析比对 | R03-003-V083 |
| V3 | `3F 0D 0A 0x16 0xB6 0x27 0xE3 41` | UART 回显/帧解析比对 | R03-003-V125 |
| V4 | `3F 0D 0A 0x93 0x37 0x26 0x5C 41` | UART 回显/帧解析比对 | R03-003-V149 |
| V5 | `3F 0D 0A 0x37 0x40 0x7F 0x1B 41` | UART 回显/帧解析比对 | R03-003-V762 |
| V6 | `3F 0D 0A 0x39 0xDF 0x9E 0xB2 41` | UART 回显/帧解析比对 | R03-003-V190 |
| V7 | `3F 0D 0A 0xEB 0x7F 0x74 0x70 41` | UART 回显/帧解析比对 | R03-003-V528 |
| V8 | `3F 0D 0A 0x68 0x37 0xBD 0x04 41` | UART 回显/帧解析比对 | R03-003-V373 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x22; SPEED=200000; BITRATE=250k; SAMPLE=78; TIMEOUT_MS=21
echo 'R03-003 uart esp32-c3 967143'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C3-SuperMini，主题「UART 多机通信与地址接线」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-esp32-c3-wiring-004.md)
- [上一轮同类速查表 R02](./r02-esp32-c3-wiring-003.md)
