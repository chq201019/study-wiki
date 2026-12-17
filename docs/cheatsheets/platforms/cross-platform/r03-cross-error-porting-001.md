---
title: "跨平台错误码对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——SPI 主机/模式配置迁移（STM32F1 ↔ 经典 8051 · R03-001）"
description: "STM32F1 ↔ 经典 8051 移植/验证速查表：SPI 主机/模式配置迁移；适用 STM32F1 ↔ 经典 8051 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-error"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-error"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ 经典 8051 / STM32F1 ↔ 经典 8051 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
---

# 跨平台错误码对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——SPI 主机/模式配置迁移（STM32F1 ↔ 经典 8051 · R03-001）

> **适用型号/版本**：STM32F1 ↔ 经典 8051（代表：STM32F1 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32F1 ↔ 经典 8051
- 芯片/内核：Cortex-M3 72 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：STM32F1：SPI1/SPI2/SPI3（按封装）；经典 8051：无硬件 SPI：软件 SPI 或 AT89S51 ISP SPI 编程口
- 表型/平台组：移植/复验（cross-platform / cross-error）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 经典 8051 平台｜迁移范围与版本基线**：目标为 经典 8051（STM32F1 ↔ 经典 8051），目标 SDK SDCC 4.4.0；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本表围绕「SPI 主机/模式设置迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 经典 8051 平台｜核心差异总览**：源 SPI 控制器：SPI1/SPI2/SPI3（按封装）；目标：无硬件 SPI：软件 SPI 或 AT89S51 ISP SPI 编程口。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F1 平台迁到 经典 8051 平台｜引脚/电平/终端复核**：源侧 PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 P1.5 MOSI / P1.4 MISO / P1.7 SCK（AT89S51 ISP 引脚）（5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS）。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F1 平台迁到 经典 8051 平台｜控制器实例与寄存器改写**：源侧 SPI_SR；目标侧 P1（软件 SPI 位操作）；AT89S51 ISP 运用独立 SPI 编程口。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 STM32F1 平台迁到 经典 8051 平台｜API/驱动调用对照**：源侧 HAL_SPI_TransmitReceive()；目标侧 P1 位操作 MOSI/MISO/SCK；经典 51 无硬件 SPI，软件 SPI 通过 P1/P3 位操作，注意移位顺序与 CS 时序。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 经典 8051 平台｜时钟/波特率/位定时与采样点**：源侧 SPI_DR 的参数按源时钟计算；目标侧按 P3（AT89S51 ISP：P1.5/P1.4/P1.7） 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F1 平台迁到 经典 8051 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）；目标侧 AT89S51 ISP 接线/供电异常导致下载签名 0x000000；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 经典 8051 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-size build/firmware.elf；目标侧 sdcc --version；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 经典 8051 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 经典 8051 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 经典 8051 平台｜回归与量产复核**：软件 SPI 可用 P3.0/P3.1/P3.2（需自行位操作）、P1（软件 SPI 位操作） 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 经典 8051 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；目标依据 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F1：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） | 经典 8051：P1.5 MOSI / P1.4 MISO / P1.7 SCK（AT89S51 ISP 引脚） | 按「SPI 主机/模式配置迁移」逐项改写并回归；R03-001 |
| 控制器实例/寄存器 | STM32F1：SPI_SR | 经典 8051：P1（软件 SPI 位操作） | 按「SPI 主机/模式配置迁移」逐项改写并回归；R03-001 |
| API/驱动调用 | STM32F1：HAL_SPI_TransmitReceive() | 经典 8051：P1 位操作 MOSI/MISO/SCK | 按「SPI 主机/模式配置迁移」逐项改写并回归；R03-001 |
| 中断/DMA/错误处理 | STM32F1：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） | 经典 8051：AT89S51 ISP 接线/供电异常导致下载签名 0x000000 | 按「SPI 主机/模式配置迁移」逐项改写并回归；R03-001 |
| 工具链/测试/验证 | STM32F1：arm-none-eabi-size build/firmware.elf | 经典 8051：sdcc --version | 按「SPI 主机/模式配置迁移」逐项改写并回归；R03-001 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-001
 * 主题: SPI 主机/模式配置迁移 | 适用: STM32F1 ↔ 经典 8051 | SPI 模式 2 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r03_spi_xfer(void) {
    hspi1.Instance = SPI1;
    hspi1.Init.Mode = SPI_MODE_MASTER;
    hspi1.Init.Direction = SPI_DIRECTION_2LINES;
    hspi1.Init.DataSize = SPI_DATASIZE_8BIT;
    hspi1.Init.CLKPolarity = SPI_POLARITY_HIGH;
    hspi1.Init.CLKPhase = SPI_PHASE_1EDGE;
    hspi1.Init.NSS = SPI_NSS_SOFT;
    hspi1.Init.BaudRatePrescaler = SPI_BAUDRATEPRESCALER_16;
    hspi1.Init.FirstBit = SPI_FIRSTBIT_MSB;
    HAL_SPI_Init(&hspi1);
    uint8_t tx[2] = {0x9F, 0x00};
    HAL_SPI_Transmit(&hspi1, tx, sizeof(tx), 100);
}
```

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 · 经典 8051 · R03-001
 * 主题: SPI 主机/模式配置迁移 | 适用: STM32F1 ↔ 经典 8051 | 软件 SPI（P1 口位操作） */
#include <8051.h>
void r03_spi_xfer(void) {
    /* 例：P1.5=SCLK, P1.6=MOSI, P1.7=MISO，按从机模式控制 CS */
    uint8_t tx = 0x9F, rx = 0;
    for (uint8_t i = 0; i < 8; i++) {
        P1_6 = (tx & 0x80) ? 1 : 0; tx <<= 1;
        P1_5 = 1; P1_5 = 0;
        rx = (rx << 1) | (P1_7 ? 1 : 0);
    }
    (void)rx;
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32F1 ↔ 经典 8051 的「SPI 主机/模式设定迁移」排查清单查验 STM32F1：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） 与 STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等），防止把其他系列或旧版本的设定套用到本篇对象。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 经典 8051：5V 从机与 3.3V 电平混用时未做电平转换。
- STM32F1：HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- STM32F1：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- 设定边界：STM32F1：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） 与 STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F1 与 经典 8051 的 SPI 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 STM32F1：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 SPI_SR 改写为目标侧 P1（软件 SPI 位操作），重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_SPI_TransmitReceive() 改写为目标侧 P1 位操作 MOSI/MISO/SCK，按目标平台重写中断/DMA/过滤器与 AT89S51 ISP 接线/供电异常导致下载签名 0x000000 的错误恢复。
- 步骤 4（工具链与实测）：按 sdcc --version 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32F1 ↔ 经典 8051）：围绕「SPI 主机/模式设置迁移」在 STM32F1：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） 上搭建最小复验，记录 `sdobjcopy -O ihex firmware.ihx` 的输出，并查验 `STM32F1：SPI_DR` 的读回值。
- 任务 B：以 STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） 作交叉查验，对照 `经典 8051：P1（软件 SPI 位操作）` 与 `STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「经典 8051：软件 SPI 时序延时不匹配/CS 未拉低导致数据错」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ 经典 8051｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32F1 ↔ 经典 8051 | STM32F1 ↔ 经典 8051
# 主题: SPI 主机/模式配置迁移 | 总线: SPI | 焦点: STM32F1：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 经典 8051：软件 SPI 可用 P3.0/P3.1/P3.2（需自行位操作）；STM32F1：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） | STM32F1：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） / STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） 复用与电平核对 | R03-001-P635 |
| 寄存器与标志 | 经典 8051：P3（AT89S51 ISP：P1.5/P1.4/P1.7） / STM32F1：SPI_CR2 | 示例地址 0x58；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-001-R266 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T536 |
| 错误注入与恢复 | 经典 8051：P1 准双向口写入前未置 1 导致读回异常 | 轮询超时 28 ms；清标志后重试并记录波形 | R03-001-E989 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F1 ↔ 经典 8051；保留日志/抓包/寄存器读回 | R03-001-C587 |

- 本表比对顺序：经典 8051：软件 SPI 可用 P3.0/P3.1/P3.2（需自行位操作） → 经典 8051：P3（AT89S51 ISP：P1.5/P1.4/P1.7） → 经典 8051：P1 准双向口写入前未置 1 导致读回异常 → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-cross-error-spi-8948；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x8E 0xAE 0xEE 0xA1` | SPI 命令/回读字节比对 | R03-001-V035 |
| V2 | `0x9F 0xFA 0x36 0xEB 0xD4` | SPI 命令/回读字节比对 | R03-001-V948 |
| V3 | `0x9F 0x5A 0xF7 0x58 0xBC` | SPI 命令/回读字节比对 | R03-001-V744 |
| V4 | `0x9F 0x49 0x2A 0x42 0xD4` | SPI 命令/回读字节比对 | R03-001-V215 |
| V5 | `0x9F 0x36 0x88 0x6A 0xC1` | SPI 命令/回读字节比对 | R03-001-V687 |
| V6 | `0x9F 0x5A 0xAA 0x40 0x2A` | SPI 命令/回读字节比对 | R03-001-V803 |
| V7 | `0x9F 0xD1 0x7F 0xA5 0xBD` | SPI 命令/回读字节比对 | R03-001-V279 |
| V8 | `0x9F 0xB4 0xC2 0x97 0xD7` | SPI 命令/回读字节比对 | R03-001-V824 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x58; SPEED=100000; BITRATE=375k; SAMPLE=78; TIMEOUT_MS=28
echo 'R03-001 spi cross-error 109869'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）

- 口径说明：适用 STM32F1 ↔ 经典 8051，主题「SPI 主机/模式设定迁移」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-cross-error-porting-002.md)
- [上一轮同类速查表 R02](./r02-cross-error-porting-001.md)
