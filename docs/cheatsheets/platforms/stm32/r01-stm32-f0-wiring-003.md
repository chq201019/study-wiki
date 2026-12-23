---
title: "STM32F0 模块接线速查表：BME280/BMP280（STM32F030R8T6）"
description: "STM32F0 模块接线速查表：BME280/BMP280；适用 STM32F030R8T6 与 STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F0 / STM32F030R8T6 / STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x"
sources:
  - "ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual Rev 4, RCC/GPIO/USART"
  - "ST DS9773 STM32F030x4/x6/x8/xC Datasheet Rev 7, Pin Definitions"
  - "ST STM32CubeF0 v1.11.5 HAL/LL Drivers Documentation"
  - "STM32F0 硬件设计指南与模块数据手册（2026-12 核验）"
---

# STM32F0 模块接线速查表：BME280/BMP280（STM32F030R8T6）

> **适用型号/版本**：STM32F0（代表型号：STM32F030R8T6）｜ **SDK/工具链**：STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F030R8T6（STM32F0）
- 芯片/内核：Cortex-M0 48 MHz
- 存储/SDK 版本：16–256 KB Flash，4–32 KB SRAM（按型号）；STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x
- 文档版本：ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual Rev 4, RCC/GPIO/USART
- 表型/平台组：模块接线（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **BME280/BMP280**：推荐接线 VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；电气要求：3.3V；地址 0x76/0x77；上拉 4.7kΩ；施工提示：5V 模块的 I2C 上拉可能到 5V，接 STM32 前确认；用逻辑分析仪看电平。
2. **SN65HVD230 CAN** 接线：VCC→3.3V，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/L 总线；电平/上拉/供电约束：3.3V 收发器；120Ω 终端；CANH/CANL 双绞线；注意：STM32 bxCAN/FDCAN 引脚复用；波特率计算；bus-off 处理；上电前用万用表核对 VCC-GND 不短路。
3. **MAX485 RS485** — VCC→5V/3.3V（按型号），GND→GND，DI→TX，RO→RX，DE/RE→GPIO；边界条件：MAX485 5V 逻辑，STM32 3.3V 需电平转换或 MAX3485；差分 A/B 双绞线；易错点：DE/RE 切换时序；120Ω 终端；总线偏置/共地；首次接线先只接电源与地，确认无发热再接入信号线。
4. **DHT22/DHT11**：推荐接线 VCC→3V3/5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉；电气要求：5V 供电输出 5V 需分压到 3.3V；3.3V 供电更安全；施工提示：读间隔 ≥2s（DHT22）/1s（DHT11）；微秒级时序需关中断或定时器。
5. **microSD 卡（SDIO/SPI）** 接线：VCC→3V3，GND→GND，CS/DAT3→PA4（SPI1_NSS），MOSI/CMD→PA7（SPI1_MOSI），MISO/DAT0→PA6（SPI1_MISO），SCK/CLK→PA5（SPI1_SCK）；电平/上拉/供电约束：3.3V；SDIO 4-bit 需更多引脚与上拉；SPI 模式简单低速；注意：FATFS 挂载失败先查供电/卡格式；热插拔风险；DMA 与 512B 对齐；上电前用万用表核对 VCC-GND 不短路。
6. **MPU6050** — VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；INT→GPIO；边界条件：3.3V；地址 0x68/0x69；易错点：模块带 LDO 时供电 5V 但 I2C 可能 5V；STM32 非 FT 引脚不可接 5V；首次接线先只接电源与地，确认无发热再接入信号线。
7. **SX1278 LoRa**：推荐接线 VCC→3V3，GND→GND，NSS→PA4（SPI1_NSS），SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），MISO→PA6（SPI1_MISO），DIO0/RESET→GPIO；电气要求：3.3V；发射电流大，加储能电容；施工提示：SPI 寄存器配置；天线匹配；频段法规。
8. **继电器模块** 接线：VCC→5V，GND→GND，IN→GPIO（低/高触发确认）；电平/上拉/供电约束：线圈经三极管/光耦；STM32 GPIO 3.3V 可能无法直接驱动 5V 继电器模块；注意：强电隔离/安规；感性负载加吸收；不要用 5V 容忍引脚直接灌电流；上电前用万用表核对 VCC-GND 不短路。
9. **HX711 称重** — VCC→3.3/5V，GND→GND，DT→GPIO，SCK→GPIO；边界条件：逻辑电平按模块供电；AVDD 噪声敏感；易错点：用定时器/延时控制 SCK；去噪/校准；与电机电源隔离；首次接线先只接电源与地，确认无发热再接入信号线。
10. **NRF24L01+**：推荐接线 VCC→3V3，GND→GND，CE→GPIO，CSN→PA4（SPI1_NSS），SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），MISO→PA6（SPI1_MISO）；电气要求：3.3V；VCC 并 10uF+100nF；逻辑 3.3V；施工提示：SPI 配置与重发；电源纹波导致通信失败；天线/频道。
11. **ESP8266/ESP-01 Wi-Fi（AT）** 接线：VCC→3.3V（≥300mA），GND→GND，TX→RX，RX→TX，EN→3.3V；电平/上拉/供电约束：3.3V 供电且电流大，不能接 5V；AT 串口 3.3V TTL；注意：启动电流大需 470uF；AT 固件波特率 115200；透传/协议限制；上电前用万用表核对 VCC-GND 不短路。
12. **DS18B20** — VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；边界条件：3.3V；1-Wire 4.7kΩ 上拉；易错点：单总线时序对微秒敏感；长线降速/屏蔽；多传感器地址扫描；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| BME280/BMP280 | VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR） | 3.3V；地址 0x76/0x77；上拉 4.7kΩ | 5V 模块的 I2C 上拉可能到 5V，接 STM32 前确认；用逻辑分析仪看电平 |
| SN65HVD230 CAN | VCC→3.3V，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/L 总线 | 3.3V 收发器；120Ω 终端；CANH/CANL 双绞线 | STM32 bxCAN/FDCAN 引脚复用；波特率计算；bus-off 处理 |
| MAX485 RS485 | VCC→5V/3.3V（按型号），GND→GND，DI→TX，RO→RX，DE/RE→GPIO | MAX485 5V 逻辑，STM32 3.3V 需电平转换或 MAX3485；差分 A/B 双绞线 | DE/RE 切换时序；120Ω 终端；总线偏置/共地 |
| DHT22/DHT11 | VCC→3V3/5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉 | 5V 供电输出 5V 需分压到 3.3V；3.3V 供电更安全 | 读间隔 ≥2s（DHT22）/1s（DHT11）；微秒级时序需关中断或定时器 |
| microSD 卡（SDIO/SPI） | VCC→3V3，GND→GND，CS/DAT3→PA4（SPI1_NSS），MOSI/CMD→PA7（SPI1_MOSI），MISO/DAT0→PA6（SPI1_MISO），SCK/CLK→PA5（SPI1_SCK） | 3.3V；SDIO 4-bit 需更多引脚与上拉；SPI 模式简单低速 | FATFS 挂载失败先查供电/卡格式；热插拔风险；DMA 与 512B 对齐 |
| MPU6050 | VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；INT→GPIO | 3.3V；地址 0x68/0x69 | 模块带 LDO 时供电 5V 但 I2C 可能 5V；STM32 非 FT 引脚不可接 5V |

## 命令 / 代码片段

```c
/* STM32F0 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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

把本表与相邻的引脚映射/外设/错误码表配合使用：STM32F0 的「BME280/BMP280」往往牵涉时钟、复用与电平三处约束，STM32F030R8T6 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：5V 模块的 I2C 上拉可能到 5V，接 STM32 前确认；用逻辑分析仪看电平。
- 边界条件：3.3V 收发器；120Ω 终端；CANH/CANL 双绞线。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F0 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F0 迁到 STM32G0 时：先核对目标平台 Pin Definitions/设备树中与「BME280/BMP280」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「BME280/BMP280」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual Rev 4, RCC/GPIO/USART
- ST DS9773 STM32F030x4/x6/x8/xC Datasheet Rev 7, Pin Definitions
- ST STM32CubeF0 v1.11.5 HAL/LL Drivers Documentation
- STM32F0 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-stm32-f0-wiring-001](./r01-stm32-f0-wiring-001.md)

---

**上一篇**：[STM32F0 模块接线速查表：ST7789 SPI TFT（STM32F072C8T6 · R](./r01-stm32-f0-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F0 模块接线速查表：DS18B20（Nucleo-F072RB）](./r01-stm32-f0-wiring-004.md)
