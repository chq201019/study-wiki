---
title: "STM32L5 模块接线速查表：有源蜂鸣器/LED（STM32L552ZET6）"
description: "STM32L5 模块接线速查表：有源蜂鸣器/LED；适用 STM32L552ZET6 与 STM32CubeL5 v1.6.0 / HAL v1.6.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L5 / STM32L552ZET6 / STM32CubeL5 v1.6.0 / HAL v1.6.x"
sources:
  - "ST RM0432 STM32L552xx/562xx Reference Manual Rev 8"
  - "ST DS12915 STM32L552xx Datasheet Rev 5, Pin Definitions"
  - "ST STM32CubeL5 v1.6.0 HAL/LL Drivers Documentation"
  - "STM32L5 硬件设计指南与模块数据手册（2026-12 核验）"
---

# STM32L5 模块接线速查表：有源蜂鸣器/LED（STM32L552ZET6）

> **适用型号/版本**：STM32L5（代表型号：STM32L552ZET6）｜ **SDK/工具链**：STM32CubeL5 v1.6.0 / HAL v1.6.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L552ZET6（STM32L5）
- 芯片/内核：Cortex-M33 110 MHz（TrustZone）
- 存储/SDK 版本：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.0 / HAL v1.6.x
- 文档版本：ST RM0432 STM32L552xx/562xx Reference Manual Rev 8
- 表型/平台组：模块接线（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **有源蜂鸣器/LED**：推荐接线 GPIO→限流电阻/MOSFET→负载，GND→GND；电气要求：GPIO 驱动能力 3.3V 数 mA；感性负载加续流二极管；施工提示：LED 串 330Ω–1kΩ；蜂鸣器用三极管/MOSFET；不要直接驱动大电流。
2. **SX1278 LoRa** 接线：VCC→3V3，GND→GND，NSS→PA4（SPI1_NSS），SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），MISO→PA6（SPI1_MISO），DIO0/RESET→GPIO；电平/上拉/供电约束：3.3V；发射电流大，加储能电容；注意：SPI 寄存器配置；天线匹配；频段法规；上电前用万用表核对 VCC-GND 不短路。
3. **BME280/BMP280** — VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；边界条件：3.3V；地址 0x76/0x77；上拉 4.7kΩ；易错点：5V 模块的 I2C 上拉可能到 5V，接 STM32 前确认；用逻辑分析仪看电平；首次接线先只接电源与地，确认无发热再接入信号线。
4. **W25Q64 SPI Flash**：推荐接线 VCC→3V3，GND→GND，CS→PA4（SPI1_NSS），CLK→PA5（SPI1_SCK），DI→PA7（SPI1_MOSI），DO→PA6（SPI1_MISO），WP/HOLD→3V3；电气要求：3.3V 逻辑；CS 上拉 10k；去耦 100nF；施工提示：WP/HOLD 悬空易误写；QSPI 模式需正确配置；DMA 读取注意 Cache。
5. **L298N / TB6612 电机驱动** 接线：逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM→定时器 GPIO，电机电源独立；电平/上拉/供电约束：共地；TB6612 可用 3.3V 逻辑；电机大电流与噪声；注意：PWM 频率建议 1–20kHz；加减速斜坡；反电动势保护；上电前用万用表核对 VCC-GND 不短路。
6. **WS2812B 灯带** — VDD→5V，GND→GND，DIN→GPIO/定时器 PWM+DMA；边界条件：5V 供电；数据电平 3.3V 可能需电平转换/74HCT245；大电流独立供电；易错点：PWM+DMA 生成时序；电源 470uF；刷新期间关中断避免时序抖动；首次接线先只接电源与地，确认无发热再接入信号线。
7. **I2C OLED SSD1306**：推荐接线 VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；电气要求：3.3V；4.7kΩ 上拉；地址 0x3C/0x3D；施工提示：HAL I2C 需要 pull-up；长线降速；用 HAL_I2C_IsDeviceReady 探测。
8. **ILI9341 SPI TFT** 接线：VCC→3V3，GND→GND，SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），CS→PA4（SPI1_NSS），DC/RST→GPIO；电平/上拉/供电约束：3.3V；部分模块 5V 兼容但逻辑可能 5V；注意：FSMC 并口可提速（大容量 STM32）；SPI 模式注意片选时序；上电前用万用表核对 VCC-GND 不短路。
9. **MPU6050** — VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；INT→GPIO；边界条件：3.3V；地址 0x68/0x69；易错点：模块带 LDO 时供电 5V 但 I2C 可能 5V；STM32 非 FT 引脚不可接 5V；首次接线先只接电源与地，确认无发热再接入信号线。
10. **HX711 称重**：推荐接线 VCC→3.3/5V，GND→GND，DT→GPIO，SCK→GPIO；电气要求：逻辑电平按模块供电；AVDD 噪声敏感；施工提示：用定时器/延时控制 SCK；去噪/校准；与电机电源隔离。
11. **SN65HVD230 CAN** 接线：VCC→3.3V，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/L 总线；电平/上拉/供电约束：3.3V 收发器；120Ω 终端；CANH/CANL 双绞线；注意：STM32 bxCAN/FDCAN 引脚复用；波特率计算；bus-off 处理；上电前用万用表核对 VCC-GND 不短路。
12. **DHT22/DHT11** — VCC→3V3/5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉；边界条件：5V 供电输出 5V 需分压到 3.3V；3.3V 供电更安全；易错点：读间隔 ≥2s（DHT22）/1s（DHT11）；微秒级时序需关中断或定时器；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| 有源蜂鸣器/LED | GPIO→限流电阻/MOSFET→负载，GND→GND | GPIO 驱动能力 3.3V 数 mA；感性负载加续流二极管 | LED 串 330Ω–1kΩ；蜂鸣器用三极管/MOSFET；不要直接驱动大电流 |
| SX1278 LoRa | VCC→3V3，GND→GND，NSS→PA4（SPI1_NSS），SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），MISO→PA6（SPI1_MISO），DIO0/RESET→GPIO | 3.3V；发射电流大，加储能电容 | SPI 寄存器配置；天线匹配；频段法规 |
| BME280/BMP280 | VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR） | 3.3V；地址 0x76/0x77；上拉 4.7kΩ | 5V 模块的 I2C 上拉可能到 5V，接 STM32 前确认；用逻辑分析仪看电平 |
| W25Q64 SPI Flash | VCC→3V3，GND→GND，CS→PA4（SPI1_NSS），CLK→PA5（SPI1_SCK），DI→PA7（SPI1_MOSI），DO→PA6（SPI1_MISO），WP/HOLD→3V3 | 3.3V 逻辑；CS 上拉 10k；去耦 100nF | WP/HOLD 悬空易误写；QSPI 模式需正确配置；DMA 读取注意 Cache |
| L298N / TB6612 电机驱动 | 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM→定时器 GPIO，电机电源独立 | 共地；TB6612 可用 3.3V 逻辑；电机大电流与噪声 | PWM 频率建议 1–20kHz；加减速斜坡；反电动势保护 |
| WS2812B 灯带 | VDD→5V，GND→GND，DIN→GPIO/定时器 PWM+DMA | 5V 供电；数据电平 3.3V 可能需电平转换/74HCT245；大电流独立供电 | PWM+DMA 生成时序；电源 470uF；刷新期间关中断避免时序抖动 |

## 命令 / 代码片段

```c
/* STM32L5 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：有源蜂鸣器/LED；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

本表用于 STM32L5 的「有源蜂鸣器/LED」核对：先确认供电/共地与 STM32L552ZET6 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：LED 串 330Ω–1kΩ；蜂鸣器用三极管/MOSFET；不要直接驱动大电流。
- 边界条件：3.3V；发射电流大，加储能电容。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32L5 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「有源蜂鸣器/LED」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「有源蜂鸣器/LED」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0432 STM32L552xx/562xx Reference Manual Rev 8
- ST DS12915 STM32L552xx Datasheet Rev 5, Pin Definitions
- ST STM32CubeL5 v1.6.0 HAL/LL Drivers Documentation
- STM32L5 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-stm32-l5-wiring-003](./r01-stm32-l5-wiring-003.md)

---

**上一篇**：[STM32L5 工具链命令速查表：OpenOCD 烧录（STM32L552CCT6 ·](./r01-stm32-l5-toolchain-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L5 模块接线速查表：继电器模块（STM32L562QEI6）](./r01-stm32-l5-wiring-002.md)
