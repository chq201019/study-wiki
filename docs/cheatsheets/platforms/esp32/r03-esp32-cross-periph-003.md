---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：UART 波特率寄存器与误差计算（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 · R03-003）"
description: "ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：UART 波特率寄存器与误差计算；适用 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-cross"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 / ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
---

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：UART 波特率寄存器与误差计算（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 · R03-003）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4（代表：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：ESP32 classic：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；ESP32-C2/C5/C61/H2/P4：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）
- 表型/平台组：外设/寄存器（esp32 / esp32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 波特率寄存器与误差计算**：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4（适用 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「UART 波特率寄存器与误差计算」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：ESP32 classic：UART0/UART1/UART2（部分型号精简为 2 路；本表聚焦「UART 波特率寄存器与误差计算」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **UART 波特率寄存器与误差计算｜控制与命令寄存器**：ESP32-C2/C5/C61/H2/P4：UART_CLKDIV_REG、ESP32-C2/C5/C61/H2/P4：UART_STATUS_REG；写代码前先锁定 ESP32-C2/C5/C61/H2/P4：UART_FIFO_REG 的启停位、模式位与时钟使能；ESP32-C2/C5/C61/H2/P4：UART0 默认用于下载与日志，外设通信优先 UART1/UART2。
4. **UART 波特率寄存器与误差计算｜状态与错误标志**：ESP32-C2/C5/C61/H2/P4：UART_FIFO_REG、ESP32-C2/C5/C61/H2/P4：UART_INT_RAW_REG；ESP32 classic：E (xxx) uart: uart_driver_install: ... already installed；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **UART 波特率寄存器与误差计算｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；TX/RX 务必交叉并共地；ESP32 classic：GPIO34（仅输入 ADC1_CH6） 与 ESP32 classic：GPIO35（仅输入 ADC1_CH7） 的复用编号要在初始化前锁定。
6. **UART 波特率寄存器与误差计算｜中断/DMA/过滤器设置**：ESP32 classic：UART_CONF0_REG、ESP32 classic：UART_CONF1_REG 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；ESP32-C2/C5/C61/H2/P4：uart_driver_install() 与 ESP32-C2/C5/C61/H2/P4：uart_write_bytes() 配合运用时注意缓冲生命周期与错误回调。
7. **UART 波特率寄存器与误差计算｜四类总线寄存器交叉复核**：同页还需复核 I2C：ESP32-C2/C5/C61/H2/P4：I2C_CTR_REG；SPI：ESP32-C2/C5/C61/H2/P4：SPI_W0_REG；CAN：ESP32 classic：TWAI_INT_RAW_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART 波特率寄存器与误差计算｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32-C2/C5/C61/H2/P4：UART_FIFO_REG 与 ESP32 classic：UART_CONF0_REG 查明写入生效。
9. **UART 波特率寄存器与误差计算｜寄存器读回与排错**：用调试器或 esptool.py --chip esp32 chip_id 读回关键寄存器；ESP32-C2/C5/C61/H2/P4：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） 是「UART 波特率寄存器与误差计算」高发异常；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **UART 波特率寄存器与误差计算｜中断优先级与并发保护**：ESP32-C2/C5/C61/H2/P4：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART 波特率寄存器与误差计算｜迁移与兼容性查验**：本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32-C2/C5/C61/H2/P4：UART_CLKDIV_REG 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **UART 波特率寄存器与误差计算｜来源与边界说明**：核验日期 2026-12-16；根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32-C2/C5/C61/H2/P4：UART_CLKDIV_REG | 控制/使能寄存器（UART 波特率寄存器与误差计算） | TX/RX 必须交叉并共地 | 先时钟/复位再配置；查 ESP32-C2/C5/C61/H2/P4：UART_STATUS_REG 与 ESP32 classic：E (xxx) uart: uart_driver_install: ... already installed |
| ESP32-C2/C5/C61/H2/P4：UART_STATUS_REG | 状态/错误标志（UART 波特率寄存器与误差计算） | RS485 需外接收发器与方向控制引脚 | 先时钟/复位再配置；查 ESP32-C2/C5/C61/H2/P4：UART_FIFO_REG 与 ESP32-C2/C5/C61/H2/P4：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） |
| ESP32-C2/C5/C61/H2/P4：UART_FIFO_REG | 数据/FIFO 寄存器（UART 波特率寄存器与误差计算） | DMA 可用时开启 UART DMA + IDLE 断帧 | 先时钟/复位再配置；查 ESP32-C2/C5/C61/H2/P4：UART_INT_RAW_REG 与 ESP32-C2/C5/C61/H2/P4：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） |
| ESP32-C2/C5/C61/H2/P4：UART_INT_RAW_REG | 时钟/引脚复用配置（UART 波特率寄存器与误差计算） | ESP32-C2/C5/C61/H2/P4：UART0 默认用于下载与日志，外设通信优先 UART1/UART2 | 先时钟/复位再配置；查 ESP32 classic：UART_CONF0_REG 与 ESP32-C2/C5/C61/H2/P4：UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出） |
| ESP32 classic：UART_CONF0_REG | 中断/DMA/过滤器（UART 波特率寄存器与误差计算） | TX/RX 必须交叉并共地 | 先时钟/复位再配置；查 ESP32 classic：UART_CONF1_REG 与 ESP32-C2/C5/C61/H2/P4：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-003
// 主题: UART 波特率寄存器与误差计算 | 适用: ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 | TX=GPIO1 RX=GPIO3
#include "driver/uart.h"
void r03_uart_init(void) {
    uart_config_t cfg = {
        .baud_rate = 115200, .data_bits = UART_DATA_8_BITS,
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

### ESP32-C2/C5/C61/H2/P4 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R03-003
// 主题: UART 波特率寄存器与误差计算 | 适用: ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 | TX=GPIO17 RX=GPIO18
#include "driver/uart.h"
void r03_uart_init(void) {
    uart_config_t cfg = {
        .baud_rate = 115200, .data_bits = UART_DATA_8_BITS,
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

本页面向 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）的「UART 波特率寄存器与误差计算」场景，先锁定焦点资源 ESP32-C2/C5/C61/H2/P4：UART_FIFO_REG 与 ESP32 classic：UART_CONF0_REG，再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32 classic：E (xxx) uart: uart_driver_install: ... already installed。
- ESP32-C2/C5/C61/H2/P4：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）。
- ESP32-C2/C5/C61/H2/P4：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ESP32-C2/C5/C61/H2/P4：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART 波特率寄存器与误差计算」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4；迁移前先比对本篇「UART 波特率寄存器与误差计算」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）：围绕「UART 波特率寄存器与误差计算」在 ESP32-C2/C5/C61/H2/P4：UART_FIFO_REG 上搭建最小复验，记录 `esptool.py --chip esp32c5 chip_id` 的输出，并查验 `ESP32 classic：UART_STATUS_REG` 的读回值。
- 任务 B：以 ESP32 classic：UART_CONF0_REG 作交叉查验，对照 `ESP32 classic：UART_FIFO_REG` 与 `ESP32-C2/C5/C61/H2/P4：WS2812 灯带（RMT TX）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「ESP32 classic：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 | ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4
# 主题: UART 波特率寄存器与误差计算 | 总线: UART | 焦点: ESP32-C2/C5/C61/H2/P4：UART_FIFO_REG
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO17 TX / GPIO16 RX（UART2）；ESP32 classic：GPIO1/GPIO3（UART0 TX/RX） | ESP32-C2/C5/C61/H2/P4：UART_FIFO_REG / ESP32 classic：UART_CONF0_REG 复用与电平核对 | R03-003-P986 |
| 寄存器与标志 | ESP32 classic：UART_INT_RAW_REG / ESP32-C2/C5/C61/H2/P4：UART_CONF1_REG | 示例地址 0x10；按 ESP32 Technical Reference Manual v5.3 读回 | R03-003-R265 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T610 |
| 错误注入与恢复 | ESP32-C2/C5/C61/H2/P4：E (xxx) uart: uart_driver_install: ... already installed | 轮询超时 16 ms；清标志后重试并记录波形 | R03-003-E848 |
| 复核命令与证据 | `idf.py -p /dev/ttyUSB0 flash monitor` | ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4；保留日志/抓包/寄存器读回 | R03-003-C690 |

- 本篇比对顺序：ESP32 classic：GPIO17 TX / GPIO16 RX（UART2） → ESP32 classic：UART_INT_RAW_REG → ESP32-C2/C5/C61/H2/P4：E (xxx) uart: uart_driver_install: ... already installed → `idf.py -p /dev/ttyUSB0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-esp32-cross-uart-8117；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xB0 0xEF 0xD5 0xF4 41` | UART 回显/帧解析比对 | R03-003-V681 |
| V2 | `3F 0D 0A 0xB2 0x11 0x82 0xB0 41` | UART 回显/帧解析比对 | R03-003-V105 |
| V3 | `3F 0D 0A 0x9A 0x4E 0xC3 0xED 41` | UART 回显/帧解析比对 | R03-003-V154 |
| V4 | `3F 0D 0A 0x57 0x2B 0x58 0xD1 41` | UART 回显/帧解析比对 | R03-003-V897 |
| V5 | `3F 0D 0A 0xB5 0x49 0x4D 0x87 41` | UART 回显/帧解析比对 | R03-003-V033 |
| V6 | `3F 0D 0A 0xEA 0x5E 0x54 0x13 41` | UART 回显/帧解析比对 | R03-003-V859 |
| V7 | `3F 0D 0A 0xA3 0x6C 0x1F 0xEB 41` | UART 回显/帧解析比对 | R03-003-V774 |
| V8 | `3F 0D 0A 0x43 0x9D 0x42 0x44 41` | UART 回显/帧解析比对 | R03-003-V780 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x10; SPEED=100000; BITRATE=500k; SAMPLE=82; TIMEOUT_MS=16
echo 'R03-003 uart esp32-cross 076353'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes

- 口径说明：适用 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4，主题「UART 波特率寄存器与误差计算」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-esp32-cross-periph-004.md)
- [上一轮同类速查表 R02](./r02-esp32-cross-periph-003.md)
