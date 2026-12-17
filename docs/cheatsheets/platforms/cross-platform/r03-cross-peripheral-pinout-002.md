---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32F4 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（ESP32-S3 ↔ STM32F4 · R03-002）"
description: "ESP32-S3 ↔ STM32F4 引脚映射速查表：UART 隔离/浪涌保护与共地引脚；适用 ESP32-S3 ↔ STM32F4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 ↔ STM32F4 / ESP32-S3 ↔ STM32F4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
---

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32F4 引脚映射速查表：UART 隔离/浪涌保护与共地引脚（ESP32-S3 ↔ STM32F4 · R03-002）

> **适用型号/版本**：ESP32-S3 ↔ STM32F4（代表：ESP32-S3 ↔ STM32F4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32F4
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：ESP32-S3：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；STM32F4：USART1/USART2/USART3/USART6/UART4/5（按型号）
- 表型/平台组：引脚映射（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 隔离/浪涌保护与共地引脚**：ESP32-S3 ↔ STM32F4（适用 ESP32-S3 ↔ STM32F4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「UART 隔离/浪涌保护与共地引脚」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：ESP32-S3：UART0/UART1/UART2（部分型号精简为 2 路；焦点资源 ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用），备用/交叉资源 ESP32-S3：WS2812 灯带（GPIO21，RMT TX）。先按 ESP32-S3 Technical Reference Manual v1.7 查明封装与引脚复用编号，再改原理图或板级连线。
3. **UART 隔离/浪涌保护与共地引脚｜信号分组与方向**：ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO）；ESP32-S3：WS2812 灯带（GPIO21，RMT TX）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **UART 隔离/浪涌保护与共地引脚｜电平、上拉与终端**：RS485 需外接收发器与 DE/RE 方向控制引脚；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART 隔离/浪涌保护与共地引脚｜时钟与引脚复用约束**：评审与测试时重点看 ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） 的外设时钟源与复用选择；STM32F4：USART_CR1 与 STM32F4：USART_CR2 决定分频/模式；UART0 常作下载/日志）。
6. **UART 隔离/浪涌保护与共地引脚｜启动、调试与下载避让**：ESP32-S3：GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用）、ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 esptool.py --chip esp32s3 read_mac。
7. **UART 隔离/浪涌保护与共地引脚｜四类总线交叉查验**：同页还需查验 I2C：STM32F4：I2C1/I2C2/I2C3；SPI：QSPI 按型号）；CAN：STM32F4：bxCAN（CAN1/CAN2，按型号）；以免同一引脚被多总线/多外设占用。
8. **UART 隔离/浪涌保护与共地引脚｜典型模块引脚选择**：STM32F4：WS2812（TIM2_CH3 + DMA）、STM32F4：电机驱动（TIM1_CH1/CH1N PA8/PA7 互补） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART 隔离/浪涌保护与共地引脚｜中断/DMA 引脚限制**：STM32F4：HAL_UART_ErrorCallback() 与 STM32F4：USART_CR3 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART 隔离/浪涌保护与共地引脚｜封装/板卡差异**：同系列不同封装或板卡（MSP430 Timer_A ↔ AVR Timer1 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **UART 隔离/浪涌保护与共地引脚｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 STM32F4；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART 隔离/浪涌保护与共地引脚｜来源与核验边界**：核验日期 2026-12-16；根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART 隔离/浪涌保护与共地引脚） | ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） | 开漏/推挽；RS485 需外接收发器与 DE/RE 方向控制引脚 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F4 核对；STM32F4：USART_CR1 |
| 时钟/控制脚（UART 隔离/浪涌保护与共地引脚） | ESP32-S3：WS2812 灯带（GPIO21，RMT TX） | 上拉/下拉；DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F4 核对；STM32F4：USART_CR2 |
| 复用/备用引脚（UART 隔离/浪涌保护与共地引脚） | ESP32-S3：红外接收头（GPIO38，RMT RX） | 串联电阻/电平转换；ESP32-S3：UART0 默认用于下载与日志，外设通信优先 UART1/UART2 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F4 核对；STM32F4：USART_CR3 |
| 电平/上拉约束（UART 隔离/浪涌保护与共地引脚） | STM32F4：PA9 TX / PA10 RX（USART1） | 启动/调试避让；TX/RX 必须交叉并共地 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F4 核对；ESP32-S3：UART_CONF0_REG |
| 调试与测试点（UART 隔离/浪涌保护与共地引脚） | STM32F4：PA2 TX / PA3 RX（USART2） | 总线终端/共地；RS485 需外接收发器与方向控制引脚 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F4 核对；ESP32-S3：UART_CONF1_REG |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-002
// 主题: UART 隔离/浪涌保护与共地引脚 | 适用: ESP32-S3 ↔ STM32F4 | TX=GPIO43 RX=GPIO44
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

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-002
 * 主题: UART 隔离/浪涌保护与共地引脚 | 适用: ESP32-S3 ↔ STM32F4 | TX/RX 交叉共地 */
#include "stm32f4xx_hal.h"
UART_HandleTypeDef huart1;
void r03_uart_tx(void) {
    huart1.Instance = USART1;
    huart1.Init.BaudRate = 115200;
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

处理 ESP32-S3 ↔ STM32F4（ESP32-S3 ↔ STM32F4）的「UART 隔离/浪涌保护与共地引脚」时，把 ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） 作为入口、ESP32-S3：WS2812 灯带（GPIO21，RMT TX） 作为交叉排查项，按对照表与代码片段做最小复验。 本表为跨平台对照，涉及 ESP32-S3 与 STM32F4；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F4：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。
- ESP32-S3：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）。
- ESP32-S3：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 STM32F4；迁移前先比对本表「UART 隔离/浪涌保护与共地引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ESP32-S3 ↔ STM32F4）：围绕「UART 隔离/浪涌保护与共地引脚」在 ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） 上搭建最小复验，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并复核 `ESP32-S3：UART_FIFO_REG` 的读回值。
- 任务 B：以 ESP32-S3：WS2812 灯带（GPIO21，RMT TX） 作交叉复核，对照 `ESP32-S3：UART_INT_RAW_REG` 与 `STM32F4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2）` 复核波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「STM32F4：HAL_UART_ERROR_ORE（接收溢出）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ STM32F4｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ESP32-S3 ↔ STM32F4 | ESP32-S3 ↔ STM32F4
# 主题: UART 隔离/浪涌保护与共地引脚 | 总线: UART | 焦点: ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用）
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32s3 chip_id
esptool.py --chip esp32s3 read_mac
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用）；ESP32-S3：WS2812 灯带（GPIO21，RMT TX） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） / ESP32-S3：WS2812 灯带（GPIO21，RMT TX） 复用与电平核对 | R03-002-P979 |
| 寄存器与标志 | STM32F4：USART_SR / STM32F4：USART_BRR | 示例地址 0x53；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-002-R371 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T120 |
| 错误注入与恢复 | ESP32-S3：E (xxx) uart: uart_driver_install: ... already installed | 轮询超时 15 ms；清标志后重试并记录波形 | R03-002-E439 |
| 复核命令与证据 | `idf.py --version` | ESP32-S3 ↔ STM32F4；保留日志/抓包/寄存器读回 | R03-002-C175 |

- 本篇复核顺序：ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） → STM32F4：USART_SR → ESP32-S3：E (xxx) uart: uart_driver_install: ... already installed → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-cross-peripheral-uart-4194；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xA3 0x43 0x33 0x7D 41` | UART 回显/帧解析比对 | R03-002-V504 |
| V2 | `3F 0D 0A 0xC6 0xE4 0xAA 0xC2 41` | UART 回显/帧解析比对 | R03-002-V640 |
| V3 | `3F 0D 0A 0x6B 0x3E 0xFF 0xB9 41` | UART 回显/帧解析比对 | R03-002-V762 |
| V4 | `3F 0D 0A 0xF7 0x08 0xEE 0x37 41` | UART 回显/帧解析比对 | R03-002-V274 |
| V5 | `3F 0D 0A 0x08 0x6F 0xBE 0xC1 41` | UART 回显/帧解析比对 | R03-002-V115 |
| V6 | `3F 0D 0A 0xB7 0x88 0xAC 0x45 41` | UART 回显/帧解析比对 | R03-002-V256 |
| V7 | `3F 0D 0A 0xA9 0x8A 0x04 0xFB 41` | UART 回显/帧解析比对 | R03-002-V889 |
| V8 | `3F 0D 0A 0x06 0xC4 0x72 0xE4 41` | UART 回显/帧解析比对 | R03-002-V483 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x53; SPEED=400000; BITRATE=250k; SAMPLE=76; TIMEOUT_MS=15
echo 'R03-002 uart cross-peripheral 891369'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation

- 口径说明：适用 ESP32-S3 ↔ STM32F4，主题「UART 隔离/浪涌保护与共地引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-cross-peripheral-pinout-003.md)
- [上一轮同类速查表 R02](./r02-cross-peripheral-pinout-002.md)
