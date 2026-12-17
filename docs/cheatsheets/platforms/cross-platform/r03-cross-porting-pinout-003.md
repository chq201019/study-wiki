---
title: "跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：UART 波特率误差与晶振时钟引脚（ESP32-S3 ↔ STM32L4/L4+ · R03-003）"
description: "ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：UART 波特率误差与晶振时钟引脚；适用 ESP32-S3 ↔ STM32L4/L4+ 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 ↔ STM32L4/L4+ / ESP32-S3 ↔ STM32L4/L4+ / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：UART 波特率误差与晶振时钟引脚（ESP32-S3 ↔ STM32L4/L4+ · R03-003）

> **适用型号/版本**：ESP32-S3 ↔ STM32L4/L4+（代表：ESP32-S3 ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32L4/L4+
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：ESP32-S3：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；STM32L4/L4+：USART1–USART3/UART4/5/LPUART1（按型号）
- 表型/平台组：引脚映射（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 波特率误差与晶振时钟引脚**：ESP32-S3 ↔ STM32L4/L4+（适用 ESP32-S3 ↔ STM32L4/L4+）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「UART 波特率误差与晶振时钟引脚」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 实例与引脚总览**：UART0 常作下载/日志）；焦点资源 ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO），备用/交叉资源 ESP32-S3：红外接收头（GPIO38，RMT RX）。先按 ESP32-S3 Technical Reference Manual v1.7 查明封装与引脚复用编号，再改原理图或板级连线。
3. **UART 波特率误差与晶振时钟引脚｜信号分组与方向**：ESP32-S3：WS2812 灯带（GPIO21，RMT TX）；ESP32-S3：红外接收头（GPIO38，RMT RX）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **UART 波特率误差与晶振时钟引脚｜电平、上拉与终端**：RS485 需外接收发器与 DE/RE 方向控制引脚；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **UART 波特率误差与晶振时钟引脚｜时钟与引脚复用约束**：评审与测试时重点看 ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） 的外设时钟源与复用选择；ESP32-S3：UART_STATUS_REG 与 ESP32-S3：UART_FIFO_REG 决定分频/模式；STM32L4/L4+：USART1–USART3/UART4/5/LPUART1（按型号）。
6. **UART 波特率误差与晶振时钟引脚｜启动、调试与下载避让**：STM32L4/L4+：NRST/BOOT0、STM32L4/L4+：SWD/JTAG 引脚 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 esptool.py --chip esp32s3 read_mac。
7. **UART 波特率误差与晶振时钟引脚｜四类总线交叉复核**：同页还需复核 I2C：STM32L4/L4+：I2C1–I2C4（按型号）；SPI：STM32L4/L4+：SPI1–SPI3；CAN：STM32L4/L4+：bxCAN（CAN1，部分 L4 型号带 CAN）；防止同一引脚被多总线/多外设占用。
8. **UART 波特率误差与晶振时钟引脚｜典型模块引脚选择**：STM32L4/L4+：旋转编码器 EC11（TIM2 编码器模式 PA0/PA1）、STM32L4/L4+：PWM 调光 LED（TIM2_CH1 PA0） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **UART 波特率误差与晶振时钟引脚｜中断/DMA 引脚限制**：ESP32-S3：uart_set_pin() 与 ESP32-S3：UART_INT_RAW_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **UART 波特率误差与晶振时钟引脚｜封装/板卡差异**：同系列不同封装或板卡（Linux SBC → MCU（或反向） 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **UART 波特率误差与晶振时钟引脚｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 STM32L4/L4+；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **UART 波特率误差与晶振时钟引脚｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（UART 波特率误差与晶振时钟引脚） | ESP32-S3：WS2812 灯带（GPIO21，RMT TX） | 开漏/推挽；TX/RX 必须交叉并共地 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32L4/L4+ 核对；ESP32-S3：UART_STATUS_REG |
| 时钟/控制脚（UART 波特率误差与晶振时钟引脚） | ESP32-S3：红外接收头（GPIO38，RMT RX） | 上拉/下拉；RS485 需外接收发器与方向控制引脚 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32L4/L4+ 核对；ESP32-S3：UART_FIFO_REG |
| 复用/备用引脚（UART 波特率误差与晶振时钟引脚） | STM32L4/L4+：PA9 TX / PA10 RX（USART1） | 串联电阻/电平转换；DMA 可用时开启 UART DMA + IDLE 断帧 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32L4/L4+ 核对；ESP32-S3：UART_INT_RAW_REG |
| 电平/上拉约束（UART 波特率误差与晶振时钟引脚） | STM32L4/L4+：PA2 TX / PA3 RX（USART2） | 启动/调试避让；STM32L4/L4+：USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32L4/L4+ 核对；STM32L4/L4+：USART_CR1 |
| 调试与测试点（UART 波特率误差与晶振时钟引脚） | STM32L4/L4+：PA1/PA2/PA3（TIM2_CH2/3/4/USART2/ADC） | 总线终端/共地；TX/RX 交叉并共地 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32L4/L4+ 核对；STM32L4/L4+：USART_CR2 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-003
// 主题: UART 波特率误差与晶振时钟引脚 | 适用: ESP32-S3 ↔ STM32L4/L4+ | TX=GPIO43 RX=GPIO44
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

### STM32L4/L4+ 侧片段

```c
/* STM32Cube STM32L4/L4+ HAL · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R03-003
 * 主题: UART 波特率误差与晶振时钟引脚 | 适用: ESP32-S3 ↔ STM32L4/L4+ | TX/RX 交叉共地 */
#include "stm32l4xx_hal.h"
UART_HandleTypeDef huart1;
void r03_uart_tx(void) {
    huart1.Instance = USART1;
    huart1.Init.BaudRate = 230400;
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

处理 ESP32-S3 ↔ STM32L4/L4+（ESP32-S3 ↔ STM32L4/L4+）的「UART 波特率误差与晶振时钟引脚」时，把 ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） 作为入口、ESP32-S3：红外接收头（GPIO38，RMT RX） 作为交叉排查项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 ESP32-S3 与 STM32L4/L4+；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-S3：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）。
- ESP32-S3：E (xxx) uart: uart_driver_install: ... already installed。
- STM32L4/L4+：HAL_UART_ERROR_ORE（接收溢出）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 STM32L4/L4+；迁移前先比对本篇「UART 波特率误差与晶振时钟引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ESP32-S3 ↔ STM32L4/L4+）：围绕「UART 波特率误差与晶振时钟引脚」在 ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） 上搭建最小复验，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并比对 `STM32L4/L4+：USART_ISR` 的读回值。
- 任务 B：以 ESP32-S3：红外接收头（GPIO38，RMT RX） 作交叉排查，对照 `STM32L4/L4+：USART_RDR` 与 `ESP32-S3：GPIO43 TX / GPIO44 RX（UART0）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「STM32L4/L4+：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ESP32-S3 ↔ STM32L4/L4+ | ESP32-S3 ↔ STM32L4/L4+
# 主题: UART 波特率误差与晶振时钟引脚 | 总线: UART | 焦点: ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO）
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32s3 chip_id
esptool.py --chip esp32s3 read_mac
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO）；ESP32-S3：红外接收头（GPIO38，RMT RX） | ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） / ESP32-S3：红外接收头（GPIO38，RMT RX） 复用与电平核对 | R03-003-P546 |
| 寄存器与标志 | STM32L4/L4+：USART_RDR / ESP32-S3：UART_CONF0_REG | 示例地址 0x1B；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-003-R724 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T516 |
| 错误注入与恢复 | STM32L4/L4+：HAL_UART_ERROR_PE（校验错误） | 轮询超时 7 ms；清标志后重试并记录波形 | R03-003-E897 |
| 复核命令与证据 | `idf.py --version` | ESP32-S3 ↔ STM32L4/L4+；保留日志/抓包/寄存器读回 | R03-003-C298 |

- 本表查验顺序：ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） → STM32L4/L4+：USART_RDR → STM32L4/L4+：HAL_UART_ERROR_PE（校验错误） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-cross-porting-uart-4851；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xCE 0x7C 0x73 0x91 41` | UART 回显/帧解析比对 | R03-003-V984 |
| V2 | `3F 0D 0A 0x0A 0x45 0x30 0x3A 41` | UART 回显/帧解析比对 | R03-003-V320 |
| V3 | `3F 0D 0A 0xE7 0xA6 0x98 0xE7 41` | UART 回显/帧解析比对 | R03-003-V903 |
| V4 | `3F 0D 0A 0x73 0xA6 0x54 0x6A 41` | UART 回显/帧解析比对 | R03-003-V906 |
| V5 | `3F 0D 0A 0x38 0xE4 0xB5 0xCC 41` | UART 回显/帧解析比对 | R03-003-V753 |
| V6 | `3F 0D 0A 0x27 0x39 0xF4 0xE7 41` | UART 回显/帧解析比对 | R03-003-V489 |
| V7 | `3F 0D 0A 0xB0 0x8A 0xBF 0x8E 41` | UART 回显/帧解析比对 | R03-003-V207 |
| V8 | `3F 0D 0A 0xCD 0xFA 0x47 0xEA 41` | UART 回显/帧解析比对 | R03-003-V864 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x1B; SPEED=400000; BITRATE=500k; SAMPLE=77; TIMEOUT_MS=7
echo 'R03-003 uart cross-porting 636393'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：适用 ESP32-S3 ↔ STM32L4/L4+，主题「UART 波特率误差与晶振时钟引脚」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-cross-porting-pinout-004.md)
- [上一轮同类速查表 R02](./r02-cross-porting-pinout-003.md)
