---
title: "STM32F4 模块接线速查表：旋转编码器/按键（STM32F407VGT6）"
description: "STM32F4 模块接线速查表：旋转编码器/按键；适用 STM32F407VGT6 与 STM32CubeF4 v1.28.0 / HAL v1.28.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / STM32F407VGT6 / STM32CubeF4 v1.28.0 / HAL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual Rev 19"
  - "ST DS8626 STM32F405xx/407xx Datasheet Rev 9, Pin Definitions"
  - "ST STM32CubeF4 v1.28.0 HAL/LL Drivers Documentation"
  - "STM32F4 硬件设计指南与模块数据手册（2026-12 核验）"
---

# STM32F4 模块接线速查表：旋转编码器/按键（STM32F407VGT6）

> **适用型号/版本**：STM32F4（代表型号：STM32F407VGT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.0 / HAL v1.28.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F407VGT6（STM32F4）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储/SDK 版本：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.0 / HAL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual Rev 19
- 表型/平台组：模块接线（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **旋转编码器/按键**：推荐接线 A/B/按键→GPIO + 上拉，公共端→GND；电气要求：机械抖动需硬件 RC 或软件消抖；3.3V 上拉；施工提示：EXTI 边沿+消抖；编码器正交解码可用 TIM encoder 模式。
2. **ST7789 SPI TFT** 接线：VCC→3V3，GND→GND，SCL→PA5（SPI1_SCK），SDA→PA7（SPI1_MOSI），CS→PA4（SPI1_NSS），DC/RST→GPIO，BL→3V3/PWM；电平/上拉/供电约束：3.3V 逻辑；背光独立限流/PWM；注意：SPI 时钟与 DMA 配置；不同分辨率初始化序列不同；中文字库占 Flash；上电前用万用表核对 VCC-GND 不短路。
3. **BME280/BMP280** — VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；边界条件：3.3V；地址 0x76/0x77；上拉 4.7kΩ；易错点：5V 模块的 I2C 上拉可能到 5V，接 STM32 前确认；用逻辑分析仪看电平；首次接线先只接电源与地，确认无发热再接入信号线。
4. **L298N / TB6612 电机驱动**：推荐接线逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM→定时器 GPIO，电机电源独立；电气要求：共地；TB6612 可用 3.3V 逻辑；电机大电流与噪声；施工提示：PWM 频率建议 1–20kHz；加减速斜坡；反电动势保护。
5. **microSD 卡（SDIO/SPI）** 接线：VCC→3V3，GND→GND，CS/DAT3→PA4（SPI1_NSS），MOSI/CMD→PA7（SPI1_MOSI），MISO/DAT0→PA6（SPI1_MISO），SCK/CLK→PA5（SPI1_SCK）；电平/上拉/供电约束：3.3V；SDIO 4-bit 需更多引脚与上拉；SPI 模式简单低速；注意：FATFS 挂载失败先查供电/卡格式；热插拔风险；DMA 与 512B 对齐；上电前用万用表核对 VCC-GND 不短路。
6. **MPU6050** — VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；INT→GPIO；边界条件：3.3V；地址 0x68/0x69；易错点：模块带 LDO 时供电 5V 但 I2C 可能 5V；STM32 非 FT 引脚不可接 5V；首次接线先只接电源与地，确认无发热再接入信号线。
7. **DS18B20**：推荐接线 VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；电气要求：3.3V；1-Wire 4.7kΩ 上拉；施工提示：单总线时序对微秒敏感；长线降速/屏蔽；多传感器地址扫描。
8. **有源蜂鸣器/LED** 接线：GPIO→限流电阻/MOSFET→负载，GND→GND；电平/上拉/供电约束：GPIO 驱动能力 3.3V 数 mA；感性负载加续流二极管；注意：LED 串 330Ω–1kΩ；蜂鸣器用三极管/MOSFET；不要直接驱动大电流；上电前用万用表核对 VCC-GND 不短路。
9. **HX711 称重** — VCC→3.3/5V，GND→GND，DT→GPIO，SCK→GPIO；边界条件：逻辑电平按模块供电；AVDD 噪声敏感；易错点：用定时器/延时控制 SCK；去噪/校准；与电机电源隔离；首次接线先只接电源与地，确认无发热再接入信号线。
10. **I2C OLED SSD1306**：推荐接线 VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；电气要求：3.3V；4.7kΩ 上拉；地址 0x3C/0x3D；施工提示：HAL I2C 需要 pull-up；长线降速；用 HAL_I2C_IsDeviceReady 探测。
11. **SX1278 LoRa** 接线：VCC→3V3，GND→GND，NSS→PA4（SPI1_NSS），SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），MISO→PA6（SPI1_MISO），DIO0/RESET→GPIO；电平/上拉/供电约束：3.3V；发射电流大，加储能电容；注意：SPI 寄存器配置；天线匹配；频段法规；上电前用万用表核对 VCC-GND 不短路。
12. **INA219 / ADS1115** — VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；边界条件：3.3V 逻辑；地址可配（INA219 0x40–0x4F；ADS1115 0x48–0x4B）；易错点：输入共模/量程核算；高阻信号缓冲；上拉与总线电容；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| 旋转编码器/按键 | A/B/按键→GPIO + 上拉，公共端→GND | 机械抖动需硬件 RC 或软件消抖；3.3V 上拉 | EXTI 边沿+消抖；编码器正交解码可用 TIM encoder 模式 |
| ST7789 SPI TFT | VCC→3V3，GND→GND，SCL→PA5（SPI1_SCK），SDA→PA7（SPI1_MOSI），CS→PA4（SPI1_NSS），DC/RST→GPIO，BL→3V3/PWM | 3.3V 逻辑；背光独立限流/PWM | SPI 时钟与 DMA 配置；不同分辨率初始化序列不同；中文字库占 Flash |
| BME280/BMP280 | VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR） | 3.3V；地址 0x76/0x77；上拉 4.7kΩ | 5V 模块的 I2C 上拉可能到 5V，接 STM32 前确认；用逻辑分析仪看电平 |
| L298N / TB6612 电机驱动 | 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM→定时器 GPIO，电机电源独立 | 共地；TB6612 可用 3.3V 逻辑；电机大电流与噪声 | PWM 频率建议 1–20kHz；加减速斜坡；反电动势保护 |
| microSD 卡（SDIO/SPI） | VCC→3V3，GND→GND，CS/DAT3→PA4（SPI1_NSS），MOSI/CMD→PA7（SPI1_MOSI），MISO/DAT0→PA6（SPI1_MISO），SCK/CLK→PA5（SPI1_SCK） | 3.3V；SDIO 4-bit 需更多引脚与上拉；SPI 模式简单低速 | FATFS 挂载失败先查供电/卡格式；热插拔风险；DMA 与 512B 对齐 |
| MPU6050 | VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；INT→GPIO | 3.3V；地址 0x68/0x69 | 模块带 LDO 时供电 5V 但 I2C 可能 5V；STM32 非 FT 引脚不可接 5V |

## 命令 / 代码片段

```c
/* STM32F4 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：旋转编码器/按键；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

把本表当作 STM32F4 的「旋转编码器/按键」检查单：硬件上先查 STM32F407VGT6 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：EXTI 边沿+消抖；编码器正交解码可用 TIM encoder 模式。
- 边界条件：3.3V 逻辑；背光独立限流/PWM。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「旋转编码器/按键」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「旋转编码器/按键」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual Rev 19
- ST DS8626 STM32F405xx/407xx Datasheet Rev 9, Pin Definitions
- ST STM32CubeF4 v1.28.0 HAL/LL Drivers Documentation
- STM32F4 硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-stm32-f4-wiring-002](./r01-stm32-f4-wiring-002.md)

---

**上一篇**：[STM32F4 工具链命令速查表：STM32CubeMX 生成（STM32F446RET6](./r01-stm32-f4-toolchain-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F4 模块接线速查表：BME280/BMP280（STM32F411CEU6 (Bla](./r01-stm32-f4-wiring-002.md)
