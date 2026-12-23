---
title: "ESP32 classic 模块接线速查表：IR 接收头 TSOP38238（ESP32-DevKitC V4）"
description: "ESP32 classic 模块接线速查表：IR 接收头 TSOP38238；适用 ESP32-DevKitC V4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-DevKitC V4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT"
  - "ESP32 Series Datasheet v4.2 (2024), Section 2 Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / SPI Flash"
  - "ESP32 classic 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ESP32 classic 模块接线速查表：IR 接收头 TSOP38238（ESP32-DevKitC V4）

> **适用型号/版本**：ESP32 classic（代表型号：ESP32-DevKitC V4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-DevKitC V4（ESP32 classic）
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash（WROOM-32E）/ 8 MB PSRAM 可选（WROVER-E）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：模块接线（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **IR 接收头 TSOP38238**：推荐接线 VCC→3V3，GND→GND，OUT→GPIO 输入（带 10k 上拉）；电气要求：3.3V；输出 38kHz 解调后的低电平脉冲；注意 5V 模块电平；施工提示：环境光/电源纹波干扰；RMT/中断解码 NEC 协议；不要长线未屏蔽。
2. **旋转编码器 EC11** 接线：A→GPIO（上拉），B→GPIO（上拉），C/公共端→GND；按键→GPIO；电平/上拉/供电约束：机械式需 RC 消抖（10k+100nF）或软件消抖；3.3V 上拉；注意：抖动导致计数跳变；中断中不要 delay；编码器带按键需去抖；上电前用万用表核对 VCC-GND 不短路。
3. **microSD 卡模块（SPI）** — VCC→3V3，GND→GND，CS→GPIO5，MOSI→GPIO23，MISO→GPIO19，SCK→GPIO18；边界条件：3.3V 供电与逻辑；部分模块带 5V 容忍 LDO；SD 卡峰值电流大需 10uF 去耦；易错点：热插拔会损坏卡；文件系统用 FATFS/LittleFS；SPI 模式降低速率测试；首次接线先只接电源与地，确认无发热再接入信号线。
4. **SN65HVD230 CAN 收发器**：推荐接线 VCC→3V3，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/CANL→总线（双绞线）；电气要求：3.3V 收发器适合 ESP32 TWAI；总线两端 120Ω，CANH/CANL 差分；施工提示：不能与 5V CAN 收发器直接混用逻辑电平（需确认）；终端电阻与线长；共地。
5. **GPS NEO-6M/GPS 模块** 接线：VCC→3.3/5V（按模块），GND→GND，TX→RX 引脚，RX→TX 引脚；PPS→GPIO（可选）；电平/上拉/供电约束：3.3V TTL UART（模块带 LDO 时 VCC 5V，但 TX/RX 常为 3.3V）；有源天线供电；注意：室内无定位；波特率默认 9600/38400；UART 交叉连接；PPS 精度；上电前用万用表核对 VCC-GND 不短路。
6. **ADS1115 16-bit ADC** — VCC→3V3，GND→GND，SDA→GPIO21，SCL→GPIO22；A0–A3 输入；边界条件：输入电压 0–VDD（不可超 3.3V）；I2C 地址 0x48–0x4B；PGA 增益配置；易错点：高阻信号加缓冲；单端/差分接法；参考电压与量程换算；首次接线先只接电源与地，确认无发热再接入信号线。
7. **SGP30/TVOC 气体传感器**：推荐接线 VCC→3V3，GND→GND，SDA→GPIO21，SCL→GPIO22；电气要求：3.3V；I2C 上拉 4.7kΩ；地址 0x58；施工提示：需预热/基线校准；I2C 时钟拉伸支持；避免硅氧烷/腐蚀性气体。
8. **MAX485 RS485 模块** 接线：VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制）；电平/上拉/供电约束：3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线；注意：总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护；上电前用万用表核对 VCC-GND 不短路。
9. **NRF24L01+ 2.4GHz 模块** — VCC→3V3，GND→GND，CE→GPIO，CSN→GPIO5，SCK→GPIO18，MOSI→GPIO23，MISO→GPIO19；边界条件：3.3V 逻辑；模块电源敏感，VCC 并 10uF+100nF 电容；易错点：通信距离短先查供电/天线/频道；SPI 速率与重发配置；PA/LNA 版本电流更大；首次接线先只接电源与地，确认无发热再接入信号线。
10. **SX1278 LoRa 模块（SPI）**：推荐接线 VCC→3V3，GND→GND，NSS→GPIO5，SCK→GPIO18，MOSI→GPIO23，MISO→GPIO19，DIO0→GPIO，RESET→GPIO；电气要求：3.3V 供电与逻辑；发射峰值电流约 100mA 级，需储能电容；施工提示：天线必须接好再发射；频段/功率符合法规；SPI 模式/寄存器配置按芯片手册。
11. **DHT22 温湿度** 接线：VCC→3V3（或 5V 按模块），GND→GND，DATA→GPIO；4.7k–10k 上拉；电平/上拉/供电约束：3.3V 供电时逻辑 3.3V；5V 供电输出高电平 5V，3.3V MCU 需电平转换/分压；注意：时序严格，读间隔 ≥2s；中断关太久会读失败；上电前用万用表核对 VCC-GND 不短路。
12. **HC-SR501 PIR 人体红外** — VCC→5V（部分 3.3V 可用），GND→GND，OUT→GPIO（电平按型号）；边界条件：输出 3.3V（常见 5V 模块输出 3.3V）；上电需约 30s 稳定；易错点：灵敏度/延时电位器调节；避免热源/气流干扰；输出电平先用万用表确认；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| IR 接收头 TSOP38238 | VCC→3V3，GND→GND，OUT→GPIO 输入（带 10k 上拉） | 3.3V；输出 38kHz 解调后的低电平脉冲；注意 5V 模块电平 | 环境光/电源纹波干扰；RMT/中断解码 NEC 协议；不要长线未屏蔽 |
| 旋转编码器 EC11 | A→GPIO（上拉），B→GPIO（上拉），C/公共端→GND；按键→GPIO | 机械式需 RC 消抖（10k+100nF）或软件消抖；3.3V 上拉 | 抖动导致计数跳变；中断中不要 delay；编码器带按键需去抖 |
| microSD 卡模块（SPI） | VCC→3V3，GND→GND，CS→GPIO5，MOSI→GPIO23，MISO→GPIO19，SCK→GPIO18 | 3.3V 供电与逻辑；部分模块带 5V 容忍 LDO；SD 卡峰值电流大需 10uF 去耦 | 热插拔会损坏卡；文件系统用 FATFS/LittleFS；SPI 模式降低速率测试 |
| SN65HVD230 CAN 收发器 | VCC→3V3，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/CANL→总线（双绞线） | 3.3V 收发器适合 ESP32 TWAI；总线两端 120Ω，CANH/CANL 差分 | 不能与 5V CAN 收发器直接混用逻辑电平（需确认）；终端电阻与线长；共地 |
| GPS NEO-6M/GPS 模块 | VCC→3.3/5V（按模块），GND→GND，TX→RX 引脚，RX→TX 引脚；PPS→GPIO（可选） | 3.3V TTL UART（模块带 LDO 时 VCC 5V，但 TX/RX 常为 3.3V）；有源天线供电 | 室内无定位；波特率默认 9600/38400；UART 交叉连接；PPS 精度 |
| ADS1115 16-bit ADC | VCC→3V3，GND→GND，SDA→GPIO21，SCL→GPIO22；A0–A3 输入 | 输入电压 0–VDD（不可超 3.3V）；I2C 地址 0x48–0x4B；PGA 增益配置 | 高阻信号加缓冲；单端/差分接法；参考电压与量程换算 |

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
// 备注：IR 接收头 TSOP38238
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：ESP32 classic 的「IR 接收头 TSOP38238」往往牵涉时钟、复用与电平三处约束，ESP32-DevKitC V4 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：环境光/电源纹波干扰；RMT/中断解码 NEC 协议；不要长线未屏蔽。
- 边界条件：机械式需 RC 消抖（10k+100nF）或软件消抖；3.3V 上拉。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 classic 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「IR 接收头 TSOP38238」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「IR 接收头 TSOP38238」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-esp32-classic-wiring-002](./r01-esp32-classic-wiring-002.md)

---

**上一篇**：[ESP32 classic 模块接线速查表：HX711 称重模块（ESP32-WROVER-E](./r01-esp32-classic-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic 模块接线速查表：有源/无源蜂鸣器（ESP32-PICO-D4 · R](./r01-esp32-classic-wiring-004.md)
