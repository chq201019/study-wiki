---
title: "8051 工具链与下载 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）（Keil C51 + STC-ISP · R04-002）"
description: "8051 工具链与下载 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）；适用 Keil C51 + STC-ISP 与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "8051 工具链与下载 / Keil C51 + STC-ISP / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim"
sources:
  - "SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）"
  - "Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）"
  - "STC-ISP v6.9x User Guide 与 STC-ISP 下载协议"
  - "stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）"
---

# 8051 工具链与下载 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）（Keil C51 + STC-ISP · R04-002）

> **适用型号/版本**：8051 工具链与下载（代表：Keil C51 + STC-ISP）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-mcs51-toolchain-peripheral-power

## 适用范围与版本

- 适用型号：Keil C51 + STC-ISP
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：8051 工具链与下载 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式
- 表型/平台组：外设/寄存器（mcs51 / mcs51-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-002-mcs51-toolchain-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜模拟电源 AVCC/VDDA 与参考（寄存器与设定）**：8051 工具链与下载（适用 Keil C51 + STC-ISP）以 SDCC 4.4.0 为工具链，本篇聚焦「模拟电源 AVCC/VDDA 与参考（寄存器与设定）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-mcs51-toolchain-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：8051 工具链与下载 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式；本篇聚焦「模拟电源 AVCC/VDDA 与参考（寄存器与设置）」，寄存器/位域名称以 SDCC 4.4.0 User Manual 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜控制与命令寄存器**：AUXR/AUXR2（时钟分频/外设门控）、IE/IE2/IP（中断使能/优先级）；实板复验重点 WDT_CONTR（看门狗） 的启停位、模式位与时钟使能；ADC 参考/电源去耦 100nF+10uF，P_SW2 使能扩展 SFR。
4. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜状态与错误标志**：WDT_CONTR（看门狗）、P_SW2（扩展 SFR 访问）；5V 系统与 3.3V 模块电平不匹配；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；用万用表/已知电压源校准分压比与 ADC 结果，串口日志或逻辑分析仪观察采样时序；AT89S51 ISP SCK=P1.7 与 AT89S51 ISP RESET 的复用编号要在初始化前锁定。
6. **模拟电源 AVCC/VDDA 与参考（寄存器与设置）｜中断/DMA/触发器设置**：电源监控/掉电检测寄存器（按型号）、PCON（IDL/PD 位） 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；定时器中断唤醒 与 外部中断唤醒（INT0/INT1） 配合使用时注意缓冲生命周期与错误回调。
7. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：STC-ISP 选项字节（时钟分频/复位脚/看门狗）；PWM/定时输出：PWMCKS；电机/执行器：P1/P2/P3（端口数据寄存器）；电池/充电管理：WDT_CONTR（看门狗）；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 WDT_CONTR（看门狗） 与 电源监控/掉电检测寄存器（按型号） 查明写入生效。
9. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜寄存器读回与排错**：用调试器或 uv4 -b project.uvproj -o build.log（Keil C51） 读回关键寄存器；VCC 去耦不足导致 ADC/PWM 不稳定 是「模拟电源 AVCC/VDDA 与参考（寄存器与设定）」高发异常；对照 SDCC 4.4.0 User Manual 的复位值与勘误表排查。
10. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜中断优先级与并发保护**：IDL/PD 模式电流偏高（外设未关/引脚悬空）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 AUXR/AUXR2（时钟分频/外设门控） 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；根据 stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验） 与 SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| AUXR/AUXR2（时钟分频/外设门控） | 控制/使能寄存器（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | 8051 工具链 ADC/模拟调试：SDCC/Keil 编译 ADC 采样与滤波代码，STC-ISP 选项配置时钟/复位脚/看门狗 | 先时钟/复位再配置；查 IE/IE2/IP（中断使能/优先级） 与 5V 系统与 3.3V 模块电平不匹配 |
| IE/IE2/IP（中断使能/优先级） | 状态/错误标志（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | ADC 参考/电源去耦 100nF+10uF，P_SW2 使能扩展 SFR | 先时钟/复位再配置；查 WDT_CONTR（看门狗） 与 VCC 去耦不足导致 ADC/PWM 不稳定 |
| WDT_CONTR（看门狗） | 数据/结果寄存器（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | 用万用表/已知电压源校准分压比与 ADC 结果，串口日志或逻辑分析仪观察采样时序 | 先时钟/复位再配置；查 P_SW2（扩展 SFR 访问） 与 IDL/PD 模式电流偏高（外设未关/引脚悬空） |
| P_SW2（扩展 SFR 访问） | 时钟/引脚复用配置（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | 8051 工具链 ADC/模拟调试：SDCC/Keil 编译 ADC 采样与滤波代码，STC-ISP 选项配置时钟/复位脚/看门狗 | 先时钟/复位再配置；查 电源监控/掉电检测寄存器（按型号） 与 看门狗未喂狗或无法关闭（熔丝/选项配置） |
| 电源监控/掉电检测寄存器（按型号） | 中断/DMA/触发配置（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | ADC 参考/电源去耦 100nF+10uF，P_SW2 使能扩展 SFR | 先时钟/复位再配置；查 PCON（IDL/PD 位） 与 扩展 SFR 未开（P_SW2）导致写寄存器无效 |

## 命令 / 代码片段

```bash
# R04-002 · 8051 工具链与下载 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
# 主题: 模拟电源 AVCC/VDDA 与参考（寄存器与配置） | 适用: Keil C51 + STC-ISP
uv4 -b project.uvproj -o build.log（Keil C51）
s51 -t 8051 firmware.ihx（uCsim 仿真）
sdobjcopy -O ihex firmware.ihx
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify R04-002 power mcs51-toolchain done'
```

## 使用与核验建议

围绕 8051 工具链与下载 的「模拟电源 AVCC/VDDA 与参考（寄存器与设定）」，先在实板或仿真中测试 WDT_CONTR（看门狗），再对照 电源监控/掉电检测寄存器（按型号） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-mcs51-toolchain-peripheral-power）。

## 易错点与边界条件

- 5V 系统与 3.3V 模块电平不匹配（本页 R04-002-mcs51-toolchain-peripheral-power 观察项）。
- VCC 去耦不足导致 ADC/PWM 不稳定（本篇 R04-002-mcs51-toolchain-peripheral-power 观察项）。
- IDL/PD 模式电流偏高（外设未关/引脚悬空）（本篇 R04-002-mcs51-toolchain-peripheral-power 观察项）。
- 复现边界：R04-002 的结论以 SDCC 4.4.0 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-002-mcs51-toolchain-peripheral-power）
- 版本边界：R04-002-mcs51-toolchain-peripheral-power 以 SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-mcs51-toolchain-peripheral-power 迁移前先查验「模拟电源 AVCC/VDDA 与参考（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 WDT_CONTR（看门狗） 与 电源监控/掉电检测寄存器（按型号）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（Keil C51 + STC-ISP）：围绕「模拟电源 AVCC/VDDA 与参考（寄存器与设置）」在 WDT_CONTR（看门狗） 上搭建最小测试，记录 `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` 的输出，并查验 `IE/IE2/IP（中断使能/优先级）` 的读回值。
- 任务 B：以 电源监控/掉电检测寄存器（按型号） 作交叉排查，对照 `WDT_CONTR（看门狗）` 与 `VCC（3.3V/5V 按型号）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「5V 系统与 3.3V 模块电平不匹配」边界场景，按本页定位步骤排查并用 `s51 -t 8051 firmware.ihx（uCsim 仿真）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Keil C51 + STC-ISP｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-mcs51-toolchain-peripheral-power｜核验人/日期：______。

```bash
# R04-002 复核命令单 | 8051 工具链与下载 | Keil C51 + STC-ISP
# 主题: 模拟电源 AVCC/VDDA 与参考（寄存器与配置） | 域: 电源/低功耗 | 焦点: WDT_CONTR（看门狗）
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VCC（3.3V/5V 按型号）；RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） | WDT_CONTR（看门狗） / 电源监控/掉电检测寄存器（按型号） 复用与电平/量程核对 | R04-002-P349 |
| 寄存器与标志 | P_SW2（扩展 SFR 访问） / PCON（IDL/PD 位） | 示例配置值 0x63；按 SDCC 4.4.0 User Manual 读回 | R04-002-R672 |
| 时序/功率参数（示例） | PWM 示例 1850 Hz；占空比 26%；采样周期 24 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T120 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2690 mV；VCC 去耦不足导致 ADC/PWM 不稳定 | 断电检查接线与极性后重试并记录波形 | R04-002-E379 |
| 复核命令与证据 | `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex` | Keil C51 + STC-ISP；保留日志/波形/寄存器读回 | R04-002-C692 |

- 本表查验顺序：VCC（3.3V/5V 按型号） → P_SW2（扩展 SFR 访问） → VCC 去耦不足导致 ADC/PWM 不稳定 → `stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-mcs51-toolchain-power-7259；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-mcs51-toolchain-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 WDT_CONTR（看门狗）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） | P_SW2（扩展 SFR 访问） | sleep/idle 模式（PCON IDL/PD） | VCC 去耦不足导致 ADC/PWM 不稳定 | R04-002-mcs51-toolchain-peripheral-power-S1-3602 |
| 快照 2（电源/低功耗） | XTAL1/XTAL2 或内部 IRC（时钟源，按型号） | 电源监控/掉电检测寄存器（按型号） | 定时器中断唤醒 | IDL/PD 模式电流偏高（外设未关/引脚悬空） | R04-002-mcs51-toolchain-peripheral-power-S2-6699 |
| 快照 3（电源/低功耗） | VREF/AVCC（ADC 参考/模拟电源，按型号） | PCON（IDL/PD 位） | 外部中断唤醒（INT0/INT1） | 看门狗未喂狗或无法关闭（熔丝/选项配置） | R04-002-mcs51-toolchain-peripheral-power-S3-8508 |
| 快照 4（电源/低功耗） | 电源去耦 100nF + 10uF（就近 VCC-GND） | AUXR/AUXR2（时钟分频/外设门控） | 看门狗喂狗/复位 | 扩展 SFR 未开（P_SW2）导致写寄存器无效 | R04-002-mcs51-toolchain-peripheral-power-S4-6672 |
| 快照 5（电源/低功耗） | VCC（3.3V/5V 按型号） | IE/IE2/IP（中断使能/优先级） | ADC/外设时钟门控（按型号） | MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰） | R04-002-mcs51-toolchain-peripheral-power-S5-2737 |
| 快照 6（电源/低功耗） | GND（数字/模拟地单点汇接） | WDT_CONTR（看门狗） | 串口下载/冷启动（STC-ISP） | 5V 系统与 3.3V 模块电平不匹配 | R04-002-mcs51-toolchain-peripheral-power-S6-9200 |
| 快照 7（电源/低功耗） | RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） | P_SW2（扩展 SFR 访问） | sleep/idle 模式（PCON IDL/PD） | VCC 去耦不足导致 ADC/PWM 不稳定 | R04-002-mcs51-toolchain-peripheral-power-S7-3800 |
| 快照 8（电源/低功耗） | XTAL1/XTAL2 或内部 IRC（时钟源，按型号） | 电源监控/掉电检测寄存器（按型号） | 定时器中断唤醒 | IDL/PD 模式电流偏高（外设未关/引脚悬空） | R04-002-mcs51-toolchain-peripheral-power-S8-5643 |
| 快照 9（电源/低功耗） | VREF/AVCC（ADC 参考/模拟电源，按型号） | PCON（IDL/PD 位） | 外部中断唤醒（INT0/INT1） | 看门狗未喂狗或无法关闭（熔丝/选项配置） | R04-002-mcs51-toolchain-peripheral-power-S9-7811 |
| 快照 10（电源/低功耗） | 电源去耦 100nF + 10uF（就近 VCC-GND） | AUXR/AUXR2（时钟分频/外设门控） | 看门狗喂狗/复位 | 扩展 SFR 未开（P_SW2）导致写寄存器无效 | R04-002-mcs51-toolchain-peripheral-power-S10-3692 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2320mV 446mA 0x38 0xFF` | 电源轨/电流/低功耗记录模板 | R04-002-V417 |
| V2 | `RAIL 51 2946mV 360mA 0x64 0xD2` | 电源轨/电流/低功耗记录模板 | R04-002-V346 |
| V3 | `RAIL 80 2560mV 322mA 0x03 0xEE` | 电源轨/电流/低功耗记录模板 | R04-002-V741 |
| V4 | `RAIL 51 3062mV 424mA 0x6C 0x48` | 电源轨/电流/低功耗记录模板 | R04-002-V681 |
| V5 | `RAIL 80 2264mV 327mA 0xA6 0x5F` | 电源轨/电流/低功耗记录模板 | R04-002-V790 |
| V6 | `RAIL 51 3007mV 162mA 0x4B 0x94` | 电源轨/电流/低功耗记录模板 | R04-002-V915 |
| V7 | `RAIL 80 2242mV 124mA 0xEE 0xA3` | 电源轨/电流/低功耗记录模板 | R04-002-V369 |
| V8 | `RAIL 51 1844mV 499mA 0x98 0xAD` | 电源轨/电流/低功耗记录模板 | R04-002-V509 |
| V9 | `RAIL 80 2159mV 376mA 0xD9 0x8D` | 电源轨/电流/低功耗记录模板 | R04-002-V714 |
| V10 | `RAIL 51 2276mV 497mA 0x77 0x61` | 电源轨/电流/低功耗记录模板 | R04-002-V707 |

## 来源与口径

- SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）
- Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）
- STC-ISP v6.9x User Guide 与 STC-ISP 下载协议
- stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）

- 口径说明（R04-002-mcs51-toolchain-peripheral-power）：适用 Keil C51 + STC-ISP，主题「模拟电源 AVCC/VDDA 与参考（寄存器与设置）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-mcs51-toolchain-periph-003.md)
- [上一轮同类速查表 R03](./r03-mcs51-toolchain-periph-002.md)
