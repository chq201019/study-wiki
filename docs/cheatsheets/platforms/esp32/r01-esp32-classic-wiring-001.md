---
title: "ESP32 classic 模块接线速查表：ILI9341 2.4/2.8寸 SPI TFT（ESP32-WROOM-32E）"
description: "ESP32 classic 模块接线速查表：ILI9341 2.4/2.8寸 SPI TFT；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ESP32 classic 模块接线速查表：ILI9341 2.4/2.8寸 SPI TFT（ESP32-WROOM-32E）

> **适用型号/版本**：ESP32 classic（代表型号：ESP32-WROOM-32E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-WROOM-32E（ESP32 classic）
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储/SDK 版本：4 MB SPI Flash（WROOM-32E）/ 8 MB PSRAM 可选（WROVER-E）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32 Technical Reference Manual v4.6, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：模块接线（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ILI9341 2.4/2.8寸 SPI TFT**：推荐接线 VCC→3V3，GND→GND，SCK→GPIO18，MOSI→GPIO23，CS→GPIO5，DC→GPIO，RST→GPIO，LED→3V3/限流；电气要求：3.3V 逻辑；部分模块需要 5V 背光供电，注意共地；施工提示：刷新率受 SPI 时钟限制；DMA/双缓冲可提高帧率；触摸芯片需另接 SPI/I2C。
2. **ST7789 1.3/1.54寸 SPI TFT** 接线：VCC→3V3，GND→GND，SCL→GPIO18，SDA→GPIO23，CS→GPIO5，DC→GPIO，RST→GPIO，BL→3V3（或 PWM）；电平/上拉/供电约束：3.3V 逻辑；背光电流大，建议 MOSFET/PWM 控制；注意：不同模块引脚命名不同（SDA/SCL 实为 MOSI/SCK）；初始化序列需匹配分辨率；上电前用万用表核对 VCC-GND 不短路。
3. **ADS1115 16-bit ADC** — VCC→3V3，GND→GND，SDA→GPIO21，SCL→GPIO22；A0–A3 输入；边界条件：输入电压 0–VDD（不可超 3.3V）；I2C 地址 0x48–0x4B；PGA 增益配置；易错点：高阻信号加缓冲；单端/差分接法；参考电压与量程换算；首次接线先只接电源与地，确认无发热再接入信号线。
4. **HC-SR04 超声波测距**：推荐接线 VCC→5V，GND→GND，TRIG→GPIO 输出，ECHO→GPIO 输入（经分压/电平转换）；电气要求：5V 供电；ECHO 输出 5V，3.3V MCU 必须分压或电平转换；施工提示：不可测太近/太远/斜面无回波；测量间隔 ≥60ms；ECHO 高电平时间换算距离。
5. **INA219 电流/电压监测** 接线：VCC→3V3，GND→GND，SDA→GPIO21，SCL→GPIO22；IN+ / IN- 串入负载回路；电平/上拉/供电约束：高边采样共模电压范围按芯片；3.3V 逻辑；地址 0x40（A0/A1 可改）；注意：分流电阻功率/压降核算；被测电压不可超芯片绝对最大额定值；共地/隔离；上电前用万用表核对 VCC-GND 不短路。
6. **有源/无源蜂鸣器** — VCC/正极→GPIO 经 NPN/MOSFET 驱动，GND→GND；无源需 PWM；边界条件：GPIO 不能直接驱动 >20mA；感性蜂鸣器加续流二极管；3.3V/5V 按型号；易错点：无源蜂鸣器需要方波频率；有源只需电平；压电片易受潮；首次接线先只接电源与地，确认无发热再接入信号线。
7. **HX711 称重模块**：推荐接线 VCC→3.3/5V（按模块），GND→GND，DT→GPIO 输入，SCK→GPIO 输出；电气要求：电桥供电稳定（AVDD 噪声影响精度）；3.3V 供电时逻辑 3.3V；施工提示：读数需去噪/去皮/校准；刷新率 10/80Hz 选择；称重传感器四线屏蔽。
8. **IR 接收头 TSOP38238** 接线：VCC→3V3，GND→GND，OUT→GPIO 输入（带 10k 上拉）；电平/上拉/供电约束：3.3V；输出 38kHz 解调后的低电平脉冲；注意 5V 模块电平；注意：环境光/电源纹波干扰；RMT/中断解码 NEC 协议；不要长线未屏蔽；上电前用万用表核对 VCC-GND 不短路。
9. **SGP30/TVOC 气体传感器** — VCC→3V3，GND→GND，SDA→GPIO21，SCL→GPIO22；边界条件：3.3V；I2C 上拉 4.7kΩ；地址 0x58；易错点：需预热/基线校准；I2C 时钟拉伸支持；避免硅氧烷/腐蚀性气体；首次接线先只接电源与地，确认无发热再接入信号线。
10. **MAX485 RS485 模块**：推荐接线 VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制）；电气要求：3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线；施工提示：总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护。
11. **I2C OLED SSD1306 0.96寸** 接线：VCC→3V3，GND→GND，SDA→GPIO21，SCL→GPIO22；电平/上拉/供电约束：3.3V 供电；I2C 上拉 4.7kΩ；默认地址 0x3C（部分 0x3D）；注意：长排线易花屏；初始化需发送电荷泵命令；用 `i2c` 扫描确认地址；上电前用万用表核对 VCC-GND 不短路。
12. **MPU6050 六轴 IMU** — VCC→3V3，GND→GND，SDA→GPIO21，SCL→GPIO22；INT→GPIO（可选）；边界条件：3.3V；I2C 地址 0x68（AD0=0）/0x69（AD0=1）；易错点：模块常带 LDO 与电平转换，供电 5V 时 I2C 仍可能 5V 上拉，接 3.3V MCU 前测上拉电压；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| ILI9341 2.4/2.8寸 SPI TFT | VCC→3V3，GND→GND，SCK→GPIO18，MOSI→GPIO23，CS→GPIO5，DC→GPIO，RST→GPIO，LED→3V3/限流 | 3.3V 逻辑；部分模块需要 5V 背光供电，注意共地 | 刷新率受 SPI 时钟限制；DMA/双缓冲可提高帧率；触摸芯片需另接 SPI/I2C |
| ST7789 1.3/1.54寸 SPI TFT | VCC→3V3，GND→GND，SCL→GPIO18，SDA→GPIO23，CS→GPIO5，DC→GPIO，RST→GPIO，BL→3V3（或 PWM） | 3.3V 逻辑；背光电流大，建议 MOSFET/PWM 控制 | 不同模块引脚命名不同（SDA/SCL 实为 MOSI/SCK）；初始化序列需匹配分辨率 |
| ADS1115 16-bit ADC | VCC→3V3，GND→GND，SDA→GPIO21，SCL→GPIO22；A0–A3 输入 | 输入电压 0–VDD（不可超 3.3V）；I2C 地址 0x48–0x4B；PGA 增益配置 | 高阻信号加缓冲；单端/差分接法；参考电压与量程换算 |
| HC-SR04 超声波测距 | VCC→5V，GND→GND，TRIG→GPIO 输出，ECHO→GPIO 输入（经分压/电平转换） | 5V 供电；ECHO 输出 5V，3.3V MCU 必须分压或电平转换 | 不可测太近/太远/斜面无回波；测量间隔 ≥60ms；ECHO 高电平时间换算距离 |
| INA219 电流/电压监测 | VCC→3V3，GND→GND，SDA→GPIO21，SCL→GPIO22；IN+ / IN- 串入负载回路 | 高边采样共模电压范围按芯片；3.3V 逻辑；地址 0x40（A0/A1 可改） | 分流电阻功率/压降核算；被测电压不可超芯片绝对最大额定值；共地/隔离 |
| 有源/无源蜂鸣器 | VCC/正极→GPIO 经 NPN/MOSFET 驱动，GND→GND；无源需 PWM | GPIO 不能直接驱动 >20mA；感性蜂鸣器加续流二极管；3.3V/5V 按型号 | 无源蜂鸣器需要方波频率；有源只需电平；压电片易受潮 |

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
// 备注：ILI9341 2.4/2.8寸 SPI TFT
```

## 使用与核验建议

排查 ESP32 classic 的「ILI9341 2.4/2.8寸 SPI TFT」问题时，先对照本表确认 ESP32-WROOM-32E 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：刷新率受 SPI 时钟限制；DMA/双缓冲可提高帧率；触摸芯片需另接 SPI/I2C。
- 边界条件：3.3V 逻辑；背光电流大，建议 MOSFET/PWM 控制。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 classic 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「ILI9341 2.4/2.8寸 SPI TFT」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ILI9341 2.4/2.8寸 SPI TFT」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[ESP32 classic 工具链命令速查表：增量/清理构建（ESP32-WROOM-32E](./r01-esp32-classic-toolchain-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic 模块接线速查表：HX711 称重模块（ESP32-WROVER-E](./r01-esp32-classic-wiring-002.md)
