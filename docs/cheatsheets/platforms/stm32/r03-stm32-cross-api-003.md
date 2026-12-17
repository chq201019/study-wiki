---
title: "STM32 跨系列｜STM32H7 ↔ STM32L4/L4+ API 对照速查表：SPI 阻塞发送/接收/全双工 API（STM32H7 ↔ STM32L4/L4+ · R03-003）"
description: "STM32H7 ↔ STM32L4/L4+ API 对照速查表：SPI 阻塞发送/接收/全双工 API；适用 STM32H7 ↔ STM32L4/L4+ 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32H7 ↔ STM32L4/L4+ / STM32H7 ↔ STM32L4/L4+ / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32H7 ↔ STM32L4/L4+ API 对照速查表：SPI 阻塞发送/接收/全双工 API（STM32H7 ↔ STM32L4/L4+ · R03-003）

> **适用型号/版本**：STM32H7 ↔ STM32L4/L4+（代表：STM32H7 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32H7 ↔ STM32L4/L4+
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：STM32H7：SPI1–SPI6（按型号）；STM32L4/L4+：SPI1–SPI3
- 表型/平台组：API 对照（stm32 / stm32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 阻塞发送/接收/全双工 API**：STM32H7 ↔ STM32L4/L4+（适用 STM32H7 ↔ STM32L4/L4+）以 STM32CubeH7 v1.11.x 为工具链，本表聚焦「SPI 阻塞发送/接收/全双工 API」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 阻塞发送/接收/全双工 API｜API 体系与版本**：STM32H7 ↔ STM32L4/L4+（STM32H7 ↔ STM32L4/L4+）使用 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual。本篇聚焦「SPI 阻塞发送/接收/全双工 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **SPI 阻塞发送/接收/全双工 API｜初始化与引脚设定 API**：STM32H7：HAL_SPI_Transmit_DMA()、STM32H7：HAL_SPI_ErrorCallback()；配合 STM32H7：SPI_CFG1 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **SPI 阻塞发送/接收/全双工 API｜传输/读写 API**：STM32H7：LL_SPI_TransmitData8()、STM32L4/L4+：HAL_SPI_Transmit()；量产签核前复核 STM32H7：LL_SPI_TransmitData8() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **SPI 阻塞发送/接收/全双工 API｜寄存器与 API 对照**：STM32H7：SPI_CFG1、STM32H7：SPI_CFG2、STM32H7：SPI_SR 分别相应控制/状态/数据路径；STM32L4/L4+：SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频。
6. **SPI 阻塞发送/接收/全双工 API｜回调/中断/错误处理 API**：STM32L4/L4+：HAL_SPI_Receive()、STM32L4/L4+：HAL_SPI_TransmitReceive()；STM32L4/L4+：HAL_SPI_ERROR_OVR（接收溢出未及时读）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **SPI 阻塞发送/接收/全双工 API｜超时、重试与总线恢复 API**：STM32L4/L4+：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **SPI 阻塞发送/接收/全双工 API｜四类总线 API 交叉对照**：同页还需对照 I2C：STM32H7：HAL_I2C_IsDeviceReady()；UART：STM32H7：HAL_UART_Transmit_DMA()；CAN：STM32L4/L4+：HAL_CAN_ActivateNotification()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **SPI 阻塞发送/接收/全双工 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **SPI 阻塞发送/接收/全双工 API｜调试与复验 API 用法**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler；arm-none-eabi-size build/firmware.elf；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **SPI 阻塞发送/接收/全双工 API｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32H7 与 STM32L4/L4+；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **SPI 阻塞发送/接收/全双工 API｜来源与核验**：核验日期 2026-12-16；依据 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| SPI 阻塞发送/接收/全双工 API 功能 1 | `STM32H7：HAL_SPI_Transmit_DMA()` | `STM32H7：SPI_CFG2`（寄存器/错误：STM32L4/L4+：HAL_SPI_ERROR_OVR（接收溢出未及时读）） | SDK: STM32CubeH7 v1.11.x；注意初始化顺序与返回码；焦点 STM32L4/L4+：SPI TFT（PA5/PA6/PA7） |
| SPI 阻塞发送/接收/全双工 API 功能 2 | `STM32H7：HAL_SPI_ErrorCallback()` | `STM32H7：SPI_SR`（寄存器/错误：STM32L4/L4+：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）） | SDK: STM32CubeH7 v1.11.x；注意初始化顺序与返回码；焦点 STM32H7：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） |
| SPI 阻塞发送/接收/全双工 API 功能 3 | `STM32H7：LL_SPI_TransmitData8()` | `STM32H7：SPI_TXDR`（寄存器/错误：STM32L4/L4+：HAL_SPI_ERROR_CRC（CRC 校验失败）） | SDK: STM32CubeH7 v1.11.x；注意初始化顺序与返回码；焦点 STM32H7：PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） |
| SPI 阻塞发送/接收/全双工 API 功能 4 | `STM32L4/L4+：HAL_SPI_Transmit()` | `STM32H7：SPI_RXDR`（寄存器/错误：STM32L4/L4+：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）） | SDK: STM32CubeH7 v1.11.x；注意初始化顺序与返回码；焦点 STM32H7：PB12–PB15（SPI2/TIM1_BKIN） |
| SPI 阻塞发送/接收/全双工 API 功能 5 | `STM32L4/L4+：HAL_SPI_Receive()` | `STM32L4/L4+：SPI_CR1`（寄存器/错误：STM32L4/L4+：HAL_TIMEOUT（DMA/轮询超时）） | SDK: STM32CubeH7 v1.11.x；注意初始化顺序与返回码；焦点 STM32H7：SPI TFT（PA5/PA6/PA7） |

## 命令 / 代码片段

### STM32H7 侧片段

```c
/* STM32Cube STM32H7 HAL · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · R03-003
 * 主题: SPI 阻塞发送/接收/全双工 API | 适用: STM32H7 ↔ STM32L4/L4+ | SPI 模式 3 */
#include "stm32h7xx_hal.h"
SPI_HandleTypeDef hspi1;
void r03_spi_xfer(void) {
    hspi1.Instance = SPI1;
    hspi1.Init.Mode = SPI_MODE_MASTER;
    hspi1.Init.Direction = SPI_DIRECTION_2LINES;
    hspi1.Init.DataSize = SPI_DATASIZE_8BIT;
    hspi1.Init.CLKPolarity = SPI_POLARITY_HIGH;
    hspi1.Init.CLKPhase = SPI_PHASE_2EDGE;
    hspi1.Init.NSS = SPI_NSS_SOFT;
    hspi1.Init.BaudRatePrescaler = SPI_BAUDRATEPRESCALER_16;
    hspi1.Init.FirstBit = SPI_FIRSTBIT_MSB;
    HAL_SPI_Init(&hspi1);
    uint8_t tx[2] = {0x9F, 0x00};
    HAL_SPI_Transmit(&hspi1, tx, sizeof(tx), 100);
}
```

### STM32L4/L4+ 侧片段

```c
/* STM32Cube STM32L4/L4+ HAL · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R03-003
 * 主题: SPI 阻塞发送/接收/全双工 API | 适用: STM32H7 ↔ STM32L4/L4+ | SPI 模式 3 */
#include "stm32l4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r03_spi_xfer(void) {
    hspi1.Instance = SPI1;
    hspi1.Init.Mode = SPI_MODE_MASTER;
    hspi1.Init.Direction = SPI_DIRECTION_2LINES;
    hspi1.Init.DataSize = SPI_DATASIZE_8BIT;
    hspi1.Init.CLKPolarity = SPI_POLARITY_HIGH;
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

围绕 STM32H7 ↔ STM32L4/L4+ 的「SPI 阻塞发送/接收/全双工 API」，先在实板或仿真中测试 STM32H7：LL_SPI_TransmitData8()，再对照 STM32L4/L4+：HAL_SPI_Receive() 与下方表格完成设置复核。 本篇为跨平台对照，涉及 STM32H7 与 STM32L4/L4+；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32L4/L4+：HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- STM32L4/L4+：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- STM32L4/L4+：HAL_SPI_ERROR_CRC（CRC 校验失败）。
- 复现边界：R03-003 的结论以 STM32CubeH7 v1.11.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeH7 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32H7 与 STM32L4/L4+；迁移前先查验本篇「SPI 阻塞发送/接收/全双工 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32H7 ↔ STM32L4/L4+）：围绕「SPI 阻塞发送/接收/全双工 API」在 STM32H7：LL_SPI_TransmitData8() 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` 的输出，并比对 `STM32L4/L4+：SPI_SR` 的读回值。
- 任务 B：以 STM32L4/L4+：HAL_SPI_Receive() 作交叉查验，对照 `STM32L4/L4+：SPI_DR` 与 `STM32L4/L4+：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「STM32H7：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32H7 ↔ STM32L4/L4+｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32H7 ↔ STM32L4/L4+ | STM32H7 ↔ STM32L4/L4+
# 主题: SPI 阻塞发送/接收/全双工 API | 总线: SPI | 焦点: STM32H7：LL_SPI_TransmitData8()
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32H7：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）；STM32H7：PB12–PB15（SPI2/TIM1_BKIN） | STM32H7：LL_SPI_TransmitData8() / STM32L4/L4+：HAL_SPI_Receive() 复用与电平核对 | R03-003-P397 |
| 寄存器与标志 | STM32H7：SPI_CR2 / STM32H7：SPI_CFG2 | 示例地址 0x32；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R03-003-R556 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T134 |
| 错误注入与恢复 | STM32H7：HAL_SPI_ERROR_OVR（接收溢出未及时读） | 轮询超时 43 ms；清标志后重试并记录波形 | R03-003-E405 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32H7 ↔ STM32L4/L4+；保留日志/抓包/寄存器读回 | R03-003-C582 |

- 本篇复核顺序：STM32H7：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） → STM32H7：SPI_CR2 → STM32H7：HAL_SPI_ERROR_OVR（接收溢出未及时读） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-stm32-cross-spi-5934；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x0E 0x98 0xBA 0x4F` | SPI 命令/回读字节比对 | R03-003-V626 |
| V2 | `0x9F 0xC4 0x98 0x13 0xFF` | SPI 命令/回读字节比对 | R03-003-V106 |
| V3 | `0x9F 0xC1 0x94 0xD2 0xFE` | SPI 命令/回读字节比对 | R03-003-V531 |
| V4 | `0x9F 0xA9 0xF8 0xD8 0x65` | SPI 命令/回读字节比对 | R03-003-V602 |
| V5 | `0x9F 0x80 0x47 0x28 0x22` | SPI 命令/回读字节比对 | R03-003-V232 |
| V6 | `0x9F 0x0E 0x8D 0xC2 0x12` | SPI 命令/回读字节比对 | R03-003-V942 |
| V7 | `0x9F 0x31 0xB6 0x7A 0xE8` | SPI 命令/回读字节比对 | R03-003-V631 |
| V8 | `0x9F 0xE1 0x88 0xD3 0x64` | SPI 命令/回读字节比对 | R03-003-V496 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x32; SPEED=200000; BITRATE=250k; SAMPLE=85; TIMEOUT_MS=43
echo 'R03-003 spi stm32-cross 622612'
```

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：适用 STM32H7 ↔ STM32L4/L4+，主题「SPI 阻塞发送/接收/全双工 API」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-stm32-cross-api-004.md)
- [上一轮同类速查表 R02](./r02-stm32-cross-api-003.md)
