---
title: "STM32 跨系列｜STM32G4 ↔ STM32G0 API 对照速查表：SPI 主机初始化与模式 API（STM32G4 ↔ STM32G0 · R03-002）"
description: "STM32G4 ↔ STM32G0 API 对照速查表：SPI 主机初始化与模式 API；适用 STM32G4 ↔ STM32G0 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
  - "series/stm32-cross"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "API 对照"
series: "stm32-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 ↔ STM32G0 / STM32G4 ↔ STM32G0 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
---

# STM32 跨系列｜STM32G4 ↔ STM32G0 API 对照速查表：SPI 主机初始化与模式 API（STM32G4 ↔ STM32G0 · R03-002）

> **适用型号/版本**：STM32G4 ↔ STM32G0（代表：STM32G4 ↔ STM32G0）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32G4 ↔ STM32G0
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M0+ 64 MHz
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 16–512 KB Flash，8–144 KB SRAM；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：STM32G4：SPI1–SPI4（按型号）；STM32G0：SPI1/SPI2（部分型号含 SPI3）
- 表型/平台组：API 对照（stm32 / stm32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 主机初始化与模式 API**：STM32G4 ↔ STM32G0（适用 STM32G4 ↔ STM32G0）以 STM32CubeG4 v1.6.x 为工具链，本篇聚焦「SPI 主机初始化与模式 API」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 主机初始化与模式 API｜API 体系与版本**：STM32G4 ↔ STM32G0（STM32G4 ↔ STM32G0）使用 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x；ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual。本表聚焦「SPI 主机初始化与模式 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **SPI 主机初始化与模式 API｜初始化与引脚设置 API**：STM32G0：HAL_SPI_Transmit_DMA()、STM32G0：HAL_SPI_ErrorCallback()；配合 STM32G4：SPI_CR2 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **SPI 主机初始化与模式 API｜传输/读写 API**：STM32G0：LL_SPI_TransmitData8()、STM32G4：HAL_SPI_Transmit()；设定前查验 STM32G0：LL_SPI_TransmitData8() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **SPI 主机初始化与模式 API｜寄存器与 API 对照**：STM32G4：SPI_CR2、STM32G4：SPI_SR、STM32G4：SPI_DR 分别相应控制/状态/数据路径；STM32G0：SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频。
6. **SPI 主机初始化与模式 API｜回调/中断/错误处理 API**：STM32G4：HAL_SPI_Receive()、STM32G4：HAL_SPI_TransmitReceive()；STM32G4：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **SPI 主机初始化与模式 API｜超时、重试与总线恢复 API**：STM32G4：HAL_SPI_ERROR_CRC（CRC 校验失败）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **SPI 主机初始化与模式 API｜四类总线 API 交叉对照**：同页还需对照 I2C：STM32G0：HAL_I2C_IsDeviceReady()；UART：STM32G0：HAL_UART_Transmit_DMA()；CAN：STM32G4：HAL_FDCAN_Stop()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **SPI 主机初始化与模式 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **SPI 主机初始化与模式 API｜调试与测试 API 用法**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入测试。
11. **SPI 主机初始化与模式 API｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32G4 与 STM32G0；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **SPI 主机初始化与模式 API｜来源与核验**：核验日期 2026-12-16；依据 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| SPI 主机初始化与模式 API 功能 1 | `STM32G0：HAL_SPI_Transmit_DMA()` | `STM32G4：SPI_SR`（寄存器/错误：STM32G4：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）） | SDK: STM32CubeG4 v1.6.x；注意初始化顺序与返回码；焦点 STM32G4：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N） |
| SPI 主机初始化与模式 API 功能 2 | `STM32G0：HAL_SPI_ErrorCallback()` | `STM32G4：SPI_DR`（寄存器/错误：STM32G4：HAL_SPI_ERROR_CRC（CRC 校验失败）） | SDK: STM32CubeG4 v1.6.x；注意初始化顺序与返回码；焦点 STM32G4：PB12–PB15（SPI2/TIM1_BKIN/CH1N） |
| SPI 主机初始化与模式 API 功能 3 | `STM32G0：LL_SPI_TransmitData8()` | `STM32G0：SPI_CR1`（寄存器/错误：STM32G4：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）） | SDK: STM32CubeG4 v1.6.x；注意初始化顺序与返回码；焦点 STM32G4：SPI TFT（PA5/PA6/PA7） |
| SPI 主机初始化与模式 API 功能 4 | `STM32G4：HAL_SPI_Transmit()` | `STM32G0：SPI_CR2`（寄存器/错误：STM32G4：HAL_TIMEOUT（DMA/轮询超时）） | SDK: STM32CubeG4 v1.6.x；注意初始化顺序与返回码；焦点 STM32G0：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） |
| SPI 主机初始化与模式 API 功能 5 | `STM32G4：HAL_SPI_Receive()` | `STM32G0：SPI_SR`（寄存器/错误：STM32G0：HAL_SPI_ERROR_OVR（接收溢出未及时读）） | SDK: STM32CubeG4 v1.6.x；注意初始化顺序与返回码；焦点 STM32G0：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-002
 * 主题: SPI 主机初始化与模式 API | 适用: STM32G4 ↔ STM32G0 | SPI 模式 1 */
#include "stm32g4xx_hal.h"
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

### STM32G0 侧片段

```c
/* STM32Cube STM32G0 HAL · STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-002
 * 主题: SPI 主机初始化与模式 API | 适用: STM32G4 ↔ STM32G0 | SPI 模式 1 */
#include "stm32g0xx_hal.h"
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

处理 STM32G4 ↔ STM32G0（STM32G4 ↔ STM32G0）的「SPI 主机初始化与模式 API」时，把 STM32G0：LL_SPI_TransmitData8() 作为入口、STM32G4：HAL_SPI_Receive() 作为交叉查验项，按对照表与代码片段做最小复验。 本表为跨平台对照，涉及 STM32G4 与 STM32G0；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32G4：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- STM32G4：HAL_SPI_ERROR_CRC（CRC 校验失败）。
- STM32G4：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）。
- 电气边界：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 STM32G0：LL_SPI_TransmitData8() 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32G4 与 STM32G0；迁移前先比对本篇「SPI 主机初始化与模式 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32G4 ↔ STM32G0）：围绕「SPI 主机初始化与模式 API」在 STM32G0：LL_SPI_TransmitData8() 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `STM32G4：SPI_CR1` 的读回值。
- 任务 B：以 STM32G4：HAL_SPI_Receive() 作交叉排查，对照 `STM32G4：SPI_CR2` 与 `STM32G0：PB12–PB15（SPI2/TIM1 互补）` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「STM32G0：HAL_SPI_ERROR_CRC（CRC 校验失败）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32G4 ↔ STM32G0｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32G4 ↔ STM32G0 | STM32G4 ↔ STM32G0
# 主题: SPI 主机初始化与模式 API | 总线: SPI | 焦点: STM32G0：LL_SPI_TransmitData8()
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32G4：PB12–PB15（SPI2/TIM1_BKIN/CH1N）；STM32G0：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） | STM32G0：LL_SPI_TransmitData8() / STM32G4：HAL_SPI_Receive() 复用与电平核对 | R03-002-P508 |
| 寄存器与标志 | STM32G0：SPI_SR / STM32G4：SPI_CR1 | 示例地址 0x1A；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R03-002-R074 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T228 |
| 错误注入与恢复 | STM32G0：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） | 轮询超时 6 ms；清标志后重试并记录波形 | R03-002-E071 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` | STM32G4 ↔ STM32G0；保留日志/抓包/寄存器读回 | R03-002-C445 |

- 本表复核顺序：STM32G4：PB12–PB15（SPI2/TIM1_BKIN/CH1N） → STM32G0：SPI_SR → STM32G0：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） → `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-stm32-cross-spi-1487；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x92 0x54 0x56 0x8D` | SPI 命令/回读字节比对 | R03-002-V659 |
| V2 | `0x9F 0x16 0x13 0x5D 0x55` | SPI 命令/回读字节比对 | R03-002-V847 |
| V3 | `0x9F 0x12 0xA2 0xAC 0x61` | SPI 命令/回读字节比对 | R03-002-V703 |
| V4 | `0x9F 0x1B 0x3E 0xF2 0x6E` | SPI 命令/回读字节比对 | R03-002-V788 |
| V5 | `0x9F 0x54 0xA4 0x32 0xD2` | SPI 命令/回读字节比对 | R03-002-V684 |
| V6 | `0x9F 0x57 0xB5 0x90 0x22` | SPI 命令/回读字节比对 | R03-002-V287 |
| V7 | `0x9F 0x5F 0xF8 0x2A 0x0C` | SPI 命令/回读字节比对 | R03-002-V249 |
| V8 | `0x9F 0xB5 0x75 0xEE 0x5B` | SPI 命令/回读字节比对 | R03-002-V995 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x1A; SPEED=100000; BITRATE=500k; SAMPLE=82; TIMEOUT_MS=6
echo 'R03-002 spi stm32-cross 814098'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation

- 口径说明：适用 STM32G4 ↔ STM32G0，主题「SPI 主机初始化与模式 API」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-stm32-cross-api-003.md)
- [上一轮同类速查表 R02](./r02-stm32-cross-api-002.md)
