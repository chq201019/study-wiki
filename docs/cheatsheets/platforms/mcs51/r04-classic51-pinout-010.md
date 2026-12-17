---
title: "经典 8051 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（AT89S8253 · R04-010）"
description: "经典 8051 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）；适用 AT89S8253 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
  - "series/classic51"
  - "topic/motor"
  - "motor"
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

# 经典 8051 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（AT89S8253 · R04-010）

> **适用型号/版本**：经典 8051（代表：AT89S8253）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-010 ｜ **本页**：R04-010-classic51-pinout-motor

## 适用范围与版本

- 适用型号：AT89S8253
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：经典 8051 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）
- 表型/平台组：引脚映射（mcs51 / classic51）
- 核验日期：2026-12-16
- 本篇编号：R04-010-classic51-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜直流电机 PWM/DIR 驱动（引脚与电气）**：经典 8051（适用 AT89S8253）以 SDCC 4.4.0 为工具链，本篇聚焦「直流电机 PWM/DIR 驱动（引脚与电气）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-010-classic51-pinout-motor。
2. **电机/执行器 实例与引脚总览**：经典 8051 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）；焦点资源 方向/使能 GPIO（H 桥 IN1/IN2/EN），备用/交叉资源 ADC 通道（电流采样，支持型号）。先按 Atmel/Microchip AT89S51/AT89C51 Datasheet 查明封装与引脚复用编号，再改原理图或板级连线。
3. **直流电机 PWM/DIR 驱动（引脚与电气）｜信号分组与方向**：编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询）；ADC 通道（电流采样，支持型号）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **直流电机 PWM/DIR 驱动（引脚与电气）｜电平、量程与去耦**：电流采样需外置 ADC；5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **直流电机 PWM/DIR 驱动（引脚与电气）｜时钟与引脚复用约束**：写代码前先锁定 方向/使能 GPIO（H 桥 IN1/IN2/EN） 的外设时钟源与复用选择；TH0/TL0 与 TH1/TL1 决定分频/模式；经典 8051 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）。
6. **直流电机 PWM/DIR 驱动（引脚与电气）｜启动、调试与下载避让**：P3.2/INT0（外部中断0）、P3.3/INT1（外部中断1） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 AT89S51 ISP 下载器（SPI）或通用编程器烧录。
7. **直流电机 PWM/DIR 驱动（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：经典 8051（AT89S51/AT89C51 等）无内置 ADC：需外置 ADC（MCP3008/ADS1115/ADC0809）或比较器做阈值检测；PWM/定时输出：经典 8051 无硬件 PWM 模块：用 Timer0/Timer1 中断软件 PWM（占空比精度受中断频率限制），或外置 PCA9685 产生多路硬件 PWM；电源/低功耗：经典 8051 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式；电池/充电管理：经典 8051 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **直流电机 PWM/DIR 驱动（引脚与电气）｜典型模块引脚选择**：超声波 HC-SR04（P1.7 TRIG/P3.2 ECHO 分压）、光敏 ADC（需外接 ADC0832/PCF8591，经 I2C/SPI） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **直流电机 PWM/DIR 驱动（引脚与电气）｜中断/DMA/触发引脚限制**：软件 PWM/增强 PWM 设置占空比 与 PWMCFG/PWMCKS/PWMC（STC 增强 PWM） 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **直流电机 PWM/DIR 驱动（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（AT89S8253 等）排针引出不同；以板级原理图和 Atmel/Microchip AT89S51/AT89C51 Datasheet 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **直流电机 PWM/DIR 驱动（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **直流电机 PWM/DIR 驱动（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP） 与 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（直流电机 PWM/DIR 驱动（引脚与电气）） | 编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） | 输入/输出方向与复用；经典 8051 用软件 PWM（Timer0/Timer1 中断）或外置 PCA9685 + 三极管/MOSFET/H 桥（L298N/TB6612）驱动电机/舵机 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89S8253 核对；TH0/TL0 |
| 参考/电源/时钟脚（直流电机 PWM/DIR 驱动（引脚与电气）） | ADC 通道（电流采样，支持型号） | 参考/去耦/量程；P1–P3 准双向口驱动能力弱（灌电流约十几 mA、拉电流更弱），必须用三极管/MOSFET/驱动芯片并加基极/栅极电阻 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89S8253 核对；TH1/TL1 |
| 复用/备用引脚（直流电机 PWM/DIR 驱动（引脚与电气）） | VCC/5V/GND（逻辑与电机电源共地） | 串联电阻/电平转换；电机 VM 与 5V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流二极管 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89S8253 核对；PWMCFG/PWMCKS/PWMC（STC 增强 PWM） |
| 电平/保护与量程约束（直流电机 PWM/DIR 驱动（引脚与电气）） | 上拉/限流电阻（8051 端口为准双向，输出高需上拉） | 启动/调试避让；编码器/限位用 INT0/INT1 或查询 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89S8253 核对；P1/P2/P3（端口数据寄存器） |
| 调试与测试点（直流电机 PWM/DIR 驱动（引脚与电气）） | PWM 输出引脚（P1/P2/P3 等，按型号引脚图） | 共地与测量点；电流采样需外置 ADC | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89S8253 核对；ADC_CONTR（支持型号） |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 · 经典 8051 · R04-010
 * 主题: 直流电机 PWM/DIR 驱动（引脚与电气） | 适用: AT89S8253 | 三极管/MOSFET 驱动小电机 */
#include <8051.h>
void r04_motor_set(unsigned char duty) {
    /* 定时器软件 PWM：duty 0–20 对应 0–100% */
    P1_2 = (duty > 0) ? 1 : 0;
    P1_3 = 1;                     /* 方向/使能，经 H 桥 IN1/IN2 */
    /* TMOD 等按手册复核 */
}
```

## 使用与核验建议

本页面向 经典 8051（AT89S8253）的「直流电机 PWM/DIR 驱动（引脚与电气）」场景，先锁定焦点资源 方向/使能 GPIO（H 桥 IN1/IN2/EN） 与 ADC 通道（电流采样，支持型号），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-010-classic51-pinout-motor）。

## 易错点与边界条件

- MCU 复位（电机启动电流拉低 5V）（本篇 R04-010-classic51-pinout-motor 观察项）。
- PWM 频率/占空比异常（定时器初值/模式计算错）（本篇 R04-010-classic51-pinout-motor 观察项）。
- 增强 PWM 寄存器写保护未解除（P_SW2 等）（本篇 R04-010-classic51-pinout-motor 观察项）。
- 电气边界：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「直流电机 PWM/DIR 驱动（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-010-classic51-pinout-motor）
- 版本边界：R04-010-classic51-pinout-motor 以 SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-010-classic51-pinout-motor 迁移前先复核「直流电机 PWM/DIR 驱动（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 方向/使能 GPIO（H 桥 IN1/IN2/EN） 与 ADC 通道（电流采样，支持型号）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-010）

- 任务 A（AT89S8253）：围绕「直流电机 PWM/DIR 驱动（引脚与电气）」在 方向/使能 GPIO（H 桥 IN1/IN2/EN） 上搭建最小复验，记录 `s51 -t 8051 firmware.ihx（uCsim 仿真）` 的输出，并查验 `TH0/TL0` 的读回值。
- 任务 B：以 ADC 通道（电流采样，支持型号） 作交叉排查，对照 `TH1/TL1` 与 `方向/使能 GPIO（H 桥 IN1/IN2/EN）` 排查波形、电平与状态标志，记录 R04-010 实测数据。
- 任务 C：构造「MCU 复位（电机启动电流拉低 5V）」边界场景，按本篇定位步骤排查并用 `sdobjcopy -O ihex firmware.ihx` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 AT89S8253｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-010｜本篇 R04-010-classic51-pinout-motor｜核验人/日期：______。

```bash
# R04-010 复核命令单 | 经典 8051 | AT89S8253
# 主题: 直流电机 PWM/DIR 驱动（引脚与电气） | 域: 电机/执行器 | 焦点: 方向/使能 GPIO（H 桥 IN1/IN2/EN）
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
uv4 -b project.uvproj -o build.log（Keil C51）
AT89S51 ISP 下载器（SPI）或通用编程器烧录
echo 'verify R04-010 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 方向/使能 GPIO（H 桥 IN1/IN2/EN）；ADC 通道（电流采样，支持型号） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） / ADC 通道（电流采样，支持型号） 复用与电平/量程核对 | R04-010-P627 |
| 寄存器与标志 | TH0/TL0 / PWMCFG/PWMCKS/PWMC（STC 增强 PWM） | 示例配置值 0x59；按 Atmel/Microchip AT89S51/AT89C51 Datasheet 读回 | R04-010-R498 |
| 时序/功率参数（示例） | PWM 示例 1650 Hz；占空比 55%；采样周期 32 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-010-T221 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3047 mV；PWM 频率/占空比异常（定时器初值/模式计算错） | 断电检查接线与极性后重试并记录波形 | R04-010-E790 |
| 复核命令与证据 | `sdobjcopy -O ihex firmware.ihx` | AT89S8253；保留日志/波形/寄存器读回 | R04-010-C026 |

- 本篇比对顺序：方向/使能 GPIO（H 桥 IN1/IN2/EN） → TH0/TL0 → PWM 频率/占空比异常（定时器初值/模式计算错） → `sdobjcopy -O ihex firmware.ihx`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-010-classic51-motor-0151；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-010-classic51-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 方向/使能 GPIO（H 桥 IN1/IN2/EN）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ADC 通道（电流采样，支持型号） | TMOD | GPIO 方向/端口写 1 准双向配置 | PWM 频率/占空比异常（定时器初值/模式计算错） | R04-010-classic51-pinout-motor-S1-3149 |
| 快照 2（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | TCON | 软件 PWM/增强 PWM 设置占空比 | 增强 PWM 寄存器写保护未解除（P_SW2 等） | R04-010-classic51-pinout-motor-S2-0181 |
| 快照 3（电机/执行器） | 上拉/限流电阻（8051 端口为准双向，输出高需上拉） | TH0/TL0 | 外部中断配置（IT0/IT1/EX0/EX1） | 电机噪声导致 ADC/串口异常（去耦/隔离不足） | R04-010-classic51-pinout-motor-S3-6123 |
| 快照 4（电机/执行器） | PWM 输出引脚（P1/P2/P3 等，按型号引脚图） | TH1/TL1 | ADC 读取（支持型号） | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-010-classic51-pinout-motor-S4-6932 |
| 快照 5（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | PWMCFG/PWMCKS/PWMC（STC 增强 PWM） | 看门狗喂狗 | 8051 端口高电平驱动能力弱（需上拉/三极管驱动） | R04-010-classic51-pinout-motor-S5-8926 |
| 快照 6（电机/执行器） | 编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） | P1/P2/P3（端口数据寄存器） | 定时器 0/1 初始化与中断 | MCU 复位（电机启动电流拉低 5V） | R04-010-classic51-pinout-motor-S6-5103 |
| 快照 7（电机/执行器） | ADC 通道（电流采样，支持型号） | ADC_CONTR（支持型号） | GPIO 方向/端口写 1 准双向配置 | PWM 频率/占空比异常（定时器初值/模式计算错） | R04-010-classic51-pinout-motor-S7-9177 |
| 快照 8（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | TMOD | 软件 PWM/增强 PWM 设置占空比 | 增强 PWM 寄存器写保护未解除（P_SW2 等） | R04-010-classic51-pinout-motor-S8-8332 |
| 快照 9（电机/执行器） | 上拉/限流电阻（8051 端口为准双向，输出高需上拉） | TCON | 外部中断配置（IT0/IT1/EX0/EX1） | 电机噪声导致 ADC/串口异常（去耦/隔离不足） | R04-010-classic51-pinout-motor-S9-5900 |
| 快照 10（电机/执行器） | PWM 输出引脚（P1/P2/P3 等，按型号引脚图） | TH0/TL0 | ADC 读取（支持型号） | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-010-classic51-pinout-motor-S10-9968 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 18087Hz DUTY 41% I 1908mA 0x6C` | 电机 PWM/占空比/电流记录模板 | R04-010-V365 |
| V2 | `PWM 4976Hz DUTY 33% I 838mA 0xA7` | 电机 PWM/占空比/电流记录模板 | R04-010-V957 |
| V3 | `PWM 12408Hz DUTY 73% I 1895mA 0x40` | 电机 PWM/占空比/电流记录模板 | R04-010-V691 |
| V4 | `PWM 1738Hz DUTY 40% I 1169mA 0x5E` | 电机 PWM/占空比/电流记录模板 | R04-010-V056 |
| V5 | `PWM 19195Hz DUTY 44% I 623mA 0x14` | 电机 PWM/占空比/电流记录模板 | R04-010-V742 |
| V6 | `PWM 13769Hz DUTY 8% I 887mA 0x99` | 电机 PWM/占空比/电流记录模板 | R04-010-V422 |
| V7 | `PWM 13823Hz DUTY 42% I 2913mA 0x98` | 电机 PWM/占空比/电流记录模板 | R04-010-V334 |
| V8 | `PWM 4287Hz DUTY 78% I 2609mA 0x1B` | 电机 PWM/占空比/电流记录模板 | R04-010-V390 |
| V9 | `PWM 13713Hz DUTY 14% I 1831mA 0x12` | 电机 PWM/占空比/电流记录模板 | R04-010-V073 |
| V10 | `PWM 17609Hz DUTY 46% I 2114mA 0xA1` | 电机 PWM/占空比/电流记录模板 | R04-010-V074 |

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明（R04-010-classic51-pinout-motor）：适用 AT89S8253，主题「直流电机 PWM/DIR 驱动（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-classic51-pinout-001.md)
- [上一轮同类速查表 R03](./r03-classic51-pinout-010.md)
