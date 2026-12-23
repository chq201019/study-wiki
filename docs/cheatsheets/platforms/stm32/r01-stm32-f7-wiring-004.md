---
title: "STM32F7 模块接线速查表：DHT22/DHT11（Nucleo-F767ZI）"
description: "STM32F7 模块接线速查表：DHT22/DHT11；适用 Nucleo-F767ZI 与 STM32CubeF7 v1.17.2 / HAL v1.17.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / Nucleo-F767ZI / STM32CubeF7 v1.17.2 / HAL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual Rev 5"
  - "ST DS10913 STM32F765xx/767xx/769xx Datasheet Rev 6, Pin Definitions"
  - "ST STM32CubeF7 v1.17.2 HAL/LL Drivers Documentation"
  - "STM32F7 硬件设计指南与模块数据手册（2026-12 核验）"
---

# STM32F7 模块接线速查表：DHT22/DHT11（Nucleo-F767ZI）

> **适用型号/版本**：STM32F7（代表型号：Nucleo-F767ZI）｜ **SDK/工具链**：STM32CubeF7 v1.17.2 / HAL v1.17.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-F767ZI（STM32F7）
- 芯片/内核：Cortex-M7 216 MHz（含 ART 加速器与 I/D Cache）
- 存储/SDK 版本：512 KB–2 MB Flash，256–512 KB SRAM；STM32CubeF7 v1.17.2 / HAL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual Rev 5
- 表型/平台组：模块接线（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **DHT22/DHT11**：推荐接线 VCC→3V3/5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉；电气要求：5V 供电输出 5V 需分压到 3.3V；3.3V 供电更安全；施工提示：读间隔 ≥2s（DHT22）/1s（DHT11）；微秒级时序需关中断或定时器。
2. **HC-SR04** 接线：VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压到 3.3V GPIO；电平/上拉/供电约束：ECHO 5V 必须分压/电平转换到 3.3V（或选 3.3V 版本）；注意：输入捕获测脉宽；超时处理；测量间隔；上电前用万用表核对 VCC-GND 不短路。
3. **microSD 卡（SDIO/SPI）** — VCC→3V3，GND→GND，CS/DAT3→PA4（SPI1_NSS），MOSI/CMD→PA7（SPI1_MOSI），MISO/DAT0→PA6（SPI1_MISO），SCK/CLK→PA5（SPI1_SCK）；边界条件：3.3V；SDIO 4-bit 需更多引脚与上拉；SPI 模式简单低速；易错点：FATFS 挂载失败先查供电/卡格式；热插拔风险；DMA 与 512B 对齐；首次接线先只接电源与地，确认无发热再接入信号线。
4. **有源蜂鸣器/LED**：推荐接线 GPIO→限流电阻/MOSFET→负载，GND→GND；电气要求：GPIO 驱动能力 3.3V 数 mA；感性负载加续流二极管；施工提示：LED 串 330Ω–1kΩ；蜂鸣器用三极管/MOSFET；不要直接驱动大电流。
5. **L298N / TB6612 电机驱动** 接线：逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM→定时器 GPIO，电机电源独立；电平/上拉/供电约束：共地；TB6612 可用 3.3V 逻辑；电机大电流与噪声；注意：PWM 频率建议 1–20kHz；加减速斜坡；反电动势保护；上电前用万用表核对 VCC-GND 不短路。
6. **INA219 / ADS1115** — VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；边界条件：3.3V 逻辑；地址可配（INA219 0x40–0x4F；ADS1115 0x48–0x4B）；易错点：输入共模/量程核算；高阻信号缓冲；上拉与总线电容；首次接线先只接电源与地，确认无发热再接入信号线。
7. **继电器模块**：推荐接线 VCC→5V，GND→GND，IN→GPIO（低/高触发确认）；电气要求：线圈经三极管/光耦；STM32 GPIO 3.3V 可能无法直接驱动 5V 继电器模块；施工提示：强电隔离/安规；感性负载加吸收；不要用 5V 容忍引脚直接灌电流。
8. **GPS NEO-6M** 接线：VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO（可选）；电平/上拉/供电约束：3.3V TTL UART；有源天线；注意：UART 中断/DMA 接收 NMEA；波特率匹配；室内无定位；上电前用万用表核对 VCC-GND 不短路。
9. **DS18B20** — VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；边界条件：3.3V；1-Wire 4.7kΩ 上拉；易错点：单总线时序对微秒敏感；长线降速/屏蔽；多传感器地址扫描；首次接线先只接电源与地，确认无发热再接入信号线。
10. **SX1278 LoRa**：推荐接线 VCC→3V3，GND→GND，NSS→PA4（SPI1_NSS），SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），MISO→PA6（SPI1_MISO），DIO0/RESET→GPIO；电气要求：3.3V；发射电流大，加储能电容；施工提示：SPI 寄存器配置；天线匹配；频段法规。
11. **NRF24L01+** 接线：VCC→3V3，GND→GND，CE→GPIO，CSN→PA4（SPI1_NSS），SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），MISO→PA6（SPI1_MISO）；电平/上拉/供电约束：3.3V；VCC 并 10uF+100nF；逻辑 3.3V；注意：SPI 配置与重发；电源纹波导致通信失败；天线/频道；上电前用万用表核对 VCC-GND 不短路。
12. **SN65HVD230 CAN** — VCC→3.3V，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/L 总线；边界条件：3.3V 收发器；120Ω 终端；CANH/CANL 双绞线；易错点：STM32 bxCAN/FDCAN 引脚复用；波特率计算；bus-off 处理；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| DHT22/DHT11 | VCC→3V3/5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉 | 5V 供电输出 5V 需分压到 3.3V；3.3V 供电更安全 | 读间隔 ≥2s（DHT22）/1s（DHT11）；微秒级时序需关中断或定时器 |
| HC-SR04 | VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压到 3.3V GPIO | ECHO 5V 必须分压/电平转换到 3.3V（或选 3.3V 版本） | 输入捕获测脉宽；超时处理；测量间隔 |
| microSD 卡（SDIO/SPI） | VCC→3V3，GND→GND，CS/DAT3→PA4（SPI1_NSS），MOSI/CMD→PA7（SPI1_MOSI），MISO/DAT0→PA6（SPI1_MISO），SCK/CLK→PA5（SPI1_SCK） | 3.3V；SDIO 4-bit 需更多引脚与上拉；SPI 模式简单低速 | FATFS 挂载失败先查供电/卡格式；热插拔风险；DMA 与 512B 对齐 |
| 有源蜂鸣器/LED | GPIO→限流电阻/MOSFET→负载，GND→GND | GPIO 驱动能力 3.3V 数 mA；感性负载加续流二极管 | LED 串 330Ω–1kΩ；蜂鸣器用三极管/MOSFET；不要直接驱动大电流 |
| L298N / TB6612 电机驱动 | 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM→定时器 GPIO，电机电源独立 | 共地；TB6612 可用 3.3V 逻辑；电机大电流与噪声 | PWM 频率建议 1–20kHz；加减速斜坡；反电动势保护 |
| INA219 / ADS1115 | VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR） | 3.3V 逻辑；地址可配（INA219 0x40–0x4F；ADS1115 0x48–0x4B） | 输入共模/量程核算；高阻信号缓冲；上拉与总线电容 |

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
    // 备注：DHT22/DHT11；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：STM32F7 的「DHT22/DHT11」往往牵涉时钟、复用与电平三处约束，Nucleo-F767ZI 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：读间隔 ≥2s（DHT22）/1s（DHT11）；微秒级时序需关中断或定时器。
- 边界条件：ECHO 5V 必须分压/电平转换到 3.3V（或选 3.3V 版本）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F7 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32H7 时：先核对目标平台 Pin Definitions/设备树中与「DHT22/DHT11」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「DHT22/DHT11」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-stm32-f7-wiring-005](./r01-stm32-f7-wiring-005.md)

---

**上一篇**：[STM32F7 模块接线速查表：ESP8266/ESP-01 Wi-Fi（AT）（STM32F7](./r01-stm32-f7-wiring-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F7 模块接线速查表：I2C OLED SSD1306（STM32F746NGH6](./r01-stm32-f7-wiring-005.md)
