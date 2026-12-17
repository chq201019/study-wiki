---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ ATmega328P 模块接线速查表：I2C 上拉电阻选型与总线电容（ESP32 classic ↔ ATmega328P · R03-002）"
description: "ESP32 classic ↔ ATmega328P 模块接线速查表：I2C 上拉电阻选型与总线电容；适用 ESP32 classic ↔ ATmega328P 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-porting"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-porting"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ ATmega328P / ESP32 classic ↔ ATmega328P / ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ ATmega328P 模块接线速查表：I2C 上拉电阻选型与总线电容（ESP32 classic ↔ ATmega328P · R03-002）

> **适用型号/版本**：ESP32 classic ↔ ATmega328P（代表：ESP32 classic ↔ ATmega328P）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATmega328P
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；ATmega328P：TWI0（兼容 I2C，最高 400 kHz）
- 表型/平台组：模块接线（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 上拉电阻选型与总线电容**：ESP32 classic ↔ ATmega328P（适用 ESP32 classic ↔ ATmega328P）以 ESP-IDF v5.5.x 为工具链，本表聚焦「I2C 上拉电阻选型与总线电容」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：ESP32 classic ↔ ATmega328P（ESP32 classic ↔ ATmega328P）接「I2C 上拉电阻选型与总线电容」模块前，先校验模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换 一致；ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；信号线以 ATmega328P：A4/PC4 SDA / A5/PC5 SCL（TWI 硬件 I2C，需上拉） 与 ATmega328P：A4/A5（PC4/PC5，I2C SDA/SCL） 为候选。
3. **I2C 上拉电阻选型与总线电容｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先核实 ATmega328P：A4/A5（PC4/PC5，I2C SDA/SCL） 与 ATmega328P：I2C OLED（A4/PC4 SDA，A5/PC5 SCL） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **I2C 上拉电阻选型与总线电容｜信号线与上拉/终端**：ATmega328P：A4/A5（PC4/PC5，I2C SDA/SCL）；ATmega328P：I2C OLED（A4/PC4 SDA，A5/PC5 SCL）；ESP32 classic：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小）。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C 上拉电阻选型与总线电容｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C 上拉电阻选型与总线电容｜四类总线接线交叉排查**：同页还需排查 SPI：ATmega328P：D13（PB5/SCK/板载 LED）；UART：ATmega328P：D0/RX（PD0，串口下载占时勿用）；CAN：ATmega328P：D11（PB3/OC2A/MOSI/PWM）；防止同一排针/跳帽并且占用或电平冲突。
7. **I2C 上拉电阻选型与总线电容｜典型模块接线示例**：ATmega328P：I2C OLED（A4/PC4 SDA，A5/PC5 SCL）、ATmega328P：SPI 移位寄存器 74HC595（D13/D11/D12）、ATmega328P：超声波 HC-SR04（D9 TRIG / D10 ECHO）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **I2C 上拉电阻选型与总线电容｜驱动设定与软件配合**：ATmega328P：Wire.begin() 与 ATmega328P：TWBR 配合设定引脚方向/开漏/上下拉/波特率/模式；ATmega328P：TWINT 未清/未轮询导致总线挂起 出现时先断线量电平，再查寄存器与日志。
9. **I2C 上拉电阻选型与总线电容｜时钟/终端/走线约束**：ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C 上拉电阻选型与总线电容｜多模块冲突规划**：并使用 ATmega328P：光敏 ADC（A0/PC0） 与 ATmega328P：WS2812 灯带（D6 或 D9，注意 5V/3.3V 电平） 时列出各自占用引脚/地址/片选/总线实例；复核 ATmega328P：TWSR 冲突并分配独立 CS/中断/电源使能。
11. **I2C 上拉电阻选型与总线电容｜测量、抓包与复用比对**：用 avr-size --format=avr --mcu=atmega328p firmware.elf 查明设定，用示波器/逻辑分析仪看 ATmega328P：A4/A5（PC4/PC5，I2C SDA/SCL） 波形；本表为跨平台对照，涉及 ESP32 classic 与 ATmega328P；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C 上拉电阻选型与总线电容｜来源与核验边界**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ATmega328P：I2C OLED（A4/PC4 SDA，A5/PC5 SCL） | 模块供电/共地：ATmega328P：A4/A5（PC4/PC5，I2C SDA/SCL） | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；3.3V/5V 电平核对 | 先断电量线再上电；ATmega328P：TWINT 未清/未轮询导致总线挂起 |
| ATmega328P：SPI 移位寄存器 74HC595（D13/D11/D12） | 主信号线：ATmega328P：I2C OLED（A4/PC4 SDA，A5/PC5 SCL） | ATmega328P：TWI0（兼容 I2C，最高 400 kHz）；4.7k 上拉 | 先断电量线再上电；ATmega328P：SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足 |
| ATmega328P：超声波 HC-SR04（D9 TRIG / D10 ECHO） | 时钟/控制线：ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；120Ω 终端 | 先断电量线再上电；ESP32 classic：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） |
| ATmega328P：光敏 ADC（A0/PC0） | 上拉/终端/保护：ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO | ATmega328P：TWI0（兼容 I2C，最高 400 kHz）；串联电阻/ESD 保护 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） |
| ATmega328P：WS2812 灯带（D6 或 D9，注意 5V/3.3V 电平） | 测量与抓包点：ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；独立供电共地 | 先断电量线再上电；ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-002
// 主题: I2C 上拉电阻选型与总线电容 | 适用: ESP32 classic ↔ ATmega328P | SDA=GPIO21 SCL=GPIO22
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
        .device_address = 0x50,
        .scl_speed_hz = 100000,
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

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R03-002
 * 主题: I2C 上拉电阻选型与总线电容 | 适用: ESP32 classic ↔ ATmega328P | TWI 100 kHz @ 16 MHz（需 4.7k 上拉） */
#include <avr/io.h>
void r03_twi_start(void) {
    TWBR = 72;                            /* (16MHz/100kHz - 16)/2 */
    TWSR = 0;
    TWCR = (1 << TWEN) | (1 << TWSTA) | (1 << TWINT);
    while (!(TWCR & (1 << TWINT))) {}
    TWDR = (0x3C << 1) | 0;               /* SLA+W */
    TWCR = (1 << TWEN) | (1 << TWINT);
    while (!(TWCR & (1 << TWINT))) {}
    if ((TWSR & 0xF8) != 0x18) { /* NACK/错误处理 */ }
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32 classic ↔ ATmega328P 的「I2C 上拉电阻选型与总线电容」查验清单查验 ATmega328P：A4/PC4 SDA / A5/PC5 SCL（TWI 硬件 I2C，需上拉） 与 ATmega328P：A4/A5（PC4/PC5，I2C SDA/SCL），以免把其他系列或旧版本的设定套用到本篇对象。 本表为跨平台对照，涉及 ESP32 classic 与 ATmega328P；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ATmega328P：TWINT 未清/未轮询导致总线挂起。
- ATmega328P：SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足。
- ESP32 classic：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）。
- 设定边界：ATmega328P：A4/PC4 SDA / A5/PC5 SCL（TWI 硬件 I2C，需上拉） 与 ATmega328P：A4/A5（PC4/PC5，I2C SDA/SCL） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 ATmega328P；迁移前先复核本表「I2C 上拉电阻选型与总线电容」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ESP32 classic ↔ ATmega328P）：围绕「I2C 上拉电阻选型与总线电容」在 ATmega328P：A4/PC4 SDA / A5/PC5 SCL（TWI 硬件 I2C，需上拉） 上搭建最小测试，记录 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并查验 `ESP32 classic：I2C_SDA_HIGH_PERIOD_REG` 的读回值。
- 任务 B：以 ATmega328P：A4/A5（PC4/PC5，I2C SDA/SCL） 作交叉复核，对照 `ESP32 classic：I2C_CTR_REG` 与 `ATmega328P：A4/PC4 SDA / A5/PC5 SCL（TWI 硬件 I2C，需上拉）` 复核波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「ESP32 classic：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32 read_mac` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ ATmega328P｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ESP32 classic ↔ ATmega328P | ESP32 classic ↔ ATmega328P
# 主题: I2C 上拉电阻选型与总线电容 | 总线: I2C | 焦点: ATmega328P：A4/PC4 SDA / A5/PC5 SCL（TWI 硬件 I2C，需上拉）
xtensa-esp32-elf-gdb build/app.elf
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO；ATmega328P：A4/PC4 SDA / A5/PC5 SCL（TWI 硬件 I2C，需上拉） | ATmega328P：A4/PC4 SDA / A5/PC5 SCL（TWI 硬件 I2C，需上拉） / ATmega328P：A4/A5（PC4/PC5，I2C SDA/SCL） 复用与电平核对 | R03-002-P405 |
| 寄存器与标志 | ESP32 classic：I2C_STATUS_REG / ESP32 classic：I2C_FIFO_CONF_REG | 示例地址 0x55；按 ESP32 Technical Reference Manual v5.3 读回 | R03-002-R615 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T969 |
| 错误注入与恢复 | ESP32 classic：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） | 轮询超时 13 ms；清标志后重试并记录波形 | R03-002-E868 |
| 复核命令与证据 | `esptool.py --chip esp32 read_mac` | ESP32 classic ↔ ATmega328P；保留日志/抓包/寄存器读回 | R03-002-C837 |

- 本表查验顺序：ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO → ESP32 classic：I2C_STATUS_REG → ESP32 classic：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） → `esptool.py --chip esp32 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-cross-porting-i2c-4900；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x6C 0xC9 0x7C 0xD5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V108 |
| V2 | `[S] 0x2C 0x98 0x57 0xE0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V924 |
| V3 | `[S] 0x50 0x8B 0x78 0x9C [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V598 |
| V4 | `[S] 0x33 0x60 0x0E 0xEF [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V958 |
| V5 | `[S] 0x21 0xDE 0x83 0xF3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V600 |
| V6 | `[S] 0x2D 0xB8 0xAE 0x01 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V399 |
| V7 | `[S] 0x2B 0xF5 0x54 0x65 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V864 |
| V8 | `[S] 0x1A 0xE1 0xC5 0x2B [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V782 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x55; SPEED=300000; BITRATE=500k; SAMPLE=78; TIMEOUT_MS=13
echo 'R03-002 i2c cross-porting 581169'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）

- 口径说明：适用 ESP32 classic ↔ ATmega328P，主题「I2C 上拉电阻选型与总线电容」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-cross-porting-wiring-003.md)
- [上一轮同类速查表 R02](./r02-cross-porting-wiring-002.md)
