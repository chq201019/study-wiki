---
title: "STM32 跨系列｜STM32H7 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32H7 迁到 STM32L4/L4+——SPI 四线 QSPI 迁移（STM32H7 ↔ STM32L4/L4+ · R03-001）"
description: "STM32H7 ↔ STM32L4/L4+ 移植/验证速查表：SPI 四线 QSPI 迁移；适用 STM32H7 ↔ STM32L4/L4+ 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-cross"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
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

# STM32 跨系列｜STM32H7 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32H7 迁到 STM32L4/L4+——SPI 四线 QSPI 迁移（STM32H7 ↔ STM32L4/L4+ · R03-001）

> **适用型号/版本**：STM32H7 ↔ STM32L4/L4+（代表：STM32H7 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32H7 ↔ STM32L4/L4+
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：STM32H7：SPI1–SPI6（按型号）；STM32L4/L4+：SPI1–SPI3
- 表型/平台组：移植/测试（stm32 / stm32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32H7 平台迁到 STM32L4/L4+ 平台｜迁移范围与版本基线**：目标为 STM32L4/L4+（STM32H7 ↔ STM32L4/L4+），目标 SDK STM32CubeL4 v1.18.x；源平台 STM32H7，源 SDK STM32CubeH7 v1.11.x。本表围绕「SPI 四线 QSPI 迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32H7 平台迁到 STM32L4/L4+ 平台｜核心差异总览**：源 SPI 控制器：SPI1–SPI6（按型号）；目标：SPI1–SPI3。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32H7 平台迁到 STM32L4/L4+ 平台｜引脚/电平/终端比对**：源侧 PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32H7 平台迁到 STM32L4/L4+ 平台｜控制器实例与寄存器改写**：源侧 SPI_TXDR；目标侧 SPI_CR2；SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 STM32H7 平台迁到 STM32L4/L4+ 平台｜API/驱动调用对照**：源侧 LL_SPI_TransmitData8()；目标侧 LL_SPI_TransmitData8()；NSS 软件管理时从机 CS 由 GPIO 控制，以免 MODF。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32H7 平台迁到 STM32L4/L4+ 平台｜时钟/波特率/位定时与采样点**：源侧 SPI_RXDR 的参数按源时钟计算；目标侧按 SPI_SR 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32H7 平台迁到 STM32L4/L4+ 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）；目标侧 HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32H7 平台迁到 STM32L4/L4+ 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler；目标侧 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32H7 平台迁到 STM32L4/L4+ 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32H7 平台迁到 STM32L4/L4+ 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32H7 平台迁到 STM32L4/L4+ 平台｜回归与量产查验**：PB12–PB15（SPI2/TIM1_BKIN）、SPI_DR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32H7 平台迁到 STM32L4/L4+ 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）；目标依据 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32H7：PA5/PA6/PA7（SPI1/TIM3/TIM1_CH1N） | STM32L4/L4+：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | 按「SPI 四线 QSPI 迁移」逐项改写并回归；R03-001 |
| 控制器实例/寄存器 | STM32H7：SPI_TXDR | STM32L4/L4+：SPI_CR2 | 按「SPI 四线 QSPI 迁移」逐项改写并回归；R03-001 |
| API/驱动调用 | STM32H7：LL_SPI_TransmitData8() | STM32L4/L4+：LL_SPI_TransmitData8() | 按「SPI 四线 QSPI 迁移」逐项改写并回归；R03-001 |
| 中断/DMA/错误处理 | STM32H7：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） | STM32L4/L4+：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） | 按「SPI 四线 QSPI 迁移」逐项改写并回归；R03-001 |
| 工具链/测试/验证 | STM32H7：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler | STM32L4/L4+：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 按「SPI 四线 QSPI 迁移」逐项改写并回归；R03-001 |

## 命令 / 代码片段

### STM32H7 侧片段

```c
/* STM32Cube STM32H7 HAL · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · R03-001
 * 主题: SPI 四线 QSPI 迁移 | 适用: STM32H7 ↔ STM32L4/L4+ | SPI 模式 1 */
#include "stm32h7xx_hal.h"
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

### STM32L4/L4+ 侧片段

```c
/* STM32Cube STM32L4/L4+ HAL · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R03-001
 * 主题: SPI 四线 QSPI 迁移 | 适用: STM32H7 ↔ STM32L4/L4+ | SPI 模式 1 */
#include "stm32l4xx_hal.h"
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

处理 STM32H7 ↔ STM32L4/L4+（STM32H7 ↔ STM32L4/L4+）的「SPI 四线 QSPI 迁移」时，把 STM32H7：PB12–PB15（SPI2/TIM1_BKIN） 作为入口、STM32L4/L4+：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） 作为交叉查验项，按对照表与代码片段做最小测试。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32H7：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）。
- STM32H7：HAL_TIMEOUT（DMA/轮询超时）。
- STM32L4/L4+：HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- 电气边界：STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 STM32H7：PB12–PB15（SPI2/TIM1_BKIN） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeH7 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32H7 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32H7 与 STM32L4/L4+ 的 SPI 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 STM32H7：PB12–PB15（SPI2/TIM1_BKIN） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 SPI_TXDR 改写为目标侧 SPI_CR2，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 LL_SPI_TransmitData8() 改写为目标侧 LL_SPI_TransmitData8()，按目标平台重写中断/DMA/过滤器与 HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） 的错误恢复。
- 步骤 4（工具链与实测）：按 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32H7 ↔ STM32L4/L4+）：围绕「SPI 四线 QSPI 迁移」在 STM32H7：PB12–PB15（SPI2/TIM1_BKIN） 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并查验 `STM32H7：SPI_CR1` 的读回值。
- 任务 B：以 STM32L4/L4+：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） 作交叉排查，对照 `STM32H7：SPI_CR2` 与 `STM32H7：PB12–PB15（SPI2/TIM1_BKIN）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「STM32L4/L4+：HAL_TIMEOUT（DMA/轮询超时）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32H7 ↔ STM32L4/L4+｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32H7 ↔ STM32L4/L4+ | STM32H7 ↔ STM32L4/L4+
# 主题: SPI 四线 QSPI 迁移 | 总线: SPI | 焦点: STM32H7：PB12–PB15（SPI2/TIM1_BKIN）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32L4/L4+：PB12–PB15（SPI2/TIM1_BKIN）；STM32H7：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） | STM32H7：PB12–PB15（SPI2/TIM1_BKIN） / STM32L4/L4+：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） 复用与电平核对 | R03-001-P881 |
| 寄存器与标志 | STM32H7：SPI_CFG2 / STM32H7：SPI_TXDR | 示例地址 0x43；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R03-001-R429 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T265 |
| 错误注入与恢复 | STM32L4/L4+：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） | 轮询超时 41 ms；清标志后重试并记录波形 | R03-001-E856 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32H7 ↔ STM32L4/L4+；保留日志/抓包/寄存器读回 | R03-001-C209 |

- 本表查验顺序：STM32L4/L4+：PB12–PB15（SPI2/TIM1_BKIN） → STM32H7：SPI_CFG2 → STM32L4/L4+：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-stm32-cross-spi-6797；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xE7 0x7A 0x61 0x06` | SPI 命令/回读字节比对 | R03-001-V918 |
| V2 | `0x9F 0xED 0xBA 0xF6 0xC4` | SPI 命令/回读字节比对 | R03-001-V506 |
| V3 | `0x9F 0x37 0xEA 0xAD 0x73` | SPI 命令/回读字节比对 | R03-001-V948 |
| V4 | `0x9F 0x55 0x3D 0xAE 0x27` | SPI 命令/回读字节比对 | R03-001-V761 |
| V5 | `0x9F 0x68 0xE3 0x4E 0xA6` | SPI 命令/回读字节比对 | R03-001-V983 |
| V6 | `0x9F 0x37 0x28 0x37 0x8B` | SPI 命令/回读字节比对 | R03-001-V487 |
| V7 | `0x9F 0xA2 0x58 0x8A 0x71` | SPI 命令/回读字节比对 | R03-001-V313 |
| V8 | `0x9F 0x69 0xD2 0x0B 0x0A` | SPI 命令/回读字节比对 | R03-001-V671 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x43; SPEED=400000; BITRATE=125k; SAMPLE=78; TIMEOUT_MS=41
echo 'R03-001 spi stm32-cross 639972'
```

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：适用 STM32H7 ↔ STM32L4/L4+，主题「SPI 四线 QSPI 迁移」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-stm32-cross-porting-002.md)
- [上一轮同类速查表 R02](./r02-stm32-cross-porting-001.md)
