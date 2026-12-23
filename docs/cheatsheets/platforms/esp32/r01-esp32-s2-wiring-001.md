---
title: "ESP32-S2 模块接线速查表：继电器模块（1/2/4 路）（ESP32-S2-WROOM）"
description: "ESP32-S2 模块接线速查表：继电器模块（1/2/4 路）；适用 ESP32-S2-WROOM 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-WROOM / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC"
  - "ESP32-S2 Series Datasheet v1.4 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, USB OTG & RTC GPIO"
  - "ESP32-S2 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ESP32-S2 模块接线速查表：继电器模块（1/2/4 路）（ESP32-S2-WROOM）

> **适用型号/版本**：ESP32-S2（代表型号：ESP32-S2-WROOM）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S2-WROOM（ESP32-S2）
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash 典型；支持外部 PSRAM 与 USB OTG 1.1；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC
- 表型/平台组：模块接线（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **继电器模块（1/2/4 路）**：推荐接线 VCC→5V（按模块），GND→GND，IN→GPIO（注意高/低触发）；电气要求：继电器线圈电流大，需三极管/光耦驱动；模块常带光耦但多数为低电平触发；施工提示：220V 强电危险，做好隔离/安规；感性负载并联续流/RC 吸收；不要用 GPIO 直接驱动线圈。
2. **ST7789 1.3/1.54寸 SPI TFT** 接线：VCC→3V3，GND→GND，SCL→GPIO12，SDA→GPIO11，CS→GPIO10，DC→GPIO，RST→GPIO，BL→3V3（或 PWM）；电平/上拉/供电约束：3.3V 逻辑；背光电流大，建议 MOSFET/PWM 控制；注意：不同模块引脚命名不同（SDA/SCL 实为 MOSI/SCK）；初始化序列需匹配分辨率；上电前用万用表核对 VCC-GND 不短路。
3. **I2C OLED SSD1306 0.96寸** — VCC→3V3，GND→GND，SDA→GPIO8，SCL→GPIO9；边界条件：3.3V 供电；I2C 上拉 4.7kΩ；默认地址 0x3C（部分 0x3D）；易错点：长排线易花屏；初始化需发送电荷泵命令；用 `i2c` 扫描确认地址；首次接线先只接电源与地，确认无发热再接入信号线。
4. **microSD 卡模块（SPI）**：推荐接线 VCC→3V3，GND→GND，CS→GPIO10，MOSI→GPIO11，MISO→GPIO13，SCK→GPIO12；电气要求：3.3V 供电与逻辑；部分模块带 5V 容忍 LDO；SD 卡峰值电流大需 10uF 去耦；施工提示：热插拔会损坏卡；文件系统用 FATFS/LittleFS；SPI 模式降低速率测试。
5. **HX711 称重模块** 接线：VCC→3.3/5V（按模块），GND→GND，DT→GPIO 输入，SCK→GPIO 输出；电平/上拉/供电约束：电桥供电稳定（AVDD 噪声影响精度）；3.3V 供电时逻辑 3.3V；注意：读数需去噪/去皮/校准；刷新率 10/80Hz 选择；称重传感器四线屏蔽；上电前用万用表核对 VCC-GND 不短路。
6. **MAX485 RS485 模块** — VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制）；边界条件：3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线；易错点：总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护；首次接线先只接电源与地，确认无发热再接入信号线。
7. **HC-SR04 超声波测距**：推荐接线 VCC→5V，GND→GND，TRIG→GPIO 输出，ECHO→GPIO 输入（经分压/电平转换）；电气要求：5V 供电；ECHO 输出 5V，3.3V MCU 必须分压或电平转换；施工提示：不可测太近/太远/斜面无回波；测量间隔 ≥60ms；ECHO 高电平时间换算距离。
8. **DS18B20 温度传感器** 接线：VCC→3V3，GND→GND，DQ→GPIO；4.7kΩ 上拉 DQ 到 3V3；电平/上拉/供电约束：3.3V 或 5V 供电按型号；1-Wire 开漏需上拉 4.7kΩ；注意：长线需减小上拉并加屏蔽；寄生供电模式需强上拉；地址唯一需先扫描；上电前用万用表核对 VCC-GND 不短路。
9. **ILI9341 2.4/2.8寸 SPI TFT** — VCC→3V3，GND→GND，SCK→GPIO12，MOSI→GPIO11，CS→GPIO10，DC→GPIO，RST→GPIO，LED→3V3/限流；边界条件：3.3V 逻辑；部分模块需要 5V 背光供电，注意共地；易错点：刷新率受 SPI 时钟限制；DMA/双缓冲可提高帧率；触摸芯片需另接 SPI/I2C；首次接线先只接电源与地，确认无发热再接入信号线。
10. **DHT22 温湿度**：推荐接线 VCC→3V3（或 5V 按模块），GND→GND，DATA→GPIO；4.7k–10k 上拉；电气要求：3.3V 供电时逻辑 3.3V；5V 供电输出高电平 5V，3.3V MCU 需电平转换/分压；施工提示：时序严格，读间隔 ≥2s；中断关太久会读失败。
11. **GPS NEO-6M/GPS 模块** 接线：VCC→3.3/5V（按模块），GND→GND，TX→RX 引脚，RX→TX 引脚；PPS→GPIO（可选）；电平/上拉/供电约束：3.3V TTL UART（模块带 LDO 时 VCC 5V，但 TX/RX 常为 3.3V）；有源天线供电；注意：室内无定位；波特率默认 9600/38400；UART 交叉连接；PPS 精度；上电前用万用表核对 VCC-GND 不短路。
12. **HC-SR501 PIR 人体红外** — VCC→5V（部分 3.3V 可用），GND→GND，OUT→GPIO（电平按型号）；边界条件：输出 3.3V（常见 5V 模块输出 3.3V）；上电需约 30s 稳定；易错点：灵敏度/延时电位器调节；避免热源/气流干扰；输出电平先用万用表确认；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| 继电器模块（1/2/4 路） | VCC→5V（按模块），GND→GND，IN→GPIO（注意高/低触发） | 继电器线圈电流大，需三极管/光耦驱动；模块常带光耦但多数为低电平触发 | 220V 强电危险，做好隔离/安规；感性负载并联续流/RC 吸收；不要用 GPIO 直接驱动线圈 |
| ST7789 1.3/1.54寸 SPI TFT | VCC→3V3，GND→GND，SCL→GPIO12，SDA→GPIO11，CS→GPIO10，DC→GPIO，RST→GPIO，BL→3V3（或 PWM） | 3.3V 逻辑；背光电流大，建议 MOSFET/PWM 控制 | 不同模块引脚命名不同（SDA/SCL 实为 MOSI/SCK）；初始化序列需匹配分辨率 |
| I2C OLED SSD1306 0.96寸 | VCC→3V3，GND→GND，SDA→GPIO8，SCL→GPIO9 | 3.3V 供电；I2C 上拉 4.7kΩ；默认地址 0x3C（部分 0x3D） | 长排线易花屏；初始化需发送电荷泵命令；用 'i2c' 扫描确认地址 |
| microSD 卡模块（SPI） | VCC→3V3，GND→GND，CS→GPIO10，MOSI→GPIO11，MISO→GPIO13，SCK→GPIO12 | 3.3V 供电与逻辑；部分模块带 5V 容忍 LDO；SD 卡峰值电流大需 10uF 去耦 | 热插拔会损坏卡；文件系统用 FATFS/LittleFS；SPI 模式降低速率测试 |
| HX711 称重模块 | VCC→3.3/5V（按模块），GND→GND，DT→GPIO 输入，SCK→GPIO 输出 | 电桥供电稳定（AVDD 噪声影响精度）；3.3V 供电时逻辑 3.3V | 读数需去噪/去皮/校准；刷新率 10/80Hz 选择；称重传感器四线屏蔽 |
| MAX485 RS485 模块 | VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制） | 3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线 | 总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护 |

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
// 备注：继电器模块（1/2/4 路）
```

## 使用与核验建议

本表用于 ESP32-S2 的「继电器模块（1/2/4 路）」核对：先确认供电/共地与 ESP32-S2-WROOM 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：220V 强电危险，做好隔离/安规；感性负载并联续流/RC 吸收；不要用 GPIO 直接驱动线圈。
- 边界条件：3.3V 逻辑；背光电流大，建议 MOSFET/PWM 控制。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-S2 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「继电器模块（1/2/4 路）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「继电器模块（1/2/4 路）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-esp32-s2-wiring-002](./r01-esp32-s2-wiring-002.md)

---

**上一篇**：[ESP32-S2 工具链命令速查表：查看 Flash/内存大小（ESP32-S2-Saola-1](./r01-esp32-s2-toolchain-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S2 模块接线速查表：HC-SR04 超声波测距（ESP32-S2-Saola-1](./r01-esp32-s2-wiring-002.md)
