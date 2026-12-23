---
title: "ESP32-S3 模块接线速查表：MAX485 RS485 模块（ESP32-S3-DevKitC-1）"
description: "ESP32-S3 模块接线速查表：MAX485 RS485 模块；适用 ESP32-S3-DevKitC-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-DevKitC-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT"
  - "ESP32-S3 Series Datasheet v1.7 (2025), Section 2 Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / Octal SPI / USB OTG"
  - "ESP32-S3 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ESP32-S3 模块接线速查表：MAX485 RS485 模块（ESP32-S3-DevKitC-1）

> **适用型号/版本**：ESP32-S3（代表型号：ESP32-S3-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitC-1（ESP32-S3）
- 芯片/内核：Xtensa LX7 双核 240 MHz，向量指令 PIE
- 存储/SDK 版本：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- 表型/平台组：模块接线（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **MAX485 RS485 模块**：推荐接线 VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制）；电气要求：3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线；施工提示：总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护。
2. **INA219 电流/电压监测** 接线：VCC→3V3，GND→GND，SDA→GPIO8，SCL→GPIO9；IN+ / IN- 串入负载回路；电平/上拉/供电约束：高边采样共模电压范围按芯片；3.3V 逻辑；地址 0x40（A0/A1 可改）；注意：分流电阻功率/压降核算；被测电压不可超芯片绝对最大额定值；共地/隔离；上电前用万用表核对 VCC-GND 不短路。
3. **DS18B20 温度传感器** — VCC→3V3，GND→GND，DQ→GPIO；4.7kΩ 上拉 DQ 到 3V3；边界条件：3.3V 或 5V 供电按型号；1-Wire 开漏需上拉 4.7kΩ；易错点：长线需减小上拉并加屏蔽；寄生供电模式需强上拉；地址唯一需先扫描；首次接线先只接电源与地，确认无发热再接入信号线。
4. **继电器模块（1/2/4 路）**：推荐接线 VCC→5V（按模块），GND→GND，IN→GPIO（注意高/低触发）；电气要求：继电器线圈电流大，需三极管/光耦驱动；模块常带光耦但多数为低电平触发；施工提示：220V 强电危险，做好隔离/安规；感性负载并联续流/RC 吸收；不要用 GPIO 直接驱动线圈。
5. **旋转编码器 EC11** 接线：A→GPIO（上拉），B→GPIO（上拉），C/公共端→GND；按键→GPIO；电平/上拉/供电约束：机械式需 RC 消抖（10k+100nF）或软件消抖；3.3V 上拉；注意：抖动导致计数跳变；中断中不要 delay；编码器带按键需去抖；上电前用万用表核对 VCC-GND 不短路。
6. **I2C OLED SSD1306 0.96寸** — VCC→3V3，GND→GND，SDA→GPIO8，SCL→GPIO9；边界条件：3.3V 供电；I2C 上拉 4.7kΩ；默认地址 0x3C（部分 0x3D）；易错点：长排线易花屏；初始化需发送电荷泵命令；用 `i2c` 扫描确认地址；首次接线先只接电源与地，确认无发热再接入信号线。
7. **SX1278 LoRa 模块（SPI）**：推荐接线 VCC→3V3，GND→GND，NSS→GPIO10，SCK→GPIO12，MOSI→GPIO11，MISO→GPIO13，DIO0→GPIO，RESET→GPIO；电气要求：3.3V 供电与逻辑；发射峰值电流约 100mA 级，需储能电容；施工提示：天线必须接好再发射；频段/功率符合法规；SPI 模式/寄存器配置按芯片手册。
8. **IR 接收头 TSOP38238** 接线：VCC→3V3，GND→GND，OUT→GPIO 输入（带 10k 上拉）；电平/上拉/供电约束：3.3V；输出 38kHz 解调后的低电平脉冲；注意 5V 模块电平；注意：环境光/电源纹波干扰；RMT/中断解码 NEC 协议；不要长线未屏蔽；上电前用万用表核对 VCC-GND 不短路。
9. **GPS NEO-6M/GPS 模块** — VCC→3.3/5V（按模块），GND→GND，TX→RX 引脚，RX→TX 引脚；PPS→GPIO（可选）；边界条件：3.3V TTL UART（模块带 LDO 时 VCC 5V，但 TX/RX 常为 3.3V）；有源天线供电；易错点：室内无定位；波特率默认 9600/38400；UART 交叉连接；PPS 精度；首次接线先只接电源与地，确认无发热再接入信号线。
10. **ILI9341 2.4/2.8寸 SPI TFT**：推荐接线 VCC→3V3，GND→GND，SCK→GPIO12，MOSI→GPIO11，CS→GPIO10，DC→GPIO，RST→GPIO，LED→3V3/限流；电气要求：3.3V 逻辑；部分模块需要 5V 背光供电，注意共地；施工提示：刷新率受 SPI 时钟限制；DMA/双缓冲可提高帧率；触摸芯片需另接 SPI/I2C。
11. **有源/无源蜂鸣器** 接线：VCC/正极→GPIO 经 NPN/MOSFET 驱动，GND→GND；无源需 PWM；电平/上拉/供电约束：GPIO 不能直接驱动 >20mA；感性蜂鸣器加续流二极管；3.3V/5V 按型号；注意：无源蜂鸣器需要方波频率；有源只需电平；压电片易受潮；上电前用万用表核对 VCC-GND 不短路。
12. **MPU6050 六轴 IMU** — VCC→3V3，GND→GND，SDA→GPIO8，SCL→GPIO9；INT→GPIO（可选）；边界条件：3.3V；I2C 地址 0x68（AD0=0）/0x69（AD0=1）；易错点：模块常带 LDO 与电平转换，供电 5V 时 I2C 仍可能 5V 上拉，接 3.3V MCU 前测上拉电压；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| MAX485 RS485 模块 | VCC→5V（或 3.3V 按芯片），GND→GND，DI→TXD，RO→RXD，DE/RE→GPIO（或并联控制） | 3.3V MCU 接 5V MAX485 需电平转换或选 MAX3485（3.3V）；差分 A/B 双绞线 | 总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护 |
| INA219 电流/电压监测 | VCC→3V3，GND→GND，SDA→GPIO8，SCL→GPIO9；IN+ / IN- 串入负载回路 | 高边采样共模电压范围按芯片；3.3V 逻辑；地址 0x40（A0/A1 可改） | 分流电阻功率/压降核算；被测电压不可超芯片绝对最大额定值；共地/隔离 |
| DS18B20 温度传感器 | VCC→3V3，GND→GND，DQ→GPIO；4.7kΩ 上拉 DQ 到 3V3 | 3.3V 或 5V 供电按型号；1-Wire 开漏需上拉 4.7kΩ | 长线需减小上拉并加屏蔽；寄生供电模式需强上拉；地址唯一需先扫描 |
| 继电器模块（1/2/4 路） | VCC→5V（按模块），GND→GND，IN→GPIO（注意高/低触发） | 继电器线圈电流大，需三极管/光耦驱动；模块常带光耦但多数为低电平触发 | 220V 强电危险，做好隔离/安规；感性负载并联续流/RC 吸收；不要用 GPIO 直接驱动线圈 |
| 旋转编码器 EC11 | A→GPIO（上拉），B→GPIO（上拉），C/公共端→GND；按键→GPIO | 机械式需 RC 消抖（10k+100nF）或软件消抖；3.3V 上拉 | 抖动导致计数跳变；中断中不要 delay；编码器带按键需去抖 |
| I2C OLED SSD1306 0.96寸 | VCC→3V3，GND→GND，SDA→GPIO8，SCL→GPIO9 | 3.3V 供电；I2C 上拉 4.7kΩ；默认地址 0x3C（部分 0x3D） | 长排线易花屏；初始化需发送电荷泵命令；用 'i2c' 扫描确认地址 |

## 命令 / 代码片段

```c
// ESP32-S3 GPIO / 外设初始化片段（ESP-IDF v5.5，）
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

在 ESP32-S3-DevKitC-1 上落实「MAX485 RS485 模块」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：总线两端 120Ω 终端；空闲偏置电阻；DE/RE 切换时序；长线浪涌防护。
- 边界条件：高边采样共模电压范围按芯片；3.3V 逻辑；地址 0x40（A0/A1 可改）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-S3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 ESP32-C6 时：先核对目标平台 Pin Definitions/设备树中与「MAX485 RS485 模块」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「MAX485 RS485 模块」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT
- ESP32-S3 Series Datasheet v1.7 (2025), Section 2 Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, GPIO & RTC GPIO / Octal SPI / USB OTG
- ESP32-S3 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-esp32-s3-wiring-004](./r01-esp32-s3-wiring-004.md)

---

**上一篇**：[ESP32-S3 模块接线速查表：I2C OLED SSD1306 0.96寸（ESP32-S3](./r01-esp32-s3-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S3 模块接线速查表：GPS NEO-6M/GPS 模块（ESP32-S3-DevK](./r01-esp32-s3-wiring-003.md)
