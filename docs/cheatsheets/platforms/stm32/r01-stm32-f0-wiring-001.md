---
title: "STM32F0 模块接线速查表：DS18B20（STM32F030F4P6）"
description: "STM32F0 模块接线速查表：DS18B20；适用 STM32F030F4P6 与 STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F0 / STM32F030F4P6 / STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x"
sources:
  - "ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual Rev 4, RCC/GPIO/USART"
  - "ST DS9773 STM32F030x4/x6/x8/xC Datasheet Rev 7, Pin Definitions"
  - "ST STM32CubeF0 v1.11.5 HAL/LL Drivers Documentation"
  - "STM32F0 硬件设计指南与模块数据手册（2026-12 核验）"
---

# STM32F0 模块接线速查表：DS18B20（STM32F030F4P6）

> **适用型号/版本**：STM32F0（代表型号：STM32F030F4P6）｜ **SDK/工具链**：STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F030F4P6（STM32F0）
- 芯片/内核：Cortex-M0 48 MHz
- 存储/SDK 版本：16–256 KB Flash，4–32 KB SRAM（按型号）；STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x
- 文档版本：ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual Rev 4, RCC/GPIO/USART
- 表型/平台组：模块接线（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **DS18B20**：推荐接线 VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；电气要求：3.3V；1-Wire 4.7kΩ 上拉；施工提示：单总线时序对微秒敏感；长线降速/屏蔽；多传感器地址扫描。
2. **ESP8266/ESP-01 Wi-Fi（AT）** 接线：VCC→3.3V（≥300mA），GND→GND，TX→RX，RX→TX，EN→3.3V；电平/上拉/供电约束：3.3V 供电且电流大，不能接 5V；AT 串口 3.3V TTL；注意：启动电流大需 470uF；AT 固件波特率 115200；透传/协议限制；上电前用万用表核对 VCC-GND 不短路。
3. **ST7789 SPI TFT** — VCC→3V3，GND→GND，SCL→PA5（SPI1_SCK），SDA→PA7（SPI1_MOSI），CS→PA4（SPI1_NSS），DC/RST→GPIO，BL→3V3/PWM；边界条件：3.3V 逻辑；背光独立限流/PWM；易错点：SPI 时钟与 DMA 配置；不同分辨率初始化序列不同；中文字库占 Flash；首次接线先只接电源与地，确认无发热再接入信号线。
4. **SN65HVD230 CAN**：推荐接线 VCC→3.3V，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/L 总线；电气要求：3.3V 收发器；120Ω 终端；CANH/CANL 双绞线；施工提示：STM32 bxCAN/FDCAN 引脚复用；波特率计算；bus-off 处理。
5. **ILI9341 SPI TFT** 接线：VCC→3V3，GND→GND，SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），CS→PA4（SPI1_NSS），DC/RST→GPIO；电平/上拉/供电约束：3.3V；部分模块 5V 兼容但逻辑可能 5V；注意：FSMC 并口可提速（大容量 STM32）；SPI 模式注意片选时序；上电前用万用表核对 VCC-GND 不短路。
6. **有源蜂鸣器/LED** — GPIO→限流电阻/MOSFET→负载，GND→GND；边界条件：GPIO 驱动能力 3.3V 数 mA；感性负载加续流二极管；易错点：LED 串 330Ω–1kΩ；蜂鸣器用三极管/MOSFET；不要直接驱动大电流；首次接线先只接电源与地，确认无发热再接入信号线。
7. **SG90/MG996R 舵机**：推荐接线 5V 独立电源→红线，GND→棕线，信号→定时器 PWM GPIO；电气要求：堵转电流大，独立 5V 供电共地；信号 3.3V PWM；施工提示：TIM PWM 50Hz；注意定时器通道与引脚 AF 映射；电源跌落复位。
8. **继电器模块** 接线：VCC→5V，GND→GND，IN→GPIO（低/高触发确认）；电平/上拉/供电约束：线圈经三极管/光耦；STM32 GPIO 3.3V 可能无法直接驱动 5V 继电器模块；注意：强电隔离/安规；感性负载加吸收；不要用 5V 容忍引脚直接灌电流；上电前用万用表核对 VCC-GND 不短路。
9. **W25Q64 SPI Flash** — VCC→3V3，GND→GND，CS→PA4（SPI1_NSS），CLK→PA5（SPI1_SCK），DI→PA7（SPI1_MOSI），DO→PA6（SPI1_MISO），WP/HOLD→3V3；边界条件：3.3V 逻辑；CS 上拉 10k；去耦 100nF；易错点：WP/HOLD 悬空易误写；QSPI 模式需正确配置；DMA 读取注意 Cache；首次接线先只接电源与地，确认无发热再接入信号线。
10. **NRF24L01+**：推荐接线 VCC→3V3，GND→GND，CE→GPIO，CSN→PA4（SPI1_NSS），SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），MISO→PA6（SPI1_MISO）；电气要求：3.3V；VCC 并 10uF+100nF；逻辑 3.3V；施工提示：SPI 配置与重发；电源纹波导致通信失败；天线/频道。
11. **microSD 卡（SDIO/SPI）** 接线：VCC→3V3，GND→GND，CS/DAT3→PA4（SPI1_NSS），MOSI/CMD→PA7（SPI1_MOSI），MISO/DAT0→PA6（SPI1_MISO），SCK/CLK→PA5（SPI1_SCK）；电平/上拉/供电约束：3.3V；SDIO 4-bit 需更多引脚与上拉；SPI 模式简单低速；注意：FATFS 挂载失败先查供电/卡格式；热插拔风险；DMA 与 512B 对齐；上电前用万用表核对 VCC-GND 不短路。
12. **GPS NEO-6M** — VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO（可选）；边界条件：3.3V TTL UART；有源天线；易错点：UART 中断/DMA 接收 NMEA；波特率匹配；室内无定位；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| DS18B20 | VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉 | 3.3V；1-Wire 4.7kΩ 上拉 | 单总线时序对微秒敏感；长线降速/屏蔽；多传感器地址扫描 |
| ESP8266/ESP-01 Wi-Fi（AT） | VCC→3.3V（≥300mA），GND→GND，TX→RX，RX→TX，EN→3.3V | 3.3V 供电且电流大，不能接 5V；AT 串口 3.3V TTL | 启动电流大需 470uF；AT 固件波特率 115200；透传/协议限制 |
| ST7789 SPI TFT | VCC→3V3，GND→GND，SCL→PA5（SPI1_SCK），SDA→PA7（SPI1_MOSI），CS→PA4（SPI1_NSS），DC/RST→GPIO，BL→3V3/PWM | 3.3V 逻辑；背光独立限流/PWM | SPI 时钟与 DMA 配置；不同分辨率初始化序列不同；中文字库占 Flash |
| SN65HVD230 CAN | VCC→3.3V，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/L 总线 | 3.3V 收发器；120Ω 终端；CANH/CANL 双绞线 | STM32 bxCAN/FDCAN 引脚复用；波特率计算；bus-off 处理 |
| ILI9341 SPI TFT | VCC→3V3，GND→GND，SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），CS→PA4（SPI1_NSS），DC/RST→GPIO | 3.3V；部分模块 5V 兼容但逻辑可能 5V | FSMC 并口可提速（大容量 STM32）；SPI 模式注意片选时序 |
| 有源蜂鸣器/LED | GPIO→限流电阻/MOSFET→负载，GND→GND | GPIO 驱动能力 3.3V 数 mA；感性负载加续流二极管 | LED 串 330Ω–1kΩ；蜂鸣器用三极管/MOSFET；不要直接驱动大电流 |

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
    // 备注：DS18B20；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

排查 STM32F0 的「DS18B20」问题时，先对照本表确认 STM32F030F4P6 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：单总线时序对微秒敏感；长线降速/屏蔽；多传感器地址扫描。
- 边界条件：3.3V 供电且电流大，不能接 5V；AT 串口 3.3V TTL。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F0 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「DS18B20」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「DS18B20」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-stm32-f0-wiring-004](./r01-stm32-f0-wiring-004.md)

---

**上一篇**：[STM32F0 工具链命令速查表：工具链版本（STM32F030F4P6）](./r01-stm32-f0-toolchain-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F0 模块接线速查表：ST7789 SPI TFT（STM32F072C8T6 · R](./r01-stm32-f0-wiring-002.md)
