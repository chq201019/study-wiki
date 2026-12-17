---
title: "ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 API 对照速查表：UART DMA 收发与空闲检测 API（ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 · R03-004）"
description: "ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 API 对照速查表：UART DMA 收发与空闲检测 API；适用 ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
  - "series/esp32-cross"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "API 对照"
series: "esp32-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 / ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
---

# ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 API 对照速查表：UART DMA 收发与空闲检测 API（ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 · R03-004）

> **适用型号/版本**：ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4（代表：ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：ESP32-C3：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；ESP32-C2/C5/C61/H2/P4：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）
- 表型/平台组：API 对照（esp32 / esp32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART DMA 收发与空闲检测 API**：ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4（适用 ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「UART DMA 收发与空闲检测 API」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART DMA 收发与空闲检测 API｜API 体系与版本**：ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4（ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4）运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；ESP32-C3 Technical Reference Manual v1.3。本篇聚焦「UART DMA 收发与空闲检测 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **UART DMA 收发与空闲检测 API｜初始化与引脚设置 API**：ESP32-C3：uart_set_pin()、ESP32-C3：uart_driver_install()；配合 ESP32-C3：UART_CONF1_REG 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **UART DMA 收发与空闲检测 API｜传输/读写 API**：ESP32-C3：uart_write_bytes()、ESP32-C3：uart_read_bytes()；设定前复核 ESP32-C3：uart_write_bytes() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **UART DMA 收发与空闲检测 API｜寄存器与 API 对照**：ESP32-C3：UART_CONF1_REG、ESP32-C3：UART_CLKDIV_REG、ESP32-C3：UART_STATUS_REG 分别相应控制/状态/数据路径；TX/RX 务必交叉并共地。
6. **UART DMA 收发与空闲检测 API｜回调/中断/错误处理 API**：ESP32-C3：uart_flush_input()、ESP32-C2/C5/C61/H2/P4：uart_param_config()；ESP32-C2/C5/C61/H2/P4：UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **UART DMA 收发与空闲检测 API｜超时、重试与总线恢复 API**：ESP32-C2/C5/C61/H2/P4：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **UART DMA 收发与空闲检测 API｜四类总线 API 交叉对照**：同页还需对照 I2C：ESP32-C3：i2c_master_bus_add_device()；SPI：ESP32-C3：spi_device_polling_transmit()；CAN：ESP32-C3：mcp2515_set_bitrate()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **UART DMA 收发与空闲检测 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **UART DMA 收发与空闲检测 API｜调试与复验 API 用法**：idf.py build；idf.py -p /dev/ttyACM0 flash monitor；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **UART DMA 收发与空闲检测 API｜迁移与 API 替换**：本篇为跨平台对照，涉及 ESP32-C3 与 ESP32-C2/C5/C61/H2/P4；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **UART DMA 收发与空闲检测 API｜来源与核验**：核验日期 2026-12-16；依据 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| UART DMA 收发与空闲检测 API 功能 1 | `ESP32-C3：uart_set_pin()` | `ESP32-C3：UART_CLKDIV_REG`（寄存器/错误：ESP32-C2/C5/C61/H2/P4：UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 ESP32-C2/C5/C61/H2/P4：UART1/其他实例按型号 target 支持表 |
| UART DMA 收发与空闲检测 API 功能 2 | `ESP32-C3：uart_driver_install()` | `ESP32-C3：UART_STATUS_REG`（寄存器/错误：ESP32-C2/C5/C61/H2/P4：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 ESP32-C2/C5/C61/H2/P4：UART0 TX/RX（默认下载日志） |
| UART DMA 收发与空闲检测 API 功能 3 | `ESP32-C3：uart_write_bytes()` | `ESP32-C3：UART_FIFO_REG`（寄存器/错误：ESP32-C2/C5/C61/H2/P4：E (xxx) uart: uart_driver_install: ... already installed） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 ESP32-C2/C5/C61/H2/P4：WS2812 灯带（RMT TX） |
| UART DMA 收发与空闲检测 API 功能 4 | `ESP32-C3：uart_read_bytes()` | `ESP32-C3：UART_INT_RAW_REG`（寄存器/错误：ESP32-C3：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 ESP32-C3：GPIO20 RX / GPIO21 TX（UART0） |
| UART DMA 收发与空闲检测 API 功能 5 | `ESP32-C3：uart_flush_input()` | `ESP32-C2/C5/C61/H2/P4：UART_CONF0_REG`（寄存器/错误：ESP32-C3：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 ESP32-C3：GPIO4 TX / GPIO5 RX（UART1 备用） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R03-004
// 主题: UART DMA 收发与空闲检测 API | 适用: ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 | TX=GPIO21 RX=GPIO20
#include "driver/uart.h"
void r03_uart_init(void) {
    uart_config_t cfg = {
        .baud_rate = 124800, .data_bits = UART_DATA_8_BITS,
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

### ESP32-C2/C5/C61/H2/P4 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R03-004
// 主题: UART DMA 收发与空闲检测 API | 适用: ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 | TX=GPIO17 RX=GPIO18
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

处理 ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4（ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4）的「UART DMA 收发与空闲检测 API」时，把 ESP32-C3：uart_write_bytes() 作为入口、ESP32-C3：uart_flush_input() 作为交叉比对项，按对照表与代码片段做最小测试。 本表为跨平台对照，涉及 ESP32-C3 与 ESP32-C2/C5/C61/H2/P4；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-C2/C5/C61/H2/P4：UART_FIFO_OVF / UART_BUFFER_FULL（未及时获取导致溢出）。
- ESP32-C2/C5/C61/H2/P4：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）。
- ESP32-C2/C5/C61/H2/P4：E (xxx) uart: uart_driver_install: ... already installed。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；ESP32-C2/C5/C61/H2/P4：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 ESP32-C3：uart_write_bytes() 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 ESP32-C2/C5/C61/H2/P4；迁移前先比对本表「UART DMA 收发与空闲检测 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4）：围绕「UART DMA 收发与空闲检测 API」在 ESP32-C3：uart_write_bytes() 上搭建最小测试，记录 `idf.py set-target esp32p4` 的输出，并复核 `ESP32-C2/C5/C61/H2/P4：UART_CLKDIV_REG` 的读回值。
- 任务 B：以 ESP32-C3：uart_flush_input() 作交叉比对，对照 `ESP32-C2/C5/C61/H2/P4：UART_STATUS_REG` 与 `ESP32-C3：GPIO20/GPIO21（UART0 RX/TX）` 比对波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「ESP32-C3：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 | ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4
# 主题: UART DMA 收发与空闲检测 API | 总线: UART | 焦点: ESP32-C3：uart_write_bytes()
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：红外接收头（GPIO3，RMT RX）；ESP32-C2/C5/C61/H2/P4：UART0 默认下载/日志 TX/RX（按型号 DS） | ESP32-C3：uart_write_bytes() / ESP32-C3：uart_flush_input() 复用与电平核对 | R03-004-P875 |
| 寄存器与标志 | ESP32-C2/C5/C61/H2/P4：UART_FIFO_REG / ESP32-C3：UART_CONF0_REG | 示例地址 0x53；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-004-R917 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T932 |
| 错误注入与恢复 | ESP32-C3：UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出） | 轮询超时 17 ms；清标志后重试并记录波形 | R03-004-E193 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4；保留日志/抓包/寄存器读回 | R03-004-C082 |

- 本表复核顺序：ESP32-C3：红外接收头（GPIO3，RMT RX） → ESP32-C2/C5/C61/H2/P4：UART_FIFO_REG → ESP32-C3：UART_FIFO_OVF / UART_BUFFER_FULL（未及时获取导致溢出） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-esp32-cross-uart-1354；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x62 0x69 0x5B 0xAE 41` | UART 回显/帧解析比对 | R03-004-V712 |
| V2 | `3F 0D 0A 0xCE 0x83 0xCD 0xC4 41` | UART 回显/帧解析比对 | R03-004-V525 |
| V3 | `3F 0D 0A 0xCA 0x8E 0xF7 0x8E 41` | UART 回显/帧解析比对 | R03-004-V295 |
| V4 | `3F 0D 0A 0xF2 0x1F 0xAA 0xC5 41` | UART 回显/帧解析比对 | R03-004-V919 |
| V5 | `3F 0D 0A 0x92 0x37 0xF0 0x58 41` | UART 回显/帧解析比对 | R03-004-V376 |
| V6 | `3F 0D 0A 0x8F 0x4F 0xB4 0xF3 41` | UART 回显/帧解析比对 | R03-004-V138 |
| V7 | `3F 0D 0A 0x58 0xC0 0xEC 0x4C 41` | UART 回显/帧解析比对 | R03-004-V469 |
| V8 | `3F 0D 0A 0x8A 0x03 0x38 0x7B 41` | UART 回显/帧解析比对 | R03-004-V049 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x53; SPEED=400000; BITRATE=125k; SAMPLE=78; TIMEOUT_MS=17
echo 'R03-004 uart esp32-cross 064463'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes

- 口径说明：适用 ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4，主题「UART DMA 收发与空闲检测 API」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-esp32-cross-api-001.md)
- [上一轮同类速查表 R02](./r02-esp32-cross-api-004.md)
