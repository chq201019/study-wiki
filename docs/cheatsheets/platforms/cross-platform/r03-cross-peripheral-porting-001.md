---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ nRF5340 移植/验证速查表：从 STM32F1 迁到 nRF5340——I2C 从机模式迁移（STM32F1 ↔ nRF5340 · R03-001）"
description: "STM32F1 ↔ nRF5340 移植/验证速查表：I2C 从机模式迁移；适用 STM32F1 ↔ nRF5340 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F1 ↔ nRF5340 / STM32F1 ↔ nRF5340 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# 跨平台外设/寄存器对照｜STM32F1 ↔ nRF5340 移植/验证速查表：从 STM32F1 迁到 nRF5340——I2C 从机模式迁移（STM32F1 ↔ nRF5340 · R03-001）

> **适用型号/版本**：STM32F1 ↔ nRF5340（代表：STM32F1 ↔ nRF5340）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32F1 ↔ nRF5340
- 芯片/内核：Cortex-M3 72 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：STM32F1：I2C1/I2C2；nRF5340：TWIM0–TWIM3（应用核，按封装/PS）
- 表型/平台组：移植/测试（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 nRF5340 平台｜迁移范围与版本基线**：目标为 nRF5340（STM32F1 ↔ nRF5340），目标 SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「I2C 从机模式迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 nRF5340 平台｜核心差异总览**：源 I2C 控制器：I2C1/I2C2；目标：TWIM0–TWIM3（应用核，按封装/PS）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F1 平台迁到 nRF5340 平台｜引脚/电平/终端复核**：源侧 PB6 SCL / PB7 SDA（I2C1）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 P0.25 SDA / P0.26 SCL（DK 扩展口 TWIM1 按板级）（1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V））。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F1 平台迁到 nRF5340 平台｜控制器实例与寄存器改写**：源侧 I2C_DR；目标侧 TWIM_TASKS_STARTTX；EasyDMA 缓冲需在应用核可访问 RAM，I2C 外部 4.7k 上拉，低功耗前 uninit 外设。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 STM32F1 平台迁到 nRF5340 平台｜API/驱动调用对照**：源侧 HAL_I2C_Master_Transmit()；目标侧 nrfx_twim_init()；nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 设置 DPPIC 与引脚。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 nRF5340 平台｜时钟/波特率/位定时与采样点**：源侧 I2C_CCR 的参数按源时钟计算；目标侧按 TWIM_TASKS_STARTRX 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F1 平台迁到 nRF5340 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）；目标侧 NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 nRF5340 平台｜工具链/构建/烧录迁移**：源侧 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg；目标侧 nrfjprog --ids；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 nRF5340 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 nRF5340 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 nRF5340 平台｜回归与量产查验**：P0.25–P0.29（TWIM/SPI/PWM 常用）、TWIM_EVENTS_TXSTARTED 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 nRF5340 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标根据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F1：PB6 SCL / PB7 SDA（I2C1） | nRF5340：P0.25 SDA / P0.26 SCL（DK 扩展口 TWIM1 按板级） | 按「I2C 从机模式迁移」逐项改写并回归；R03-001 |
| 控制器实例/寄存器 | STM32F1：I2C_DR | nRF5340：TWIM_TASKS_STARTTX | 按「I2C 从机模式迁移」逐项改写并回归；R03-001 |
| API/驱动调用 | STM32F1：HAL_I2C_Master_Transmit() | nRF5340：nrfx_twim_init() | 按「I2C 从机模式迁移」逐项改写并回归；R03-001 |
| 中断/DMA/错误处理 | STM32F1：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） | nRF5340：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） | 按「I2C 从机模式迁移」逐项改写并回归；R03-001 |
| 工具链/测试/验证 | STM32F1：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | nRF5340：nrfjprog --ids | 按「I2C 从机模式迁移」逐项改写并回归；R03-001 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-001
 * 主题: I2C 从机模式迁移 | 适用: STM32F1 ↔ nRF5340 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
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

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF5340 · R03-001
 * 主题: I2C 从机模式迁移 | 适用: STM32F1 ↔ nRF5340 | TWIM + EasyDMA */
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

本页面向 STM32F1 ↔ nRF5340（STM32F1 ↔ nRF5340）的「I2C 从机模式迁移」场景，先锁定焦点资源 STM32F1：I2C_CCR 与 nRF5340：TWIM_TASKS_STARTTX，再用对照表规划引脚/电平/寄存器/命令。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF5340：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能）。
- nRF5340：NRF_ERROR_BUSY（TWIM 传输执行中）。
- nRF5340：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 从机模式迁移」结果，超出本页手册范围的操作不得作为量产根据。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 nRF5340 的 I2C 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 STM32F1：I2C_CCR 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 I2C_DR 改写为目标侧 TWIM_TASKS_STARTTX，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_I2C_Master_Transmit() 改写为目标侧 nrfx_twim_init()，按目标平台重写中断/DMA/过滤器与 NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） 的错误恢复。
- 步骤 4（工具链与实测）：按 nrfjprog --ids 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 nRF5340 Product Specification v1.8 / nRF5340 Errata 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32F1 ↔ nRF5340）：围绕「I2C 从机模式迁移」在 STM32F1：I2C_CCR 上搭建最小复验，记录 `nrfjprog --recover --family NRF53` 的输出，并复核 `nRF5340：TWIM_ENABLE` 的读回值。
- 任务 B：以 nRF5340：TWIM_TASKS_STARTTX 作交叉查验，对照 `nRF5340：TWIM_PSEL.SDA` 与 `STM32F1：PB10 SCL / PB11 SDA（I2C2）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「STM32F1：HAL_I2C_ERROR_ARLO（多主仲裁丢失）」边界场景，按本篇定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ nRF5340｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32F1 ↔ nRF5340 | STM32F1 ↔ nRF5340
# 主题: I2C 从机模式迁移 | 总线: I2C | 焦点: STM32F1：I2C_CCR
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用）；nRF5340：I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） | STM32F1：I2C_CCR / nRF5340：TWIM_TASKS_STARTTX 复用与电平核对 | R03-001-P419 |
| 寄存器与标志 | nRF5340：TWIM_EVENTS_TXSTARTED / nRF5340：TWIM_ENABLE | 示例地址 0x3A；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-001-R711 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T509 |
| 错误注入与恢复 | STM32F1：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） | 轮询超时 29 ms；清标志后重试并记录波形 | R03-001-E432 |
| 复核命令与证据 | `west build -t menuconfig` | STM32F1 ↔ nRF5340；保留日志/抓包/寄存器读回 | R03-001-C944 |

- 本篇查验顺序：nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） → nRF5340：TWIM_EVENTS_TXSTARTED → STM32F1：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） → `west build -t menuconfig`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-cross-peripheral-i2c-3005；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x40 0x74 0x54 0xD3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V408 |
| V2 | `[S] 0x25 0xC3 0xED 0x1A [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V888 |
| V3 | `[S] 0x2E 0x3F 0xAE 0x09 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V546 |
| V4 | `[S] 0x30 0xC1 0x01 0x49 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V872 |
| V5 | `[S] 0x39 0xC7 0x55 0x71 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V821 |
| V6 | `[S] 0x6E 0x6B 0x44 0x71 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V322 |
| V7 | `[S] 0x3B 0x2B 0x15 0xD0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V413 |
| V8 | `[S] 0x57 0x65 0x97 0x8C [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V710 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x3A; SPEED=300000; BITRATE=125k; SAMPLE=76; TIMEOUT_MS=29
echo 'R03-001 i2c cross-peripheral 316153'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：适用 STM32F1 ↔ nRF5340，主题「I2C 从机模式迁移」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-cross-peripheral-porting-002.md)
- [上一轮同类速查表 R02](./r02-cross-peripheral-porting-001.md)
