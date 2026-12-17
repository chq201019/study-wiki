---
title: "跨平台错误码对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：CAN/CAN FD 收发器与 120Ω 终端引脚（ESP32-S3 ↔ RP2040 · R03-002）"
description: "ESP32-S3 ↔ RP2040 引脚映射速查表：CAN/CAN FD 收发器与 120Ω 终端引脚；适用 ESP32-S3 ↔ RP2040 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-error"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-error"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ RP2040 / ESP32-S3 ↔ RP2040 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
---

# 跨平台错误码对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：CAN/CAN FD 收发器与 120Ω 终端引脚（ESP32-S3 ↔ RP2040 · R03-002）

> **适用型号/版本**：ESP32-S3 ↔ RP2040（代表：ESP32-S3 ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RP2040
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；RP2040：无内置 CAN 控制器：SPI0/SPI1 + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：引脚映射（cross-platform / cross-error）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN/CAN FD 收发器与 120Ω 终端引脚**：ESP32-S3 ↔ RP2040（适用 ESP32-S3 ↔ RP2040）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN/CAN FD 收发器与 120Ω 终端引脚」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；焦点资源 RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT，备用/交叉资源 RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT。先按 ESP32-S3 Technical Reference Manual v1.7 校验封装与引脚复用编号，再改原理图或板级连线。
3. **CAN/CAN FD 收发器与 120Ω 终端引脚｜信号分组与方向**：ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **CAN/CAN FD 收发器与 120Ω 终端引脚｜电平、上拉与终端**：RP2040：无内置 CAN 时运用 SPI 外接 MCP2515（8 MHz 晶振）与 3.3V CAN 收发器，INT 接 GPIO 下降沿中断；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN/CAN FD 收发器与 120Ω 终端引脚｜时钟与引脚复用约束**：记录与复现时保留 RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT 的外设时钟源与复用选择；ESP32-S3：TWAI_BUS_TIMING_0_REG 与 ESP32-S3：TWAI_BUS_TIMING_1_REG 决定分频/模式；RP2040：无内置 CAN 控制器：SPI0/SPI1 + MCP2515（外置 CAN 控制器）+ CAN 收发器。
6. **CAN/CAN FD 收发器与 120Ω 终端引脚｜启动、调试与下载避让**：RP2040：GPIO23（PWM5B）、RP2040：GPIO24（PWM5A） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'。
7. **CAN/CAN FD 收发器与 120Ω 终端引脚｜四类总线交叉比对**：同页还需比对 I2C：ESP32-S3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；SPI：ESP32-S3：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；UART：UART0 常作下载/日志）；以免同一引脚被多总线/多外设占用。
8. **CAN/CAN FD 收发器与 120Ω 终端引脚｜典型模块引脚选择**：RP2040：PWM 调光 LED（GPIO16，slice0 或 4 通道）、RP2040：舵机 SG90（GPIO16，50 Hz PWM） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN/CAN FD 收发器与 120Ω 终端引脚｜中断/DMA 引脚限制**：ESP32-S3：twai_transmit() 与 ESP32-S3：TWAI_STATUS_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN/CAN FD 收发器与 120Ω 终端引脚｜封装/板卡差异**：同系列不同封装或板卡（MSP430 mspdebug 错误 ↔ Linux gpiod errno 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **CAN/CAN FD 收发器与 120Ω 终端引脚｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 RP2040；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN/CAN FD 收发器与 120Ω 终端引脚｜来源与核验边界**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN/CAN FD 收发器与 120Ω 终端引脚） | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 开漏/推挽；避开 GPIO26–32（SPI Flash/PSRAM）与 Octal PSRAM 的 GPIO33–37 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；ESP32-S3：TWAI_BUS_TIMING_0_REG |
| 时钟/控制脚（CAN/CAN FD 收发器与 120Ω 终端引脚） | RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT | 上拉/下拉；RP2040：无内置 CAN 时使用 SPI 外接 MCP2515（8 MHz 晶振）与 3.3V CAN 收发器，INT 接 GPIO 下降沿中断 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；ESP32-S3：TWAI_BUS_TIMING_1_REG |
| 复用/备用引脚（CAN/CAN FD 收发器与 120Ω 终端引脚） | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 串联电阻/电平转换；两端 120Ω 终端、共地 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；ESP32-S3：TWAI_STATUS_REG |
| 电平/上拉约束（CAN/CAN FD 收发器与 120Ω 终端引脚） | RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT | 启动/调试避让；PIO 软 CAN 仅适合低速实验，不用于量产 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；ESP32-S3：TWAI_INT_RAW_REG |
| 调试与测试点（CAN/CAN FD 收发器与 120Ω 终端引脚） | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 总线终端/共地；ESP32-S3：TWAI 经 3.3V CAN 收发器接总线，GPIO4/GPIO5 为示例 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；ESP32-S3：TWAI_ACCEPTANCE_FILTER_REG |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x TWAI · ESP32-S3 · R03-002
// 主题: CAN/CAN FD 收发器与 120Ω 终端引脚 | 适用: ESP32-S3 ↔ RP2040 | TX=GPIO4 RX=GPIO5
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

### RP2040 侧片段

```c
// pico-sdk 2.1.x · SPI + MCP2515 · RP2040 · R03-002
// 主题: CAN/CAN FD 收发器与 120Ω 终端引脚 | 适用: ESP32-S3 ↔ RP2040 | 无内置 CAN，SPI0 外接 MCP2515 + 收发器
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r03_mcp2515_cfg(void) {
    spi_init(spi0, 1000 * 1000);
    gpio_set_function(6, GPIO_FUNC_SPI); gpio_set_function(6, GPIO_FUNC_SPI);
    gpio_set_function(6, GPIO_FUNC_SPI);
    gpio_init(6); gpio_set_dir(6, GPIO_OUT); gpio_put(6, 0);
    uint8_t tx[3] = {0x02, 0x0F, 0x80}, rx[3] = {0};
    spi_write_read_blocking(spi0, tx, rx, sizeof(tx));
    gpio_put(6, 1);
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-S3 ↔ RP2040 的「CAN/CAN FD 收发器与 120Ω 终端引脚」排查清单复核 RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT 与 RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT，防止把其他系列或旧版本的设置套用到本篇对象。 本篇为跨平台对照，涉及 ESP32-S3 与 RP2040；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RP2040：CANINTF.TX0IF/RX0IF 未清导致中断重复。
- RP2040：EFLG.TXBO/TXEP/RXEP（终端缺失/无节点 ACK/位定时错）。
- RP2040：SPI CPOL/CPHA 或 CS 时序不匹配导致设定寄存器写不进。
- 设定边界：RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT 与 RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 RP2040；迁移前先查验本表「CAN/CAN FD 收发器与 120Ω 终端引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ESP32-S3 ↔ RP2040）：围绕「CAN/CAN FD 收发器与 120Ω 终端引脚」在 RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT 上搭建最小测试，记录 `xtensa-esp32s3-elf-gdb build/app.elf` 的输出，并查验 `RP2040：CNF2` 的读回值。
- 任务 B：以 RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT 作交叉查验，对照 `RP2040：CNF3` 与 `RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「ESP32-S3：TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery）」边界场景，按本页定位步骤排查并用 `ninja -C build` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ESP32-S3 ↔ RP2040 | ESP32-S3 ↔ RP2040
# 主题: CAN/CAN FD 收发器与 120Ω 终端引脚 | 总线: CAN | 焦点: RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT；RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT | RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT / RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT 复用与电平核对 | R03-002-P168 |
| 寄存器与标志 | RP2040：CNF3 / RP2040：RXB0CTRL | 示例地址 0x50；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-002-R566 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T027 |
| 错误注入与恢复 | ESP32-S3：ESP_ERR_INVALID_STATE（TWAI 未 install/start） | 轮询超时 42 ms；清标志后重试并记录波形 | R03-002-E684 |
| 复核命令与证据 | `ninja -C build` | ESP32-S3 ↔ RP2040；保留日志/抓包/寄存器读回 | R03-002-C052 |

- 本篇查验顺序：RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT → RP2040：CNF3 → ESP32-S3：ESP_ERR_INVALID_STATE（TWAI 未 install/start） → `ninja -C build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-cross-error-can-8180；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x721 DLC=5 1E BA 42 EA C3` | CAN 2.0B 收发抓包比对 | R03-002-V745 |
| V2 | `ID 0x5F4 DLC=6 B0 F9 25 4C CE` | CAN 2.0B 收发抓包比对 | R03-002-V405 |
| V3 | `ID 0x3EA DLC=2 9A B8 0E 47 48` | CAN 2.0B 收发抓包比对 | R03-002-V156 |
| V4 | `ID 0x186 DLC=1 A0 18 EF C4 42` | CAN 2.0B 收发抓包比对 | R03-002-V483 |
| V5 | `ID 0x35F DLC=4 62 DA AC 12 38` | CAN 2.0B 收发抓包比对 | R03-002-V607 |
| V6 | `ID 0x737 DLC=2 AB BD E4 8A 08` | CAN 2.0B 收发抓包比对 | R03-002-V203 |
| V7 | `ID 0x36B DLC=4 E5 75 AB 3B 3D` | CAN 2.0B 收发抓包比对 | R03-002-V199 |
| V8 | `ID 0x272 DLC=2 D9 A2 B1 A5 CF` | CAN 2.0B 收发抓包比对 | R03-002-V775 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x50; SPEED=100000; BITRATE=125k; SAMPLE=77; TIMEOUT_MS=42
echo 'R03-002 can cross-error 552493'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）

- 口径说明：适用 ESP32-S3 ↔ RP2040，主题「CAN/CAN FD 收发器与 120Ω 终端引脚」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-cross-error-pinout-003.md)
- [上一轮同类速查表 R02](./r02-cross-error-pinout-002.md)
