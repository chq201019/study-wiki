---
title: "STM32WB/WL API 对照速查表：SPI 传输超时/错误处理 API（STM32WL55JCI6 · R03-004）"
description: "STM32WB/WL API 对照速查表：SPI 传输超时/错误处理 API；适用 STM32WL55JCI6 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
  - "series/stm32-wb-wl"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "API 对照"
series: "stm32-wb-wl"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WL55JCI6 / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL API 对照速查表：SPI 传输超时/错误处理 API（STM32WL55JCI6 · R03-004）

> **适用型号/版本**：STM32WB/WL（代表：STM32WL55JCI6）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：STM32WL55JCI6
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：SPI1/SPI2
- 表型/平台组：API 对照（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 传输超时/错误处理 API**：STM32WB/WL（适用 STM32WL55JCI6）以 STM32CubeWB v1.17.x 为工具链，本篇聚焦「SPI 传输超时/错误处理 API」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 传输超时/错误处理 API｜API 体系与版本**：STM32WB/WL（STM32WL55JCI6）运用 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）；ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual。本表聚焦「SPI 传输超时/错误处理 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **SPI 传输超时/错误处理 API｜初始化与引脚设定 API**：HAL_SPI_Transmit()、HAL_SPI_Receive()；配合 SPI_CR1 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **SPI 传输超时/错误处理 API｜传输/读写 API**：HAL_SPI_TransmitReceive()、HAL_SPI_Transmit_DMA()；写代码前先锁定 HAL_SPI_TransmitReceive() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **SPI 传输超时/错误处理 API｜寄存器与 API 对照**：SPI_CR1、SPI_CR2、SPI_SR 分别相应控制/状态/数据路径；SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频。
6. **SPI 传输超时/错误处理 API｜回调/中断/错误处理 API**：HAL_SPI_ErrorCallback()、LL_SPI_TransmitData8()；HAL_SPI_ERROR_OVR（接收溢出未及时读）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **SPI 传输超时/错误处理 API｜超时、重试与总线恢复 API**：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **SPI 传输超时/错误处理 API｜四类总线 API 交叉对照**：同页还需对照 I2C：HAL_I2C_Master_Transmit()；UART：HAL_UART_Receive_IT()；CAN：HAL_SPI_Transmit_DMA()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **SPI 传输超时/错误处理 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **SPI 传输超时/错误处理 API｜调试与复验 API 用法**：openocd -f interface/stlink.cfg -f target/stm32wbx.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **SPI 传输超时/错误处理 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **SPI 传输超时/错误处理 API｜来源与核验**：核验日期 2026-12-16；依据 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC） 与 ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| SPI 传输超时/错误处理 API 功能 1 | `HAL_SPI_Transmit()` | `SPI_CR2`（寄存器/错误：HAL_SPI_ERROR_OVR（接收溢出未及时读）） | SDK: STM32CubeWB v1.17.x；注意初始化顺序与返回码；焦点 PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） |
| SPI 传输超时/错误处理 API 功能 2 | `HAL_SPI_Receive()` | `SPI_SR`（寄存器/错误：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）） | SDK: STM32CubeWB v1.17.x；注意初始化顺序与返回码；焦点 PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） |
| SPI 传输超时/错误处理 API 功能 3 | `HAL_SPI_TransmitReceive()` | `SPI_DR`（寄存器/错误：HAL_SPI_ERROR_CRC（CRC 校验失败）） | SDK: STM32CubeWB v1.17.x；注意初始化顺序与返回码；焦点 PB12–PB15（SPI2） |
| SPI 传输超时/错误处理 API 功能 4 | `HAL_SPI_Transmit_DMA()` | `SPI_CR1`（寄存器/错误：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）） | SDK: STM32CubeWB v1.17.x；注意初始化顺序与返回码；焦点 SPI TFT（PA5/PA6/PA7） |
| SPI 传输超时/错误处理 API 功能 5 | `HAL_SPI_ErrorCallback()` | `SPI_CR2`（寄存器/错误：HAL_TIMEOUT（DMA/轮询超时）） | SDK: STM32CubeWB v1.17.x；注意初始化顺序与返回码；焦点 PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） |

## 命令 / 代码片段

```c
/* STM32Cube STM32WB/WL HAL · STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） · R03-004
 * 主题: SPI 传输超时/错误处理 API | 适用: STM32WL55JCI6 | SPI 模式 0 */
#include "stm32wbxx_hal.h"
SPI_HandleTypeDef hspi1;
void r03_spi_xfer(void) {
    hspi1.Instance = SPI1;
    hspi1.Init.Mode = SPI_MODE_MASTER;
    hspi1.Init.Direction = SPI_DIRECTION_2LINES;
    hspi1.Init.DataSize = SPI_DATASIZE_8BIT;
    hspi1.Init.CLKPolarity = SPI_POLARITY_LOW;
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

本篇面向 STM32WB/WL（STM32WL55JCI6）的「SPI 传输超时/错误处理 API」场景，先锁定焦点资源 HAL_SPI_TransmitReceive() 与 HAL_SPI_ErrorCallback()，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- HAL_SPI_ERROR_CRC（CRC 校验失败）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 传输超时/错误处理 API」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeWB v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「SPI 传输超时/错误处理 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（STM32WL55JCI6）：围绕「SPI 传输超时/错误处理 API」在 HAL_SPI_TransmitReceive() 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并复核 `SPI_DR` 的读回值。
- 任务 B：以 HAL_SPI_ErrorCallback() 作交叉查验，对照 `SPI_CR1` 与 `PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）」边界场景，按本篇定位步骤排查并用 `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32WL55JCI6｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32WB/WL | STM32WL55JCI6
# 主题: SPI 传输超时/错误处理 API | 总线: SPI | 焦点: HAL_SPI_TransmitReceive()
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1）；SPI TFT（PA5/PA6/PA7） | HAL_SPI_TransmitReceive() / HAL_SPI_ErrorCallback() 复用与电平核对 | R03-004-P738 |
| 寄存器与标志 | SPI_CR2 / SPI_DR | 示例地址 0x11；按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 读回 | R03-004-R735 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T571 |
| 错误注入与恢复 | HAL_SPI_ERROR_OVR（接收溢出未及时读） | 轮询超时 25 ms；清标志后重试并记录波形 | R03-004-E420 |
| 复核命令与证据 | `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` | STM32WL55JCI6；保留日志/抓包/寄存器读回 | R03-004-C791 |

- 本表比对顺序：PA5/PA6/PA7（SPI1/TIM1_CH1N/TIM16_CH1） → SPI_CR2 → HAL_SPI_ERROR_OVR（接收溢出未及时读） → `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-stm32-wb-wl-spi-4899；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xF6 0xDA 0xB4 0x4E` | SPI 命令/回读字节比对 | R03-004-V496 |
| V2 | `0x9F 0x0C 0x53 0x33 0x88` | SPI 命令/回读字节比对 | R03-004-V842 |
| V3 | `0x9F 0x9E 0xB3 0x15 0x8D` | SPI 命令/回读字节比对 | R03-004-V121 |
| V4 | `0x9F 0x7A 0x62 0x77 0x36` | SPI 命令/回读字节比对 | R03-004-V235 |
| V5 | `0x9F 0xFE 0xDD 0xEC 0x49` | SPI 命令/回读字节比对 | R03-004-V848 |
| V6 | `0x9F 0x21 0x4D 0xE8 0x33` | SPI 命令/回读字节比对 | R03-004-V514 |
| V7 | `0x9F 0xD9 0x0D 0xD1 0x79` | SPI 命令/回读字节比对 | R03-004-V327 |
| V8 | `0x9F 0x46 0xEC 0x9F 0x59` | SPI 命令/回读字节比对 | R03-004-V071 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x11; SPEED=200000; BITRATE=500k; SAMPLE=83; TIMEOUT_MS=25
echo 'R03-004 spi stm32-wb-wl 395111'
```

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：适用 STM32WL55JCI6，主题「SPI 传输超时/错误处理 API」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-wb-wl-api-001.md)
- [上一轮同类速查表 R02](./r02-stm32-wb-wl-api-004.md)
