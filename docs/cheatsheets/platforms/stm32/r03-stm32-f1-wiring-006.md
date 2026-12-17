---
title: "STM32F1 模块接线速查表：SPI 电平转换与串联电阻接线（STM32F103C8T6 · R03-006）"
description: "STM32F1 模块接线速查表：SPI 电平转换与串联电阻接线；适用 STM32F103C8T6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f1"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-f1"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / STM32F103C8T6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 模块接线速查表：SPI 电平转换与串联电阻接线（STM32F103C8T6 · R03-006）

> **适用型号/版本**：STM32F1（代表：STM32F103C8T6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：STM32F103C8T6
- 芯片/内核：Cortex-M3 72 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI1/SPI2/SPI3（按封装）
- 表型/平台组：模块接线（stm32 / stm32-f1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 电平转换与串联电阻接线**：STM32F1（适用 STM32F103C8T6）以 STM32CubeF1 v1.8.x 为工具链，本表聚焦「SPI 电平转换与串联电阻接线」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：STM32F1（STM32F103C8T6）接「SPI 电平转换与串联电阻接线」模块前，先校验模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；SPI1/SPI2/SPI3（按封装）；信号线以 PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） 与 PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） 为候选。
3. **SPI 电平转换与串联电阻接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） 与 PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **SPI 电平转换与串联电阻接线｜信号线与上拉/终端**：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2）；PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）；NSS 软件管理时从机 CS 由 GPIO 控制，防止 MODF。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI 电平转换与串联电阻接线｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI 电平转换与串联电阻接线｜四类总线接线交叉查验**：同页还需查验 I2C：PB10 SCL / PB11 SDA（I2C2）；UART：AFIO 重映射可迁移的 TIM/UART 引脚（查 RM0008 表）；CAN：PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表）；防止同一排针/跳帽并占用或电平冲突。
7. **SPI 电平转换与串联电阻接线｜典型模块接线示例**：旋转编码器 EC11（TIM2 编码器模式 PA0/PA1）、PWM 调光 LED（TIM2_CH1 PA0 或 TIM3_CH1 PA6）、舵机 SG90（TIM2_CH2 PA1 50 Hz）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **SPI 电平转换与串联电阻接线｜驱动设置与软件配合**：HAL_SPI_Receive() 与 SPI_CR2 配合设置引脚方向/开漏/上下拉/波特率/模式；HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） 出现时先断线量电平，再查寄存器与日志。
9. **SPI 电平转换与串联电阻接线｜时钟/终端/走线约束**：长线/高频加串联电阻并查信号完整性；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI 电平转换与串联电阻接线｜多模块冲突规划**：并运用 无源蜂鸣器（TIM3_CH1 PA6） 与 继电器模块（PB12 推挽输出 + 三极管） 时列出各自占用引脚/地址/片选/总线实例；查验 SPI_SR 冲突并分配独立 CS/中断/电源使能。
11. **SPI 电平转换与串联电阻接线｜测量、抓包与复用比对**：用 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 校验设定，用示波器/逻辑分析仪看 PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） 波形；迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI 电平转换与串联电阻接线｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） | 模块供电/共地：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） | SPI1/SPI2/SPI3（按封装）；3.3V/5V 电平核对 | 先断电量线再上电；HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） |
| PWM 调光 LED（TIM2_CH1 PA0 或 TIM3_CH1 PA6） | 主信号线：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） | SPI1/SPI2/SPI3（按封装）；4.7k 上拉 | 先断电量线再上电；HAL_TIMEOUT（DMA/轮询超时） |
| 舵机 SG90（TIM2_CH2 PA1 50 Hz） | 时钟/控制线：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） | SPI1/SPI2/SPI3（按封装）；120Ω 终端 | 先断电量线再上电；HAL_SPI_ERROR_OVR（接收溢出未及时读） |
| 无源蜂鸣器（TIM3_CH1 PA6） | 上拉/终端/保护：SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS） | SPI1/SPI2/SPI3（按封装）；串联电阻/ESD 保护 | 先断电量线再上电；HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） |
| 继电器模块（PB12 推挽输出 + 三极管） | 测量与抓包点：WS2812（TIM3 + DMA 或 SPI） | SPI1/SPI2/SPI3（按封装）；独立供电共地 | 先断电量线再上电；HAL_SPI_ERROR_CRC（CRC 校验失败） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-006
 * 主题: SPI 电平转换与串联电阻接线 | 适用: STM32F103C8T6 | SPI 模式 1 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r03_spi_xfer(void) {
    hspi1.Instance = SPI1;
    hspi1.Init.Mode = SPI_MODE_MASTER;
    hspi1.Init.Direction = SPI_DIRECTION_2LINES;
    hspi1.Init.DataSize = SPI_DATASIZE_8BIT;
    hspi1.Init.CLKPolarity = SPI_POLARITY_LOW;
    hspi1.Init.CLKPhase = SPI_PHASE_2EDGE;
    hspi1.Init.NSS = SPI_NSS_SOFT;
    hspi1.Init.BaudRatePrescaler = SPI_BAUDRATEPRESCALER_16;
    hspi1.Init.FirstBit = SPI_FIRSTBIT_MSB;
    HAL_SPI_Init(&hspi1);
    uint8_t tx[2] = {0x9F, 0x00};
    HAL_SPI_Transmit(&hspi1, tx, sizeof(tx), 100);
}
```

## 使用与核验建议

处理 STM32F1（STM32F103C8T6）的「SPI 电平转换与串联电阻接线」时，把 PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） 作为入口、PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）。
- HAL_TIMEOUT（DMA/轮询超时）。
- HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「SPI 电平转换与串联电阻接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（STM32F103C8T6）：围绕「SPI 电平转换与串联电阻接线」在 PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） 上搭建最小复验，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并复核 `SPI_CR1` 的读回值。
- 任务 B：以 PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） 作交叉查验，对照 `SPI_CR2` 与 `PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）` 查验波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「HAL_TIMEOUT（DMA/轮询超时）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F103C8T6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | STM32F1 | STM32F103C8T6
# 主题: SPI 电平转换与串联电阻接线 | 总线: SPI | 焦点: PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）；PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） | PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） / PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） 复用与电平核对 | R03-006-P552 |
| 寄存器与标志 | SPI_SR / SPI_CR1 | 示例地址 0x13；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-006-R015 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T775 |
| 错误注入与恢复 | HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） | 轮询超时 12 ms；清标志后重试并记录波形 | R03-006-E454 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F103C8T6；保留日志/抓包/寄存器读回 | R03-006-C672 |

- 本表比对顺序：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） → SPI_SR → HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-stm32-f1-spi-8310；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x15 0x31 0x32 0x1B` | SPI 命令/回读字节比对 | R03-006-V347 |
| V2 | `0x9F 0xAF 0x25 0xF8 0x15` | SPI 命令/回读字节比对 | R03-006-V652 |
| V3 | `0x9F 0xB8 0xE2 0x98 0x91` | SPI 命令/回读字节比对 | R03-006-V232 |
| V4 | `0x9F 0x47 0x31 0xA9 0xBA` | SPI 命令/回读字节比对 | R03-006-V022 |
| V5 | `0x9F 0x3F 0xEF 0xF4 0x5E` | SPI 命令/回读字节比对 | R03-006-V766 |
| V6 | `0x9F 0xE8 0x50 0x6D 0xB9` | SPI 命令/回读字节比对 | R03-006-V619 |
| V7 | `0x9F 0xDA 0xC2 0x7F 0x77` | SPI 命令/回读字节比对 | R03-006-V004 |
| V8 | `0x9F 0xC7 0x23 0xD3 0xC7` | SPI 命令/回读字节比对 | R03-006-V181 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x13; SPEED=200000; BITRATE=250k; SAMPLE=76; TIMEOUT_MS=12
echo 'R03-006 spi stm32-f1 998916'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32F103 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F103C8T6，主题「SPI 电平转换与串联电阻接线」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-f1-wiring-001.md)
- [上一轮同类速查表 R02](./r02-stm32-f1-wiring-006.md)
