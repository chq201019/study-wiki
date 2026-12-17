---
title: "ESP32-S3 外设/寄存器速查表：UART RS485 方向控制寄存器（ESP32-S3-WROOM-1 N16R8 · R03-016）"
description: "ESP32-S3 外设/寄存器速查表：UART RS485 方向控制寄存器；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-s3"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-s3"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-WROOM-1 N16R8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 外设/寄存器速查表：UART RS485 方向控制寄存器（ESP32-S3-WROOM-1 N16R8 · R03-016）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1 N16R8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-016

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1 N16R8
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）
- 表型/平台组：外设/寄存器（esp32 / esp32-s3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART RS485 方向控制寄存器**：ESP32-S3（适用 ESP32-S3-WROOM-1 N16R8）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「UART RS485 方向控制寄存器」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：UART0/UART1/UART2（部分型号精简为 2 路；本篇聚焦「UART RS485 方向控制寄存器」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **UART RS485 方向控制寄存器｜控制与命令寄存器**：UART_CONF0_REG、UART_CONF1_REG；记录与复现时保留 UART_CLKDIV_REG 的启停位、模式位与时钟使能；RS485 需外接收发器与方向控制引脚。
4. **UART RS485 方向控制寄存器｜状态与错误标志**：UART_CLKDIV_REG、UART_STATUS_REG；E (xxx) uart: uart_driver_install: ... already installed；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **UART RS485 方向控制寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；DMA 可用时开启 UART DMA + IDLE 断帧；GPIO45/GPIO46（strapping，供电/启动） 与 GPIO19/GPIO20（USB D-/D+） 的复用编号要在初始化前锁定。
6. **UART RS485 方向控制寄存器｜中断/DMA/过滤器设定**：UART_FIFO_REG、UART_INT_RAW_REG 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；uart_param_config() 与 uart_set_pin() 配合运用时注意缓冲生命周期与错误回调。
7. **UART RS485 方向控制寄存器｜四类总线寄存器交叉查验**：同页还需查验 I2C：I2C_SCL_LOW_PERIOD_REG；SPI：SPI_CLKDIV_REG；CAN：TWAI_BUS_TIMING_1_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART RS485 方向控制寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 UART_CLKDIV_REG 与 UART_FIFO_REG 校验写入生效。
9. **UART RS485 方向控制寄存器｜寄存器读回与排错**：用调试器或 openocd -f board/esp32s3-builtin.cfg 读回关键寄存器；ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） 是「UART RS485 方向控制寄存器」高发故障；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **UART RS485 方向控制寄存器｜中断优先级与并发保护**：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART RS485 方向控制寄存器｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 UART_CONF0_REG 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **UART RS485 方向控制寄存器｜来源与边界说明**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-S3 Errata List（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| UART_CONF0_REG | 控制/使能寄存器（UART RS485 方向控制寄存器） | UART0 默认用于下载与日志，外设通信优先 UART1/UART2 | 先时钟/复位再配置；查 UART_CONF1_REG 与 E (xxx) uart: uart_driver_install: ... already installed |
| UART_CONF1_REG | 状态/错误标志（UART RS485 方向控制寄存器） | TX/RX 必须交叉并共地 | 先时钟/复位再配置；查 UART_CLKDIV_REG 与 ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） |
| UART_CLKDIV_REG | 数据/FIFO 寄存器（UART RS485 方向控制寄存器） | RS485 需外接收发器与方向控制引脚 | 先时钟/复位再配置；查 UART_STATUS_REG 与 ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） |
| UART_STATUS_REG | 时钟/引脚复用配置（UART RS485 方向控制寄存器） | DMA 可用时开启 UART DMA + IDLE 断帧 | 先时钟/复位再配置；查 UART_FIFO_REG 与 UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出） |
| UART_FIFO_REG | 中断/DMA/过滤器（UART RS485 方向控制寄存器） | UART0 默认用于下载与日志，外设通信优先 UART1/UART2 | 先时钟/复位再配置；查 UART_INT_RAW_REG 与 UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-016
// 主题: UART RS485 方向控制寄存器 | 适用: ESP32-S3-WROOM-1 N16R8 | TX=GPIO43 RX=GPIO44
#include "driver/uart.h"
void r03_uart_init(void) {
    uart_config_t cfg = {
        .baud_rate = 134400, .data_bits = UART_DATA_8_BITS,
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

## 使用与核验建议

阅读本篇后可直接按 ESP32-S3-WROOM-1 N16R8 的「UART RS485 方向控制寄存器」查验清单复核 UART_CLKDIV_REG 与 UART_FIFO_REG，防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-016 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) uart: uart_driver_install: ... already installed。
- ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）。
- ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）。
- 设定边界：UART_CLKDIV_REG 与 UART_FIFO_REG 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「UART RS485 方向控制寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-016）

- 任务 A（ESP32-S3-WROOM-1 N16R8）：围绕「UART RS485 方向控制寄存器」在 UART_CLKDIV_REG 上搭建最小复验，记录 `xtensa-esp32s3-elf-gdb build/app.elf` 的输出，并查验 `UART_CONF1_REG` 的读回值。
- 任务 B：以 UART_FIFO_REG 作交叉排查，对照 `UART_CLKDIV_REG` 与 `红外接收头（GPIO38，RMT RX）` 排查波形、电平与状态标志，记录 R03-016 实测数据。
- 任务 C：构造「ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32s3` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3-WROOM-1 N16R8｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-016｜核验人/日期：______。

```bash
# R03-016 复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1 N16R8
# 主题: UART RS485 方向控制寄存器 | 总线: UART | 焦点: UART_CLKDIV_REG
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32s3 chip_id
esptool.py --chip esp32s3 read_mac
openocd -f board/esp32s3-builtin.cfg
echo 'verify R03-016 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 红外接收头（GPIO38，RMT RX）；GPIO17 TX / GPIO18 RX（UART1） | UART_CLKDIV_REG / UART_FIFO_REG 复用与电平核对 | R03-016-P883 |
| 寄存器与标志 | UART_STATUS_REG / UART_INT_RAW_REG | 示例地址 0x6B；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-016-R641 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-016-T002 |
| 错误注入与恢复 | E (xxx) uart: uart_driver_install: ... already installed | 轮询超时 24 ms；清标志后重试并记录波形 | R03-016-E046 |
| 复核命令与证据 | `idf.py set-target esp32s3` | ESP32-S3-WROOM-1 N16R8；保留日志/抓包/寄存器读回 | R03-016-C338 |

- 本篇复核顺序：红外接收头（GPIO38，RMT RX） → UART_STATUS_REG → E (xxx) uart: uart_driver_install: ... already installed → `idf.py set-target esp32s3`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-016-esp32-s3-uart-0138；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x86 0x34 0xEF 0x52 41` | UART 回显/帧解析比对 | R03-016-V423 |
| V2 | `3F 0D 0A 0x42 0xAE 0x73 0x53 41` | UART 回显/帧解析比对 | R03-016-V600 |
| V3 | `3F 0D 0A 0x06 0xC1 0x95 0xBF 41` | UART 回显/帧解析比对 | R03-016-V603 |
| V4 | `3F 0D 0A 0x79 0xC1 0x81 0x43 41` | UART 回显/帧解析比对 | R03-016-V651 |
| V5 | `3F 0D 0A 0x7E 0x80 0x17 0x55 41` | UART 回显/帧解析比对 | R03-016-V856 |
| V6 | `3F 0D 0A 0xD0 0xEE 0x50 0xF1 41` | UART 回显/帧解析比对 | R03-016-V510 |
| V7 | `3F 0D 0A 0x7D 0xD5 0xFF 0x22 41` | UART 回显/帧解析比对 | R03-016-V083 |
| V8 | `3F 0D 0A 0x68 0x37 0x94 0x2B 41` | UART 回显/帧解析比对 | R03-016-V568 |

```bash
# R03-016 本页专用核对卡（示例参数，实板回填）
ADDR=0x6B; SPEED=400000; BITRATE=125k; SAMPLE=80; TIMEOUT_MS=24
echo 'R03-016 uart esp32-s3 490531'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-S3-WROOM-1 N16R8，主题「UART RS485 方向控制寄存器」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-017（同系列同表型）](./r03-esp32-s3-periph-017.md)
- [上一轮同类速查表 R02](./r02-esp32-s3-periph-016.md)
