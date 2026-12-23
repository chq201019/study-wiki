---
title: "STM32G4 模块接线速查表：MAX485 RS485（Nucleo-G474RE）"
description: "STM32G4 模块接线速查表：MAX485 RS485；适用 Nucleo-G474RE 与 STM32CubeG4 v1.6.0 / HAL v1.6.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / Nucleo-G474RE / STM32CubeG4 v1.6.0 / HAL v1.6.x"
sources:
  - "ST RM0440 STM32G43x/44x/47x/48x/49x Reference Manual Rev 7"
  - "ST DS12295 STM32G431x6/x8/xB Datasheet Rev 5, Pin Definitions"
  - "ST STM32CubeG4 v1.6.0 HAL/LL Drivers Documentation"
  - "STM32G4 硬件设计指南与模块数据手册（2026-12 核验）"
---

# STM32G4 模块接线速查表：MAX485 RS485（Nucleo-G474RE）

> **适用型号/版本**：STM32G4（代表型号：Nucleo-G474RE）｜ **SDK/工具链**：STM32CubeG4 v1.6.0 / HAL v1.6.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-G474RE（STM32G4）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/HRTIM）
- 存储/SDK 版本：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.0 / HAL v1.6.x
- 文档版本：ST RM0440 STM32G43x/44x/47x/48x/49x Reference Manual Rev 7
- 表型/平台组：模块接线（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **MAX485 RS485**：推荐接线 VCC→5V/3.3V（按型号），GND→GND，DI→TX，RO→RX，DE/RE→GPIO；电气要求：MAX485 5V 逻辑，STM32 3.3V 需电平转换或 MAX3485；差分 A/B 双绞线；施工提示：DE/RE 切换时序；120Ω 终端；总线偏置/共地。
2. **SG90/MG996R 舵机** 接线：5V 独立电源→红线，GND→棕线，信号→定时器 PWM GPIO；电平/上拉/供电约束：堵转电流大，独立 5V 供电共地；信号 3.3V PWM；注意：TIM PWM 50Hz；注意定时器通道与引脚 AF 映射；电源跌落复位；上电前用万用表核对 VCC-GND 不短路。
3. **DS18B20** — VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；边界条件：3.3V；1-Wire 4.7kΩ 上拉；易错点：单总线时序对微秒敏感；长线降速/屏蔽；多传感器地址扫描；首次接线先只接电源与地，确认无发热再接入信号线。
4. **HC-SR04**：推荐接线 VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压到 3.3V GPIO；电气要求：ECHO 5V 必须分压/电平转换到 3.3V（或选 3.3V 版本）；施工提示：输入捕获测脉宽；超时处理；测量间隔。
5. **WS2812B 灯带** 接线：VDD→5V，GND→GND，DIN→GPIO/定时器 PWM+DMA；电平/上拉/供电约束：5V 供电；数据电平 3.3V 可能需电平转换/74HCT245；大电流独立供电；注意：PWM+DMA 生成时序；电源 470uF；刷新期间关中断避免时序抖动；上电前用万用表核对 VCC-GND 不短路。
6. **GPS NEO-6M** — VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO（可选）；边界条件：3.3V TTL UART；有源天线；易错点：UART 中断/DMA 接收 NMEA；波特率匹配；室内无定位；首次接线先只接电源与地，确认无发热再接入信号线。
7. **ST7789 SPI TFT**：推荐接线 VCC→3V3，GND→GND，SCL→PA5（SPI1_SCK），SDA→PA7（SPI1_MOSI），CS→PA4（SPI1_NSS），DC/RST→GPIO，BL→3V3/PWM；电气要求：3.3V 逻辑；背光独立限流/PWM；施工提示：SPI 时钟与 DMA 配置；不同分辨率初始化序列不同；中文字库占 Flash。
8. **microSD 卡（SDIO/SPI）** 接线：VCC→3V3，GND→GND，CS/DAT3→PA4（SPI1_NSS），MOSI/CMD→PA7（SPI1_MOSI），MISO/DAT0→PA6（SPI1_MISO），SCK/CLK→PA5（SPI1_SCK）；电平/上拉/供电约束：3.3V；SDIO 4-bit 需更多引脚与上拉；SPI 模式简单低速；注意：FATFS 挂载失败先查供电/卡格式；热插拔风险；DMA 与 512B 对齐；上电前用万用表核对 VCC-GND 不短路。
9. **SX1278 LoRa** — VCC→3V3，GND→GND，NSS→PA4（SPI1_NSS），SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），MISO→PA6（SPI1_MISO），DIO0/RESET→GPIO；边界条件：3.3V；发射电流大，加储能电容；易错点：SPI 寄存器配置；天线匹配；频段法规；首次接线先只接电源与地，确认无发热再接入信号线。
10. **DHT22/DHT11**：推荐接线 VCC→3V3/5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉；电气要求：5V 供电输出 5V 需分压到 3.3V；3.3V 供电更安全；施工提示：读间隔 ≥2s（DHT22）/1s（DHT11）；微秒级时序需关中断或定时器。
11. **NRF24L01+** 接线：VCC→3V3，GND→GND，CE→GPIO，CSN→PA4（SPI1_NSS），SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），MISO→PA6（SPI1_MISO）；电平/上拉/供电约束：3.3V；VCC 并 10uF+100nF；逻辑 3.3V；注意：SPI 配置与重发；电源纹波导致通信失败；天线/频道；上电前用万用表核对 VCC-GND 不短路。
12. **有源蜂鸣器/LED** — GPIO→限流电阻/MOSFET→负载，GND→GND；边界条件：GPIO 驱动能力 3.3V 数 mA；感性负载加续流二极管；易错点：LED 串 330Ω–1kΩ；蜂鸣器用三极管/MOSFET；不要直接驱动大电流；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| MAX485 RS485 | VCC→5V/3.3V（按型号），GND→GND，DI→TX，RO→RX，DE/RE→GPIO | MAX485 5V 逻辑，STM32 3.3V 需电平转换或 MAX3485；差分 A/B 双绞线 | DE/RE 切换时序；120Ω 终端；总线偏置/共地 |
| SG90/MG996R 舵机 | 5V 独立电源→红线，GND→棕线，信号→定时器 PWM GPIO | 堵转电流大，独立 5V 供电共地；信号 3.3V PWM | TIM PWM 50Hz；注意定时器通道与引脚 AF 映射；电源跌落复位 |
| DS18B20 | VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉 | 3.3V；1-Wire 4.7kΩ 上拉 | 单总线时序对微秒敏感；长线降速/屏蔽；多传感器地址扫描 |
| HC-SR04 | VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压到 3.3V GPIO | ECHO 5V 必须分压/电平转换到 3.3V（或选 3.3V 版本） | 输入捕获测脉宽；超时处理；测量间隔 |
| WS2812B 灯带 | VDD→5V，GND→GND，DIN→GPIO/定时器 PWM+DMA | 5V 供电；数据电平 3.3V 可能需电平转换/74HCT245；大电流独立供电 | PWM+DMA 生成时序；电源 470uF；刷新期间关中断避免时序抖动 |
| GPS NEO-6M | VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO（可选） | 3.3V TTL UART；有源天线 | UART 中断/DMA 接收 NMEA；波特率匹配；室内无定位 |

## 命令 / 代码片段

```c
/* STM32G4 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：MAX485 RS485；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

排查 STM32G4 的「MAX485 RS485」问题时，先对照本表确认 Nucleo-G474RE 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：DE/RE 切换时序；120Ω 终端；总线偏置/共地。
- 边界条件：堵转电流大，独立 5V 供电共地；信号 3.3V PWM。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32G4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32G4 时：先核对目标平台 Pin Definitions/设备树中与「MAX485 RS485」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「MAX485 RS485」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0440 STM32G43x/44x/47x/48x/49x Reference Manual Rev 7
- ST DS12295 STM32G431x6/x8/xB Datasheet Rev 5, Pin Definitions
- ST STM32CubeG4 v1.6.0 HAL/LL Drivers Documentation
- STM32G4 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-stm32-g4-wiring-002](./r01-stm32-g4-wiring-002.md)

---

**上一篇**：[STM32G4 模块接线速查表：GPS NEO-6M（STM32G491RE](./r01-stm32-g4-wiring-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G4 模块接线速查表：ESP8266/ESP-01 Wi-Fi（AT）（STM32G4](./r01-stm32-g4-wiring-005.md)
