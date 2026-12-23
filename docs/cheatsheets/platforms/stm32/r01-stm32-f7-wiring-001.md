---
title: "STM32F7 模块接线速查表：SX1278 LoRa（STM32F746NGH6）"
description: "STM32F7 模块接线速查表：SX1278 LoRa；适用 STM32F746NGH6 与 STM32CubeF7 v1.17.2 / HAL v1.17.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / STM32F746NGH6 / STM32CubeF7 v1.17.2 / HAL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual Rev 5"
  - "ST DS10913 STM32F765xx/767xx/769xx Datasheet Rev 6, Pin Definitions"
  - "ST STM32CubeF7 v1.17.2 HAL/LL Drivers Documentation"
  - "STM32F7 硬件设计指南与模块数据手册（2026-12 核验）"
---

# STM32F7 模块接线速查表：SX1278 LoRa（STM32F746NGH6）

> **适用型号/版本**：STM32F7（代表型号：STM32F746NGH6）｜ **SDK/工具链**：STM32CubeF7 v1.17.2 / HAL v1.17.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F746NGH6（STM32F7）
- 芯片/内核：Cortex-M7 216 MHz（含 ART 加速器与 I/D Cache）
- 存储/SDK 版本：512 KB–2 MB Flash，256–512 KB SRAM；STM32CubeF7 v1.17.2 / HAL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual Rev 5
- 表型/平台组：模块接线（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SX1278 LoRa**：推荐接线 VCC→3V3，GND→GND，NSS→PA4（SPI1_NSS），SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），MISO→PA6（SPI1_MISO），DIO0/RESET→GPIO；电气要求：3.3V；发射电流大，加储能电容；施工提示：SPI 寄存器配置；天线匹配；频段法规。
2. **旋转编码器/按键** 接线：A/B/按键→GPIO + 上拉，公共端→GND；电平/上拉/供电约束：机械抖动需硬件 RC 或软件消抖；3.3V 上拉；注意：EXTI 边沿+消抖；编码器正交解码可用 TIM encoder 模式；上电前用万用表核对 VCC-GND 不短路。
3. **DS18B20** — VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；边界条件：3.3V；1-Wire 4.7kΩ 上拉；易错点：单总线时序对微秒敏感；长线降速/屏蔽；多传感器地址扫描；首次接线先只接电源与地，确认无发热再接入信号线。
4. **GPS NEO-6M**：推荐接线 VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO（可选）；电气要求：3.3V TTL UART；有源天线；施工提示：UART 中断/DMA 接收 NMEA；波特率匹配；室内无定位。
5. **SG90/MG996R 舵机** 接线：5V 独立电源→红线，GND→棕线，信号→定时器 PWM GPIO；电平/上拉/供电约束：堵转电流大，独立 5V 供电共地；信号 3.3V PWM；注意：TIM PWM 50Hz；注意定时器通道与引脚 AF 映射；电源跌落复位；上电前用万用表核对 VCC-GND 不短路。
6. **ST7789 SPI TFT** — VCC→3V3，GND→GND，SCL→PA5（SPI1_SCK），SDA→PA7（SPI1_MOSI），CS→PA4（SPI1_NSS），DC/RST→GPIO，BL→3V3/PWM；边界条件：3.3V 逻辑；背光独立限流/PWM；易错点：SPI 时钟与 DMA 配置；不同分辨率初始化序列不同；中文字库占 Flash；首次接线先只接电源与地，确认无发热再接入信号线。
7. **NRF24L01+**：推荐接线 VCC→3V3，GND→GND，CE→GPIO，CSN→PA4（SPI1_NSS），SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），MISO→PA6（SPI1_MISO）；电气要求：3.3V；VCC 并 10uF+100nF；逻辑 3.3V；施工提示：SPI 配置与重发；电源纹波导致通信失败；天线/频道。
8. **DHT22/DHT11** 接线：VCC→3V3/5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：5V 供电输出 5V 需分压到 3.3V；3.3V 供电更安全；注意：读间隔 ≥2s（DHT22）/1s（DHT11）；微秒级时序需关中断或定时器；上电前用万用表核对 VCC-GND 不短路。
9. **W25Q64 SPI Flash** — VCC→3V3，GND→GND，CS→PA4（SPI1_NSS），CLK→PA5（SPI1_SCK），DI→PA7（SPI1_MOSI），DO→PA6（SPI1_MISO），WP/HOLD→3V3；边界条件：3.3V 逻辑；CS 上拉 10k；去耦 100nF；易错点：WP/HOLD 悬空易误写；QSPI 模式需正确配置；DMA 读取注意 Cache；首次接线先只接电源与地，确认无发热再接入信号线。
10. **MAX485 RS485**：推荐接线 VCC→5V/3.3V（按型号），GND→GND，DI→TX，RO→RX，DE/RE→GPIO；电气要求：MAX485 5V 逻辑，STM32 3.3V 需电平转换或 MAX3485；差分 A/B 双绞线；施工提示：DE/RE 切换时序；120Ω 终端；总线偏置/共地。
11. **HC-SR04** 接线：VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压到 3.3V GPIO；电平/上拉/供电约束：ECHO 5V 必须分压/电平转换到 3.3V（或选 3.3V 版本）；注意：输入捕获测脉宽；超时处理；测量间隔；上电前用万用表核对 VCC-GND 不短路。
12. **L298N / TB6612 电机驱动** — 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM→定时器 GPIO，电机电源独立；边界条件：共地；TB6612 可用 3.3V 逻辑；电机大电流与噪声；易错点：PWM 频率建议 1–20kHz；加减速斜坡；反电动势保护；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| SX1278 LoRa | VCC→3V3，GND→GND，NSS→PA4（SPI1_NSS），SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），MISO→PA6（SPI1_MISO），DIO0/RESET→GPIO | 3.3V；发射电流大，加储能电容 | SPI 寄存器配置；天线匹配；频段法规 |
| 旋转编码器/按键 | A/B/按键→GPIO + 上拉，公共端→GND | 机械抖动需硬件 RC 或软件消抖；3.3V 上拉 | EXTI 边沿+消抖；编码器正交解码可用 TIM encoder 模式 |
| DS18B20 | VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉 | 3.3V；1-Wire 4.7kΩ 上拉 | 单总线时序对微秒敏感；长线降速/屏蔽；多传感器地址扫描 |
| GPS NEO-6M | VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO（可选） | 3.3V TTL UART；有源天线 | UART 中断/DMA 接收 NMEA；波特率匹配；室内无定位 |
| SG90/MG996R 舵机 | 5V 独立电源→红线，GND→棕线，信号→定时器 PWM GPIO | 堵转电流大，独立 5V 供电共地；信号 3.3V PWM | TIM PWM 50Hz；注意定时器通道与引脚 AF 映射；电源跌落复位 |
| ST7789 SPI TFT | VCC→3V3，GND→GND，SCL→PA5（SPI1_SCK），SDA→PA7（SPI1_MOSI），CS→PA4（SPI1_NSS），DC/RST→GPIO，BL→3V3/PWM | 3.3V 逻辑；背光独立限流/PWM | SPI 时钟与 DMA 配置；不同分辨率初始化序列不同；中文字库占 Flash |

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
    // 备注：SX1278 LoRa；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

用于 STM32F7 项目评审时，可按「SX1278 LoRa」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 STM32F746NGH6 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：SPI 寄存器配置；天线匹配；频段法规。
- 边界条件：机械抖动需硬件 RC 或软件消抖；3.3V 上拉。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F7 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「SX1278 LoRa」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SX1278 LoRa」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-stm32-f7-wiring-003](./r01-stm32-f7-wiring-003.md)

---

**上一篇**：[STM32F7 工具链命令速查表：pyocd 烧录（STM32F767ZIT6](./r01-stm32-f7-toolchain-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F7 模块接线速查表：ST7789 SPI TFT（STM32F767ZIT6 · R](./r01-stm32-f7-wiring-002.md)
