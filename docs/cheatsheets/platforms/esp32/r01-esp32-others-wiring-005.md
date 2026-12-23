---
title: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：MAX485 RS485 模块（ESP32-P4）"
description: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：MAX485 RS485 模块；适用 ESP32-P4 与 ESP-IDF v5.5.x（按型号支持矩阵）。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-P4 / ESP-IDF v5.5.x（按型号支持矩阵）"
sources:
  - "Espressif ESP32-C2 Technical Reference Manual v1.x"
  - "Espressif ESP32-C5 Technical Reference Manual v0.5+ / Datasheet"
  - "Espressif ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（2026-12 核验）"
  - "ESP32-C2/C5/C61/H2/P4 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 模块接线速查表：MAX485 RS485 模块（ESP32-P4）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表型号：ESP32-P4）｜ **SDK/工具链**：ESP-IDF v5.5.x（按型号支持矩阵） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-P4（ESP32-C2/C5/C61/H2/P4）
- 芯片/内核：RISC-V 单核/多核（C2/C5/C61/H2/P4 按型号）
- 存储/SDK 版本：Flash/PSRAM 容量按具体模组型号；P4 支持大容量 PSRAM 与 MIPI-DSI/CSI；ESP-IDF v5.5.x（按型号支持矩阵）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual v1.x
- 表型/平台组：模块接线（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **MAX485 RS485 模块**：推荐接线 VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制）；电气要求：3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线；施工提示：总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护。
2. **DHT22 温湿度** 接线：VCC→3V3（或 5V 按模块），GND→GND，DATA→GPIO；4.7k–10k 上拉；电平/上拉/供电约束：3.3V 供电时逻辑 3.3V；5V 供电输出高电平 5V，3.3V MCU 需电平转换/分压；注意：时序严格，读间隔 ≥2s；中断关太久会读失败；上电前用万用表核对 VCC-GND 不短路。
3. **继电器模块（1/2/4 路）** — VCC→5V（按模块），GND→GND，IN→GPIO（注意高/低触发）；边界条件：继电器线圈电流大，需三极管/光耦驱动；模块常带光耦但多数为低电平触发；易错点：220V 强电危险，做好隔离/安规；感性负载并联续流/RC 吸收；不要用 GPIO 直接驱动线圈；首次接线先只接电源与地，确认无发热再接入信号线。
4. **SN65HVD230 CAN 收发器**：推荐接线 VCC→3V3，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/CANL→总线（双绞线）；电气要求：3.3V 收发器适合 ESP32 TWAI；总线两端 120Ω，CANH/CANL 差分；施工提示：不能与 5V CAN 收发器直接混用逻辑电平（需确认）；终端电阻与线长；共地。
5. **ILI9341 2.4/2.8寸 SPI TFT** 接线：VCC→3V3，GND→GND，SCK→GPIO2，MOSI→GPIO6，CS→GPIO10，DC→GPIO，RST→GPIO，LED→3V3/限流；电平/上拉/供电约束：3.3V 逻辑；部分模块需要 5V 背光供电，注意共地；注意：刷新率受 SPI 时钟限制；DMA/双缓冲可提高帧率；触摸芯片需另接 SPI/I2C；上电前用万用表核对 VCC-GND 不短路。
6. **ADS1115 16-bit ADC** — VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；A0–A3 输入；边界条件：输入电压 0–VDD（不可超 3.3V）；I2C 地址 0x48–0x4B；PGA 增益配置；易错点：高阻信号加缓冲；单端/差分接法；参考电压与量程换算；首次接线先只接电源与地，确认无发热再接入信号线。
7. **INA219 电流/电压监测**：推荐接线 VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；IN+ / IN- 串入负载回路；电气要求：高边采样共模电压范围按芯片；3.3V 逻辑；地址 0x40（A0/A1 可改）；施工提示：分流电阻功率/压降核算；被测电压不可超芯片绝对最大额定值；共地/隔离。
8. **DS18B20 温度传感器** 接线：VCC→3V3，GND→GND，DQ→GPIO；4.7kΩ 上拉 DQ 到 3V3；电平/上拉/供电约束：3.3V 或 5V 供电按型号；1-Wire 开漏需上拉 4.7kΩ；注意：长线需减小上拉并加屏蔽；寄生供电模式需强上拉；地址唯一需先扫描；上电前用万用表核对 VCC-GND 不短路。
9. **HC-SR501 PIR 人体红外** — VCC→5V（部分 3.3V 可用），GND→GND，OUT→GPIO（电平按型号）；边界条件：输出 3.3V（常见 5V 模块输出 3.3V）；上电需约 30s 稳定；易错点：灵敏度/延时电位器调节；避免热源/气流干扰；输出电平先用万用表确认；首次接线先只接电源与地，确认无发热再接入信号线。
10. **IR 接收头 TSOP38238**：推荐接线 VCC→3V3，GND→GND，OUT→GPIO 输入（带 10k 上拉）；电气要求：3.3V；输出 38kHz 解调后的低电平脉冲；注意 5V 模块电平；施工提示：环境光/电源纹波干扰；RMT/中断解码 NEC 协议；不要长线未屏蔽。
11. **HC-SR04 超声波测距** 接线：VCC→5V，GND→GND，TRIG→GPIO 输出，ECHO→GPIO 输入（经分压/电平转换）；电平/上拉/供电约束：5V 供电；ECHO 输出 5V，3.3V MCU 必须分压或电平转换；注意：不可测太近/太远/斜面无回波；测量间隔 ≥60ms；ECHO 高电平时间换算距离；上电前用万用表核对 VCC-GND 不短路。
12. **WS2812B RGB 灯带** — VDD→5V，GND→GND（与主控共地），DIN→GPIO（经 330Ω/电平转换）；边界条件：5V 供电，数据高电平需 ≥3.5V，3.3V GPIO 可能不稳定，用 74HCT245/电平转换或短距离；易错点：大电流灯带独立供电并共地；每颗灯 60mA 满载；电源端 470uF+100nF；RMT/SPI 驱动；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| MAX485 RS485 模块 | VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制） | 3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线 | 总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护 |
| DHT22 温湿度 | VCC→3V3（或 5V 按模块），GND→GND，DATA→GPIO；4.7k–10k 上拉 | 3.3V 供电时逻辑 3.3V；5V 供电输出高电平 5V，3.3V MCU 需电平转换/分压 | 时序严格，读间隔 ≥2s；中断关太久会读失败 |
| 继电器模块（1/2/4 路） | VCC→5V（按模块），GND→GND，IN→GPIO（注意高/低触发） | 继电器线圈电流大，需三极管/光耦驱动；模块常带光耦但多数为低电平触发 | 220V 强电危险，做好隔离/安规；感性负载并联续流/RC 吸收；不要用 GPIO 直接驱动线圈 |
| SN65HVD230 CAN 收发器 | VCC→3V3，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/CANL→总线（双绞线） | 3.3V 收发器适合 ESP32 TWAI；总线两端 120Ω，CANH/CANL 差分 | 不能与 5V CAN 收发器直接混用逻辑电平（需确认）；终端电阻与线长；共地 |
| ILI9341 2.4/2.8寸 SPI TFT | VCC→3V3，GND→GND，SCK→GPIO2，MOSI→GPIO6，CS→GPIO10，DC→GPIO，RST→GPIO，LED→3V3/限流 | 3.3V 逻辑；部分模块需要 5V 背光供电，注意共地 | 刷新率受 SPI 时钟限制；DMA/双缓冲可提高帧率；触摸芯片需另接 SPI/I2C |
| ADS1115 16-bit ADC | VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；A0–A3 输入 | 输入电压 0–VDD（不可超 3.3V）；I2C 地址 0x48–0x4B；PGA 增益配置 | 高阻信号加缓冲；单端/差分接法；参考电压与量程换算 |

## 命令 / 代码片段

```c
// ESP32-C2/C5/C61/H2/P4 GPIO / 外设初始化片段（ESP-IDF v5.5，）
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
// 备注：MAX485 RS485 模块
```

## 使用与核验建议

用于 ESP32-C2/C5/C61/H2/P4 项目评审时，可按「MAX485 RS485 模块」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ESP32-P4 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护。
- 边界条件：3.3V 供电时逻辑 3.3V；5V 供电输出高电平 5V，3.3V MCU 需电平转换/分压。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C2/C5/C61/H2/P4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C3 时：先核对目标平台 Pin Definitions/设备树中与「MAX485 RS485 模块」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「MAX485 RS485 模块」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-C2 Technical Reference Manual v1.x
- Espressif ESP32-C5 Technical Reference Manual v0.5+ / Datasheet
- Espressif ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（2026-12 核验）
- ESP32-C2/C5/C61/H2/P4 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-esp32-others-wiring-004](./r01-esp32-others-wiring-004.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 模块接线速查表：SN65HVD230 CAN 收发器](./r01-esp32-others-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 模块接线速查表：SX1278 LoRa 模块（SPI](./r01-esp32-others-wiring-006.md)
