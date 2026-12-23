---
title: "STC8 移植/验证速查表：从 STC89 迁到 STC8：ADC/PWM 模拟外设（STC8H8K64U）"
description: "STC8 移植/验证速查表：从 STC89 迁到 STC8：ADC/PWM 模拟外设；适用 STC8H8K64U 与 Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC8 / STC8H8K64U / Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0"
sources:
  - "STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器"
  - "STC8G/STC8A Series Datasheet & STC8 用户手册（2026-12 核验）"
  - "STC-ISP v6.92 用户手册"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# STC8 移植/验证速查表：从 STC89 迁到 STC8：ADC/PWM 模拟外设（STC8H8K64U）

> **适用型号/版本**：STC8（代表型号：STC8H8K64U）｜ **SDK/工具链**：Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC8H8K64U（STC8）
- 芯片/内核：8051 1T 架构，最高 45 MHz（STC8H）；部分型号带硬件 USB
- 存储/SDK 版本：8–64 KB Flash，1–8 KB SRAM，EEPROM/IAP 按型号；Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器
- 表型/平台组：移植/验证（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **DMA 通道与缓存一致性**：源（STC89）STC89 存储/DMA：8–64 KB Flash，512 B–1280 B RAM，内置 EEPROM（RD+ 型号 8–32 KB）；目标（STC8）STC8 存储/DMA：8–64 KB Flash，1–8 KB SRAM，EEPROM/IAP 按型号；迁移动作/验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。
2. **电气与逻辑电平** — STC89 侧：STC89：5V（LE 后缀 3.3V）；P0 开漏需外接上拉；STC8 侧：STC8：1.9–5.5V（按型号）；支持 3.3V/5V 供电，GPIO 推挽/准双向/开漏/高阻；从 STC89 迁到 STC8 时执行并验收：列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地。
3. **外设寄存器模型**：源（STC89）源外设示例：GPIO 端口 P0–P3（P0/P1/P2/P3 锁存器（SFR 0x80/0x90/0xA0/0xB0）；PnM0/PnM1（STC15/8 模式寄存器））；定时器 0/1（TMOD / TCON / TH0 / TL0 / TH1 / TL1；AUXR（STC15/8 分频与 1T 控制））；目标（STC8）目标外设示例：GPIO 端口 P0–P3（P0/P1/P2/P3 锁存器（SFR 0x80/0x90/0xA0/0xB0）；PnM0/PnM1（STC15/8 模式寄存器））；定时器 0/1（TMOD / TCON / TH0 / TL0 / TH1 / TL1；AUXR（STC15/8 分频与 1T 控制））；迁移动作/验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
4. **ADC/PWM/定时器精度** — STC89 侧：STC89：5V（LE 后缀 3.3V）；P0 开漏需外接上拉；STC8 侧：STC8：1.9–5.5V（按型号）；支持 3.3V/5V 供电，GPIO 推挽/准双向/开漏/高阻；从 STC89 迁到 STC8 时执行并验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
5. **GPIO 上电默认态与输出驱动**：源（STC89）STC89 上电默认：5V（LE 后缀 3.3V）；P0 开漏需外接上拉；输出能力见数据手册；目标（STC8）STC8 上电默认：1.9–5.5V（按型号）；支持 3.3V/5V 供电，GPIO 推挽/准双向/开漏/高阻；输出能力见数据手册；迁移动作/验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
6. **烧录与调试** — STC89 侧：STC89：`sdcc -mmcs51 --model-large main.c`；STC8 侧：STC8：`sdcc -mmcs51 --model-large main.c`；从 STC89 迁到 STC8 时执行并验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
7. **引脚/排针映射**：源（STC89）源 STC89 代表引脚：P0.0–P0.7、P1.0–P1.7、P2.0–P2.7；目标（STC8）目标 STC8 代表引脚：P0.0–P0.7、P1.0–P1.7、P2.0–P2.7；迁移动作/验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器复核。
8. **GPIO 与外设 API** — STC89 侧：Keil C51：Keil: sfr P1 = 0x90; sbit LED = P1^0; LED = 0;；STC8 侧：Keil C51：Keil: sfr P1 = 0x90; sbit LED = P1^0; LED = 0;；从 STC89 迁到 STC8 时执行并验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 Keil C51 实现；保留统一超时/错误码。
9. **RTC/低功耗时钟**：源（STC89）STC89：8051 8-bit，12T/6T 双模式，最高 40 MHz（STC89 系列）；目标（STC8）STC8：8051 1T 架构，最高 45 MHz（STC8H）；部分型号带硬件 USB；迁移动作/验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间。
10. **中断优先级与实时性** — STC89 侧：STC89 中断/RTOS：Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0；STC8 侧：STC8 中断/RTOS：Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0；从 STC89 迁到 STC8 时执行并验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。
11. **存储与配置迁移**：源（STC89）STC89：8–64 KB Flash，512 B–1280 B RAM，内置 EEPROM（RD+ 型号 8–32 KB）；目标（STC8）STC8：8–64 KB Flash，1–8 KB SRAM，EEPROM/IAP 按型号；迁移动作/验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
12. **时钟与主频** — STC89 侧：STC89：8051 8-bit，12T/6T 双模式，最高 40 MHz（STC89 系列）；STC8 侧：STC8：8051 1T 架构，最高 45 MHz（STC8H）；部分型号带硬件 USB；从 STC89 迁到 STC8 时执行并验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。

## 对照表

| 迁移项 | 源平台：STC89 | 目标平台：STC8 | 迁移动作/验收 |
| --- | --- | --- | --- |
| DMA 通道与缓存一致性 | STC89 存储/DMA：8–64 KB Flash，512 B–1280 B RAM，内置 EEPROM（RD+ 型号 8–32 KB） | STC8 存储/DMA：8–64 KB Flash，1–8 KB SRAM，EEPROM/IAP 按型号 | 核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据 |
| 电气与逻辑电平 | STC89：5V（LE 后缀 3.3V）；P0 开漏需外接上拉 | STC8：1.9–5.5V（按型号）；支持 3.3V/5V 供电，GPIO 推挽/准双向/开漏/高阻 | 列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地 |
| 外设寄存器模型 | 源外设示例：GPIO 端口 P0–P3（P0/P1/P2/P3 锁存器（SFR 0x80/0x90/0xA0/0xB0）；PnM0/PnM1（STC15/8 模式寄存器））；定时器 0/1（TMOD / TCON / TH0 / TL0 / TH1 / TL1；AUXR（STC15/8 分频与 1T 控制）） | 目标外设示例：GPIO 端口 P0–P3（P0/P1/P2/P3 锁存器（SFR 0x80/0x90/0xA0/0xB0）；PnM0/PnM1（STC15/8 模式寄存器））；定时器 0/1（TMOD / TCON / TH0 / TL0 / TH1 / TL1；AUXR（STC15/8 分频与 1T 控制）） | 用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作 |
| ADC/PWM/定时器精度 | STC89：5V（LE 后缀 3.3V）；P0 开漏需外接上拉 | STC8：1.9–5.5V（按型号）；支持 3.3V/5V 供电，GPIO 推挽/准双向/开漏/高阻 | 核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准 |
| GPIO 上电默认态与输出驱动 | STC89 上电默认：5V（LE 后缀 3.3V）；P0 开漏需外接上拉；输出能力见数据手册 | STC8 上电默认：1.9–5.5V（按型号）；支持 3.3V/5V 供电，GPIO 推挽/准双向/开漏/高阻；输出能力见数据手册 | 列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换 |
| 烧录与调试 | STC89：'sdcc -mmcs51 --model-large main.c' | STC8：'sdcc -mmcs51 --model-large main.c' | 替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：STC8
# 主题：从 STC89 迁到 STC8：ADC/PWM 模拟外设
# Keil C51 编译（Keil C51 v9.61 / uVision 5）
UV4 -b project.uvproj -o build_log.txt
# SDCC 编译（SDCC 4.4.0）
sdcc -mmcs51 --model-large main.c
# 生成 HEX（SDCC 4.4.0）
packihx main.ihx > main.hex
# STC-ISP 下载（STC-ISP v6.92）
STC-ISP v6.92：选型号/串口/波特率 → 打开 hex → 下载 → 目标板断电再上电
```

## 使用与核验建议

在 STC8H8K64U 上落实「从 STC89 迁到 STC8：ADC/PWM 模拟外设」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：**DMA 通道与缓存一致性**：源（STC89）STC89 存储/DMA：8–64 KB Flash，512 B–1280 B RAM，内置 EEPROM（RD+ 型号 8–32 KB）；目标（STC8）STC8 存储/DMA：8–64 KB Flash，1–8 KB SRAM，EEPROM/IAP 按型号；迁移动作。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC8 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 STC89 迁到 STC8）

- 从 STC89 迁到 STC8 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 STC89 迁到 STC8 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 STC89 迁到 STC8 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 STC89 迁到 STC8 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 STC89 迁到 STC8 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器
- STC8G/STC8A Series Datasheet & STC8 用户手册（2026-12 核验）
- STC-ISP v6.92 用户手册
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-stc8-porting-004](./r01-stc8-porting-004.md)

---

**上一篇**：[STC8 移植/验证速查表：从 STC89 迁到 STC15：中断与定时器（STC8H4K64T](./r01-stc8-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8 工具链命令速查表：工程目录规范（STC8H8K64U）](./r01-stc8-toolchain-001.md)
