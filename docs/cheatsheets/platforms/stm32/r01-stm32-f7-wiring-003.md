---
title: "STM32F7 模块接线速查表：ESP8266/ESP-01 Wi-Fi（AT）（STM32F722RET6）"
description: "STM32F7 模块接线速查表：ESP8266/ESP-01 Wi-Fi（AT）；适用 STM32F722RET6 与 STM32CubeF7 v1.17.2 / HAL v1.17.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / STM32F722RET6 / STM32CubeF7 v1.17.2 / HAL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual Rev 5"
  - "ST DS10913 STM32F765xx/767xx/769xx Datasheet Rev 6, Pin Definitions"
  - "ST STM32CubeF7 v1.17.2 HAL/LL Drivers Documentation"
  - "STM32F7 硬件设计指南与模块数据手册（2026-12 核验）"
---

# STM32F7 模块接线速查表：ESP8266/ESP-01 Wi-Fi（AT）（STM32F722RET6）

> **适用型号/版本**：STM32F7（代表型号：STM32F722RET6）｜ **SDK/工具链**：STM32CubeF7 v1.17.2 / HAL v1.17.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F722RET6（STM32F7）
- 芯片/内核：Cortex-M7 216 MHz（含 ART 加速器与 I/D Cache）
- 存储/SDK 版本：512 KB–2 MB Flash，256–512 KB SRAM；STM32CubeF7 v1.17.2 / HAL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual Rev 5
- 表型/平台组：模块接线（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ESP8266/ESP-01 Wi-Fi（AT）**：推荐接线 VCC→3.3V（≥300mA），GND→GND，TX→RX，RX→TX，EN→3.3V；电气要求：3.3V 供电且电流大，不能接 5V；AT 串口 3.3V TTL；施工提示：启动电流大需 470uF；AT 固件波特率 115200；透传/协议限制。
2. **MAX485 RS485** 接线：VCC→5V/3.3V（按型号），GND→GND，DI→TX，RO→RX，DE/RE→GPIO；电平/上拉/供电约束：MAX485 5V 逻辑，STM32 3.3V 需电平转换或 MAX3485；差分 A/B 双绞线；注意：DE/RE 切换时序；120Ω 终端；总线偏置/共地；上电前用万用表核对 VCC-GND 不短路。
3. **DS18B20** — VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；边界条件：3.3V；1-Wire 4.7kΩ 上拉；易错点：单总线时序对微秒敏感；长线降速/屏蔽；多传感器地址扫描；首次接线先只接电源与地，确认无发热再接入信号线。
4. **GPS NEO-6M**：推荐接线 VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO（可选）；电气要求：3.3V TTL UART；有源天线；施工提示：UART 中断/DMA 接收 NMEA；波特率匹配；室内无定位。
5. **ILI9341 SPI TFT** 接线：VCC→3V3，GND→GND，SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），CS→PA4（SPI1_NSS），DC/RST→GPIO；电平/上拉/供电约束：3.3V；部分模块 5V 兼容但逻辑可能 5V；注意：FSMC 并口可提速（大容量 STM32）；SPI 模式注意片选时序；上电前用万用表核对 VCC-GND 不短路。
6. **SX1278 LoRa** — VCC→3V3，GND→GND，NSS→PA4（SPI1_NSS），SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），MISO→PA6（SPI1_MISO），DIO0/RESET→GPIO；边界条件：3.3V；发射电流大，加储能电容；易错点：SPI 寄存器配置；天线匹配；频段法规；首次接线先只接电源与地，确认无发热再接入信号线。
7. **L298N / TB6612 电机驱动**：推荐接线逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM→定时器 GPIO，电机电源独立；电气要求：共地；TB6612 可用 3.3V 逻辑；电机大电流与噪声；施工提示：PWM 频率建议 1–20kHz；加减速斜坡；反电动势保护。
8. **WS2812B 灯带** 接线：VDD→5V，GND→GND，DIN→GPIO/定时器 PWM+DMA；电平/上拉/供电约束：5V 供电；数据电平 3.3V 可能需电平转换/74HCT245；大电流独立供电；注意：PWM+DMA 生成时序；电源 470uF；刷新期间关中断避免时序抖动；上电前用万用表核对 VCC-GND 不短路。
9. **NRF24L01+** — VCC→3V3，GND→GND，CE→GPIO，CSN→PA4（SPI1_NSS），SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），MISO→PA6（SPI1_MISO）；边界条件：3.3V；VCC 并 10uF+100nF；逻辑 3.3V；易错点：SPI 配置与重发；电源纹波导致通信失败；天线/频道；首次接线先只接电源与地，确认无发热再接入信号线。
10. **HC-SR04**：推荐接线 VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压到 3.3V GPIO；电气要求：ECHO 5V 必须分压/电平转换到 3.3V（或选 3.3V 版本）；施工提示：输入捕获测脉宽；超时处理；测量间隔。
11. **ST7789 SPI TFT** 接线：VCC→3V3，GND→GND，SCL→PA5（SPI1_SCK），SDA→PA7（SPI1_MOSI），CS→PA4（SPI1_NSS），DC/RST→GPIO，BL→3V3/PWM；电平/上拉/供电约束：3.3V 逻辑；背光独立限流/PWM；注意：SPI 时钟与 DMA 配置；不同分辨率初始化序列不同；中文字库占 Flash；上电前用万用表核对 VCC-GND 不短路。
12. **INA219 / ADS1115** — VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；边界条件：3.3V 逻辑；地址可配（INA219 0x40–0x4F；ADS1115 0x48–0x4B）；易错点：输入共模/量程核算；高阻信号缓冲；上拉与总线电容；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| ESP8266/ESP-01 Wi-Fi（AT） | VCC→3.3V（≥300mA），GND→GND，TX→RX，RX→TX，EN→3.3V | 3.3V 供电且电流大，不能接 5V；AT 串口 3.3V TTL | 启动电流大需 470uF；AT 固件波特率 115200；透传/协议限制 |
| MAX485 RS485 | VCC→5V/3.3V（按型号），GND→GND，DI→TX，RO→RX，DE/RE→GPIO | MAX485 5V 逻辑，STM32 3.3V 需电平转换或 MAX3485；差分 A/B 双绞线 | DE/RE 切换时序；120Ω 终端；总线偏置/共地 |
| DS18B20 | VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉 | 3.3V；1-Wire 4.7kΩ 上拉 | 单总线时序对微秒敏感；长线降速/屏蔽；多传感器地址扫描 |
| GPS NEO-6M | VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO（可选） | 3.3V TTL UART；有源天线 | UART 中断/DMA 接收 NMEA；波特率匹配；室内无定位 |
| ILI9341 SPI TFT | VCC→3V3，GND→GND，SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），CS→PA4（SPI1_NSS），DC/RST→GPIO | 3.3V；部分模块 5V 兼容但逻辑可能 5V | FSMC 并口可提速（大容量 STM32）；SPI 模式注意片选时序 |
| SX1278 LoRa | VCC→3V3，GND→GND，NSS→PA4（SPI1_NSS），SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），MISO→PA6（SPI1_MISO），DIO0/RESET→GPIO | 3.3V；发射电流大，加储能电容 | SPI 寄存器配置；天线匹配；频段法规 |

## 命令 / 代码片段

```c
/* STM32F7 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
#include "stm32xx_hal.h"   // 按系列替换为 stm32f4xx_hal.h 等
void board_pin_init(void) {
    __HAL_RCC_GPIOC_CLK_ENABLE();
    GPIO_InitTypeDef io = {0};
    io.Pin  = GPIO_PIN_13;
    io.Mode = GPIO_MODE_OUTPUT_PP;
    io.Pull = GPIO_NOPULL;
    io.Speed = GPIO_SPEED_FREQ_LOW;
    HAL_GPIO_Init(GPIOC, &io);
    HAL_GPIO_WritePin(GPIOC, GPIO_PIN_13, GPIO_PIN_SET);
    // 备注：ESP8266/ESP-01 Wi-Fi（AT）；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 STM32F7「ESP8266/ESP-01 Wi-Fi（AT）」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 STM32F722RET6 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：启动电流大需 470uF；AT 固件波特率 115200；透传/协议限制。
- 边界条件：MAX485 5V 逻辑，STM32 3.3V 需电平转换或 MAX3485；差分 A/B 双绞线。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F7 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F0 迁到 STM32G0 时：先核对目标平台 Pin Definitions/设备树中与「ESP8266/ESP-01 Wi-Fi（AT）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ESP8266/ESP-01 Wi-Fi（AT）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual Rev 5
- ST DS10913 STM32F765xx/767xx/769xx Datasheet Rev 6, Pin Definitions
- ST STM32CubeF7 v1.17.2 HAL/LL Drivers Documentation
- STM32F7 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-stm32-f7-wiring-002](./r01-stm32-f7-wiring-002.md)

---

**上一篇**：[STM32F7 模块接线速查表：ST7789 SPI TFT（STM32F767ZIT6 · R](./r01-stm32-f7-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F7 模块接线速查表：DHT22/DHT11（Nucleo-F767ZI ·](./r01-stm32-f7-wiring-004.md)
