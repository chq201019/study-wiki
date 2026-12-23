---
title: "ESP32 classic 模块接线速查表：HC-SR04 超声波测距（ESP32-WROVER-E）"
description: "ESP32 classic 模块接线速查表：HC-SR04 超声波测距；适用 ESP32-WROVER-E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROVER-E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT"
  - "ESP32 Series Datasheet v4.2 (2024), Section 2 Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / SPI Flash"
  - "ESP32 classic 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ESP32 classic 模块接线速查表：HC-SR04 超声波测距（ESP32-WROVER-E）

> **适用型号/版本**：ESP32 classic（代表型号：ESP32-WROVER-E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-WROVER-E（ESP32 classic）
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash（WROOM-32E）/ 8 MB PSRAM 可选（WROVER-E）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：模块接线（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **HC-SR04 超声波测距**：推荐接线 VCC→5V，GND→GND，TRIG→GPIO 输出，ECHO→GPIO 输入（经分压/电平转换）；电气要求：5V 供电；ECHO 输出 5V，3.3V MCU 必须分压或电平转换；施工提示：不可测太近/太远/斜面无回波；测量间隔 ≥60ms；ECHO 高电平时间换算距离。
2. **ADS1115 16-bit ADC** 接线：VCC→3V3，GND→GND，SDA→GPIO21，SCL→GPIO22；A0–A3 输入；电平/上拉/供电约束：输入电压 0–VDD（不可超 3.3V）；I2C 地址 0x48–0x4B；PGA 增益配置；注意：高阻信号加缓冲；单端/差分接法；参考电压与量程换算；上电前用万用表核对 VCC-GND 不短路。
3. **WS2812B RGB 灯带** — VDD→5V，GND→GND（与主控共地），DIN→GPIO（经 330Ω/电平转换）；边界条件：5V 供电，数据高电平需 ≥3.5V，3.3V GPIO 可能不稳定，用 74HCT245/电平转换或短距离；易错点：大电流灯带独立供电并共地；每颗灯 60mA 满载；电源端 470uF+100nF；RMT/SPI 驱动；首次接线先只接电源与地，确认无发热再接入信号线。
4. **L298N / TB6612 电机驱动**：推荐接线逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM/ENA→GPIO，电机电源独立供电；电气要求：电机电源与逻辑电源共地；TB6612 逻辑 3.3V 兼容更好；L298N 压降约 2V；施工提示：电机启停/换向产生反电动势与噪声；加 100nF 去耦与续流二极管；电源容量留余量。
5. **SN65HVD230 CAN 收发器** 接线：VCC→3V3，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/CANL→总线（双绞线）；电平/上拉/供电约束：3.3V 收发器适合 ESP32 TWAI；总线两端 120Ω，CANH/CANL 差分；注意：不能与 5V CAN 收发器直接混用逻辑电平（需确认）；终端电阻与线长；共地；上电前用万用表核对 VCC-GND 不短路。
6. **INA219 电流/电压监测** — VCC→3V3，GND→GND，SDA→GPIO21，SCL→GPIO22；IN+ / IN- 串入负载回路；边界条件：高边采样共模电压范围按芯片；3.3V 逻辑；地址 0x40（A0/A1 可改）；易错点：分流电阻功率/压降核算；被测电压不可超芯片绝对最大额定值；共地/隔离；首次接线先只接电源与地，确认无发热再接入信号线。
7. **旋转编码器 EC11**：推荐接线 A→GPIO（上拉），B→GPIO（上拉），C/公共端→GND；按键→GPIO；电气要求：机械式需 RC 消抖（10k+100nF）或软件消抖；3.3V 上拉；施工提示：抖动导致计数跳变；中断中不要 delay；编码器带按键需去抖。
8. **GPS NEO-6M/GPS 模块** 接线：VCC→3.3/5V（按模块），GND→GND，TX→RX 引脚，RX→TX 引脚；PPS→GPIO（可选）；电平/上拉/供电约束：3.3V TTL UART（模块带 LDO 时 VCC 5V，但 TX/RX 常为 3.3V）；有源天线供电；注意：室内无定位；波特率默认 9600/38400；UART 交叉连接；PPS 精度；上电前用万用表核对 VCC-GND 不短路。
9. **microSD 卡模块（SPI）** — VCC→3V3，GND→GND，CS→GPIO5，MOSI→GPIO23，MISO→GPIO19，SCK→GPIO18；边界条件：3.3V 供电与逻辑；部分模块带 5V 容忍 LDO；SD 卡峰值电流大需 10uF 去耦；易错点：热插拔会损坏卡；文件系统用 FATFS/LittleFS；SPI 模式降低速率测试；首次接线先只接电源与地，确认无发热再接入信号线。
10. **BME280/BMP280 温湿度气压**：推荐接线 VCC→3V3，GND→GND，SDA→GPIO21，SCL→GPIO22；电气要求：3.3V；I2C 上拉 4.7kΩ；BMP280 地址 0x76/0x77，BME280 同；施工提示：5V 模块多数板载 LDO，但逻辑电平仍可能 5V，需确认 SDA/SCL 电平。
11. **IR 接收头 TSOP38238** 接线：VCC→3V3，GND→GND，OUT→GPIO 输入（带 10k 上拉）；电平/上拉/供电约束：3.3V；输出 38kHz 解调后的低电平脉冲；注意 5V 模块电平；注意：环境光/电源纹波干扰；RMT/中断解码 NEC 协议；不要长线未屏蔽；上电前用万用表核对 VCC-GND 不短路。
12. **HX711 称重模块** — VCC→3.3/5V（按模块），GND→GND，DT→GPIO 输入，SCK→GPIO 输出；边界条件：电桥供电稳定（AVDD 噪声影响精度）；3.3V 供电时逻辑 3.3V；易错点：读数需去噪/去皮/校准；刷新率 10/80Hz 选择；称重传感器四线屏蔽；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| HC-SR04 超声波测距 | VCC→5V，GND→GND，TRIG→GPIO 输出，ECHO→GPIO 输入（经分压/电平转换） | 5V 供电；ECHO 输出 5V，3.3V MCU 必须分压或电平转换 | 不可测太近/太远/斜面无回波；测量间隔 ≥60ms；ECHO 高电平时间换算距离 |
| ADS1115 16-bit ADC | VCC→3V3，GND→GND，SDA→GPIO21，SCL→GPIO22；A0–A3 输入 | 输入电压 0–VDD（不可超 3.3V）；I2C 地址 0x48–0x4B；PGA 增益配置 | 高阻信号加缓冲；单端/差分接法；参考电压与量程换算 |
| WS2812B RGB 灯带 | VDD→5V，GND→GND（与主控共地），DIN→GPIO（经 330Ω/电平转换） | 5V 供电，数据高电平需 ≥3.5V，3.3V GPIO 可能不稳定，用 74HCT245/电平转换或短距离 | 大电流灯带独立供电并共地；每颗灯 60mA 满载；电源端 470uF+100nF；RMT/SPI 驱动 |
| L298N / TB6612 电机驱动 | 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM/ENA→GPIO，电机电源独立供电 | 电机电源与逻辑电源共地；TB6612 逻辑 3.3V 兼容更好；L298N 压降约 2V | 电机启停/换向产生反电动势与噪声；加 100nF 去耦与续流二极管；电源容量留余量 |
| SN65HVD230 CAN 收发器 | VCC→3V3，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/CANL→总线（双绞线） | 3.3V 收发器适合 ESP32 TWAI；总线两端 120Ω，CANH/CANL 差分 | 不能与 5V CAN 收发器直接混用逻辑电平（需确认）；终端电阻与线长；共地 |
| INA219 电流/电压监测 | VCC→3V3，GND→GND，SDA→GPIO21，SCL→GPIO22；IN+ / IN- 串入负载回路 | 高边采样共模电压范围按芯片；3.3V 逻辑；地址 0x40（A0/A1 可改） | 分流电阻功率/压降核算；被测电压不可超芯片绝对最大额定值；共地/隔离 |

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

在 ESP32-WROVER-E 上落实「HC-SR04 超声波测距」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：不可测太近/太远/斜面无回波；测量间隔 ≥60ms；ECHO 高电平时间换算距离。
- 边界条件：输入电压 0–VDD（不可超 3.3V）；I2C 地址 0x48–0x4B；PGA 增益配置。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 classic 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「HC-SR04 超声波测距」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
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
- [相关速查表：模块接线 / r01-esp32-classic-wiring-002](./r01-esp32-classic-wiring-002.md)

---

**上一篇**：[ESP32 classic 模块接线速查表：旋转编码器 EC11（ESP32-WROOM-32E](./r01-esp32-classic-wiring-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic 模块接线速查表：HC-SR04 超声波测距（ESP32-DevKit](./r01-esp32-classic-wiring-007.md)
