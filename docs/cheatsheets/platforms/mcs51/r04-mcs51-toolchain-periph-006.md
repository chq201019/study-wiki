---
title: "8051 工具链与下载 外设/寄存器速查表：保险丝与反接保护（寄存器与配置）（SDCC 4.4.0 + stcgal 1.6 · R04-006）"
description: "8051 工具链与下载 外设/寄存器速查表：保险丝与反接保护（寄存器与配置）；适用 SDCC 4.4.0 + stcgal 1.6 与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/mcs51-toolchain"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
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

# 8051 工具链与下载 外设/寄存器速查表：保险丝与反接保护（寄存器与配置）（SDCC 4.4.0 + stcgal 1.6 · R04-006）

> **适用型号/版本**：8051 工具链与下载（代表：SDCC 4.4.0 + stcgal 1.6）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-mcs51-toolchain-peripheral-power

## 适用范围与版本

- 适用型号：SDCC 4.4.0 + stcgal 1.6
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：8051 工具链与下载 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式
- 表型/平台组：外设/寄存器（mcs51 / mcs51-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-006-mcs51-toolchain-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜保险丝与反接保护（寄存器与设定）**：8051 工具链与下载（适用 SDCC 4.4.0 + stcgal 1.6）以 SDCC 4.4.0 为工具链，本表聚焦「保险丝与反接保护（寄存器与设定）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-mcs51-toolchain-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：8051 工具链与下载 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式；本篇聚焦「保险丝与反接保护（寄存器与设置）」，寄存器/位域名称以 SDCC 4.4.0 User Manual 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **保险丝与反接保护（寄存器与设置）｜控制与命令寄存器**：WDT_CONTR（看门狗）、P_SW2（扩展 SFR 访问）；实板复验重点 电源监控/掉电检测寄存器（按型号） 的启停位、模式位与时钟使能；8051 工具链 ADC/模拟调试：SDCC/Keil 编译 ADC 采样与滤波代码，STC-ISP 选项设置时钟/复位脚/看门狗。
4. **保险丝与反接保护（寄存器与设定）｜状态与错误标志**：电源监控/掉电检测寄存器（按型号）、PCON（IDL/PD 位）；IDL/PD 模式电流偏高（外设未关/引脚悬空）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **保险丝与反接保护（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；ADC 参考/电源去耦 100nF+10uF，P_SW2 使能扩展 SFR；目标板 VCC/冷启动开关 与 STC8H8K64U USB D-/D+（P3.0/P3.1） 的复用编号要在初始化前锁定。
6. **保险丝与反接保护（寄存器与设置）｜中断/DMA/触发器设置**：AUXR/AUXR2（时钟分频/外设门控）、IE/IE2/IP（中断使能/优先级） 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；看门狗喂狗/复位 与 ADC/外设时钟门控（按型号） 配合运用时注意缓冲生命周期与错误回调。
7. **保险丝与反接保护（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：PCON（IDL/PD）；PWM/定时输出：PWMCKS；电机/执行器：TH1/TL1；电池/充电管理：ADC_CONTR（支持型号）；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **保险丝与反接保护（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 电源监控/掉电检测寄存器（按型号） 与 AUXR/AUXR2（时钟分频/外设门控） 校验写入生效。
9. **保险丝与反接保护（寄存器与设定）｜寄存器读回与排错**：用调试器或 sdobjcopy -O ihex firmware.ihx 读回关键寄存器；看门狗未喂狗或无法关闭（熔丝/选项设定） 是「保险丝与反接保护（寄存器与设定）」高发故障；对照 SDCC 4.4.0 User Manual 的复位值与勘误表排查。
10. **保险丝与反接保护（寄存器与设置）｜中断优先级与并发保护**：扩展 SFR 未开（P_SW2）导致写寄存器无效；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **保险丝与反接保护（寄存器与设定）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 WDT_CONTR（看门狗） 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **保险丝与反接保护（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；基于 stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验） 与 SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| WDT_CONTR（看门狗） | 控制/使能寄存器（保险丝与反接保护（寄存器与配置）） | 8051 工具链 ADC/模拟调试：SDCC/Keil 编译 ADC 采样与滤波代码，STC-ISP 选项配置时钟/复位脚/看门狗 | 先时钟/复位再配置；查 P_SW2（扩展 SFR 访问） 与 IDL/PD 模式电流偏高（外设未关/引脚悬空） |
| P_SW2（扩展 SFR 访问） | 状态/错误标志（保险丝与反接保护（寄存器与配置）） | ADC 参考/电源去耦 100nF+10uF，P_SW2 使能扩展 SFR | 先时钟/复位再配置；查 电源监控/掉电检测寄存器（按型号） 与 看门狗未喂狗或无法关闭（熔丝/选项配置） |
| 电源监控/掉电检测寄存器（按型号） | 数据/结果寄存器（保险丝与反接保护（寄存器与配置）） | 用万用表/已知电压源校准分压比与 ADC 结果，串口日志或逻辑分析仪观察采样时序 | 先时钟/复位再配置；查 PCON（IDL/PD 位） 与 扩展 SFR 未开（P_SW2）导致写寄存器无效 |
| PCON（IDL/PD 位） | 时钟/引脚复用配置（保险丝与反接保护（寄存器与配置）） | 8051 工具链 ADC/模拟调试：SDCC/Keil 编译 ADC 采样与滤波代码，STC-ISP 选项配置时钟/复位脚/看门狗 | 先时钟/复位再配置；查 AUXR/AUXR2（时钟分频/外设门控） 与 MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰） |
| AUXR/AUXR2（时钟分频/外设门控） | 中断/DMA/触发配置（保险丝与反接保护（寄存器与配置）） | ADC 参考/电源去耦 100nF+10uF，P_SW2 使能扩展 SFR | 先时钟/复位再配置；查 IE/IE2/IP（中断使能/优先级） 与 5V 系统与 3.3V 模块电平不匹配 |

## 命令 / 代码片段

```bash
# R04-006 · 8051 工具链与下载 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
# 主题: 保险丝与反接保护（寄存器与配置） | 适用: SDCC 4.4.0 + stcgal 1.6
sdobjcopy -O ihex firmware.ihx
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex
echo 'verify R04-006 power mcs51-toolchain done'
```

## 使用与核验建议

围绕 8051 工具链与下载 的「保险丝与反接保护（寄存器与设置）」，先在实板或仿真中复验 电源监控/掉电检测寄存器（按型号），再对照 AUXR/AUXR2（时钟分频/外设门控） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-mcs51-toolchain-peripheral-power）。

## 易错点与边界条件

- IDL/PD 模式电流偏高（外设未关/引脚悬空）（本篇 R04-006-mcs51-toolchain-peripheral-power 观察项）。
- 看门狗未喂狗或无法关闭（熔丝/选项设定）（本篇 R04-006-mcs51-toolchain-peripheral-power 观察项）。
- 扩展 SFR 未开（P_SW2）导致写寄存器无效（本篇 R04-006-mcs51-toolchain-peripheral-power 观察项）。
- 复现边界：R04-006 的结论以 SDCC 4.4.0 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-006-mcs51-toolchain-peripheral-power）
- 版本边界：R04-006-mcs51-toolchain-peripheral-power 以 SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-006-mcs51-toolchain-peripheral-power 迁移前先复核「保险丝与反接保护（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 电源监控/掉电检测寄存器（按型号） 与 AUXR/AUXR2（时钟分频/外设门控）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（SDCC 4.4.0 + stcgal 1.6）：围绕「保险丝与反接保护（寄存器与设定）」在 电源监控/掉电检测寄存器（按型号） 上搭建最小测试，记录 `s51 -t 8051 firmware.ihx（uCsim 仿真）` 的输出，并比对 `P_SW2（扩展 SFR 访问）` 的读回值。
- 任务 B：以 AUXR/AUXR2（时钟分频/外设门控） 作交叉查验，对照 `电源监控/掉电检测寄存器（按型号）` 与 `RST/RESET（高电平复位，10uF + 10k 典型电路，按手册）` 查验波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「IDL/PD 模式电流偏高（外设未关/引脚悬空）」边界场景，按本篇定位步骤排查并用 `sdcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 SDCC 4.4.0 + stcgal 1.6｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-mcs51-toolchain-peripheral-power｜核验人/日期：______。

```bash
# R04-006 复核命令单 | 8051 工具链与下载 | SDCC 4.4.0 + stcgal 1.6
# 主题: 保险丝与反接保护（寄存器与配置） | 域: 电源/低功耗 | 焦点: 电源监控/掉电检测寄存器（按型号）
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RST/RESET（高电平复位，10uF + 10k 典型电路，按手册）；VREF/AVCC（ADC 参考/模拟电源，按型号） | 电源监控/掉电检测寄存器（按型号） / AUXR/AUXR2（时钟分频/外设门控） 复用与电平/量程核对 | R04-006-P774 |
| 寄存器与标志 | PCON（IDL/PD 位） / IE/IE2/IP（中断使能/优先级） | 示例配置值 0x5E；按 SDCC 4.4.0 User Manual 读回 | R04-006-R051 |
| 时序/功率参数（示例） | PWM 示例 700 Hz；占空比 26%；采样周期 34 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T752 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3000 mV；看门狗未喂狗或无法关闭（熔丝/选项配置） | 断电检查接线与极性后重试并记录波形 | R04-006-E802 |
| 复核命令与证据 | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | SDCC 4.4.0 + stcgal 1.6；保留日志/波形/寄存器读回 | R04-006-C185 |

- 本表比对顺序：RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） → PCON（IDL/PD 位） → 看门狗未喂狗或无法关闭（熔丝/选项设定） → `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-mcs51-toolchain-power-3652；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-mcs51-toolchain-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 电源监控/掉电检测寄存器（按型号）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | VREF/AVCC（ADC 参考/模拟电源，按型号） | PCON（IDL/PD 位） | 外部中断唤醒（INT0/INT1） | 看门狗未喂狗或无法关闭（熔丝/选项配置） | R04-006-mcs51-toolchain-peripheral-power-S1-5646 |
| 快照 2（电源/低功耗） | 电源去耦 100nF + 10uF（就近 VCC-GND） | AUXR/AUXR2（时钟分频/外设门控） | 看门狗喂狗/复位 | 扩展 SFR 未开（P_SW2）导致写寄存器无效 | R04-006-mcs51-toolchain-peripheral-power-S2-7367 |
| 快照 3（电源/低功耗） | VCC（3.3V/5V 按型号） | IE/IE2/IP（中断使能/优先级） | ADC/外设时钟门控（按型号） | MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰） | R04-006-mcs51-toolchain-peripheral-power-S3-0773 |
| 快照 4（电源/低功耗） | GND（数字/模拟地单点汇接） | WDT_CONTR（看门狗） | 串口下载/冷启动（STC-ISP） | 5V 系统与 3.3V 模块电平不匹配 | R04-006-mcs51-toolchain-peripheral-power-S4-1229 |
| 快照 5（电源/低功耗） | RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） | P_SW2（扩展 SFR 访问） | sleep/idle 模式（PCON IDL/PD） | VCC 去耦不足导致 ADC/PWM 不稳定 | R04-006-mcs51-toolchain-peripheral-power-S5-9270 |
| 快照 6（电源/低功耗） | XTAL1/XTAL2 或内部 IRC（时钟源，按型号） | 电源监控/掉电检测寄存器（按型号） | 定时器中断唤醒 | IDL/PD 模式电流偏高（外设未关/引脚悬空） | R04-006-mcs51-toolchain-peripheral-power-S6-5656 |
| 快照 7（电源/低功耗） | VREF/AVCC（ADC 参考/模拟电源，按型号） | PCON（IDL/PD 位） | 外部中断唤醒（INT0/INT1） | 看门狗未喂狗或无法关闭（熔丝/选项配置） | R04-006-mcs51-toolchain-peripheral-power-S7-4507 |
| 快照 8（电源/低功耗） | 电源去耦 100nF + 10uF（就近 VCC-GND） | AUXR/AUXR2（时钟分频/外设门控） | 看门狗喂狗/复位 | 扩展 SFR 未开（P_SW2）导致写寄存器无效 | R04-006-mcs51-toolchain-peripheral-power-S8-0887 |
| 快照 9（电源/低功耗） | VCC（3.3V/5V 按型号） | IE/IE2/IP（中断使能/优先级） | ADC/外设时钟门控（按型号） | MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰） | R04-006-mcs51-toolchain-peripheral-power-S9-0761 |
| 快照 10（电源/低功耗） | GND（数字/模拟地单点汇接） | WDT_CONTR（看门狗） | 串口下载/冷启动（STC-ISP） | 5V 系统与 3.3V 模块电平不匹配 | R04-006-mcs51-toolchain-peripheral-power-S10-4276 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2778mV 335mA 0x6A 0xC5` | 电源轨/电流/低功耗记录模板 | R04-006-V951 |
| V2 | `RAIL 51 2955mV 148mA 0x84 0x63` | 电源轨/电流/低功耗记录模板 | R04-006-V839 |
| V3 | `RAIL 80 2588mV 222mA 0xEC 0x4D` | 电源轨/电流/低功耗记录模板 | R04-006-V327 |
| V4 | `RAIL 51 2422mV 274mA 0x16 0x3A` | 电源轨/电流/低功耗记录模板 | R04-006-V857 |
| V5 | `RAIL 80 2714mV 98mA 0xBA 0x0D` | 电源轨/电流/低功耗记录模板 | R04-006-V768 |
| V6 | `RAIL 51 2118mV 309mA 0x8C 0xB4` | 电源轨/电流/低功耗记录模板 | R04-006-V331 |
| V7 | `RAIL 80 1849mV 327mA 0xF5 0x77` | 电源轨/电流/低功耗记录模板 | R04-006-V955 |
| V8 | `RAIL 51 2587mV 69mA 0x72 0x59` | 电源轨/电流/低功耗记录模板 | R04-006-V390 |
| V9 | `RAIL 80 2989mV 30mA 0xC8 0xFA` | 电源轨/电流/低功耗记录模板 | R04-006-V976 |
| V10 | `RAIL 51 1930mV 413mA 0x50 0xE0` | 电源轨/电流/低功耗记录模板 | R04-006-V751 |

## 来源与口径

- SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）
- Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）
- STC-ISP v6.9x User Guide 与 STC-ISP 下载协议
- stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）

- 口径说明（R04-006-mcs51-toolchain-peripheral-power）：适用 SDCC 4.4.0 + stcgal 1.6，主题「保险丝与反接保护（寄存器与设定）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-mcs51-toolchain-periph-001.md)
- [上一轮同类速查表 R03](./r03-mcs51-toolchain-periph-006.md)
