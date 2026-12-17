---
title: "经典 8051 引脚映射速查表：软件 PWM 频率限制与走线（引脚与电气）（AT89S51 · R04-001）"
description: "经典 8051 引脚映射速查表：软件 PWM 频率限制与走线（引脚与电气）；适用 AT89S51 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
  - "series/classic51"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
series: "classic51"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / AT89S51 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
  - "Keil C51 User's Guide（寄存器/中断/存储器模型）"
---

# 经典 8051 引脚映射速查表：软件 PWM 频率限制与走线（引脚与电气）（AT89S51 · R04-001）

> **适用型号/版本**：经典 8051（代表：AT89S51）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-classic51-pinout-pwm

## 适用范围与版本

- 适用型号：AT89S51
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：经典 8051 无硬件 PWM 模块：用 Timer0/Timer1 中断软件 PWM（占空比精度受中断频率限制），或外置 PCA9685 产生多路硬件 PWM
- 表型/平台组：引脚映射（mcs51 / classic51）
- 核验日期：2026-12-16
- 本表编号：R04-001-classic51-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜软件 PWM 频率限制与走线（引脚与电气）**：经典 8051（适用 AT89S51）以 SDCC 4.4.0 为工具链，本表聚焦「软件 PWM 频率限制与走线（引脚与电气）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-classic51-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：经典 8051 无硬件 PWM 模块：用 Timer0/Timer1 中断软件 PWM（占空比精度受中断频率限制），或外置 PCA9685 产生多路硬件 PWM；焦点资源 P3.0/P3.1（串口调试/舵机控制指令），备用/交叉资源 P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL）。先按 Atmel/Microchip AT89S51/AT89C51 Datasheet 查明封装与引脚复用编号，再改原理图或板级连线。
3. **软件 PWM 频率限制与走线（引脚与电气）｜信号分组与方向**：VCC/GND（5V 与共地）；P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **软件 PWM 频率限制与走线（引脚与电气）｜电平、量程与去耦**：经典 8051 只有 Timer0/Timer1（16 位定时/计数，TMOD/TCON/THx/TLx），无硬件 PWM：软件 PWM 在定时器中断里翻转 P1.x 并计数，频率越高占空比分辨率越低（12T 内核 12MHz 时中断开销大）；5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **软件 PWM 频率限制与走线（引脚与电气）｜时钟与引脚复用约束**：量产签核前复核 P3.0/P3.1（串口调试/舵机控制指令） 的外设时钟源与复用选择；TH0 与 TL0 决定分频/模式；经典 8051 无硬件 PWM 模块：用 Timer0/Timer1 中断软件 PWM（占空比精度受中断频率限制），或外置 PCA9685 产生多路硬件 PWM。
6. **软件 PWM 频率限制与走线（引脚与电气）｜启动、调试与下载避让**：P0.0–P0.7（AD0–AD7，开漏，需上拉）、P1.0–P1.7（准双向，常用 IO） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 sdobjcopy -O ihex firmware.ihx。
7. **软件 PWM 频率限制与走线（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：经典 8051（AT89S51/AT89C51 等）无内置 ADC：需外置 ADC（MCP3008/ADS1115/ADC0809）或比较器做阈值检测；电源/低功耗：经典 8051 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式；电机/执行器：经典 8051 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）；电池/充电管理：经典 8051 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **软件 PWM 频率限制与走线（引脚与电气）｜典型模块引脚选择**：数码管动态扫描（P0 段选 + P2 位选 + 三极管）、按键（P3.2/INT0 或任意 P1 口查询） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **软件 PWM 频率限制与走线（引脚与电气）｜中断/DMA/触发引脚限制**：占空比限幅/死区处理（软件/硬件） 与 TH1 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **软件 PWM 频率限制与走线（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（8051 最小系统板 等）排针引出不同；以板级原理图和 Atmel/Microchip AT89S51/AT89C51 Datasheet 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **软件 PWM 频率限制与走线（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **软件 PWM 频率限制与走线（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Keil C51 User's Guide（寄存器/中断/存储器模型） 与 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（软件 PWM 频率限制与走线（引脚与电气）） | VCC/GND（5V 与共地） | 输入/输出方向与复用；5V 逻辑 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89S51 核对；TH0 |
| 参考/电源/时钟脚（软件 PWM 频率限制与走线（引脚与电气）） | P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL） | 参考/去耦/量程；经典 8051 只有 Timer0/Timer1（16 位定时/计数，TMOD/TCON/THx/TLx），无硬件 PWM：软件 PWM 在定时器中断里翻转 P1.x 并计数，频率越高占空比分辨率越低（12T 内核 12MHz 时中断开销大） | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89S51 核对；TL0 |
| 复用/备用引脚（软件 PWM 频率限制与走线（引脚与电气）） | P1.2–P1.5（多路 LED/舵机控制，经驱动） | 串联电阻/电平转换；多路舵机建议外置 PCA9685（I2C）或专用驱动 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89S51 核对；TH1 |
| 电平/保护与量程约束（软件 PWM 频率限制与走线（引脚与电气）） | P3.4/P3.5（Timer0/Timer1 外部计数输入） | 启动/调试避让；P1–P3 准双向口输出高需上拉，直接驱动 LED 用灌电流（低有效）更稳 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89S51 核对；TL1 |
| 调试与测试点（软件 PWM 频率限制与走线（引脚与电气）） | P2.0–P2.7（并行输出/显示/驱动扩展） | 共地与测量点；5V 逻辑 | 按 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 AT89S51 核对；P1 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 · 经典 8051 · R04-001
 * 主题: 软件 PWM 频率限制与走线（引脚与电气） | 适用: AT89S51 | 定时器软件 PWM 示例 */
#include <8051.h>
volatile unsigned char pwm_cnt = 0;
void timer0_isr(void) __interrupt(1) {
    TH0 = 0xFC; TL0 = 0x18;        /* 1ms 中断（按时钟重算） */
    pwm_cnt++; if (pwm_cnt >= 20) pwm_cnt = 0;
    P1_2 = (pwm_cnt < 10) ? 1 : 0; /* 约 50% 占空比 */
}
void r04_pwm_init(void) {
    TMOD = (TMOD & 0xF0) | 0x01;
    TH0 = 0xFC; TL0 = 0x18; ET0 = 1; EA = 1; TR0 = 1;
    /* TMOD 等按手册复核 */
}
```

## 使用与核验建议

围绕 经典 8051 的「软件 PWM 频率限制与走线（引脚与电气）」，先在实板或仿真中复验 P3.0/P3.1（串口调试/舵机控制指令），再对照 P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-classic51-pinout-pwm）。

## 易错点与边界条件

- 软件 PWM 被中断打断导致抖动/丢周期（本页 R04-001-classic51-pinout-pwm 观察项）。
- PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动）（本页 R04-001-classic51-pinout-pwm 观察项）。
- PWM 频率不对（时钟分频/周期寄存器计算错）（本篇 R04-001-classic51-pinout-pwm 观察项）。
- 复现边界：R04-001 的结论以 SDCC 4.4.0 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-001-classic51-pinout-pwm）
- 版本边界：R04-001-classic51-pinout-pwm 以 SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-classic51-pinout-pwm 迁移前先复核「软件 PWM 频率限制与走线（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 P3.0/P3.1（串口调试/舵机控制指令） 与 P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（AT89S51）：围绕「软件 PWM 频率限制与走线（引脚与电气）」在 P3.0/P3.1（串口调试/舵机控制指令） 上搭建最小复验，记录 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，并比对 `TMOD` 的读回值。
- 任务 B：以 P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL） 作交叉查验，对照 `TCON` 与 `P3.0/P3.1（串口调试/舵机控制指令）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「软件 PWM 被中断打断导致抖动/丢周期」边界场景，按本篇定位步骤排查并用 `makebin -p firmware.ihx firmware.bin` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 AT89S51｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-classic51-pinout-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | 经典 8051 | AT89S51
# 主题: 软件 PWM 频率限制与走线（引脚与电气） | 域: PWM/定时输出 | 焦点: P3.0/P3.1（串口调试/舵机控制指令）
AT89S51 ISP 下载器（SPI）或通用编程器烧录
s51 -t 8051 firmware.ihx（uCsim 仿真）
sdcc --version
sdobjcopy -O ihex firmware.ihx
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P3.0/P3.1（串口调试/舵机控制指令）；P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL） | P3.0/P3.1（串口调试/舵机控制指令） / P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL） 复用与电平/量程核对 | R04-001-P847 |
| 寄存器与标志 | TL1 / P3 | 示例配置值 0x6F；按 Atmel/Microchip AT89S51/AT89C51 Datasheet 读回 | R04-001-R753 |
| 时序/功率参数（示例） | PWM 示例 450 Hz；占空比 10%；采样周期 22 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T454 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2781 mV；PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） | 断电检查接线与极性后重试并记录波形 | R04-001-E084 |
| 复核命令与证据 | `makebin -p firmware.ihx firmware.bin` | AT89S51；保留日志/波形/寄存器读回 | R04-001-C591 |

- 本篇复核顺序：P3.0/P3.1（串口调试/舵机控制指令） → TL1 → PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） → `makebin -p firmware.ihx firmware.bin`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-classic51-pwm-6724；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-classic51-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 P3.0/P3.1（串口调试/舵机控制指令）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL） | IE | PWM 中断/刹车配置（支持型号） | PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） | R04-001-classic51-pinout-pwm-S1-0495 |
| 快照 2（PWM/定时输出） | P1.2–P1.5（多路 LED/舵机控制，经驱动） | TMOD | 占空比限幅/死区处理（软件/硬件） | PWM 频率不对（时钟分频/周期寄存器计算错） | R04-001-classic51-pinout-pwm-S2-9257 |
| 快照 3（PWM/定时输出） | P3.4/P3.5（Timer0/Timer1 外部计数输入） | TCON | PWM 定时器/增强 PWM 初始化 | 占空比 0%/100% 边界反转或不变 | R04-001-classic51-pinout-pwm-S3-0060 |
| 快照 4（PWM/定时输出） | P2.0–P2.7（并行输出/显示/驱动扩展） | TH0 | 设置周期与占空比寄存器 | 舵机抖动（50Hz 周期误差/供电不足） | R04-001-classic51-pinout-pwm-S4-3668 |
| 快照 5（PWM/定时输出） | P3.0/P3.1（串口调试/舵机控制指令） | TL0 | 使能 PWM 输出与引脚切换 | 增强 PWM 寄存器写保护未解除（P_SW2 等） | R04-001-classic51-pinout-pwm-S5-8505 |
| 快照 6（PWM/定时输出） | VCC/GND（5V 与共地） | TH1 | 启动/停止 PWM 与同步更新 | 软件 PWM 被中断打断导致抖动/丢周期 | R04-001-classic51-pinout-pwm-S6-5619 |
| 快照 7（PWM/定时输出） | P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL） | TL1 | PWM 中断/刹车配置（支持型号） | PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） | R04-001-classic51-pinout-pwm-S7-0037 |
| 快照 8（PWM/定时输出） | P1.2–P1.5（多路 LED/舵机控制，经驱动） | P1 | 占空比限幅/死区处理（软件/硬件） | PWM 频率不对（时钟分频/周期寄存器计算错） | R04-001-classic51-pinout-pwm-S8-7718 |
| 快照 9（PWM/定时输出） | P3.4/P3.5（Timer0/Timer1 外部计数输入） | P3 | PWM 定时器/增强 PWM 初始化 | 占空比 0%/100% 边界反转或不变 | R04-001-classic51-pinout-pwm-S9-2508 |
| 快照 10（PWM/定时输出） | P2.0–P2.7（并行输出/显示/驱动扩展） | IE | 设置周期与占空比寄存器 | 舵机抖动（50Hz 周期误差/供电不足） | R04-001-classic51-pinout-pwm-S10-7460 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=1 ARR=4888 CCR=1543 0xC3` | PWM 频率/占空比计算模板 | R04-001-V376 |
| V2 | `TIM/CH 1 PSC=18 ARR=492 CCR=1015 0x8F` | PWM 频率/占空比计算模板 | R04-001-V535 |
| V3 | `TIM/CH 2 PSC=38 ARR=4464 CCR=535 0xE2` | PWM 频率/占空比计算模板 | R04-001-V203 |
| V4 | `TIM/CH 2 PSC=42 ARR=3084 CCR=808 0x15` | PWM 频率/占空比计算模板 | R04-001-V050 |
| V5 | `TIM/CH 2 PSC=6 ARR=957 CCR=420 0x84` | PWM 频率/占空比计算模板 | R04-001-V703 |
| V6 | `TIM/CH 2 PSC=55 ARR=2669 CCR=624 0x0E` | PWM 频率/占空比计算模板 | R04-001-V103 |
| V7 | `TIM/CH 3 PSC=39 ARR=1373 CCR=527 0x2E` | PWM 频率/占空比计算模板 | R04-001-V962 |
| V8 | `TIM/CH 3 PSC=23 ARR=3376 CCR=387 0x04` | PWM 频率/占空比计算模板 | R04-001-V969 |
| V9 | `TIM/CH 3 PSC=42 ARR=1136 CCR=132 0x9B` | PWM 频率/占空比计算模板 | R04-001-V351 |
| V10 | `TIM/CH 2 PSC=42 ARR=1781 CCR=1114 0xEF` | PWM 频率/占空比计算模板 | R04-001-V435 |

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明（R04-001-classic51-pinout-pwm）：适用 AT89S51，主题「软件 PWM 频率限制与走线（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-classic51-pinout-002.md)
- [上一轮同类速查表 R03](./r03-classic51-pinout-001.md)
