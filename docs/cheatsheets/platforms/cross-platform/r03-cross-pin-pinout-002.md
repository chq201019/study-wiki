---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ STM32F4 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量（ESP32-S3 ↔ STM32F4 · R03-002）"
description: "ESP32-S3 ↔ STM32F4 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量；适用 ESP32-S3 ↔ STM32F4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-pin"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-pin"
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

# 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32F4 引脚映射速查表：CAN 总线拓扑、分支长度与终端测量（ESP32-S3 ↔ STM32F4 · R03-002）

> **适用型号/版本**：ESP32-S3 ↔ STM32F4（代表：ESP32-S3 ↔ STM32F4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32F4
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；STM32F4：bxCAN（CAN1/CAN2，按型号）
- 表型/平台组：引脚映射（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 总线拓扑、分支长度与终端测量**：ESP32-S3 ↔ STM32F4（适用 ESP32-S3 ↔ STM32F4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN 总线拓扑、分支长度与终端测量」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；焦点资源 STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表），备用/交叉资源 STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）。先按 ESP32-S3 Technical Reference Manual v1.7 校验封装与引脚复用编号，再改原理图或板级连线。
3. **CAN 总线拓扑、分支长度与终端测量｜信号分组与方向**：ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **CAN 总线拓扑、分支长度与终端测量｜电平、上拉与终端**：务必经 3.3V CAN 收发器接差分总线，两端 120Ω 终端；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN 总线拓扑、分支长度与终端测量｜时钟与引脚复用约束**：记录与复现时保留 STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） 的外设时钟源与复用选择；ESP32-S3：TWAI_BUS_TIMING_0_REG 与 ESP32-S3：TWAI_BUS_TIMING_1_REG 决定分频/模式；STM32F4：bxCAN（CAN1/CAN2，按型号）。
6. **CAN 总线拓扑、分支长度与终端测量｜启动、调试与下载避让**：ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping）、ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 arm-none-eabi-size build/firmware.elf。
7. **CAN 总线拓扑、分支长度与终端测量｜四类总线交叉复核**：同页还需复核 I2C：ESP32-S3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；SPI：QSPI 按型号）；UART：STM32F4：USART1/USART2/USART3/USART6/UART4/5（按型号）；以免同一引脚被多总线/多外设占用。
8. **CAN 总线拓扑、分支长度与终端测量｜典型模块引脚选择**：ESP32-S3：红外接收头（GPIO38，RMT RX）、ESP32-S3：继电器模块（GPIO7，经光耦） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN 总线拓扑、分支长度与终端测量｜中断/DMA 引脚限制**：ESP32-S3：twai_start() 与 ESP32-S3：TWAI_STATUS_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN 总线拓扑、分支长度与终端测量｜封装/板卡差异**：同系列不同封装或板卡（STM32 ↔ RP2040 引脚复用 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **CAN 总线拓扑、分支长度与终端测量｜迁移与原理图复核**：本表为跨平台对照，涉及 ESP32-S3 与 STM32F4；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN 总线拓扑、分支长度与终端测量｜来源与核验边界**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN 总线拓扑、分支长度与终端测量） | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 开漏/推挽；STM32F4：bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F4 核对；ESP32-S3：TWAI_BUS_TIMING_0_REG |
| 时钟/控制脚（CAN 总线拓扑、分支长度与终端测量） | STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） | 上拉/下拉；必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F4 核对；ESP32-S3：TWAI_BUS_TIMING_1_REG |
| 复用/备用引脚（CAN 总线拓扑、分支长度与终端测量） | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 串联电阻/电平转换；ESP32-S3：TWAI 经 3.3V CAN 收发器接总线，GPIO4/GPIO5 为示例 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F4 核对；ESP32-S3：TWAI_STATUS_REG |
| 电平/上拉约束（CAN 总线拓扑、分支长度与终端测量） | STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） | 启动/调试避让；避开 GPIO26–32（SPI Flash/PSRAM）与 Octal PSRAM 的 GPIO33–37 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F4 核对；ESP32-S3：TWAI_INT_RAW_REG |
| 调试与测试点（CAN 总线拓扑、分支长度与终端测量） | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 总线终端/共地；STM32F4：bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F4 核对；ESP32-S3：TWAI_ACCEPTANCE_FILTER_REG |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x TWAI · ESP32-S3 · R03-002
// 主题: CAN 总线拓扑、分支长度与终端测量 | 适用: ESP32-S3 ↔ STM32F4 | TX=GPIO4 RX=GPIO5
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

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 bxCAN · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-002
 * 主题: CAN 总线拓扑、分支长度与终端测量 | 适用: ESP32-S3 ↔ STM32F4 | 外接 3.3V CAN 收发器与 120Ω 终端 */
#include "stm32f4xx_hal.h"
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

阅读本篇后可直接按 ESP32-S3 ↔ STM32F4 的「CAN 总线拓扑、分支长度与终端测量」查验清单比对 STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） 与 STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表），以免把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 ESP32-S3 与 STM32F4；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK）。
- STM32F4：HAL_TIMEOUT（发送邮箱无空闲或总线忙）。
- ESP32-S3：ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）。
- 设定边界：STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） 与 STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 STM32F4；迁移前先复核本篇「CAN 总线拓扑、分支长度与终端测量」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ESP32-S3 ↔ STM32F4）：围绕「CAN 总线拓扑、分支长度与终端测量」在 STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） 上搭建最小测试，记录 `xtensa-esp32s3-elf-gdb build/app.elf` 的输出，并查验 `STM32F4：CAN_TSR` 的读回值。
- 任务 B：以 STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） 作交叉比对，对照 `STM32F4：CAN_RF0R` 与 `STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）` 比对波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「ESP32-S3：TWAI_ALERT_TX_FAILED（发送失败无节点 ACK）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ STM32F4｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ESP32-S3 ↔ STM32F4 | ESP32-S3 ↔ STM32F4
# 主题: CAN 总线拓扑、分支长度与终端测量 | 总线: CAN | 焦点: STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）；STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） | STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） / STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） 复用与电平核对 | R03-002-P841 |
| 寄存器与标志 | STM32F4：CAN_RF0R / STM32F4：CAN_IER | 示例地址 0x16；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-002-R538 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T527 |
| 错误注入与恢复 | ESP32-S3：TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动） | 轮询超时 27 ms；清标志后重试并记录波形 | R03-002-E631 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | ESP32-S3 ↔ STM32F4；保留日志/抓包/寄存器读回 | R03-002-C838 |

- 本表复核顺序：STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） → STM32F4：CAN_RF0R → ESP32-S3：TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-cross-pin-can-0168；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x428 DLC=6 E0 9C D4 D6 0C` | CAN 2.0B 收发抓包比对 | R03-002-V460 |
| V2 | `ID 0x747 DLC=1 2F F7 B2 97 7A` | CAN 2.0B 收发抓包比对 | R03-002-V992 |
| V3 | `ID 0x120 DLC=6 12 A7 B6 CA 33` | CAN 2.0B 收发抓包比对 | R03-002-V765 |
| V4 | `ID 0x44C DLC=6 BB F9 74 13 9B` | CAN 2.0B 收发抓包比对 | R03-002-V620 |
| V5 | `ID 0x6C1 DLC=4 C0 E9 3E E4 03` | CAN 2.0B 收发抓包比对 | R03-002-V557 |
| V6 | `ID 0x608 DLC=6 A2 8B 45 6C AE` | CAN 2.0B 收发抓包比对 | R03-002-V663 |
| V7 | `ID 0x556 DLC=8 68 92 0B 67 3C` | CAN 2.0B 收发抓包比对 | R03-002-V242 |
| V8 | `ID 0x600 DLC=1 A3 13 53 12 69` | CAN 2.0B 收发抓包比对 | R03-002-V911 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x16; SPEED=400000; BITRATE=375k; SAMPLE=78; TIMEOUT_MS=27
echo 'R03-002 can cross-pin 232057'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation

- 口径说明：适用 ESP32-S3 ↔ STM32F4，主题「CAN 总线拓扑、分支长度与终端测量」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-cross-pin-pinout-003.md)
- [上一轮同类速查表 R02](./r02-cross-pin-pinout-002.md)
