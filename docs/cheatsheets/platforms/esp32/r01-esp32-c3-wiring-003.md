---
title: "ESP32-C3 模块接线速查表：HC-SR501 PIR 人体红外（ESP32-C3-SuperMini）"
description: "ESP32-C3 模块接线速查表：HC-SR501 PIR 人体红外；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-SuperMini / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX"
  - "ESP32-C3 Series Datasheet v1.4 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & USB Serial/JTAG"
  - "ESP32-C3 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ESP32-C3 模块接线速查表：HC-SR501 PIR 人体红外（ESP32-C3-SuperMini）

> **适用型号/版本**：ESP32-C3（代表型号：ESP32-C3-SuperMini）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3-SuperMini（ESP32-C3）
- 芯片/内核：RISC-V 单核 160 MHz（RV32IMC）
- 存储/SDK 版本：4 MB SPI Flash 典型；400 KB SRAM；无 PSRAM 扩展接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX
- 表型/平台组：模块接线（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **HC-SR501 PIR 人体红外**：推荐接线 VCC→5V（部分 3.3V 可用），GND→GND，OUT→GPIO（电平按型号）；电气要求：输出 3.3V（常见 5V 模块输出 3.3V）；上电需约 30s 稳定；施工提示：灵敏度/延时电位器调节；避免热源/气流干扰；输出电平先用万用表确认。
2. **SGP30/TVOC 气体传感器** 接线：VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；电平/上拉/供电约束：3.3V；I2C 上拉 4.7kΩ；地址 0x58；注意：需预热/基线校准；I2C 时钟拉伸支持；避免硅氧烷/腐蚀性气体；上电前用万用表核对 VCC-GND 不短路。
3. **BME280/BMP280 温湿度气压** — VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；边界条件：3.3V；I2C 上拉 4.7kΩ；BMP280 地址 0x76/0x77，BME280 同；易错点：5V 模块多数板载 LDO，但逻辑电平仍可能 5V，需确认 SDA/SCL 电平；首次接线先只接电源与地，确认无发热再接入信号线。
4. **MAX485 RS485 模块**：推荐接线 VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制）；电气要求：3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线；施工提示：总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护。
5. **SX1278 LoRa 模块（SPI）** 接线：VCC→3V3，GND→GND，NSS→GPIO10，SCK→GPIO2，MOSI→GPIO6，MISO→GPIO7，DIO0→GPIO，RESET→GPIO；电平/上拉/供电约束：3.3V 供电与逻辑；发射峰值电流约 100mA 级，需储能电容；注意：天线必须接好再发射；频段/功率符合法规；SPI 模式/寄存器配置按芯片手册；上电前用万用表核对 VCC-GND 不短路。
6. **I2C OLED SSD1306 0.96寸** — VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；边界条件：3.3V 供电；I2C 上拉 4.7kΩ；默认地址 0x3C（部分 0x3D）；易错点：长排线易花屏；初始化需发送电荷泵命令；用 `i2c` 扫描确认地址；首次接线先只接电源与地，确认无发热再接入信号线。
7. **SG90/MG996R 舵机**：推荐接线电源红线→5V（独立电源），棕线→GND（共地），橙线→GPIO PWM；电气要求：堵转电流可达 500mA–2A，必须独立 5V 供电，不能从板载 3V3 取电；施工提示：控制信号 50Hz，脉宽 1–2ms；电源跌落会引起 MCU 复位；加减速/限位保护。
8. **DS18B20 温度传感器** 接线：VCC→3V3，GND→GND，DQ→GPIO；4.7kΩ 上拉 DQ 到 3V3；电平/上拉/供电约束：3.3V 或 5V 供电按型号；1-Wire 开漏需上拉 4.7kΩ；注意：长线需减小上拉并加屏蔽；寄生供电模式需强上拉；地址唯一需先扫描；上电前用万用表核对 VCC-GND 不短路。
9. **L298N / TB6612 电机驱动** — 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM/ENA→GPIO，电机电源独立供电；边界条件：电机电源与逻辑电源共地；TB6612 逻辑 3.3V 兼容更好；L298N 压降约 2V；易错点：电机启停/换向产生反电动势与噪声；加 100nF 去耦与续流二极管；电源容量留余量；首次接线先只接电源与地，确认无发热再接入信号线。
10. **microSD 卡模块（SPI）**：推荐接线 VCC→3V3，GND→GND，CS→GPIO10，MOSI→GPIO6，MISO→GPIO7，SCK→GPIO2；电气要求：3.3V 供电与逻辑；部分模块带 5V 容忍 LDO；SD 卡峰值电流大需 10uF 去耦；施工提示：热插拔会损坏卡；文件系统用 FATFS/LittleFS；SPI 模式降低速率测试。
11. **旋转编码器 EC11** 接线：A→GPIO（上拉），B→GPIO（上拉），C/公共端→GND；按键→GPIO；电平/上拉/供电约束：机械式需 RC 消抖（10k+100nF）或软件消抖；3.3V 上拉；注意：抖动导致计数跳变；中断中不要 delay；编码器带按键需去抖；上电前用万用表核对 VCC-GND 不短路。
12. **IR 接收头 TSOP38238** — VCC→3V3，GND→GND，OUT→GPIO 输入（带 10k 上拉）；边界条件：3.3V；输出 38kHz 解调后的低电平脉冲；注意 5V 模块电平；易错点：环境光/电源纹波干扰；RMT/中断解码 NEC 协议；不要长线未屏蔽；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| HC-SR501 PIR 人体红外 | VCC→5V（部分 3.3V 可用），GND→GND，OUT→GPIO（电平按型号） | 输出 3.3V（常见 5V 模块输出 3.3V）；上电需约 30s 稳定 | 灵敏度/延时电位器调节；避免热源/气流干扰；输出电平先用万用表确认 |
| SGP30/TVOC 气体传感器 | VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5 | 3.3V；I2C 上拉 4.7kΩ；地址 0x58 | 需预热/基线校准；I2C 时钟拉伸支持；避免硅氧烷/腐蚀性气体 |
| BME280/BMP280 温湿度气压 | VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5 | 3.3V；I2C 上拉 4.7kΩ；BMP280 地址 0x76/0x77，BME280 同 | 5V 模块多数板载 LDO，但逻辑电平仍可能 5V，需确认 SDA/SCL 电平 |
| MAX485 RS485 模块 | VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制） | 3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线 | 总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护 |
| SX1278 LoRa 模块（SPI） | VCC→3V3，GND→GND，NSS→GPIO10，SCK→GPIO2，MOSI→GPIO6，MISO→GPIO7，DIO0→GPIO，RESET→GPIO | 3.3V 供电与逻辑；发射峰值电流约 100mA 级，需储能电容 | 天线必须接好再发射；频段/功率符合法规；SPI 模式/寄存器配置按芯片手册 |
| I2C OLED SSD1306 0.96寸 | VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5 | 3.3V 供电；I2C 上拉 4.7kΩ；默认地址 0x3C（部分 0x3D） | 长排线易花屏；初始化需发送电荷泵命令；用 'i2c' 扫描确认地址 |

## 命令 / 代码片段

```c
// ESP32-C3 GPIO / 外设初始化片段（ESP-IDF v5.5，）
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
// 备注：HC-SR501 PIR 人体红外
```

## 使用与核验建议

本页聚焦 ESP32-C3 的「HC-SR501 PIR 人体红外」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP32-C3-SuperMini 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：灵敏度/延时电位器调节；避免热源/气流干扰；输出电平先用万用表确认。
- 边界条件：3.3V；I2C 上拉 4.7kΩ；地址 0x58。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「HC-SR501 PIR 人体红外」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「HC-SR501 PIR 人体红外」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3, Ch.4 GPIO / Ch.5 IO MUX
- ESP32-C3 Series Datasheet v1.4 (2024), Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & USB Serial/JTAG
- ESP32-C3 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-esp32-c3-wiring-008](./r01-esp32-c3-wiring-008.md)

---

**上一篇**：[ESP32-C3 模块接线速查表：microSD 卡模块（SPI）（ESP32-C3-DevKi](./r01-esp32-c3-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C3 模块接线速查表：有源/无源蜂鸣器（ESP32-C3-MINI-1 ·](./r01-esp32-c3-wiring-004.md)
