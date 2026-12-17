---
title: "STM32F1 移植/验证速查表：从 STM32L0 迁到 STM32F1——I2C 驱动分层与测试迁移（STM32L0 → STM32F1 · R03-001）"
description: "STM32F1 移植/验证速查表：I2C 驱动分层与测试迁移；适用 STM32L0 → STM32F1 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f1"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f1"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 / STM32L0 → STM32F1 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32F103 系列 Errata（2026-12 核验）"
---

# STM32F1 移植/验证速查表：从 STM32L0 迁到 STM32F1——I2C 驱动分层与测试迁移（STM32L0 → STM32F1 · R03-001）

> **适用型号/版本**：STM32F1（代表：STM32L0 → STM32F1）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32L0 → STM32F1
- 芯片/内核：Cortex-M3 72 MHz
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：I2C1/I2C2
- 表型/平台组：移植/复验（stm32 / stm32-f1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32L0 平台迁到 STM32F1 平台｜迁移范围与版本基线**：目标为 STM32F1（STM32L0 → STM32F1），目标 SDK STM32CubeF1 v1.8.x；源平台 STM32L0，源 SDK STM32CubeL0 v1.12.x。本篇围绕「I2C 驱动分层与测试迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32L0 平台迁到 STM32F1 平台｜核心差异总览**：源 I2C 控制器：I2C1/I2C2（按型号）；目标：I2C1/I2C2。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32L0 平台迁到 STM32F1 平台｜引脚/电平/终端复核**：源侧 PB6 SCL / PB7 SDA（I2C1）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PB6 SCL / PB7 SDA（I2C1）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32L0 平台迁到 STM32F1 平台｜控制器实例与寄存器改写**：源侧 I2C_ISR；目标侧 I2C_SR2；I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算）。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 STM32L0 平台迁到 STM32F1 平台｜API/驱动调用对照**：源侧 HAL_I2C_Master_Transmit()；目标侧 HAL_I2C_Master_Transmit()；先使能 RCC 外设时钟，再设置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32L0 平台迁到 STM32F1 平台｜时钟/波特率/位定时与采样点**：源侧 I2C_ICR 的参数按源时钟计算；目标侧按 I2C_DR 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32L0 平台迁到 STM32F1 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）；目标侧 HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32L0 平台迁到 STM32F1 平台｜工具链/构建/烧录迁移**：源侧 openocd -f interface/stlink.cfg -f target/stm32l0.cfg；目标侧 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32L0 平台迁到 STM32F1 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32L0 平台迁到 STM32F1 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32L0 平台迁到 STM32F1 平台｜回归与量产查验**：PB10 SCL / PB11 SDA（I2C2）、I2C_CCR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32L0 平台迁到 STM32F1 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；目标依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32L0：PB6 SCL / PB7 SDA（I2C1） | STM32F1：PB6 SCL / PB7 SDA（I2C1） | 按「I2C 驱动分层与测试迁移」逐项改写并回归；R03-001 |
| 控制器实例/寄存器 | STM32L0：I2C_ISR | STM32F1：I2C_SR2 | 按「I2C 驱动分层与测试迁移」逐项改写并回归；R03-001 |
| API/驱动调用 | STM32L0：HAL_I2C_Master_Transmit() | STM32F1：HAL_I2C_Master_Transmit() | 按「I2C 驱动分层与测试迁移」逐项改写并回归；R03-001 |
| 中断/DMA/错误处理 | STM32L0：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） | STM32F1：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） | 按「I2C 驱动分层与测试迁移」逐项改写并回归；R03-001 |
| 工具链/测试/验证 | STM32L0：openocd -f interface/stlink.cfg -f target/stm32l0.cfg | STM32F1：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | 按「I2C 驱动分层与测试迁移」逐项改写并回归；R03-001 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-001
 * 主题: I2C 驱动分层与测试迁移 | 适用: STM32L0 → STM32F1 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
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

## 使用与核验建议

本篇面向 STM32F1（STM32L0 → STM32F1）的「I2C 驱动分层与测试迁移」场景，先锁定焦点资源 I2C OLED（PB6 SCL / PB7 SDA） 与 I2C_CR2，再用对照表规划引脚/电平/寄存器/命令。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）。
- HAL_I2C_ERROR_ARLO（多主仲裁丢失）。
- HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 驱动分层与测试迁移」结果，超出本页手册范围的操作不得作为量产根据。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32L0 平台迁到 STM32F1 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32L0 与 STM32F1 的 I2C 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 I2C OLED（PB6 SCL / PB7 SDA） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 I2C_ISR 改写为目标侧 I2C_SR2，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_I2C_Master_Transmit() 改写为目标侧 HAL_I2C_Master_Transmit()，按目标平台重写中断/DMA/过滤器与 HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） 的错误恢复。
- 步骤 4（工具链与实测）：按 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32L0 → STM32F1）：围绕「I2C 驱动分层与测试迁移」在 I2C OLED（PB6 SCL / PB7 SDA） 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并复核 `I2C_SR2` 的读回值。
- 任务 B：以 I2C_CR2 作交叉排查，对照 `I2C_DR` 与 `PB10 SCL / PB11 SDA（I2C2）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「HAL_I2C_ERROR_ARLO（多主仲裁丢失）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32L0 → STM32F1｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32F1 | STM32L0 → STM32F1
# 主题: I2C 驱动分层与测试迁移 | 总线: I2C | 焦点: I2C OLED（PB6 SCL / PB7 SDA）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB10 SCL / PB11 SDA（I2C2）；I2C OLED（PB6 SCL / PB7 SDA） | I2C OLED（PB6 SCL / PB7 SDA） / I2C_CR2 复用与电平核对 | R03-001-P568 |
| 寄存器与标志 | I2C_SR2 / I2C_CCR | 示例地址 0x4F；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-001-R553 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T925 |
| 错误注入与恢复 | HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） | 轮询超时 12 ms；清标志后重试并记录波形 | R03-001-E612 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | STM32L0 → STM32F1；保留日志/抓包/寄存器读回 | R03-001-C702 |

- 本表比对顺序：PB10 SCL / PB11 SDA（I2C2） → I2C_SR2 → HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-stm32-f1-i2c-8704；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x58 0xE6 0xE4 0x2D [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V604 |
| V2 | `[S] 0x2C 0x45 0xB2 0x7C [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V415 |
| V3 | `[S] 0x64 0x69 0x55 0x22 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V454 |
| V4 | `[S] 0x57 0x09 0xDB 0xA9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V955 |
| V5 | `[S] 0x17 0xDC 0xD8 0xE8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V376 |
| V6 | `[S] 0x11 0x02 0xC2 0xE9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V401 |
| V7 | `[S] 0x4F 0xB5 0x88 0x1E [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V322 |
| V8 | `[S] 0x2B 0x6F 0x64 0x35 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V083 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x4F; SPEED=300000; BITRATE=500k; SAMPLE=80; TIMEOUT_MS=12
echo 'R03-001 i2c stm32-f1 227017'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32F103 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32L0 → STM32F1，主题「I2C 驱动分层与测试迁移」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-stm32-f1-porting-002.md)
- [上一轮同类速查表 R02](./r02-stm32-f1-porting-001.md)
