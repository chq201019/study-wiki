---
title: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：SN65HVD230 CAN 收发器（ESP32-H2）"
description: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：SN65HVD230 CAN 收发器；适用 ESP32-H2 与 ESP-IDF v5.5.x（按型号支持矩阵）。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-H2 / ESP-IDF v5.5.x（按型号支持矩阵）"
sources:
  - "Espressif ESP32-C2 Technical Reference Manual v1.x"
  - "Espressif ESP32-C5 Technical Reference Manual v0.5+ / Datasheet"
  - "Espressif ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（2026-12 核验）"
  - "ESP32-C2/C5/C61/H2/P4 硬件设计指南与模块数据手册（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 模块接线速查表：SN65HVD230 CAN 收发器（ESP32-H2）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表型号：ESP32-H2）｜ **SDK/工具链**：ESP-IDF v5.5.x（按型号支持矩阵） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-H2（ESP32-C2/C5/C61/H2/P4）
- 芯片/内核：RISC-V 单核/多核（C2/C5/C61/H2/P4 按型号）
- 存储/SDK 版本：Flash/PSRAM 容量按具体模组型号；P4 支持大容量 PSRAM 与 MIPI-DSI/CSI；ESP-IDF v5.5.x（按型号支持矩阵）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual v1.x
- 表型/平台组：模块接线（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SN65HVD230 CAN 收发器**：推荐接线 VCC→3V3，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/CANL→总线（双绞线）；电气要求：3.3V 收发器适合 ESP32 TWAI；总线两端 120Ω，CANH/CANL 差分；施工提示：不能与 5V CAN 收发器直接混用逻辑电平（需确认）；终端电阻与线长；共地。
2. **SX1278 LoRa 模块（SPI）** 接线：VCC→3V3，GND→GND，NSS→GPIO10，SCK→GPIO2，MOSI→GPIO6，MISO→GPIO7，DIO0→GPIO，RESET→GPIO；电平/上拉/供电约束：3.3V 供电与逻辑；发射峰值电流约 100mA 级，需储能电容；注意：天线必须接好再发射；频段/功率符合法规；SPI 模式/寄存器配置按芯片手册；上电前用万用表核对 VCC-GND 不短路。
3. **DS18B20 温度传感器** — VCC→3V3，GND→GND，DQ→GPIO；4.7kΩ 上拉 DQ 到 3V3；边界条件：3.3V 或 5V 供电按型号；1-Wire 开漏需上拉 4.7kΩ；易错点：长线需减小上拉并加屏蔽；寄生供电模式需强上拉；地址唯一需先扫描；首次接线先只接电源与地，确认无发热再接入信号线。
4. **继电器模块（1/2/4 路）**：推荐接线 VCC→5V（按模块），GND→GND，IN→GPIO（注意高/低触发）；电气要求：继电器线圈电流大，需三极管/光耦驱动；模块常带光耦但多数为低电平触发；施工提示：220V 强电危险，做好隔离/安规；感性负载并联续流/RC 吸收；不要用 GPIO 直接驱动线圈。
5. **HC-SR501 PIR 人体红外** 接线：VCC→5V（部分 3.3V 可用），GND→GND，OUT→GPIO（电平按型号）；电平/上拉/供电约束：输出 3.3V（常见 5V 模块输出 3.3V）；上电需约 30s 稳定；注意：灵敏度/延时电位器调节；避免热源/气流干扰；输出电平先用万用表确认；上电前用万用表核对 VCC-GND 不短路。
6. **MPU6050 六轴 IMU** — VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；INT→GPIO（可选）；边界条件：3.3V；I2C 地址 0x68（AD0=0）/0x69（AD0=1）；易错点：模块常带 LDO 与电平转换，供电 5V 时 I2C 仍可能 5V 上拉，接 3.3V MCU 前测上拉电压；首次接线先只接电源与地，确认无发热再接入信号线。
7. **WS2812B RGB 灯带**：推荐接线 VDD→5V，GND→GND（与主控共地），DIN→GPIO（经 330Ω/电平转换）；电气要求：5V 供电，数据高电平需 ≥3.5V，3.3V GPIO 可能不稳定，用 74HCT245/电平转换或短距离；施工提示：大电流灯带独立供电并共地；每颗灯 60mA 满载；电源端 470uF+100nF；RMT/SPI 驱动。
8. **旋转编码器 EC11** 接线：A→GPIO（上拉），B→GPIO（上拉），C/公共端→GND；按键→GPIO；电平/上拉/供电约束：机械式需 RC 消抖（10k+100nF）或软件消抖；3.3V 上拉；注意：抖动导致计数跳变；中断中不要 delay；编码器带按键需去抖；上电前用万用表核对 VCC-GND 不短路。
9. **IR 接收头 TSOP38238** — VCC→3V3，GND→GND，OUT→GPIO 输入（带 10k 上拉）；边界条件：3.3V；输出 38kHz 解调后的低电平脉冲；注意 5V 模块电平；易错点：环境光/电源纹波干扰；RMT/中断解码 NEC 协议；不要长线未屏蔽；首次接线先只接电源与地，确认无发热再接入信号线。
10. **HX711 称重模块**：推荐接线 VCC→3.3/5V（按模块），GND→GND，DT→GPIO 输入，SCK→GPIO 输出；电气要求：电桥供电稳定（AVDD 噪声影响精度）；3.3V 供电时逻辑 3.3V；施工提示：读数需去噪/去皮/校准；刷新率 10/80Hz 选择；称重传感器四线屏蔽。
11. **BME280/BMP280 温湿度气压** 接线：VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；电平/上拉/供电约束：3.3V；I2C 上拉 4.7kΩ；BMP280 地址 0x76/0x77，BME280 同；注意：5V 模块多数板载 LDO，但逻辑电平仍可能 5V，需确认 SDA/SCL 电平；上电前用万用表核对 VCC-GND 不短路。
12. **GPS NEO-6M/GPS 模块** — VCC→3.3/5V（按模块），GND→GND，TX→RX 引脚，RX→TX 引脚；PPS→GPIO（可选）；边界条件：3.3V TTL UART（模块带 LDO 时 VCC 5V，但 TX/RX 常为 3.3V）；有源天线供电；易错点：室内无定位；波特率默认 9600/38400；UART 交叉连接；PPS 精度；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| SN65HVD230 CAN 收发器 | VCC→3V3，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/CANL→总线（双绞线） | 3.3V 收发器适合 ESP32 TWAI；总线两端 120Ω，CANH/CANL 差分 | 不能与 5V CAN 收发器直接混用逻辑电平（需确认）；终端电阻与线长；共地 |
| SX1278 LoRa 模块（SPI） | VCC→3V3，GND→GND，NSS→GPIO10，SCK→GPIO2，MOSI→GPIO6，MISO→GPIO7，DIO0→GPIO，RESET→GPIO | 3.3V 供电与逻辑；发射峰值电流约 100mA 级，需储能电容 | 天线必须接好再发射；频段/功率符合法规；SPI 模式/寄存器配置按芯片手册 |
| DS18B20 温度传感器 | VCC→3V3，GND→GND，DQ→GPIO；4.7kΩ 上拉 DQ 到 3V3 | 3.3V 或 5V 供电按型号；1-Wire 开漏需上拉 4.7kΩ | 长线需减小上拉并加屏蔽；寄生供电模式需强上拉；地址唯一需先扫描 |
| 继电器模块（1/2/4 路） | VCC→5V（按模块），GND→GND，IN→GPIO（注意高/低触发） | 继电器线圈电流大，需三极管/光耦驱动；模块常带光耦但多数为低电平触发 | 220V 强电危险，做好隔离/安规；感性负载并联续流/RC 吸收；不要用 GPIO 直接驱动线圈 |
| HC-SR501 PIR 人体红外 | VCC→5V（部分 3.3V 可用），GND→GND，OUT→GPIO（电平按型号） | 输出 3.3V（常见 5V 模块输出 3.3V）；上电需约 30s 稳定 | 灵敏度/延时电位器调节；避免热源/气流干扰；输出电平先用万用表确认 |
| MPU6050 六轴 IMU | VCC→3V3，GND→GND，SDA→GPIO4，SCL→GPIO5；INT→GPIO（可选） | 3.3V；I2C 地址 0x68（AD0=0）/0x69（AD0=1） | 模块常带 LDO 与电平转换，供电 5V 时 I2C 仍可能 5V 上拉，接 3.3V MCU 前测上拉电压 |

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
// 备注：SN65HVD230 CAN 收发器
```

## 使用与核验建议

本页聚焦 ESP32-C2/C5/C61/H2/P4 的「SN65HVD230 CAN 收发器」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP32-H2 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：不能与 5V CAN 收发器直接混用逻辑电平（需确认）；终端电阻与线长；共地。
- 边界条件：3.3V 供电与逻辑；发射峰值电流约 100mA 级，需储能电容。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C2/C5/C61/H2/P4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「SN65HVD230 CAN 收发器」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SN65HVD230 CAN 收发器」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-esp32-others-wiring-002](./r01-esp32-others-wiring-002.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 模块接线速查表：MAX485 RS485 模块（ES](./r01-esp32-others-wiring-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 模块接线速查表：MAX485 RS485 模块（ES](./r01-esp32-others-wiring-005.md)
