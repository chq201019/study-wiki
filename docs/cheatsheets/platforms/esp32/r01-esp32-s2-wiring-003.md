---
title: "ESP32-S2 模块接线速查表：INA219 电流/电压监测（ESP32-S2-DevKitM-1）"
description: "ESP32-S2 模块接线速查表：INA219 电流/电压监测；适用 ESP32-S2-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC"
  - "ESP32-S2 Series Datasheet v1.4 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, USB OTG & RTC GPIO"
  - "ESP32-S2 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ESP32-S2 模块接线速查表：INA219 电流/电压监测（ESP32-S2-DevKitM-1）

> **适用型号/版本**：ESP32-S2（代表型号：ESP32-S2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S2-DevKitM-1（ESP32-S2）
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash 典型；支持外部 PSRAM 与 USB OTG 1.1；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-S2 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 LEDC
- 表型/平台组：模块接线（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **INA219 电流/电压监测**：推荐接线 VCC→3V3，GND→GND，SDA→GPIO8，SCL→GPIO9；IN+ / IN- 串入负载回路；电气要求：高边采样共模电压范围按芯片；3.3V 逻辑；地址 0x40（A0/A1 可改）；施工提示：分流电阻功率/压降核算；被测电压不可超芯片绝对最大额定值；共地/隔离。
2. **ADS1115 16-bit ADC** 接线：VCC→3V3，GND→GND，SDA→GPIO8，SCL→GPIO9；A0–A3 输入；电平/上拉/供电约束：输入电压 0–VDD（不可超 3.3V）；I2C 地址 0x48–0x4B；PGA 增益配置；注意：高阻信号加缓冲；单端/差分接法；参考电压与量程换算；上电前用万用表核对 VCC-GND 不短路。
3. **旋转编码器 EC11** — A→GPIO（上拉），B→GPIO（上拉），C/公共端→GND；按键→GPIO；边界条件：机械式需 RC 消抖（10k+100nF）或软件消抖；3.3V 上拉；易错点：抖动导致计数跳变；中断中不要 delay；编码器带按键需去抖；首次接线先只接电源与地，确认无发热再接入信号线。
4. **HC-SR04 超声波测距**：推荐接线 VCC→5V，GND→GND，TRIG→GPIO 输出，ECHO→GPIO 输入（经分压/电平转换）；电气要求：5V 供电；ECHO 输出 5V，3.3V MCU 必须分压或电平转换；施工提示：不可测太近/太远/斜面无回波；测量间隔 ≥60ms；ECHO 高电平时间换算距离。
5. **GPS NEO-6M/GPS 模块** 接线：VCC→3.3/5V（按模块），GND→GND，TX→RX 引脚，RX→TX 引脚；PPS→GPIO（可选）；电平/上拉/供电约束：3.3V TTL UART（模块带 LDO 时 VCC 5V，但 TX/RX 常为 3.3V）；有源天线供电；注意：室内无定位；波特率默认 9600/38400；UART 交叉连接；PPS 精度；上电前用万用表核对 VCC-GND 不短路。
6. **ILI9341 2.4/2.8寸 SPI TFT** — VCC→3V3，GND→GND，SCK→GPIO12，MOSI→GPIO11，CS→GPIO10，DC→GPIO，RST→GPIO，LED→3V3/限流；边界条件：3.3V 逻辑；部分模块需要 5V 背光供电，注意共地；易错点：刷新率受 SPI 时钟限制；DMA/双缓冲可提高帧率；触摸芯片需另接 SPI/I2C；首次接线先只接电源与地，确认无发热再接入信号线。
7. **HC-SR501 PIR 人体红外**：推荐接线 VCC→5V（部分 3.3V 可用），GND→GND，OUT→GPIO（电平按型号）；电气要求：输出 3.3V（常见 5V 模块输出 3.3V）；上电需约 30s 稳定；施工提示：灵敏度/延时电位器调节；避免热源/气流干扰；输出电平先用万用表确认。
8. **继电器模块（1/2/4 路）** 接线：VCC→5V（按模块），GND→GND，IN→GPIO（注意高/低触发）；电平/上拉/供电约束：继电器线圈电流大，需三极管/光耦驱动；模块常带光耦但多数为低电平触发；注意：220V 强电危险，做好隔离/安规；感性负载并联续流/RC 吸收；不要用 GPIO 直接驱动线圈；上电前用万用表核对 VCC-GND 不短路。
9. **NRF24L01+ 2.4GHz 模块** — VCC→3V3，GND→GND，CE→GPIO，CSN→GPIO10，SCK→GPIO12，MOSI→GPIO11，MISO→GPIO13；边界条件：3.3V 逻辑；模块电源敏感，VCC 并 10uF+100nF 电容；易错点：通信距离短先查供电/天线/频道；SPI 速率与重发配置；PA/LNA 版本电流更大；首次接线先只接电源与地，确认无发热再接入信号线。
10. **microSD 卡模块（SPI）**：推荐接线 VCC→3V3，GND→GND，CS→GPIO10，MOSI→GPIO11，MISO→GPIO13，SCK→GPIO12；电气要求：3.3V 供电与逻辑；部分模块带 5V 容忍 LDO；SD 卡峰值电流大需 10uF 去耦；施工提示：热插拔会损坏卡；文件系统用 FATFS/LittleFS；SPI 模式降低速率测试。
11. **MPU6050 六轴 IMU** 接线：VCC→3V3，GND→GND，SDA→GPIO8，SCL→GPIO9；INT→GPIO（可选）；电平/上拉/供电约束：3.3V；I2C 地址 0x68（AD0=0）/0x69（AD0=1）；注意：模块常带 LDO 与电平转换，供电 5V 时 I2C 仍可能 5V 上拉，接 3.3V MCU 前测上拉电压；上电前用万用表核对 VCC-GND 不短路。
12. **SGP30/TVOC 气体传感器** — VCC→3V3，GND→GND，SDA→GPIO8，SCL→GPIO9；边界条件：3.3V；I2C 上拉 4.7kΩ；地址 0x58；易错点：需预热/基线校准；I2C 时钟拉伸支持；避免硅氧烷/腐蚀性气体；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| INA219 电流/电压监测 | VCC→3V3，GND→GND，SDA→GPIO8，SCL→GPIO9；IN+ / IN- 串入负载回路 | 高边采样共模电压范围按芯片；3.3V 逻辑；地址 0x40（A0/A1 可改） | 分流电阻功率/压降核算；被测电压不可超芯片绝对最大额定值；共地/隔离 |
| ADS1115 16-bit ADC | VCC→3V3，GND→GND，SDA→GPIO8，SCL→GPIO9；A0–A3 输入 | 输入电压 0–VDD（不可超 3.3V）；I2C 地址 0x48–0x4B；PGA 增益配置 | 高阻信号加缓冲；单端/差分接法；参考电压与量程换算 |
| 旋转编码器 EC11 | A→GPIO（上拉），B→GPIO（上拉），C/公共端→GND；按键→GPIO | 机械式需 RC 消抖（10k+100nF）或软件消抖；3.3V 上拉 | 抖动导致计数跳变；中断中不要 delay；编码器带按键需去抖 |
| HC-SR04 超声波测距 | VCC→5V，GND→GND，TRIG→GPIO 输出，ECHO→GPIO 输入（经分压/电平转换） | 5V 供电；ECHO 输出 5V，3.3V MCU 必须分压或电平转换 | 不可测太近/太远/斜面无回波；测量间隔 ≥60ms；ECHO 高电平时间换算距离 |
| GPS NEO-6M/GPS 模块 | VCC→3.3/5V（按模块），GND→GND，TX→RX 引脚，RX→TX 引脚；PPS→GPIO（可选） | 3.3V TTL UART（模块带 LDO 时 VCC 5V，但 TX/RX 常为 3.3V）；有源天线供电 | 室内无定位；波特率默认 9600/38400；UART 交叉连接；PPS 精度 |
| ILI9341 2.4/2.8寸 SPI TFT | VCC→3V3，GND→GND，SCK→GPIO12，MOSI→GPIO11，CS→GPIO10，DC→GPIO，RST→GPIO，LED→3V3/限流 | 3.3V 逻辑；部分模块需要 5V 背光供电，注意共地 | 刷新率受 SPI 时钟限制；DMA/双缓冲可提高帧率；触摸芯片需另接 SPI/I2C |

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
// 备注：INA219 电流/电压监测
```

## 使用与核验建议

在 ESP32-S2-DevKitM-1 上落实「INA219 电流/电压监测」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：分流电阻功率/压降核算；被测电压不可超芯片绝对最大额定值；共地/隔离。
- 边界条件：输入电压 0–VDD（不可超 3.3V）；I2C 地址 0x48–0x4B；PGA 增益配置。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-S2 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「INA219 电流/电压监测」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「INA219 电流/电压监测」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-esp32-s2-wiring-006](./r01-esp32-s2-wiring-006.md)

---

**上一篇**：[ESP32-S2 模块接线速查表：HC-SR04 超声波测距（ESP32-S2-Saola-1](./r01-esp32-s2-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S2 模块接线速查表：WS2812B RGB 灯带（ESP32-S2-MINI-1](./r01-esp32-s2-wiring-004.md)
