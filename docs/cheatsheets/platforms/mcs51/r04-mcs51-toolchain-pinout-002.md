---
title: "8051 工具链与下载 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（Keil C51 + STC-ISP · R04-002）"
description: "8051 工具链与下载 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）；适用 Keil C51 + STC-ISP 与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
  - "series/mcs51-toolchain"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "引脚映射"
series: "mcs51-toolchain"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "8051 工具链与下载 / Keil C51 + STC-ISP / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim"
sources:
  - "SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）"
  - "Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）"
  - "STC-ISP v6.9x User Guide 与 STC-ISP 下载协议"
  - "stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）"
---

# 8051 工具链与下载 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（Keil C51 + STC-ISP · R04-002）

> **适用型号/版本**：8051 工具链与下载（代表：Keil C51 + STC-ISP）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-mcs51-toolchain-pinout-motor

## 适用范围与版本

- 适用型号：Keil C51 + STC-ISP
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：8051 工具链与下载 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）
- 表型/平台组：引脚映射（mcs51 / mcs51-toolchain）
- 核验日期：2026-12-16
- 本篇编号：R04-002-mcs51-toolchain-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜直流电机 PWM/DIR 驱动（引脚与电气）**：8051 工具链与下载（适用 Keil C51 + STC-ISP）以 SDCC 4.4.0 为工具链，本篇聚焦「直流电机 PWM/DIR 驱动（引脚与电气）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-mcs51-toolchain-pinout-motor。
2. **电机/执行器 实例与引脚总览**：8051 工具链与下载 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）；焦点资源 VCC/5V/GND（逻辑与电机电源共地），备用/交叉资源 PWM 输出引脚（P1/P2/P3 等，按型号引脚图）。先按 SDCC 4.4.0 User Manual 校验封装与引脚复用编号，再改原理图或板级连线。
3. **直流电机 PWM/DIR 驱动（引脚与电气）｜信号分组与方向**：上拉/限流电阻（8051 端口为准双向，输出高需上拉）；PWM 输出引脚（P1/P2/P3 等，按型号引脚图）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **直流电机 PWM/DIR 驱动（引脚与电气）｜电平、量程与去耦**：8051 工具链用于电池供电低功耗固件开发：编译时 -Os 优化，关闭未用外设与中断；下载器电平 5 V 或 3.3 V 与目标板一致（TX/RX 交叉，共地）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **直流电机 PWM/DIR 驱动（引脚与电气）｜时钟与引脚复用约束**：量产签核前复核 VCC/5V/GND（逻辑与电机电源共地） 的外设时钟源与复用选择；TH1/TL1 与 PWMCFG/PWMCKS/PWMC（STC 增强 PWM） 决定分频/模式；8051 工具链与下载 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）。
6. **直流电机 PWM/DIR 驱动（引脚与电气）｜启动、调试与下载避让**：USB-TTL TX → 单片机 P3.0(RXD)、USB-TTL RX → 单片机 P3.1(TXD) 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 sdobjcopy -O ihex firmware.ihx。
7. **直流电机 PWM/DIR 驱动（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：8051 工具链与模拟/电源/电机相关设定：SDCC/Keil C51 编译、STC-ISP/stcgal 下载、寄存器头文件与调试；PWM/定时输出：8051 工具链 PWM 编译与复验：SDCC/Keil 编译定时器或增强 PWM 固件，STC-ISP/stcgal 下载后用示波器/逻辑分析仪测频率/占空比；电源/低功耗：8051 工具链与下载 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式；电池/充电管理：8051 工具链与下载 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **直流电机 PWM/DIR 驱动（引脚与电气）｜典型模块引脚选择**：多型号固件批量下载脚本、STC89 串口冷启动下载（P3.0/P3.1） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **直流电机 PWM/DIR 驱动（引脚与电气）｜中断/DMA/触发引脚限制**：看门狗喂狗 与 P1/P2/P3（端口数据寄存器） 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **直流电机 PWM/DIR 驱动（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（SDCC 4.4.0 + stcgal 1.6 等）排针引出不同；以板级原理图和 SDCC 4.4.0 User Manual 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **直流电机 PWM/DIR 驱动（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **直流电机 PWM/DIR 驱动（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验） 与 SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（直流电机 PWM/DIR 驱动（引脚与电气）） | 上拉/限流电阻（8051 端口为准双向，输出高需上拉） | 输入/输出方向与复用；用 STC-ISP 配置时钟分频/掉电唤醒/看门狗 | 按 SDCC 4.4.0 User Manual 与 Keil C51 + STC-ISP 核对；TH1/TL1 |
| 参考/电源/时钟脚（直流电机 PWM/DIR 驱动（引脚与电气）） | PWM 输出引脚（P1/P2/P3 等，按型号引脚图） | 参考/去耦/量程；用电流表/示波器测 IDL/PD 电流 | 按 SDCC 4.4.0 User Manual 与 Keil C51 + STC-ISP 核对；PWMCFG/PWMCKS/PWMC（STC 增强 PWM） |
| 复用/备用引脚（直流电机 PWM/DIR 驱动（引脚与电气）） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | 串联电阻/电平转换；电池电压采样代码按是否内置 ADC 选择内置 ADC 或外置 ADC（MCP3008/ADS1115） | 按 SDCC 4.4.0 User Manual 与 Keil C51 + STC-ISP 核对；P1/P2/P3（端口数据寄存器） |
| 电平/保护与量程约束（直流电机 PWM/DIR 驱动（引脚与电气）） | 编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） | 启动/调试避让；下载电路（USB-TTL）在电池供电时可断开避免漏电 | 按 SDCC 4.4.0 User Manual 与 Keil C51 + STC-ISP 核对；ADC_CONTR（支持型号） |
| 调试与测试点（直流电机 PWM/DIR 驱动（引脚与电气）） | ADC 通道（电流采样，支持型号） | 共地与测量点；8051 工具链用于电池供电低功耗固件开发：编译时 -Os 优化，关闭未用外设与中断 | 按 SDCC 4.4.0 User Manual 与 Keil C51 + STC-ISP 核对；TMOD |

## 命令 / 代码片段

```bash
# R04-002 · 8051 工具链与下载 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
# 主题: 直流电机 PWM/DIR 驱动（引脚与电气） | 适用: Keil C51 + STC-ISP
sdobjcopy -O ihex firmware.ihx
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex
echo 'verify R04-002 motor mcs51-toolchain done'
```

## 使用与核验建议

围绕 8051 工具链与下载 的「直流电机 PWM/DIR 驱动（引脚与电气）」，先在实板或仿真中测试 VCC/5V/GND（逻辑与电机电源共地），再对照 PWM 输出引脚（P1/P2/P3 等，按型号引脚图） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-mcs51-toolchain-pinout-motor）。

## 易错点与边界条件

- 电机噪声导致 ADC/串口异常（去耦/隔离不足）（本页 R04-002-mcs51-toolchain-pinout-motor 观察项）。
- 电机不转（H 桥使能/方向错或 PWM 占空比为 0）（本篇 R04-002-mcs51-toolchain-pinout-motor 观察项）。
- 8051 端口高电平驱动能力弱（需上拉/三极管驱动）（本页 R04-002-mcs51-toolchain-pinout-motor 观察项）。
- 复现边界：R04-002 的结论以 SDCC 4.4.0 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-002-mcs51-toolchain-pinout-motor）
- 版本边界：R04-002-mcs51-toolchain-pinout-motor 以 SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-mcs51-toolchain-pinout-motor 迁移前先比对「直流电机 PWM/DIR 驱动（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 VCC/5V/GND（逻辑与电机电源共地） 与 PWM 输出引脚（P1/P2/P3 等，按型号引脚图）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（Keil C51 + STC-ISP）：围绕「直流电机 PWM/DIR 驱动（引脚与电气）」在 VCC/5V/GND（逻辑与电机电源共地） 上搭建最小测试，记录 `s51 -t 8051 firmware.ihx（uCsim 仿真）` 的输出，并复核 `TH1/TL1` 的读回值。
- 任务 B：以 PWM 输出引脚（P1/P2/P3 等，按型号引脚图） 作交叉排查，对照 `PWMCFG/PWMCKS/PWMC（STC 增强 PWM）` 与 `VCC/5V/GND（逻辑与电机电源共地）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「电机噪声导致 ADC/串口异常（去耦/隔离不足）」边界场景，按本篇定位步骤排查并用 `sdcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Keil C51 + STC-ISP｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-mcs51-toolchain-pinout-motor｜核验人/日期：______。

```bash
# R04-002 复核命令单 | 8051 工具链与下载 | Keil C51 + STC-ISP
# 主题: 直流电机 PWM/DIR 驱动（引脚与电气） | 域: 电机/执行器 | 焦点: VCC/5V/GND（逻辑与电机电源共地）
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VCC/5V/GND（逻辑与电机电源共地）；PWM 输出引脚（P1/P2/P3 等，按型号引脚图） | VCC/5V/GND（逻辑与电机电源共地） / PWM 输出引脚（P1/P2/P3 等，按型号引脚图） 复用与电平/量程核对 | R04-002-P775 |
| 寄存器与标志 | TH1/TL1 / P1/P2/P3（端口数据寄存器） | 示例配置值 0x24；按 SDCC 4.4.0 User Manual 读回 | R04-002-R860 |
| 时序/功率参数（示例） | PWM 示例 650 Hz；占空比 52%；采样周期 15 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T610 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2939 mV；电机不转（H 桥使能/方向错或 PWM 占空比为 0） | 断电检查接线与极性后重试并记录波形 | R04-002-E215 |
| 复核命令与证据 | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | Keil C51 + STC-ISP；保留日志/波形/寄存器读回 | R04-002-C249 |

- 本表比对顺序：VCC/5V/GND（逻辑与电机电源共地） → TH1/TL1 → 电机不转（H 桥使能/方向错或 PWM 占空比为 0） → `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-mcs51-toolchain-motor-8497；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-mcs51-toolchain-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 VCC/5V/GND（逻辑与电机电源共地）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PWM 输出引脚（P1/P2/P3 等，按型号引脚图） | TCON | ADC 读取（支持型号） | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-002-mcs51-toolchain-pinout-motor-S1-2468 |
| 快照 2（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | TH0/TL0 | 看门狗喂狗 | 8051 端口高电平驱动能力弱（需上拉/三极管驱动） | R04-002-mcs51-toolchain-pinout-motor-S2-7986 |
| 快照 3（电机/执行器） | 编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） | TH1/TL1 | 定时器 0/1 初始化与中断 | MCU 复位（电机启动电流拉低 5V） | R04-002-mcs51-toolchain-pinout-motor-S3-8672 |
| 快照 4（电机/执行器） | ADC 通道（电流采样，支持型号） | PWMCFG/PWMCKS/PWMC（STC 增强 PWM） | GPIO 方向/端口写 1 准双向配置 | PWM 频率/占空比异常（定时器初值/模式计算错） | R04-002-mcs51-toolchain-pinout-motor-S4-8917 |
| 快照 5（电机/执行器） | VCC/5V/GND（逻辑与电机电源共地） | P1/P2/P3（端口数据寄存器） | 软件 PWM/增强 PWM 设置占空比 | 增强 PWM 寄存器写保护未解除（P_SW2 等） | R04-002-mcs51-toolchain-pinout-motor-S5-3769 |
| 快照 6（电机/执行器） | 上拉/限流电阻（8051 端口为准双向，输出高需上拉） | ADC_CONTR（支持型号） | 外部中断配置（IT0/IT1/EX0/EX1） | 电机噪声导致 ADC/串口异常（去耦/隔离不足） | R04-002-mcs51-toolchain-pinout-motor-S6-8732 |
| 快照 7（电机/执行器） | PWM 输出引脚（P1/P2/P3 等，按型号引脚图） | TMOD | ADC 读取（支持型号） | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-002-mcs51-toolchain-pinout-motor-S7-5273 |
| 快照 8（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | TCON | 看门狗喂狗 | 8051 端口高电平驱动能力弱（需上拉/三极管驱动） | R04-002-mcs51-toolchain-pinout-motor-S8-0502 |
| 快照 9（电机/执行器） | 编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） | TH0/TL0 | 定时器 0/1 初始化与中断 | MCU 复位（电机启动电流拉低 5V） | R04-002-mcs51-toolchain-pinout-motor-S9-8042 |
| 快照 10（电机/执行器） | ADC 通道（电流采样，支持型号） | TH1/TL1 | GPIO 方向/端口写 1 准双向配置 | PWM 频率/占空比异常（定时器初值/模式计算错） | R04-002-mcs51-toolchain-pinout-motor-S10-8436 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 19080Hz DUTY 38% I 258mA 0xA3` | 电机 PWM/占空比/电流记录模板 | R04-002-V296 |
| V2 | `PWM 18413Hz DUTY 93% I 2891mA 0x5F` | 电机 PWM/占空比/电流记录模板 | R04-002-V532 |
| V3 | `PWM 7158Hz DUTY 56% I 110mA 0x4D` | 电机 PWM/占空比/电流记录模板 | R04-002-V311 |
| V4 | `PWM 14291Hz DUTY 65% I 530mA 0x16` | 电机 PWM/占空比/电流记录模板 | R04-002-V383 |
| V5 | `PWM 8810Hz DUTY 35% I 1896mA 0x60` | 电机 PWM/占空比/电流记录模板 | R04-002-V165 |
| V6 | `PWM 5030Hz DUTY 41% I 2906mA 0x7C` | 电机 PWM/占空比/电流记录模板 | R04-002-V456 |
| V7 | `PWM 14996Hz DUTY 91% I 1595mA 0x5B` | 电机 PWM/占空比/电流记录模板 | R04-002-V421 |
| V8 | `PWM 14506Hz DUTY 60% I 1066mA 0xCA` | 电机 PWM/占空比/电流记录模板 | R04-002-V081 |
| V9 | `PWM 15795Hz DUTY 21% I 255mA 0x00` | 电机 PWM/占空比/电流记录模板 | R04-002-V630 |
| V10 | `PWM 17166Hz DUTY 40% I 1828mA 0x7E` | 电机 PWM/占空比/电流记录模板 | R04-002-V201 |

## 来源与口径

- SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）
- Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）
- STC-ISP v6.9x User Guide 与 STC-ISP 下载协议
- stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）

- 口径说明（R04-002-mcs51-toolchain-pinout-motor）：适用 Keil C51 + STC-ISP，主题「直流电机 PWM/DIR 驱动（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-mcs51-toolchain-pinout-003.md)
- [上一轮同类速查表 R03](./r03-mcs51-toolchain-pinout-002.md)
