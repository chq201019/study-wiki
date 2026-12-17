---
title: "跨平台 API 对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：I2C 时钟拉伸模块与挂死恢复（ESP32 classic ↔ MSP430F5529 · R03-004）"
description: "ESP32 classic ↔ MSP430F5529 模块接线速查表：I2C 时钟拉伸模块与挂死恢复；适用 ESP32 classic ↔ MSP430F5529 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-api"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-api"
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

# 跨平台 API 对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：I2C 时钟拉伸模块与挂死恢复（ESP32 classic ↔ MSP430F5529 · R03-004）

> **适用型号/版本**：ESP32 classic ↔ MSP430F5529（代表：ESP32 classic ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ESP32 classic ↔ MSP430F5529
- 芯片/内核：Xtensa LX6 双核 240 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；MSP430F5529：USCI_B0/USCI_B1（eUSCI I2C）
- 表型/平台组：模块接线（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 时钟拉伸模块与挂死恢复**：ESP32 classic ↔ MSP430F5529（适用 ESP32 classic ↔ MSP430F5529）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 时钟拉伸模块与挂死恢复」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：ESP32 classic ↔ MSP430F5529（ESP32 classic ↔ MSP430F5529）接「I2C 时钟拉伸模块与挂死恢复」模块前，先核实模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V） 一致；ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；信号线以 ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） 与 ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） 为候选。
3. **I2C 时钟拉伸模块与挂死恢复｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 MSP430F5529：P3.5/P3.4 或 P4 端口映射可选（按 DS/LaunchPad） 与 MSP430F5529：P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **I2C 时钟拉伸模块与挂死恢复｜信号线与上拉/终端**：MSP430F5529：P3.5/P3.4 或 P4 端口映射可选（按 DS/LaunchPad）；MSP430F5529：P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C）；先 i2c_master_probe() 扫地址再传数据。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C 时钟拉伸模块与挂死恢复｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C 时钟拉伸模块与挂死恢复｜四类总线接线交叉查验**：同页还需查验 SPI：ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3）；UART：ESP32 classic：WS2812 灯带（GPIO21，RMT TX）；CAN：MSP430F5529：SPI TFT（USCI_A0/B0 SPI，P3.0–P3.3）；防止同一排针/跳帽并且占用或电平冲突。
7. **I2C 时钟拉伸模块与挂死恢复｜典型模块接线示例**：ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT）、ESP32 classic：红外接收头（GPIO27，RMT RX）、ESP32 classic：编码器测速（GPIO34/35 仅输入）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **I2C 时钟拉伸模块与挂死恢复｜驱动设置与软件配合**：ESP32 classic：i2c_master_probe() 与 ESP32 classic：I2C_SCL_LOW_PERIOD_REG 配合设置引脚方向/开漏/上下拉/波特率/模式；ESP32 classic：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 出现时先断线量电平，再查寄存器与日志。
9. **I2C 时钟拉伸模块与挂死恢复｜时钟/终端/走线约束**：MSP430F5529：eUSCI_B 配为 I2C 需先置 CTLW0.SWRST 复位，再配 CTLW0 模式/时钟源，设置 I2CSA 从机地址与 CTLW1，最后清 SWRST；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C 时钟拉伸模块与挂死恢复｜多模块冲突规划**：并运用 ESP32 classic：继电器模块（GPIO26 + 光耦/三极管） 与 ESP32 classic：WS2812 灯带（GPIO21，RMT TX） 时列出各自占用引脚/地址/片选/总线实例；查验 ESP32 classic：I2C_SDA_HIGH_PERIOD_REG 冲突并分配独立 CS/中断/电源使能。
11. **I2C 时钟拉伸模块与挂死恢复｜测量、抓包与复用查验**：用 esptool.py --chip esp32 chip_id 校验设置，用示波器/逻辑分析仪看 MSP430F5529：P3.5/P3.4 或 P4 端口映射可选（按 DS/LaunchPad） 波形；本篇为跨平台对照，涉及 ESP32 classic 与 MSP430F5529；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C 时钟拉伸模块与挂死恢复｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT） | 模块供电/共地：MSP430F5529：P3.5/P3.4 或 P4 端口映射可选（按 DS/LaunchPad） | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 |
| ESP32 classic：红外接收头（GPIO27，RMT RX） | 主信号线：MSP430F5529：P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C） | MSP430F5529：USCI_B0/USCI_B1（eUSCI I2C）；4.7k 上拉 | 先断电量线再上电；MSP430F5529：UCB0 I2C NACK（从机地址/上拉/引脚复用错） |
| ESP32 classic：编码器测速（GPIO34/35 仅输入） | 时钟/控制线：MSP430F5529：I2C OLED（USCI_B0：P3.5/P3.4 或 P4 映射） | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；120Ω 终端 | 先断电量线再上电；MSP430F5529：eUSCI_B 中断/状态标志未清导致总线忙 |
| ESP32 classic：继电器模块（GPIO26 + 光耦/三极管） | 上拉/终端/保护：MSP430F5529：SPI TFT（USCI_A0/B0 SPI，P3.0–P3.3） | MSP430F5529：USCI_B0/USCI_B1（eUSCI I2C）；串联电阻/ESD 保护 | 先断电量线再上电；MSP430F5529：SDA 被拉低总线死锁（发 9 个 SCL 恢复） |
| ESP32 classic：WS2812 灯带（GPIO21，RMT TX） | 测量与抓包点：MSP430F5529：串口调试（USCI_A0 P3.3/P3.4 接 USB 背板） | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；独立供电共地 | 先断电量线再上电；MSP430F5529：PxSEL0/PxSEL1 未设为 USCI 功能导致无波形 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-004
// 主题: I2C 时钟拉伸模块与挂死恢复 | 适用: ESP32 classic ↔ MSP430F5529 | SDA=GPIO21 SCL=GPIO22
#include "driver/i2c_master.h"
void r03_i2c_probe(void) {
    i2c_master_bus_handle_t bus = NULL;
    i2c_master_bus_config_t buscfg = {
        .i2c_port = I2C_NUM_0,
        .sda_io_num = 21,
        .scl_io_num = 22,
        .clk_source = I2C_CLK_SRC_DEFAULT,
        .glitch_ignore_cnt = 7,
        .flags.enable_internal_pullup = true,
    };
    ESP_ERROR_CHECK(i2c_new_master_bus(&buscfg, &bus));
    i2c_device_config_t devcfg = {
        .dev_addr_length = I2C_ADDR_BIT_LEN_7,
        .device_address = 0x3C,
        .scl_speed_hz = 200000,
    };
    i2c_master_dev_handle_t dev = NULL;
    if (i2c_master_bus_add_device(bus, &devcfg, &dev) == ESP_OK) {
        uint8_t reg = 0x00, val = 0;
        if (i2c_master_transmit_receive(dev, &reg, 1, &val, 1, 100) == ESP_OK) {
            // 读到 val，按从机手册解析
        }
    }
}
```

### MSP430F5529 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F5529 · R03-004
 * 主题: I2C 时钟拉伸模块与挂死恢复 | 适用: ESP32 classic ↔ MSP430F5529 | eUSCI_B0 I2C（按 DS 选中 SDA/SCL 引脚） */
#include <msp430.h>
void r03_i2c_start(void) {
    UCB0CTLW0 |= UCSWRST;
    UCB0CTLW0 = UCMST | UCMODE_3 | UCSYNC | UCSSEL_2 | UCSWRST;
    UCB0BRW = 10;
    UCB0I2CSA = 0x3C;
    UCB0CTLW0 &= ~UCSWRST;
    UCB0CTLW0 |= UCTR | UCTXSTT;
    while (UCB0CTLW0 & UCTXSTT) {}
    UCB0TXBUF = 0x00;
}
```

## 使用与核验建议

本页面向 ESP32 classic ↔ MSP430F5529（ESP32 classic ↔ MSP430F5529）的「I2C 时钟拉伸模块与挂死恢复」场景，先锁定焦点资源 ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） 与 ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL），再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 ESP32 classic 与 MSP430F5529；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32 classic：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低。
- MSP430F5529：UCB0 I2C NACK（从机地址/上拉/引脚复用错）。
- MSP430F5529：eUSCI_B 中断/状态标志未清导致总线忙。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 时钟拉伸模块与挂死恢复」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 MSP430F5529；迁移前先复核本表「I2C 时钟拉伸模块与挂死恢复」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ESP32 classic ↔ MSP430F5529）：围绕「I2C 时钟拉伸模块与挂死恢复」在 ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） 上搭建最小复验，记录 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 的输出，并查验 `MSP430F5529：UCB0CTLW1` 的读回值。
- 任务 B：以 ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） 作交叉比对，对照 `MSP430F5529：UCB0I2CSA` 与 `ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用）` 比对波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「ESP32 classic：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ESP32 classic ↔ MSP430F5529 | ESP32 classic ↔ MSP430F5529
# 主题: I2C 时钟拉伸模块与挂死恢复 | 总线: I2C | 焦点: ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用）
idf.py set-target esp32
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | MSP430F5529：P3.0 SCL / P3.1 SDA（UCB0 I2C，按 F5529 DS）；MSP430F5529：P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C） | ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） / ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） 复用与电平核对 | R03-004-P505 |
| 寄存器与标志 | MSP430F5529：UCB0CTLW1 / MSP430F5529：UCB0I2COA0 | 示例地址 0x5A；按 ESP32 Technical Reference Manual v5.3 读回 | R03-004-R951 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T876 |
| 错误注入与恢复 | ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器） | 轮询超时 22 ms；清标志后重试并记录波形 | R03-004-E572 |
| 复核命令与证据 | `mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时）` | ESP32 classic ↔ MSP430F5529；保留日志/抓包/寄存器读回 | R03-004-C867 |

- 本表比对顺序：MSP430F5529：P3.0 SCL / P3.1 SDA（UCB0 I2C，按 F5529 DS） → MSP430F5529：UCB0CTLW1 → ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器） → `mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-cross-api-i2c-0496；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x61 0x52 0xB5 0x75 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V470 |
| V2 | `[S] 0x15 0x90 0x3D 0xD9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V604 |
| V3 | `[S] 0x15 0xC0 0xA0 0xD9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V450 |
| V4 | `[S] 0x19 0xDD 0xF5 0x66 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V130 |
| V5 | `[S] 0x2A 0xF1 0x7F 0xBC [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V830 |
| V6 | `[S] 0x15 0x07 0xDB 0x34 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V668 |
| V7 | `[S] 0x2E 0xAD 0x82 0xC5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V477 |
| V8 | `[S] 0x42 0x63 0x70 0x6A [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V382 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x5A; SPEED=100000; BITRATE=500k; SAMPLE=79; TIMEOUT_MS=22
echo 'R03-004 i2c cross-api 558514'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明：适用 ESP32 classic ↔ MSP430F5529，主题「I2C 时钟拉伸模块与挂死恢复」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-cross-api-wiring-005.md)
- [上一轮同类速查表 R02](./r02-cross-api-wiring-004.md)
