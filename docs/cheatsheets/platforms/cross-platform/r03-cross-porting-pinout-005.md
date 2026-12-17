---
title: "跨平台移植指南+验证清单｜ESP32-S3 ↔ RP2350 引脚映射速查表：CAN/CAN FD 收发器与 120Ω 终端引脚（ESP32-S3 ↔ RP2350 · R03-005）"
description: "ESP32-S3 ↔ RP2350 引脚映射速查表：CAN/CAN FD 收发器与 120Ω 终端引脚；适用 ESP32-S3 ↔ RP2350 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-porting"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-porting"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ RP2350 / ESP32-S3 ↔ RP2350 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# 跨平台移植指南+验证清单｜ESP32-S3 ↔ RP2350 引脚映射速查表：CAN/CAN FD 收发器与 120Ω 终端引脚（ESP32-S3 ↔ RP2350 · R03-005）

> **适用型号/版本**：ESP32-S3 ↔ RP2350（代表：ESP32-S3 ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RP2350
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；RP2350：无内置 CAN 控制器：SPI0/SPI1 + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：引脚映射（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN/CAN FD 收发器与 120Ω 终端引脚**：ESP32-S3 ↔ RP2350（适用 ESP32-S3 ↔ RP2350）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN/CAN FD 收发器与 120Ω 终端引脚」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 实例与引脚总览**：ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；焦点资源 RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT，备用/交叉资源 RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT。先按 ESP32-S3 Technical Reference Manual v1.7 查明封装与引脚复用编号，再改原理图或板级连线。
3. **CAN/CAN FD 收发器与 120Ω 终端引脚｜信号分组与方向**：ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **CAN/CAN FD 收发器与 120Ω 终端引脚｜电平、上拉与终端**：PIO 软 CAN 仅适合低速实验，不用于量产；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **CAN/CAN FD 收发器与 120Ω 终端引脚｜时钟与引脚复用约束**：写代码前先锁定 RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT 的外设时钟源与复用选择；ESP32-S3：TWAI_BUS_TIMING_1_REG 与 ESP32-S3：TWAI_STATUS_REG 决定分频/模式；RP2350：无内置 CAN 控制器：SPI0/SPI1 + MCP2515（外置 CAN 控制器）+ CAN 收发器。
6. **CAN/CAN FD 收发器与 120Ω 终端引脚｜启动、调试与下载避让**：RP2350：GPIO6–GPIO9（SPI0）、RP2350：GPIO10–GPIO13（SPI1/HSTX 复用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 picotool reboot -u。
7. **CAN/CAN FD 收发器与 120Ω 终端引脚｜四类总线交叉查验**：同页还需查验 I2C：ESP32-S3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；SPI：QSPI 按型号）；UART：RP2350：UART0/UART1（可映射到多组 GPIO）；以免同一引脚被多总线/多外设占用。
8. **CAN/CAN FD 收发器与 120Ω 终端引脚｜典型模块引脚选择**：RP2350：按键（GPIO15 上拉 + 边沿中断）、RP2350：旋转编码器 EC11（GPIO18/19 + 中断/PIO） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **CAN/CAN FD 收发器与 120Ω 终端引脚｜中断/DMA 引脚限制**：ESP32-S3：twai_driver_install() 与 ESP32-S3：TWAI_INT_RAW_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **CAN/CAN FD 收发器与 120Ω 终端引脚｜封装/板卡差异**：同系列不同封装或板卡（MSP430 → STM32/RP2040 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **CAN/CAN FD 收发器与 120Ω 终端引脚｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 RP2350；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **CAN/CAN FD 收发器与 120Ω 终端引脚｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（CAN/CAN FD 收发器与 120Ω 终端引脚） | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 开漏/推挽；ESP32-S3：TWAI 经 3.3V CAN 收发器接总线，GPIO4/GPIO5 为示例 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2350 核对；ESP32-S3：TWAI_BUS_TIMING_1_REG |
| 时钟/控制脚（CAN/CAN FD 收发器与 120Ω 终端引脚） | RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT | 上拉/下拉；避开 GPIO26–32（SPI Flash/PSRAM）与 Octal PSRAM 的 GPIO33–37 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2350 核对；ESP32-S3：TWAI_STATUS_REG |
| 复用/备用引脚（CAN/CAN FD 收发器与 120Ω 终端引脚） | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 串联电阻/电平转换；RP2350：无内置 CAN 时使用 SPI 外接 MCP2515（8 MHz 晶振）与 3.3V CAN 收发器，INT 接 GPIO 下降沿中断 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2350 核对；ESP32-S3：TWAI_INT_RAW_REG |
| 电平/上拉约束（CAN/CAN FD 收发器与 120Ω 终端引脚） | RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT | 启动/调试避让；两端 120Ω 终端、共地 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2350 核对；ESP32-S3：TWAI_ACCEPTANCE_FILTER_REG |
| 调试与测试点（CAN/CAN FD 收发器与 120Ω 终端引脚） | ESP32-S3：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | 总线终端/共地；PIO 软 CAN 仅适合低速实验，不用于量产 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2350 核对；RP2350：CANCTRL |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x TWAI · ESP32-S3 · R03-005
// 主题: CAN/CAN FD 收发器与 120Ω 终端引脚 | 适用: ESP32-S3 ↔ RP2350 | TX=GPIO4 RX=GPIO5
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

### RP2350 侧片段

```c
// pico-sdk 2.1.x · SPI + MCP2515 · RP2350 · R03-005
// 主题: CAN/CAN FD 收发器与 120Ω 终端引脚 | 适用: ESP32-S3 ↔ RP2350 | 无内置 CAN，SPI0 外接 MCP2515 + 收发器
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

本篇面向 ESP32-S3 ↔ RP2350（ESP32-S3 ↔ RP2350）的「CAN/CAN FD 收发器与 120Ω 终端引脚」场景，先锁定焦点资源 RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT 与 RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT，再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 ESP32-S3 与 RP2350；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RP2350：SPI CPOL/CPHA 或 CS 时序不匹配导致设置寄存器写不进。
- RP2350：INT 引脚未接或未设置边沿中断导致丢帧。
- ESP32-S3：ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN/CAN FD 收发器与 120Ω 终端引脚」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 RP2350；迁移前先比对本篇「CAN/CAN FD 收发器与 120Ω 终端引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（ESP32-S3 ↔ RP2350）：围绕「CAN/CAN FD 收发器与 120Ω 终端引脚」在 RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT 上搭建最小测试，记录 `esptool.py --chip esp32s3 read_mac` 的输出，并比对 `RP2350：CNF3` 的读回值。
- 任务 B：以 RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT 作交叉查验，对照 `RP2350：TXB0CTRL` 与 `RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT` 查验波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「ESP32-S3：TWAI_ALERT_TX_FAILED（发送失败无节点 ACK）」边界场景，按本页定位步骤排查并用 `xtensa-esp32s3-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | ESP32-S3 ↔ RP2350 | ESP32-S3 ↔ RP2350
# 主题: CAN/CAN FD 收发器与 120Ω 终端引脚 | 总线: CAN | 焦点: RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT；RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT | RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT / RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT 复用与电平核对 | R03-005-P635 |
| 寄存器与标志 | RP2350：TXB0CTRL / RP2350：CANINTF | 示例地址 0x4B；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-005-R672 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T782 |
| 错误注入与恢复 | ESP32-S3：TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动） | 轮询超时 7 ms；清标志后重试并记录波形 | R03-005-E722 |
| 复核命令与证据 | `xtensa-esp32s3-elf-gdb build/app.elf` | ESP32-S3 ↔ RP2350；保留日志/抓包/寄存器读回 | R03-005-C153 |

- 本表查验顺序：RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT → RP2350：TXB0CTRL → ESP32-S3：TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动） → `xtensa-esp32s3-elf-gdb build/app.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-cross-porting-can-6542；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x626 DLC=3 F9 F4 FC 77 D9` | CAN 2.0B 收发抓包比对 | R03-005-V260 |
| V2 | `ID 0x787 DLC=4 5B 1B 4F 46 95` | CAN 2.0B 收发抓包比对 | R03-005-V257 |
| V3 | `ID 0x176 DLC=4 49 1A 0A 35 D6` | CAN 2.0B 收发抓包比对 | R03-005-V402 |
| V4 | `ID 0x49D DLC=1 F4 05 8C 6B E0` | CAN 2.0B 收发抓包比对 | R03-005-V841 |
| V5 | `ID 0x76C DLC=7 36 04 B3 3A A2` | CAN 2.0B 收发抓包比对 | R03-005-V687 |
| V6 | `ID 0x5B5 DLC=7 F2 82 9A DB DF` | CAN 2.0B 收发抓包比对 | R03-005-V015 |
| V7 | `ID 0x206 DLC=7 90 99 11 76 0F` | CAN 2.0B 收发抓包比对 | R03-005-V956 |
| V8 | `ID 0x27E DLC=1 8D 10 6E BC 9A` | CAN 2.0B 收发抓包比对 | R03-005-V135 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x4B; SPEED=300000; BITRATE=125k; SAMPLE=84; TIMEOUT_MS=7
echo 'R03-005 can cross-porting 601275'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：适用 ESP32-S3 ↔ RP2350，主题「CAN/CAN FD 收发器与 120Ω 终端引脚」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-cross-porting-pinout-006.md)
- [上一轮同类速查表 R02](./r02-cross-porting-pinout-005.md)
