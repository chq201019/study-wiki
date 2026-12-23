---
title: "STM32 跨系列模块接线速查表：INA219 / ADS1115（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1）"
description: "STM32 跨系列模块接线速查表：INA219 / ADS1115；适用 STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 与 STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32 跨系列 / STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 / STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL"
sources:
  - "ST STM32CubeMX v6.14.x User Manual UM1718"
  - "ST STM32CubeIDE v1.19.x User Guide UM2609"
  - "ST AN5093 / AN5396 跨系列迁移应用笔记（2026-12 核验）"
  - "STM32 跨系列 硬件设计指南与模块数据手册（2026-12 核验）"
---

# STM32 跨系列模块接线速查表：INA219 / ADS1115（STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1）

> **适用型号/版本**：STM32 跨系列（代表型号：STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1）｜ **SDK/工具链**：STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1（STM32 跨系列）
- 芯片/内核：Cortex-M0/M0+/M3/M4F/M7/M33 + Cortex-A7（MP1）
- 存储/SDK 版本：Flash 16 KB–4 MB，SRAM 2 KB–2.5 MB（按系列）；STM32CubeMX v6.14.x / STM32CubeIDE v1.19.x / HAL+LL
- 文档版本：ST STM32CubeMX v6.14.x User Manual UM1718
- 表型/平台组：模块接线（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **INA219 / ADS1115**：推荐接线 VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA），SCL→PB6（I2C1_SCL）；电气要求：3.3V 逻辑；地址可配（INA219 0x40–0x4F；ADS1115 0x48–0x4B）；施工提示：输入共模/量程核算；高阻信号缓冲；上拉与总线电容。
2. **SX1278 LoRa** 接线：VCC→3V3，GND→GND，NSS→PA4（SPI1_NSS），SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），MISO→PA6（SPI1_MISO），DIO0/RESET→GPIO；电平/上拉/供电约束：3.3V；发射电流大，加储能电容；注意：SPI 寄存器配置；天线匹配；频段法规；上电前用万用表核对 VCC-GND 不短路。
3. **MPU6050** — VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA），SCL→PB6（I2C1_SCL）；INT→GPIO；边界条件：3.3V；地址 0x68/0x69；易错点：模块带 LDO 时供电 5V 但 I2C 可能 5V；STM32 非 FT 引脚不可接 5V；首次接线先只接电源与地，确认无发热再接入信号线。
4. **ESP8266/ESP-01 Wi-Fi（AT）**：推荐接线 VCC→3.3V（≥300mA），GND→GND，TX→RX，RX→TX，EN→3.3V；电气要求：3.3V 供电且电流大，不能接 5V；AT 串口 3.3V TTL；施工提示：启动电流大需 470uF；AT 固件波特率 115200；透传/协议限制。
5. **microSD 卡（SDIO/SPI）** 接线：VCC→3V3，GND→GND，CS/DAT3→PA4（SPI1_NSS），MOSI/CMD→PA7（SPI1_MOSI），MISO/DAT0→PA6（SPI1_MISO），SCK/CLK→PA5（SPI1_SCK）；电平/上拉/供电约束：3.3V；SDIO 4-bit 需更多引脚与上拉；SPI 模式简单低速；注意：FATFS 挂载失败先查供电/卡格式；热插拔风险；DMA 与 512B 对齐；上电前用万用表核对 VCC-GND 不短路。
6. **SG90/MG996R 舵机** — 5V 独立电源→红线，GND→棕线，信号→定时器 PWM GPIO；边界条件：堵转电流大，独立 5V 供电共地；信号 3.3V PWM；易错点：TIM PWM 50Hz；注意定时器通道与引脚 AF 映射；电源跌落复位；首次接线先只接电源与地，确认无发热再接入信号线。
7. **DHT22/DHT11**：推荐接线 VCC→3V3/5V，GND→GND，DATA→GPIO + 4.7kΩ 上拉；电气要求：5V 供电输出 5V 需分压到 3.3V；3.3V 供电更安全；施工提示：读间隔 ≥2s（DHT22）/1s（DHT11）；微秒级时序需关中断或定时器。
8. **BME280/BMP280** 接线：VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA），SCL→PB6（I2C1_SCL）；电平/上拉/供电约束：3.3V；地址 0x76/0x77；上拉 4.7kΩ；注意：5V 模块的 I2C 上拉可能到 5V，接 STM32 前确认；用逻辑分析仪看电平；上电前用万用表核对 VCC-GND 不短路。
9. **W25Q64 SPI Flash** — VCC→3V3，GND→GND，CS→PA4（SPI1_NSS），CLK→PA5（SPI1_SCK），DI→PA7（SPI1_MOSI），DO→PA6（SPI1_MISO），WP/HOLD→3V3；边界条件：3.3V 逻辑；CS 上拉 10k；去耦 100nF；易错点：WP/HOLD 悬空易误写；QSPI 模式需正确配置；DMA 读取注意 Cache；首次接线先只接电源与地，确认无发热再接入信号线。
10. **SN65HVD230 CAN**：推荐接线 VCC→3.3V，GND→GND，CTX→CAN_TX，CRX→CAN_RX，CANH/L 总线；电气要求：3.3V 收发器；120Ω 终端；CANH/CANL 双绞线；施工提示：STM32 bxCAN/FDCAN 引脚复用；波特率计算；bus-off 处理。
11. **MAX485 RS485** 接线：VCC→5V/3.3V（按型号），GND→GND，DI→TX，RO→RX，DE/RE→GPIO；电平/上拉/供电约束：MAX485 5V 逻辑，STM32 3.3V 需电平转换或 MAX3485；差分 A/B 双绞线；注意：DE/RE 切换时序；120Ω 终端；总线偏置/共地；上电前用万用表核对 VCC-GND 不短路。
12. **HX711 称重** — VCC→3.3/5V，GND→GND，DT→GPIO，SCK→GPIO；边界条件：逻辑电平按模块供电；AVDD 噪声敏感；易错点：用定时器/延时控制 SCK；去噪/校准；与电机电源隔离；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| INA219 / ADS1115 | VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA），SCL→PB6（I2C1_SCL） | 3.3V 逻辑；地址可配（INA219 0x40–0x4F；ADS1115 0x48–0x4B） | 输入共模/量程核算；高阻信号缓冲；上拉与总线电容 |
| SX1278 LoRa | VCC→3V3，GND→GND，NSS→PA4（SPI1_NSS），SCK→PA5（SPI1_SCK），MOSI→PA7（SPI1_MOSI），MISO→PA6（SPI1_MISO），DIO0/RESET→GPIO | 3.3V；发射电流大，加储能电容 | SPI 寄存器配置；天线匹配；频段法规 |
| MPU6050 | VCC→3V3，GND→GND，SDA→PB7（I2C1_SDA），SCL→PB6（I2C1_SCL）；INT→GPIO | 3.3V；地址 0x68/0x69 | 模块带 LDO 时供电 5V 但 I2C 可能 5V；STM32 非 FT 引脚不可接 5V |
| ESP8266/ESP-01 Wi-Fi（AT） | VCC→3.3V（≥300mA），GND→GND，TX→RX，RX→TX，EN→3.3V | 3.3V 供电且电流大，不能接 5V；AT 串口 3.3V TTL | 启动电流大需 470uF；AT 固件波特率 115200；透传/协议限制 |
| microSD 卡（SDIO/SPI） | VCC→3V3，GND→GND，CS/DAT3→PA4（SPI1_NSS），MOSI/CMD→PA7（SPI1_MOSI），MISO/DAT0→PA6（SPI1_MISO），SCK/CLK→PA5（SPI1_SCK） | 3.3V；SDIO 4-bit 需更多引脚与上拉；SPI 模式简单低速 | FATFS 挂载失败先查供电/卡格式；热插拔风险；DMA 与 512B 对齐 |
| SG90/MG996R 舵机 | 5V 独立电源→红线，GND→棕线，信号→定时器 PWM GPIO | 堵转电流大，独立 5V 供电共地；信号 3.3V PWM | TIM PWM 50Hz；注意定时器通道与引脚 AF 映射；电源跌落复位 |

## 命令 / 代码片段

```c
/* STM32 跨系列 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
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
    // 备注：INA219 / ADS1115；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

在 STM32 F0/F1/F2/F3/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 上落实「INA219 / ADS1115」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：输入共模/量程核算；高阻信号缓冲；上拉与总线电容。
- 边界条件：3.3V；发射电流大，加储能电容。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32 跨系列对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「INA219 / ADS1115」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「INA219 / ADS1115」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST STM32CubeMX v6.14.x User Manual UM1718
- ST STM32CubeIDE v1.19.x User Guide UM2609
- ST AN5093 / AN5396 跨系列迁移应用笔记（2026-12 核验）
- STM32 跨系列硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-stm32-cross-wiring-004](./r01-stm32-cross-wiring-004.md)

---

**上一篇**：[STM32 跨系列模块接线速查表：SX1278 LoRa（STM32 F0/F1/F2/F3/](./r01-stm32-cross-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32 跨系列模块接线速查表：WS2812B 灯带（STM32 F0/F1/F2/F3/F](./r01-stm32-cross-wiring-003.md)
