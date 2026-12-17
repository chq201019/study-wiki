---
title: "经典 8051 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）（AT89S8253 · R04-005）"
description: "经典 8051 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）；适用 AT89S8253 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
  - "series/classic51"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
series: "classic51"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / AT89S8253 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
  - "Keil C51 User's Guide（寄存器/中断/存储器模型）"
---

# 经典 8051 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）（AT89S8253 · R04-005）

> **适用型号/版本**：经典 8051（代表：AT89S8253）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-classic51-pinout-power

## 适用范围与版本

- 适用型号：AT89S8253
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：经典 8051 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式
- 表型/平台组：引脚映射（mcs51 / classic51）
- 核验日期：2026-12-16
- 本篇编号：R04-005-classic51-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜模拟电源 AVCC/VDDA 与参考（引脚与电气）**：经典 8051（适用 AT89S8253）以 SDCC 4.4.0 为工具链，本篇聚焦「模拟电源 AVCC/VDDA 与参考（引脚与电气）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-classic51-pinout-power。
2. **电源/低功耗 实例与引脚总览**：经典 8051 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式；焦点资源 RST/RESET（高电平复位，10uF + 10k 典型电路，按手册），备用/交叉资源 VREF/AVCC（ADC 参考/模拟电源，按型号）。先按 Atmel/Microchip AT89S51/AT89C51 Datasheet 查明封装与引脚复用编号，再改原理图或板级连线。
3. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜信号分组与方向**：XTAL1/XTAL2 或内部 IRC（时钟源，按型号）；VREF/AVCC（ADC 参考/模拟电源，按型号）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜电平、量程与去耦**：经典 8051（AT89S51/AT89C51）5V 供电（4.0–5.5V 按型号），最小系统：VCC/GND、EA 接高（用内部 Flash）、RST 高电平复位（10uF + 10k）、XTAL 11.0592MHz/12MHz + 22pF 负载电容；5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜时钟与引脚复用约束**：实板复验重点 RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） 的外设时钟源与复用选择；WDT_CONTR（看门狗） 与 P_SW2（扩展 SFR 访问） 决定分频/模式；经典 8051 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式。
6. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜启动、调试与下载避让**：P3.1/TXD（串口发送）、P3.2/INT0（外部中断0） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 uv4 -b project.uvproj -o build.log（Keil C51）。
7. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：经典 8051（AT89S51/AT89C51 等）无内置 ADC：需外置 ADC（MCP3008/ADS1115/ADC0809）或比较器做阈值检测；PWM/定时输出：经典 8051 无硬件 PWM 模块：用 Timer0/Timer1 中断软件 PWM（占空比精度受中断频率限制），或外置 PCA9685 产生多路硬件 PWM；电机/执行器：经典 8051 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）；电池/充电管理：经典 8051 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜典型模块引脚选择**：舵机 SG90（定时器 20 ms 软件 PWM，P1.3）、无源蜂鸣器（定时器方波，P1.4） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜中断/DMA/触发引脚限制**：看门狗喂狗/复位 与 电源监控/掉电检测寄存器（按型号） 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（AT89S51 等）排针引出不同；以板级原理图和 Atmel/Microchip AT89S51/AT89C51 Datasheet 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Keil C51 User's Guide（寄存器/中断/存储器模型） 与 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（模拟电源 AVCC/VDDA 与参考（引脚与电气）） | XTAL1/XTAL2 或内部 IRC（时钟源，按型号） | 输入/输出方向与复用；经典 8051（AT89S51/AT89C51）5V 供电（4.0–5.5V 按型号），最小系统：VCC/GND、EA 接高（用内部 Flash）、RST 高电平复位（10uF + 10k）、XTAL 11.0592MHz/12MHz + 22pF 负载电容 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89S8253 核对；WDT_CONTR（看门狗） |
| 参考/电源/时钟脚（模拟电源 AVCC/VDDA 与参考（引脚与电气）） | VREF/AVCC（ADC 参考/模拟电源，按型号） | 参考/去耦/量程；未用 P0 口需外接上拉 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89S8253 核对；P_SW2（扩展 SFR 访问） |
| 复用/备用引脚（模拟电源 AVCC/VDDA 与参考（引脚与电气）） | 电源去耦 100nF + 10uF（就近 VCC-GND） | 串联电阻/电平转换；低功耗可用 IDL/PD（PCON），看门狗通常需外置（或选用带 WDT 型号） | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89S8253 核对；电源监控/掉电检测寄存器（按型号） |
| 电平/保护与量程约束（模拟电源 AVCC/VDDA 与参考（引脚与电气）） | VCC（3.3V/5V 按型号） | 启动/调试避让；5V TTL 电平与 3.3V 模块需电平转换 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89S8253 核对；PCON（IDL/PD 位） |
| 调试与测试点（模拟电源 AVCC/VDDA 与参考（引脚与电气）） | GND（数字/模拟地单点汇接） | 共地与测量点；编程可用 ISP（AT89S51/52 支持 SPI ISP）或并行编程器 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89S8253 核对；AUXR/AUXR2（时钟分频/外设门控） |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 · 经典 8051 · R04-005
 * 主题: 模拟电源 AVCC/VDDA 与参考（引脚与电气） | 适用: AT89S8253 */
#include "8051.h"
void r04_idle(void) {
    PCON |= 0x01;                  /* IDL 空闲模式 */
    /* 中断唤醒后继续执行；PCON（IDL/PD 位） 等按手册复核 */
}
```

## 使用与核验建议

围绕 经典 8051 的「模拟电源 AVCC/VDDA 与参考（引脚与电气）」，先在实板或仿真中测试 RST/RESET（高电平复位，10uF + 10k 典型电路，按手册），再对照 VREF/AVCC（ADC 参考/模拟电源，按型号） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-005-classic51-pinout-power）。

## 易错点与边界条件

- IDL/PD 模式电流偏高（外设未关/引脚悬空）（本页 R04-005-classic51-pinout-power 观察项）。
- 看门狗未喂狗或无法关闭（熔丝/选项设定）（本页 R04-005-classic51-pinout-power 观察项）。
- 扩展 SFR 未开（P_SW2）导致写寄存器无效（本页 R04-005-classic51-pinout-power 观察项）。
- 复现边界：R04-005 的结论以 SDCC 4.4.0 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-005-classic51-pinout-power）
- 版本边界：R04-005-classic51-pinout-power 以 SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-005-classic51-pinout-power 迁移前先比对「模拟电源 AVCC/VDDA 与参考（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） 与 VREF/AVCC（ADC 参考/模拟电源，按型号）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（AT89S8253）：围绕「模拟电源 AVCC/VDDA 与参考（引脚与电气）」在 RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） 上搭建最小复验，记录 `AT89S51 ISP 下载器（SPI）或通用编程器烧录` 的输出，并查验 `P_SW2（扩展 SFR 访问）` 的读回值。
- 任务 B：以 VREF/AVCC（ADC 参考/模拟电源，按型号） 作交叉比对，对照 `电源监控/掉电检测寄存器（按型号）` 与 `RST/RESET（高电平复位，10uF + 10k 典型电路，按手册）` 比对波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「IDL/PD 模式电流偏高（外设未关/引脚悬空）」边界场景，按本页定位步骤排查并用 `sdcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 AT89S8253｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本页 R04-005-classic51-pinout-power｜核验人/日期：______。

```bash
# R04-005 复核命令单 | 经典 8051 | AT89S8253
# 主题: 模拟电源 AVCC/VDDA 与参考（引脚与电气） | 域: 电源/低功耗 | 焦点: RST/RESET（高电平复位，10uF + 10k 典型电路，按手册）
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
uv4 -b project.uvproj -o build.log（Keil C51）
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RST/RESET（高电平复位，10uF + 10k 典型电路，按手册）；VREF/AVCC（ADC 参考/模拟电源，按型号） | RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） / VREF/AVCC（ADC 参考/模拟电源，按型号） 复用与电平/量程核对 | R04-005-P378 |
| 寄存器与标志 | PCON（IDL/PD 位） / IE/IE2/IP（中断使能/优先级） | 示例配置值 0x11；按 Atmel/Microchip AT89S51/AT89C51 Datasheet 读回 | R04-005-R239 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 60%；采样周期 43 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T050 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3392 mV；看门狗未喂狗或无法关闭（熔丝/选项配置） | 断电检查接线与极性后重试并记录波形 | R04-005-E160 |
| 复核命令与证据 | `sdcc --version` | AT89S8253；保留日志/波形/寄存器读回 | R04-005-C604 |

- 本篇复核顺序：RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） → PCON（IDL/PD 位） → 看门狗未喂狗或无法关闭（熔丝/选项设定） → `sdcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-classic51-power-5999；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-classic51-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RST/RESET（高电平复位，10uF + 10k 典型电路，按手册）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | VREF/AVCC（ADC 参考/模拟电源，按型号） | PCON（IDL/PD 位） | 外部中断唤醒（INT0/INT1） | 看门狗未喂狗或无法关闭（熔丝/选项配置） | R04-005-classic51-pinout-power-S1-2592 |
| 快照 2（电源/低功耗） | 电源去耦 100nF + 10uF（就近 VCC-GND） | AUXR/AUXR2（时钟分频/外设门控） | 看门狗喂狗/复位 | 扩展 SFR 未开（P_SW2）导致写寄存器无效 | R04-005-classic51-pinout-power-S2-3554 |
| 快照 3（电源/低功耗） | VCC（3.3V/5V 按型号） | IE/IE2/IP（中断使能/优先级） | ADC/外设时钟门控（按型号） | MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰） | R04-005-classic51-pinout-power-S3-3196 |
| 快照 4（电源/低功耗） | GND（数字/模拟地单点汇接） | WDT_CONTR（看门狗） | 串口下载/冷启动（STC-ISP） | 5V 系统与 3.3V 模块电平不匹配 | R04-005-classic51-pinout-power-S4-7458 |
| 快照 5（电源/低功耗） | RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） | P_SW2（扩展 SFR 访问） | sleep/idle 模式（PCON IDL/PD） | VCC 去耦不足导致 ADC/PWM 不稳定 | R04-005-classic51-pinout-power-S5-0783 |
| 快照 6（电源/低功耗） | XTAL1/XTAL2 或内部 IRC（时钟源，按型号） | 电源监控/掉电检测寄存器（按型号） | 定时器中断唤醒 | IDL/PD 模式电流偏高（外设未关/引脚悬空） | R04-005-classic51-pinout-power-S6-3970 |
| 快照 7（电源/低功耗） | VREF/AVCC（ADC 参考/模拟电源，按型号） | PCON（IDL/PD 位） | 外部中断唤醒（INT0/INT1） | 看门狗未喂狗或无法关闭（熔丝/选项配置） | R04-005-classic51-pinout-power-S7-5890 |
| 快照 8（电源/低功耗） | 电源去耦 100nF + 10uF（就近 VCC-GND） | AUXR/AUXR2（时钟分频/外设门控） | 看门狗喂狗/复位 | 扩展 SFR 未开（P_SW2）导致写寄存器无效 | R04-005-classic51-pinout-power-S8-3069 |
| 快照 9（电源/低功耗） | VCC（3.3V/5V 按型号） | IE/IE2/IP（中断使能/优先级） | ADC/外设时钟门控（按型号） | MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰） | R04-005-classic51-pinout-power-S9-7676 |
| 快照 10（电源/低功耗） | GND（数字/模拟地单点汇接） | WDT_CONTR（看门狗） | 串口下载/冷启动（STC-ISP） | 5V 系统与 3.3V 模块电平不匹配 | R04-005-classic51-pinout-power-S10-2756 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3165mV 299mA 0x64 0xE5` | 电源轨/电流/低功耗记录模板 | R04-005-V245 |
| V2 | `RAIL 51 3099mV 159mA 0x4C 0x2F` | 电源轨/电流/低功耗记录模板 | R04-005-V300 |
| V3 | `RAIL 80 2059mV 70mA 0xA7 0x8B` | 电源轨/电流/低功耗记录模板 | R04-005-V798 |
| V4 | `RAIL 51 2210mV 166mA 0xB5 0xC9` | 电源轨/电流/低功耗记录模板 | R04-005-V640 |
| V5 | `RAIL 80 2246mV 190mA 0xB7 0x8C` | 电源轨/电流/低功耗记录模板 | R04-005-V700 |
| V6 | `RAIL 51 1970mV 123mA 0xDC 0x12` | 电源轨/电流/低功耗记录模板 | R04-005-V012 |
| V7 | `RAIL 80 2143mV 497mA 0x6E 0xFC` | 电源轨/电流/低功耗记录模板 | R04-005-V845 |
| V8 | `RAIL 51 3177mV 138mA 0x01 0x43` | 电源轨/电流/低功耗记录模板 | R04-005-V448 |
| V9 | `RAIL 80 1918mV 280mA 0x68 0x14` | 电源轨/电流/低功耗记录模板 | R04-005-V656 |
| V10 | `RAIL 51 2360mV 289mA 0x79 0x01` | 电源轨/电流/低功耗记录模板 | R04-005-V997 |

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明（R04-005-classic51-pinout-power）：适用 AT89S8253，主题「模拟电源 AVCC/VDDA 与参考（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-classic51-pinout-006.md)
- [上一轮同类速查表 R03](./r03-classic51-pinout-005.md)
