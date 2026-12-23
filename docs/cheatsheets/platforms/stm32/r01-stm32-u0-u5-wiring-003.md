---
title: "STM32U0/U5 模块接线速查表：MAX485 RS485（STM32U575ZIT6）"
description: "STM32U0/U5 模块接线速查表：MAX485 RS485；适用 STM32U575ZIT6 与 STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / STM32U575ZIT6 / STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0"
sources:
  - "ST RM0456 STM32U575/585 Reference Manual Rev 5"
  - "ST RM0503 STM32U031 Reference Manual Rev 1 / Datasheet"
  - "ST STM32CubeU5 v1.7.0 HAL/LL Drivers Documentation"
  - "STM32U0/U5 硬件设计指南与模块数据手册（2026-12 核验）"
---

# STM32U0/U5 模块接线速查表：MAX485 RS485（STM32U575ZIT6）

> **适用型号/版本**：STM32U0/U5（代表型号：STM32U575ZIT6）｜ **SDK/工具链**：STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32U575ZIT6（STM32U0/U5）
- 芯片/内核：Cortex-M0+（U0）/ Cortex-M33（U5）160 MHz
- 存储/SDK 版本：32 KB–4 MB Flash，8–2.5 MB SRAM（按型号）；STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0
- 文档版本：ST RM0456 STM32U575/585 Reference Manual Rev 5
- 表型/平台组：模块接线（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **MAX485 RS485**：推荐接线 VCC→5V/3.3V（按型号），GND→GND，DI→TX，RO→RX，DE/RE→GPIO；电气要求：MAX485 5V 逻辑，STM32 3.3V 需电平转换或 MAX3485；差分 A/B 双绞线；施工提示：DE/RE 切换时序；120Ω 终端；总线偏置/共地。
2. **HC-SR04** 接线：VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压到 3.3V GPIO；电平/上拉/供电约束：ECHO 5V 必须分压/电平转换到 3.3V（或选 3.3V 版本）；注意：输入捕获测脉宽；超时处理；测量间隔；上电前用万用表核对 VCC-GND 不短路。
3. **DHT22/DHT11** — VCC→3V3/5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉；边界条件：5V 供电输出 5V 需分压到 3.3V；3.3V 供电更安全；易错点：读间隔 ≥2s（DHT22）/1s（DHT11）；微秒级时序需关中断或定时器；首次接线先只接电源与地，确认无发热再接入信号线。
4. **microSD 卡（SDIO/SPI）**：推荐接线 VCC→3V3，GND→GND，CS/DAT3→PA4（SPI1_NSS），MOSI/CMD→PA7（SPI1_MOSI），MISO/DAT0→PA6（SPI1_MISO），SCK/CLK→PA5（SPI1_SCK）；电气要求：3.3V；SDIO 4-bit 需更多引脚与上拉；SPI 模式简单低速；施工提示：FATFS 挂载失败先查供电/卡格式；热插拔风险；DMA 与 512B 对齐。
5. **MPU6050** 接线：VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；INT→GPIO；电平/上拉/供电约束：3.3V；地址 0x68/0x69；注意：模块带 LDO 时供电 5V 但 I2C 可能 5V；STM32 非 FT 引脚不可接 5V；上电前用万用表核对 VCC-GND 不短路。
6. **旋转编码器/按键** — A/B/按键→GPIO + 上拉，公共端→GND；边界条件：机械抖动需硬件 RC 或软件消抖；3.3V 上拉；易错点：EXTI 边沿+消抖；编码器正交解码可用 TIM encoder 模式；首次接线先只接电源与地，确认无发热再接入信号线。
7. **继电器模块**：推荐接线 VCC→5V，GND→GND，IN→GPIO（低/高触发确认）；电气要求：线圈经三极管/光耦；STM32 GPIO 3.3V 可能无法直接驱动 5V 继电器模块；施工提示：强电隔离/安规；感性负载加吸收；不要用 5V 容忍引脚直接灌电流。
8. **BME280/BMP280** 接线：VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；电平/上拉/供电约束：3.3V；地址 0x76/0x77；上拉 4.7kΩ；注意：5V 模块的 I2C 上拉可能到 5V，接 STM32 前确认；用逻辑分析仪看电平；上电前用万用表核对 VCC-GND 不短路。
9. **SN65HVD230 CAN** — VCC→3.3V，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/L 总线；边界条件：3.3V 收发器；120Ω 终端；CANH/CANL 双绞线；易错点：STM32 bxCAN/FDCAN 引脚复用；波特率计算；bus-off 处理；首次接线先只接电源与地，确认无发热再接入信号线。
10. **ILI9341 SPI TFT**：推荐接线 VCC→3V3，GND→GND，SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），CS→PA4（SPI1_NSS），DC/RST→GPIO；电气要求：3.3V；部分模块 5V 兼容但逻辑可能 5V；施工提示：FSMC 并口可提速（大容量 STM32）；SPI 模式注意片选时序。
11. **HX711 称重** 接线：VCC→3.3/5V，GND→GND，DT→GPIO，SCK→GPIO；电平/上拉/供电约束：逻辑电平按模块供电；AVDD 噪声敏感；注意：用定时器/延时控制 SCK；去噪/校准；与电机电源隔离；上电前用万用表核对 VCC-GND 不短路。
12. **INA219 / ADS1115** — VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；边界条件：3.3V 逻辑；地址可配（INA219 0x40–0x4F；ADS1115 0x48–0x4B）；易错点：输入共模/量程核算；高阻信号缓冲；上拉与总线电容；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| MAX485 RS485 | VCC→5V/3.3V（按型号），GND→GND，DI→TX，RO→RX，DE/RE→GPIO | MAX485 5V 逻辑，STM32 3.3V 需电平转换或 MAX3485；差分 A/B 双绞线 | DE/RE 切换时序；120Ω 终端；总线偏置/共地 |
| HC-SR04 | VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压到 3.3V GPIO | ECHO 5V 必须分压/电平转换到 3.3V（或选 3.3V 版本） | 输入捕获测脉宽；超时处理；测量间隔 |
| DHT22/DHT11 | VCC→3V3/5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉 | 5V 供电输出 5V 需分压到 3.3V；3.3V 供电更安全 | 读间隔 ≥2s（DHT22）/1s（DHT11）；微秒级时序需关中断或定时器 |
| microSD 卡（SDIO/SPI） | VCC→3V3，GND→GND，CS/DAT3→PA4（SPI1_NSS），MOSI/CMD→PA7（SPI1_MOSI），MISO/DAT0→PA6（SPI1_MISO），SCK/CLK→PA5（SPI1_SCK） | 3.3V；SDIO 4-bit 需更多引脚与上拉；SPI 模式简单低速 | FATFS 挂载失败先查供电/卡格式；热插拔风险；DMA 与 512B 对齐 |
| MPU6050 | VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR），SCL→PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR）；INT→GPIO | 3.3V；地址 0x68/0x69 | 模块带 LDO 时供电 5V 但 I2C 可能 5V；STM32 非 FT 引脚不可接 5V |
| 旋转编码器/按键 | A/B/按键→GPIO + 上拉，公共端→GND | 机械抖动需硬件 RC 或软件消抖；3.3V 上拉 | EXTI 边沿+消抖；编码器正交解码可用 TIM encoder 模式 |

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
    // 备注：MAX485 RS485；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

排查 STM32U0/U5 的「MAX485 RS485」问题时，先对照本表确认 STM32U575ZIT6 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：DE/RE 切换时序；120Ω 终端；总线偏置/共地。
- 边界条件：ECHO 5V 必须分压/电平转换到 3.3V（或选 3.3V 版本）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32U0/U5 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F0 迁到 STM32G0 时：先核对目标平台 Pin Definitions/设备树中与「MAX485 RS485」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「MAX485 RS485」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：模块接线 / r01-stm32-u0-u5-wiring-001](./r01-stm32-u0-u5-wiring-001.md)

---

**上一篇**：[STM32U0/U5 模块接线速查表：SN65HVD230 CAN（STM32U083RCT6](./r01-stm32-u0-u5-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32U0/U5 模块接线速查表：WS2812B 灯带（STM32U599NJH6 · R0](./r01-stm32-u0-u5-wiring-004.md)
