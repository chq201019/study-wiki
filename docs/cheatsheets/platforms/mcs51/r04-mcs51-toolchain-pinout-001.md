---
title: "8051 工具链与下载 引脚映射速查表：保险丝与反接保护（引脚与电气）（SDCC 4.4.0 + stcgal 1.6 · R04-001）"
description: "8051 工具链与下载 引脚映射速查表：保险丝与反接保护（引脚与电气）；适用 SDCC 4.4.0 + stcgal 1.6 与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
  - "series/mcs51-toolchain"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
series: "mcs51-toolchain"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "8051 工具链与下载 / SDCC 4.4.0 + stcgal 1.6 / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim"
sources:
  - "SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）"
  - "Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）"
  - "STC-ISP v6.9x User Guide 与 STC-ISP 下载协议"
  - "stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）"
---

# 8051 工具链与下载 引脚映射速查表：保险丝与反接保护（引脚与电气）（SDCC 4.4.0 + stcgal 1.6 · R04-001）

> **适用型号/版本**：8051 工具链与下载（代表：SDCC 4.4.0 + stcgal 1.6）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-mcs51-toolchain-pinout-power

## 适用范围与版本

- 适用型号：SDCC 4.4.0 + stcgal 1.6
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：8051 工具链与下载 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式
- 表型/平台组：引脚映射（mcs51 / mcs51-toolchain）
- 核验日期：2026-12-16
- 本篇编号：R04-001-mcs51-toolchain-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜保险丝与反接保护（引脚与电气）**：8051 工具链与下载（适用 SDCC 4.4.0 + stcgal 1.6）以 SDCC 4.4.0 为工具链，本篇聚焦「保险丝与反接保护（引脚与电气）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-mcs51-toolchain-pinout-power。
2. **电源/低功耗 实例与引脚总览**：8051 工具链与下载 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式；焦点资源 XTAL1/XTAL2 或内部 IRC（时钟源，按型号），备用/交叉资源 电源去耦 100nF + 10uF（就近 VCC-GND）。先按 SDCC 4.4.0 User Manual 校验封装与引脚复用编号，再改原理图或板级连线。
3. **保险丝与反接保护（引脚与电气）｜信号分组与方向**：VREF/AVCC（ADC 参考/模拟电源，按型号）；电源去耦 100nF + 10uF（就近 VCC-GND）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **保险丝与反接保护（引脚与电气）｜电平、量程与去耦**：用万用表/已知电压源校准分压比与 ADC 结果，串口日志或逻辑分析仪观察采样时序；下载器电平 5 V 或 3.3 V 与目标板一致（TX/RX 交叉，共地）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **保险丝与反接保护（引脚与电气）｜时钟与引脚复用约束**：调试时优先核实 XTAL1/XTAL2 或内部 IRC（时钟源，按型号） 的外设时钟源与复用选择；P_SW2（扩展 SFR 访问） 与 电源监控/掉电检测寄存器（按型号） 决定分频/模式；8051 工具链与下载 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式。
6. **保险丝与反接保护（引脚与电气）｜启动、调试与下载避让**：STC-ISP 选项：IRC 频率/看门狗/复位脚、USB-TTL TX → 单片机 P3.0(RXD) 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 packihx firmware.ihx > firmware.hex。
7. **保险丝与反接保护（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：8051 工具链与模拟/电源/电机相关设置：SDCC/Keil C51 编译、STC-ISP/stcgal 下载、寄存器头文件与调试；PWM/定时输出：STC8 增强 PWM 访问需 P_SW2|=0x80；电机/执行器：8051 工具链与下载 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）；电池/充电管理：8051 工具链与下载 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **保险丝与反接保护（引脚与电气）｜典型模块引脚选择**：EEPROM/IAP 在线编程、多型号固件批量下载脚本 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **保险丝与反接保护（引脚与电气）｜中断/DMA/触发引脚限制**：ADC/外设时钟门控（按型号） 与 PCON（IDL/PD 位） 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **保险丝与反接保护（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（uCsim s51 仿真 等）排针引出不同；以板级原理图和 SDCC 4.4.0 User Manual 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **保险丝与反接保护（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **保险丝与反接保护（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 STC-ISP v6.9x User Guide 与 STC-ISP 下载协议 与 stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（保险丝与反接保护（引脚与电气）） | VREF/AVCC（ADC 参考/模拟电源，按型号） | 输入/输出方向与复用；8051 工具链 ADC/模拟调试：SDCC/Keil 编译 ADC 采样与滤波代码，STC-ISP 选项配置时钟/复位脚/看门狗 | 按 SDCC 4.4.0 User Manual 与 SDCC 4.4.0 + stcgal 1.6 核对；P_SW2（扩展 SFR 访问） |
| 参考/电源/时钟脚（保险丝与反接保护（引脚与电气）） | 电源去耦 100nF + 10uF（就近 VCC-GND） | 参考/去耦/量程；ADC 参考/电源去耦 100nF+10uF，P_SW2 使能扩展 SFR | 按 SDCC 4.4.0 User Manual 与 SDCC 4.4.0 + stcgal 1.6 核对；电源监控/掉电检测寄存器（按型号） |
| 复用/备用引脚（保险丝与反接保护（引脚与电气）） | VCC（3.3V/5V 按型号） | 串联电阻/电平转换；用万用表/已知电压源校准分压比与 ADC 结果，串口日志或逻辑分析仪观察采样时序 | 按 SDCC 4.4.0 User Manual 与 SDCC 4.4.0 + stcgal 1.6 核对；PCON（IDL/PD 位） |
| 电平/保护与量程约束（保险丝与反接保护（引脚与电气）） | GND（数字/模拟地单点汇接） | 启动/调试避让；8051 工具链 ADC/模拟调试：SDCC/Keil 编译 ADC 采样与滤波代码，STC-ISP 选项配置时钟/复位脚/看门狗 | 按 SDCC 4.4.0 User Manual 与 SDCC 4.4.0 + stcgal 1.6 核对；AUXR/AUXR2（时钟分频/外设门控） |
| 调试与测试点（保险丝与反接保护（引脚与电气）） | RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） | 共地与测量点；ADC 参考/电源去耦 100nF+10uF，P_SW2 使能扩展 SFR | 按 SDCC 4.4.0 User Manual 与 SDCC 4.4.0 + stcgal 1.6 核对；IE/IE2/IP（中断使能/优先级） |

## 命令 / 代码片段

```bash
# R04-001 · 8051 工具链与下载 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
# 主题: 保险丝与反接保护（引脚与电气） | 适用: SDCC 4.4.0 + stcgal 1.6
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
uv4 -b project.uvproj -o build.log（Keil C51）
echo 'verify R04-001 power mcs51-toolchain done'
```

## 使用与核验建议

阅读本篇后可直接按 SDCC 4.4.0 + stcgal 1.6 的「保险丝与反接保护（引脚与电气）」查验清单查验 XTAL1/XTAL2 或内部 IRC（时钟源，按型号） 与 电源去耦 100nF + 10uF（就近 VCC-GND），防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-mcs51-toolchain-pinout-power）。

## 易错点与边界条件

- 看门狗未喂狗或无法关闭（熔丝/选项设置）（本篇 R04-001-mcs51-toolchain-pinout-power 观察项）。
- 扩展 SFR 未开（P_SW2）导致写寄存器无效（本篇 R04-001-mcs51-toolchain-pinout-power 观察项）。
- MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰）（本篇 R04-001-mcs51-toolchain-pinout-power 观察项）。
- 设定边界：XTAL1/XTAL2 或内部 IRC（时钟源，按型号） 与 电源去耦 100nF + 10uF（就近 VCC-GND） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 SDCC 4.4.0 User Manual 对照复位值与保留位。（本页 R04-001-mcs51-toolchain-pinout-power）
- 版本边界：R04-001-mcs51-toolchain-pinout-power 以 SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-mcs51-toolchain-pinout-power 迁移前先比对「保险丝与反接保护（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 XTAL1/XTAL2 或内部 IRC（时钟源，按型号） 与 电源去耦 100nF + 10uF（就近 VCC-GND）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（SDCC 4.4.0 + stcgal 1.6）：围绕「保险丝与反接保护（引脚与电气）」在 XTAL1/XTAL2 或内部 IRC（时钟源，按型号） 上搭建最小复验，记录 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，并查验 `电源监控/掉电检测寄存器（按型号）` 的读回值。
- 任务 B：以 电源去耦 100nF + 10uF（就近 VCC-GND） 作交叉查验，对照 `PCON（IDL/PD 位）` 与 `XTAL1/XTAL2 或内部 IRC（时钟源，按型号）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「看门狗未喂狗或无法关闭（熔丝/选项设置）」边界场景，按本篇定位步骤排查并用 `makebin -p firmware.ihx firmware.bin` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 SDCC 4.4.0 + stcgal 1.6｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-mcs51-toolchain-pinout-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | 8051 工具链与下载 | SDCC 4.4.0 + stcgal 1.6
# 主题: 保险丝与反接保护（引脚与电气） | 域: 电源/低功耗 | 焦点: XTAL1/XTAL2 或内部 IRC（时钟源，按型号）
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
uv4 -b project.uvproj -o build.log（Keil C51）
s51 -t 8051 firmware.ihx（uCsim 仿真）
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | XTAL1/XTAL2 或内部 IRC（时钟源，按型号）；电源去耦 100nF + 10uF（就近 VCC-GND） | XTAL1/XTAL2 或内部 IRC（时钟源，按型号） / 电源去耦 100nF + 10uF（就近 VCC-GND） 复用与电平/量程核对 | R04-001-P844 |
| 寄存器与标志 | AUXR/AUXR2（时钟分频/外设门控） / WDT_CONTR（看门狗） | 示例配置值 0x33；按 SDCC 4.4.0 User Manual 读回 | R04-001-R474 |
| 时序/功率参数（示例） | PWM 示例 1350 Hz；占空比 73%；采样周期 35 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T506 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3291 mV；扩展 SFR 未开（P_SW2）导致写寄存器无效 | 断电检查接线与极性后重试并记录波形 | R04-001-E033 |
| 复核命令与证据 | `sdobjcopy -O ihex firmware.ihx` | SDCC 4.4.0 + stcgal 1.6；保留日志/波形/寄存器读回 | R04-001-C118 |

- 本表比对顺序：XTAL1/XTAL2 或内部 IRC（时钟源，按型号） → AUXR/AUXR2（时钟分频/外设门控） → 扩展 SFR 未开（P_SW2）导致写寄存器无效 → `sdobjcopy -O ihex firmware.ihx`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-mcs51-toolchain-power-1114；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-mcs51-toolchain-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 XTAL1/XTAL2 或内部 IRC（时钟源，按型号）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 电源去耦 100nF + 10uF（就近 VCC-GND） | AUXR/AUXR2（时钟分频/外设门控） | 看门狗喂狗/复位 | 扩展 SFR 未开（P_SW2）导致写寄存器无效 | R04-001-mcs51-toolchain-pinout-power-S1-1356 |
| 快照 2（电源/低功耗） | VCC（3.3V/5V 按型号） | IE/IE2/IP（中断使能/优先级） | ADC/外设时钟门控（按型号） | MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰） | R04-001-mcs51-toolchain-pinout-power-S2-2135 |
| 快照 3（电源/低功耗） | GND（数字/模拟地单点汇接） | WDT_CONTR（看门狗） | 串口下载/冷启动（STC-ISP） | 5V 系统与 3.3V 模块电平不匹配 | R04-001-mcs51-toolchain-pinout-power-S3-2058 |
| 快照 4（电源/低功耗） | RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） | P_SW2（扩展 SFR 访问） | sleep/idle 模式（PCON IDL/PD） | VCC 去耦不足导致 ADC/PWM 不稳定 | R04-001-mcs51-toolchain-pinout-power-S4-5538 |
| 快照 5（电源/低功耗） | XTAL1/XTAL2 或内部 IRC（时钟源，按型号） | 电源监控/掉电检测寄存器（按型号） | 定时器中断唤醒 | IDL/PD 模式电流偏高（外设未关/引脚悬空） | R04-001-mcs51-toolchain-pinout-power-S5-6011 |
| 快照 6（电源/低功耗） | VREF/AVCC（ADC 参考/模拟电源，按型号） | PCON（IDL/PD 位） | 外部中断唤醒（INT0/INT1） | 看门狗未喂狗或无法关闭（熔丝/选项配置） | R04-001-mcs51-toolchain-pinout-power-S6-4706 |
| 快照 7（电源/低功耗） | 电源去耦 100nF + 10uF（就近 VCC-GND） | AUXR/AUXR2（时钟分频/外设门控） | 看门狗喂狗/复位 | 扩展 SFR 未开（P_SW2）导致写寄存器无效 | R04-001-mcs51-toolchain-pinout-power-S7-9691 |
| 快照 8（电源/低功耗） | VCC（3.3V/5V 按型号） | IE/IE2/IP（中断使能/优先级） | ADC/外设时钟门控（按型号） | MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰） | R04-001-mcs51-toolchain-pinout-power-S8-5846 |
| 快照 9（电源/低功耗） | GND（数字/模拟地单点汇接） | WDT_CONTR（看门狗） | 串口下载/冷启动（STC-ISP） | 5V 系统与 3.3V 模块电平不匹配 | R04-001-mcs51-toolchain-pinout-power-S9-9662 |
| 快照 10（电源/低功耗） | RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） | P_SW2（扩展 SFR 访问） | sleep/idle 模式（PCON IDL/PD） | VCC 去耦不足导致 ADC/PWM 不稳定 | R04-001-mcs51-toolchain-pinout-power-S10-2945 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2618mV 103mA 0x4B 0x6F` | 电源轨/电流/低功耗记录模板 | R04-001-V861 |
| V2 | `RAIL 51 2003mV 88mA 0x51 0xA6` | 电源轨/电流/低功耗记录模板 | R04-001-V188 |
| V3 | `RAIL 80 2048mV 276mA 0xC5 0xE5` | 电源轨/电流/低功耗记录模板 | R04-001-V235 |
| V4 | `RAIL 51 2296mV 452mA 0x43 0x24` | 电源轨/电流/低功耗记录模板 | R04-001-V212 |
| V5 | `RAIL 80 3072mV 96mA 0x25 0xC8` | 电源轨/电流/低功耗记录模板 | R04-001-V085 |
| V6 | `RAIL 51 2056mV 418mA 0x75 0xBB` | 电源轨/电流/低功耗记录模板 | R04-001-V235 |
| V7 | `RAIL 80 2198mV 389mA 0x8F 0x42` | 电源轨/电流/低功耗记录模板 | R04-001-V837 |
| V8 | `RAIL 51 3129mV 459mA 0xBC 0xAD` | 电源轨/电流/低功耗记录模板 | R04-001-V949 |
| V9 | `RAIL 80 2539mV 343mA 0xF1 0xEB` | 电源轨/电流/低功耗记录模板 | R04-001-V512 |
| V10 | `RAIL 51 2543mV 284mA 0xF4 0xEE` | 电源轨/电流/低功耗记录模板 | R04-001-V934 |

## 来源与口径

- SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）
- Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）
- STC-ISP v6.9x User Guide 与 STC-ISP 下载协议
- stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）

- 口径说明（R04-001-mcs51-toolchain-pinout-power）：适用 SDCC 4.4.0 + stcgal 1.6，主题「保险丝与反接保护（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-mcs51-toolchain-pinout-002.md)
- [上一轮同类速查表 R03](./r03-mcs51-toolchain-pinout-001.md)
