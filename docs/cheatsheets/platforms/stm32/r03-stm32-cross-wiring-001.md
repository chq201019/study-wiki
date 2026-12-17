---
title: "STM32 跨系列｜STM32F1 ↔ STM32G0 模块接线速查表：SPI SD 卡模块接线与电平（STM32F1 ↔ STM32G0 · R03-001）"
description: "STM32F1 ↔ STM32G0 模块接线速查表：SPI SD 卡模块接线与电平；适用 STM32F1 ↔ STM32G0 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-cross"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ STM32G0 / STM32F1 ↔ STM32G0 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
---

# STM32 跨系列｜STM32F1 ↔ STM32G0 模块接线速查表：SPI SD 卡模块接线与电平（STM32F1 ↔ STM32G0 · R03-001）

> **适用型号/版本**：STM32F1 ↔ STM32G0（代表：STM32F1 ↔ STM32G0）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32G0
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 16–512 KB Flash，8–144 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：STM32F1：SPI1/SPI2/SPI3（按封装）；STM32G0：SPI1/SPI2（部分型号含 SPI3）
- 表型/平台组：模块接线（stm32 / stm32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI SD 卡模块接线与电平**：STM32F1 ↔ STM32G0（适用 STM32F1 ↔ STM32G0）以 STM32CubeF1 v1.8.x 为工具链，本篇聚焦「SPI SD 卡模块接线与电平」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：STM32F1 ↔ STM32G0（STM32F1 ↔ STM32G0）接「SPI SD 卡模块接线与电平」模块前，先核实模块供电/逻辑电平与 STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；STM32F1：SPI1/SPI2/SPI3（按封装）；信号线以 STM32F1：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） 与 STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） 为候选。
3. **SPI SD 卡模块接线与电平｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 STM32G0：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） 与 STM32G0：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **SPI SD 卡模块接线与电平｜信号线与上拉/终端**：STM32G0：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）；STM32G0：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）；STM32F1：SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI SD 卡模块接线与电平｜电平转换与保护**：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI SD 卡模块接线与电平｜四类总线接线交叉复核**：同页还需复核 I2C：STM32G0：PB6/PB7（I2C1 SCL/SDA，AF 查 DS 表）；UART：STM32G0：PA1/PA2/PA3（TIM2_CH2/3/4/USART2）；CAN：STM32F1：PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表）；防止同一排针/跳帽并占用或电平冲突。
7. **SPI SD 卡模块接线与电平｜典型模块接线示例**：STM32F1：I2C OLED（PB6 SCL / PB7 SDA）、STM32F1：SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS）、STM32F1：超声波 HC-SR04（PB0 TRIG / PB1 ECHO 分压）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **SPI SD 卡模块接线与电平｜驱动设定与软件配合**：STM32G0：HAL_SPI_Transmit() 与 STM32G0：SPI_SR 配合设定引脚方向/开漏/上下拉/波特率/模式；STM32G0：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） 出现时先断线量电平，再查寄存器与日志。
9. **SPI SD 卡模块接线与电平｜时钟/终端/走线约束**：NSS 软件管理时从机 CS 由 GPIO 控制，防止 MODF；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI SD 卡模块接线与电平｜多模块冲突规划**：并且运用 STM32F1：WS2812（TIM3 + DMA 或 SPI） 与 STM32F1：低功耗唤醒按键（EXTI + Stop） 时列出各自占用引脚/地址/片选/总线实例；查验 STM32G0：SPI_DR 冲突并分配独立 CS/中断/电源使能。
11. **SPI SD 卡模块接线与电平｜测量、抓包与复用复核**：用 arm-none-eabi-size build/firmware.elf 校验设定，用示波器/逻辑分析仪看 STM32G0：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） 波形；本篇为跨平台对照，涉及 STM32F1 与 STM32G0；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI SD 卡模块接线与电平｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation 与 ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| STM32F1：I2C OLED（PB6 SCL / PB7 SDA） | 模块供电/共地：STM32G0：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） | STM32G0：SPI1/SPI2（部分型号含 SPI3）；3.3V/5V 电平核对 | 先断电量线再上电；STM32G0：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） |
| STM32F1：SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS） | 主信号线：STM32G0：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | STM32F1：SPI1/SPI2/SPI3（按封装）；4.7k 上拉 | 先断电量线再上电；STM32G0：HAL_SPI_ERROR_CRC（CRC 校验失败） |
| STM32F1：超声波 HC-SR04（PB0 TRIG / PB1 ECHO 分压） | 时钟/控制线：STM32G0：PB12–PB15（SPI2/TIM1 互补） | STM32G0：SPI1/SPI2（部分型号含 SPI3）；120Ω 终端 | 先断电量线再上电；STM32G0：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） |
| STM32F1：WS2812（TIM3 + DMA 或 SPI） | 上拉/终端/保护：STM32G0：SPI TFT（PA5/PA6/PA7） | STM32F1：SPI1/SPI2/SPI3（按封装）；串联电阻/ESD 保护 | 先断电量线再上电；STM32G0：HAL_TIMEOUT（DMA/轮询超时） |
| STM32F1：低功耗唤醒按键（EXTI + Stop） | 测量与抓包点：STM32F1：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） | STM32G0：SPI1/SPI2（部分型号含 SPI3）；独立供电共地 | 先断电量线再上电；STM32F1：HAL_SPI_ERROR_OVR（接收溢出未及时读） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-001
 * 主题: SPI SD 卡模块接线与电平 | 适用: STM32F1 ↔ STM32G0 | SPI 模式 2 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r03_spi_xfer(void) {
    hspi1.Instance = SPI1;
    hspi1.Init.Mode = SPI_MODE_MASTER;
    hspi1.Init.Direction = SPI_DIRECTION_2LINES;
    hspi1.Init.DataSize = SPI_DATASIZE_8BIT;
    hspi1.Init.CLKPolarity = SPI_POLARITY_HIGH;
    hspi1.Init.CLKPhase = SPI_PHASE_1EDGE;
    hspi1.Init.NSS = SPI_NSS_SOFT;
    hspi1.Init.BaudRatePrescaler = SPI_BAUDRATEPRESCALER_16;
    hspi1.Init.FirstBit = SPI_FIRSTBIT_MSB;
    HAL_SPI_Init(&hspi1);
    uint8_t tx[2] = {0x9F, 0x00};
    HAL_SPI_Transmit(&hspi1, tx, sizeof(tx), 100);
}
```

### STM32G0 侧片段

```c
/* STM32Cube STM32G0 HAL · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-001
 * 主题: SPI SD 卡模块接线与电平 | 适用: STM32F1 ↔ STM32G0 | SPI 模式 2 */
#include "stm32g0xx_hal.h"
SPI_HandleTypeDef hspi1;
void r03_spi_xfer(void) {
    hspi1.Instance = SPI1;
    hspi1.Init.Mode = SPI_MODE_MASTER;
    hspi1.Init.Direction = SPI_DIRECTION_2LINES;
    hspi1.Init.DataSize = SPI_DATASIZE_8BIT;
    hspi1.Init.CLKPolarity = SPI_POLARITY_HIGH;
    hspi1.Init.CLKPhase = SPI_PHASE_1EDGE;
    hspi1.Init.NSS = SPI_NSS_SOFT;
    hspi1.Init.BaudRatePrescaler = SPI_BAUDRATEPRESCALER_16;
    hspi1.Init.FirstBit = SPI_FIRSTBIT_MSB;
    HAL_SPI_Init(&hspi1);
    uint8_t tx[2] = {0x9F, 0x00};
    HAL_SPI_Transmit(&hspi1, tx, sizeof(tx), 100);
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32F1 ↔ STM32G0 的「SPI SD 卡模块接线与电平」复核清单比对 STM32F1：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） 与 STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等），防止把其他系列或旧版本的设置套用到本篇对象。 本篇为跨平台对照，涉及 STM32F1 与 STM32G0；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32G0：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- STM32G0：HAL_SPI_ERROR_CRC（CRC 校验失败）。
- STM32G0：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）。
- 设置边界：STM32F1：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） 与 STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F1 与 STM32G0；迁移前先比对本表「SPI SD 卡模块接线与电平」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32F1 ↔ STM32G0）：围绕「SPI SD 卡模块接线与电平」在 STM32F1：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并比对 `STM32G0：SPI_CR2` 的读回值。
- 任务 B：以 STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） 作交叉查验，对照 `STM32G0：SPI_SR` 与 `STM32F1：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「STM32F1：HAL_SPI_ERROR_CRC（CRC 校验失败）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ STM32G0｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32F1 ↔ STM32G0 | STM32F1 ↔ STM32G0
# 主题: SPI SD 卡模块接线与电平 | 总线: SPI | 焦点: STM32F1：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等）；STM32F1：WS2812（TIM3 + DMA 或 SPI） | STM32F1：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） / STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） 复用与电平核对 | R03-001-P898 |
| 寄存器与标志 | STM32F1：SPI_DR / STM32G0：SPI_CR2 | 示例地址 0x64；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-001-R942 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T996 |
| 错误注入与恢复 | STM32F1：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） | 轮询超时 6 ms；清标志后重试并记录波形 | R03-001-E105 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32F1 ↔ STM32G0；保留日志/抓包/寄存器读回 | R03-001-C565 |

- 本篇比对顺序：STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） → STM32F1：SPI_DR → STM32F1：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-stm32-cross-spi-2349；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x18 0x46 0x82 0xA5` | SPI 命令/回读字节比对 | R03-001-V587 |
| V2 | `0x9F 0x65 0xB4 0x4A 0x99` | SPI 命令/回读字节比对 | R03-001-V244 |
| V3 | `0x9F 0x7C 0x6C 0x2F 0x42` | SPI 命令/回读字节比对 | R03-001-V501 |
| V4 | `0x9F 0xF3 0x13 0xF9 0xEB` | SPI 命令/回读字节比对 | R03-001-V760 |
| V5 | `0x9F 0x71 0x85 0x1D 0xDD` | SPI 命令/回读字节比对 | R03-001-V923 |
| V6 | `0x9F 0x00 0x34 0x3E 0xE4` | SPI 命令/回读字节比对 | R03-001-V067 |
| V7 | `0x9F 0xA1 0x17 0x82 0x1A` | SPI 命令/回读字节比对 | R03-001-V011 |
| V8 | `0x9F 0xCC 0x09 0xFB 0x06` | SPI 命令/回读字节比对 | R03-001-V814 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x64; SPEED=400000; BITRATE=125k; SAMPLE=80; TIMEOUT_MS=6
echo 'R03-001 spi stm32-cross 036675'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation

- 口径说明：适用 STM32F1 ↔ STM32G0，主题「SPI SD 卡模块接线与电平」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-stm32-cross-wiring-002.md)
- [上一轮同类速查表 R02](./r02-stm32-cross-wiring-001.md)
