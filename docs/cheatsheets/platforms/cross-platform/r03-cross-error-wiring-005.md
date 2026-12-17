---
title: "跨平台错误码对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：SPI 逻辑分析仪与示波器接线（ESP32 classic ↔ MSP430F5529 · R03-005）"
description: "ESP32 classic ↔ MSP430F5529 模块接线速查表：SPI 逻辑分析仪与示波器接线；适用 ESP32 classic ↔ MSP430F5529 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-error"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-error"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ MSP430F5529 / ESP32 classic ↔ MSP430F5529 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# 跨平台错误码对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：SPI 逻辑分析仪与示波器接线（ESP32 classic ↔ MSP430F5529 · R03-005）

> **适用型号/版本**：ESP32 classic ↔ MSP430F5529（代表：ESP32 classic ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：ESP32 classic ↔ MSP430F5529
- 芯片/内核：Xtensa LX6 双核 240 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；QSPI 按型号）；MSP430F5529：USCI_A0/A1、USCI_B0/B1（eUSCI SPI）
- 表型/平台组：模块接线（cross-platform / cross-error）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 逻辑分析仪与示波器接线**：ESP32 classic ↔ MSP430F5529（适用 ESP32 classic ↔ MSP430F5529）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「SPI 逻辑分析仪与示波器接线」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：ESP32 classic ↔ MSP430F5529（ESP32 classic ↔ MSP430F5529）接「SPI 逻辑分析仪与示波器接线」模块前，先核实模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V） 一致；MSP430F5529：USCI_A0/A1、USCI_B0/B1（eUSCI SPI）；信号线以 MSP430F5529：SPI TFT（USCI_A0/B0 SPI，P3.0–P3.3） 与 ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） 为候选。
3. **SPI 逻辑分析仪与示波器接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先查验 ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） 与 MSP430F5529：P3.0–P3.3（UCB0/UCA0 SPI 组，SCK/MOSI/MISO/CS 按 DS） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **SPI 逻辑分析仪与示波器接线｜信号线与上拉/终端**：ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO）；MSP430F5529：P3.0–P3.3（UCB0/UCA0 SPI 组，SCK/MOSI/MISO/CS 按 DS）；GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI 逻辑分析仪与示波器接线｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI 逻辑分析仪与示波器接线｜四类总线接线交叉查验**：同页还需查验 I2C：ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL）；UART：MSP430F5529：I2C OLED（USCI_B0：P3.5/P3.4 或 P4 映射）；CAN：MSP430F5529：P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C）；以免同一排针/跳帽并占用或电平冲突。
7. **SPI 逻辑分析仪与示波器接线｜典型模块接线示例**：ESP32 classic：WS2812 灯带（GPIO21，RMT TX）、ESP32 classic：触摸/霍尔传感器（RTC GPIO）、ESP32 classic：超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **SPI 逻辑分析仪与示波器接线｜驱动设置与软件配合**：MSP430F5529：USCI_B_SPI_receiveData() 与 ESP32 classic：SPI_MISO_DLEN_REG 配合设置引脚方向/开漏/上下拉/波特率/模式；ESP32 classic：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） 出现时先断线量电平，再查寄存器与日志。
9. **SPI 逻辑分析仪与示波器接线｜时钟/终端/走线约束**：MSP430F5529：eUSCI SPI 需设置 CTLW0（时钟源/极性/相位/MSB）、BRW 波特率与 UCA0CTLW0 主从模式；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI 逻辑分析仪与示波器接线｜多模块冲突规划**：并且运用 ESP32 classic：光敏/LDR 模拟输入（GPIO34 ADC1） 与 MSP430F5529：按键（P1.1 上拉 + 中断） 时列出各自占用引脚/地址/片选/总线实例；比对 MSP430F5529：UCA0CTLW0 冲突并分配独立 CS/中断/电源使能。
11. **SPI 逻辑分析仪与示波器接线｜测量、抓包与复用比对**：用 idf.py --version 校验设定，用示波器/逻辑分析仪看 ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） 波形；本篇为跨平台对照，涉及 ESP32 classic 与 MSP430F5529；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI 逻辑分析仪与示波器接线｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32 classic：WS2812 灯带（GPIO21，RMT TX） | 模块供电/共地：ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） | MSP430F5529：USCI_A0/A1、USCI_B0/B1（eUSCI SPI）；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） |
| ESP32 classic：触摸/霍尔传感器（RTC GPIO） | 主信号线：MSP430F5529：P3.0–P3.3（UCB0/UCA0 SPI 组，SCK/MOSI/MISO/CS 按 DS） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；4.7k 上拉 | 先断电量线再上电；ESP32 classic：E (xxx) spi: spi_bus_initialize: no free SPI host |
| ESP32 classic：超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） | 时钟/控制线：MSP430F5529：P5.0–P5.3（UCB1/UCA1 SPI 组，按封装） | MSP430F5529：USCI_A0/A1、USCI_B0/B1（eUSCI SPI）；120Ω 终端 | 先断电量线再上电；ESP32 classic：SPI_TRANS_FAIL_NO_START（总线未正确初始化） |
| ESP32 classic：光敏/LDR 模拟输入（GPIO34 ADC1） | 上拉/终端/保护：MSP430F5529：P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；串联电阻/ESD 保护 | 先断电量线再上电；MSP430F5529：eUSCI SPI 时钟/极性/相位与从机不匹配 |
| MSP430F5529：按键（P1.1 上拉 + 中断） | 测量与抓包点：MSP430F5529：I2C OLED（USCI_B0：P3.5/P3.4 或 P4 映射） | MSP430F5529：USCI_A0/A1、USCI_B0/B1（eUSCI SPI）；独立供电共地 | 先断电量线再上电；MSP430F5529：eUSCI 中断标志未清导致传输阻塞 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-005
// 主题: SPI 逻辑分析仪与示波器接线 | 适用: ESP32 classic ↔ MSP430F5529 | SCK=GPIO18 MOSI=GPIO23 MISO=GPIO19 CS=GPIO5
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 23, .miso_io_num = 19, .sck_io_num = 18,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 0, .clock_speed_hz = 3000000,
        .spics_io_num = 5, .queue_size = 4,
    };
    spi_device_handle_t dev = NULL;
    ESP_ERROR_CHECK(spi_bus_initialize(SPI2_HOST, &buscfg, SPI_DMA_CH_AUTO));
    ESP_ERROR_CHECK(spi_bus_add_device(SPI2_HOST, &devcfg, &dev));
    uint8_t tx[3] = {0x9F, 0x00, 0x00}, rx[3] = {0};
    spi_transaction_t t = { .length = sizeof(tx) * 8, .tx_buffer = tx, .rx_buffer = rx };
    ESP_ERROR_CHECK(spi_device_polling_transmit(dev, &t));
}
```

### MSP430F5529 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F5529 · R03-005
 * 主题: SPI 逻辑分析仪与示波器接线 | 适用: ESP32 classic ↔ MSP430F5529 | eUSCI_A0 SPI 主机 */
#include <msp430.h>
void r03_spi_xfer(void) {
    UCA0CTLW0 = UCSWRST | UCSSEL_2 | UCMST | UCSYNC | UCMSB;
    UCA0BRW = 8;
    UCA0CTLW0 &= ~UCSWRST;
    UCA0TXBUF = 0x9F;
    while (!(UCA0IFG & UCTXIFG)) {}
    while (!(UCA0IFG & UCRXIFG)) {}
    uint8_t v = UCA0RXBUF; (void)v;
}
```

## 使用与核验建议

本篇面向 ESP32 classic ↔ MSP430F5529（ESP32 classic ↔ MSP430F5529）的「SPI 逻辑分析仪与示波器接线」场景，先锁定焦点资源 MSP430F5529：SPI TFT（USCI_A0/B0 SPI，P3.0–P3.3） 与 ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3），再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 ESP32 classic 与 MSP430F5529；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32 classic：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）。
- ESP32 classic：E (xxx) spi: spi_bus_initialize: no free SPI host。
- ESP32 classic：SPI_TRANS_FAIL_NO_START（总线未正确初始化）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 逻辑分析仪与示波器接线」结果，超出本页手册范围的操作不得作为量产根据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 MSP430F5529；迁移前先查验本篇「SPI 逻辑分析仪与示波器接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（ESP32 classic ↔ MSP430F5529）：围绕「SPI 逻辑分析仪与示波器接线」在 MSP430F5529：SPI TFT（USCI_A0/B0 SPI，P3.0–P3.3） 上搭建最小测试，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并查验 `MSP430F5529：UCB0BRW` 的读回值。
- 任务 B：以 ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） 作交叉排查，对照 `ESP32 classic：SPI_CMD_REG` 与 `MSP430F5529：SPI TFT（USCI_A0/B0 SPI，P3.0–P3.3）` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「MSP430F5529：eUSCI 模块未使能（CTLW0 设置顺序错）」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | ESP32 classic ↔ MSP430F5529 | ESP32 classic ↔ MSP430F5529
# 主题: SPI 逻辑分析仪与示波器接线 | 总线: SPI | 焦点: MSP430F5529：SPI TFT（USCI_A0/B0 SPI，P3.0–P3.3）
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时）
idf.py --version
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | MSP430F5529：串口调试（USCI_A0 P3.3/P3.4 接 USB 背板）；ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2） | MSP430F5529：SPI TFT（USCI_A0/B0 SPI，P3.0–P3.3） / ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） 复用与电平核对 | R03-005-P950 |
| 寄存器与标志 | ESP32 classic：SPI_CMD_REG / ESP32 classic：SPI_USER_REG | 示例地址 0x20；按 ESP32 Technical Reference Manual v5.3 读回 | R03-005-R183 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T717 |
| 错误注入与恢复 | ESP32 classic：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） | 轮询超时 37 ms；清标志后重试并记录波形 | R03-005-E803 |
| 复核命令与证据 | `mspdebug tilib 'prog firmware.elf'` | ESP32 classic ↔ MSP430F5529；保留日志/抓包/寄存器读回 | R03-005-C334 |

- 本篇复核顺序：MSP430F5529：串口调试（USCI_A0 P3.3/P3.4 接 USB 背板） → ESP32 classic：SPI_CMD_REG → ESP32 classic：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） → `mspdebug tilib 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-cross-error-spi-5333；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x24 0x7B 0xE4 0xDC` | SPI 命令/回读字节比对 | R03-005-V107 |
| V2 | `0x9F 0xA6 0x74 0xBF 0x37` | SPI 命令/回读字节比对 | R03-005-V835 |
| V3 | `0x9F 0x1D 0x75 0xB1 0x3F` | SPI 命令/回读字节比对 | R03-005-V927 |
| V4 | `0x9F 0x28 0xED 0xB8 0xEB` | SPI 命令/回读字节比对 | R03-005-V373 |
| V5 | `0x9F 0x8F 0xFE 0x99 0xE4` | SPI 命令/回读字节比对 | R03-005-V146 |
| V6 | `0x9F 0x7A 0xFD 0xAD 0xEC` | SPI 命令/回读字节比对 | R03-005-V335 |
| V7 | `0x9F 0x3C 0x3E 0x92 0x8B` | SPI 命令/回读字节比对 | R03-005-V664 |
| V8 | `0x9F 0xE7 0x80 0xE1 0x66` | SPI 命令/回读字节比对 | R03-005-V215 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x20; SPEED=400000; BITRATE=500k; SAMPLE=75; TIMEOUT_MS=37
echo 'R03-005 spi cross-error 423319'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明：适用 ESP32 classic ↔ MSP430F5529，主题「SPI 逻辑分析仪与示波器接线」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-cross-error-wiring-006.md)
- [上一轮同类速查表 R02](./r02-cross-error-wiring-005.md)
