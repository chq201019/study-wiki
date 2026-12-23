---
title: "STM32U0/U5 模块接线速查表：SN65HVD230 CAN（STM32U083RCT6）"
description: "STM32U0/U5 模块接线速查表：SN65HVD230 CAN；适用 STM32U083RCT6 与 STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / STM32U083RCT6 / STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0"
sources:
  - "ST RM0456 STM32U575/585 Reference Manual Rev 5"
  - "ST RM0503 STM32U031 Reference Manual Rev 1 / Datasheet"
  - "ST STM32CubeU5 v1.7.0 HAL/LL Drivers Documentation"
  - "STM32U0/U5 硬件设计指南与模块数据手册（2026-12 核验）"
---

# STM32U0/U5 模块接线速查表：SN65HVD230 CAN（STM32U083RCT6）

> **适用型号/版本**：STM32U0/U5（代表型号：STM32U083RCT6）｜ **SDK/工具链**：STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32U083RCT6（STM32U0/U5）
- 芯片/内核：Cortex-M0+（U0）/ Cortex-M33（U5）160 MHz
- 存储/SDK 版本：32 KB–4 MB Flash，8–2.5 MB SRAM（按型号）；STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0
- 文档版本：ST RM0456 STM32U575/585 Reference Manual Rev 5
- 表型/平台组：模块接线（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SN65HVD230 CAN**：推荐接线 VCC→3.3V，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/L 总线；电气要求：3.3V 收发器；120Ω 终端；CANH/CANL 双绞线；施工提示：STM32 bxCAN/FDCAN 引脚复用；波特率计算；bus-off 处理。
2. **W25Q64 SPI Flash** 接线：VCC→3V3，GND→GND，CS→PA4（SPI1_NSS），CLK→PA5（SPI1_SCK），DI→PA7（SPI1_MOSI），DO→PA6（SPI1_MISO），WP/HOLD→3V3；电平/上拉/供电约束：3.3V 逻辑；CS 上拉 10k；去耦 100nF；注意：WP/HOLD 悬空易误写；QSPI 模式需正确配置；DMA 读取注意 Cache；上电前用万用表核对 VCC-GND 不短路。
3. **继电器模块** — VCC→5V，GND→GND，IN→GPIO（低/高触发确认）；边界条件：线圈经三极管/光耦；STM32 GPIO 3.3V 可能无法直接驱动 5V 继电器模块；易错点：强电隔离/安规；感性负载加吸收；不要用 5V 容忍引脚直接灌电流；首次接线先只接电源与地，确认无发热再接入信号线。
4. **WS2812B 灯带**：推荐接线 VDD→5V，GND→GND，DIN→GPIO/定时器 PWM+DMA；电气要求：5V 供电；数据电平 3.3V 可能需电平转换/74HCT245；大电流独立供电；施工提示：PWM+DMA 生成时序；电源 470uF；刷新期间关中断避免时序抖动。
5. **HC-SR04** 接线：VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压到 3.3V GPIO；电平/上拉/供电约束：ECHO 5V 必须分压/电平转换到 3.3V（或选 3.3V 版本）；注意：输入捕获测脉宽；超时处理；测量间隔；上电前用万用表核对 VCC-GND 不短路。
6. **MAX485 RS485** — VCC→5V/3.3V（按型号），GND→GND，DI→TX，RO→RX，DE/RE→GPIO；边界条件：MAX485 5V 逻辑，STM32 3.3V 需电平转换或 MAX3485；差分 A/B 双绞线；易错点：DE/RE 切换时序；120Ω 终端；总线偏置/共地；首次接线先只接电源与地，确认无发热再接入信号线。
7. **ESP8266/ESP-01 Wi-Fi（AT）**：推荐接线 VCC→3.3V（≥300mA），GND→GND，TX→RX，RX→TX，EN→3.3V；电气要求：3.3V 供电且电流大，不能接 5V；AT 串口 3.3V TTL；施工提示：启动电流大需 470uF；AT 固件波特率 115200；透传/协议限制。
8. **DHT22/DHT11** 接线：VCC→3V3/5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：5V 供电输出 5V 需分压到 3.3V；3.3V 供电更安全；注意：读间隔 ≥2s（DHT22）/1s（DHT11）；微秒级时序需关中断或定时器；上电前用万用表核对 VCC-GND 不短路。
9. **有源蜂鸣器/LED** — GPIO→限流电阻/MOSFET→负载，GND→GND；边界条件：GPIO 驱动能力 3.3V 数 mA；感性负载加续流二极管；易错点：LED 串 330Ω–1kΩ；蜂鸣器用三极管/MOSFET；不要直接驱动大电流；首次接线先只接电源与地，确认无发热再接入信号线。
10. **SX1278 LoRa**：推荐接线 VCC→3V3，GND→GND，NSS→PA4（SPI1_NSS），SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），MISO→PA6（SPI1_MISO），DIO0/RESET→GPIO；电气要求：3.3V；发射电流大，加储能电容；施工提示：SPI 寄存器配置；天线匹配；频段法规。
11. **GPS NEO-6M** 接线：VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO（可选）；电平/上拉/供电约束：3.3V TTL UART；有源天线；注意：UART 中断/DMA 接收 NMEA；波特率匹配；室内无定位；上电前用万用表核对 VCC-GND 不短路。
12. **ST7789 SPI TFT** — VCC→3V3，GND→GND，SCL→PA5（SPI1_SCK），SDA→PA7（SPI1_MOSI），CS→PA4（SPI1_NSS），DC/RST→GPIO，BL→3V3/PWM；边界条件：3.3V 逻辑；背光独立限流/PWM；易错点：SPI 时钟与 DMA 配置；不同分辨率初始化序列不同；中文字库占 Flash；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| SN65HVD230 CAN | VCC→3.3V，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/L 总线 | 3.3V 收发器；120Ω 终端；CANH/CANL 双绞线 | STM32 bxCAN/FDCAN 引脚复用；波特率计算；bus-off 处理 |
| W25Q64 SPI Flash | VCC→3V3，GND→GND，CS→PA4（SPI1_NSS），CLK→PA5（SPI1_SCK），DI→PA7（SPI1_MOSI），DO→PA6（SPI1_MISO），WP/HOLD→3V3 | 3.3V 逻辑；CS 上拉 10k；去耦 100nF | WP/HOLD 悬空易误写；QSPI 模式需正确配置；DMA 读取注意 Cache |
| 继电器模块 | VCC→5V，GND→GND，IN→GPIO（低/高触发确认） | 线圈经三极管/光耦；STM32 GPIO 3.3V 可能无法直接驱动 5V 继电器模块 | 强电隔离/安规；感性负载加吸收；不要用 5V 容忍引脚直接灌电流 |
| WS2812B 灯带 | VDD→5V，GND→GND，DIN→GPIO/定时器 PWM+DMA | 5V 供电；数据电平 3.3V 可能需电平转换/74HCT245；大电流独立供电 | PWM+DMA 生成时序；电源 470uF；刷新期间关中断避免时序抖动 |
| HC-SR04 | VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压到 3.3V GPIO | ECHO 5V 必须分压/电平转换到 3.3V（或选 3.3V 版本） | 输入捕获测脉宽；超时处理；测量间隔 |
| MAX485 RS485 | VCC→5V/3.3V（按型号），GND→GND，DI→TX，RO→RX，DE/RE→GPIO | MAX485 5V 逻辑，STM32 3.3V 需电平转换或 MAX3485；差分 A/B 双绞线 | DE/RE 切换时序；120Ω 终端；总线偏置/共地 |

## 命令 / 代码片段

```c
/* STM32U0/U5 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：SN65HVD230 CAN；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

用于 STM32U0/U5 项目评审时，可按「SN65HVD230 CAN」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 STM32U083RCT6 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：STM32 bxCAN/FDCAN 引脚复用；波特率计算；bus-off 处理。
- 边界条件：3.3V 逻辑；CS 上拉 10k；去耦 100nF。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32U0/U5 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32L4/L4+ 迁到 STM32U0/U5 时：先核对目标平台 Pin Definitions/设备树中与「SN65HVD230 CAN」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SN65HVD230 CAN」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0456 STM32U575/585 Reference Manual Rev 5
- ST RM0503 STM32U031 Reference Manual Rev 1 / Datasheet
- ST STM32CubeU5 v1.7.0 HAL/LL Drivers Documentation
- STM32U0/U5 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-stm32-u0-u5-wiring-003](./r01-stm32-u0-u5-wiring-003.md)

---

**上一篇**：[STM32U0/U5 模块接线速查表：HC-SR04（STM32U031C8T6](./r01-stm32-u0-u5-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32U0/U5 模块接线速查表：MAX485 RS485（STM32U575ZIT6](./r01-stm32-u0-u5-wiring-003.md)
