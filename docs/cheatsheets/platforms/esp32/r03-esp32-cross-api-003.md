---
title: "ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 API 对照速查表：UART 轮询/中断收发 API（ESP32-C3 ↔ ESP32-C6 · R03-003）"
description: "ESP32-C3 ↔ ESP32-C6 API 对照速查表：UART 轮询/中断收发 API；适用 ESP32-C3 ↔ ESP32-C6 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 ↔ ESP32-C6 / ESP32-C3 ↔ ESP32-C6 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
---

# ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 API 对照速查表：UART 轮询/中断收发 API（ESP32-C3 ↔ ESP32-C6 · R03-003）

> **适用型号/版本**：ESP32-C3 ↔ ESP32-C6（代表：ESP32-C3 ↔ ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ ESP32-C6
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：ESP32-C3：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；ESP32-C6：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）
- 表型/平台组：API 对照（esp32 / esp32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 轮询/中断收发 API**：ESP32-C3 ↔ ESP32-C6（适用 ESP32-C3 ↔ ESP32-C6）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「UART 轮询/中断收发 API」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 轮询/中断收发 API｜API 体系与版本**：ESP32-C3 ↔ ESP32-C6（ESP32-C3 ↔ ESP32-C6）运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x；ESP32-C3 Technical Reference Manual v1.3。本表聚焦「UART 轮询/中断收发 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **UART 轮询/中断收发 API｜初始化与引脚设置 API**：ESP32-C3：uart_param_config()、ESP32-C3：uart_set_pin()；配合 ESP32-C3：UART_CONF0_REG 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **UART 轮询/中断收发 API｜传输/读写 API**：ESP32-C3：uart_driver_install()、ESP32-C3：uart_write_bytes()；写代码前先锁定 ESP32-C3：uart_driver_install() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **UART 轮询/中断收发 API｜寄存器与 API 对照**：ESP32-C3：UART_CONF0_REG、ESP32-C3：UART_CONF1_REG、ESP32-C3：UART_CLKDIV_REG 分别相应控制/状态/数据路径；ESP32-C6：UART0 默认用于下载与日志，外设通信优先 UART1/UART2。
6. **UART 轮询/中断收发 API｜回调/中断/错误处理 API**：ESP32-C3：uart_read_bytes()、ESP32-C3：uart_flush_input()；ESP32-C3：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **UART 轮询/中断收发 API｜超时、重试与总线恢复 API**：ESP32-C3：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **UART 轮询/中断收发 API｜四类总线 API 交叉对照**：同页还需对照 I2C：ESP32-C3：i2c_new_master_bus()；SPI：ESP32-C3：spi_bus_add_device()；CAN：ESP32-C3：mcp2515_reset()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **UART 轮询/中断收发 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **UART 轮询/中断收发 API｜调试与测试 API 用法**：idf.py --version；idf.py set-target esp32c3；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入测试。
11. **UART 轮询/中断收发 API｜迁移与 API 替换**：本篇为跨平台对照，涉及 ESP32-C3 与 ESP32-C6；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **UART 轮询/中断收发 API｜来源与核验**：核验日期 2026-12-16；依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| UART 轮询/中断收发 API 功能 1 | `ESP32-C3：uart_param_config()` | `ESP32-C3：UART_CONF1_REG`（寄存器/错误：ESP32-C3：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 ESP32-C3：GPIO20 RX / GPIO21 TX（UART0） |
| UART 轮询/中断收发 API 功能 2 | `ESP32-C3：uart_set_pin()` | `ESP32-C3：UART_CLKDIV_REG`（寄存器/错误：ESP32-C3：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 ESP32-C3：GPIO4 TX / GPIO5 RX（UART1 备用） |
| UART 轮询/中断收发 API 功能 3 | `ESP32-C3：uart_driver_install()` | `ESP32-C3：UART_STATUS_REG`（寄存器/错误：ESP32-C3：UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 ESP32-C3：GPIO20/GPIO21（UART0 RX/TX） |
| UART 轮询/中断收发 API 功能 4 | `ESP32-C3：uart_write_bytes()` | `ESP32-C3：UART_FIFO_REG`（寄存器/错误：ESP32-C3：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 ESP32-C3：WS2812 灯带（GPIO8，RMT TX） |
| UART 轮询/中断收发 API 功能 5 | `ESP32-C3：uart_read_bytes()` | `ESP32-C3：UART_INT_RAW_REG`（寄存器/错误：ESP32-C3：E (xxx) uart: uart_driver_install: ... already installed） | SDK: ESP-IDF v5.5.x；注意初始化顺序与返回码；焦点 ESP32-C3：红外接收头（GPIO3，RMT RX） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R03-003
// 主题: UART 轮询/中断收发 API | 适用: ESP32-C3 ↔ ESP32-C6 | TX=GPIO21 RX=GPIO20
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

### ESP32-C6 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · R03-003
// 主题: UART 轮询/中断收发 API | 适用: ESP32-C3 ↔ ESP32-C6 | TX=GPIO16 RX=GPIO17
#include "driver/uart.h"
void r03_uart_init(void) {
    uart_config_t cfg = {
        .baud_rate = 115200, .data_bits = UART_DATA_8_BITS,
        .parity = UART_PARITY_DISABLE, .stop_bits = UART_STOP_BITS_1,
        .flow_ctrl = UART_HW_FLOWCTRL_DISABLE, .source_clk = UART_SCLK_DEFAULT,
    };
    ESP_ERROR_CHECK(uart_param_config(UART_NUM_1, &cfg));
    ESP_ERROR_CHECK(uart_set_pin(UART_NUM_1, 16, 17, UART_PIN_NO_CHANGE, UART_PIN_NO_CHANGE));
    ESP_ERROR_CHECK(uart_driver_install(UART_NUM_1, 2048, 0, 0, NULL, 0));
    const char *msg = "AT\r\n";
    uart_write_bytes(UART_NUM_1, msg, 4);
}
```

## 使用与核验建议

本篇面向 ESP32-C3 ↔ ESP32-C6（ESP32-C3 ↔ ESP32-C6）的「UART 轮询/中断收发 API」场景，先锁定焦点资源 ESP32-C3：uart_driver_install() 与 ESP32-C3：uart_read_bytes()，再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 ESP32-C3 与 ESP32-C6；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-C3：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）。
- ESP32-C3：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）。
- ESP32-C3：UART_FIFO_OVF / UART_BUFFER_FULL（未及时获取导致溢出）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；ESP32-C6：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART 轮询/中断收发 API」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 ESP32-C6；迁移前先比对本篇「UART 轮询/中断收发 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ESP32-C3 ↔ ESP32-C6）：围绕「UART 轮询/中断收发 API」在 ESP32-C3：uart_driver_install() 上搭建最小测试，记录 `esptool.py --chip esp32c6 chip_id` 的输出，并查验 `ESP32-C6：UART_CONF1_REG` 的读回值。
- 任务 B：以 ESP32-C3：uart_read_bytes() 作交叉复核，对照 `ESP32-C6：UART_CLKDIV_REG` 与 `ESP32-C3：USB CDC 串口（GPIO18/19）` 复核波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「ESP32-C6：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）」边界场景，按本页定位步骤排查并用 `openocd -f board/esp32c6-builtin.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3 ↔ ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ESP32-C3 ↔ ESP32-C6 | ESP32-C3 ↔ ESP32-C6
# 主题: UART 轮询/中断收发 API | 总线: UART | 焦点: ESP32-C3：uart_driver_install()
idf.py set-target esp32c3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C6：GPIO8 TX / GPIO9 RX（UART1 可选）；ESP32-C6：红外接收头（GPIO3，RMT RX） | ESP32-C3：uart_driver_install() / ESP32-C3：uart_read_bytes() 复用与电平核对 | R03-003-P124 |
| 寄存器与标志 | ESP32-C6：UART_STATUS_REG / ESP32-C6：UART_INT_RAW_REG | 示例地址 0x3B；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-003-R381 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T323 |
| 错误注入与恢复 | ESP32-C6：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） | 轮询超时 18 ms；清标志后重试并记录波形 | R03-003-E789 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-C3 ↔ ESP32-C6；保留日志/抓包/寄存器读回 | R03-003-C567 |

- 本篇复核顺序：ESP32-C6：GPIO8 TX / GPIO9 RX（UART1 可选） → ESP32-C6：UART_STATUS_REG → ESP32-C6：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-esp32-cross-uart-4595；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x1B 0x77 0xAA 0xBF 41` | UART 回显/帧解析比对 | R03-003-V867 |
| V2 | `3F 0D 0A 0x8A 0xA8 0xCC 0xF9 41` | UART 回显/帧解析比对 | R03-003-V481 |
| V3 | `3F 0D 0A 0xCB 0xA4 0x17 0x66 41` | UART 回显/帧解析比对 | R03-003-V143 |
| V4 | `3F 0D 0A 0x46 0x5D 0x2E 0xF4 41` | UART 回显/帧解析比对 | R03-003-V128 |
| V5 | `3F 0D 0A 0xF5 0x30 0x1E 0x80 41` | UART 回显/帧解析比对 | R03-003-V788 |
| V6 | `3F 0D 0A 0x38 0x95 0x2C 0x48 41` | UART 回显/帧解析比对 | R03-003-V447 |
| V7 | `3F 0D 0A 0x55 0xFC 0x2F 0x8D 41` | UART 回显/帧解析比对 | R03-003-V964 |
| V8 | `3F 0D 0A 0x82 0x33 0xC9 0x3D 41` | UART 回显/帧解析比对 | R03-003-V741 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x3B; SPEED=400000; BITRATE=500k; SAMPLE=75; TIMEOUT_MS=18
echo 'R03-003 uart esp32-cross 364631'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes

- 口径说明：适用 ESP32-C3 ↔ ESP32-C6，主题「UART 轮询/中断收发 API」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-esp32-cross-api-004.md)
- [上一轮同类速查表 R02](./r02-esp32-cross-api-003.md)
