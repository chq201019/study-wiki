---
title: "STM32F3 模块接线速查表：WS2812B 灯带（Nucleo-F303RE）"
description: "STM32F3 模块接线速查表：WS2812B 灯带；适用 Nucleo-F303RE 与 STM32CubeF3 v1.11.5 / HAL v1.11.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F3 / Nucleo-F303RE / STM32CubeF3 v1.11.5 / HAL v1.11.x"
sources:
  - "ST RM0316 STM32F303xB/C/D/E/F/G Reference Manual Rev 10"
  - "ST DS9118 STM32F303Cx Datasheet Rev 9, Pin Definitions"
  - "ST STM32CubeF3 v1.11.5 HAL/LL Drivers Documentation"
  - "STM32F3 硬件设计指南与模块数据手册（2026-12 核验）"
---

# STM32F3 模块接线速查表：WS2812B 灯带（Nucleo-F303RE）

> **适用型号/版本**：STM32F3（代表型号：Nucleo-F303RE）｜ **SDK/工具链**：STM32CubeF3 v1.11.5 / HAL v1.11.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-F303RE（STM32F3）
- 芯片/内核：Cortex-M4F 72 MHz
- 存储/SDK 版本：32–512 KB Flash，8–80 KB SRAM；STM32CubeF3 v1.11.5 / HAL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/C/D/E/F/G Reference Manual Rev 10
- 表型/平台组：模块接线（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **WS2812B 灯带**：推荐接线 VDD→5V，GND→GND，DIN→GPIO/定时器 PWM+DMA；电气要求：5V 供电；数据电平 3.3V 可能需电平转换/74HCT245；大电流独立供电；施工提示：PWM+DMA 生成时序；电源 470uF；刷新期间关中断避免时序抖动。
2. **ESP8266/ESP-01 Wi-Fi（AT）** 接线：VCC→3.3V（≥300mA），GND→GND，TX→RX，RX→TX，EN→3.3V；电平/上拉/供电约束：3.3V 供电且电流大，不能接 5V；AT 串口 3.3V TTL；注意：启动电流大需 470uF；AT 固件波特率 115200；透传/协议限制；上电前用万用表核对 VCC-GND 不短路。
3. **继电器模块** — VCC→5V，GND→GND，IN→GPIO（低/高触发确认）；边界条件：线圈经三极管/光耦；STM32 GPIO 3.3V 可能无法直接驱动 5V 继电器模块；易错点：强电隔离/安规；感性负载加吸收；不要用 5V 容忍引脚直接灌电流；首次接线先只接电源与地，确认无发热再接入信号线。
4. **SN65HVD230 CAN**：推荐接线 VCC→3.3V，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/L 总线；电气要求：3.3V 收发器；120Ω 终端；CANH/CANL 双绞线；施工提示：STM32 bxCAN/FDCAN 引脚复用；波特率计算；bus-off 处理。
5. **HX711 称重** 接线：VCC→3.3/5V，GND→GND，DT→GPIO，SCK→GPIO；电平/上拉/供电约束：逻辑电平按模块供电；AVDD 噪声敏感；注意：用定时器/延时控制 SCK；去噪/校准；与电机电源隔离；上电前用万用表核对 VCC-GND 不短路。
6. **MAX485 RS485** — VCC→5V/3.3V（按型号），GND→GND，DI→TX，RO→RX，DE/RE→GPIO；边界条件：MAX485 5V 逻辑，STM32 3.3V 需电平转换或 MAX3485；差分 A/B 双绞线；易错点：DE/RE 切换时序；120Ω 终端；总线偏置/共地；首次接线先只接电源与地，确认无发热再接入信号线。
7. **SG90/MG996R 舵机**：推荐接线 5V 独立电源→红线，GND→棕线，信号→定时器 PWM GPIO；电气要求：堵转电流大，独立 5V 供电共地；信号 3.3V PWM；施工提示：TIM PWM 50Hz；注意定时器通道与引脚 AF 映射；电源跌落复位。
8. **I2C OLED SSD1306** 接线：VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；电平/上拉/供电约束：3.3V；4.7kΩ 上拉；地址 0x3C/0x3D；注意：HAL I2C 需要 pull-up；长线降速；用 HAL_I2C_IsDeviceReady 探测；上电前用万用表核对 VCC-GND 不短路。
9. **有源蜂鸣器/LED** — GPIO→限流电阻/MOSFET→负载，GND→GND；边界条件：GPIO 驱动能力 3.3V 数 mA；感性负载加续流二极管；易错点：LED 串 330Ω–1kΩ；蜂鸣器用三极管/MOSFET；不要直接驱动大电流；首次接线先只接电源与地，确认无发热再接入信号线。
10. **DHT22/DHT11**：推荐接线 VCC→3V3/5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉；电气要求：5V 供电输出 5V 需分压到 3.3V；3.3V 供电更安全；施工提示：读间隔 ≥2s（DHT22）/1s（DHT11）；微秒级时序需关中断或定时器。
11. **DS18B20** 接线：VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：3.3V；1-Wire 4.7kΩ 上拉；注意：单总线时序对微秒敏感；长线降速/屏蔽；多传感器地址扫描；上电前用万用表核对 VCC-GND 不短路。
12. **GPS NEO-6M** — VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO（可选）；边界条件：3.3V TTL UART；有源天线；易错点：UART 中断/DMA 接收 NMEA；波特率匹配；室内无定位；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| WS2812B 灯带 | VDD→5V，GND→GND，DIN→GPIO/定时器 PWM+DMA | 5V 供电；数据电平 3.3V 可能需电平转换/74HCT245；大电流独立供电 | PWM+DMA 生成时序；电源 470uF；刷新期间关中断避免时序抖动 |
| ESP8266/ESP-01 Wi-Fi（AT） | VCC→3.3V（≥300mA），GND→GND，TX→RX，RX→TX，EN→3.3V | 3.3V 供电且电流大，不能接 5V；AT 串口 3.3V TTL | 启动电流大需 470uF；AT 固件波特率 115200；透传/协议限制 |
| 继电器模块 | VCC→5V，GND→GND，IN→GPIO（低/高触发确认） | 线圈经三极管/光耦；STM32 GPIO 3.3V 可能无法直接驱动 5V 继电器模块 | 强电隔离/安规；感性负载加吸收；不要用 5V 容忍引脚直接灌电流 |
| SN65HVD230 CAN | VCC→3.3V，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/L 总线 | 3.3V 收发器；120Ω 终端；CANH/CANL 双绞线 | STM32 bxCAN/FDCAN 引脚复用；波特率计算；bus-off 处理 |
| HX711 称重 | VCC→3.3/5V，GND→GND，DT→GPIO，SCK→GPIO | 逻辑电平按模块供电；AVDD 噪声敏感 | 用定时器/延时控制 SCK；去噪/校准；与电机电源隔离 |
| MAX485 RS485 | VCC→5V/3.3V（按型号），GND→GND，DI→TX，RO→RX，DE/RE→GPIO | MAX485 5V 逻辑，STM32 3.3V 需电平转换或 MAX3485；差分 A/B 双绞线 | DE/RE 切换时序；120Ω 终端；总线偏置/共地 |

## 命令 / 代码片段

```c
/* STM32F3 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：WS2812B 灯带；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

本页聚焦 STM32F3 的「WS2812B 灯带」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Nucleo-F303RE 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：PWM+DMA 生成时序；电源 470uF；刷新期间关中断避免时序抖动。
- 边界条件：3.3V 供电且电流大，不能接 5V；AT 串口 3.3V TTL。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F3 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32H7 时：先核对目标平台 Pin Definitions/设备树中与「WS2812B 灯带」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「WS2812B 灯带」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0316 STM32F303xB/C/D/E/F/G Reference Manual Rev 10
- ST DS9118 STM32F303Cx Datasheet Rev 9, Pin Definitions
- ST STM32CubeF3 v1.11.5 HAL/LL Drivers Documentation
- STM32F3 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-stm32-f3-wiring-001](./r01-stm32-f3-wiring-001.md)

---

**上一篇**：[STM32F3 模块接线速查表：ESP8266/ESP-01 Wi-Fi（AT）（STM32F3](./r01-stm32-f3-wiring-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F4 API 对照速查表：外部中断（STM32F407VGT6）](./r01-stm32-f4-api-001.md)
