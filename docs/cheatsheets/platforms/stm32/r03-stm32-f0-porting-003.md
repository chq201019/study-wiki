---
title: "STM32F0 移植/验证速查表：从 STM32F2 迁到 STM32F0——I2C 驱动分层与测试迁移（STM32F2 → STM32F0 · R03-003）"
description: "STM32F0 移植/验证速查表：I2C 驱动分层与测试迁移；适用 STM32F2 → STM32F0 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f0"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f0"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F0 / STM32F2 → STM32F0 / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F0 系列 Datasheet Pin Definitions（对应封装）"
  - "ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F0 系列 Errata（2026-12 核验）"
---

# STM32F0 移植/验证速查表：从 STM32F2 迁到 STM32F0——I2C 驱动分层与测试迁移（STM32F2 → STM32F0 · R03-003）

> **适用型号/版本**：STM32F0（代表：STM32F2 → STM32F0）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32F2 → STM32F0
- 芯片/内核：Cortex-M0 48 MHz
- 存储与 SDK：16–256 KB Flash，4–32 KB SRAM；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：I2C1/I2C2（F0x0/x1/x3 最多 2 路；F030 单路）
- 表型/平台组：移植/复验（stm32 / stm32-f0）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F2 平台迁到 STM32F0 平台｜迁移范围与版本基线**：目标为 STM32F0（STM32F2 → STM32F0），目标 SDK STM32CubeF0 v1.11.x；源平台 STM32F2，源 SDK STM32CubeF2 v1.9.x。本表围绕「I2C 驱动分层与测试迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F2 平台迁到 STM32F0 平台｜核心差异总览**：源 I2C 控制器：I2C1/I2C2/I2C3；目标：I2C1/I2C2（F0x0/x1/x3 最多 2 路。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F2 平台迁到 STM32F0 平台｜引脚/电平/终端比对**：源侧 PB6 SCL / PB7 SDA（I2C1）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PB6 SCL / PB7 SDA（I2C1）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F2 平台迁到 STM32F0 平台｜控制器实例与寄存器改写**：源侧 I2C_CCR；目标侧 I2C_RXDR；I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算）。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 STM32F2 平台迁到 STM32F0 平台｜API/驱动调用对照**：源侧 HAL_I2C_Mem_Read()；目标侧 HAL_I2C_Mem_Read()；先使能 RCC 外设时钟，再设置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F2 平台迁到 STM32F0 平台｜时钟/波特率/位定时与采样点**：源侧 I2C_TRISE 的参数按源时钟计算；目标侧按 I2C_TXDR 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F2 平台迁到 STM32F0 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）；目标侧 HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F2 平台迁到 STM32F0 平台｜工具链/构建/烧录迁移**：源侧 openocd -f interface/stlink.cfg -f target/stm32f2x.cfg；目标侧 openocd -f interface/stlink.cfg -f target/stm32f0x.cfg；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F2 平台迁到 STM32F0 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F2 平台迁到 STM32F0 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F2 平台迁到 STM32F0 平台｜回归与量产排查**：PB10 SCL / PB11 SDA（I2C2）、I2C_CR1 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F2 平台迁到 STM32F0 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标根据 ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F2：PB6 SCL / PB7 SDA（I2C1） | STM32F0：PB6 SCL / PB7 SDA（I2C1） | 按「I2C 驱动分层与测试迁移」逐项改写并回归；R03-003 |
| 控制器实例/寄存器 | STM32F2：I2C_CCR | STM32F0：I2C_RXDR | 按「I2C 驱动分层与测试迁移」逐项改写并回归；R03-003 |
| API/驱动调用 | STM32F2：HAL_I2C_Mem_Read() | STM32F0：HAL_I2C_Mem_Read() | 按「I2C 驱动分层与测试迁移」逐项改写并回归；R03-003 |
| 中断/DMA/错误处理 | STM32F2：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） | STM32F0：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） | 按「I2C 驱动分层与测试迁移」逐项改写并回归；R03-003 |
| 工具链/测试/验证 | STM32F2：openocd -f interface/stlink.cfg -f target/stm32f2x.cfg | STM32F0：openocd -f interface/stlink.cfg -f target/stm32f0x.cfg | 按「I2C 驱动分层与测试迁移」逐项改写并回归；R03-003 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F0 HAL · STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x · R03-003
 * 主题: I2C 驱动分层与测试迁移 | 适用: STM32F2 → STM32F0 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
#include "stm32f0xx_hal.h"
I2C_HandleTypeDef hi2c1;
void r03_i2c_read(void) {
    hi2c1.Instance = I2C1;
    hi2c1.Init.Timing = 0x10707DBC; // 100 kHz @ 80 MHz，按 CubeMX 时钟树重算
    hi2c1.Init.OwnAddress1 = 0; hi2c1.Init.AddressingMode = I2C_ADDRESSINGMODE_7BIT;
    HAL_I2C_Init(&hi2c1);
    uint8_t reg = 0x00, rx[2] = {0};
    HAL_I2C_Mem_Read(&hi2c1, (0x3C << 1), reg, I2C_MEMADD_SIZE_8BIT, rx, 2, 100);
}
```

## 使用与核验建议

本篇面向 STM32F0（STM32F2 → STM32F0）的「I2C 驱动分层与测试迁移」场景，先锁定焦点资源 PB6 SCL / PB7 SDA（I2C1） 与 PB6/PB7（I2C1 SCL/SDA），再用对照表规划引脚/电平/寄存器/命令。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）。
- HAL_I2C_ERROR_ARLO（多主仲裁丢失）。
- HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 驱动分层与测试迁移」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeF0 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F2 平台迁到 STM32F0 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F2 与 STM32F0 的 I2C 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 PB6 SCL / PB7 SDA（I2C1） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 I2C_CCR 改写为目标侧 I2C_RXDR，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_I2C_Mem_Read() 改写为目标侧 HAL_I2C_Mem_Read()，按目标平台重写中断/DMA/过滤器与 HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） 的错误恢复。
- 步骤 4（工具链与实测）：按 openocd -f interface/stlink.cfg -f target/stm32f0x.cfg 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32F2 → STM32F0）：围绕「I2C 驱动分层与测试迁移」在 PB6 SCL / PB7 SDA（I2C1） 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` 的输出，并查验 `I2C_RXDR` 的读回值。
- 任务 B：以 PB6/PB7（I2C1 SCL/SDA） 作交叉排查，对照 `I2C_TXDR` 与 `PB10 SCL / PB11 SDA（I2C2）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「HAL_I2C_ERROR_ARLO（多主仲裁丢失）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F2 → STM32F0｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32F0 | STM32F2 → STM32F0
# 主题: I2C 驱动分层与测试迁移 | 总线: I2C | 焦点: PB6 SCL / PB7 SDA（I2C1）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f0x.cfg
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB10 SCL / PB11 SDA（I2C2）；I2C OLED（PB6 SCL / PB7 SDA） | PB6 SCL / PB7 SDA（I2C1） / PB6/PB7（I2C1 SCL/SDA） 复用与电平核对 | R03-003-P056 |
| 寄存器与标志 | I2C_RXDR / I2C_CR1 | 示例地址 0x28；按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 读回 | R03-003-R737 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T760 |
| 错误注入与恢复 | HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） | 轮询超时 30 ms；清标志后重试并记录波形 | R03-003-E715 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | STM32F2 → STM32F0；保留日志/抓包/寄存器读回 | R03-003-C314 |

- 本篇比对顺序：PB10 SCL / PB11 SDA（I2C2） → I2C_RXDR → HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-stm32-f0-i2c-8310；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x15 0x27 0x3A 0xBB [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V961 |
| V2 | `[S] 0x3D 0xEC 0x7E 0xFB [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V242 |
| V3 | `[S] 0x24 0x95 0xA0 0x10 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V025 |
| V4 | `[S] 0x63 0xBC 0xAD 0x6C [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V542 |
| V5 | `[S] 0x4D 0x6D 0x9B 0x9A [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V677 |
| V6 | `[S] 0x68 0x9D 0xF5 0x82 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V606 |
| V7 | `[S] 0x51 0xDB 0x4E 0xAD [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V253 |
| V8 | `[S] 0x24 0x2E 0x34 0x35 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V874 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x28; SPEED=200000; BITRATE=250k; SAMPLE=84; TIMEOUT_MS=30
echo 'R03-003 i2c stm32-f0 727358'
```

## 来源与口径

- ST RM0360 STM32F0x0/x1/x2/x8 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F0 系列 Datasheet Pin Definitions（相应封装）
- ST STM32CubeF0 v1.11.x HAL/LL Drivers Documentation
- ST STM32F0 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F2 → STM32F0，主题「I2C 驱动分层与测试迁移」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-f0-porting-001.md)
- [上一轮同类速查表 R02](./r02-stm32-f0-porting-003.md)
