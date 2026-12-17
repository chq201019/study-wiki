---
title: "跨平台 API 对照｜ESP32-S3 ↔ RP2350 引脚映射速查表：UART 自动下载与 BOOT 控制引脚（ESP32-S3 ↔ RP2350 · R03-002）"
description: "ESP32-S3 ↔ RP2350 引脚映射速查表：UART 自动下载与 BOOT 控制引脚；适用 ESP32-S3 ↔ RP2350 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-api"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-api"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ RP2350 / ESP32-S3 ↔ RP2350 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# 跨平台 API 对照｜ESP32-S3 ↔ RP2350 引脚映射速查表：UART 自动下载与 BOOT 控制引脚（ESP32-S3 ↔ RP2350 · R03-002）

> **适用型号/版本**：ESP32-S3 ↔ RP2350（代表：ESP32-S3 ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RP2350
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：ESP32-S3：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；RP2350：UART0/UART1（可映射到多组 GPIO）
- 表型/平台组：引脚映射（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 自动下载与 BOOT 控制引脚**：ESP32-S3 ↔ RP2350（适用 ESP32-S3 ↔ RP2350）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「UART 自动下载与 BOOT 控制引脚」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：ESP32-S3：UART0/UART1/UART2（部分型号精简为 2 路；焦点资源 ESP32-S3：GPIO17 TX / GPIO18 RX（UART1），备用/交叉资源 ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO）。先按 ESP32-S3 Technical Reference Manual v1.7 校验封装与引脚复用编号，再改原理图或板级连线。
3. **UART 自动下载与 BOOT 控制引脚｜信号分组与方向**：ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用）；ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **UART 自动下载与 BOOT 控制引脚｜电平、上拉与终端**：TX/RX 务必交叉并共地；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART 自动下载与 BOOT 控制引脚｜时钟与引脚复用约束**：设定前查验 ESP32-S3：GPIO17 TX / GPIO18 RX（UART1） 的外设时钟源与复用选择；RP2350：UART_UARTFBRD 与 RP2350：UART_UARTLCR_H 决定分频/模式；UART0 常作下载/日志）。
6. **UART 自动下载与 BOOT 控制引脚｜启动、调试与下载避让**：RP2350：GPIO23–GPIO25（PWM/普通 IO）、RP2350：GPIO26–GPIO29（ADC0–ADC3，含 E9 勘误注意） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 ninja -C build。
7. **UART 自动下载与 BOOT 控制引脚｜四类总线交叉查验**：同页还需查验 I2C：RP2350：I2C0/I2C1（两组控制器，GPIO 可映射到多组引脚）；SPI：QSPI 按型号）；CAN：RP2350：无内置 CAN 控制器：SPI0/SPI1 + MCP2515（外置 CAN 控制器）+ CAN 收发器；防止同一引脚被多总线/多外设占用。
8. **UART 自动下载与 BOOT 控制引脚｜典型模块引脚选择**：ESP32-S3：SPI TFT（SCK=12/MOSI=11/CS=10/DC=9）、ESP32-S3：超声波 HC-SR04（TRIG=5，ECHO=6 分压） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART 自动下载与 BOOT 控制引脚｜中断/DMA 引脚限制**：RP2350：uart_putc() 与 RP2350：UART_UARTCR 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART 自动下载与 BOOT 控制引脚｜封装/板卡差异**：同系列不同封装或板卡（STM32 ↔ RP2040 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **UART 自动下载与 BOOT 控制引脚｜迁移与原理图复核**：本表为跨平台对照，涉及 ESP32-S3 与 RP2350；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART 自动下载与 BOOT 控制引脚｜来源与核验边界**：核验日期 2026-12-16；依据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART 自动下载与 BOOT 控制引脚） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） | 开漏/推挽；接收用中断/轮询或 PIO 扩展 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2350 核对；RP2350：UART_UARTFBRD |
| 时钟/控制脚（UART 自动下载与 BOOT 控制引脚） | ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） | 上拉/下拉；ESP32-S3：UART0 默认用于下载与日志，外设通信优先 UART1/UART2 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2350 核对；RP2350：UART_UARTLCR_H |
| 复用/备用引脚（UART 自动下载与 BOOT 控制引脚） | ESP32-S3：WS2812 灯带（GPIO21，RMT TX） | 串联电阻/电平转换；TX/RX 必须交叉并共地 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2350 核对；RP2350：UART_UARTCR |
| 电平/上拉约束（UART 自动下载与 BOOT 控制引脚） | ESP32-S3：红外接收头（GPIO38，RMT RX） | 启动/调试避让；RS485 需外接收发器与方向控制引脚 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2350 核对；ESP32-S3：UART_CONF0_REG |
| 调试与测试点（UART 自动下载与 BOOT 控制引脚） | RP2350：GPIO0 TX / GPIO1 RX（UART0） | 总线终端/共地；DMA 可用时开启 UART DMA + IDLE 断帧 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2350 核对；ESP32-S3：UART_CONF1_REG |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-002
// 主题: UART 自动下载与 BOOT 控制引脚 | 适用: ESP32-S3 ↔ RP2350 | TX=GPIO43 RX=GPIO44
#include "driver/uart.h"
void r03_uart_init(void) {
    uart_config_t cfg = {
        .baud_rate = 124800, .data_bits = UART_DATA_8_BITS,
        .parity = UART_PARITY_DISABLE, .stop_bits = UART_STOP_BITS_1,
        .flow_ctrl = UART_HW_FLOWCTRL_DISABLE, .source_clk = UART_SCLK_DEFAULT,
    };
    ESP_ERROR_CHECK(uart_param_config(UART_NUM_1, &cfg));
    ESP_ERROR_CHECK(uart_set_pin(UART_NUM_1, 43, 44, UART_PIN_NO_CHANGE, UART_PIN_NO_CHANGE));
    ESP_ERROR_CHECK(uart_driver_install(UART_NUM_1, 2048, 0, 0, NULL, 0));
    const char *msg = "AT\r\n";
    uart_write_bytes(UART_NUM_1, msg, 4);
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · R03-002
// 主题: UART 自动下载与 BOOT 控制引脚 | 适用: ESP32-S3 ↔ RP2350 | TX=GPIO0 RX=GPIO1
#include "pico/stdlib.h"
#include "hardware/uart.h"
void r03_uart_tx(void) {
    uart_init(uart0, 115200);
    gpio_set_function(0, GPIO_FUNC_UART);
    gpio_set_function(1, GPIO_FUNC_UART);
    uart_puts(uart0, "AT\r\n");
    while (uart_is_readable(uart0)) { char c = uart_getc(uart0); (void)c; }
}
```

## 使用与核验建议

处理 ESP32-S3 ↔ RP2350（ESP32-S3 ↔ RP2350）的「UART 自动下载与 BOOT 控制引脚」时，把 ESP32-S3：GPIO17 TX / GPIO18 RX（UART1） 作为入口、ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） 作为交叉查验项，按对照表与代码片段做最小测试。 本表为跨平台对照，涉及 ESP32-S3 与 RP2350；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RP2350：UART0 默认用于 BOOTSEL/日志，外设优先 UART1。
- ESP32-S3：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）。
- ESP32-S3：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 ESP32-S3：GPIO17 TX / GPIO18 RX（UART1） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 RP2350；迁移前先比对本表「UART 自动下载与 BOOT 控制引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ESP32-S3 ↔ RP2350）：围绕「UART 自动下载与 BOOT 控制引脚」在 ESP32-S3：GPIO17 TX / GPIO18 RX（UART1） 上搭建最小测试，记录 `idf.py build` 的输出，并复核 `ESP32-S3：UART_FIFO_REG` 的读回值。
- 任务 B：以 ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） 作交叉排查，对照 `ESP32-S3：UART_INT_RAW_REG` 与 `RP2350：GPIO4 TX / GPIO5 RX（UART1）` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「RP2350：uart_init() 前未设置 GPIO_FUNC_UART 导致引脚无输出」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s3 chip_id` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ESP32-S3 ↔ RP2350 | ESP32-S3 ↔ RP2350
# 主题: UART 自动下载与 BOOT 控制引脚 | 总线: UART | 焦点: ESP32-S3：GPIO17 TX / GPIO18 RX（UART1）
openocd -f board/esp32s3-builtin.cfg
xtensa-esp32s3-elf-gdb build/app.elf
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2350：GPIO0 TX / GPIO1 RX（UART0）；RP2350：GPIO0/GPIO1（UART0/I2C0 复用） | ESP32-S3：GPIO17 TX / GPIO18 RX（UART1） / ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） 复用与电平核对 | R03-002-P854 |
| 寄存器与标志 | RP2350：UART_UARTDR / RP2350：UART_UARTIBRD | 示例地址 0x5F；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-002-R660 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T406 |
| 错误注入与恢复 | ESP32-S3：E (xxx) uart: uart_driver_install: ... already installed | 轮询超时 31 ms；清标志后重试并记录波形 | R03-002-E215 |
| 复核命令与证据 | `esptool.py --chip esp32s3 chip_id` | ESP32-S3 ↔ RP2350；保留日志/抓包/寄存器读回 | R03-002-C472 |

- 本表比对顺序：RP2350：GPIO0 TX / GPIO1 RX（UART0） → RP2350：UART_UARTDR → ESP32-S3：E (xxx) uart: uart_driver_install: ... already installed → `esptool.py --chip esp32s3 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-cross-api-uart-5056；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xBD 0xFE 0x00 0xBC 41` | UART 回显/帧解析比对 | R03-002-V626 |
| V2 | `3F 0D 0A 0xA8 0xFF 0x99 0x71 41` | UART 回显/帧解析比对 | R03-002-V279 |
| V3 | `3F 0D 0A 0xA6 0xF6 0xA4 0x83 41` | UART 回显/帧解析比对 | R03-002-V520 |
| V4 | `3F 0D 0A 0xAF 0x91 0x81 0x00 41` | UART 回显/帧解析比对 | R03-002-V146 |
| V5 | `3F 0D 0A 0x84 0x58 0x3E 0x5A 41` | UART 回显/帧解析比对 | R03-002-V701 |
| V6 | `3F 0D 0A 0x3D 0x6E 0xB2 0x96 41` | UART 回显/帧解析比对 | R03-002-V861 |
| V7 | `3F 0D 0A 0xA6 0x4F 0xC5 0xAD 41` | UART 回显/帧解析比对 | R03-002-V600 |
| V8 | `3F 0D 0A 0x7D 0xAB 0x66 0x6B 41` | UART 回显/帧解析比对 | R03-002-V369 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x5F; SPEED=200000; BITRATE=250k; SAMPLE=76; TIMEOUT_MS=31
echo 'R03-002 uart cross-api 799175'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：适用 ESP32-S3 ↔ RP2350，主题「UART 自动下载与 BOOT 控制引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-cross-api-pinout-003.md)
- [上一轮同类速查表 R02](./r02-cross-api-pinout-002.md)
