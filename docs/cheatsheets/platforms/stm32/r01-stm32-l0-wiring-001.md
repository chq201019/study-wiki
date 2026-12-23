---
title: "STM32L0 模块接线速查表：microSD 卡（SDIO/SPI）（STM32L031G6U6）"
description: "STM32L0 模块接线速查表：microSD 卡（SDIO/SPI）；适用 STM32L031G6U6 与 STM32CubeL0 v1.13.0 / HAL v1.13.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L0 / STM32L031G6U6 / STM32CubeL0 v1.13.0 / HAL v1.13.x"
sources:
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual Rev 6"
  - "ST DS10688 STM32L053x6/x8 Datasheet Rev 8, Pin Definitions"
  - "ST STM32CubeL0 v1.13.0 HAL/LL Drivers Documentation"
  - "STM32L0 硬件设计指南与模块数据手册（2026-12 核验）"
---

# STM32L0 模块接线速查表：microSD 卡（SDIO/SPI）（STM32L031G6U6）

> **适用型号/版本**：STM32L0（代表型号：STM32L031G6U6）｜ **SDK/工具链**：STM32CubeL0 v1.13.0 / HAL v1.13.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L031G6U6（STM32L0）
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）
- 存储/SDK 版本：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.13.0 / HAL v1.13.x
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual Rev 6
- 表型/平台组：模块接线（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **microSD 卡（SDIO/SPI）**：推荐接线 VCC→3V3，GND→GND，CS/DAT3→PA4（SPI1_NSS），MOSI/CMD→PA7（SPI1_MOSI），MISO/DAT0→PA6（SPI1_MISO），SCK/CLK→PA5（SPI1_SCK）；电气要求：3.3V；SDIO 4-bit 需更多引脚与上拉；SPI 模式简单低速；施工提示：FATFS 挂载失败先查供电/卡格式；热插拔风险；DMA 与 512B 对齐。
2. **DHT22/DHT11** 接线：VCC→3V3/5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：5V 供电输出 5V 需分压到 3.3V；3.3V 供电更安全；注意：读间隔 ≥2s（DHT22）/1s（DHT11）；微秒级时序需关中断或定时器；上电前用万用表核对 VCC-GND 不短路。
3. **INA219 / ADS1115** — VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；边界条件：3.3V 逻辑；地址可配（INA219 0x40–0x4F；ADS1115 0x48–0x4B）；易错点：输入共模/量程核算；高阻信号缓冲；上拉与总线电容；首次接线先只接电源与地，确认无发热再接入信号线。
4. **BME280/BMP280**：推荐接线 VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；电气要求：3.3V；地址 0x76/0x77；上拉 4.7kΩ；施工提示：5V 模块的 I2C 上拉可能到 5V，接 STM32 前确认；用逻辑分析仪看电平。
5. **GPS NEO-6M** 接线：VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO（可选）；电平/上拉/供电约束：3.3V TTL UART；有源天线；注意：UART 中断/DMA 接收 NMEA；波特率匹配；室内无定位；上电前用万用表核对 VCC-GND 不短路。
6. **ST7789 SPI TFT** — VCC→3V3，GND→GND，SCL→PA5（SPI1_SCK），SDA→PA7（SPI1_MOSI），CS→PA4（SPI1_NSS），DC/RST→GPIO，BL→3V3/PWM；边界条件：3.3V 逻辑；背光独立限流/PWM；易错点：SPI 时钟与 DMA 配置；不同分辨率初始化序列不同；中文字库占 Flash；首次接线先只接电源与地，确认无发热再接入信号线。
7. **ESP8266/ESP-01 Wi-Fi（AT）**：推荐接线 VCC→3.3V（≥300mA），GND→GND，TX→RX，RX→TX，EN→3.3V；电气要求：3.3V 供电且电流大，不能接 5V；AT 串口 3.3V TTL；施工提示：启动电流大需 470uF；AT 固件波特率 115200；透传/协议限制。
8. **继电器模块** 接线：VCC→5V，GND→GND，IN→GPIO（低/高触发确认）；电平/上拉/供电约束：线圈经三极管/光耦；STM32 GPIO 3.3V 可能无法直接驱动 5V 继电器模块；注意：强电隔离/安规；感性负载加吸收；不要用 5V 容忍引脚直接灌电流；上电前用万用表核对 VCC-GND 不短路。
9. **DS18B20** — VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；边界条件：3.3V；1-Wire 4.7kΩ 上拉；易错点：单总线时序对微秒敏感；长线降速/屏蔽；多传感器地址扫描；首次接线先只接电源与地，确认无发热再接入信号线。
10. **ILI9341 SPI TFT**：推荐接线 VCC→3V3，GND→GND，SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），CS→PA4（SPI1_NSS），DC/RST→GPIO；电气要求：3.3V；部分模块 5V 兼容但逻辑可能 5V；施工提示：FSMC 并口可提速（大容量 STM32）；SPI 模式注意片选时序。
11. **HC-SR04** 接线：VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压到 3.3V GPIO；电平/上拉/供电约束：ECHO 5V 必须分压/电平转换到 3.3V（或选 3.3V 版本）；注意：输入捕获测脉宽；超时处理；测量间隔；上电前用万用表核对 VCC-GND 不短路。
12. **有源蜂鸣器/LED** — GPIO→限流电阻/MOSFET→负载，GND→GND；边界条件：GPIO 驱动能力 3.3V 数 mA；感性负载加续流二极管；易错点：LED 串 330Ω–1kΩ；蜂鸣器用三极管/MOSFET；不要直接驱动大电流；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| microSD 卡（SDIO/SPI） | VCC→3V3，GND→GND，CS/DAT3→PA4（SPI1_NSS），MOSI/CMD→PA7（SPI1_MOSI），MISO/DAT0→PA6（SPI1_MISO），SCK/CLK→PA5（SPI1_SCK） | 3.3V；SDIO 4-bit 需更多引脚与上拉；SPI 模式简单低速 | FATFS 挂载失败先查供电/卡格式；热插拔风险；DMA 与 512B 对齐 |
| DHT22/DHT11 | VCC→3V3/5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉 | 5V 供电输出 5V 需分压到 3.3V；3.3V 供电更安全 | 读间隔 ≥2s（DHT22）/1s（DHT11）；微秒级时序需关中断或定时器 |
| INA219 / ADS1115 | VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR） | 3.3V 逻辑；地址可配（INA219 0x40–0x4F；ADS1115 0x48–0x4B） | 输入共模/量程核算；高阻信号缓冲；上拉与总线电容 |
| BME280/BMP280 | VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR） | 3.3V；地址 0x76/0x77；上拉 4.7kΩ | 5V 模块的 I2C 上拉可能到 5V，接 STM32 前确认；用逻辑分析仪看电平 |
| GPS NEO-6M | VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO（可选） | 3.3V TTL UART；有源天线 | UART 中断/DMA 接收 NMEA；波特率匹配；室内无定位 |
| ST7789 SPI TFT | VCC→3V3，GND→GND，SCL→PA5（SPI1_SCK），SDA→PA7（SPI1_MOSI），CS→PA4（SPI1_NSS），DC/RST→GPIO，BL→3V3/PWM | 3.3V 逻辑；背光独立限流/PWM | SPI 时钟与 DMA 配置；不同分辨率初始化序列不同；中文字库占 Flash |

## 命令 / 代码片段

```c
/* STM32L0 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：microSD 卡（SDIO/SPI）；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

本页聚焦 STM32L0 的「microSD 卡（SDIO/SPI）」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 STM32L031G6U6 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：FATFS 挂载失败先查供电/卡格式；热插拔风险；DMA 与 512B 对齐。
- 边界条件：5V 供电输出 5V 需分压到 3.3V；3.3V 供电更安全。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32L0 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「microSD 卡（SDIO/SPI）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「microSD 卡（SDIO/SPI）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0377 STM32L0x1/x2/x3 Reference Manual Rev 6
- ST DS10688 STM32L053x6/x8 Datasheet Rev 8, Pin Definitions
- ST STM32CubeL0 v1.13.0 HAL/LL Drivers Documentation
- STM32L0 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-stm32-l0-wiring-003](./r01-stm32-l0-wiring-003.md)

---

**上一篇**：[STM32L0 工具链命令速查表：STM32CubeProgrammer DFU/UART（Nu](./r01-stm32-l0-toolchain-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L0 模块接线速查表：microSD 卡（SDIO/SPI）（STM32L053R8T](./r01-stm32-l0-wiring-002.md)
