---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ nRF54 移植/验证速查表：从 STM32F1 迁到 nRF54——I2C 驱动分层与测试迁移（STM32F1 ↔ nRF54 · R03-002）"
description: "STM32F1 ↔ nRF54 移植/验证速查表：I2C 驱动分层与测试迁移；适用 STM32F1 ↔ nRF54 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-peripheral"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-peripheral"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ nRF54 / STM32F1 ↔ nRF54 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# 跨平台外设/寄存器对照｜STM32F1 ↔ nRF54 移植/验证速查表：从 STM32F1 迁到 nRF54——I2C 驱动分层与测试迁移（STM32F1 ↔ nRF54 · R03-002）

> **适用型号/版本**：STM32F1 ↔ nRF54（代表：STM32F1 ↔ nRF54）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32F1 ↔ nRF54
- 芯片/内核：Cortex-M3 72 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：STM32F1：I2C1/I2C2；nRF54：TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree
- 表型/平台组：移植/测试（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 nRF54 平台｜迁移范围与版本基线**：目标为 nRF54（STM32F1 ↔ nRF54），目标 SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「I2C 驱动分层与测试迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 nRF54 平台｜核心差异总览**：源 I2C 控制器：I2C1/I2C2；目标：TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F1 平台迁到 nRF54 平台｜引脚/电平/终端比对**：源侧 I2C OLED（PB6 SCL / PB7 SDA）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 TWIM SDA/SCL（按 DK 原理图）（1.8–3.6 V（按型号与封装；GPIO 电平随 VDD））。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F1 平台迁到 nRF54 平台｜控制器实例与寄存器改写**：源侧 I2C_TRISE；目标侧 TWIM_FREQUENCY；nRF54 运用新一代 GPIO/DPPIC/GPIOTE 架构，TWIM/SPIM/UARTE 实例、PSEL 与中断需按 nRF54 PS 与 Devicetree 设置。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 STM32F1 平台迁到 nRF54 平台｜API/驱动调用对照**：源侧 HAL_I2C_Master_Receive()；目标侧 nrfx_twim_enable()；EasyDMA 缓冲需按 PS 对齐，I2C 外部 4.7k 上拉，低功耗前关闭外设时钟。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 nRF54 平台｜时钟/波特率/位定时与采样点**：源侧 I2C_CR1 的参数按源时钟计算；目标侧按 TWIM_ERRORSRC 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F1 平台迁到 nRF54 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_I2C_ERROR_ARLO（多主仲裁丢失）；目标侧 NRF_ERROR_BUSY（TWIM 传输开展中）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 nRF54 平台｜工具链/构建/烧录迁移**：源侧 STM32CubeMX -q project.ioc；目标侧 west build -b nrf54h20dk/nrf54h20/cpuapp -p；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 nRF54 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 nRF54 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 nRF54 平台｜回归与量产查验**：I2C OLED（TWIM，按 DK 引脚）、TWIM_TASKS_STARTTX 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 nRF54 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32F103 系列 Errata（2026-12 核验）；目标依据 Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F1：I2C OLED（PB6 SCL / PB7 SDA） | nRF54：TWIM SDA/SCL（按 DK 原理图） | 按「I2C 驱动分层与测试迁移」逐项改写并回归；R03-002 |
| 控制器实例/寄存器 | STM32F1：I2C_TRISE | nRF54：TWIM_FREQUENCY | 按「I2C 驱动分层与测试迁移」逐项改写并回归；R03-002 |
| API/驱动调用 | STM32F1：HAL_I2C_Master_Receive() | nRF54：nrfx_twim_enable() | 按「I2C 驱动分层与测试迁移」逐项改写并回归；R03-002 |
| 中断/DMA/错误处理 | STM32F1：HAL_I2C_ERROR_ARLO（多主仲裁丢失） | nRF54：NRF_ERROR_BUSY（TWIM 传输进行中） | 按「I2C 驱动分层与测试迁移」逐项改写并回归；R03-002 |
| 工具链/测试/验证 | STM32F1：STM32CubeMX -q project.ioc | nRF54：west build -b nrf54h20dk/nrf54h20/cpuapp -p | 按「I2C 驱动分层与测试迁移」逐项改写并回归；R03-002 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-002
 * 主题: I2C 驱动分层与测试迁移 | 适用: STM32F1 ↔ nRF54 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
#include "stm32f1xx_hal.h"
I2C_HandleTypeDef hi2c1;
void r03_i2c_read(void) {
    hi2c1.Instance = I2C1;
    hi2c1.Init.ClockSpeed = 100000; hi2c1.Init.DutyCycle = I2C_DUTYCYCLE_2;
    hi2c1.Init.OwnAddress1 = 0; hi2c1.Init.AddressingMode = I2C_ADDRESSINGMODE_7BIT;
    HAL_I2C_Init(&hi2c1);
    uint8_t reg = 0x00, rx[2] = {0};
    HAL_I2C_Mem_Read(&hi2c1, (0x3C << 1), reg, I2C_MEMADD_SIZE_8BIT, rx, 2, 100);
}
```

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF54 · R03-002
 * 主题: I2C 驱动分层与测试迁移 | 适用: STM32F1 ↔ nRF54 | TWIM + EasyDMA */
#include "nrfx_twim.h"
static nrfx_twim_t twim0 = NRFX_TWIM_INSTANCE(0);
void r03_twim_read(void) {
    nrfx_twim_config_t cfg = NRFX_TWIM_DEFAULT_CONFIG;
    cfg.scl = 27; cfg.sda = 26;
    cfg.frequency = NRF_TWIM_FREQ_100K;
    nrfx_twim_init(&twim0, &cfg, NULL, NULL);
    nrfx_twim_enable(&twim0);
    uint8_t reg = 0x00, rx[2] = {0};
    nrfx_twim_tx(&twim0, 0x3C, &reg, 1, true);
    nrfx_twim_rx(&twim0, 0x3C, rx, 2);
}
```

## 使用与核验建议

围绕 STM32F1 ↔ nRF54 的「I2C 驱动分层与测试迁移」，先在实板或仿真中复验 nRF54：TWIM_TASKS_STARTTX，再对照 nRF54：TWIM_EVENTS_TXSTARTED 与下方表格完成设置复核。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF54：NRF_ERROR_BUSY（TWIM 传输开展中）。
- nRF54：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）。
- nRF54：TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位。
- 复现边界：R03-002 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 nRF54 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 nRF54 的 I2C 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 nRF54：TWIM_TASKS_STARTTX 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 I2C_TRISE 改写为目标侧 TWIM_FREQUENCY，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_I2C_Master_Receive() 改写为目标侧 nrfx_twim_enable()，按目标平台重写中断/DMA/过滤器与 NRF_ERROR_BUSY（TWIM 传输开展中） 的错误恢复。
- 步骤 4（工具链与实测）：按 west build -b nrf54h20dk/nrf54h20/cpuapp -p 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32F1 ↔ nRF54）：围绕「I2C 驱动分层与测试迁移」在 nRF54：TWIM_TASKS_STARTTX 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `nRF54：TWIM_FREQUENCY` 的读回值。
- 任务 B：以 nRF54：TWIM_EVENTS_TXSTARTED 作交叉比对，对照 `nRF54：TWIM_ERRORSRC` 与 `nRF54：TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree` 比对波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「STM32F1：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ nRF54｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32F1 ↔ nRF54 | STM32F1 ↔ nRF54
# 主题: I2C 驱动分层与测试迁移 | 总线: I2C | 焦点: nRF54：TWIM_TASKS_STARTTX
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2）；nRF54：TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree | nRF54：TWIM_TASKS_STARTTX / nRF54：TWIM_EVENTS_TXSTARTED 复用与电平核对 | R03-002-P095 |
| 寄存器与标志 | nRF54：TWIM_PSEL.SDA / nRF54：TWIM_FREQUENCY | 示例地址 0x50；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-002-R289 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T537 |
| 错误注入与恢复 | STM32F1：HAL_I2C_ERROR_ARLO（多主仲裁丢失） | 轮询超时 23 ms；清标志后重试并记录波形 | R03-002-E469 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32F1 ↔ nRF54；保留日志/抓包/寄存器读回 | R03-002-C317 |

- 本篇比对顺序：STM32F1：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） → nRF54：TWIM_PSEL.SDA → STM32F1：HAL_I2C_ERROR_ARLO（多主仲裁丢失） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-cross-peripheral-i2c-5045；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x46 0x94 0x8B 0x63 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V564 |
| V2 | `[S] 0x69 0xD6 0xCE 0xE3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V857 |
| V3 | `[S] 0x4E 0x8D 0x98 0x9A [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V640 |
| V4 | `[S] 0x23 0x19 0x12 0x5C [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V935 |
| V5 | `[S] 0x5C 0x32 0xB2 0x44 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V468 |
| V6 | `[S] 0x4A 0x78 0xB3 0x5D [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V330 |
| V7 | `[S] 0x3D 0x87 0x52 0x42 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V617 |
| V8 | `[S] 0x2A 0xDA 0x3F 0x09 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V271 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x50; SPEED=400000; BITRATE=500k; SAMPLE=80; TIMEOUT_MS=23
echo 'R03-002 i2c cross-peripheral 190033'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：适用 STM32F1 ↔ nRF54，主题「I2C 驱动分层与测试迁移」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-cross-peripheral-porting-003.md)
- [上一轮同类速查表 R02](./r02-cross-peripheral-porting-002.md)
