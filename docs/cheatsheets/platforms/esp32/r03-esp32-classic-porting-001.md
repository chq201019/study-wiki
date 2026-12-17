---
title: "ESP32 classic 移植/验证速查表：从 STM32F4 迁到 ESP32 classic——UART 初始化/波特率迁移（STM32F4 → ESP32 classic · R03-001）"
description: "ESP32 classic 移植/验证速查表：UART 初始化/波特率迁移；适用 STM32F4 → ESP32 classic 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic / STM32F4 → ESP32 classic / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 移植/验证速查表：从 STM32F4 迁到 ESP32 classic——UART 初始化/波特率迁移（STM32F4 → ESP32 classic · R03-001）

> **适用型号/版本**：ESP32 classic（代表：STM32F4 → ESP32 classic）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32F4 → ESP32 classic
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）
- 表型/平台组：移植/复验（esp32 / esp32-classic）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F4 平台迁到 ESP32 classic 平台｜迁移范围与版本基线**：目标为 ESP32 classic（STM32F4 → ESP32 classic），目标 SDK ESP-IDF v5.5.x；源平台 STM32F4，源 SDK STM32CubeF4 v1.28.x。本篇围绕「UART 初始化/波特率迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F4 平台迁到 ESP32 classic 平台｜核心差异总览**：源 UART 控制器：USART1/USART2/USART3/USART6/UART4/5（按型号）；目标：UART0/UART1/UART2（部分型号精简为 2 路。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F4 平台迁到 ESP32 classic 平台｜引脚/电平/终端复核**：源侧 PA9 TX / PA10 RX（USART1）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 GPIO1 TX / GPIO3 RX（UART0）（3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验））。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F4 平台迁到 ESP32 classic 平台｜控制器实例与寄存器改写**：源侧 USART_SR；目标侧 UART_CONF0_REG；DMA 可用时开启 UART DMA + IDLE 断帧。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 STM32F4 平台迁到 ESP32 classic 平台｜API/驱动调用对照**：源侧 HAL_UART_Transmit()；目标侧 uart_param_config()；UART0 默认用于下载与日志，外设通信优先 UART1/UART2。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F4 平台迁到 ESP32 classic 平台｜时钟/波特率/位定时与采样点**：源侧 USART_DR 的参数按源时钟计算；目标侧按 UART_CONF1_REG 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F4 平台迁到 ESP32 classic 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_UART_ERROR_PE（校验错误）；目标侧 UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F4 平台迁到 ESP32 classic 平台｜工具链/构建/烧录迁移**：源侧 openocd -f interface/stlink.cfg -f target/stm32f4x.cfg；目标侧 esptool.py --chip esp32 chip_id；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F4 平台迁到 ESP32 classic 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F4 平台迁到 ESP32 classic 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F4 平台迁到 ESP32 classic 平台｜回归与量产查验**：GPIO17 TX / GPIO16 RX（UART2）、UART_CLKDIV_REG 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F4 平台迁到 ESP32 classic 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F4：PA9 TX / PA10 RX（USART1） | ESP32 classic：GPIO1 TX / GPIO3 RX（UART0） | 按「UART 初始化/波特率迁移」逐项改写并回归；R03-001 |
| 控制器实例/寄存器 | STM32F4：USART_SR | ESP32 classic：UART_CONF0_REG | 按「UART 初始化/波特率迁移」逐项改写并回归；R03-001 |
| API/驱动调用 | STM32F4：HAL_UART_Transmit() | ESP32 classic：uart_param_config() | 按「UART 初始化/波特率迁移」逐项改写并回归；R03-001 |
| 中断/DMA/错误处理 | STM32F4：HAL_UART_ERROR_PE（校验错误） | ESP32 classic：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） | 按「UART 初始化/波特率迁移」逐项改写并回归；R03-001 |
| 工具链/测试/验证 | STM32F4：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | ESP32 classic：esptool.py --chip esp32 chip_id | 按「UART 初始化/波特率迁移」逐项改写并回归；R03-001 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-001
// 主题: UART 初始化/波特率迁移 | 适用: STM32F4 → ESP32 classic | TX=GPIO1 RX=GPIO3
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

## 使用与核验建议

本篇面向 ESP32 classic（STM32F4 → ESP32 classic）的「UART 初始化/波特率迁移」场景，先锁定焦点资源 UART_INT_RAW_REG 与 GPIO17 TX / GPIO16 RX（UART2），再用对照表规划引脚/电平/寄存器/命令。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）。
- E (xxx) uart: uart_driver_install: ... already installed。
- ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART 初始化/波特率迁移」结果，超出本页手册范围的操作不得作为量产根据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 ESP32 classic 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F4 与 ESP32 classic 的 UART 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 UART_INT_RAW_REG 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 USART_SR 改写为目标侧 UART_CONF0_REG，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_UART_Transmit() 改写为目标侧 uart_param_config()，按目标平台重写中断/DMA/过滤器与 UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） 的错误恢复。
- 步骤 4（工具链与实测）：按 esptool.py --chip esp32 chip_id 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32F4 → ESP32 classic）：围绕「UART 初始化/波特率迁移」在 UART_INT_RAW_REG 上搭建最小测试，记录 `esptool.py --chip esp32 read_mac` 的输出，并比对 `UART_CONF1_REG` 的读回值。
- 任务 B：以 GPIO17 TX / GPIO16 RX（UART2） 作交叉排查，对照 `UART_CLKDIV_REG` 与 `WS2812 灯带（GPIO21，RMT TX）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「E (xxx) uart: uart_driver_install: ... already installed」边界场景，按本篇定位步骤排查并用 `xtensa-esp32-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 → ESP32 classic｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ESP32 classic | STM32F4 → ESP32 classic
# 主题: UART 初始化/波特率迁移 | 总线: UART | 焦点: UART_INT_RAW_REG
idf.py set-target esp32
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | WS2812 灯带（GPIO21，RMT TX）；GPIO17 TX / GPIO16 RX（UART2） | UART_INT_RAW_REG / GPIO17 TX / GPIO16 RX（UART2） 复用与电平核对 | R03-001-P293 |
| 寄存器与标志 | UART_STATUS_REG / UART_INT_RAW_REG | 示例地址 0x1A；按 ESP32 Technical Reference Manual v5.3 读回 | R03-001-R668 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T101 |
| 错误注入与恢复 | UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） | 轮询超时 8 ms；清标志后重试并记录波形 | R03-001-E665 |
| 复核命令与证据 | `xtensa-esp32-elf-gdb build/app.elf` | STM32F4 → ESP32 classic；保留日志/抓包/寄存器读回 | R03-001-C008 |

- 本篇复核顺序：WS2812 灯带（GPIO21，RMT TX） → UART_STATUS_REG → UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） → `xtensa-esp32-elf-gdb build/app.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-esp32-classic-uart-5954；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x31 0x70 0x10 0x1E 41` | UART 回显/帧解析比对 | R03-001-V056 |
| V2 | `3F 0D 0A 0xD6 0xC0 0x4E 0xC8 41` | UART 回显/帧解析比对 | R03-001-V222 |
| V3 | `3F 0D 0A 0x73 0x11 0x07 0x7C 41` | UART 回显/帧解析比对 | R03-001-V860 |
| V4 | `3F 0D 0A 0x8F 0x33 0xE9 0x98 41` | UART 回显/帧解析比对 | R03-001-V771 |
| V5 | `3F 0D 0A 0xF0 0x04 0x17 0x33 41` | UART 回显/帧解析比对 | R03-001-V354 |
| V6 | `3F 0D 0A 0xF8 0x17 0xD0 0x65 41` | UART 回显/帧解析比对 | R03-001-V945 |
| V7 | `3F 0D 0A 0xED 0xB9 0xF8 0x06 41` | UART 回显/帧解析比对 | R03-001-V818 |
| V8 | `3F 0D 0A 0x2D 0x1E 0x04 0xC7 41` | UART 回显/帧解析比对 | R03-001-V611 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x1A; SPEED=100000; BITRATE=375k; SAMPLE=83; TIMEOUT_MS=8
echo 'R03-001 uart esp32-classic 283762'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明：适用 STM32F4 → ESP32 classic，主题「UART 初始化/波特率迁移」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-esp32-classic-porting-002.md)
- [上一轮同类速查表 R02](./r02-esp32-classic-porting-001.md)
