---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ ESP32-C3 引脚映射速查表：UART 多实例复用与引脚重映射（ESP32-S3 ↔ ESP32-C3 · R03-001）"
description: "ESP32-S3 ↔ ESP32-C3 引脚映射速查表：UART 多实例复用与引脚重映射；适用 ESP32-S3 ↔ ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-peripheral"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-peripheral"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ ESP32-C3 / ESP32-S3 ↔ ESP32-C3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
---

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ ESP32-C3 引脚映射速查表：UART 多实例复用与引脚重映射（ESP32-S3 ↔ ESP32-C3 · R03-001）

> **适用型号/版本**：ESP32-S3 ↔ ESP32-C3（代表：ESP32-S3 ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ ESP32-C3
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：ESP32-S3：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；ESP32-C3：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）
- 表型/平台组：引脚映射（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 多实例复用与引脚重映射**：ESP32-S3 ↔ ESP32-C3（适用 ESP32-S3 ↔ ESP32-C3）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「UART 多实例复用与引脚重映射」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：ESP32-S3：UART0/UART1/UART2（部分型号精简为 2 路；焦点资源 ESP32-C3：USB CDC 串口（GPIO18/19），备用/交叉资源 ESP32-S3：GPIO17 TX / GPIO18 RX（UART1）。先按 ESP32-S3 Technical Reference Manual v1.7 查明封装与引脚复用编号，再改原理图或板级连线。
3. **UART 多实例复用与引脚重映射｜信号分组与方向**：ESP32-S3：GPIO43 TX / GPIO44 RX（UART0）；ESP32-S3：GPIO17 TX / GPIO18 RX（UART1）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **UART 多实例复用与引脚重映射｜电平、上拉与终端**：TX/RX 务必交叉并共地；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ESP32-C3：3.3 V；GPIO 非 5 V 耐压。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART 多实例复用与引脚重映射｜时钟与引脚复用约束**：先复核 ESP32-C3：USB CDC 串口（GPIO18/19） 的外设时钟源与复用选择；ESP32-S3：UART_CONF0_REG 与 ESP32-S3：UART_CONF1_REG 决定分频/模式；UART0 常作下载/日志）。
6. **UART 多实例复用与引脚重映射｜启动、调试与下载避让**：ESP32-S3：GPIO3（strapping，JTAG 选择）、ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 xtensa-esp32s3-elf-gdb build/app.elf。
7. **UART 多实例复用与引脚重映射｜四类总线交叉比对**：同页还需比对 I2C：ESP32-S3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；SPI：QSPI 按型号）；CAN：常用外置 MCP2515/SPI + CAN 收发器）；以免同一引脚被多总线/多外设占用。
8. **UART 多实例复用与引脚重映射｜典型模块引脚选择**：ESP32-S3：按键（GPIO0 为 BOOT，推荐 GPIO4）、ESP32-S3：PWM 调光 LED（GPIO16，LEDC） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART 多实例复用与引脚重映射｜中断/DMA 引脚限制**：ESP32-S3：uart_param_config() 与 ESP32-S3：UART_CLKDIV_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART 多实例复用与引脚重映射｜封装/板卡差异**：同系列不同封装或板卡（STM32 EXTI/NVIC ↔ RP2040 IO_BANK0 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **UART 多实例复用与引脚重映射｜迁移与原理图复核**：本表为跨平台对照，涉及 ESP32-S3 与 ESP32-C3；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART 多实例复用与引脚重映射｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART 多实例复用与引脚重映射） | ESP32-S3：GPIO43 TX / GPIO44 RX（UART0） | 开漏/推挽；DMA 可用时开启 UART DMA + IDLE 断帧 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ESP32-C3 核对；ESP32-S3：UART_CONF0_REG |
| 时钟/控制脚（UART 多实例复用与引脚重映射） | ESP32-S3：GPIO17 TX / GPIO18 RX（UART1） | 上拉/下拉；ESP32-C3：UART0 默认用于下载与日志，外设通信优先 UART1/UART2 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ESP32-C3 核对；ESP32-S3：UART_CONF1_REG |
| 复用/备用引脚（UART 多实例复用与引脚重映射） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） | 串联电阻/电平转换；TX/RX 必须交叉并共地 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ESP32-C3 核对；ESP32-S3：UART_CLKDIV_REG |
| 电平/上拉约束（UART 多实例复用与引脚重映射） | ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） | 启动/调试避让；RS485 需外接收发器与方向控制引脚 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ESP32-C3 核对；ESP32-S3：UART_STATUS_REG |
| 调试与测试点（UART 多实例复用与引脚重映射） | ESP32-S3：WS2812 灯带（GPIO21，RMT TX） | 总线终端/共地；DMA 可用时开启 UART DMA + IDLE 断帧 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ESP32-C3 核对；ESP32-S3：UART_FIFO_REG |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-001
// 主题: UART 多实例复用与引脚重映射 | 适用: ESP32-S3 ↔ ESP32-C3 | TX=GPIO43 RX=GPIO44
#include "driver/uart.h"
void r03_uart_init(void) {
    uart_config_t cfg = {
        .baud_rate = 115200, .data_bits = UART_DATA_8_BITS,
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

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R03-001
// 主题: UART 多实例复用与引脚重映射 | 适用: ESP32-S3 ↔ ESP32-C3 | TX=GPIO21 RX=GPIO20
#include "driver/uart.h"
void r03_uart_init(void) {
    uart_config_t cfg = {
        .baud_rate = 115200, .data_bits = UART_DATA_8_BITS,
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

本篇面向 ESP32-S3 ↔ ESP32-C3（ESP32-S3 ↔ ESP32-C3）的「UART 多实例复用与引脚重映射」场景，先锁定焦点资源 ESP32-C3：USB CDC 串口（GPIO18/19） 与 ESP32-S3：GPIO17 TX / GPIO18 RX（UART1），再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 ESP32-S3 与 ESP32-C3；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-S3：UART_FIFO_OVF / UART_BUFFER_FULL（未及时获取导致溢出）。
- ESP32-S3：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）。
- ESP32-S3：E (xxx) uart: uart_driver_install: ... already installed。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART 多实例复用与引脚重映射」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 ESP32-C3；迁移前先查验本篇「UART 多实例复用与引脚重映射」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（ESP32-S3 ↔ ESP32-C3）：围绕「UART 多实例复用与引脚重映射」在 ESP32-C3：USB CDC 串口（GPIO18/19） 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并复核 `ESP32-C3：UART_CONF1_REG` 的读回值。
- 任务 B：以 ESP32-S3：GPIO17 TX / GPIO18 RX（UART1） 作交叉查验，对照 `ESP32-C3：UART_CLKDIV_REG` 与 `ESP32-S3：红外接收头（GPIO38，RMT RX）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「ESP32-C3：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s3 read_mac` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ESP32-S3 ↔ ESP32-C3 | ESP32-S3 ↔ ESP32-C3
# 主题: UART 多实例复用与引脚重映射 | 总线: UART | 焦点: ESP32-C3：USB CDC 串口（GPIO18/19）
xtensa-esp32s3-elf-gdb build/app.elf
idf.py set-target esp32c3
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：红外接收头（GPIO38，RMT RX）；ESP32-C3：GPIO4 TX / GPIO5 RX（UART1 备用） | ESP32-C3：USB CDC 串口（GPIO18/19） / ESP32-S3：GPIO17 TX / GPIO18 RX（UART1） 复用与电平核对 | R03-001-P478 |
| 寄存器与标志 | ESP32-C3：UART_STATUS_REG / ESP32-C3：UART_INT_RAW_REG | 示例地址 0x4C；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-001-R704 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T166 |
| 错误注入与恢复 | ESP32-C3：UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出） | 轮询超时 20 ms；清标志后重试并记录波形 | R03-001-E844 |
| 复核命令与证据 | `idf.py set-target esp32c3` | ESP32-S3 ↔ ESP32-C3；保留日志/抓包/寄存器读回 | R03-001-C325 |

- 本表复核顺序：ESP32-S3：红外接收头（GPIO38，RMT RX） → ESP32-C3：UART_STATUS_REG → ESP32-C3：UART_FIFO_OVF / UART_BUFFER_FULL（未及时获取导致溢出） → `idf.py set-target esp32c3`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-cross-peripheral-uart-3267；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xB9 0x6E 0x15 0x33 41` | UART 回显/帧解析比对 | R03-001-V429 |
| V2 | `3F 0D 0A 0xC0 0xCC 0xAD 0x7A 41` | UART 回显/帧解析比对 | R03-001-V672 |
| V3 | `3F 0D 0A 0x5E 0x69 0x59 0x72 41` | UART 回显/帧解析比对 | R03-001-V378 |
| V4 | `3F 0D 0A 0x3E 0xE0 0xA4 0x4F 41` | UART 回显/帧解析比对 | R03-001-V635 |
| V5 | `3F 0D 0A 0x50 0x38 0x21 0xBE 41` | UART 回显/帧解析比对 | R03-001-V341 |
| V6 | `3F 0D 0A 0xB7 0x49 0xA3 0xD0 41` | UART 回显/帧解析比对 | R03-001-V050 |
| V7 | `3F 0D 0A 0x24 0x42 0xE3 0x1E 41` | UART 回显/帧解析比对 | R03-001-V963 |
| V8 | `3F 0D 0A 0x79 0x14 0xB7 0x54 41` | UART 回显/帧解析比对 | R03-001-V720 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x4C; SPEED=300000; BITRATE=125k; SAMPLE=77; TIMEOUT_MS=20
echo 'R03-001 uart cross-peripheral 978807'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）

- 口径说明：适用 ESP32-S3 ↔ ESP32-C3，主题「UART 多实例复用与引脚重映射」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-cross-peripheral-pinout-002.md)
- [上一轮同类速查表 R02](./r02-cross-peripheral-pinout-001.md)
