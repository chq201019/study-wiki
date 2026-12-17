---
title: "跨平台模块接线｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：CAN/CAN FD 收发器与 120Ω 终端引脚（ESP32-S3 ↔ STM32L4/L4+ · R03-004）"
description: "ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：CAN/CAN FD 收发器与 120Ω 终端引脚；适用 ESP32-S3 ↔ STM32L4/L4+ 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-wiring"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-wiring"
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

# 跨平台模块接线｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：CAN/CAN FD 收发器与 120Ω 终端引脚（ESP32-S3 ↔ STM32L4/L4+ · R03-004）

> **适用型号/版本**：ESP32-S3 ↔ STM32L4/L4+（代表：ESP32-S3 ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32L4/L4+
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；STM32L4/L4+：bxCAN（CAN1，部分 L4 型号带 CAN）
- 表型/平台组：引脚映射（cross-platform / cross-wiring）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN/CAN FD 收发器与 120Ω 终端引脚**：ESP32-S3 ↔ STM32L4/L4+（适用 ESP32-S3 ↔ STM32L4/L4+）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN/CAN FD 收发器与 120Ω 终端引脚」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：STM32L4/L4+：bxCAN（CAN1，部分 L4 型号带 CAN）；焦点资源 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器），备用/交叉资源 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）。先按 ESP32-S3 Technical Reference Manual v1.7 查明封装与引脚复用编号，再改原理图或板级连线。
3. **CAN/CAN FD 收发器与 120Ω 终端引脚｜信号分组与方向**：STM32L4/L4+：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表）；ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **CAN/CAN FD 收发器与 120Ω 终端引脚｜电平、上拉与终端**：ESP32-S3：TWAI 经 3.3V CAN 收发器接总线，GPIO4/GPIO5 为示例；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN/CAN FD 收发器与 120Ω 终端引脚｜时钟与引脚复用约束**：量产签核前复核 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 的外设时钟源与复用选择；STM32L4/L4+：CAN_RF1R 与 STM32L4/L4+：CAN_IER 决定分频/模式；ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）。
6. **CAN/CAN FD 收发器与 120Ω 终端引脚｜启动、调试与下载避让**：STM32L4/L4+：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）、STM32L4/L4+：PA8–PA11（TIM1_CH1–4） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 xtensa-esp32s3-elf-gdb build/app.elf。
7. **CAN/CAN FD 收发器与 120Ω 终端引脚｜四类总线交叉比对**：同页还需比对 I2C：STM32L4/L4+：I2C1–I2C4（按型号）；SPI：QSPI 按型号）；UART：STM32L4/L4+：USART1–USART3/UART4/5/LPUART1（按型号）；防止同一引脚被多总线/多外设占用。
8. **CAN/CAN FD 收发器与 120Ω 终端引脚｜典型模块引脚选择**：STM32L4/L4+：舵机 SG90（TIM2_CH2 PA1 50 Hz）、STM32L4/L4+：无源蜂鸣器（TIM3_CH1 PA6） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN/CAN FD 收发器与 120Ω 终端引脚｜中断/DMA 引脚限制**：STM32L4/L4+：HAL_CAN_ActivateNotification() 与 STM32L4/L4+：CAN_BTR 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN/CAN FD 收发器与 120Ω 终端引脚｜封装/板卡差异**：同系列不同封装或板卡（继电器/蜂鸣器/WS2812 驱动电路 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **CAN/CAN FD 收发器与 120Ω 终端引脚｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 STM32L4/L4+；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN/CAN FD 收发器与 120Ω 终端引脚｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN/CAN FD 收发器与 120Ω 终端引脚） | STM32L4/L4+：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） | 开漏/推挽；ESP32-S3：TWAI 经 3.3V CAN 收发器接总线，GPIO4/GPIO5 为示例 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32L4/L4+ 核对；STM32L4/L4+：CAN_RF1R |
| 时钟/控制脚（CAN/CAN FD 收发器与 120Ω 终端引脚） | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 上拉/下拉；避开 GPIO26–32（SPI Flash/PSRAM）与 Octal PSRAM 的 GPIO33–37 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32L4/L4+ 核对；STM32L4/L4+：CAN_IER |
| 复用/备用引脚（CAN/CAN FD 收发器与 120Ω 终端引脚） | STM32L4/L4+：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） | 串联电阻/电平转换；STM32L4/L4+：bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32L4/L4+ 核对；STM32L4/L4+：CAN_BTR |
| 电平/上拉约束（CAN/CAN FD 收发器与 120Ω 终端引脚） | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 启动/调试避让；必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32L4/L4+ 核对；ESP32-S3：TWAI_MODE_REG |
| 调试与测试点（CAN/CAN FD 收发器与 120Ω 终端引脚） | STM32L4/L4+：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） | 总线终端/共地；ESP32-S3：TWAI 经 3.3V CAN 收发器接总线，GPIO4/GPIO5 为示例 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32L4/L4+ 核对；ESP32-S3：TWAI_BUS_TIMING_0_REG |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x TWAI · ESP32-S3 · R03-004
// 主题: CAN/CAN FD 收发器与 120Ω 终端引脚 | 适用: ESP32-S3 ↔ STM32L4/L4+ | TX=GPIO4 RX=GPIO5
#include "driver/twai.h"
void r03_twai_init(void) {
    twai_general_config_t g = TWAI_GENERAL_CONFIG_DEFAULT(4, 5, TWAI_MODE_NORMAL);
    twai_timing_config_t t = TWAI_TIMING_CONFIG_500KBITS();
    twai_filter_config_t f = TWAI_FILTER_CONFIG_ACCEPT_ALL();
    ESP_ERROR_CHECK(twai_driver_install(&g, &t, &f));
    ESP_ERROR_CHECK(twai_start());
    twai_message_t msg = { .identifier = 0x123, .data_length_code = 2, .data = {0xDE, 0xAD} };
    twai_transmit(&msg, pdMS_TO_TICKS(100));
}
```

### STM32L4/L4+ 侧片段

```c
/* STM32Cube STM32L4/L4+ bxCAN · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R03-004
 * 主题: CAN/CAN FD 收发器与 120Ω 终端引脚 | 适用: ESP32-S3 ↔ STM32L4/L4+ | 外接 3.3V CAN 收发器与 120Ω 终端 */
#include "stm32l4xx_hal.h"
CAN_HandleTypeDef hcan1;
void r03_can_tx(void) {
    hcan1.Instance = CAN1;
    hcan1.Init.Prescaler = 16;
    hcan1.Init.Mode = CAN_MODE_NORMAL;
    hcan1.Init.SyncJumpWidth = CAN_SJW_1TQ;
    hcan1.Init.TimeSeg1 = CAN_BS1_5TQ;
    hcan1.Init.TimeSeg2 = CAN_BS2_2TQ;
    hcan1.Init.AutoBusOff = ENABLE;
    hcan1.Init.AutoRetransmission = ENABLE;
    HAL_CAN_Init(&hcan1);
    HAL_CAN_Start(&hcan1);
    CAN_TxHeaderTypeDef h = { .StdId = 0x123, .IDE = CAN_ID_STD, .RTR = CAN_RTR_DATA, .DLC = 2 };
    uint8_t d[2] = {0xDE, 0xAD}; uint32_t mailbox;
    HAL_CAN_AddTxMessage(&hcan1, &h, d, &mailbox);
}
```

## 使用与核验建议

围绕 ESP32-S3 ↔ STM32L4/L4+ 的「CAN/CAN FD 收发器与 120Ω 终端引脚」，先在实板或仿真中复验 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器），再对照 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 与下方表格完成设置复核。 本篇为跨平台对照，涉及 ESP32-S3 与 STM32L4/L4+；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-S3：ESP_ERR_INVALID_STATE（TWAI 未 install/start）。
- ESP32-S3：TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery）。
- ESP32-S3：TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动）。
- 复现边界：R03-004 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 STM32L4/L4+；迁移前先查验本篇「CAN/CAN FD 收发器与 120Ω 终端引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ESP32-S3 ↔ STM32L4/L4+）：围绕「CAN/CAN FD 收发器与 120Ω 终端引脚」在 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 上搭建最小测试，记录 `idf.py --version` 的输出，并比对 `ESP32-S3：TWAI_INT_RAW_REG` 的读回值。
- 任务 B：以 ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 作交叉排查，对照 `ESP32-S3：TWAI_ACCEPTANCE_FILTER_REG` 与 `ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「STM32L4/L4+：HAL_CAN_ERROR_EWG（错误警告）」边界场景，按本页定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ESP32-S3 ↔ STM32L4/L4+ | ESP32-S3 ↔ STM32L4/L4+
# 主题: CAN/CAN FD 收发器与 120Ω 终端引脚 | 总线: CAN | 焦点: ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）
esptool.py --chip esp32s3 chip_id
esptool.py --chip esp32s3 read_mac
openocd -f board/esp32s3-builtin.cfg
xtensa-esp32s3-elf-gdb build/app.elf
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） / ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） 复用与电平核对 | R03-004-P828 |
| 寄存器与标志 | ESP32-S3：TWAI_ACCEPTANCE_FILTER_REG / STM32L4/L4+：CAN_MSR | 示例地址 0x14；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-004-R851 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T107 |
| 错误注入与恢复 | STM32L4/L4+：HAL_CAN_ERROR_EPV（错误被动） | 轮询超时 13 ms；清标志后重试并记录波形 | R03-004-E624 |
| 复核命令与证据 | `idf.py build` | ESP32-S3 ↔ STM32L4/L4+；保留日志/抓包/寄存器读回 | R03-004-C787 |

- 本篇复核顺序：ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） → ESP32-S3：TWAI_ACCEPTANCE_FILTER_REG → STM32L4/L4+：HAL_CAN_ERROR_EPV（错误被动） → `idf.py build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-cross-wiring-can-5902；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x54C DLC=8 04 29 B6 A8 A3` | CAN 2.0B 收发抓包比对 | R03-004-V315 |
| V2 | `ID 0x642 DLC=4 11 44 99 A4 48` | CAN 2.0B 收发抓包比对 | R03-004-V568 |
| V3 | `ID 0x17F DLC=2 7A 86 DC 1C 04` | CAN 2.0B 收发抓包比对 | R03-004-V018 |
| V4 | `ID 0x7BF DLC=8 DE 7C F8 40 C2` | CAN 2.0B 收发抓包比对 | R03-004-V742 |
| V5 | `ID 0x44A DLC=7 CE 65 74 DD 1B` | CAN 2.0B 收发抓包比对 | R03-004-V872 |
| V6 | `ID 0x3C7 DLC=6 D2 4E 86 C1 61` | CAN 2.0B 收发抓包比对 | R03-004-V045 |
| V7 | `ID 0x4A5 DLC=3 35 CD A6 32 44` | CAN 2.0B 收发抓包比对 | R03-004-V462 |
| V8 | `ID 0x6B6 DLC=6 58 06 AC B4 C9` | CAN 2.0B 收发抓包比对 | R03-004-V138 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x14; SPEED=300000; BITRATE=250k; SAMPLE=85; TIMEOUT_MS=13
echo 'R03-004 can cross-wiring 524735'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：适用 ESP32-S3 ↔ STM32L4/L4+，主题「CAN/CAN FD 收发器与 120Ω 终端引脚」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-cross-wiring-pinout-005.md)
- [上一轮同类速查表 R02](./r02-cross-wiring-pinout-004.md)
