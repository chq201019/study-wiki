---
title: "STM32L1 模块接线速查表：MAX485 RS485（Nucleo-L152RE）"
description: "STM32L1 模块接线速查表：MAX485 RS485；适用 Nucleo-L152RE 与 STM32CubeL1 v1.10.4 / HAL v1.10.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L1 / Nucleo-L152RE / STM32CubeL1 v1.10.4 / HAL v1.10.x"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual Rev 16"
  - "ST DS8927 STM32L151xx/152xx Datasheet Rev 12, Pin Definitions"
  - "ST STM32CubeL1 v1.10.4 HAL/LL Drivers Documentation"
  - "STM32L1 硬件设计指南与模块数据手册（2026-12 核验）"
---

# STM32L1 模块接线速查表：MAX485 RS485（Nucleo-L152RE）

> **适用型号/版本**：STM32L1（代表型号：Nucleo-L152RE）｜ **SDK/工具链**：STM32CubeL1 v1.10.4 / HAL v1.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-L152RE（STM32L1）
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储/SDK 版本：64–512 KB Flash，16–80 KB SRAM；STM32CubeL1 v1.10.4 / HAL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual Rev 16
- 表型/平台组：模块接线（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **MAX485 RS485**：推荐接线 VCC→5V/3.3V（按型号），GND→GND，DI→TX，RO→RX，DE/RE→GPIO；电气要求：MAX485 5V 逻辑，STM32 3.3V 需电平转换或 MAX3485；差分 A/B 双绞线；施工提示：DE/RE 切换时序；120Ω 终端；总线偏置/共地。
2. **I2C OLED SSD1306** 接线：VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；电平/上拉/供电约束：3.3V；4.7kΩ 上拉；地址 0x3C/0x3D；注意：HAL I2C 需要 pull-up；长线降速；用 HAL_I2C_IsDeviceReady 探测；上电前用万用表核对 VCC-GND 不短路。
3. **HX711 称重** — VCC→3.3/5V，GND→GND，DT→GPIO，SCK→GPIO；边界条件：逻辑电平按模块供电；AVDD 噪声敏感；易错点：用定时器/延时控制 SCK；去噪/校准；与电机电源隔离；首次接线先只接电源与地，确认无发热再接入信号线。
4. **继电器模块**：推荐接线 VCC→5V，GND→GND，IN→GPIO（低/高触发确认）；电气要求：线圈经三极管/光耦；STM32 GPIO 3.3V 可能无法直接驱动 5V 继电器模块；施工提示：强电隔离/安规；感性负载加吸收；不要用 5V 容忍引脚直接灌电流。
5. **SX1278 LoRa** 接线：VCC→3V3，GND→GND，NSS→PA4（SPI1_NSS），SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），MISO→PA6（SPI1_MISO），DIO0/RESET→GPIO；电平/上拉/供电约束：3.3V；发射电流大，加储能电容；注意：SPI 寄存器配置；天线匹配；频段法规；上电前用万用表核对 VCC-GND 不短路。
6. **L298N / TB6612 电机驱动** — 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM→定时器 GPIO，电机电源独立；边界条件：共地；TB6612 可用 3.3V 逻辑；电机大电流与噪声；易错点：PWM 频率建议 1–20kHz；加减速斜坡；反电动势保护；首次接线先只接电源与地，确认无发热再接入信号线。
7. **INA219 / ADS1115**：推荐接线 VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；电气要求：3.3V 逻辑；地址可配（INA219 0x40–0x4F；ADS1115 0x48–0x4B）；施工提示：输入共模/量程核算；高阻信号缓冲；上拉与总线电容。
8. **DHT22/DHT11** 接线：VCC→3V3/5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：5V 供电输出 5V 需分压到 3.3V；3.3V 供电更安全；注意：读间隔 ≥2s（DHT22）/1s（DHT11）；微秒级时序需关中断或定时器；上电前用万用表核对 VCC-GND 不短路。
9. **BME280/BMP280** — VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；边界条件：3.3V；地址 0x76/0x77；上拉 4.7kΩ；易错点：5V 模块的 I2C 上拉可能到 5V，接 STM32 前确认；用逻辑分析仪看电平；首次接线先只接电源与地，确认无发热再接入信号线。
10. **有源蜂鸣器/LED**：推荐接线 GPIO→限流电阻/MOSFET→负载，GND→GND；电气要求：GPIO 驱动能力 3.3V 数 mA；感性负载加续流二极管；施工提示：LED 串 330Ω–1kΩ；蜂鸣器用三极管/MOSFET；不要直接驱动大电流。
11. **SN65HVD230 CAN** 接线：VCC→3.3V，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/L 总线；电平/上拉/供电约束：3.3V 收发器；120Ω 终端；CANH/CANL 双绞线；注意：STM32 bxCAN/FDCAN 引脚复用；波特率计算；bus-off 处理；上电前用万用表核对 VCC-GND 不短路。
12. **ILI9341 SPI TFT** — VCC→3V3，GND→GND，SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），CS→PA4（SPI1_NSS），DC/RST→GPIO；边界条件：3.3V；部分模块 5V 兼容但逻辑可能 5V；易错点：FSMC 并口可提速（大容量 STM32）；SPI 模式注意片选时序；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| MAX485 RS485 | VCC→5V/3.3V（按型号），GND→GND，DI→TX，RO→RX，DE/RE→GPIO | MAX485 5V 逻辑，STM32 3.3V 需电平转换或 MAX3485；差分 A/B 双绞线 | DE/RE 切换时序；120Ω 终端；总线偏置/共地 |
| I2C OLED SSD1306 | VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR） | 3.3V；4.7kΩ 上拉；地址 0x3C/0x3D | HAL I2C 需要 pull-up；长线降速；用 HAL_I2C_IsDeviceReady 探测 |
| HX711 称重 | VCC→3.3/5V，GND→GND，DT→GPIO，SCK→GPIO | 逻辑电平按模块供电；AVDD 噪声敏感 | 用定时器/延时控制 SCK；去噪/校准；与电机电源隔离 |
| 继电器模块 | VCC→5V，GND→GND，IN→GPIO（低/高触发确认） | 线圈经三极管/光耦；STM32 GPIO 3.3V 可能无法直接驱动 5V 继电器模块 | 强电隔离/安规；感性负载加吸收；不要用 5V 容忍引脚直接灌电流 |
| SX1278 LoRa | VCC→3V3，GND→GND，NSS→PA4（SPI1_NSS），SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），MISO→PA6（SPI1_MISO），DIO0/RESET→GPIO | 3.3V；发射电流大，加储能电容 | SPI 寄存器配置；天线匹配；频段法规 |
| L298N / TB6612 电机驱动 | 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM→定时器 GPIO，电机电源独立 | 共地；TB6612 可用 3.3V 逻辑；电机大电流与噪声 | PWM 频率建议 1–20kHz；加减速斜坡；反电动势保护 |

## 命令 / 代码片段

```c
/* STM32L1 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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

把本表与相邻的引脚映射/外设/错误码表配合使用：STM32L1 的「MAX485 RS485」往往牵涉时钟、复用与电平三处约束，Nucleo-L152RE 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：DE/RE 切换时序；120Ω 终端；总线偏置/共地。
- 边界条件：3.3V；4.7kΩ 上拉；地址 0x3C/0x3D。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32L1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32H7 时：先核对目标平台 Pin Definitions/设备树中与「MAX485 RS485」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「MAX485 RS485」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual Rev 16
- ST DS8927 STM32L151xx/152xx Datasheet Rev 12, Pin Definitions
- ST STM32CubeL1 v1.10.4 HAL/LL Drivers Documentation
- STM32L1 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-stm32-l1-wiring-003](./r01-stm32-l1-wiring-003.md)

---

**上一篇**：[STM32L1 模块接线速查表：SG90/MG996R 舵机（STM32L162ZET6 · R](./r01-stm32-l1-wiring-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L4/L4+ API 对照速查表：PWM 输出（STM32L432KC](./r01-stm32-l4-api-001.md)
