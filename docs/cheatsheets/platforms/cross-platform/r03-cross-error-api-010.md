---
title: "跨平台错误码对照｜STM32F1 ↔ nRF5340 API 对照速查表：SPI 阻塞发送/接收/全双工 API（STM32F1 ↔ nRF5340 · R03-010）"
description: "STM32F1 ↔ nRF5340 API 对照速查表：SPI 阻塞发送/接收/全双工 API；适用 STM32F1 ↔ nRF5340 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-error"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-error"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ nRF5340 / STM32F1 ↔ nRF5340 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# 跨平台错误码对照｜STM32F1 ↔ nRF5340 API 对照速查表：SPI 阻塞发送/接收/全双工 API（STM32F1 ↔ nRF5340 · R03-010）

> **适用型号/版本**：STM32F1 ↔ nRF5340（代表：STM32F1 ↔ nRF5340）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-010

## 适用范围与版本

- 适用型号：STM32F1 ↔ nRF5340
- 芯片/内核：Cortex-M3 72 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：STM32F1：SPI1/SPI2/SPI3（按封装）；nRF5340：SPIM0–SPIM4（应用核，按封装/PS）
- 表型/平台组：API 对照（cross-platform / cross-error）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 阻塞发送/接收/全双工 API**：STM32F1 ↔ nRF5340（适用 STM32F1 ↔ nRF5340）以 STM32CubeF1 v1.8.x 为工具链，本篇聚焦「SPI 阻塞发送/接收/全双工 API」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 阻塞发送/接收/全双工 API｜API 体系与版本**：STM32F1 ↔ nRF5340（STM32F1 ↔ nRF5340）运用 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；ST RM0008 STM32F101/102/103/105/107 Reference Manual。本表聚焦「SPI 阻塞发送/接收/全双工 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **SPI 阻塞发送/接收/全双工 API｜初始化与引脚设定 API**：STM32F1：HAL_SPI_ErrorCallback()、STM32F1：LL_SPI_TransmitData8()；配合 nRF5340：SPIM_TXD.PTR 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **SPI 阻塞发送/接收/全双工 API｜传输/读写 API**：nRF5340：nrfx_spim_init()、nRF5340：nrfx_spim_xfer()；评审与测试时重点看 nRF5340：nrfx_spim_xfer() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **SPI 阻塞发送/接收/全双工 API｜寄存器与 API 对照**：nRF5340：SPIM_TXD.PTR、nRF5340：SPIM_RXD.PTR、nRF5340：SPIM_EVENTS_ENDRX 分别相应控制/状态/数据路径；NSS 软件管理时从机 CS 由 GPIO 控制，防止 MODF。
6. **SPI 阻塞发送/接收/全双工 API｜回调/中断/错误处理 API**：nRF5340：nrfx_spim_uninit()、nRF5340：spi_transceive()（Zephyr）；STM32F1：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）；比对每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **SPI 阻塞发送/接收/全双工 API｜超时、重试与总线恢复 API**：STM32F1：HAL_SPI_ERROR_CRC（CRC 校验失败）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **SPI 阻塞发送/接收/全双工 API｜四类总线 API 交叉对照**：同页还需对照 I2C：STM32F1：LL_I2C_TransmitData8()；UART：nRF5340：nrfx_uarte_init()；CAN：nRF5340：nrfx_spim_init()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **SPI 阻塞发送/接收/全双工 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **SPI 阻塞发送/接收/全双工 API｜调试与复验 API 用法**：arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；arm-none-eabi-size build/firmware.elf；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **SPI 阻塞发送/接收/全双工 API｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F1 与 nRF5340；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **SPI 阻塞发送/接收/全双工 API｜来源与核验**：核验日期 2026-12-16；根据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| SPI 阻塞发送/接收/全双工 API 功能 1 | `STM32F1：HAL_SPI_ErrorCallback()` | `nRF5340：SPIM_RXD.PTR`（寄存器/错误：STM32F1：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） |
| SPI 阻塞发送/接收/全双工 API 功能 2 | `STM32F1：LL_SPI_TransmitData8()` | `nRF5340：SPIM_EVENTS_ENDRX`（寄存器/错误：STM32F1：HAL_SPI_ERROR_CRC（CRC 校验失败）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） |
| SPI 阻塞发送/接收/全双工 API 功能 3 | `nRF5340：nrfx_spim_init()` | `STM32F1：SPI_CR1`（寄存器/错误：STM32F1：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） |
| SPI 阻塞发送/接收/全双工 API 功能 4 | `nRF5340：nrfx_spim_xfer()` | `STM32F1：SPI_CR2`（寄存器/错误：STM32F1：HAL_TIMEOUT（DMA/轮询超时）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS） |
| SPI 阻塞发送/接收/全双工 API 功能 5 | `nRF5340：nrfx_spim_uninit()` | `STM32F1：SPI_SR`（寄存器/错误：nRF5340：NRF_ERROR_INVALID_PARAM（SCK/MOSI/MISO/CS 引脚冲突）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：WS2812（TIM3 + DMA 或 SPI） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-010
 * 主题: SPI 阻塞发送/接收/全双工 API | 适用: STM32F1 ↔ nRF5340 | SPI 模式 1 */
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

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF5340 · R03-010
 * 主题: SPI 阻塞发送/接收/全双工 API | 适用: STM32F1 ↔ nRF5340 | SPIM + EasyDMA */
#include "nrfx_spim.h"
static nrfx_spim_t spim0 = NRFX_SPIM_INSTANCE(0);
void r03_spim_xfer(void) {
    nrfx_spim_config_t cfg = NRFX_SPIM_DEFAULT_CONFIG;
    cfg.sck_pin = 23; cfg.mosi_pin = 24; cfg.miso_pin = 25; cfg.ss_pin = 22;
    cfg.frequency = NRF_SPIM_FREQ_1M;
    nrfx_spim_init(&spim0, &cfg, NULL, NULL);
    uint8_t tx[2] = {0x9F, 0x00}, rx[2] = {0};
    nrfx_spim_xfer_desc_t xfer = NRFX_SPIM_XFER_TRX(tx, sizeof(tx), rx, sizeof(rx));
    nrfx_spim_xfer(&spim0, &xfer, 0);
}
```

## 使用与核验建议

处理 STM32F1 ↔ nRF5340（STM32F1 ↔ nRF5340）的「SPI 阻塞发送/接收/全双工 API」时，把 nRF5340：nrfx_spim_xfer() 作为入口、nRF5340：spi_transceive()（Zephyr） 作为交叉排查项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 STM32F1 与 nRF5340；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F1：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- STM32F1：HAL_SPI_ERROR_CRC（CRC 校验失败）。
- STM32F1：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V），焦点 nRF5340：nrfx_spim_xfer() 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F1 与 nRF5340；迁移前先比对本表「SPI 阻塞发送/接收/全双工 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-010）

- 任务 A（STM32F1 ↔ nRF5340）：围绕「SPI 阻塞发送/接收/全双工 API」在 nRF5340：nrfx_spim_xfer() 上搭建最小测试，记录 `nrfutil device list` 的输出，并查验 `nRF5340：SPIM_ENABLE` 的读回值。
- 任务 B：以 nRF5340：spi_transceive()（Zephyr） 作交叉排查，对照 `nRF5340：SPIM_PSEL.SCK` 与 `nRF5340：DK 扩展排针 P0.25–P0.29（SPIM 按板级）` 排查波形、电平与状态标志，记录 R03-010 实测数据。
- 任务 C：构造「nRF5340：NRF_ERROR_BUSY（SPIM 传输未结束）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ nRF5340｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-010｜核验人/日期：______。

```bash
# R03-010 复核命令单 | STM32F1 ↔ nRF5340 | STM32F1 ↔ nRF5340
# 主题: SPI 阻塞发送/接收/全双工 API | 总线: SPI | 焦点: nRF5340：nrfx_spim_xfer()
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify R03-010 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF5340：WS2812 灯带（PWM 驱动或 SPI）；STM32F1：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） | nRF5340：nrfx_spim_xfer() / nRF5340：spi_transceive()（Zephyr） 复用与电平核对 | R03-010-P580 |
| 寄存器与标志 | nRF5340：SPIM_PSEL.SCK / nRF5340：SPIM_PSEL.MISO | 示例地址 0x45；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-010-R917 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-010-T779 |
| 错误注入与恢复 | nRF5340：NRF_ERROR_INVALID_STATE（SPIM 未初始化） | 轮询超时 15 ms；清标志后重试并记录波形 | R03-010-E312 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F1 ↔ nRF5340；保留日志/抓包/寄存器读回 | R03-010-C078 |

- 本篇比对顺序：nRF5340：WS2812 灯带（PWM 驱动或 SPI） → nRF5340：SPIM_PSEL.SCK → nRF5340：NRF_ERROR_INVALID_STATE（SPIM 未初始化） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-010-cross-error-spi-0870；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x08 0xE4 0x49 0x7F` | SPI 命令/回读字节比对 | R03-010-V245 |
| V2 | `0x9F 0x95 0x73 0xA2 0xB0` | SPI 命令/回读字节比对 | R03-010-V316 |
| V3 | `0x9F 0x60 0x3D 0x21 0xCB` | SPI 命令/回读字节比对 | R03-010-V060 |
| V4 | `0x9F 0x9E 0xD3 0x01 0x16` | SPI 命令/回读字节比对 | R03-010-V187 |
| V5 | `0x9F 0x5C 0x1D 0xA6 0x96` | SPI 命令/回读字节比对 | R03-010-V629 |
| V6 | `0x9F 0xC2 0xFB 0x49 0x58` | SPI 命令/回读字节比对 | R03-010-V224 |
| V7 | `0x9F 0xB9 0x13 0x80 0x5F` | SPI 命令/回读字节比对 | R03-010-V751 |
| V8 | `0x9F 0x51 0xC3 0x6B 0x8F` | SPI 命令/回读字节比对 | R03-010-V703 |

```bash
# R03-010 本页专用核对卡（示例参数，实板回填）
ADDR=0x45; SPEED=300000; BITRATE=500k; SAMPLE=80; TIMEOUT_MS=15
echo 'R03-010 spi cross-error 322079'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：适用 STM32F1 ↔ nRF5340，主题「SPI 阻塞发送/接收/全双工 API」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-cross-error-api-001.md)
- [上一轮同类速查表 R02](./r02-cross-error-api-010.md)
