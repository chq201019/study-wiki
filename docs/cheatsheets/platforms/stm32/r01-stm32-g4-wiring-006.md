---
title: "STM32G4 模块接线速查表：旋转编码器/按键（STM32G474RET6）"
description: "STM32G4 模块接线速查表：旋转编码器/按键；适用 STM32G474RET6 与 STM32CubeG4 v1.6.0 / HAL v1.6.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / STM32G474RET6 / STM32CubeG4 v1.6.0 / HAL v1.6.x"
sources:
  - "ST RM0440 STM32G43x/44x/47x/48x/49x Reference Manual Rev 7"
  - "ST DS12295 STM32G431x6/x8/xB Datasheet Rev 5, Pin Definitions"
  - "ST STM32CubeG4 v1.6.0 HAL/LL Drivers Documentation"
  - "STM32G4 硬件设计指南与模块数据手册（2026-12 核验）"
---

# STM32G4 模块接线速查表：旋转编码器/按键（STM32G474RET6）

> **适用型号/版本**：STM32G4（代表型号：STM32G474RET6）｜ **SDK/工具链**：STM32CubeG4 v1.6.0 / HAL v1.6.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32G474RET6（STM32G4）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/HRTIM）
- 存储/SDK 版本：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.0 / HAL v1.6.x
- 文档版本：ST RM0440 STM32G43x/44x/47x/48x/49x Reference Manual Rev 7
- 表型/平台组：模块接线（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **旋转编码器/按键**：推荐接线 A/B/按键→GPIO + 上拉，公共端→GND；电气要求：机械抖动需硬件 RC 或软件消抖；3.3V 上拉；施工提示：EXTI 边沿+消抖；编码器正交解码可用 TIM encoder 模式。
2. **NRF24L01+** 接线：VCC→3V3，GND→GND，CE→GPIO，CSN→PA4（SPI1_NSS），SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），MISO→PA6（SPI1_MISO）；电平/上拉/供电约束：3.3V；VCC 并 10uF+100nF；逻辑 3.3V；注意：SPI 配置与重发；电源纹波导致通信失败；天线/频道；上电前用万用表核对 VCC-GND 不短路。
3. **L298N / TB6612 电机驱动** — 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM→定时器 GPIO，电机电源独立；边界条件：共地；TB6612 可用 3.3V 逻辑；电机大电流与噪声；易错点：PWM 频率建议 1–20kHz；加减速斜坡；反电动势保护；首次接线先只接电源与地，确认无发热再接入信号线。
4. **HX711 称重**：推荐接线 VCC→3.3/5V，GND→GND，DT→GPIO，SCK→GPIO；电气要求：逻辑电平按模块供电；AVDD 噪声敏感；施工提示：用定时器/延时控制 SCK；去噪/校准；与电机电源隔离。
5. **有源蜂鸣器/LED** 接线：GPIO→限流电阻/MOSFET→负载，GND→GND；电平/上拉/供电约束：GPIO 驱动能力 3.3V 数 mA；感性负载加续流二极管；注意：LED 串 330Ω–1kΩ；蜂鸣器用三极管/MOSFET；不要直接驱动大电流；上电前用万用表核对 VCC-GND 不短路。
6. **DS18B20** — VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；边界条件：3.3V；1-Wire 4.7kΩ 上拉；易错点：单总线时序对微秒敏感；长线降速/屏蔽；多传感器地址扫描；首次接线先只接电源与地，确认无发热再接入信号线。
7. **ESP8266/ESP-01 Wi-Fi（AT）**：推荐接线 VCC→3.3V（≥300mA），GND→GND，TX→RX，RX→TX，EN→3.3V；电气要求：3.3V 供电且电流大，不能接 5V；AT 串口 3.3V TTL；施工提示：启动电流大需 470uF；AT 固件波特率 115200；透传/协议限制。
8. **SN65HVD230 CAN** 接线：VCC→3.3V，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/L 总线；电平/上拉/供电约束：3.3V 收发器；120Ω 终端；CANH/CANL 双绞线；注意：STM32 bxCAN/FDCAN 引脚复用；波特率计算；bus-off 处理；上电前用万用表核对 VCC-GND 不短路。
9. **MAX485 RS485** — VCC→5V/3.3V（按型号），GND→GND，DI→TX，RO→RX，DE/RE→GPIO；边界条件：MAX485 5V 逻辑，STM32 3.3V 需电平转换或 MAX3485；差分 A/B 双绞线；易错点：DE/RE 切换时序；120Ω 终端；总线偏置/共地；首次接线先只接电源与地，确认无发热再接入信号线。
10. **SG90/MG996R 舵机**：推荐接线 5V 独立电源→红线，GND→棕线，信号→定时器 PWM GPIO；电气要求：堵转电流大，独立 5V 供电共地；信号 3.3V PWM；施工提示：TIM PWM 50Hz；注意定时器通道与引脚 AF 映射；电源跌落复位。
11. **I2C OLED SSD1306** 接线：VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；电平/上拉/供电约束：3.3V；4.7kΩ 上拉；地址 0x3C/0x3D；注意：HAL I2C 需要 pull-up；长线降速；用 HAL_I2C_IsDeviceReady 探测；上电前用万用表核对 VCC-GND 不短路。
12. **BME280/BMP280** — VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；边界条件：3.3V；地址 0x76/0x77；上拉 4.7kΩ；易错点：5V 模块的 I2C 上拉可能到 5V，接 STM32 前确认；用逻辑分析仪看电平；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| 旋转编码器/按键 | A/B/按键→GPIO + 上拉，公共端→GND | 机械抖动需硬件 RC 或软件消抖；3.3V 上拉 | EXTI 边沿+消抖；编码器正交解码可用 TIM encoder 模式 |
| NRF24L01+ | VCC→3V3，GND→GND，CE→GPIO，CSN→PA4（SPI1_NSS），SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），MISO→PA6（SPI1_MISO） | 3.3V；VCC 并 10uF+100nF；逻辑 3.3V | SPI 配置与重发；电源纹波导致通信失败；天线/频道 |
| L298N / TB6612 电机驱动 | 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM→定时器 GPIO，电机电源独立 | 共地；TB6612 可用 3.3V 逻辑；电机大电流与噪声 | PWM 频率建议 1–20kHz；加减速斜坡；反电动势保护 |
| HX711 称重 | VCC→3.3/5V，GND→GND，DT→GPIO，SCK→GPIO | 逻辑电平按模块供电；AVDD 噪声敏感 | 用定时器/延时控制 SCK；去噪/校准；与电机电源隔离 |
| 有源蜂鸣器/LED | GPIO→限流电阻/MOSFET→负载，GND→GND | GPIO 驱动能力 3.3V 数 mA；感性负载加续流二极管 | LED 串 330Ω–1kΩ；蜂鸣器用三极管/MOSFET；不要直接驱动大电流 |
| DS18B20 | VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉 | 3.3V；1-Wire 4.7kΩ 上拉 | 单总线时序对微秒敏感；长线降速/屏蔽；多传感器地址扫描 |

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
    // 备注：旋转编码器/按键；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：STM32G4 的「旋转编码器/按键」往往牵涉时钟、复用与电平三处约束，STM32G474RET6 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：EXTI 边沿+消抖；编码器正交解码可用 TIM encoder 模式。
- 边界条件：3.3V；VCC 并 10uF+100nF；逻辑 3.3V。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32G4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32G4 时：先核对目标平台 Pin Definitions/设备树中与「旋转编码器/按键」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「旋转编码器/按键」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-stm32-g4-wiring-001](./r01-stm32-g4-wiring-001.md)

---

**上一篇**：[STM32G4 模块接线速查表：ESP8266/ESP-01 Wi-Fi（AT）（STM32G4](./r01-stm32-g4-wiring-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32H5 API 对照速查表：CAN 收发（STM32H503CBU6](./r01-stm32-h5-api-001.md)
