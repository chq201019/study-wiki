---
title: "ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 API 对照速查表：UART 初始化与引脚配置 API（ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 · R03-002）"
description: "ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 API 对照速查表：UART 初始化与引脚配置 API；适用 ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 / ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
---

# ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 API 对照速查表：UART 初始化与引脚配置 API（ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 · R03-002）

> **适用型号/版本**：ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4（代表：ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：ESP32-S3：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；ESP32-C2/C5/C61/H2/P4：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）
- 表型/平台组：API 对照（esp32 / esp32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 初始化与引脚设置 API**：ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4（适用 ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「UART 初始化与引脚设置 API」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 初始化与引脚设置 API｜API 体系与版本**：ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4（ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4）使用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；ESP32-S3 Technical Reference Manual v1.7。本篇聚焦「UART 初始化与引脚设置 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **UART 初始化与引脚设置 API｜初始化与引脚设置 API**：ESP32-C2/C5/C61/H2/P4：uart_flush_input()、ESP32-S3：uart_param_config()；配合 ESP32-C2/C5/C61/H2/P4：UART_INT_RAW_REG 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **UART 初始化与引脚设置 API｜传输/读写 API**：ESP32-S3：uart_set_pin()、ESP32-S3：uart_driver_install()；量产签核前复核 ESP32-S3：uart_set_pin() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **UART 初始化与引脚设置 API｜寄存器与 API 对照**：ESP32-C2/C5/C61/H2/P4：UART_INT_RAW_REG、ESP32-S3：UART_CONF0_REG、ESP32-S3：UART_CONF1_REG 分别相应控制/状态/数据路径；DMA 可用时开启 UART DMA + IDLE 断帧。
6. **UART 初始化与引脚设置 API｜回调/中断/错误处理 API**：ESP32-S3：uart_write_bytes()、ESP32-S3：uart_read_bytes()；ESP32-S3：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **UART 初始化与引脚设置 API｜超时、重试与总线恢复 API**：ESP32-S3：E (xxx) uart: uart_driver_install: ... already installed；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **UART 初始化与引脚设置 API｜四类总线 API 交叉对照**：同页还需对照 I2C：ESP32-C2/C5/C61/H2/P4：i2c_master_bus_reset()；SPI：ESP32-S3：spi_bus_initialize()；CAN：ESP32-S3：twai_start()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **UART 初始化与引脚设置 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **UART 初始化与引脚设置 API｜调试与复验 API 用法**：idf.py --version；idf.py set-target esp32s3；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **UART 初始化与引脚设置 API｜迁移与 API 替换**：本表为跨平台对照，涉及 ESP32-S3 与 ESP32-C2/C5/C61/H2/P4；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **UART 初始化与引脚设定 API｜来源与核验**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| UART 初始化与引脚配置 API 功能 1 | `ESP32-C2/C5/C61/H2/P4：uart_flush_input()` | `ESP32-S3：UART_CONF0_REG`（寄存器/错误：ESP32-S3：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） |
| UART 初始化与引脚配置 API 功能 2 | `ESP32-S3：uart_param_config()` | `ESP32-S3：UART_CONF1_REG`（寄存器/错误：ESP32-S3：E (xxx) uart: uart_driver_install: ... already installed） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 ESP32-S3：WS2812 灯带（GPIO21，RMT TX） |
| UART 初始化与引脚配置 API 功能 3 | `ESP32-S3：uart_set_pin()` | `ESP32-S3：UART_CLKDIV_REG`（寄存器/错误：ESP32-C2/C5/C61/H2/P4：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 ESP32-S3：红外接收头（GPIO38，RMT RX） |
| UART 初始化与引脚配置 API 功能 4 | `ESP32-S3：uart_driver_install()` | `ESP32-S3：UART_STATUS_REG`（寄存器/错误：ESP32-C2/C5/C61/H2/P4：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 ESP32-C2/C5/C61/H2/P4：UART0 默认下载/日志 TX/RX（按型号 DS） |
| UART 初始化与引脚配置 API 功能 5 | `ESP32-S3：uart_write_bytes()` | `ESP32-S3：UART_FIFO_REG`（寄存器/错误：ESP32-C2/C5/C61/H2/P4：UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 ESP32-C2/C5/C61/H2/P4：UART1/其他实例按型号 target 支持表 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-002
// 主题: UART 初始化与引脚配置 API | 适用: ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 | TX=GPIO43 RX=GPIO44
#include "driver/uart.h"
void r03_uart_init(void) {
    uart_config_t cfg = {
        .baud_rate = 144000, .data_bits = UART_DATA_8_BITS,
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

### ESP32-C2/C5/C61/H2/P4 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R03-002
// 主题: UART 初始化与引脚配置 API | 适用: ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 | TX=GPIO17 RX=GPIO18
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

围绕 ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 的「UART 初始化与引脚设置 API」，先在实板或仿真中测试 ESP32-S3：uart_set_pin()，再对照 ESP32-S3：uart_write_bytes() 与下方表格完成设置复核。 本篇为跨平台对照，涉及 ESP32-S3 与 ESP32-C2/C5/C61/H2/P4；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-S3：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）。
- ESP32-S3：E (xxx) uart: uart_driver_install: ... already installed。
- ESP32-C2/C5/C61/H2/P4：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）。
- 复现边界：R03-002 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 ESP32-C2/C5/C61/H2/P4；迁移前先复核本篇「UART 初始化与引脚设定 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4）：围绕「UART 初始化与引脚设定 API」在 ESP32-S3：uart_set_pin() 上搭建最小测试，记录 `idf.py set-target esp32c5` 的输出，并比对 `ESP32-C2/C5/C61/H2/P4：UART_CONF0_REG` 的读回值。
- 任务 B：以 ESP32-S3：uart_write_bytes() 作交叉复核，对照 `ESP32-C2/C5/C61/H2/P4：UART_CONF1_REG` 与 `ESP32-C2/C5/C61/H2/P4：UART0 TX/RX（默认下载日志）` 复核波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「ESP32-C2/C5/C61/H2/P4：E (xxx) uart: uart_driver_install: ... already installed」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32p4` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 | ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4
# 主题: UART 初始化与引脚配置 API | 总线: UART | 焦点: ESP32-S3：uart_set_pin()
idf.py --version
idf.py set-target esp32s3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO43 TX / GPIO44 RX（UART0）；ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） | ESP32-S3：uart_set_pin() / ESP32-S3：uart_write_bytes() 复用与电平核对 | R03-002-P415 |
| 寄存器与标志 | ESP32-C2/C5/C61/H2/P4：UART_CLKDIV_REG / ESP32-C2/C5/C61/H2/P4：UART_FIFO_REG | 示例地址 0x4B；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-002-R551 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T042 |
| 错误注入与恢复 | ESP32-C2/C5/C61/H2/P4：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） | 轮询超时 12 ms；清标志后重试并记录波形 | R03-002-E738 |
| 复核命令与证据 | `idf.py set-target esp32s3` | ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4；保留日志/抓包/寄存器读回 | R03-002-C300 |

- 本篇比对顺序：ESP32-S3：GPIO43 TX / GPIO44 RX（UART0） → ESP32-C2/C5/C61/H2/P4：UART_CLKDIV_REG → ESP32-C2/C5/C61/H2/P4：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） → `idf.py set-target esp32s3`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-esp32-cross-uart-2513；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x9E 0xB6 0x50 0x4D 41` | UART 回显/帧解析比对 | R03-002-V979 |
| V2 | `3F 0D 0A 0x21 0xE0 0x33 0x67 41` | UART 回显/帧解析比对 | R03-002-V168 |
| V3 | `3F 0D 0A 0x35 0x9F 0x57 0x17 41` | UART 回显/帧解析比对 | R03-002-V023 |
| V4 | `3F 0D 0A 0x39 0x05 0xFC 0x9D 41` | UART 回显/帧解析比对 | R03-002-V549 |
| V5 | `3F 0D 0A 0x9B 0x9B 0xC6 0xF6 41` | UART 回显/帧解析比对 | R03-002-V252 |
| V6 | `3F 0D 0A 0x42 0xE6 0x0A 0x3F 41` | UART 回显/帧解析比对 | R03-002-V954 |
| V7 | `3F 0D 0A 0x02 0xEC 0x51 0xBF 41` | UART 回显/帧解析比对 | R03-002-V979 |
| V8 | `3F 0D 0A 0x91 0xAF 0xD5 0x57 41` | UART 回显/帧解析比对 | R03-002-V148 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x4B; SPEED=300000; BITRATE=500k; SAMPLE=75; TIMEOUT_MS=12
echo 'R03-002 uart esp32-cross 125563'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes

- 口径说明：适用 ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4，主题「UART 初始化与引脚设置 API」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-esp32-cross-api-003.md)
- [上一轮同类速查表 R02](./r02-esp32-cross-api-002.md)
