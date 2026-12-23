---
title: "ESP32 classic 模块接线速查表：旋转编码器 EC11（ESP32-WROOM-32E）"
description: "ESP32 classic 模块接线速查表：旋转编码器 EC11；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROOM-32E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT"
  - "ESP32 Series Datasheet v4.2 (2024), Section 2 Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / SPI Flash"
  - "ESP32 classic 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ESP32 classic 模块接线速查表：旋转编码器 EC11（ESP32-WROOM-32E）

> **适用型号/版本**：ESP32 classic（代表型号：ESP32-WROOM-32E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-WROOM-32E（ESP32 classic）
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash（WROOM-32E）/ 8 MB PSRAM 可选（WROVER-E）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：模块接线（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **旋转编码器 EC11**：推荐接线 A→GPIO（上拉），B→GPIO（上拉），C/公共端→GND；按键→GPIO；电气要求：机械式需 RC 消抖（10k+100nF）或软件消抖；3.3V 上拉；施工提示：抖动导致计数跳变；中断中不要 delay；编码器带按键需去抖。
2. **INA219 电流/电压监测** 接线：VCC→3V3，GND→GND，SDA→GPIO21，SCL→GPIO22；IN+ / IN- 串入负载回路；电平/上拉/供电约束：高边采样共模电压范围按芯片；3.3V 逻辑；地址 0x40（A0/A1 可改）；注意：分流电阻功率/压降核算；被测电压不可超芯片绝对最大额定值；共地/隔离；上电前用万用表核对 VCC-GND 不短路。
3. **继电器模块（1/2/4 路）** — VCC→5V（按模块），GND→GND，IN→GPIO（注意高/低触发）；边界条件：继电器线圈电流大，需三极管/光耦驱动；模块常带光耦但多数为低电平触发；易错点：220V 强电危险，做好隔离/安规；感性负载并联续流/RC 吸收；不要用 GPIO 直接驱动线圈；首次接线先只接电源与地，确认无发热再接入信号线。
4. **ADS1115 16-bit ADC**：推荐接线 VCC→3V3，GND→GND，SDA→GPIO21，SCL→GPIO22；A0–A3 输入；电气要求：输入电压 0–VDD（不可超 3.3V）；I2C 地址 0x48–0x4B；PGA 增益配置；施工提示：高阻信号加缓冲；单端/差分接法；参考电压与量程换算。
5. **microSD 卡模块（SPI）** 接线：VCC→3V3，GND→GND，CS→GPIO5，MOSI→GPIO23，MISO→GPIO19，SCK→GPIO18；电平/上拉/供电约束：3.3V 供电与逻辑；部分模块带 5V 容忍 LDO；SD 卡峰值电流大需 10uF 去耦；注意：热插拔会损坏卡；文件系统用 FATFS/LittleFS；SPI 模式降低速率测试；上电前用万用表核对 VCC-GND 不短路。
6. **HX711 称重模块** — VCC→3.3/5V（按模块），GND→GND，DT→GPIO 输入，SCK→GPIO 输出；边界条件：电桥供电稳定（AVDD 噪声影响精度）；3.3V 供电时逻辑 3.3V；易错点：读数需去噪/去皮/校准；刷新率 10/80Hz 选择；称重传感器四线屏蔽；首次接线先只接电源与地，确认无发热再接入信号线。
7. **HC-SR501 PIR 人体红外**：推荐接线 VCC→5V（部分 3.3V 可用），GND→GND，OUT→GPIO（电平按型号）；电气要求：输出 3.3V（常见 5V 模块输出 3.3V）；上电需约 30s 稳定；施工提示：灵敏度/延时电位器调节；避免热源/气流干扰；输出电平先用万用表确认。
8. **DHT22 温湿度** 接线：VCC→3V3（或 5V 按模块），GND→GND，DATA→GPIO；4.7k–10k 上拉；电平/上拉/供电约束：3.3V 供电时逻辑 3.3V；5V 供电输出高电平 5V，3.3V MCU 需电平转换/分压；注意：时序严格，读间隔 ≥2s；中断关太久会读失败；上电前用万用表核对 VCC-GND 不短路。
9. **I2C OLED SSD1306 0.96寸** — VCC→3V3，GND→GND，SDA→GPIO21，SCL→GPIO22；边界条件：3.3V 供电；I2C 上拉 4.7kΩ；默认地址 0x3C（部分 0x3D）；易错点：长排线易花屏；初始化需发送电荷泵命令；用 `i2c` 扫描确认地址；首次接线先只接电源与地，确认无发热再接入信号线。
10. **MAX485 RS485 模块**：推荐接线 VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制）；电气要求：3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线；施工提示：总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护。
11. **NRF24L01+ 2.4GHz 模块** 接线：VCC→3V3，GND→GND，CE→GPIO，CSN→GPIO5，SCK→GPIO18，MOSI→GPIO23，MISO→GPIO19；电平/上拉/供电约束：3.3V 逻辑；模块电源敏感，VCC 并 10uF+100nF 电容；注意：通信距离短先查供电/天线/频道；SPI 速率与重发配置；PA/LNA 版本电流更大；上电前用万用表核对 VCC-GND 不短路。
12. **SN65HVD230 CAN 收发器** — VCC→3V3，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/CANL→总线（双绞线）；边界条件：3.3V 收发器适合 ESP32 TWAI；总线两端 120Ω，CANH/CANL 差分；易错点：不能与 5V CAN 收发器直接混用逻辑电平（需确认）；终端电阻与线长；共地；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11 | A→GPIO（上拉），B→GPIO（上拉），C/公共端→GND；按键→GPIO | 机械式需 RC 消抖（10k+100nF）或软件消抖；3.3V 上拉 | 抖动导致计数跳变；中断中不要 delay；编码器带按键需去抖 |
| INA219 电流/电压监测 | VCC→3V3，GND→GND，SDA→GPIO21，SCL→GPIO22；IN+ / IN- 串入负载回路 | 高边采样共模电压范围按芯片；3.3V 逻辑；地址 0x40（A0/A1 可改） | 分流电阻功率/压降核算；被测电压不可超芯片绝对最大额定值；共地/隔离 |
| 继电器模块（1/2/4 路） | VCC→5V（按模块），GND→GND，IN→GPIO（注意高/低触发） | 继电器线圈电流大，需三极管/光耦驱动；模块常带光耦但多数为低电平触发 | 220V 强电危险，做好隔离/安规；感性负载并联续流/RC 吸收；不要用 GPIO 直接驱动线圈 |
| ADS1115 16-bit ADC | VCC→3V3，GND→GND，SDA→GPIO21，SCL→GPIO22；A0–A3 输入 | 输入电压 0–VDD（不可超 3.3V）；I2C 地址 0x48–0x4B；PGA 增益配置 | 高阻信号加缓冲；单端/差分接法；参考电压与量程换算 |
| microSD 卡模块（SPI） | VCC→3V3，GND→GND，CS→GPIO5，MOSI→GPIO23，MISO→GPIO19，SCK→GPIO18 | 3.3V 供电与逻辑；部分模块带 5V 容忍 LDO；SD 卡峰值电流大需 10uF 去耦 | 热插拔会损坏卡；文件系统用 FATFS/LittleFS；SPI 模式降低速率测试 |
| HX711 称重模块 | VCC→3.3/5V（按模块），GND→GND，DT→GPIO 输入，SCK→GPIO 输出 | 电桥供电稳定（AVDD 噪声影响精度）；3.3V 供电时逻辑 3.3V | 读数需去噪/去皮/校准；刷新率 10/80Hz 选择；称重传感器四线屏蔽 |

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
// 备注：旋转编码器 EC11
```

## 使用与核验建议

把本表当作 ESP32 classic 的「旋转编码器 EC11」检查单：硬件上先查 ESP32-WROOM-32E 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：抖动导致计数跳变；中断中不要 delay；编码器带按键需去抖。
- 边界条件：高边采样共模电压范围按芯片；3.3V 逻辑；地址 0x40（A0/A1 可改）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 classic 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C3 时：先核对目标平台 Pin Definitions/设备树中与「旋转编码器 EC11」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「旋转编码器 EC11」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-esp32-classic-wiring-007](./r01-esp32-classic-wiring-007.md)

---

**上一篇**：[ESP32 classic 模块接线速查表：有源/无源蜂鸣器（ESP32-PICO-D4 · R](./r01-esp32-classic-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic 模块接线速查表：HC-SR04 超声波测距（ESP32-WROVER](./r01-esp32-classic-wiring-006.md)
