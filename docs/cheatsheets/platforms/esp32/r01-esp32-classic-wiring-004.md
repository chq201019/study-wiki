---
title: "ESP32 classic 模块接线速查表：有源/无源蜂鸣器（ESP32-PICO-D4）"
description: "ESP32 classic 模块接线速查表：有源/无源蜂鸣器；适用 ESP32-PICO-D4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-PICO-D4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT"
  - "ESP32 Series Datasheet v4.2 (2024), Section 2 Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / SPI Flash"
  - "ESP32 classic 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ESP32 classic 模块接线速查表：有源/无源蜂鸣器（ESP32-PICO-D4）

> **适用型号/版本**：ESP32 classic（代表型号：ESP32-PICO-D4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-PICO-D4（ESP32 classic）
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash（WROOM-32E）/ 8 MB PSRAM 可选（WROVER-E）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：模块接线（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **有源/无源蜂鸣器**：推荐接线 VCC/正极→GPIO 经 NPN/MOSFET 驱动，GND→GND；无源需 PWM；电气要求：GPIO 不能直接驱动 >20mA；感性蜂鸣器加续流二极管；3.3V/5V 按型号；施工提示：无源蜂鸣器需要方波频率；有源只需电平；压电片易受潮。
2. **SGP30/TVOC 气体传感器** 接线：VCC→3V3，GND→GND，SDA→GPIO21，SCL→GPIO22；电平/上拉/供电约束：3.3V；I2C 上拉 4.7kΩ；地址 0x58；注意：需预热/基线校准；I2C 时钟拉伸支持；避免硅氧烷/腐蚀性气体；上电前用万用表核对 VCC-GND 不短路。
3. **GPS NEO-6M/GPS 模块** — VCC→3.3/5V（按模块），GND→GND，TX→RX 引脚，RX→TX 引脚；PPS→GPIO（可选）；边界条件：3.3V TTL UART（模块带 LDO 时 VCC 5V，但 TX/RX 常为 3.3V）；有源天线供电；易错点：室内无定位；波特率默认 9600/38400；UART 交叉连接；PPS 精度；首次接线先只接电源与地，确认无发热再接入信号线。
4. **旋转编码器 EC11**：推荐接线 A→GPIO（上拉），B→GPIO（上拉），C/公共端→GND；按键→GPIO；电气要求：机械式需 RC 消抖（10k+100nF）或软件消抖；3.3V 上拉；施工提示：抖动导致计数跳变；中断中不要 delay；编码器带按键需去抖。
5. **SX1278 LoRa 模块（SPI）** 接线：VCC→3V3，GND→GND，NSS→GPIO5，SCK→GPIO18，MOSI→GPIO23，MISO→GPIO19，DIO0→GPIO，RESET→GPIO；电平/上拉/供电约束：3.3V 供电与逻辑；发射峰值电流约 100mA 级，需储能电容；注意：天线必须接好再发射；频段/功率符合法规；SPI 模式/寄存器配置按芯片手册；上电前用万用表核对 VCC-GND 不短路。
6. **MPU6050 六轴 IMU** — VCC→3V3，GND→GND，SDA→GPIO21，SCL→GPIO22；INT→GPIO（可选）；边界条件：3.3V；I2C 地址 0x68（AD0=0）/0x69（AD0=1）；易错点：模块常带 LDO 与电平转换，供电 5V 时 I2C 仍可能 5V 上拉，接 3.3V MCU 前测上拉电压；首次接线先只接电源与地，确认无发热再接入信号线。
7. **ST7789 1.3/1.54寸 SPI TFT**：推荐接线 VCC→3V3，GND→GND，SCL→GPIO18，SDA→GPIO23，CS→GPIO5，DC→GPIO，RST→GPIO，BL→3V3（或 PWM）；电气要求：3.3V 逻辑；背光电流大，建议 MOSFET/PWM 控制；施工提示：不同模块引脚命名不同（SDA/SCL 实为 MOSI/SCK）；初始化序列需匹配分辨率。
8. **IR 接收头 TSOP38238** 接线：VCC→3V3，GND→GND，OUT→GPIO 输入（带 10k 上拉）；电平/上拉/供电约束：3.3V；输出 38kHz 解调后的低电平脉冲；注意 5V 模块电平；注意：环境光/电源纹波干扰；RMT/中断解码 NEC 协议；不要长线未屏蔽；上电前用万用表核对 VCC-GND 不短路。
9. **SN65HVD230 CAN 收发器** — VCC→3V3，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/CANL→总线（双绞线）；边界条件：3.3V 收发器适合 ESP32 TWAI；总线两端 120Ω，CANH/CANL 差分；易错点：不能与 5V CAN 收发器直接混用逻辑电平（需确认）；终端电阻与线长；共地；首次接线先只接电源与地，确认无发热再接入信号线。
10. **NRF24L01+ 2.4GHz 模块**：推荐接线 VCC→3V3，GND→GND，CE→GPIO，CSN→GPIO5，SCK→GPIO18，MOSI→GPIO23，MISO→GPIO19；电气要求：3.3V 逻辑；模块电源敏感，VCC 并 10uF+100nF 电容；施工提示：通信距离短先查供电/天线/频道；SPI 速率与重发配置；PA/LNA 版本电流更大。
11. **HC-SR501 PIR 人体红外** 接线：VCC→5V（部分 3.3V 可用），GND→GND，OUT→GPIO（电平按型号）；电平/上拉/供电约束：输出 3.3V（常见 5V 模块输出 3.3V）；上电需约 30s 稳定；注意：灵敏度/延时电位器调节；避免热源/气流干扰；输出电平先用万用表确认；上电前用万用表核对 VCC-GND 不短路。
12. **L298N / TB6612 电机驱动** — 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM/ENA→GPIO，电机电源独立供电；边界条件：电机电源与逻辑电源共地；TB6612 逻辑 3.3V 兼容更好；L298N 压降约 2V；易错点：电机启停/换向产生反电动势与噪声；加 100nF 去耦与续流二极管；电源容量留余量；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| 有源/无源蜂鸣器 | VCC/正极→GPIO 经 NPN/MOSFET 驱动，GND→GND；无源需 PWM | GPIO 不能直接驱动 >20mA；感性蜂鸣器加续流二极管；3.3V/5V 按型号 | 无源蜂鸣器需要方波频率；有源只需电平；压电片易受潮 |
| SGP30/TVOC 气体传感器 | VCC→3V3，GND→GND，SDA→GPIO21，SCL→GPIO22 | 3.3V；I2C 上拉 4.7kΩ；地址 0x58 | 需预热/基线校准；I2C 时钟拉伸支持；避免硅氧烷/腐蚀性气体 |
| GPS NEO-6M/GPS 模块 | VCC→3.3/5V（按模块），GND→GND，TX→RX 引脚，RX→TX 引脚；PPS→GPIO（可选） | 3.3V TTL UART（模块带 LDO 时 VCC 5V，但 TX/RX 常为 3.3V）；有源天线供电 | 室内无定位；波特率默认 9600/38400；UART 交叉连接；PPS 精度 |
| 旋转编码器 EC11 | A→GPIO（上拉），B→GPIO（上拉），C/公共端→GND；按键→GPIO | 机械式需 RC 消抖（10k+100nF）或软件消抖；3.3V 上拉 | 抖动导致计数跳变；中断中不要 delay；编码器带按键需去抖 |
| SX1278 LoRa 模块（SPI） | VCC→3V3，GND→GND，NSS→GPIO5，SCK→GPIO18，MOSI→GPIO23，MISO→GPIO19，DIO0→GPIO，RESET→GPIO | 3.3V 供电与逻辑；发射峰值电流约 100mA 级，需储能电容 | 天线必须接好再发射；频段/功率符合法规；SPI 模式/寄存器配置按芯片手册 |
| MPU6050 六轴 IMU | VCC→3V3，GND→GND，SDA→GPIO21，SCL→GPIO22；INT→GPIO（可选） | 3.3V；I2C 地址 0x68（AD0=0）/0x69（AD0=1） | 模块常带 LDO 与电平转换，供电 5V 时 I2C 仍可能 5V 上拉，接 3.3V MCU 前测上拉电压 |

## 命令 / 代码片段

```c
// ESP32 classic GPIO / 外设初始化片段（ESP-IDF v5.5，）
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
// 备注：有源/无源蜂鸣器
```

## 使用与核验建议

本表用于 ESP32 classic 的「有源/无源蜂鸣器」核对：先确认供电/共地与 ESP32-PICO-D4 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：无源蜂鸣器需要方波频率；有源只需电平；压电片易受潮。
- 边界条件：3.3V；I2C 上拉 4.7kΩ；地址 0x58。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 classic 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「有源/无源蜂鸣器」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「有源/无源蜂鸣器」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- ESP32 Series Datasheet v4.2 (2024), Section 2 Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / SPI Flash
- ESP32 classic 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-esp32-classic-wiring-005](./r01-esp32-classic-wiring-005.md)

---

**上一篇**：[ESP32 classic 模块接线速查表：IR 接收头 TSOP38238（ESP32-Dev](./r01-esp32-classic-wiring-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic 模块接线速查表：旋转编码器 EC11（ESP32-WROOM-32E](./r01-esp32-classic-wiring-005.md)
