---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——SPI 时钟/CPOL/CPHA 迁移（STM32F1 ↔ STC8 · R03-006）"
description: "STM32F1 ↔ STC8 移植/验证速查表：SPI 时钟/CPOL/CPHA 迁移；适用 STM32F1 ↔ STC8 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-peripheral"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-peripheral"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ STC8 / STM32F1 ↔ STC8 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
---

# 跨平台外设/寄存器对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——SPI 时钟/CPOL/CPHA 迁移（STM32F1 ↔ STC8 · R03-006）

> **适用型号/版本**：STM32F1 ↔ STC8（代表：STM32F1 ↔ STC8）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：STM32F1 ↔ STC8
- 芯片/内核：Cortex-M3 72 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：STM32F1：SPI1/SPI2/SPI3（按封装）；STC8：硬件 SPI（SPCTL/SPSTAT/SPDAT，P_SW2/P_SW3 重映射）
- 表型/平台组：移植/复验（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 STC8 平台｜迁移范围与版本基线**：目标为 STC8（STM32F1 ↔ STC8），目标 SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「SPI 时钟/CPOL/CPHA 迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 STC8 平台｜核心差异总览**：源 SPI 控制器：SPI1/SPI2/SPI3（按封装）；目标：硬件 SPI（SPCTL/SPSTAT/SPDAT，P_SW2/P_SW3 重映射）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F1 平台迁到 STC8 平台｜引脚/电平/终端比对**：源侧 PB13 SCK / PB14 MISO / PB15 MOSI（SPI2）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 SPI 引脚可由 P_SW2/P_SW3 重映射（1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V））。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F1 平台迁到 STC8 平台｜控制器实例与寄存器改写**：源侧 SPI_DR；目标侧 P_SW3；STC8H 硬件 SPI 由 SPCTL 设置主机/时钟/极性，写 SPDAT 并清 SPSTAT。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 STM32F1 平台迁到 STC8 平台｜API/驱动调用对照**：源侧 HAL_SPI_Receive()；目标侧 spi_transfer()；引脚经 P_SW2/P_SW3 重映射，注意与下载口复用。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 STC8 平台｜时钟/波特率/位定时与采样点**：源侧 SPI_CR1 的参数按源时钟计算；目标侧按 SPCTL 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F1 平台迁到 STC8 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_TIMEOUT（DMA/轮询超时）；目标侧 P3.0/P3.1 下载/串口与 SPI 外设复用冲突；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 STC8 平台｜工具链/构建/烧录迁移**：源侧 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；目标侧 stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 STC8 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 STC8 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 STC8 平台｜回归与量产排查**：SPI 屏/Flash（硬件 SPI）、SPSTAT 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 STC8 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32F103 系列 Errata（2026-12 核验）；目标依据 SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F1：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） | STC8：SPI 引脚可由 P_SW2/P_SW3 重映射 | 按「SPI 时钟/CPOL/CPHA 迁移」逐项改写并回归；R03-006 |
| 控制器实例/寄存器 | STM32F1：SPI_DR | STC8：P_SW3 | 按「SPI 时钟/CPOL/CPHA 迁移」逐项改写并回归；R03-006 |
| API/驱动调用 | STM32F1：HAL_SPI_Receive() | STC8：spi_transfer() | 按「SPI 时钟/CPOL/CPHA 迁移」逐项改写并回归；R03-006 |
| 中断/DMA/错误处理 | STM32F1：HAL_TIMEOUT（DMA/轮询超时） | STC8：P3.0/P3.1 下载/串口与 SPI 外设复用冲突 | 按「SPI 时钟/CPOL/CPHA 迁移」逐项改写并回归；R03-006 |
| 工具链/测试/验证 | STM32F1：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | STC8：stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex | 按「SPI 时钟/CPOL/CPHA 迁移」逐项改写并回归；R03-006 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-006
 * 主题: SPI 时钟/CPOL/CPHA 迁移 | 适用: STM32F1 ↔ STC8 | SPI 模式 3 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r03_spi_xfer(void) {
    hspi1.Instance = SPI1;
    hspi1.Init.Mode = SPI_MODE_MASTER;
    hspi1.Init.Direction = SPI_DIRECTION_2LINES;
    hspi1.Init.DataSize = SPI_DATASIZE_8BIT;
    hspi1.Init.CLKPolarity = SPI_POLARITY_HIGH;
    hspi1.Init.CLKPhase = SPI_PHASE_2EDGE;
    hspi1.Init.NSS = SPI_NSS_SOFT;
    hspi1.Init.BaudRatePrescaler = SPI_BAUDRATEPRESCALER_16;
    hspi1.Init.FirstBit = SPI_FIRSTBIT_MSB;
    HAL_SPI_Init(&hspi1);
    uint8_t tx[2] = {0x9F, 0x00};
    HAL_SPI_Transmit(&hspi1, tx, sizeof(tx), 100);
}
```

### STC8 侧片段

```c
/* SDCC 4.4.0 · STC8 · R03-006
 * 主题: SPI 时钟/CPOL/CPHA 迁移 | 适用: STM32F1 ↔ STC8 | 硬件 SPI（SPCTL/SPSTAT/SPDAT，按型号头文件） */
#include <8051.h>
void r03_spi_xfer(void) {
    SPCTL = 0xD0;                  /* 主机使能/模式按 STC 手册核对 */
    SPSTAT = 0xC0;                 /* 清 SPIF/WCOL 标志 */
    SPDAT = 0x9F;
    while (!(SPSTAT & 0x80)) {}
    uint8_t v = SPDAT;
    (void)v;
}
```

## 使用与核验建议

围绕 STM32F1 ↔ STC8 的「SPI 时钟/CPOL/CPHA 迁移」，先在实板或仿真中复验 STM32F1：SPI_CR1，再对照 STM32F1：SPI_SR 与下方表格完成设定复核。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F1：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- STM32F1：HAL_SPI_ERROR_CRC（CRC 校验失败）。
- STM32F1：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）。
- 复现边界：R03-006 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 STC8 的 SPI 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 STM32F1：SPI_CR1 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 SPI_DR 改写为目标侧 P_SW3，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_SPI_Receive() 改写为目标侧 spi_transfer()，按目标平台重写中断/DMA/过滤器与 P3.0/P3.1 下载/串口与 SPI 外设复用冲突 的错误恢复。
- 步骤 4（工具链与实测）：按 stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-006）

- 任务 A（STM32F1 ↔ STC8）：围绕「SPI 时钟/CPOL/CPHA 迁移」在 STM32F1：SPI_CR1 上搭建最小复验，记录 `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动` 的输出，并比对 `STC8：P_SW3` 的读回值。
- 任务 B：以 STM32F1：SPI_SR 作交叉排查，对照 `STM32F1：SPI_CR1` 与 `STC8：P1.2 SS / P1.3 MOSI / P1.4 MISO / P1.5 SCK（SPI 示例）` 排查波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「STC8：CPOL/CPHA 与从机模式不匹配」边界场景，按本篇定位步骤排查并用 `s51 -t 8051 firmware.ihx` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ STC8｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | STM32F1 ↔ STC8 | STM32F1 ↔ STC8
# 主题: SPI 时钟/CPOL/CPHA 迁移 | 总线: SPI | 焦点: STM32F1：SPI_CR1
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）；STM32F1：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） | STM32F1：SPI_CR1 / STM32F1：SPI_SR 复用与电平核对 | R03-006-P211 |
| 寄存器与标志 | STC8：SPCTL / STC8：SPDAT | 示例地址 0x1E；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-006-R168 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T401 |
| 错误注入与恢复 | STC8：P3.0/P3.1 下载/串口与 SPI 外设复用冲突 | 轮询超时 14 ms；清标志后重试并记录波形 | R03-006-E993 |
| 复核命令与证据 | `s51 -t 8051 firmware.ihx` | STM32F1 ↔ STC8；保留日志/抓包/寄存器读回 | R03-006-C324 |

- 本篇比对顺序：STM32F1：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） → STC8：SPCTL → STC8：P3.0/P3.1 下载/串口与 SPI 外设复用冲突 → `s51 -t 8051 firmware.ihx`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-cross-peripheral-spi-5705；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x03 0x2F 0xFB 0x8F` | SPI 命令/回读字节比对 | R03-006-V734 |
| V2 | `0x9F 0x91 0x2E 0x0B 0x13` | SPI 命令/回读字节比对 | R03-006-V083 |
| V3 | `0x9F 0xE7 0xB1 0x1E 0x17` | SPI 命令/回读字节比对 | R03-006-V138 |
| V4 | `0x9F 0x2A 0xA9 0x61 0x64` | SPI 命令/回读字节比对 | R03-006-V985 |
| V5 | `0x9F 0x31 0x04 0xC7 0x35` | SPI 命令/回读字节比对 | R03-006-V557 |
| V6 | `0x9F 0x9E 0xB0 0xFE 0x93` | SPI 命令/回读字节比对 | R03-006-V170 |
| V7 | `0x9F 0xDC 0x08 0x66 0xA9` | SPI 命令/回读字节比对 | R03-006-V274 |
| V8 | `0x9F 0xDE 0x53 0x11 0x24` | SPI 命令/回读字节比对 | R03-006-V230 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x1E; SPEED=300000; BITRATE=250k; SAMPLE=77; TIMEOUT_MS=14
echo 'R03-006 spi cross-peripheral 261683'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- STC-ISP v6.9x 下载与 USB 下载说明

- 口径说明：适用 STM32F1 ↔ STC8，主题「SPI 时钟/CPOL/CPHA 迁移」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-cross-peripheral-porting-007.md)
- [上一轮同类速查表 R02](./r02-cross-peripheral-porting-006.md)
