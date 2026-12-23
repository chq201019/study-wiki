---
title: "RP2040/RP2350 跨代模块接线速查表：L298N/TB6612 电机驱动（RP2040 vs RP2350A/B）"
description: "RP2040/RP2350 跨代模块接线速查表：L298N/TB6612 电机驱动；适用 RP2040 vs RP2350A/B 与 pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040/RP2350 跨代 / RP2040 vs RP2350A/B / pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x"
sources:
  - "Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）"
  - "Raspberry Pi Pico / Pico 2 Datasheet 与 Pinout 对照"
  - "Raspberry Pi pico-sdk v2.1.x Migration Guide RP2040→RP2350"
  - "RP2040/RP2350 跨代 硬件设计指南与模块数据手册（2026-12 核验）"
---

# RP2040/RP2350 跨代模块接线速查表：L298N/TB6612 电机驱动（RP2040 vs RP2350A/B）

> **适用型号/版本**：RP2040/RP2350 跨代（代表型号：RP2040 vs RP2350A/B）｜ **SDK/工具链**：pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2040 vs RP2350A/B（RP2040/RP2350 跨代）
- 芯片/内核：Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz
- 存储/SDK 版本：264 KB SRAM → 520 KB SRAM；2 MB Flash → 4 MB Flash；OTP 与 HSTX 新增；pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- 表型/平台组：模块接线（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **L298N/TB6612 电机驱动**：推荐接线逻辑 VCC→3.3/5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立；电气要求：共地；电机电流与噪声隔离；施工提示：RP2040 PWM；MicroPython 控制；加减速与电流保护。
2. **INA219 / ADS1115** 接线：VCC→3V3，GND→GND，SDA→GP0，SCL→GP1；电平/上拉/供电约束：3.3V；地址可配；注意：MicroPython/Arduino 库；输入量程；上拉；上电前用万用表核对 VCC-GND 不短路。
3. **ESP8266/ESP-01（AT）** — VCC→3.3V（≥300mA），GND→GND，TX/RX→UART，EN→3.3V；边界条件：3.3V 供电电流大；AT 固件；易错点：Pico W/2 W 已内置 Wi-Fi 模块（CYW43439）可直接用，不必外接 ESP-01；首次接线先只接电源与地，确认无发热再接入信号线。
4. **DHT22/DHT11**：推荐接线 VCC→3V3/5V，GND→GND，DATA→GPIO + 4.7k–10k 上拉；电气要求：3.3V 更安全；5V 输出需分压；施工提示：MicroPython `dht`；读取间隔；时序中断。
5. **SX1278 LoRa** 接线：VCC→3V3，GND→GND，NSS→GP5，SCK→GP2，MOSI→GP3，MISO→GP4，DIO0/RESET→GPIO；电平/上拉/供电约束：3.3V；发射峰值电流大加电容；注意：SPI 配置；天线；法规频段；上电前用万用表核对 VCC-GND 不短路。
6. **ST7789 SPI TFT** — VCC→3V3，GND→GND，SCL→GP2，SDA→GP3，CS→GP5，DC/RST→GPIO，BL→3V3/PWM；边界条件：3.3V 逻辑；背光电流大；易错点：Pico 上 SPI 最高频率高；MicroPython `st7789_mpy`；DMA/双缓冲；首次接线先只接电源与地，确认无发热再接入信号线。
7. **MAX485 RS485**：推荐接线 VCC→5V/3.3V，GND→GND，DI→TX，RO→RX，DE/RE→GPIO；电气要求：MAX3485 为 3.3V；MAX485 5V 需电平转换；施工提示：Pico UART0/UART1；DE 时序；120Ω 终端。
8. **microSD（SPI）** 接线：VCC→3V3，GND→GND，CS→GP5，MOSI→GP3，MISO→GP4，SCK→GP2；电平/上拉/供电约束：3.3V；SD 卡峰值电流大，加 10uF 去耦；注意：SPI 模式；Pico SDK 用 FatFs/littlefs；MicroPython `machine.SDCard`；上电前用万用表核对 VCC-GND 不短路。
9. **SG90/MG996R 舵机** — 5V 独立供电→红线，GND→棕线（共地），信号→GPIO PWM；边界条件：堵转电流大，独立 5V 供电；3.3V PWM 信号；易错点：Pico PWM 50Hz；MicroPython `machine.PWM`；多舵机用 PCA9685 I2C；首次接线先只接电源与地，确认无发热再接入信号线。
10. **NRF24L01+**：推荐接线 VCC→3V3，GND→GND，CE→GPIO，CSN→GP5，SCK→GP2，MOSI→GP3，MISO→GP4；电气要求：3.3V；10uF+100nF 去耦；施工提示：SPI0/SPI1；MicroPython 驱动；电源纹波。
11. **LED/蜂鸣器** 接线：GPIO→限流电阻/MOSFET→负载，GND→GND；电平/上拉/供电约束：3.3V GPIO 驱动能力有限；感性负载加续流；注意：Pico 板载 LED GP25（非 W）；蜂鸣器用三极管；上电前用万用表核对 VCC-GND 不短路。
12. **HX711 称重** — VCC→3.3/5V，GND→GND，DT→GPIO，SCK→GPIO；边界条件：模块逻辑按供电；AVDD 噪声；易错点：MicroPython 库；去噪校准；刷新率；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| L298N/TB6612 电机驱动 | 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2/PWM→GPIO，电机电源独立 | 共地；电机电流与噪声隔离 | RP2040 PWM；MicroPython 控制；加减速与电流保护 |
| INA219 / ADS1115 | VCC→3V3，GND→GND，SDA→GP0，SCL→GP1 | 3.3V；地址可配 | MicroPython/Arduino 库；输入量程；上拉 |
| ESP8266/ESP-01（AT） | VCC→3.3V（≥300mA），GND→GND，TX/RX→UART，EN→3.3V | 3.3V 供电电流大；AT 固件 | Pico W/2 W 已内置 Wi-Fi 模块（CYW43439）可直接用，不必外接 ESP-01 |
| DHT22/DHT11 | VCC→3V3/5V，GND→GND，DATA→GPIO + 4.7k–10k 上拉 | 3.3V 更安全；5V 输出需分压 | MicroPython 'dht'；读取间隔；时序中断 |
| SX1278 LoRa | VCC→3V3，GND→GND，NSS→GP5，SCK→GP2，MOSI→GP3，MISO→GP4，DIO0/RESET→GPIO | 3.3V；发射峰值电流大加电容 | SPI 配置；天线；法规频段 |
| ST7789 SPI TFT | VCC→3V3，GND→GND，SCL→GP2，SDA→GP3，CS→GP5，DC/RST→GPIO，BL→3V3/PWM | 3.3V 逻辑；背光电流大 | Pico 上 SPI 最高频率高；MicroPython 'st7789_mpy'；DMA/双缓冲 |

## 命令 / 代码片段

```c
// RP2040/RP2350 跨代 GPIO/PWM 片段（pico-sdk v2.1.x，）
#include "pico/stdlib.h"
#include "hardware/pwm.h"
int main(void) {
    stdio_init_all();
    gpio_init(0);
    gpio_set_dir(0, GPIO_OUT);
    gpio_put(0, 1);
    gpio_set_function(15, GPIO_FUNC_PWM);
    uint slice = pwm_gpio_to_slice_num(15);
    pwm_set_wrap(slice, 24999);
    pwm_set_gpio_level(15, 1500);
    pwm_set_enabled(slice, true);
    // 备注：L298N/TB6612 电机驱动
}

```

## 使用与核验建议

在 RP2040 vs RP2350A/B 上落实「L298N/TB6612 电机驱动」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：RP2040 PWM；MicroPython 控制；加减速与电流保护。
- 边界条件：3.3V；地址可配。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040/RP2350 跨代对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 RP2350 时：先核对目标平台 Pin Definitions/设备树中与「L298N/TB6612 电机驱动」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「L298N/TB6612 电机驱动」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- Raspberry Pi Pico / Pico 2 Datasheet 与 Pinout 对照
- Raspberry Pi pico-sdk v2.1.x Migration Guide RP2040→RP2350
- RP2040/RP2350 跨代硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-rp2040-rp2350-cross-wiring-004](./r01-rp2040-rp2350-cross-wiring-004.md)

---

**上一篇**：[RP2040/RP2350 跨代模块接线速查表：L298N/TB6612 电机驱动（Raspb](./r01-rp2040-rp2350-cross-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代模块接线速查表：BME280/BMP280（Pico W vs](./r01-rp2040-rp2350-cross-wiring-003.md)
