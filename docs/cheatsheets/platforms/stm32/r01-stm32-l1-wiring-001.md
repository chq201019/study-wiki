---
title: "STM32L1 模块接线速查表：MAX485 RS485（STM32L151CBT6）"
description: "STM32L1 模块接线速查表：MAX485 RS485；适用 STM32L151CBT6 与 STM32CubeL1 v1.10.4 / HAL v1.10.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L1 / STM32L151CBT6 / STM32CubeL1 v1.10.4 / HAL v1.10.x"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual Rev 16"
  - "ST DS8927 STM32L151xx/152xx Datasheet Rev 12, Pin Definitions"
  - "ST STM32CubeL1 v1.10.4 HAL/LL Drivers Documentation"
  - "STM32L1 硬件设计指南与模块数据手册（2026-12 核验）"
---

# STM32L1 模块接线速查表：MAX485 RS485（STM32L151CBT6）

> **适用型号/版本**：STM32L1（代表型号：STM32L151CBT6）｜ **SDK/工具链**：STM32CubeL1 v1.10.4 / HAL v1.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L151CBT6（STM32L1）
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储/SDK 版本：64–512 KB Flash，16–80 KB SRAM；STM32CubeL1 v1.10.4 / HAL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual Rev 16
- 表型/平台组：模块接线（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **MAX485 RS485**：推荐接线 VCC→5V/3.3V（按型号），GND→GND，DI→TX，RO→RX，DE/RE→GPIO；电气要求：MAX485 5V 逻辑，STM32 3.3V 需电平转换或 MAX3485；差分 A/B 双绞线；施工提示：DE/RE 切换时序；120Ω 终端；总线偏置/共地。
2. **W25Q64 SPI Flash** 接线：VCC→3V3，GND→GND，CS→PA4（SPI1_NSS），CLK→PA5（SPI1_SCK），DI→PA7（SPI1_MOSI），DO→PA6（SPI1_MISO），WP/HOLD→3V3；电平/上拉/供电约束：3.3V 逻辑；CS 上拉 10k；去耦 100nF；注意：WP/HOLD 悬空易误写；QSPI 模式需正确配置；DMA 读取注意 Cache；上电前用万用表核对 VCC-GND 不短路。
3. **L298N / TB6612 电机驱动** — 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM→定时器 GPIO，电机电源独立；边界条件：共地；TB6612 可用 3.3V 逻辑；电机大电流与噪声；易错点：PWM 频率建议 1–20kHz；加减速斜坡；反电动势保护；首次接线先只接电源与地，确认无发热再接入信号线。
4. **BME280/BMP280**：推荐接线 VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；电气要求：3.3V；地址 0x76/0x77；上拉 4.7kΩ；施工提示：5V 模块的 I2C 上拉可能到 5V，接 STM32 前确认；用逻辑分析仪看电平。
5. **DS18B20** 接线：VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉；电平/上拉/供电约束：3.3V；1-Wire 4.7kΩ 上拉；注意：单总线时序对微秒敏感；长线降速/屏蔽；多传感器地址扫描；上电前用万用表核对 VCC-GND 不短路。
6. **GPS NEO-6M** — VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO（可选）；边界条件：3.3V TTL UART；有源天线；易错点：UART 中断/DMA 接收 NMEA；波特率匹配；室内无定位；首次接线先只接电源与地，确认无发热再接入信号线。
7. **旋转编码器/按键**：推荐接线 A/B/按键→GPIO + 上拉，公共端→GND；电气要求：机械抖动需硬件 RC 或软件消抖；3.3V 上拉；施工提示：EXTI 边沿+消抖；编码器正交解码可用 TIM encoder 模式。
8. **有源蜂鸣器/LED** 接线：GPIO→限流电阻/MOSFET→负载，GND→GND；电平/上拉/供电约束：GPIO 驱动能力 3.3V 数 mA；感性负载加续流二极管；注意：LED 串 330Ω–1kΩ；蜂鸣器用三极管/MOSFET；不要直接驱动大电流；上电前用万用表核对 VCC-GND 不短路。
9. **SN65HVD230 CAN** — VCC→3.3V，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/L 总线；边界条件：3.3V 收发器；120Ω 终端；CANH/CANL 双绞线；易错点：STM32 bxCAN/FDCAN 引脚复用；波特率计算；bus-off 处理；首次接线先只接电源与地，确认无发热再接入信号线。
10. **ST7789 SPI TFT**：推荐接线 VCC→3V3，GND→GND，SCL→PA5（SPI1_SCK），SDA→PA7（SPI1_MOSI），CS→PA4（SPI1_NSS），DC/RST→GPIO，BL→3V3/PWM；电气要求：3.3V 逻辑；背光独立限流/PWM；施工提示：SPI 时钟与 DMA 配置；不同分辨率初始化序列不同；中文字库占 Flash。
11. **I2C OLED SSD1306** 接线：VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；电平/上拉/供电约束：3.3V；4.7kΩ 上拉；地址 0x3C/0x3D；注意：HAL I2C 需要 pull-up；长线降速；用 HAL_I2C_IsDeviceReady 探测；上电前用万用表核对 VCC-GND 不短路。
12. **WS2812B 灯带** — VDD→5V，GND→GND，DIN→GPIO/定时器 PWM+DMA；边界条件：5V 供电；数据电平 3.3V 可能需电平转换/74HCT245；大电流独立供电；易错点：PWM+DMA 生成时序；电源 470uF；刷新期间关中断避免时序抖动；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| MAX485 RS485 | VCC→5V/3.3V（按型号），GND→GND，DI→TX，RO→RX，DE/RE→GPIO | MAX485 5V 逻辑，STM32 3.3V 需电平转换或 MAX3485；差分 A/B 双绞线 | DE/RE 切换时序；120Ω 终端；总线偏置/共地 |
| W25Q64 SPI Flash | VCC→3V3，GND→GND，CS→PA4（SPI1_NSS），CLK→PA5（SPI1_SCK），DI→PA7（SPI1_MOSI），DO→PA6（SPI1_MISO），WP/HOLD→3V3 | 3.3V 逻辑；CS 上拉 10k；去耦 100nF | WP/HOLD 悬空易误写；QSPI 模式需正确配置；DMA 读取注意 Cache |
| L298N / TB6612 电机驱动 | 逻辑 VCC→3.3/5V，GND→GND，IN1/IN2→GPIO，PWM→定时器 GPIO，电机电源独立 | 共地；TB6612 可用 3.3V 逻辑；电机大电流与噪声 | PWM 频率建议 1–20kHz；加减速斜坡；反电动势保护 |
| BME280/BMP280 | VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR） | 3.3V；地址 0x76/0x77；上拉 4.7kΩ | 5V 模块的 I2C 上拉可能到 5V，接 STM32 前确认；用逻辑分析仪看电平 |
| DS18B20 | VCC→3V3，GND→GND，DQ→GPIO + 4.7kΩ 上拉 | 3.3V；1-Wire 4.7kΩ 上拉 | 单总线时序对微秒敏感；长线降速/屏蔽；多传感器地址扫描 |
| GPS NEO-6M | VCC→3.3/5V，GND→GND，TX→RX，RX→TX，PPS→GPIO（可选） | 3.3V TTL UART；有源天线 | UART 中断/DMA 接收 NMEA；波特率匹配；室内无定位 |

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

用于 STM32L1 项目评审时，可按「MAX485 RS485」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 STM32L151CBT6 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：DE/RE 切换时序；120Ω 终端；总线偏置/共地。
- 边界条件：3.3V 逻辑；CS 上拉 10k；去耦 100nF。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32L1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「MAX485 RS485」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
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
- [相关速查表：模块接线 / r01-stm32-l1-wiring-004](./r01-stm32-l1-wiring-004.md)

---

**上一篇**：[STM32L1 工具链命令速查表：Clangd/静态检查（STM32L151CBT6](./r01-stm32-l1-toolchain-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L1 模块接线速查表：W25Q64 SPI Flash（STM32L152RET6](./r01-stm32-l1-wiring-002.md)
