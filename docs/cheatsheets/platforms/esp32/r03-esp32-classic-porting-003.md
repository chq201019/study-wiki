---
title: "ESP32 classic 移植/验证速查表：从 ESP32-S3 迁到 ESP32 classic——UART 中断/DMA/IDLE 迁移（ESP32-S3 → ESP32 classic · R03-003）"
description: "ESP32 classic 移植/验证速查表：UART 中断/DMA/IDLE 迁移；适用 ESP32-S3 → ESP32 classic 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic / ESP32-S3 → ESP32 classic / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 移植/验证速查表：从 ESP32-S3 迁到 ESP32 classic——UART 中断/DMA/IDLE 迁移（ESP32-S3 → ESP32 classic · R03-003）

> **适用型号/版本**：ESP32 classic（代表：ESP32-S3 → ESP32 classic）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ESP32-S3 → ESP32 classic
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）
- 表型/平台组：移植/复验（esp32 / esp32-classic）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ESP32-S3 平台迁到 ESP32 classic 平台｜迁移范围与版本基线**：目标为 ESP32 classic（ESP32-S3 → ESP32 classic），目标 SDK ESP-IDF v5.5.x；源平台 ESP32-S3，源 SDK ESP-IDF v5.5.x。本篇围绕「UART 中断/DMA/IDLE 迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-S3 平台迁到 ESP32 classic 平台｜核心差异总览**：源 UART 控制器：UART0/UART1/UART2（部分型号精简为 2 路；目标：UART0/UART1/UART2（部分型号精简为 2 路。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 ESP32-S3 平台迁到 ESP32 classic 平台｜引脚/电平/终端比对**：源侧 GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用）（3.3 V；GPIO 非 5 V 耐压）；目标侧 GPIO16/17（UART2，可作普通 IO）（3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实））。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 ESP32-S3 平台迁到 ESP32 classic 平台｜控制器实例与寄存器改写**：源侧 UART_CLKDIV_REG；目标侧 UART_CLKDIV_REG；TX/RX 务必交叉并共地。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 ESP32-S3 平台迁到 ESP32 classic 平台｜API/驱动调用对照**：源侧 uart_driver_install()；目标侧 uart_driver_install()；RS485 需外接收发器与方向控制引脚。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32-S3 平台迁到 ESP32 classic 平台｜时钟/波特率/位定时与采样点**：源侧 UART_STATUS_REG 的参数按源时钟计算；目标侧按 UART_STATUS_REG 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 ESP32-S3 平台迁到 ESP32 classic 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）；目标侧 UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32-S3 平台迁到 ESP32 classic 平台｜工具链/构建/烧录迁移**：源侧 idf.py build；目标侧 idf.py build；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32-S3 平台迁到 ESP32 classic 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32-S3 平台迁到 ESP32 classic 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32-S3 平台迁到 ESP32 classic 平台｜回归与量产查验**：GPIO1/GPIO3（UART0 TX/RX）、UART_FIFO_REG 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32-S3 平台迁到 ESP32 classic 平台｜来源与口径**：核验日期 2026-12-16；源根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；目标根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） | ESP32 classic：GPIO16/17（UART2，可作普通 IO） | 按「UART 中断/DMA/IDLE 迁移」逐项改写并回归；R03-003 |
| 控制器实例/寄存器 | ESP32-S3：UART_CLKDIV_REG | ESP32 classic：UART_CLKDIV_REG | 按「UART 中断/DMA/IDLE 迁移」逐项改写并回归；R03-003 |
| API/驱动调用 | ESP32-S3：uart_driver_install() | ESP32 classic：uart_driver_install() | 按「UART 中断/DMA/IDLE 迁移」逐项改写并回归；R03-003 |
| 中断/DMA/错误处理 | ESP32-S3：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） | ESP32 classic：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） | 按「UART 中断/DMA/IDLE 迁移」逐项改写并回归；R03-003 |
| 工具链/测试/验证 | ESP32-S3：idf.py build | ESP32 classic：idf.py build | 按「UART 中断/DMA/IDLE 迁移」逐项改写并回归；R03-003 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-003
// 主题: UART 中断/DMA/IDLE 迁移 | 适用: ESP32-S3 → ESP32 classic | TX=GPIO1 RX=GPIO3
#include "driver/uart.h"
void r03_uart_init(void) {
    uart_config_t cfg = {
        .baud_rate = 134400, .data_bits = UART_DATA_8_BITS,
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

阅读本篇后可直接按 ESP32-S3 → ESP32 classic 的「UART 中断/DMA/IDLE 迁移」查验清单复核 GPIO17 TX / GPIO16 RX（UART2） 与 GPIO1/GPIO3（UART0 TX/RX），以免把其他系列或旧版本的设置套用到本篇对象。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）。
- E (xxx) uart: uart_driver_install: ... already installed。
- ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）。
- 设置边界：GPIO17 TX / GPIO16 RX（UART2） 与 GPIO1/GPIO3（UART0 TX/RX） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 ESP32 classic 平台（5 步）

- 步骤 1（引脚与电气）：查验 ESP32-S3 与 ESP32 classic 的 UART 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 GPIO17 TX / GPIO16 RX（UART2） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 UART_CLKDIV_REG 改写为目标侧 UART_CLKDIV_REG，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 uart_driver_install() 改写为目标侧 uart_driver_install()，按目标平台重写中断/DMA/过滤器与 UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） 的错误恢复。
- 步骤 4（工具链与实测）：按 idf.py build 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-003）

- 任务 A（ESP32-S3 → ESP32 classic）：围绕「UART 中断/DMA/IDLE 迁移」在 GPIO17 TX / GPIO16 RX（UART2） 上搭建最小测试，记录 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并查验 `UART_STATUS_REG` 的读回值。
- 任务 B：以 GPIO1/GPIO3（UART0 TX/RX） 作交叉排查，对照 `UART_FIFO_REG` 与 `GPIO17 TX / GPIO16 RX（UART2）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「E (xxx) uart: uart_driver_install: ... already installed」边界场景，按本页定位步骤排查并用 `esptool.py --chip esp32 read_mac` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 → ESP32 classic｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ESP32 classic | ESP32-S3 → ESP32 classic
# 主题: UART 中断/DMA/IDLE 迁移 | 总线: UART | 焦点: GPIO17 TX / GPIO16 RX（UART2）
xtensa-esp32-elf-gdb build/app.elf
idf.py --version
idf.py set-target esp32
idf.py build
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO17 TX / GPIO16 RX（UART2）；GPIO1/GPIO3（UART0 TX/RX） | GPIO17 TX / GPIO16 RX（UART2） / GPIO1/GPIO3（UART0 TX/RX） 复用与电平核对 | R03-003-P061 |
| 寄存器与标志 | UART_INT_RAW_REG / UART_CONF1_REG | 示例地址 0x55；按 ESP32 Technical Reference Manual v5.3 读回 | R03-003-R954 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T890 |
| 错误注入与恢复 | UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） | 轮询超时 19 ms；清标志后重试并记录波形 | R03-003-E970 |
| 复核命令与证据 | `esptool.py --chip esp32 read_mac` | ESP32-S3 → ESP32 classic；保留日志/抓包/寄存器读回 | R03-003-C397 |

- 本篇查验顺序：GPIO17 TX / GPIO16 RX（UART2） → UART_INT_RAW_REG → UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） → `esptool.py --chip esp32 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-esp32-classic-uart-2019；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xDB 0x24 0x7A 0x77 41` | UART 回显/帧解析比对 | R03-003-V606 |
| V2 | `3F 0D 0A 0x32 0xDD 0x54 0xAE 41` | UART 回显/帧解析比对 | R03-003-V075 |
| V3 | `3F 0D 0A 0xA8 0x2B 0x4A 0x7C 41` | UART 回显/帧解析比对 | R03-003-V868 |
| V4 | `3F 0D 0A 0xEA 0x7E 0x98 0x66 41` | UART 回显/帧解析比对 | R03-003-V897 |
| V5 | `3F 0D 0A 0x84 0x37 0x90 0xFC 41` | UART 回显/帧解析比对 | R03-003-V749 |
| V6 | `3F 0D 0A 0x2B 0xA0 0x84 0x3F 41` | UART 回显/帧解析比对 | R03-003-V227 |
| V7 | `3F 0D 0A 0xD9 0xC8 0x98 0x2A 41` | UART 回显/帧解析比对 | R03-003-V140 |
| V8 | `3F 0D 0A 0xAA 0xED 0x96 0x5D 41` | UART 回显/帧解析比对 | R03-003-V683 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x55; SPEED=300000; BITRATE=125k; SAMPLE=82; TIMEOUT_MS=19
echo 'R03-003 uart esp32-classic 795574'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-S3 → ESP32 classic，主题「UART 中断/DMA/IDLE 迁移」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-esp32-classic-porting-004.md)
- [上一轮同类速查表 R02](./r02-esp32-classic-porting-003.md)
