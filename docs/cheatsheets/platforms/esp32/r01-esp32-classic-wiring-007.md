---
title: "ESP32 classic 模块接线速查表：HC-SR04 超声波测距（ESP32-DevKitC V4）"
description: "ESP32 classic 模块接线速查表：HC-SR04 超声波测距；适用 ESP32-DevKitC V4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ESP32 classic 模块接线速查表：HC-SR04 超声波测距（ESP32-DevKitC V4）

> **适用型号/版本**：ESP32 classic（代表型号：ESP32-DevKitC V4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-DevKitC V4（ESP32 classic）
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash（WROOM-32E）/ 8 MB PSRAM 可选（WROVER-E）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：模块接线（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **HC-SR04 超声波测距**：推荐接线 VCC→5V，GND→GND，TRIG→GPIO 输出，ECHO→GPIO 输入（经分压/电平转换）；电气要求：5V 供电；ECHO 输出 5V，3.3V MCU 必须分压或电平转换；施工提示：不可测太近/太远/斜面无回波；测量间隔 ≥60ms；ECHO 高电平时间换算距离。
2. **旋转编码器 EC11** 接线：A→GPIO（上拉），B→GPIO（上拉），C/公共端→GND；按键→GPIO；电平/上拉/供电约束：机械式需 RC 消抖（10k+100nF）或软件消抖；3.3V 上拉；注意：抖动导致计数跳变；中断中不要 delay；编码器带按键需去抖；上电前用万用表核对 VCC-GND 不短路。
3. **SN65HVD230 CAN 收发器** — VCC→3V3，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/CANL→总线（双绞线）；边界条件：3.3V 收发器适合 ESP32 TWAI；总线两端 120Ω，CANH/CANL 差分；易错点：不能与 5V CAN 收发器直接混用逻辑电平（需确认）；终端电阻与线长；共地；首次接线先只接电源与地，确认无发热再接入信号线。
4. **有源/无源蜂鸣器**：推荐接线 VCC/正极→GPIO 经 NPN/MOSFET 驱动，GND→GND；无源需 PWM；电气要求：GPIO 不能直接驱动 >20mA；感性蜂鸣器加续流二极管；3.3V/5V 按型号；施工提示：无源蜂鸣器需要方波频率；有源只需电平；压电片易受潮。
5. **SG90/MG996R 舵机** 接线：电源红线→5V（独立电源），棕线→GND（共地），橙线→GPIO PWM；电平/上拉/供电约束：堵转电流可达 500mA–2A，必须独立 5V 供电，不能从板载 3V3 取电；注意：控制信号 50Hz，脉宽 1–2ms；电源跌落会引起 MCU 复位；加减速/限位保护；上电前用万用表核对 VCC-GND 不短路。
6. **MAX485 RS485 模块** — VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制）；边界条件：3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线；易错点：总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护；首次接线先只接电源与地，确认无发热再接入信号线。
7. **SGP30/TVOC 气体传感器**：推荐接线 VCC→3V3，GND→GND，SDA→GPIO21，SCL→GPIO22；电气要求：3.3V；I2C 上拉 4.7kΩ；地址 0x58；施工提示：需预热/基线校准；I2C 时钟拉伸支持；避免硅氧烷/腐蚀性气体。
8. **MPU6050 六轴 IMU** 接线：VCC→3V3，GND→GND，SDA→GPIO21，SCL→GPIO22；INT→GPIO（可选）；电平/上拉/供电约束：3.3V；I2C 地址 0x68（AD0=0）/0x69（AD0=1）；注意：模块常带 LDO 与电平转换，供电 5V 时 I2C 仍可能 5V 上拉，接 3.3V MCU 前测上拉电压；上电前用万用表核对 VCC-GND 不短路。
9. **HX711 称重模块** — VCC→3.3/5V（按模块），GND→GND，DT→GPIO 输入，SCK→GPIO 输出；边界条件：电桥供电稳定（AVDD 噪声影响精度）；3.3V 供电时逻辑 3.3V；易错点：读数需去噪/去皮/校准；刷新率 10/80Hz 选择；称重传感器四线屏蔽；首次接线先只接电源与地，确认无发热再接入信号线。
10. **GPS NEO-6M/GPS 模块**：推荐接线 VCC→3.3/5V（按模块），GND→GND，TX→RX 引脚，RX→TX 引脚；PPS→GPIO（可选）；电气要求：3.3V TTL UART（模块带 LDO 时 VCC 5V，但 TX/RX 常为 3.3V）；有源天线供电；施工提示：室内无定位；波特率默认 9600/38400；UART 交叉连接；PPS 精度。
11. **HC-SR501 PIR 人体红外** 接线：VCC→5V（部分 3.3V 可用），GND→GND，OUT→GPIO（电平按型号）；电平/上拉/供电约束：输出 3.3V（常见 5V 模块输出 3.3V）；上电需约 30s 稳定；注意：灵敏度/延时电位器调节；避免热源/气流干扰；输出电平先用万用表确认；上电前用万用表核对 VCC-GND 不短路。
12. **SX1278 LoRa 模块（SPI）** — VCC→3V3，GND→GND，NSS→GPIO5，SCK→GPIO18，MOSI→GPIO23，MISO→GPIO19，DIO0→GPIO，RESET→GPIO；边界条件：3.3V 供电与逻辑；发射峰值电流约 100mA 级，需储能电容；易错点：天线必须接好再发射；频段/功率符合法规；SPI 模式/寄存器配置按芯片手册；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| HC-SR04 超声波测距 | VCC→5V，GND→GND，TRIG→GPIO 输出，ECHO→GPIO 输入（经分压/电平转换） | 5V 供电；ECHO 输出 5V，3.3V MCU 必须分压或电平转换 | 不可测太近/太远/斜面无回波；测量间隔 ≥60ms；ECHO 高电平时间换算距离 |
| 旋转编码器 EC11 | A→GPIO（上拉），B→GPIO（上拉），C/公共端→GND；按键→GPIO | 机械式需 RC 消抖（10k+100nF）或软件消抖；3.3V 上拉 | 抖动导致计数跳变；中断中不要 delay；编码器带按键需去抖 |
| SN65HVD230 CAN 收发器 | VCC→3V3，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/CANL→总线（双绞线） | 3.3V 收发器适合 ESP32 TWAI；总线两端 120Ω，CANH/CANL 差分 | 不能与 5V CAN 收发器直接混用逻辑电平（需确认）；终端电阻与线长；共地 |
| 有源/无源蜂鸣器 | VCC/正极→GPIO 经 NPN/MOSFET 驱动，GND→GND；无源需 PWM | GPIO 不能直接驱动 >20mA；感性蜂鸣器加续流二极管；3.3V/5V 按型号 | 无源蜂鸣器需要方波频率；有源只需电平；压电片易受潮 |
| SG90/MG996R 舵机 | 电源红线→5V（独立电源），棕线→GND（共地），橙线→GPIO PWM | 堵转电流可达 500mA–2A，必须独立 5V 供电，不能从板载 3V3 取电 | 控制信号 50Hz，脉宽 1–2ms；电源跌落会引起 MCU 复位；加减速/限位保护 |
| MAX485 RS485 模块 | VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制） | 3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线 | 总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护 |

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
// 备注：HC-SR04 超声波测距
```

## 使用与核验建议

本页聚焦 ESP32 classic 的「HC-SR04 超声波测距」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP32-DevKitC V4 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：不可测太近/太远/斜面无回波；测量间隔 ≥60ms；ECHO 高电平时间换算距离。
- 边界条件：机械式需 RC 消抖（10k+100nF）或软件消抖；3.3V 上拉。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 classic 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「HC-SR04 超声波测距」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「HC-SR04 超声波测距」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-esp32-classic-wiring-004](./r01-esp32-classic-wiring-004.md)

---

**上一篇**：[ESP32 classic 模块接线速查表：HC-SR04 超声波测距（ESP32-WROVER](./r01-esp32-classic-wiring-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 家族跨型号 API 对照速查表：外部中断（ESP32 classic / S2 /](./r01-esp32-cross-api-001.md)
