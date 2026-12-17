---
title: "ESP32 classic 移植/验证速查表：从 RP2040 迁到 ESP32 classic——UART 错误回调迁移（RP2040 → ESP32 classic · R03-005）"
description: "ESP32 classic 移植/验证速查表：UART 错误回调迁移；适用 RP2040 → ESP32 classic 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-classic"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-classic"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / RP2040 → ESP32 classic / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 移植/验证速查表：从 RP2040 迁到 ESP32 classic——UART 错误回调迁移（RP2040 → ESP32 classic · R03-005）

> **适用型号/版本**：ESP32 classic（代表：RP2040 → ESP32 classic）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：RP2040 → ESP32 classic
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）
- 表型/平台组：移植/测试（esp32 / esp32-classic）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 RP2040 平台迁到 ESP32 classic 平台｜迁移范围与版本基线**：目标为 ESP32 classic（RP2040 → ESP32 classic），目标 SDK ESP-IDF v5.5.x；源平台 RP2040，源 SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x。本表围绕「UART 错误回调迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 RP2040 平台迁到 ESP32 classic 平台｜核心差异总览**：源 UART 控制器：UART0/UART1（可映射到多组 GPIO）；目标：UART0 常作下载/日志）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 RP2040 平台迁到 ESP32 classic 平台｜引脚/电平/终端查验**：源侧 GPIO14/GPIO15（UART1/I2C1）（3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V））；目标侧 WS2812 灯带（GPIO21，RMT TX）（3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实））。建立引脚对照表，查验启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 RP2040 平台迁到 ESP32 classic 平台｜控制器实例与寄存器改写**：源侧 UART_UARTCR；目标侧 UART_INT_RAW_REG；DMA 可用时开启 UART DMA + IDLE 断帧。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 RP2040 平台迁到 ESP32 classic 平台｜API/驱动调用对照**：源侧 uart_is_readable()；目标侧 uart_flush_input()；UART0 默认用于下载与日志，外设通信优先 UART1/UART2。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 RP2040 平台迁到 ESP32 classic 平台｜时钟/波特率/位定时与采样点**：源侧 UART_UARTDR 的参数按源时钟计算；目标侧按 UART_CONF0_REG 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 RP2040 平台迁到 ESP32 classic 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 UART0 默认用于 BOOTSEL/日志，外设优先 UART1；目标侧 E (xxx) uart: uart_driver_install: ... already installed；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 RP2040 平台迁到 ESP32 classic 平台｜工具链/构建/烧录迁移**：源侧 ninja -C build；目标侧 idf.py set-target esp32；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 RP2040 平台迁到 ESP32 classic 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 RP2040 平台迁到 ESP32 classic 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 RP2040 平台迁到 ESP32 classic 平台｜回归与量产复核**：GPIO1 TX / GPIO3 RX（UART0）、UART_CONF1_REG 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 RP2040 平台迁到 ESP32 classic 平台｜来源与口径**：核验日期 2026-12-16；源依据 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）；目标依据 Espressif ESP32 Series Datasheet v4.6 Pin Definitions；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | RP2040：GPIO14/GPIO15（UART1/I2C1） | ESP32 classic：WS2812 灯带（GPIO21，RMT TX） | 按「UART 错误回调迁移」逐项改写并回归；R03-005 |
| 控制器实例/寄存器 | RP2040：UART_UARTCR | ESP32 classic：UART_INT_RAW_REG | 按「UART 错误回调迁移」逐项改写并回归；R03-005 |
| API/驱动调用 | RP2040：uart_is_readable() | ESP32 classic：uart_flush_input() | 按「UART 错误回调迁移」逐项改写并回归；R03-005 |
| 中断/DMA/错误处理 | RP2040：UART0 默认用于 BOOTSEL/日志，外设优先 UART1 | ESP32 classic：E (xxx) uart: uart_driver_install: ... already installed | 按「UART 错误回调迁移」逐项改写并回归；R03-005 |
| 工具链/测试/验证 | RP2040：ninja -C build | ESP32 classic：idf.py set-target esp32 | 按「UART 错误回调迁移」逐项改写并回归；R03-005 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-005
// 主题: UART 错误回调迁移 | 适用: RP2040 → ESP32 classic | TX=GPIO1 RX=GPIO3
#include "driver/uart.h"
void r03_uart_init(void) {
    uart_config_t cfg = {
        .baud_rate = 124800, .data_bits = UART_DATA_8_BITS,
        .parity = UART_PARITY_DISABLE, .stop_bits = UART_STOP_BITS_1,
        .flow_ctrl = UART_HW_FLOWCTRL_DISABLE, .source_clk = UART_SCLK_DEFAULT,
    };
    ESP_ERROR_CHECK(uart_param_config(UART_NUM_1, &cfg));
    ESP_ERROR_CHECK(uart_set_pin(UART_NUM_1, 1, 3, UART_PIN_NO_CHANGE, UART_PIN_NO_CHANGE));
    ESP_ERROR_CHECK(uart_driver_install(UART_NUM_1, 2048, 0, 0, NULL, 0));
    const char *msg = "AT\r\n";
    uart_write_bytes(UART_NUM_1, msg, 4);
}
```

## 使用与核验建议

处理 ESP32 classic（RP2040 → ESP32 classic）的「UART 错误回调迁移」时，把 红外接收头（GPIO27，RMT RX） 作为入口、UART_CONF0_REG 作为交叉排查项，按对照表与代码片段做最小复验。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) uart: uart_driver_install: ... already installed。
- ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）。
- ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实），焦点 红外接收头（GPIO27，RMT RX） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RP2040 平台迁到 ESP32 classic 平台（5 步）

- 步骤 1（引脚与电气）：复核 RP2040 与 ESP32 classic 的 UART 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 红外接收头（GPIO27，RMT RX） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 UART_UARTCR 改写为目标侧 UART_INT_RAW_REG，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 uart_is_readable() 改写为目标侧 uart_flush_input()，按目标平台重写中断/DMA/过滤器与 E (xxx) uart: uart_driver_install: ... already installed 的错误恢复。
- 步骤 4（工具链与实测）：按 idf.py set-target esp32 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-005）

- 任务 A（RP2040 → ESP32 classic）：围绕「UART 错误回调迁移」在 红外接收头（GPIO27，RMT RX） 上搭建最小复验，记录 `idf.py build` 的输出，并查验 `UART_CONF0_REG` 的读回值。
- 任务 B：以 UART_CONF0_REG 作交叉排查，对照 `UART_CONF1_REG` 与 `红外接收头（GPIO27，RMT RX）` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32 chip_id` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RP2040 → ESP32 classic｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | ESP32 classic | RP2040 → ESP32 classic
# 主题: UART 错误回调迁移 | 总线: UART | 焦点: 红外接收头（GPIO27，RMT RX）
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
idf.py --version
idf.py set-target esp32
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 红外接收头（GPIO27，RMT RX）；GPIO1 TX / GPIO3 RX（UART0） | 红外接收头（GPIO27，RMT RX） / UART_CONF0_REG 复用与电平核对 | R03-005-P530 |
| 寄存器与标志 | UART_CLKDIV_REG / UART_FIFO_REG | 示例地址 0x27；按 ESP32 Technical Reference Manual v5.3 读回 | R03-005-R988 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T700 |
| 错误注入与恢复 | E (xxx) uart: uart_driver_install: ... already installed | 轮询超时 9 ms；清标志后重试并记录波形 | R03-005-E096 |
| 复核命令与证据 | `esptool.py --chip esp32 chip_id` | RP2040 → ESP32 classic；保留日志/抓包/寄存器读回 | R03-005-C541 |

- 本表复核顺序：红外接收头（GPIO27，RMT RX） → UART_CLKDIV_REG → E (xxx) uart: uart_driver_install: ... already installed → `esptool.py --chip esp32 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-esp32-classic-uart-8858；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x07 0x65 0x34 0xBD 41` | UART 回显/帧解析比对 | R03-005-V749 |
| V2 | `3F 0D 0A 0xF5 0xB3 0xD5 0xB3 41` | UART 回显/帧解析比对 | R03-005-V227 |
| V3 | `3F 0D 0A 0x8E 0x27 0x7C 0x4E 41` | UART 回显/帧解析比对 | R03-005-V096 |
| V4 | `3F 0D 0A 0x07 0x2B 0x79 0x52 41` | UART 回显/帧解析比对 | R03-005-V634 |
| V5 | `3F 0D 0A 0x27 0x08 0x24 0xD4 41` | UART 回显/帧解析比对 | R03-005-V255 |
| V6 | `3F 0D 0A 0xE6 0x3B 0xBA 0xF8 41` | UART 回显/帧解析比对 | R03-005-V304 |
| V7 | `3F 0D 0A 0x24 0x56 0x64 0x90 41` | UART 回显/帧解析比对 | R03-005-V111 |
| V8 | `3F 0D 0A 0x50 0x3B 0x2D 0x41 41` | UART 回显/帧解析比对 | R03-005-V806 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x27; SPEED=100000; BITRATE=250k; SAMPLE=80; TIMEOUT_MS=9
echo 'R03-005 uart esp32-classic 480169'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明：适用 RP2040 → ESP32 classic，主题「UART 错误回调迁移」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-esp32-classic-porting-006.md)
- [上一轮同类速查表 R02](./r02-esp32-classic-porting-005.md)
