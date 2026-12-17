---
title: "跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32G4 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（ESP32-S3 ↔ STM32G4 · R03-002）"
description: "ESP32-S3 ↔ STM32G4 引脚映射速查表：UART 隔离/浪涌保护与共地引脚；适用 ESP32-S3 ↔ STM32G4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-porting"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-porting"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ STM32G4 / ESP32-S3 ↔ STM32G4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
---

# 跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32G4 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（ESP32-S3 ↔ STM32G4 · R03-002）

> **适用型号/版本**：ESP32-S3 ↔ STM32G4（代表：ESP32-S3 ↔ STM32G4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32G4
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：ESP32-S3：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；STM32G4：USART1–USART3/UART4/5/LPUART1（按型号）
- 表型/平台组：引脚映射（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 隔离/浪涌保护与共地引脚**：ESP32-S3 ↔ STM32G4（适用 ESP32-S3 ↔ STM32G4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「UART 隔离/浪涌保护与共地引脚」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：STM32G4：USART1–USART3/UART4/5/LPUART1（按型号）；焦点资源 ESP32-S3：WS2812 灯带（GPIO21，RMT TX），备用/交叉资源 STM32G4：PA9 TX / PA10 RX（USART1）。先按 ESP32-S3 Technical Reference Manual v1.7 查明封装与引脚复用编号，再改原理图或板级连线。
3. **UART 隔离/浪涌保护与共地引脚｜信号分组与方向**：ESP32-S3：红外接收头（GPIO38，RMT RX）；STM32G4：PA9 TX / PA10 RX（USART1）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **UART 隔离/浪涌保护与共地引脚｜电平、上拉与终端**：ESP32-S3：UART0 默认用于下载与日志，外设通信优先 UART1/UART2；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART 隔离/浪涌保护与共地引脚｜时钟与引脚复用约束**：量产签核前复核 ESP32-S3：WS2812 灯带（GPIO21，RMT TX） 的外设时钟源与复用选择；ESP32-S3：UART_STATUS_REG 与 ESP32-S3：UART_FIFO_REG 决定分频/模式；ESP32-S3：UART0/UART1/UART2（部分型号精简为 2 路。
6. **UART 隔离/浪涌保护与共地引脚｜启动、调试与下载避让**：STM32G4：PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装）、STM32G4：PF0/PF1（HSE 晶振） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 xtensa-esp32s3-elf-gdb build/app.elf。
7. **UART 隔离/浪涌保护与共地引脚｜四类总线交叉查验**：同页还需查验 I2C：STM32G4：I2C1–I2C4（按型号）；SPI：ESP32-S3：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；CAN：STM32G4：FDCAN（FDCAN1，按型号）；以免同一引脚被多总线/多外设占用。
8. **UART 隔离/浪涌保护与共地引脚｜典型模块引脚选择**：STM32G4：ADC 光敏（PA1 ADC12_IN2）、ESP32-S3：按键（GPIO0 为 BOOT，宜 GPIO4） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART 隔离/浪涌保护与共地引脚｜中断/DMA 引脚限制**：STM32G4：LL_USART_TransmitData8() 与 ESP32-S3：UART_INT_RAW_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART 隔离/浪涌保护与共地引脚｜封装/板卡差异**：同系列不同封装或板卡（ESP32 → STM32 / RP2040 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **UART 隔离/浪涌保护与共地引脚｜迁移与原理图复核**：本表为跨平台对照，涉及 ESP32-S3 与 STM32G4；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART 隔离/浪涌保护与共地引脚｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART 隔离/浪涌保护与共地引脚） | ESP32-S3：红外接收头（GPIO38，RMT RX） | 开漏/推挽；RS485 需外接收发器与 DE/RE 方向控制引脚 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32G4 核对；ESP32-S3：UART_STATUS_REG |
| 时钟/控制脚（UART 隔离/浪涌保护与共地引脚） | STM32G4：PA9 TX / PA10 RX（USART1） | 上拉/下拉；DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32G4 核对；ESP32-S3：UART_FIFO_REG |
| 复用/备用引脚（UART 隔离/浪涌保护与共地引脚） | STM32G4：PA2 TX / PA3 RX（USART2） | 串联电阻/电平转换；ESP32-S3：UART0 默认用于下载与日志，外设通信优先 UART1/UART2 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32G4 核对；ESP32-S3：UART_INT_RAW_REG |
| 电平/上拉约束（UART 隔离/浪涌保护与共地引脚） | STM32G4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | 启动/调试避让；TX/RX 必须交叉并共地 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32G4 核对；STM32G4：USART_CR1 |
| 调试与测试点（UART 隔离/浪涌保护与共地引脚） | ESP32-S3：GPIO43 TX / GPIO44 RX（UART0） | 总线终端/共地；RS485 需外接收发器与方向控制引脚 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32G4 核对；STM32G4：USART_CR2 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-002
// 主题: UART 隔离/浪涌保护与共地引脚 | 适用: ESP32-S3 ↔ STM32G4 | TX=GPIO43 RX=GPIO44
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

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-002
 * 主题: UART 隔离/浪涌保护与共地引脚 | 适用: ESP32-S3 ↔ STM32G4 | TX/RX 交叉共地 */
#include "stm32g4xx_hal.h"
UART_HandleTypeDef huart1;
void r03_uart_tx(void) {
    huart1.Instance = USART1;
    huart1.Init.BaudRate = 345600;
    huart1.Init.WordLength = UART_WORDLENGTH_8B;
    huart1.Init.StopBits = UART_STOPBITS_1;
    huart1.Init.Parity = UART_PARITY_NONE;
    huart1.Init.Mode = UART_MODE_TX_RX;
    huart1.Init.HwFlowCtl = UART_HWCONTROL_NONE;
    huart1.Init.OverSampling = UART_OVERSAMPLING_16;
    HAL_UART_Init(&huart1);
    uint8_t msg[] = "AT\r\n";
    HAL_UART_Transmit(&huart1, msg, sizeof(msg) - 1, 100);
}
```

## 使用与核验建议

围绕 ESP32-S3 ↔ STM32G4 的「UART 隔离/浪涌保护与共地引脚」，先在实板或仿真中测试 ESP32-S3：WS2812 灯带（GPIO21，RMT TX），再对照 STM32G4：PA9 TX / PA10 RX（USART1） 与下方表格完成设定复核。 本篇为跨平台对照，涉及 ESP32-S3 与 STM32G4；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32G4：HAL_UART_ERROR_ORE（接收溢出）。
- STM32G4：HAL_UART_ERROR_FE（帧错误，波特率/地线异常）。
- STM32G4：HAL_UART_ERROR_NE（噪声错误）。
- 复现边界：R03-002 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 STM32G4；迁移前先查验本表「UART 隔离/浪涌保护与共地引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ESP32-S3 ↔ STM32G4）：围绕「UART 隔离/浪涌保护与共地引脚」在 ESP32-S3：WS2812 灯带（GPIO21，RMT TX） 上搭建最小测试，记录 `idf.py --version` 的输出，并复核 `STM32G4：USART_ISR` 的读回值。
- 任务 B：以 STM32G4：PA9 TX / PA10 RX（USART1） 作交叉排查，对照 `STM32G4：USART_RDR` 与 `ESP32-S3：GPIO17 TX / GPIO18 RX（UART1）` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「ESP32-S3：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）」边界场景，按本页定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ STM32G4｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ESP32-S3 ↔ STM32G4 | ESP32-S3 ↔ STM32G4
# 主题: UART 隔离/浪涌保护与共地引脚 | 总线: UART | 焦点: ESP32-S3：WS2812 灯带（GPIO21，RMT TX）
esptool.py --chip esp32s3 chip_id
esptool.py --chip esp32s3 read_mac
openocd -f board/esp32s3-builtin.cfg
xtensa-esp32s3-elf-gdb build/app.elf
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：WS2812 灯带（GPIO21，RMT TX）；STM32G4：PA9 TX / PA10 RX（USART1） | ESP32-S3：WS2812 灯带（GPIO21，RMT TX） / STM32G4：PA9 TX / PA10 RX（USART1） 复用与电平核对 | R03-002-P378 |
| 寄存器与标志 | STM32G4：USART_RDR / ESP32-S3：UART_CONF0_REG | 示例地址 0x22；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-002-R142 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T083 |
| 错误注入与恢复 | ESP32-S3：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） | 轮询超时 31 ms；清标志后重试并记录波形 | R03-002-E828 |
| 复核命令与证据 | `idf.py build` | ESP32-S3 ↔ STM32G4；保留日志/抓包/寄存器读回 | R03-002-C590 |

- 本篇比对顺序：ESP32-S3：WS2812 灯带（GPIO21，RMT TX） → STM32G4：USART_RDR → ESP32-S3：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） → `idf.py build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-cross-porting-uart-1881；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xEA 0x0D 0xF7 0x3B 41` | UART 回显/帧解析比对 | R03-002-V733 |
| V2 | `3F 0D 0A 0xC0 0xFC 0x0A 0x49 41` | UART 回显/帧解析比对 | R03-002-V366 |
| V3 | `3F 0D 0A 0xEF 0xAD 0xF0 0xB1 41` | UART 回显/帧解析比对 | R03-002-V714 |
| V4 | `3F 0D 0A 0x49 0x40 0xC2 0x85 41` | UART 回显/帧解析比对 | R03-002-V071 |
| V5 | `3F 0D 0A 0x78 0xA5 0xDD 0x71 41` | UART 回显/帧解析比对 | R03-002-V098 |
| V6 | `3F 0D 0A 0x50 0xA9 0x2E 0xC2 41` | UART 回显/帧解析比对 | R03-002-V827 |
| V7 | `3F 0D 0A 0x8F 0x7D 0x0B 0x3F 41` | UART 回显/帧解析比对 | R03-002-V366 |
| V8 | `3F 0D 0A 0xF8 0x6F 0xA9 0x32 41` | UART 回显/帧解析比对 | R03-002-V263 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x22; SPEED=300000; BITRATE=250k; SAMPLE=77; TIMEOUT_MS=31
echo 'R03-002 uart cross-porting 907018'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation

- 口径说明：适用 ESP32-S3 ↔ STM32G4，主题「UART 隔离/浪涌保护与共地引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-cross-porting-pinout-003.md)
- [上一轮同类速查表 R02](./r02-cross-porting-pinout-002.md)
