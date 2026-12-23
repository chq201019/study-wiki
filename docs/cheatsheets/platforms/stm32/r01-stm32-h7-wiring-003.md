---
title: "STM32H7 模块接线速查表：ST7789 SPI TFT（STM32H723ZGT6）"
description: "STM32H7 模块接线速查表：ST7789 SPI TFT；适用 STM32H723ZGT6 与 STM32CubeH7 v1.12.1 / HAL v1.12.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32H723ZGT6 / STM32CubeH7 v1.12.1 / HAL v1.12.x"
sources:
  - "ST RM0433 STM32H742/743/753/750 Reference Manual Rev 9"
  - "ST DS12110 STM32H742xI/G & H743xI/G Datasheet Rev 6, Pin Definitions"
  - "ST STM32CubeH7 v1.12.1 HAL/LL Drivers Documentation"
  - "STM32H7 硬件设计指南与模块数据手册（2026-12 核验）"
---

# STM32H7 模块接线速查表：ST7789 SPI TFT（STM32H723ZGT6）

> **适用型号/版本**：STM32H7（代表型号：STM32H723ZGT6）｜ **SDK/工具链**：STM32CubeH7 v1.12.1 / HAL v1.12.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32H723ZGT6（STM32H7）
- 芯片/内核：Cortex-M7 480–550 MHz（ITCM/DTCM、L1 Cache）
- 存储/SDK 版本：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域）；STM32CubeH7 v1.12.1 / HAL v1.12.x
- 文档版本：ST RM0433 STM32H742/743/753/750 Reference Manual Rev 9
- 表型/平台组：模块接线（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ST7789 SPI TFT**：推荐接线 VCC→3V3，GND→GND，SCL→PA5（SPI1_SCK），SDA→PA7（SPI1_MOSI），CS→PA4（SPI1_NSS），DC/RST→GPIO，BL→3V3/PWM；电气要求：3.3V 逻辑；背光独立限流/PWM；施工提示：SPI 时钟与 DMA 配置；不同分辨率初始化序列不同；中文字库占 Flash。
2. **MPU6050** 接线：VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；INT→GPIO；电平/上拉/供电约束：3.3V；地址 0x68/0x69；注意：模块带 LDO 时供电 5V 但 I2C 可能 5V；STM32 非 FT 引脚不可接 5V；上电前用万用表核对 VCC-GND 不短路。
3. **W25Q64 SPI Flash** — VCC→3V3，GND→GND，CS→PA4（SPI1_NSS），CLK→PA5（SPI1_SCK），DI→PA7（SPI1_MOSI），DO→PA6（SPI1_MISO），WP/HOLD→3V3；边界条件：3.3V 逻辑；CS 上拉 10k；去耦 100nF；易错点：WP/HOLD 悬空易误写；QSPI 模式需正确配置；DMA 读取注意 Cache；首次接线先只接电源与地，确认无发热再接入信号线。
4. **GPS NEO-6M**：推荐接线 VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO（可选）；电气要求：3.3V TTL UART；有源天线；施工提示：UART 中断/DMA 接收 NMEA；波特率匹配；室内无定位。
5. **ILI9341 SPI TFT** 接线：VCC→3V3，GND→GND，SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），CS→PA4（SPI1_NSS），DC/RST→GPIO；电平/上拉/供电约束：3.3V；部分模块 5V 兼容但逻辑可能 5V；注意：FSMC 并口可提速（大容量 STM32）；SPI 模式注意片选时序；上电前用万用表核对 VCC-GND 不短路。
6. **DHT22/DHT11** — VCC→3V3/5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉；边界条件：5V 供电输出 5V 需分压到 3.3V；3.3V 供电更安全；易错点：读间隔 ≥2s（DHT22）/1s（DHT11）；微秒级时序需关中断或定时器；首次接线先只接电源与地，确认无发热再接入信号线。
7. **DS18B20**：推荐接线 VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；电气要求：3.3V；1-Wire 4.7kΩ 上拉；施工提示：单总线时序对微秒敏感；长线降速/屏蔽；多传感器地址扫描。
8. **NRF24L01+** 接线：VCC→3V3，GND→GND，CE→GPIO，CSN→PA4（SPI1_NSS），SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），MISO→PA6（SPI1_MISO）；电平/上拉/供电约束：3.3V；VCC 并 10uF+100nF；逻辑 3.3V；注意：SPI 配置与重发；电源纹波导致通信失败；天线/频道；上电前用万用表核对 VCC-GND 不短路。
9. **SN65HVD230 CAN** — VCC→3.3V，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/L 总线；边界条件：3.3V 收发器；120Ω 终端；CANH/CANL 双绞线；易错点：STM32 bxCAN/FDCAN 引脚复用；波特率计算；bus-off 处理；首次接线先只接电源与地，确认无发热再接入信号线。
10. **SG90/MG996R 舵机**：推荐接线 5V 独立电源→红线，GND→棕线，信号→定时器 PWM GPIO；电气要求：堵转电流大，独立 5V 供电共地；信号 3.3V PWM；施工提示：TIM PWM 50Hz；注意定时器通道与引脚 AF 映射；电源跌落复位。
11. **WS2812B 灯带** 接线：VDD→5V，GND→GND，DIN→GPIO/定时器 PWM+DMA；电平/上拉/供电约束：5V 供电；数据电平 3.3V 可能需电平转换/74HCT245；大电流独立供电；注意：PWM+DMA 生成时序；电源 470uF；刷新期间关中断避免时序抖动；上电前用万用表核对 VCC-GND 不短路。
12. **有源蜂鸣器/LED** — GPIO→限流电阻/MOSFET→负载，GND→GND；边界条件：GPIO 驱动能力 3.3V 数 mA；感性负载加续流二极管；易错点：LED 串 330Ω–1kΩ；蜂鸣器用三极管/MOSFET；不要直接驱动大电流；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| ST7789 SPI TFT | VCC→3V3，GND→GND，SCL→PA5（SPI1_SCK），SDA→PA7（SPI1_MOSI），CS→PA4（SPI1_NSS），DC/RST→GPIO，BL→3V3/PWM | 3.3V 逻辑；背光独立限流/PWM | SPI 时钟与 DMA 配置；不同分辨率初始化序列不同；中文字库占 Flash |
| MPU6050 | VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；INT→GPIO | 3.3V；地址 0x68/0x69 | 模块带 LDO 时供电 5V 但 I2C 可能 5V；STM32 非 FT 引脚不可接 5V |
| W25Q64 SPI Flash | VCC→3V3，GND→GND，CS→PA4（SPI1_NSS），CLK→PA5（SPI1_SCK），DI→PA7（SPI1_MOSI），DO→PA6（SPI1_MISO），WP/HOLD→3V3 | 3.3V 逻辑；CS 上拉 10k；去耦 100nF | WP/HOLD 悬空易误写；QSPI 模式需正确配置；DMA 读取注意 Cache |
| GPS NEO-6M | VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO（可选） | 3.3V TTL UART；有源天线 | UART 中断/DMA 接收 NMEA；波特率匹配；室内无定位 |
| ILI9341 SPI TFT | VCC→3V3，GND→GND，SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），CS→PA4（SPI1_NSS），DC/RST→GPIO | 3.3V；部分模块 5V 兼容但逻辑可能 5V | FSMC 并口可提速（大容量 STM32）；SPI 模式注意片选时序 |
| DHT22/DHT11 | VCC→3V3/5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉 | 5V 供电输出 5V 需分压到 3.3V；3.3V 供电更安全 | 读间隔 ≥2s（DHT22）/1s（DHT11）；微秒级时序需关中断或定时器 |

## 命令 / 代码片段

```c
/* STM32H7 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：ST7789 SPI TFT；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

本表用于 STM32H7 的「ST7789 SPI TFT」核对：先确认供电/共地与 STM32H723ZGT6 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：SPI 时钟与 DMA 配置；不同分辨率初始化序列不同；中文字库占 Flash。
- 边界条件：3.3V；地址 0x68/0x69。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32H7 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F0 迁到 STM32G0 时：先核对目标平台 Pin Definitions/设备树中与「ST7789 SPI TFT」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ST7789 SPI TFT」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0433 STM32H742/743/753/750 Reference Manual Rev 9
- ST DS12110 STM32H742xI/G & H743xI/G Datasheet Rev 6, Pin Definitions
- ST STM32CubeH7 v1.12.1 HAL/LL Drivers Documentation
- STM32H7 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-stm32-h7-wiring-006](./r01-stm32-h7-wiring-006.md)

---

**上一篇**：[STM32H7 模块接线速查表：有源蜂鸣器/LED（STM32H750VBT6](./r01-stm32-h7-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H7 模块接线速查表：SX1278 LoRa（Nucleo-H743ZI2](./r01-stm32-h7-wiring-004.md)
