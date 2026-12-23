---
title: "STM32L4/L4+ 模块接线速查表：GPS NEO-6M（Nucleo-L476RG）"
description: "STM32L4/L4+ 模块接线速查表：GPS NEO-6M；适用 Nucleo-L476RG 与 STM32CubeL4 v1.18.1 / HAL v1.18.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L4/L4+ / Nucleo-L476RG / STM32CubeL4 v1.18.1 / HAL v1.18.x"
sources:
  - "ST RM0351 STM32L4x5/x6 Reference Manual Rev 9"
  - "ST DS10198 STM32L476xx Datasheet Rev 9, Pin Definitions"
  - "ST STM32CubeL4 v1.18.1 HAL/LL Drivers Documentation"
  - "STM32L4/L4+ 硬件设计指南与模块数据手册（2026-12 核验）"
---

# STM32L4/L4+ 模块接线速查表：GPS NEO-6M（Nucleo-L476RG）

> **适用型号/版本**：STM32L4/L4+（代表型号：Nucleo-L476RG）｜ **SDK/工具链**：STM32CubeL4 v1.18.1 / HAL v1.18.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-L476RG（STM32L4/L4+）
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz）
- 存储/SDK 版本：64 KB–2 MB Flash，16–640 KB SRAM；STM32CubeL4 v1.18.1 / HAL v1.18.x
- 文档版本：ST RM0351 STM32L4x5/x6 Reference Manual Rev 9
- 表型/平台组：模块接线（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPS NEO-6M**：推荐接线 VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO（可选）；电气要求：3.3V TTL UART；有源天线；施工提示：UART 中断/DMA 接收 NMEA；波特率匹配；室内无定位。
2. **BME280/BMP280** 接线：VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；电平/上拉/供电约束：3.3V；地址 0x76/0x77；上拉 4.7kΩ；注意：5V 模块的 I2C 上拉可能到 5V，接 STM32 前确认；用逻辑分析仪看电平；上电前用万用表核对 VCC-GND 不短路。
3. **ILI9341 SPI TFT** — VCC→3V3，GND→GND，SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），CS→PA4（SPI1_NSS），DC/RST→GPIO；边界条件：3.3V；部分模块 5V 兼容但逻辑可能 5V；易错点：FSMC 并口可提速（大容量 STM32）；SPI 模式注意片选时序；首次接线先只接电源与地，确认无发热再接入信号线。
4. **HX711 称重**：推荐接线 VCC→3.3/5V，GND→GND，DT→GPIO，SCK→GPIO；电气要求：逻辑电平按模块供电；AVDD 噪声敏感；施工提示：用定时器/延时控制 SCK；去噪/校准；与电机电源隔离。
5. **L298N / TB6612 电机驱动** 接线：逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM→定时器 GPIO，电机电源独立；电平/上拉/供电约束：共地；TB6612 可用 3.3V 逻辑；电机大电流与噪声；注意：PWM 频率建议 1–20kHz；加减速斜坡；反电动势保护；上电前用万用表核对 VCC-GND 不短路。
6. **WS2812B 灯带** — VDD→5V，GND→GND，DIN→GPIO/定时器 PWM+DMA；边界条件：5V 供电；数据电平 3.3V 可能需电平转换/74HCT245；大电流独立供电；易错点：PWM+DMA 生成时序；电源 470uF；刷新期间关中断避免时序抖动；首次接线先只接电源与地，确认无发热再接入信号线。
7. **MPU6050**：推荐接线 VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；INT→GPIO；电气要求：3.3V；地址 0x68/0x69；施工提示：模块带 LDO 时供电 5V 但 I2C 可能 5V；STM32 非 FT 引脚不可接 5V。
8. **DHT22/DHT11** 接线：VCC→3V3/5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：5V 供电输出 5V 需分压到 3.3V；3.3V 供电更安全；注意：读间隔 ≥2s（DHT22）/1s（DHT11）；微秒级时序需关中断或定时器；上电前用万用表核对 VCC-GND 不短路。
9. **SG90/MG996R 舵机** — 5V 独立电源→红线，GND→棕线，信号→定时器 PWM GPIO；边界条件：堵转电流大，独立 5V 供电共地；信号 3.3V PWM；易错点：TIM PWM 50Hz；注意定时器通道与引脚 AF 映射；电源跌落复位；首次接线先只接电源与地，确认无发热再接入信号线。
10. **旋转编码器/按键**：推荐接线 A/B/按键→GPIO + 上拉，公共端→GND；电气要求：机械抖动需硬件 RC 或软件消抖；3.3V 上拉；施工提示：EXTI 边沿+消抖；编码器正交解码可用 TIM encoder 模式。
11. **SX1278 LoRa** 接线：VCC→3V3，GND→GND，NSS→PA4（SPI1_NSS），SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），MISO→PA6（SPI1_MISO），DIO0/RESET→GPIO；电平/上拉/供电约束：3.3V；发射电流大，加储能电容；注意：SPI 寄存器配置；天线匹配；频段法规；上电前用万用表核对 VCC-GND 不短路。
12. **ST7789 SPI TFT** — VCC→3V3，GND→GND，SCL→PA5（SPI1_SCK），SDA→PA7（SPI1_MOSI），CS→PA4（SPI1_NSS），DC/RST→GPIO，BL→3V3/PWM；边界条件：3.3V 逻辑；背光独立限流/PWM；易错点：SPI 时钟与 DMA 配置；不同分辨率初始化序列不同；中文字库占 Flash；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| GPS NEO-6M | VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO（可选） | 3.3V TTL UART；有源天线 | UART 中断/DMA 接收 NMEA；波特率匹配；室内无定位 |
| BME280/BMP280 | VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR） | 3.3V；地址 0x76/0x77；上拉 4.7kΩ | 5V 模块的 I2C 上拉可能到 5V，接 STM32 前确认；用逻辑分析仪看电平 |
| ILI9341 SPI TFT | VCC→3V3，GND→GND，SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），CS→PA4（SPI1_NSS），DC/RST→GPIO | 3.3V；部分模块 5V 兼容但逻辑可能 5V | FSMC 并口可提速（大容量 STM32）；SPI 模式注意片选时序 |
| HX711 称重 | VCC→3.3/5V，GND→GND，DT→GPIO，SCK→GPIO | 逻辑电平按模块供电；AVDD 噪声敏感 | 用定时器/延时控制 SCK；去噪/校准；与电机电源隔离 |
| L298N / TB6612 电机驱动 | 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM→定时器 GPIO，电机电源独立 | 共地；TB6612 可用 3.3V 逻辑；电机大电流与噪声 | PWM 频率建议 1–20kHz；加减速斜坡；反电动势保护 |
| WS2812B 灯带 | VDD→5V，GND→GND，DIN→GPIO/定时器 PWM+DMA | 5V 供电；数据电平 3.3V 可能需电平转换/74HCT245；大电流独立供电 | PWM+DMA 生成时序；电源 470uF；刷新期间关中断避免时序抖动 |

## 命令 / 代码片段

```c
/* STM32L4/L4+ GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：GPS NEO-6M；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

在 Nucleo-L476RG 上落实「GPS NEO-6M」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：UART 中断/DMA 接收 NMEA；波特率匹配；室内无定位。
- 边界条件：3.3V；地址 0x76/0x77；上拉 4.7kΩ。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32L4/L4+ 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32L4/L4+ 迁到 STM32U0/U5 时：先核对目标平台 Pin Definitions/设备树中与「GPS NEO-6M」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPS NEO-6M」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0351 STM32L4x5/x6 Reference Manual Rev 9
- ST DS10198 STM32L476xx Datasheet Rev 9, Pin Definitions
- ST STM32CubeL4 v1.18.1 HAL/LL Drivers Documentation
- STM32L4/L4+ 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-stm32-l4-wiring-002](./r01-stm32-l4-wiring-002.md)

---

**上一篇**：[STM32L4/L4+ 模块接线速查表：NRF24L01+（STM32L4R5ZIT6 · R0](./r01-stm32-l4-wiring-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L4/L4+ 模块接线速查表：I2C OLED SSD1306（STM32L432KC](./r01-stm32-l4-wiring-005.md)
