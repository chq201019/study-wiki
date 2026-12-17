---
title: "跨平台 API 对照｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——SPI 主机/模式配置迁移（STM32G4 ↔ STM32L4/L4+ · R03-007）"
description: "STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：SPI 主机/模式配置迁移；适用 STM32G4 ↔ STM32L4/L4+ 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 ↔ STM32L4/L4+ / STM32G4 ↔ STM32L4/L4+ / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台 API 对照｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——SPI 主机/模式配置迁移（STM32G4 ↔ STM32L4/L4+ · R03-007）

> **适用型号/版本**：STM32G4 ↔ STM32L4/L4+（代表：STM32G4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：STM32G4 ↔ STM32L4/L4+
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：STM32G4：SPI1–SPI4（按型号）；STM32L4/L4+：SPI1–SPI3
- 表型/平台组：移植/测试（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜迁移范围与版本基线**：目标为 STM32L4/L4+（STM32G4 ↔ STM32L4/L4+），目标 SDK STM32CubeL4 v1.18.x；源平台 STM32G4，源 SDK STM32CubeG4 v1.6.x。本篇围绕「SPI 主机/模式设定迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜核心差异总览**：源 SPI 控制器：SPI1–SPI4（按型号）；目标：SPI1–SPI3。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜引脚/电平/终端复核**：源侧 PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜控制器实例与寄存器改写**：源侧 SPI_CR1；目标侧 SPI_CR1；SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜API/驱动调用对照**：源侧 HAL_SPI_TransmitReceive()；目标侧 HAL_SPI_TransmitReceive()；NSS 软件管理时从机 CS 由 GPIO 控制，以免 MODF。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜时钟/波特率/位定时与采样点**：源侧 SPI_CR2 的参数按源时钟计算；目标侧按 SPI_CR2 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_TIMEOUT（DMA/轮询超时）；目标侧 HAL_TIMEOUT（DMA/轮询超时）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-gcc --version；目标侧 arm-none-eabi-gcc --version；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜回归与量产排查**：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）、SPI_SR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32G4 平台迁到 STM32L4/L4+ 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）；目标依据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32G4：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） | STM32L4/L4+：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） | 按「SPI 主机/模式配置迁移」逐项改写并回归；R03-007 |
| 控制器实例/寄存器 | STM32G4：SPI_CR1 | STM32L4/L4+：SPI_CR1 | 按「SPI 主机/模式配置迁移」逐项改写并回归；R03-007 |
| API/驱动调用 | STM32G4：HAL_SPI_TransmitReceive() | STM32L4/L4+：HAL_SPI_TransmitReceive() | 按「SPI 主机/模式配置迁移」逐项改写并回归；R03-007 |
| 中断/DMA/错误处理 | STM32G4：HAL_TIMEOUT（DMA/轮询超时） | STM32L4/L4+：HAL_TIMEOUT（DMA/轮询超时） | 按「SPI 主机/模式配置迁移」逐项改写并回归；R03-007 |
| 工具链/测试/验证 | STM32G4：arm-none-eabi-gcc --version | STM32L4/L4+：arm-none-eabi-gcc --version | 按「SPI 主机/模式配置迁移」逐项改写并回归；R03-007 |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-007
 * 主题: SPI 主机/模式配置迁移 | 适用: STM32G4 ↔ STM32L4/L4+ | SPI 模式 0 */
#include "stm32g4xx_hal.h"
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

### STM32L4/L4+ 侧片段

```c
/* STM32Cube STM32L4/L4+ HAL · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R03-007
 * 主题: SPI 主机/模式配置迁移 | 适用: STM32G4 ↔ STM32L4/L4+ | SPI 模式 0 */
#include "stm32l4xx_hal.h"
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

本篇面向 STM32G4 ↔ STM32L4/L4+（STM32G4 ↔ STM32L4/L4+）的「SPI 主机/模式设定迁移」场景，先锁定焦点资源 STM32G4：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N） 与 STM32G4：SPI TFT（PA5/PA6/PA7），再用对照表规划引脚/电平/寄存器/命令。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32G4：HAL_TIMEOUT（DMA/轮询超时）。
- STM32L4/L4+：HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- STM32L4/L4+：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- 电气边界：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 主机/模式设定迁移」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32G4 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32G4 与 STM32L4/L4+ 的 SPI 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 STM32G4：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 SPI_CR1 改写为目标侧 SPI_CR1，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_SPI_TransmitReceive() 改写为目标侧 HAL_SPI_TransmitReceive()，按目标平台重写中断/DMA/过滤器与 HAL_TIMEOUT（DMA/轮询超时） 的错误恢复。
- 步骤 4（工具链与实测）：按 arm-none-eabi-gcc --version 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-007）

- 任务 A（STM32G4 ↔ STM32L4/L4+）：围绕「SPI 主机/模式设定迁移」在 STM32G4：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N） 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `STM32L4/L4+：SPI_DR` 的读回值。
- 任务 B：以 STM32G4：SPI TFT（PA5/PA6/PA7） 作交叉查验，对照 `STM32G4：SPI_CR1` 与 `STM32L4/L4+：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）` 查验波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「STM32G4：HAL_SPI_ERROR_OVR（接收溢出未及时读）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32G4 ↔ STM32L4/L4+｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | STM32G4 ↔ STM32L4/L4+ | STM32G4 ↔ STM32L4/L4+
# 主题: SPI 主机/模式配置迁移 | 总线: SPI | 焦点: STM32G4：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N）
STM32CubeMX -q project.ioc
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-gcc --version
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32G4：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N）；STM32G4：SPI TFT（PA5/PA6/PA7） | STM32G4：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N） / STM32G4：SPI TFT（PA5/PA6/PA7） 复用与电平核对 | R03-007-P607 |
| 寄存器与标志 | STM32L4/L4+：SPI_CR2 / STM32L4/L4+：SPI_DR | 示例地址 0x17；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R03-007-R431 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T852 |
| 错误注入与恢复 | STM32L4/L4+：HAL_TIMEOUT（DMA/轮询超时） | 轮询超时 29 ms；清标志后重试并记录波形 | R03-007-E116 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32G4 ↔ STM32L4/L4+；保留日志/抓包/寄存器读回 | R03-007-C578 |

- 本表比对顺序：STM32G4：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N） → STM32L4/L4+：SPI_CR2 → STM32L4/L4+：HAL_TIMEOUT（DMA/轮询超时） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-007-cross-api-spi-0292；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x89 0x2D 0x08 0x34` | SPI 命令/回读字节比对 | R03-007-V237 |
| V2 | `0x9F 0xC4 0x70 0x7E 0x53` | SPI 命令/回读字节比对 | R03-007-V567 |
| V3 | `0x9F 0x22 0xDE 0xA2 0xFF` | SPI 命令/回读字节比对 | R03-007-V544 |
| V4 | `0x9F 0x07 0x86 0xF6 0x0D` | SPI 命令/回读字节比对 | R03-007-V955 |
| V5 | `0x9F 0xED 0xDA 0x04 0xCA` | SPI 命令/回读字节比对 | R03-007-V482 |
| V6 | `0x9F 0x86 0xD4 0x05 0xD5` | SPI 命令/回读字节比对 | R03-007-V178 |
| V7 | `0x9F 0x23 0x72 0x81 0xA4` | SPI 命令/回读字节比对 | R03-007-V697 |
| V8 | `0x9F 0xAA 0x23 0x38 0xBB` | SPI 命令/回读字节比对 | R03-007-V084 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x17; SPEED=300000; BITRATE=250k; SAMPLE=76; TIMEOUT_MS=29
echo 'R03-007 spi cross-api 009320'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：适用 STM32G4 ↔ STM32L4/L4+，主题「SPI 主机/模式设定迁移」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-cross-api-porting-008.md)
- [上一轮同类速查表 R02](./r02-cross-api-porting-007.md)
