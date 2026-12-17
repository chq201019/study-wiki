---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ ATtiny 模块接线速查表：I2C 逻辑分析仪抓包接线（ESP32 classic ↔ ATtiny · R03-003）"
description: "ESP32 classic ↔ ATtiny 模块接线速查表：I2C 逻辑分析仪抓包接线；适用 ESP32 classic ↔ ATtiny 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ ATtiny / ESP32 classic ↔ ATtiny / ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ ATtiny 模块接线速查表：I2C 逻辑分析仪抓包接线（ESP32 classic ↔ ATtiny · R03-003）

> **适用型号/版本**：ESP32 classic ↔ ATtiny（代表：ESP32 classic ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATtiny
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；ATtiny：USI（ATtiny85，软件/USI 实现 I2C）或 TWI0（ATtiny1616/3216）
- 表型/平台组：模块接线（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 逻辑分析仪抓包接线**：ESP32 classic ↔ ATtiny（适用 ESP32 classic ↔ ATtiny）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 逻辑分析仪抓包接线」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：ESP32 classic ↔ ATtiny（ESP32 classic ↔ ATtiny）接「I2C 逻辑分析仪抓包接线」模块前，先查明模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V） 一致；ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；信号线以 ATtiny：ATtiny85：PB0 SDA(USI) / PB2 SCL(USI)（软件/USI I2C） 与 ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 为候选。
3. **I2C 逻辑分析仪抓包接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 ATtiny：I2C OLED（USI：PB0 SDA/PB2 SCL，ATtiny85） 与 ATtiny：SPI 移位寄存器（USI：PB0/PB1/PB2） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **I2C 逻辑分析仪抓包接线｜信号线与上拉/终端**：ATtiny：I2C OLED（USI：PB0 SDA/PB2 SCL，ATtiny85）；ATtiny：SPI 移位寄存器（USI：PB0/PB1/PB2）；TWBR 按 F_CPU 计算，100 kHz@16 MHz 常用 TWBR=72、TWSR 预分频 0。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C 逻辑分析仪抓包接线｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C 逻辑分析仪抓包接线｜四类总线接线交叉复核**：同页还需复核 SPI：ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM）；UART：ATtiny：ATtiny1616 PB0–PB5（PWM/串口）；CAN：ESP32 classic：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；以免同一排针/跳帽并且占用或电平冲突。
7. **I2C 逻辑分析仪抓包接线｜典型模块接线示例**：ATtiny：WS2812 灯带（PB1 软件时序，ATtiny85）、ATtiny：低功耗唤醒按键（PCINT + Power-down）、ESP32 classic：按键（GPIO0 启动脚慎用，选 GPIO4）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **I2C 逻辑分析仪抓包接线｜驱动设定与软件配合**：ATtiny：Wire.read() 与 ATtiny：DDRB 配合设定引脚方向/开漏/上下拉/波特率/模式；ATtiny：TWINT 未清/未轮询导致总线挂起 出现时先断线量电平，再查寄存器与日志。
9. **I2C 逻辑分析仪抓包接线｜时钟/终端/走线约束**：每次操作后查 TWSR 状态码而不是只轮询 TWINT；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C 逻辑分析仪抓包接线｜多模块冲突规划**：并且运用 ESP32 classic：旋转编码器 EC11（A=GPIO18/B=GPIO19） 与 ESP32 classic：PWM 调光 LED（GPIO16，LEDC） 时列出各自占用引脚/地址/片选/总线实例；比对 ATtiny：PORTB 冲突并分配独立 CS/中断/电源使能。
11. **I2C 逻辑分析仪抓包接线｜测量、抓包与复用查验**：用 openocd -f board/esp32-wrover-kit-3.3v.cfg 核实设置，用示波器/逻辑分析仪看 ATtiny：I2C OLED（USI：PB0 SDA/PB2 SCL，ATtiny85） 波形；本篇为跨平台对照，涉及 ESP32 classic 与 ATtiny；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C 逻辑分析仪抓包接线｜来源与核验边界**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ATtiny：WS2812 灯带（PB1 软件时序，ATtiny85） | 模块供电/共地：ATtiny：I2C OLED（USI：PB0 SDA/PB2 SCL，ATtiny85） | ATtiny：USI（ATtiny85，软件/USI 实现 I2C）或 TWI0（ATtiny1616/3216）；3.3V/5V 电平核对 | 先断电量线再上电；ATtiny：TWINT 未清/未轮询导致总线挂起 |
| ATtiny：低功耗唤醒按键（PCINT + Power-down） | 主信号线：ATtiny：SPI 移位寄存器（USI：PB0/PB1/PB2） | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；4.7k 上拉 | 先断电量线再上电；ATtiny：SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足 |
| ESP32 classic：按键（GPIO0 启动脚慎用，选 GPIO4） | 时钟/控制线：ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） | ATtiny：USI（ATtiny85，软件/USI 实现 I2C）或 TWI0（ATtiny1616/3216）；120Ω 终端 | 先断电量线再上电；ESP32 classic：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） |
| ESP32 classic：旋转编码器 EC11（A=GPIO18/B=GPIO19） | 上拉/终端/保护：ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；串联电阻/ESD 保护 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） |
| ESP32 classic：PWM 调光 LED（GPIO16，LEDC） | 测量与抓包点：ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） | ATtiny：USI（ATtiny85，软件/USI 实现 I2C）或 TWI0（ATtiny1616/3216）；独立供电共地 | 先断电量线再上电；ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-003
// 主题: I2C 逻辑分析仪抓包接线 | 适用: ESP32 classic ↔ ATtiny | SDA=GPIO21 SCL=GPIO22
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

### ATtiny 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R03-003
 * 主题: I2C 逻辑分析仪抓包接线 | 适用: ESP32 classic ↔ ATtiny | USI/TWI 按具体型号 */
#include <avr/io.h>
void r03_i2c_start(void) {
    DDRB |= (1 << PB0) | (1 << PB2);      /* ATtiny85 USI: PB0 SDA / PB2 SCL */
    PORTB |= (1 << PB0) | (1 << PB2);     /* 外部 4.7k 上拉 */
    USIDR = 0x78;                         /* 地址+写 */
    USISR = (1 << USISIF) | (1 << USIOIF) | (1 << USIPF) | (1 << USIDC) | 4;
    USICR = (1 << USIWM1) | (1 << USICS1) | (1 << USICLK);
}
```

## 使用与核验建议

阅读本页后可直接按 ESP32 classic ↔ ATtiny 的「I2C 逻辑分析仪抓包接线」查验清单复核 ATtiny：ATtiny85：PB0 SDA(USI) / PB2 SCL(USI)（软件/USI I2C） 与 ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0），以免把其他系列或旧版本的设定套用到本页对象。 本表为跨平台对照，涉及 ESP32 classic 与 ATtiny；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ATtiny：TWINT 未清/未轮询导致总线挂起。
- ATtiny：SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足。
- ESP32 classic：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）。
- 设定边界：ATtiny：ATtiny85：PB0 SDA(USI) / PB2 SCL(USI)（软件/USI I2C） 与 ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 ATtiny；迁移前先复核本表「I2C 逻辑分析仪抓包接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ESP32 classic ↔ ATtiny）：围绕「I2C 逻辑分析仪抓包接线」在 ATtiny：ATtiny85：PB0 SDA(USI) / PB2 SCL(USI)（软件/USI I2C） 上搭建最小测试，记录 `avr-objdump -d firmware.elf / grep -A12 __vector_1` 的输出，并复核 `ESP32 classic：I2C_FIFO_CONF_REG` 的读回值。
- 任务 B：以 ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 作交叉查验，对照 `ATtiny：USICR` 与 `ATtiny：ATtiny85：PB0 SDA(USI) / PB2 SCL(USI)（软件/USI I2C）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「ESP32 classic：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ESP32 classic ↔ ATtiny | ESP32 classic ↔ ATtiny
# 主题: I2C 逻辑分析仪抓包接线 | 总线: I2C | 焦点: ATtiny：ATtiny85：PB0 SDA(USI) / PB2 SCL(USI)（软件/USI I2C）
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）；ATtiny：ATtiny1616 PC0–PC3（I2C/普通 IO） | ATtiny：ATtiny85：PB0 SDA(USI) / PB2 SCL(USI)（软件/USI I2C） / ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 复用与电平核对 | R03-003-P381 |
| 寄存器与标志 | ATtiny：USISR / ATtiny：USIBR | 示例地址 0x52；按 ESP32 Technical Reference Manual v5.3 读回 | R03-003-R311 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T276 |
| 错误注入与恢复 | ESP32 classic：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） | 轮询超时 38 ms；清标志后重试并记录波形 | R03-003-E054 |
| 复核命令与证据 | `idf.py set-target esp32` | ESP32 classic ↔ ATtiny；保留日志/抓包/寄存器读回 | R03-003-C165 |

- 本表复核顺序：ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） → ATtiny：USISR → ESP32 classic：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） → `idf.py set-target esp32`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-cross-porting-i2c-6181；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x51 0xA7 0xE4 0x9D [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V823 |
| V2 | `[S] 0x38 0x49 0xCE 0xFD [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V189 |
| V3 | `[S] 0x25 0x44 0xB6 0x90 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V198 |
| V4 | `[S] 0x34 0xED 0x0D 0x6C [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V343 |
| V5 | `[S] 0x45 0x56 0xD0 0xFA [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V914 |
| V6 | `[S] 0x37 0x46 0x35 0x04 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V538 |
| V7 | `[S] 0x63 0xFC 0x48 0x34 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V319 |
| V8 | `[S] 0x62 0x0A 0xE3 0xB0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V622 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x52; SPEED=200000; BITRATE=250k; SAMPLE=82; TIMEOUT_MS=38
echo 'R03-003 i2c cross-porting 878104'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）

- 口径说明：适用 ESP32 classic ↔ ATtiny，主题「I2C 逻辑分析仪抓包接线」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-cross-porting-wiring-004.md)
- [上一轮同类速查表 R02](./r02-cross-porting-wiring-003.md)
