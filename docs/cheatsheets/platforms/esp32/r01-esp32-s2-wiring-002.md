---
title: "ESP32-S2 模块接线速查表：HC-SR04 超声波测距（ESP32-S2-Saola-1）"
description: "ESP32-S2 模块接线速查表：HC-SR04 超声波测距；适用 ESP32-S2-Saola-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-Saola-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC"
  - "ESP32-S2 Series Datasheet v1.4 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, USB OTG & RTC GPIO"
  - "ESP32-S2 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ESP32-S2 模块接线速查表：HC-SR04 超声波测距（ESP32-S2-Saola-1）

> **适用型号/版本**：ESP32-S2（代表型号：ESP32-S2-Saola-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S2-Saola-1（ESP32-S2）
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash 典型；支持外部 PSRAM 与 USB OTG 1.1；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC
- 表型/平台组：模块接线（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **HC-SR04 超声波测距**：推荐接线 VCC→5V，GND→GND，TRIG→GPIO 输出，ECHO→GPIO 输入（经分压/电平转换）；电气要求：5V 供电；ECHO 输出 5V，3.3V MCU 必须分压或电平转换；施工提示：不可测太近/太远/斜面无回波；测量间隔 ≥60ms；ECHO 高电平时间换算距离。
2. **ST7789 1.3/1.54寸 SPI TFT** 接线：VCC→3V3，GND→GND，SCL→GPIO12，SDA→GPIO11，CS→GPIO10，DC→GPIO，RST→GPIO，BL→3V3（或 PWM）；电平/上拉/供电约束：3.3V 逻辑；背光电流大，建议 MOSFET/PWM 控制；注意：不同模块引脚命名不同（SDA/SCL 实为 MOSI/SCK）；初始化序列需匹配分辨率；上电前用万用表核对 VCC-GND 不短路。
3. **SG90/MG996R 舵机** — 电源红线→5V（独立电源），棕线→GND（共地），橙线→GPIO PWM；边界条件：堵转电流可达 500mA–2A，必须独立 5V 供电，不能从板载 3V3 取电；易错点：控制信号 50Hz，脉宽 1–2ms；电源跌落会引起 MCU 复位；加减速/限位保护；首次接线先只接电源与地，确认无发热再接入信号线。
4. **MAX485 RS485 模块**：推荐接线 VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制）；电气要求：3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线；施工提示：总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护。
5. **有源/无源蜂鸣器** 接线：VCC/正极→GPIO 经 NPN/MOSFET 驱动，GND→GND；无源需 PWM；电平/上拉/供电约束：GPIO 不能直接驱动 >20mA；感性蜂鸣器加续流二极管；3.3V/5V 按型号；注意：无源蜂鸣器需要方波频率；有源只需电平；压电片易受潮；上电前用万用表核对 VCC-GND 不短路。
6. **ADS1115 16-bit ADC** — VCC→3V3，GND→GND，SDA→GPIO8，SCL→GPIO9；A0–A3 输入；边界条件：输入电压 0–VDD（不可超 3.3V）；I2C 地址 0x48–0x4B；PGA 增益配置；易错点：高阻信号加缓冲；单端/差分接法；参考电压与量程换算；首次接线先只接电源与地，确认无发热再接入信号线。
7. **ILI9341 2.4/2.8寸 SPI TFT**：推荐接线 VCC→3V3，GND→GND，SCK→GPIO12，MOSI→GPIO11，CS→GPIO10，DC→GPIO，RST→GPIO，LED→3V3/限流；电气要求：3.3V 逻辑；部分模块需要 5V 背光供电，注意共地；施工提示：刷新率受 SPI 时钟限制；DMA/双缓冲可提高帧率；触摸芯片需另接 SPI/I2C。
8. **旋转编码器 EC11** 接线：A→GPIO（上拉），B→GPIO（上拉），C/公共端→GND；按键→GPIO；电平/上拉/供电约束：机械式需 RC 消抖（10k+100nF）或软件消抖；3.3V 上拉；注意：抖动导致计数跳变；中断中不要 delay；编码器带按键需去抖；上电前用万用表核对 VCC-GND 不短路。
9. **MPU6050 六轴 IMU** — VCC→3V3，GND→GND，SDA→GPIO8，SCL→GPIO9；INT→GPIO（可选）；边界条件：3.3V；I2C 地址 0x68（AD0=0）/0x69（AD0=1）；易错点：模块常带 LDO 与电平转换，供电 5V 时 I2C 仍可能 5V 上拉，接 3.3V MCU 前测上拉电压；首次接线先只接电源与地，确认无发热再接入信号线。
10. **HC-SR501 PIR 人体红外**：推荐接线 VCC→5V（部分 3.3V 可用），GND→GND，OUT→GPIO（电平按型号）；电气要求：输出 3.3V（常见 5V 模块输出 3.3V）；上电需约 30s 稳定；施工提示：灵敏度/延时电位器调节；避免热源/气流干扰；输出电平先用万用表确认。
11. **NRF24L01+ 2.4GHz 模块** 接线：VCC→3V3，GND→GND，CE→GPIO，CSN→GPIO10，SCK→GPIO12，MOSI→GPIO11，MISO→GPIO13；电平/上拉/供电约束：3.3V 逻辑；模块电源敏感，VCC 并 10uF+100nF 电容；注意：通信距离短先查供电/天线/频道；SPI 速率与重发配置；PA/LNA 版本电流更大；上电前用万用表核对 VCC-GND 不短路。
12. **SN65HVD230 CAN 收发器** — VCC→3V3，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/CANL→总线（双绞线）；边界条件：3.3V 收发器适合 ESP32 TWAI；总线两端 120Ω，CANH/CANL 差分；易错点：不能与 5V CAN 收发器直接混用逻辑电平（需确认）；终端电阻与线长；共地；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| HC-SR04 超声波测距 | VCC→5V，GND→GND，TRIG→GPIO 输出，ECHO→GPIO 输入（经分压/电平转换） | 5V 供电；ECHO 输出 5V，3.3V MCU 必须分压或电平转换 | 不可测太近/太远/斜面无回波；测量间隔 ≥60ms；ECHO 高电平时间换算距离 |
| ST7789 1.3/1.54寸 SPI TFT | VCC→3V3，GND→GND，SCL→GPIO12，SDA→GPIO11，CS→GPIO10，DC→GPIO，RST→GPIO，BL→3V3（或 PWM） | 3.3V 逻辑；背光电流大，建议 MOSFET/PWM 控制 | 不同模块引脚命名不同（SDA/SCL 实为 MOSI/SCK）；初始化序列需匹配分辨率 |
| SG90/MG996R 舵机 | 电源红线→5V（独立电源），棕线→GND（共地），橙线→GPIO PWM | 堵转电流可达 500mA–2A，必须独立 5V 供电，不能从板载 3V3 取电 | 控制信号 50Hz，脉宽 1–2ms；电源跌落会引起 MCU 复位；加减速/限位保护 |
| MAX485 RS485 模块 | VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制） | 3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线 | 总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护 |
| 有源/无源蜂鸣器 | VCC/正极→GPIO 经 NPN/MOSFET 驱动，GND→GND；无源需 PWM | GPIO 不能直接驱动 >20mA；感性蜂鸣器加续流二极管；3.3V/5V 按型号 | 无源蜂鸣器需要方波频率；有源只需电平；压电片易受潮 |
| ADS1115 16-bit ADC | VCC→3V3，GND→GND，SDA→GPIO8，SCL→GPIO9；A0–A3 输入 | 输入电压 0–VDD（不可超 3.3V）；I2C 地址 0x48–0x4B；PGA 增益配置 | 高阻信号加缓冲；单端/差分接法；参考电压与量程换算 |

## 命令 / 代码片段

```c
// ESP32-S2 GPIO / 外设初始化片段（ESP-IDF v5.5，）
#include "driver/gpio.h"
void board_pin_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 4,          // 以 GPIO4 为例，按表替换
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_DISABLE
    };
    gpio_config(&io);
    gpio_set_level(GPIO_NUM_4, 1);
    // 外设时钟/驱动按目标外设单独初始化；strapping 引脚先核对启动电平
}
// 备注：HC-SR04 超声波测距
```

## 使用与核验建议

把本表当作 ESP32-S2 的「HC-SR04 超声波测距」检查单：硬件上先查 ESP32-S2-Saola-1 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：不可测太近/太远/斜面无回波；测量间隔 ≥60ms；ECHO 高电平时间换算距离。
- 边界条件：3.3V 逻辑；背光电流大，建议 MOSFET/PWM 控制。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-S2 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「HC-SR04 超声波测距」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「HC-SR04 超声波测距」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC
- ESP32-S2 Series Datasheet v1.4 (2024), Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, USB OTG & RTC GPIO
- ESP32-S2 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-esp32-s2-wiring-004](./r01-esp32-s2-wiring-004.md)

---

**上一篇**：[ESP32-S2 模块接线速查表：继电器模块（1/2/4 路）（ESP32-S2-WROOM](./r01-esp32-s2-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S2 模块接线速查表：INA219 电流/电压监测（ESP32-S2-DevKitM](./r01-esp32-s2-wiring-003.md)
