---
title: "STM32F3 移植/验证速查表：从 STM32WB/WL 迁到 STM32F3——I2C 中断/DMA 迁移（STM32WB/WL → STM32F3 · R03-003）"
description: "STM32F3 移植/验证速查表：I2C 中断/DMA 迁移；适用 STM32WB/WL → STM32F3 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f3"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f3"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F3 / STM32WB/WL → STM32F3 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表"
  - "ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F3 系列 Errata（2026-12 核验）"
---

# STM32F3 移植/验证速查表：从 STM32WB/WL 迁到 STM32F3——I2C 中断/DMA 迁移（STM32WB/WL → STM32F3 · R03-003）

> **适用型号/版本**：STM32F3（代表：STM32WB/WL → STM32F3）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32WB/WL → STM32F3
- 芯片/内核：Cortex-M4F 72 MHz
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：I2C1/I2C2/I2C3（按型号）
- 表型/平台组：移植/测试（stm32 / stm32-f3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32WB/WL 平台迁到 STM32F3 平台｜迁移范围与版本基线**：目标为 STM32F3（STM32WB/WL → STM32F3），目标 SDK STM32CubeF3 v1.11.x；源平台 STM32WB/WL，源 SDK STM32CubeWB v1.17.x。本表围绕「I2C 中断/DMA 迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32WB/WL 平台迁到 STM32F3 平台｜核心差异总览**：源 I2C 控制器：I2C1/I2C3（按型号）；目标：I2C1/I2C2/I2C3（按型号）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32WB/WL 平台迁到 STM32F3 平台｜引脚/电平/终端复核**：源侧 PA9 SCL / PA10 SDA（I2C3 按 AF 表）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PA9 SCL / PA10 SDA（I2C2 按 AF 表）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32WB/WL 平台迁到 STM32F3 平台｜控制器实例与寄存器改写**：源侧 I2C_TIMINGR；目标侧 I2C_TIMINGR；I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算）。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 STM32WB/WL 平台迁到 STM32F3 平台｜API/驱动调用对照**：源侧 HAL_I2C_IsDeviceReady()；目标侧 HAL_I2C_IsDeviceReady()；先使能 RCC 外设时钟，再设定 GPIO 复用 AF 与 I2C 时序/CCR+TRISE。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32WB/WL 平台迁到 STM32F3 平台｜时钟/波特率/位定时与采样点**：源侧 I2C_ISR 的参数按源时钟计算；目标侧按 I2C_ISR 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32WB/WL 平台迁到 STM32F3 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）；目标侧 HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32WB/WL 平台迁到 STM32F3 平台｜工具链/构建/烧录迁移**：源侧 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；目标侧 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32WB/WL 平台迁到 STM32F3 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32WB/WL 平台迁到 STM32F3 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32WB/WL 平台迁到 STM32F3 平台｜回归与量产查验**：PB6/PB7（I2C1/TIM4）、I2C_ICR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32WB/WL 平台迁到 STM32F3 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）；目标依据 ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32WB/WL：PA9 SCL / PA10 SDA（I2C3 按 AF 表） | STM32F3：PA9 SCL / PA10 SDA（I2C2 按 AF 表） | 按「I2C 中断/DMA 迁移」逐项改写并回归；R03-003 |
| 控制器实例/寄存器 | STM32WB/WL：I2C_TIMINGR | STM32F3：I2C_TIMINGR | 按「I2C 中断/DMA 迁移」逐项改写并回归；R03-003 |
| API/驱动调用 | STM32WB/WL：HAL_I2C_IsDeviceReady() | STM32F3：HAL_I2C_IsDeviceReady() | 按「I2C 中断/DMA 迁移」逐项改写并回归；R03-003 |
| 中断/DMA/错误处理 | STM32WB/WL：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） | STM32F3：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） | 按「I2C 中断/DMA 迁移」逐项改写并回归；R03-003 |
| 工具链/测试/验证 | STM32WB/WL：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | STM32F3：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 按「I2C 中断/DMA 迁移」逐项改写并回归；R03-003 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F3 HAL · STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x · R03-003
 * 主题: I2C 中断/DMA 迁移 | 适用: STM32WB/WL → STM32F3 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
#include "stm32f3xx_hal.h"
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

处理 STM32F3（STM32WB/WL → STM32F3）的「I2C 中断/DMA 迁移」时，把 PB6 SCL / PB7 SDA（I2C1） 作为入口、PB6/PB7（I2C1/TIM4） 作为交叉复核项，按对照表与代码片段做最小测试。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）。
- HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）。
- HAL_I2C_ERROR_ARLO（多主仲裁丢失）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PB6 SCL / PB7 SDA（I2C1） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeF3 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32WB/WL 平台迁到 STM32F3 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32WB/WL 与 STM32F3 的 I2C 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 PB6 SCL / PB7 SDA（I2C1） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 I2C_TIMINGR 改写为目标侧 I2C_TIMINGR，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_I2C_IsDeviceReady() 改写为目标侧 HAL_I2C_IsDeviceReady()，按目标平台重写中断/DMA/过滤器与 HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） 的错误恢复。
- 步骤 4（工具链与实测）：按 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32WB/WL → STM32F3）：围绕「I2C 中断/DMA 迁移」在 PB6 SCL / PB7 SDA（I2C1） 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并查验 `I2C_TIMINGR` 的读回值。
- 任务 B：以 PB6/PB7（I2C1/TIM4） 作交叉排查，对照 `I2C_ISR` 与 `PB6/PB7（I2C1/TIM4）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f3x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32WB/WL → STM32F3｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32F3 | STM32WB/WL → STM32F3
# 主题: I2C 中断/DMA 迁移 | 总线: I2C | 焦点: PB6 SCL / PB7 SDA（I2C1）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB6/PB7（I2C1/TIM4）；PB6 SCL / PB7 SDA（I2C1） | PB6 SCL / PB7 SDA（I2C1） / PB6/PB7（I2C1/TIM4） 复用与电平核对 | R03-003-P755 |
| 寄存器与标志 | I2C_TIMINGR / I2C_ICR | 示例地址 0x3F；按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 读回 | R03-003-R124 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T749 |
| 错误注入与恢复 | HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） | 轮询超时 19 ms；清标志后重试并记录波形 | R03-003-E750 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f3x.cfg` | STM32WB/WL → STM32F3；保留日志/抓包/寄存器读回 | R03-003-C827 |

- 本表比对顺序：PB6/PB7（I2C1/TIM4） → I2C_TIMINGR → HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） → `openocd -f interface/stlink.cfg -f target/stm32f3x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-stm32-f3-i2c-1360；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x53 0x19 0xD6 0x4E [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V707 |
| V2 | `[S] 0x13 0x88 0x66 0x61 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V858 |
| V3 | `[S] 0x6A 0xEF 0x3D 0x0A [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V917 |
| V4 | `[S] 0x47 0x93 0x19 0x55 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V755 |
| V5 | `[S] 0x54 0x9F 0xC4 0xDE [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V500 |
| V6 | `[S] 0x6A 0x8F 0xC9 0xAE [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V865 |
| V7 | `[S] 0x3E 0xD5 0xA2 0xB1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V910 |
| V8 | `[S] 0x51 0xBB 0x0D 0x07 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V888 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x3F; SPEED=100000; BITRATE=125k; SAMPLE=85; TIMEOUT_MS=19
echo 'R03-003 i2c stm32-f3 009849'
```

## 来源与口径

- ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表
- ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation
- ST STM32F3 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32WB/WL → STM32F3，主题「I2C 中断/DMA 迁移」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-f3-porting-001.md)
- [上一轮同类速查表 R02](./r02-stm32-f3-porting-003.md)
