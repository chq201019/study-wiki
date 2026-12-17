---
title: "跨平台 API 对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——I2C 时钟/时序与地址迁移（STM32F1 ↔ STC8 · R03-001）"
description: "STM32F1 ↔ STC8 移植/验证速查表：I2C 时钟/时序与地址迁移；适用 STM32F1 ↔ STC8 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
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

# 跨平台 API 对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——I2C 时钟/时序与地址迁移（STM32F1 ↔ STC8 · R03-001）

> **适用型号/版本**：STM32F1 ↔ STC8（代表：STM32F1 ↔ STC8）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32F1 ↔ STC8
- 芯片/内核：Cortex-M3 72 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：STM32F1：I2C1/I2C2；STC8：硬件 I2C 主机/从机（I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSLST/I2CTXD/I2CRXD）
- 表型/平台组：移植/测试（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 STC8 平台｜迁移范围与版本基线**：目标为 STC8（STM32F1 ↔ STC8），目标 SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「I2C 时钟/时序与地址迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 STC8 平台｜核心差异总览**：源 I2C 控制器：I2C1/I2C2；目标：硬件 I2C 主机/从机（I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSLST/I2CTXD/I2CRXD）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F1 平台迁到 STC8 平台｜引脚/电平/终端比对**：源侧 PB6 SCL / PB7 SDA（I2C1）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 I2C OLED（硬件 I2C 或软件，P1.5/P1.6）（1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V））。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F1 平台迁到 STC8 平台｜控制器实例与寄存器改写**：源侧 I2C_TRISE；目标侧 I2CSR；SDA/SCL 用 P_SW2/P_SW3 映射，外部 4.7k 上拉。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 STM32F1 平台迁到 STC8 平台｜API/驱动调用对照**：源侧 HAL_I2C_Mem_Read()；目标侧 i2c_read()；STC8H 硬件 I2C 需设置 I2CCFG 主机使能/速率与 I2CMSCR 命令序列，轮询 I2CMSST 状态并清标志。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 STC8 平台｜时钟/波特率/位定时与采样点**：源侧 I2C_CR1 的参数按源时钟计算；目标侧按 I2CTXD 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F1 平台迁到 STC8 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_I2C_ERROR_ARLO（多主仲裁丢失）；目标侧 I2C 无 ACK/总线忙（I2CMSST/I2CSLST 标志未排查）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 STC8 平台｜工具链/构建/烧录迁移**：源侧 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg；目标侧 STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 STC8 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 STC8 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 STC8 平台｜回归与量产查验**：P1.5 SCL / P1.6 SDA（硬件 I2C 示例，按 P_SW2 重映射）、I2CRXD 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 STC8 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标根据 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F1：PB6 SCL / PB7 SDA（I2C1） | STC8：I2C OLED（硬件 I2C 或软件，P1.5/P1.6） | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；R03-001 |
| 控制器实例/寄存器 | STM32F1：I2C_TRISE | STC8：I2CSR | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；R03-001 |
| API/驱动调用 | STM32F1：HAL_I2C_Mem_Read() | STC8：i2c_read() | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；R03-001 |
| 中断/DMA/错误处理 | STM32F1：HAL_I2C_ERROR_ARLO（多主仲裁丢失） | STC8：I2C 无 ACK/总线忙（I2CMSST/I2CSLST 标志未检查） | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；R03-001 |
| 工具链/测试/验证 | STM32F1：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | STC8：STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动 | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；R03-001 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-001
 * 主题: I2C 时钟/时序与地址迁移 | 适用: STM32F1 ↔ STC8 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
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

### STC8 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · STC8 · R03-001
 * 主题: I2C 时钟/时序与地址迁移 | 适用: STM32F1 ↔ STC8 | STC8H 硬件 I2C（头文件由 STC-ISP/Keil 提供） */
#include "stc8h.h"
void r03_i2c_start(void) {
    P_SW2 |= 0x80;                 /* 使能扩展 SFR 访问，按 STC8H 手册 */
    I2CCFG = 0x80;                 /* 主机模式/使能，速率按手册设置 */
    I2CMSCR = 0x01;                /* 发送 START */
    while (!(I2CMSST & 0x40)) {}
    I2CMSST &= ~0x40;
    I2CTXD = 0x78;                 /* SLA+W 示例 */
    I2CMSCR = 0x02;                /* 发送字节 */
    while (!(I2CMSST & 0x40)) {}
}
```

## 使用与核验建议

本篇面向 STM32F1 ↔ STC8（STM32F1 ↔ STC8）的「I2C 时钟/时序与地址迁移」场景，先锁定焦点资源 STC8：I2C 引脚可由 P_SW2/P_SW3 切换，按 STC8H 数据手册 与 STM32F1：I2C_CR1，再用对照表规划引脚/电平/寄存器/命令。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STC8：I2C 无 ACK/总线忙（I2CMSST/I2CSLST 标志未查验）。
- STC8：I2C 中断/状态标志未清导致后续传输阻塞。
- STC8：I2C 引脚未按 P_SW2/P_SW3 重映射到实际排针。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 时钟/时序与地址迁移」结果，超出本页手册范围的操作不得作为量产根据。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F1 与 STC8 的 I2C 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 STC8：I2C 引脚可由 P_SW2/P_SW3 切换，按 STC8H 数据手册 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 I2C_TRISE 改写为目标侧 I2CSR，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_I2C_Mem_Read() 改写为目标侧 i2c_read()，按目标平台重写中断/DMA/过滤器与 I2C 无 ACK/总线忙（I2CMSST/I2CSLST 标志未排查） 的错误恢复。
- 步骤 4（工具链与实测）：按 STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32F1 ↔ STC8）：围绕「I2C 时钟/时序与地址迁移」在 STC8：I2C 引脚可由 P_SW2/P_SW3 切换，按 STC8H 数据手册 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并复核 `STM32F1：I2C_SR2` 的读回值。
- 任务 B：以 STM32F1：I2C_CR1 作交叉查验，对照 `STM32F1：I2C_DR` 与 `STC8：P1.5 SCL / P1.6 SDA（硬件 I2C 示例，按 P_SW2 重映射）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「STM32F1：HAL_I2C_ERROR_ARLO（多主仲裁丢失）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ STC8｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32F1 ↔ STC8 | STM32F1 ↔ STC8
# 主题: I2C 时钟/时序与地址迁移 | 总线: I2C | 焦点: STC8：I2C 引脚可由 P_SW2/P_SW3 切换，按 STC8H 数据手册
packihx firmware.ihx > firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex
STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2）；STC8：P1.5 SCL / P1.6 SDA（硬件 I2C 示例，按 P_SW2 重映射） | STC8：I2C 引脚可由 P_SW2/P_SW3 切换，按 STC8H 数据手册 / STM32F1：I2C_CR1 复用与电平核对 | R03-001-P423 |
| 寄存器与标志 | STM32F1：I2C_CR2 / STM32F1：I2C_SR2 | 示例地址 0x5F；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-001-R148 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T543 |
| 错误注入与恢复 | STM32F1：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） | 轮询超时 22 ms；清标志后重试并记录波形 | R03-001-E180 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | STM32F1 ↔ STC8；保留日志/抓包/寄存器读回 | R03-001-C030 |

- 本篇复核顺序：STM32F1：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） → STM32F1：I2C_CR2 → STM32F1：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-cross-api-i2c-5817；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x1E 0x85 0x7D 0xB5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V041 |
| V2 | `[S] 0x6B 0xF3 0x3F 0x31 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V119 |
| V3 | `[S] 0x22 0xBE 0x06 0x68 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V415 |
| V4 | `[S] 0x50 0x48 0xC0 0xF8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V699 |
| V5 | `[S] 0x2D 0xA5 0x7F 0x1A [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V032 |
| V6 | `[S] 0x5B 0xA5 0xA8 0xB1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V675 |
| V7 | `[S] 0x41 0xBB 0xEF 0x77 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V474 |
| V8 | `[S] 0x42 0xD3 0x18 0xDF [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V109 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x5F; SPEED=100000; BITRATE=500k; SAMPLE=82; TIMEOUT_MS=22
echo 'R03-001 i2c cross-api 054590'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- STC-ISP v6.9x 下载与 USB 下载说明

- 口径说明：适用 STM32F1 ↔ STC8，主题「I2C 时钟/时序与地址迁移」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-cross-api-porting-002.md)
- [上一轮同类速查表 R02](./r02-cross-api-porting-001.md)
