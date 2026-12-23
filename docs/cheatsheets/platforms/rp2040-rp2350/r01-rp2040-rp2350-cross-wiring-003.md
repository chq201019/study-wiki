---
title: "RP2040/RP2350 跨代模块接线速查表：BME280/BMP280（Pico W vs Pico 2 W）"
description: "RP2040/RP2350 跨代模块接线速查表：BME280/BMP280；适用 Pico W vs Pico 2 W 与 pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040/RP2350 跨代 / Pico W vs Pico 2 W / pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x"
sources:
  - "Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）"
  - "Raspberry Pi Pico / Pico 2 Datasheet 与 Pinout 对照"
  - "Raspberry Pi pico-sdk v2.1.x Migration Guide RP2040→RP2350"
  - "RP2040/RP2350 跨代 硬件设计指南与模块数据手册（2026-12 核验）"
---

# RP2040/RP2350 跨代模块接线速查表：BME280/BMP280（Pico W vs Pico 2 W）

> **适用型号/版本**：RP2040/RP2350 跨代（代表型号：Pico W vs Pico 2 W）｜ **SDK/工具链**：pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pico W vs Pico 2 W（RP2040/RP2350 跨代）
- 芯片/内核：Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz
- 存储/SDK 版本：264 KB SRAM → 520 KB SRAM；2 MB Flash → 4 MB Flash；OTP 与 HSTX 新增；pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- 表型/平台组：模块接线（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **BME280/BMP280**：推荐接线 VCC→3V3，GND→GND，SDA→GP0，SCL→GP1；电气要求：3.3V；地址 0x76/0x77；施工提示：MicroPython 驱动库/Arduino Wire；注意 5V 模块上拉电平。
2. **microSD（SPI）** 接线：VCC→3V3，GND→GND，CS→GP5，MOSI→GP3，MISO→GP4，SCK→GP2；电平/上拉/供电约束：3.3V；SD 卡峰值电流大，加 10uF 去耦；注意：SPI 模式；Pico SDK 用 FatFs/littlefs；MicroPython `machine.SDCard`；上电前用万用表核对 VCC-GND 不短路。
3. **继电器模块** — VCC→5V，GND→GND，IN→GPIO（确认触发极性）；边界条件：继电器模块 5V 控制；3.3V GPIO 驱动能力有限，最好 MOSFET/光耦；易错点：强电隔离；感性负载吸收；不要用 3V3 给继电器线圈供电；首次接线先只接电源与地，确认无发热再接入信号线。
4. **SG90/MG996R 舵机**：推荐接线 5V 独立供电→红线，GND→棕线（共地），信号→GPIO PWM；电气要求：堵转电流大，独立 5V 供电；3.3V PWM 信号；施工提示：Pico PWM 50Hz；MicroPython `machine.PWM`；多舵机用 PCA9685 I2C。
5. **I2C OLED SSD1306** 接线：VCC→3V3，GND→GND，SDA→GP0，SCL→GP1；电平/上拉/供电约束：3.3V；4.7kΩ 上拉；GP0/GP1 为 I2C0 默认；注意：MicroPython 用 `SoftI2C`/`I2C`；长线降低频率；地址 0x3C；上电前用万用表核对 VCC-GND 不短路。
6. **旋转编码器/按键** — A/B/按键→GPIO + 上拉，公共端→GND；边界条件：3.3V 上拉；RC 消抖；易错点：Pico SDK gpio 中断；MicroPython IRQ 回调要短；首次接线先只接电源与地，确认无发热再接入信号线。
7. **ILI9341 SPI TFT**：推荐接线 VCC→3V3，GND→GND，SCK→GP2，MOSI→GP3，CS→GP5，DC/RST→GPIO；电气要求：3.3V；背光限流；施工提示：SPI 时钟与初始化；MicroPython 驱动需匹配屏幕分辨率/偏移。
8. **DS18B20** 接线：VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：3.3V；1-Wire 上拉；注意：Pico SDK 用 onewire；MicroPython `onewire`+`ds18x20`；长线屏蔽；上电前用万用表核对 VCC-GND 不短路。
9. **ESP8266/ESP-01（AT）** — VCC→3.3V（≥300mA），GND→GND，TX/RX→UART，EN→3.3V；边界条件：3.3V 供电电流大；AT 固件；易错点：Pico W/2 W 已内置 Wi-Fi 模块（CYW43439）可直接用，不必外接 ESP-01；首次接线先只接电源与地，确认无发热再接入信号线。
10. **ST7789 SPI TFT**：推荐接线 VCC→3V3，GND→GND，SCL→GP2，SDA→GP3，CS→GP5，DC/RST→GPIO，BL→3V3/PWM；电气要求：3.3V 逻辑；背光电流大；施工提示：Pico 上 SPI 最高频率高；MicroPython `st7789_mpy`；DMA/双缓冲。
11. **NRF24L01+** 接线：VCC→3V3，GND→GND，CE→GPIO，CSN→GP5，SCK→GP2，MOSI→GP3，MISO→GP4；电平/上拉/供电约束：3.3V；10uF+100nF 去耦；注意：SPI0/SPI1；MicroPython 驱动；电源纹波；上电前用万用表核对 VCC-GND 不短路。
12. **LED/蜂鸣器** — GPIO→限流电阻/MOSFET→负载，GND→GND；边界条件：3.3V GPIO 驱动能力有限；感性负载加续流；易错点：Pico 板载 LED GP25（非 W）；蜂鸣器用三极管；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| BME280/BMP280 | VCC→3V3，GND→GND，SDA→GP0，SCL→GP1 | 3.3V；地址 0x76/0x77 | MicroPython 驱动库/Arduino Wire；注意 5V 模块上拉电平 |
| microSD（SPI） | VCC→3V3，GND→GND，CS→GP5，MOSI→GP3，MISO→GP4，SCK→GP2 | 3.3V；SD 卡峰值电流大，加 10uF 去耦 | SPI 模式；Pico SDK 用 FatFs/littlefs；MicroPython 'machine.SDCard' |
| 继电器模块 | VCC→5V，GND→GND，IN→GPIO（确认触发极性） | 继电器模块 5V 控制；3.3V GPIO 驱动能力有限，最好 MOSFET/光耦 | 强电隔离；感性负载吸收；不要用 3V3 给继电器线圈供电 |
| SG90/MG996R 舵机 | 5V 独立供电→红线，GND→棕线（共地），信号→GPIO PWM | 堵转电流大，独立 5V 供电；3.3V PWM 信号 | Pico PWM 50Hz；MicroPython 'machine.PWM'；多舵机用 PCA9685 I2C |
| I2C OLED SSD1306 | VCC→3V3，GND→GND，SDA→GP0，SCL→GP1 | 3.3V；4.7kΩ 上拉；GP0/GP1 为 I2C0 默认 | MicroPython 用 'SoftI2C'/'I2C'；长线降低频率；地址 0x3C |
| 旋转编码器/按键 | A/B/按键→GPIO + 上拉，公共端→GND | 3.3V 上拉；RC 消抖 | Pico SDK gpio 中断；MicroPython IRQ 回调要短 |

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
    // 备注：BME280/BMP280
}

```

## 使用与核验建议

本页聚焦 RP2040/RP2350 跨代的「BME280/BMP280」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Pico W vs Pico 2 W 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：MicroPython 驱动库/Arduino Wire；注意 5V 模块上拉电平。
- 边界条件：3.3V；SD 卡峰值电流大，加 10uF 去耦。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040/RP2350 跨代对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「BME280/BMP280」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「BME280/BMP280」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-rp2040-rp2350-cross-wiring-001](./r01-rp2040-rp2350-cross-wiring-001.md)

---

**上一篇**：[RP2040/RP2350 跨代模块接线速查表：L298N/TB6612 电机驱动（RP204](./r01-rp2040-rp2350-cross-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代模块接线速查表：ST7789 SPI TFT（Raspberr](./r01-rp2040-rp2350-cross-wiring-004.md)
