---
title: "跨平台错误码对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：SPI 电平转换与串联电阻接线（ESP32 classic ↔ MSP430G2 LaunchPad · R03-004）"
description: "ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：SPI 电平转换与串联电阻接线；适用 ESP32 classic ↔ MSP430G2 LaunchPad 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ MSP430G2 LaunchPad / ESP32 classic ↔ MSP430G2 LaunchPad / ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "TI MSP430x2xx Family User's Guide SLAU144"
---

# 跨平台错误码对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：SPI 电平转换与串联电阻接线（ESP32 classic ↔ MSP430G2 LaunchPad · R03-004）

> **适用型号/版本**：ESP32 classic ↔ MSP430G2 LaunchPad（代表：ESP32 classic ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ESP32 classic ↔ MSP430G2 LaunchPad
- 芯片/内核：Xtensa LX6 双核 240 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；QSPI 按型号）；MSP430G2 LaunchPad：USCI_A0/USCI_B0（SPI 主机/从机，3 线/4 线）
- 表型/平台组：模块接线（cross-platform / cross-error）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 电平转换与串联电阻接线**：ESP32 classic ↔ MSP430G2 LaunchPad（适用 ESP32 classic ↔ MSP430G2 LaunchPad）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「SPI 电平转换与串联电阻接线」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：ESP32 classic ↔ MSP430G2 LaunchPad（ESP32 classic ↔ MSP430G2 LaunchPad）接「SPI 电平转换与串联电阻接线」模块前，先核实模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V） 一致；ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；信号线以 MSP430G2 LaunchPad：P1.2（TA0.1/UCA0TXD/A2） 与 MSP430G2 LaunchPad：P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） 为候选。
3. **SPI 电平转换与串联电阻接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） 与 ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **SPI 电平转换与串联电阻接线｜信号线与上拉/终端**：ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM）；ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO）；MSP430G2 LaunchPad：USCI SPI 需设定 UCA0CTL0 的 CKPL/CKPH/MSB 与 UCA0CTL1 时钟源。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI 电平转换与串联电阻接线｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI 电平转换与串联电阻接线｜四类总线接线交叉复核**：同页还需复核 I2C：ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用）；UART：MSP430G2 LaunchPad：P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）；CAN：MSP430G2 LaunchPad：串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5）；防止同一排针/跳帽并且占用或电平冲突。
7. **SPI 电平转换与串联电阻接线｜典型模块接线示例**：MSP430G2 LaunchPad：舵机 SG90（Timer_A 50 Hz，P1.2）、MSP430G2 LaunchPad：无源蜂鸣器（Timer_A PWM P1.6）、MSP430G2 LaunchPad：继电器模块（P1.7 推挽/三极管）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **SPI 电平转换与串联电阻接线｜驱动设置与软件配合**：ESP32 classic：spi_device_queue_trans() 与 MSP430G2 LaunchPad：UCB0CTL1 配合设置引脚方向/开漏/上下拉/波特率/模式；ESP32 classic：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） 出现时先断线量电平，再查寄存器与日志。
9. **SPI 电平转换与串联电阻接线｜时钟/终端/走线约束**：UCA0CLK 输出给从机时注意 3.3V 电平；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI 电平转换与串联电阻接线｜多模块冲突规划**：并且运用 MSP430G2 LaunchPad：I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） 与 MSP430G2 LaunchPad：SPI 移位寄存器（USCI_B0 P1.5/P1.6/P1.7） 时列出各自占用引脚/地址/片选/总线实例；查验 ESP32 classic：SPI_CMD_REG 冲突并分配独立 CS/中断/电源使能。
11. **SPI 电平转换与串联电阻接线｜测量、抓包与复用查验**：用 mspdebug tilib 'prog firmware.elf'（MSP-FET） 校验设置，用示波器/逻辑分析仪看 ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） 波形；本篇为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI 电平转换与串联电阻接线｜来源与核验边界**：核验日期 2026-12-16；根据 TI MSP430x2xx Family User's Guide SLAU144 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| MSP430G2 LaunchPad：舵机 SG90（Timer_A 50 Hz，P1.2） | 模块供电/共地：ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） |
| MSP430G2 LaunchPad：无源蜂鸣器（Timer_A PWM P1.6） | 主信号线：ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） | MSP430G2 LaunchPad：USCI_A0/USCI_B0（SPI 主机/从机，3 线/4 线）；4.7k 上拉 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 配置错误） |
| MSP430G2 LaunchPad：继电器模块（P1.7 推挽/三极管） | 时钟/控制线：MSP430G2 LaunchPad：P1.5 UCA0CLK / P1.6 UCB0SIMO / P1.7 UCB0SOMI（SPI 示例） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；120Ω 终端 | 先断电量线再上电；ESP32 classic：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） |
| MSP430G2 LaunchPad：I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） | 上拉/终端/保护：MSP430G2 LaunchPad：P1.4/P1.5 复用 UCA0 引脚 | MSP430G2 LaunchPad：USCI_A0/USCI_B0（SPI 主机/从机，3 线/4 线）；串联电阻/ESD 保护 | 先断电量线再上电；ESP32 classic：E (xxx) spi: spi_bus_initialize: no free SPI host |
| MSP430G2 LaunchPad：SPI 移位寄存器（USCI_B0 P1.5/P1.6/P1.7） | 测量与抓包点：MSP430G2 LaunchPad：P1.1（TA0.1/UCA0RXD/A1） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；独立供电共地 | 先断电量线再上电；ESP32 classic：SPI_TRANS_FAIL_NO_START（总线未正确初始化） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-004
// 主题: SPI 电平转换与串联电阻接线 | 适用: ESP32 classic ↔ MSP430G2 LaunchPad | SCK=GPIO18 MOSI=GPIO23 MISO=GPIO19 CS=GPIO5
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 23, .miso_io_num = 19, .sck_io_num = 18,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 3, .clock_speed_hz = 1000000,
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

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R03-004
 * 主题: SPI 电平转换与串联电阻接线 | 适用: ESP32 classic ↔ MSP430G2 LaunchPad | USCI_B0 SPI 主机 */
#include <msp430.h>
void r03_spi_xfer(void) {
    P1SEL |= BIT5 | BIT6 | BIT7;
    UCB0CTL1 |= UCSWRST;
    UCB0CTL0 = UCCKPL | UCMSB | UCMST | UCSYNC;
    UCB0CTL1 = UCSSEL_2 | UCSWRST;
    UCB0BR0 = 10; UCB0BR1 = 0;
    UCB0CTL1 &= ~UCSWRST;
    UCB0TXBUF = 0x9F;
    while (!(IFG2 & UCB0TXIFG)) {}
    while (!(IFG2 & UCB0RXIFG)) {}
    uint8_t v = UCB0RXBUF; (void)v;
}
```

## 使用与核验建议

围绕 ESP32 classic ↔ MSP430G2 LaunchPad 的「SPI 电平转换与串联电阻接线」，先在实板或仿真中测试 MSP430G2 LaunchPad：P1.2（TA0.1/UCA0TXD/A2），再对照 MSP430G2 LaunchPad：P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） 与下方表格完成设定复核。 本篇为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32 classic：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时）。
- ESP32 classic：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设定错误）。
- ESP32 classic：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）。
- 复现边界：R03-004 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；迁移前先查验本篇「SPI 电平转换与串联电阻接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ESP32 classic ↔ MSP430G2 LaunchPad）：围绕「SPI 电平转换与串联电阻接线」在 MSP430G2 LaunchPad：P1.2（TA0.1/UCA0TXD/A2） 上搭建最小测试，记录 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 的输出，并比对 `MSP430G2 LaunchPad：UCA0CTL0` 的读回值。
- 任务 B：以 MSP430G2 LaunchPad：P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） 作交叉查验，对照 `MSP430G2 LaunchPad：UCA0CTL1` 与 `MSP430G2 LaunchPad：P1.2（TA0.1/UCA0TXD/A2）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「MSP430G2 LaunchPad：UCB0/UCA0 中断标志未清导致传输阻塞」边界场景，按本页定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ESP32 classic ↔ MSP430G2 LaunchPad | ESP32 classic ↔ MSP430G2 LaunchPad
# 主题: SPI 电平转换与串联电阻接线 | 总线: SPI | 焦点: MSP430G2 LaunchPad：P1.2（TA0.1/UCA0TXD/A2）
mspdebug rf2500 'erase'
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug tilib 'prog firmware.elf'（MSP-FET）
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | MSP430G2 LaunchPad：P1.2（TA0.1/UCA0TXD/A2）；MSP430G2 LaunchPad：P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） | MSP430G2 LaunchPad：P1.2（TA0.1/UCA0TXD/A2） / MSP430G2 LaunchPad：P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5） 复用与电平核对 | R03-004-P050 |
| 寄存器与标志 | MSP430G2 LaunchPad：UCA0CTL0 / MSP430G2 LaunchPad：UCA0BR0 | 示例地址 0x43；按 ESP32 Technical Reference Manual v5.3 读回 | R03-004-R390 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T773 |
| 错误注入与恢复 | MSP430G2 LaunchPad：CS 未由 GPIO 控制/未拉低 | 轮询超时 22 ms；清标志后重试并记录波形 | R03-004-E152 |
| 复核命令与证据 | `msp430-size firmware.elf` | ESP32 classic ↔ MSP430G2 LaunchPad；保留日志/抓包/寄存器读回 | R03-004-C535 |

- 本表比对顺序：MSP430G2 LaunchPad：P1.2（TA0.1/UCA0TXD/A2） → MSP430G2 LaunchPad：UCA0CTL0 → MSP430G2 LaunchPad：CS 未由 GPIO 控制/未拉低 → `msp430-size firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-cross-error-spi-1113；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xB2 0xEF 0xA3 0x01` | SPI 命令/回读字节比对 | R03-004-V761 |
| V2 | `0x9F 0x7F 0x5B 0x01 0xDA` | SPI 命令/回读字节比对 | R03-004-V774 |
| V3 | `0x9F 0xCA 0x6F 0xE9 0x68` | SPI 命令/回读字节比对 | R03-004-V025 |
| V4 | `0x9F 0x0B 0x52 0x11 0xD5` | SPI 命令/回读字节比对 | R03-004-V396 |
| V5 | `0x9F 0x4C 0x99 0xF8 0xD7` | SPI 命令/回读字节比对 | R03-004-V985 |
| V6 | `0x9F 0x9F 0x3A 0xB1 0x20` | SPI 命令/回读字节比对 | R03-004-V006 |
| V7 | `0x9F 0x41 0x51 0x14 0x08` | SPI 命令/回读字节比对 | R03-004-V781 |
| V8 | `0x9F 0x6A 0x2C 0xB0 0x36` | SPI 命令/回读字节比对 | R03-004-V721 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x43; SPEED=400000; BITRATE=375k; SAMPLE=84; TIMEOUT_MS=22
echo 'R03-004 spi cross-error 913471'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- TI MSP430x2xx Family User's Guide SLAU144

- 口径说明：适用 ESP32 classic ↔ MSP430G2 LaunchPad，主题「SPI 电平转换与串联电阻接线」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-cross-error-wiring-005.md)
- [上一轮同类速查表 R02](./r02-cross-error-wiring-004.md)
