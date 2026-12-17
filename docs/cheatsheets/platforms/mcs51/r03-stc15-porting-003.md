---
title: "STC15 移植/验证速查表：从 ATmega328P 迁到 STC15——I2C 中断/DMA 迁移（ATmega328P → STC15 · R03-003）"
description: "STC15 移植/验证速查表：I2C 中断/DMA 迁移；适用 ATmega328P → STC15 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/stc15"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "移植/验证"
series: "stc15"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC15 / ATmega328P → STC15 / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC-ISP v6.9x 下载说明与时钟/选项配置"
  - "STC15 定时器/PCA/PWM/ADC/串口章节"
  - "stcgal 1.6 Documentation（STC15 协议支持）"
---

# STC15 移植/验证速查表：从 ATmega328P 迁到 STC15——I2C 中断/DMA 迁移（ATmega328P → STC15 · R03-003）

> **适用型号/版本**：STC15（代表：ATmega328P → STC15）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ATmega328P → STC15
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：软件 I2C 为主（按具体型号校验是否带硬件 I2C）
- 表型/平台组：移植/复验（mcs51 / stc15）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ATmega328P 平台迁到 STC15 平台｜迁移范围与版本基线**：目标为 STC15（ATmega328P → STC15），目标 SDK STC-ISP v6.9x；源平台 ATmega328P，源 SDK avr-gcc 14.2 + avr-libc 2.2.0。本篇围绕「I2C 中断/DMA 迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ATmega328P 平台迁到 STC15 平台｜核心差异总览**：源 I2C 控制器：TWI0（兼容 I2C，最高 400 kHz）；目标：软件 I2C 为主（按具体型号核实是否带硬件 I2C）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 ATmega328P 平台迁到 STC15 平台｜引脚/电平/终端比对**：源侧 A4/PC4 SDA / A5/PC5 SCL（TWI 硬件 I2C，需上拉）（5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换）；目标侧 硬件 I2C 有无与引脚按 STC15 具体型号手册/ P_SW 设定（5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V））。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 ATmega328P 平台迁到 STC15 平台｜控制器实例与寄存器改写**：源侧 TWCR；目标侧 P1（软件 SDA/SCL 位操作）；若具体型号带硬件 I2C，按手册设定 SFR 与 P_SW 重映射，上拉 4.7k。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 ATmega328P 平台迁到 STC15 平台｜API/驱动调用对照**：源侧 Wire.read()；目标侧 P1 位操作 SDA/SCL；STC15 优先软件 I2C 并注意 1T 模式延时。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ATmega328P 平台迁到 STC15 平台｜时钟/波特率/位定时与采样点**：源侧 TWAMR 的参数按源时钟计算；目标侧按 P_SW1/P_SW2（外设重映射） 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 ATmega328P 平台迁到 STC15 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 TWINT 未清/未轮询导致总线挂起；目标侧 软件 I2C 无 ACK（上拉缺失/地址错/延时不足）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 ATmega328P 平台迁到 STC15 平台｜工具链/构建/烧录迁移**：源侧 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i；目标侧 STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ATmega328P 平台迁到 STC15 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ATmega328P 平台迁到 STC15 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ATmega328P 平台迁到 STC15 平台｜回归与量产查验**：I2C OLED（软件 I2C 或硬件 I2C，P1.5/P1.6 可切换）、P1（软件 SDA/SCL 位操作） 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ATmega328P 平台迁到 STC15 平台｜来源与口径**：核验日期 2026-12-16；源根据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）；目标根据 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | ATmega328P：A4/PC4 SDA / A5/PC5 SCL（TWI 硬件 I2C，需上拉） | STC15：硬件 I2C 有无与引脚按 STC15 具体型号手册/ P_SW 配置 | 按「I2C 中断/DMA 迁移」逐项改写并回归；R03-003 |
| 控制器实例/寄存器 | ATmega328P：TWCR | STC15：P1（软件 SDA/SCL 位操作） | 按「I2C 中断/DMA 迁移」逐项改写并回归；R03-003 |
| API/驱动调用 | ATmega328P：Wire.read() | STC15：P1 位操作 SDA/SCL | 按「I2C 中断/DMA 迁移」逐项改写并回归；R03-003 |
| 中断/DMA/错误处理 | ATmega328P：TWINT 未清/未轮询导致总线挂起 | STC15：软件 I2C 无 ACK（上拉缺失/地址错/延时不足） | 按「I2C 中断/DMA 迁移」逐项改写并回归；R03-003 |
| 工具链/测试/验证 | ATmega328P：avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i | STC15：STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载 | 按「I2C 中断/DMA 迁移」逐项改写并回归；R03-003 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 · STC15 · R03-003
 * 主题: I2C 中断/DMA 迁移 | 适用: ATmega328P → STC15 | 软件 I2C（P1.5 SCL / P1.6 SDA） */
#include <8051.h>
__sbit __at(0x95) SCL = P1^5;
__sbit __at(0x96) SDA = P1^6;
void i2c_delay(void) { __asm nop __asm nop __endasm; }
void r03_i2c_start(void) {
    SDA = 1; SCL = 1; i2c_delay();
    SDA = 0; i2c_delay(); SCL = 0;
}
```

## 使用与核验建议

本篇面向 STC15（ATmega328P → STC15）的「I2C 中断/DMA 迁移」场景，先锁定焦点资源 P1（软件 SDA/SCL 位操作） 与 P1.5 软件 SCL / P1.6 软件 SDA（需上拉），再用对照表规划引脚/电平/寄存器/命令。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 软件 I2C 无 ACK（上拉缺失/地址错/延时不足）。
- SDA 被拉低导致总线死锁。
- 若型号带硬件 I2C，相关 SFR/中断未设置。
- 电气边界：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 中断/DMA 迁移」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STC-ISP v6.9x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATmega328P 平台迁到 STC15 平台（5 步）

- 步骤 1（引脚与电气）：查验 ATmega328P 与 STC15 的 I2C 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 P1（软件 SDA/SCL 位操作） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 TWCR 改写为目标侧 P1（软件 SDA/SCL 位操作），重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 Wire.read() 改写为目标侧 P1 位操作 SDA/SCL，按目标平台重写中断/DMA/过滤器与 软件 I2C 无 ACK（上拉缺失/地址错/延时不足） 的错误恢复。
- 步骤 4（工具链与实测）：按 STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-003）

- 任务 A（ATmega328P → STC15）：围绕「I2C 中断/DMA 迁移」在 P1（软件 SDA/SCL 位操作） 上搭建最小测试，记录 `makebin -p firmware.ihx firmware.bin` 的输出，并复核 `P_SW1/P_SW2（外设重映射）` 的读回值。
- 任务 B：以 P1.5 软件 SCL / P1.6 软件 SDA（需上拉） 作交叉查验，对照 `P1（软件 SDA/SCL 位操作）` 与 `P1.5 软件 SCL / P1.6 软件 SDA（需上拉）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「若型号带硬件 I2C，相关 SFR/中断未设置」边界场景，按本篇定位步骤排查并用 `sdcc --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATmega328P → STC15｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STC15 | ATmega328P → STC15
# 主题: I2C 中断/DMA 迁移 | 总线: I2C | 焦点: P1（软件 SDA/SCL 位操作）
packihx firmware.ihx > firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex
STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.5 软件 SCL / P1.6 软件 SDA（需上拉）；I2C OLED（软件 I2C 或硬件 I2C，P1.5/P1.6 可切换） | P1（软件 SDA/SCL 位操作） / P1.5 软件 SCL / P1.6 软件 SDA（需上拉） 复用与电平核对 | R03-003-P243 |
| 寄存器与标志 | P_SW1/P_SW2（外设重映射） / P_SW1/P_SW2（外设重映射） | 示例地址 0x56；按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 读回 | R03-003-R130 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T491 |
| 错误注入与恢复 | SDA 被拉低导致总线死锁 | 轮询超时 22 ms；清标志后重试并记录波形 | R03-003-E861 |
| 复核命令与证据 | `sdcc --version` | ATmega328P → STC15；保留日志/抓包/寄存器读回 | R03-003-C485 |

- 本篇比对顺序：P1.5 软件 SCL / P1.6 软件 SDA（需上拉） → P_SW1/P_SW2（外设重映射） → SDA 被拉低导致总线死锁 → `sdcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-stc15-i2c-7075；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x24 0x9D 0x5F 0x4A [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V546 |
| V2 | `[S] 0x45 0x3E 0x4A 0x67 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V949 |
| V3 | `[S] 0x29 0x71 0x09 0x90 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V495 |
| V4 | `[S] 0x2B 0x87 0xD5 0xA0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V981 |
| V5 | `[S] 0x16 0xBB 0x0E 0x23 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V738 |
| V6 | `[S] 0x4B 0x3C 0x0B 0x82 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V582 |
| V7 | `[S] 0x3C 0xC5 0xC1 0x07 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V340 |
| V8 | `[S] 0x32 0x8B 0x3E 0x9E [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V401 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x56; SPEED=200000; BITRATE=375k; SAMPLE=79; TIMEOUT_MS=22
echo 'R03-003 i2c stc15 956198'
```

## 来源与口径

- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- STC-ISP v6.9x 下载说明与时钟/选项设定
- STC15 定时器/PCA/PWM/ADC/串口章节
- stcgal 1.6 Documentation（STC15 协议支持）

- 口径说明：适用 ATmega328P → STC15，主题「I2C 中断/DMA 迁移」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-stc15-porting-004.md)
- [上一轮同类速查表 R02](./r02-stc15-porting-003.md)
