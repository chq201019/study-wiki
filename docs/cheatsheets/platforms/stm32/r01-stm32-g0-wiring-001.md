---
title: "STM32G0 模块接线速查表：BME280/BMP280（STM32G030F6P6）"
description: "STM32G0 模块接线速查表：BME280/BMP280；适用 STM32G030F6P6 与 STM32CubeG0 v1.6.1 / HAL v1.6.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G0 / STM32G030F6P6 / STM32CubeG0 v1.6.1 / HAL v1.6.x"
sources:
  - "ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual Rev 6"
  - "ST DS12288 STM32G030x6/x8 Datasheet Rev 5, Pin Definitions"
  - "ST STM32CubeG0 v1.6.1 HAL/LL Drivers Documentation"
  - "STM32G0 硬件设计指南与模块数据手册（2026-12 核验）"
---

# STM32G0 模块接线速查表：BME280/BMP280（STM32G030F6P6）

> **适用型号/版本**：STM32G0（代表型号：STM32G030F6P6）｜ **SDK/工具链**：STM32CubeG0 v1.6.1 / HAL v1.6.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32G030F6P6（STM32G0）
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储/SDK 版本：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.1 / HAL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual Rev 6
- 表型/平台组：模块接线（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **BME280/BMP280**：推荐接线 VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；电气要求：3.3V；地址 0x76/0x77；上拉 4.7kΩ；施工提示：5V 模块的 I2C 上拉可能到 5V，接 STM32 前确认；用逻辑分析仪看电平。
2. **DHT22/DHT11** 接线：VCC→3V3/5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：5V 供电输出 5V 需分压到 3.3V；3.3V 供电更安全；注意：读间隔 ≥2s（DHT22）/1s（DHT11）；微秒级时序需关中断或定时器；上电前用万用表核对 VCC-GND 不短路。
3. **WS2812B 灯带** — VDD→5V，GND→GND，DIN→GPIO/定时器 PWM+DMA；边界条件：5V 供电；数据电平 3.3V 可能需电平转换/74HCT245；大电流独立供电；易错点：PWM+DMA 生成时序；电源 470uF；刷新期间关中断避免时序抖动；首次接线先只接电源与地，确认无发热再接入信号线。
4. **GPS NEO-6M**：推荐接线 VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO（可选）；电气要求：3.3V TTL UART；有源天线；施工提示：UART 中断/DMA 接收 NMEA；波特率匹配；室内无定位。
5. **L298N / TB6612 电机驱动** 接线：逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM→定时器 GPIO，电机电源独立；电平/上拉/供电约束：共地；TB6612 可用 3.3V 逻辑；电机大电流与噪声；注意：PWM 频率建议 1–20kHz；加减速斜坡；反电动势保护；上电前用万用表核对 VCC-GND 不短路。
6. **旋转编码器/按键** — A/B/按键→GPIO + 上拉，公共端→GND；边界条件：机械抖动需硬件 RC 或软件消抖；3.3V 上拉；易错点：EXTI 边沿+消抖；编码器正交解码可用 TIM encoder 模式；首次接线先只接电源与地，确认无发热再接入信号线。
7. **I2C OLED SSD1306**：推荐接线 VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；电气要求：3.3V；4.7kΩ 上拉；地址 0x3C/0x3D；施工提示：HAL I2C 需要 pull-up；长线降速；用 HAL_I2C_IsDeviceReady 探测。
8. **ESP8266/ESP-01 Wi-Fi（AT）** 接线：VCC→3.3V（≥300mA），GND→GND，TX→RX，RX→TX，EN→3.3V；电平/上拉/供电约束：3.3V 供电且电流大，不能接 5V；AT 串口 3.3V TTL；注意：启动电流大需 470uF；AT 固件波特率 115200；透传/协议限制；上电前用万用表核对 VCC-GND 不短路。
9. **W25Q64 SPI Flash** — VCC→3V3，GND→GND，CS→PA4（SPI1_NSS），CLK→PA5（SPI1_SCK），DI→PA7（SPI1_MOSI），DO→PA6（SPI1_MISO），WP/HOLD→3V3；边界条件：3.3V 逻辑；CS 上拉 10k；去耦 100nF；易错点：WP/HOLD 悬空易误写；QSPI 模式需正确配置；DMA 读取注意 Cache；首次接线先只接电源与地，确认无发热再接入信号线。
10. **继电器模块**：推荐接线 VCC→5V，GND→GND，IN→GPIO（低/高触发确认）；电气要求：线圈经三极管/光耦；STM32 GPIO 3.3V 可能无法直接驱动 5V 继电器模块；施工提示：强电隔离/安规；感性负载加吸收；不要用 5V 容忍引脚直接灌电流。
11. **MPU6050** 接线：VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；INT→GPIO；电平/上拉/供电约束：3.3V；地址 0x68/0x69；注意：模块带 LDO 时供电 5V 但 I2C 可能 5V；STM32 非 FT 引脚不可接 5V；上电前用万用表核对 VCC-GND 不短路。
12. **ILI9341 SPI TFT** — VCC→3V3，GND→GND，SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），CS→PA4（SPI1_NSS），DC/RST→GPIO；边界条件：3.3V；部分模块 5V 兼容但逻辑可能 5V；易错点：FSMC 并口可提速（大容量 STM32）；SPI 模式注意片选时序；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| BME280/BMP280 | VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR） | 3.3V；地址 0x76/0x77；上拉 4.7kΩ | 5V 模块的 I2C 上拉可能到 5V，接 STM32 前确认；用逻辑分析仪看电平 |
| DHT22/DHT11 | VCC→3V3/5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉 | 5V 供电输出 5V 需分压到 3.3V；3.3V 供电更安全 | 读间隔 ≥2s（DHT22）/1s（DHT11）；微秒级时序需关中断或定时器 |
| WS2812B 灯带 | VDD→5V，GND→GND，DIN→GPIO/定时器 PWM+DMA | 5V 供电；数据电平 3.3V 可能需电平转换/74HCT245；大电流独立供电 | PWM+DMA 生成时序；电源 470uF；刷新期间关中断避免时序抖动 |
| GPS NEO-6M | VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO（可选） | 3.3V TTL UART；有源天线 | UART 中断/DMA 接收 NMEA；波特率匹配；室内无定位 |
| L298N / TB6612 电机驱动 | 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM→定时器 GPIO，电机电源独立 | 共地；TB6612 可用 3.3V 逻辑；电机大电流与噪声 | PWM 频率建议 1–20kHz；加减速斜坡；反电动势保护 |
| 旋转编码器/按键 | A/B/按键→GPIO + 上拉，公共端→GND | 机械抖动需硬件 RC 或软件消抖；3.3V 上拉 | EXTI 边沿+消抖；编码器正交解码可用 TIM encoder 模式 |

## 命令 / 代码片段

```c
/* STM32G0 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：BME280/BMP280；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 STM32G0「BME280/BMP280」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 STM32G030F6P6 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：5V 模块的 I2C 上拉可能到 5V，接 STM32 前确认；用逻辑分析仪看电平。
- 边界条件：5V 供电输出 5V 需分压到 3.3V；3.3V 供电更安全。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32G0 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「BME280/BMP280」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「BME280/BMP280」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual Rev 6
- ST DS12288 STM32G030x6/x8 Datasheet Rev 5, Pin Definitions
- ST STM32CubeG0 v1.6.1 HAL/LL Drivers Documentation
- STM32G0 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-stm32-g0-wiring-003](./r01-stm32-g0-wiring-003.md)

---

**上一篇**：[STM32G0 工具链命令速查表：st-flash 烧录（STM32G071RB](./r01-stm32-g0-toolchain-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G0 模块接线速查表：HC-SR04（STM32G071RB）](./r01-stm32-g0-wiring-002.md)
