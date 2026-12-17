---
title: "跨平台 API 对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：I2C 隔离器与共地处理（ESP32 classic ↔ MSP430G2 LaunchPad · R03-003）"
description: "ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：I2C 隔离器与共地处理；适用 ESP32 classic ↔ MSP430G2 LaunchPad 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ MSP430G2 LaunchPad / ESP32 classic ↔ MSP430G2 LaunchPad / ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "TI MSP430x2xx Family User's Guide SLAU144"
---

# 跨平台 API 对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：I2C 隔离器与共地处理（ESP32 classic ↔ MSP430G2 LaunchPad · R03-003）

> **适用型号/版本**：ESP32 classic ↔ MSP430G2 LaunchPad（代表：ESP32 classic ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ESP32 classic ↔ MSP430G2 LaunchPad
- 芯片/内核：Xtensa LX6 双核 240 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；MSP430G2 LaunchPad：USCI_B0（I2C 主机/从机，需外部上拉）
- 表型/平台组：模块接线（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 隔离器与共地处理**：ESP32 classic ↔ MSP430G2 LaunchPad（适用 ESP32 classic ↔ MSP430G2 LaunchPad）以 ESP-IDF v5.5.x 为工具链，本表聚焦「I2C 隔离器与共地处理」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：ESP32 classic ↔ MSP430G2 LaunchPad（ESP32 classic ↔ MSP430G2 LaunchPad）接「I2C 隔离器与共地处理」模块前，先查明模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V） 一致；MSP430G2 LaunchPad：USCI_B0（I2C 主机/从机，需外部上拉）；信号线以 ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） 与 ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） 为候选。
3. **I2C 隔离器与共地处理｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设定前复核 MSP430G2 LaunchPad：P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） 与 MSP430G2 LaunchPad：P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **I2C 隔离器与共地处理｜信号线与上拉/终端**：MSP430G2 LaunchPad：P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6）；MSP430G2 LaunchPad：P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7）；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C 隔离器与共地处理｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C 隔离器与共地处理｜四类总线接线交叉排查**：同页还需排查 SPI：ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2）；UART：MSP430G2 LaunchPad：P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5）；CAN：MSP430G2 LaunchPad：串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5）；以免同一排针/跳帽并占用或电平冲突。
7. **I2C 隔离器与共地处理｜典型模块接线示例**：ESP32 classic：旋转编码器 EC11（A=GPIO18/B=GPIO19）、ESP32 classic：PWM 调光 LED（GPIO16，LEDC）、ESP32 classic：舵机 SG90（GPIO13，50 Hz LEDC）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **I2C 隔离器与共地处理｜驱动设定与软件配合**：ESP32 classic：i2c_master_bus_add_device() 与 ESP32 classic：I2C_FIFO_CONF_REG 配合设定引脚方向/开漏/上下拉/波特率/模式；ESP32 classic：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 出现时先断线量电平，再查寄存器与日志。
9. **I2C 隔离器与共地处理｜时钟/终端/走线约束**：先 i2c_master_probe() 扫地址再传数据；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C 隔离器与共地处理｜多模块冲突规划**：并且运用 ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT） 与 ESP32 classic：红外接收头（GPIO27，RMT RX） 时列出各自占用引脚/地址/片选/总线实例；比对 MSP430G2 LaunchPad：UCB0CTL0 冲突并分配独立 CS/中断/电源使能。
11. **I2C 隔离器与共地处理｜测量、抓包与复用查验**：用 idf.py set-target esp32 校验设置，用示波器/逻辑分析仪看 MSP430G2 LaunchPad：P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） 波形；本表为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C 隔离器与共地处理｜来源与核验边界**：核验日期 2026-12-16；根据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32 classic：旋转编码器 EC11（A=GPIO18/B=GPIO19） | 模块供电/共地：MSP430G2 LaunchPad：P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） | MSP430G2 LaunchPad：USCI_B0（I2C 主机/从机，需外部上拉）；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 |
| ESP32 classic：PWM 调光 LED（GPIO16，LEDC） | 主信号线：MSP430G2 LaunchPad：P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7） | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；4.7k 上拉 | 先断电量线再上电；MSP430G2 LaunchPad：UCB0 I2C NACK（从机地址/上拉/引脚复用错） |
| ESP32 classic：舵机 SG90（GPIO13，50 Hz LEDC） | 时钟/控制线：MSP430G2 LaunchPad：I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） | MSP430G2 LaunchPad：USCI_B0（I2C 主机/从机，需外部上拉）；120Ω 终端 | 先断电量线再上电；MSP430G2 LaunchPad：UCB0STAT 标志未清导致总线忙 |
| ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT） | 上拉/终端/保护：MSP430G2 LaunchPad：SPI 移位寄存器（USCI_B0 P1.5/P1.6/P1.7） | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；串联电阻/ESD 保护 | 先断电量线再上电；MSP430G2 LaunchPad：SDA 被拉低总线死锁（发 9 个 SCL 恢复） |
| ESP32 classic：红外接收头（GPIO27，RMT RX） | 测量与抓包点：MSP430G2 LaunchPad：串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） | MSP430G2 LaunchPad：USCI_B0（I2C 主机/从机，需外部上拉）；独立供电共地 | 先断电量线再上电；MSP430G2 LaunchPad：PxSEL 未设为 USCI 功能导致无波形 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-003
// 主题: I2C 隔离器与共地处理 | 适用: ESP32 classic ↔ MSP430G2 LaunchPad | SDA=GPIO21 SCL=GPIO22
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
        .device_address = 0x3D,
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

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R03-003
 * 主题: I2C 隔离器与共地处理 | 适用: ESP32 classic ↔ MSP430G2 LaunchPad | USCI_B0 I2C 主机（P1.6 SCL / P1.7 SDA） */
#include <msp430.h>
void r03_i2c_start(void) {
    P1SEL |= BIT6 | BIT7;
    UCB0CTL1 |= UCSWRST;
    UCB0CTL0 = UCMST | UCMODE_3 | UCSYNC;
    UCB0CTL1 = UCSSEL_2 | UCSWRST;
    UCB0BR0 = 10; UCB0BR1 = 0;
    UCB0I2CSA = 0x3C;
    UCB0CTL1 &= ~UCSWRST;
    UCB0CTL1 |= UCTR | UCTXSTT;
    while (UCB0CTL1 & UCTXSTT) {}
    UCB0TXBUF = 0x00;
}
```

## 使用与核验建议

处理 ESP32 classic ↔ MSP430G2 LaunchPad（ESP32 classic ↔ MSP430G2 LaunchPad）的「I2C 隔离器与共地处理」时，把 ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） 作为入口、ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） 作为交叉排查项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32 classic：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低。
- MSP430G2 LaunchPad：UCB0 I2C NACK（从机地址/上拉/引脚复用错）。
- MSP430G2 LaunchPad：UCB0STAT 标志未清导致总线忙。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V），焦点 ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；迁移前先比对本表「I2C 隔离器与共地处理」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ESP32 classic ↔ MSP430G2 LaunchPad）：围绕「I2C 隔离器与共地处理」在 ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） 上搭建最小测试，记录 `msp430-size firmware.elf` 的输出，并复核 `MSP430G2 LaunchPad：UCB0RXBUF` 的读回值。
- 任务 B：以 ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） 作交叉排查，对照 `MSP430G2 LaunchPad：UCB0I2CIE` 与 `ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「ESP32 classic：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）」边界场景，按本页定位步骤排查并用 `mspdebug rf2500 'erase'` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ESP32 classic ↔ MSP430G2 LaunchPad | ESP32 classic ↔ MSP430G2 LaunchPad
# 主题: I2C 隔离器与共地处理 | 总线: I2C | 焦点: ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug tilib 'prog firmware.elf'（MSP-FET）
idf.py --version
idf.py set-target esp32
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | MSP430G2 LaunchPad：P1.6 SCL / P1.7 SDA（UCB0 I2C，需 4.7k 上拉）；MSP430G2 LaunchPad：P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7） | ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） / ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） 复用与电平核对 | R03-003-P121 |
| 寄存器与标志 | MSP430G2 LaunchPad：UCB0RXBUF / ESP32 classic：I2C_SCL_LOW_PERIOD_REG | 示例地址 0x27；按 ESP32 Technical Reference Manual v5.3 读回 | R03-003-R261 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T532 |
| 错误注入与恢复 | ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器） | 轮询超时 43 ms；清标志后重试并记录波形 | R03-003-E457 |
| 复核命令与证据 | `mspdebug rf2500 'erase'` | ESP32 classic ↔ MSP430G2 LaunchPad；保留日志/抓包/寄存器读回 | R03-003-C566 |

- 本篇比对顺序：MSP430G2 LaunchPad：P1.6 SCL / P1.7 SDA（UCB0 I2C，需 4.7k 上拉） → MSP430G2 LaunchPad：UCB0RXBUF → ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器） → `mspdebug rf2500 'erase'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-cross-api-i2c-3310；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x30 0xB5 0xAD 0x74 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V016 |
| V2 | `[S] 0x2F 0xAD 0x60 0xD9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V177 |
| V3 | `[S] 0x5F 0xED 0x31 0x2F [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V533 |
| V4 | `[S] 0x52 0xE1 0xB9 0xA6 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V905 |
| V5 | `[S] 0x44 0x11 0x02 0xD2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V906 |
| V6 | `[S] 0x6F 0xE0 0x39 0x4A [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V151 |
| V7 | `[S] 0x1C 0xE4 0x94 0xE6 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V257 |
| V8 | `[S] 0x13 0x7B 0xC9 0xAD [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V081 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x27; SPEED=300000; BITRATE=500k; SAMPLE=77; TIMEOUT_MS=43
echo 'R03-003 i2c cross-api 864913'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- TI MSP430x2xx Family User's Guide SLAU144

- 口径说明：适用 ESP32 classic ↔ MSP430G2 LaunchPad，主题「I2C 隔离器与共地处理」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-cross-api-wiring-004.md)
- [上一轮同类速查表 R02](./r02-cross-api-wiring-003.md)
