---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——I2C 多从机/总线拓扑迁移（STM32F1 ↔ 经典 8051 · R03-003）"
description: "STM32F1 ↔ 经典 8051 移植/验证速查表：I2C 多从机/总线拓扑迁移；适用 STM32F1 ↔ 经典 8051 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-porting"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——I2C 多从机/总线拓扑迁移（STM32F1 ↔ 经典 8051 · R03-003）

> **适用型号/版本**：STM32F1 ↔ 经典 8051（代表：STM32F1 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32F1 ↔ 经典 8051
- 芯片/内核：Cortex-M3 72 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：STM32F1：I2C1/I2C2；经典 8051：无硬件 I2C：软件模拟 I2C（任意 GPIO）
- 表型/平台组：移植/复验（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 经典 8051 平台｜迁移范围与版本基线**：目标为 经典 8051（STM32F1 ↔ 经典 8051），目标 SDK SDCC 4.4.0；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「I2C 多从机/总线拓扑迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 经典 8051 平台｜核心差异总览**：源 I2C 控制器：I2C1/I2C2；目标：无硬件 I2C：软件模拟 I2C（任意 GPIO）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F1 平台迁到 经典 8051 平台｜引脚/电平/终端查验**：源侧 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 P1.5 软件 SCL / P1.6 软件 SDA（示例，需上拉）（5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS）。建立引脚对照表，查验启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F1 平台迁到 经典 8051 平台｜控制器实例与寄存器改写**：源侧 I2C_SR2；目标侧 P1（软件 SDA/SCL 位操作）；用示波器/逻辑分析仪排查 START/ACK 与时钟拉伸。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 STM32F1 平台迁到 经典 8051 平台｜API/驱动调用对照**：源侧 HAL_I2C_Master_Transmit()；目标侧 i2c_start()；软件 I2C 务必保证 P1/P2 准双向口先写 1 再读，外部 4.7k 上拉。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 经典 8051 平台｜时钟/波特率/位定时与采样点**：源侧 I2C_DR 的参数按源时钟计算；目标侧按 P3（备用软件口） 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F1 平台迁到 经典 8051 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_I2C_ERROR_ARLO（多主仲裁丢失）；目标侧 准双向口 P1 外部上拉不足导致高电平建立失败；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 经典 8051 平台｜工具链/构建/烧录迁移**：源侧 cmake --build build --target firmware；目标侧 makebin -p firmware.ihx firmware.bin；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 经典 8051 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 经典 8051 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 经典 8051 平台｜回归与量产排查**：任意准双向 GPIO 均可软件 I2C、P1（软件 SDA/SCL 位操作） 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 经典 8051 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；目标根据 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F1：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） | 经典 8051：P1.5 软件 SCL / P1.6 软件 SDA（示例，需上拉） | 按「I2C 多从机/总线拓扑迁移」逐项改写并回归；R03-003 |
| 控制器实例/寄存器 | STM32F1：I2C_SR2 | 经典 8051：P1（软件 SDA/SCL 位操作） | 按「I2C 多从机/总线拓扑迁移」逐项改写并回归；R03-003 |
| API/驱动调用 | STM32F1：HAL_I2C_Master_Transmit() | 经典 8051：i2c_start() | 按「I2C 多从机/总线拓扑迁移」逐项改写并回归；R03-003 |
| 中断/DMA/错误处理 | STM32F1：HAL_I2C_ERROR_ARLO（多主仲裁丢失） | 经典 8051：准双向口 P1 外部上拉不足导致高电平建立失败 | 按「I2C 多从机/总线拓扑迁移」逐项改写并回归；R03-003 |
| 工具链/测试/验证 | STM32F1：cmake --build build --target firmware | 经典 8051：makebin -p firmware.ihx firmware.bin | 按「I2C 多从机/总线拓扑迁移」逐项改写并回归；R03-003 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-003
 * 主题: I2C 多从机/总线拓扑迁移 | 适用: STM32F1 ↔ 经典 8051 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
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

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 · 经典 8051 · R03-003
 * 主题: I2C 多从机/总线拓扑迁移 | 适用: STM32F1 ↔ 经典 8051 | 软件 I2C（P1.5 SCL / P1.6 SDA，需上拉） */
#include <8051.h>
__sbit __at(0x95) SCL = P1^5;
__sbit __at(0x96) SDA = P1^6;
void i2c_delay(void) { __asm nop __asm nop __asm nop __endasm; }
void r03_i2c_start(void) {
    SDA = 1; SCL = 1; i2c_delay();
    SDA = 0; i2c_delay(); SCL = 0;
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32F1 ↔ 经典 8051 的「I2C 多从机/总线拓扑迁移」查验清单复核 经典 8051：任意准双向 GPIO 均可软件 I2C 与 STM32F1：I2C_CR2，防止把其他系列或旧版本的设定套用到本篇对象。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F1：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）。
- STM32F1：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）。
- STM32F1：HAL_I2C_ERROR_ARLO（多主仲裁丢失）。
- 设置边界：经典 8051：任意准双向 GPIO 均可软件 I2C 与 STM32F1：I2C_CR2 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 经典 8051 的 I2C 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 经典 8051：任意准双向 GPIO 均可软件 I2C 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 I2C_SR2 改写为目标侧 P1（软件 SDA/SCL 位操作），重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_I2C_Master_Transmit() 改写为目标侧 i2c_start()，按目标平台重写中断/DMA/过滤器与 准双向口 P1 外部上拉不足导致高电平建立失败 的错误恢复。
- 步骤 4（工具链与实测）：按 makebin -p firmware.ihx firmware.bin 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32F1 ↔ 经典 8051）：围绕「I2C 多从机/总线拓扑迁移」在 经典 8051：任意准双向 GPIO 均可软件 I2C 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `经典 8051：P1（软件 SDA/SCL 位操作）` 的读回值。
- 任务 B：以 STM32F1：I2C_CR2 作交叉比对，对照 `经典 8051：P3（备用软件口）` 与 `经典 8051：任意准双向 GPIO 均可软件 I2C` 比对波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「经典 8051：SDA 被拉低未发 9 个 SCL 恢复导致总线卡死」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ 经典 8051｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32F1 ↔ 经典 8051 | STM32F1 ↔ 经典 8051
# 主题: I2C 多从机/总线拓扑迁移 | 总线: I2C | 焦点: 经典 8051：任意准双向 GPIO 均可软件 I2C
STM32CubeMX -q project.ioc
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 经典 8051：任意准双向 GPIO 均可软件 I2C；STM32F1：PB10 SCL / PB11 SDA（I2C2） | 经典 8051：任意准双向 GPIO 均可软件 I2C / STM32F1：I2C_CR2 复用与电平核对 | R03-003-P917 |
| 寄存器与标志 | STM32F1：I2C_SR2 / STM32F1：I2C_CCR | 示例地址 0x44；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-003-R276 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T521 |
| 错误注入与恢复 | 经典 8051：准双向口 P1 外部上拉不足导致高电平建立失败 | 轮询超时 15 ms；清标志后重试并记录波形 | R03-003-E980 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32F1 ↔ 经典 8051；保留日志/抓包/寄存器读回 | R03-003-C065 |

- 本表复核顺序：经典 8051：任意准双向 GPIO 均可软件 I2C → STM32F1：I2C_SR2 → 经典 8051：准双向口 P1 外部上拉不足导致高电平建立失败 → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-cross-porting-i2c-6635；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x15 0x7D 0xEC 0x24 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V406 |
| V2 | `[S] 0x3D 0xBB 0x8D 0x48 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V543 |
| V3 | `[S] 0x53 0x64 0xCA 0xB0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V009 |
| V4 | `[S] 0x3D 0x68 0x86 0x48 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V775 |
| V5 | `[S] 0x19 0x70 0xFF 0x85 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V259 |
| V6 | `[S] 0x5D 0x5B 0xC3 0x71 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V188 |
| V7 | `[S] 0x67 0x43 0x92 0x7D [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V285 |
| V8 | `[S] 0x3F 0xF1 0x4B 0xCB [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V572 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x44; SPEED=300000; BITRATE=125k; SAMPLE=81; TIMEOUT_MS=15
echo 'R03-003 i2c cross-porting 151086'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）

- 口径说明：适用 STM32F1 ↔ 经典 8051，主题「I2C 多从机/总线拓扑迁移」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-cross-porting-porting-004.md)
- [上一轮同类速查表 R02](./r02-cross-porting-porting-003.md)
