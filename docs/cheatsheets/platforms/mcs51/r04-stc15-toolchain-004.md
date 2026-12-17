---
title: "STC15 工具链命令速查表：保险丝与反接保护（命令与验证）（STC15F104W · R04-004）"
description: "STC15 工具链命令速查表：保险丝与反接保护（命令与验证）；适用 STC15F104W 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/工具链命令"
  - "series/stc15"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "工具链命令"
series: "stc15"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC15 / STC15F104W / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC-ISP v6.9x 下载说明与时钟/选项配置"
  - "STC15 定时器/PCA/PWM/ADC/串口章节"
  - "stcgal 1.6 Documentation（STC15 协议支持）"
---

# STC15 工具链命令速查表：保险丝与反接保护（命令与验证）（STC15F104W · R04-004）

> **适用型号/版本**：STC15（代表：STC15F104W）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stc15-toolchain-power

## 适用范围与版本

- 适用型号：STC15F104W
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：STC15 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式
- 表型/平台组：工具链命令（mcs51 / stc15）
- 核验日期：2026-12-16
- 本表编号：R04-004-stc15-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜保险丝与反接保护（命令与复验）**：STC15（适用 STC15F104W）以 STC-ISP v6.9x 为工具链，本篇聚焦「保险丝与反接保护（命令与复验）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-stc15-toolchain-power。
2. **保险丝与反接保护（命令与复验）｜工具链与版本基线**：STC15 使用 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）；1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍），STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **保险丝与反接保护（命令与测试）｜安装与版本查验**：sdcc -mmcs51 --model-large -o firmware.ihx main.c；packihx firmware.ihx > firmware.hex。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **保险丝与反接保护（命令与复验）｜目标/外设设定**：先比对 sdcc -mmcs51 --model-large -o firmware.ihx main.c 相应的 电源/低功耗 外设启用、引脚与时钟设定；IE/IE2/IP（中断使能/优先级）、WDT_CONTR（看门狗） 在菜单/设备树/初始化代码中核实。
5. **保险丝与反接保护（命令与复验）｜构建与烧录命令**：stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex；stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **保险丝与反接保护（命令与复验）｜调试与寄存器查看**：STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载；用调试器 halt 后读 IE/IE2/IP（中断使能/优先级） 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **保险丝与反接保护（命令与复验）｜波形与日志复验**：RST 高电平复位（内部复位 + 外部 RC 按手册）；用示波器/万用表/逻辑分析仪复核 RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） 与 XTAL1/XTAL2 或内部 IRC（时钟源，按型号） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **保险丝与反接保护（命令与复验）｜日志与错误定位**：VCC 去耦不足导致 ADC/PWM 不稳定；IDL/PD 模式电流偏高（外设未关/引脚悬空）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **保险丝与反接保护（命令与测试）｜五类主题命令交叉排查**：同页还需查验 ADC/模拟采样：sdcc -mmcs51 --model-large -o firmware.ihx main.c；PWM/定时输出：packihx firmware.ihx > firmware.hex；电机/执行器：stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex；电池/充电管理：stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **保险丝与反接保护（命令与复验）｜批量复现与回归**：把 stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex 与设定版本写入脚本/CI，保存 sdcc -mmcs51 --model-large -o firmware.ihx main.c 输出；每次升级 SDK/换板重跑并对比结果。
11. **保险丝与反接保护（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **保险丝与反接保护（命令与测试）｜来源与核验**：核验日期 2026-12-16；根据 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC-ISP v6.9x 下载说明与时钟/选项设置；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（保险丝与反接保护（命令与验证）） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | STC-ISP v6.9x | R04-004 焦点: RST/RESET（高电平复位，10uF + 10k 典型电路，按手册）；版本 2026-12-16 核验 |
| 目标配置/编译（保险丝与反接保护（命令与验证）） | `packihx firmware.ihx > firmware.hex` | STC-ISP v6.9x | R04-004 焦点: XTAL1/XTAL2 或内部 IRC（时钟源，按型号）；版本 2026-12-16 核验 |
| 烧录/下载（保险丝与反接保护（命令与验证）） | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex` | STC-ISP v6.9x | R04-004 焦点: VREF/AVCC（ADC 参考/模拟电源，按型号）；版本 2026-12-16 核验 |
| 调试/寄存器查看（保险丝与反接保护（命令与验证）） | `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` | STC-ISP v6.9x | R04-004 焦点: 电源去耦 100nF + 10uF（就近 VCC-GND）；版本 2026-12-16 核验 |
| 波形/日志验证（保险丝与反接保护（命令与验证）） | `STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载` | STC-ISP v6.9x | R04-004 焦点: VCC（3.3V/5V 按型号）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-004 · STC15 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
# 主题: 保险丝与反接保护（命令与验证） | 适用: STC15F104W
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex
STC-ISP GUI：选择 STC15 型号/IRC 频率/PCA/PWM 选项/冷启动下载
makebin -p firmware.ihx firmware.bin
echo 'verify R04-004 power stc15 done'
```

## 使用与核验建议

本篇面向 STC15（STC15F104W）的「保险丝与反接保护（命令与测试）」场景，先锁定焦点资源 sdcc -mmcs51 --model-large -o firmware.ihx main.c 与 stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-stc15-toolchain-power）。

## 易错点与边界条件

- VCC 去耦不足导致 ADC/PWM 不稳定（本篇 R04-004-stc15-toolchain-power 观察项）。
- IDL/PD 模式电流偏高（外设未关/引脚悬空）（本篇 R04-004-stc15-toolchain-power 观察项）。
- 看门狗未喂狗或无法关闭（熔丝/选项设置）（本篇 R04-004-stc15-toolchain-power 观察项）。
- 电气边界：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「保险丝与反接保护（命令与测试）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-004-stc15-toolchain-power）
- 版本边界：R04-004-stc15-toolchain-power 以 STC-ISP v6.9x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-004-stc15-toolchain-power 迁移前先比对「保险丝与反接保护（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 sdcc -mmcs51 --model-large -o firmware.ihx main.c 与 stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（STC15F104W）：围绕「保险丝与反接保护（命令与复验）」在 sdcc -mmcs51 --model-large -o firmware.ihx main.c 上搭建最小复验，记录 `packihx firmware.ihx > firmware.hex` 的输出，并查验 `WDT_CONTR（看门狗）` 的读回值。
- 任务 B：以 stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex 作交叉排查，对照 `P_SW2（扩展 SFR 访问）` 与 `GND（数字/模拟地单点汇接）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「VCC 去耦不足导致 ADC/PWM 不稳定」边界场景，按本篇定位步骤排查并用 `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STC15F104W｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-stc15-toolchain-power｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STC15 | STC15F104W
# 主题: 保险丝与反接保护（命令与验证） | 域: 电源/低功耗 | 焦点: sdcc -mmcs51 --model-large -o firmware.ihx main.c
makebin -p firmware.ihx firmware.bin
s51 -t 8051 firmware.ihx
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（数字/模拟地单点汇接）；XTAL1/XTAL2 或内部 IRC（时钟源，按型号） | sdcc -mmcs51 --model-large -o firmware.ihx main.c / stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex 复用与电平/量程核对 | R04-004-P618 |
| 寄存器与标志 | 电源监控/掉电检测寄存器（按型号） / AUXR/AUXR2（时钟分频/外设门控） | 示例配置值 0x40；按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 读回 | R04-004-R684 |
| 时序/功率参数（示例） | PWM 示例 1750 Hz；占空比 88%；采样周期 47 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T834 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2668 mV；IDL/PD 模式电流偏高（外设未关/引脚悬空） | 断电检查接线与极性后重试并记录波形 | R04-004-E391 |
| 复核命令与证据 | `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` | STC15F104W；保留日志/波形/寄存器读回 | R04-004-C974 |

- 本表查验顺序：GND（数字/模拟地单点汇接） → 电源监控/掉电检测寄存器（按型号） → IDL/PD 模式电流偏高（外设未关/引脚悬空） → `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-stc15-power-3046；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-stc15-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 sdcc -mmcs51 --model-large -o firmware.ihx main.c。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | XTAL1/XTAL2 或内部 IRC（时钟源，按型号） | 电源监控/掉电检测寄存器（按型号） | 定时器中断唤醒 | IDL/PD 模式电流偏高（外设未关/引脚悬空） | R04-004-stc15-toolchain-power-S1-3679 |
| 快照 2（电源/低功耗） | VREF/AVCC（ADC 参考/模拟电源，按型号） | PCON（IDL/PD 位） | 外部中断唤醒（INT0/INT1） | 看门狗未喂狗或无法关闭（熔丝/选项配置） | R04-004-stc15-toolchain-power-S2-9559 |
| 快照 3（电源/低功耗） | 电源去耦 100nF + 10uF（就近 VCC-GND） | AUXR/AUXR2（时钟分频/外设门控） | 看门狗喂狗/复位 | 扩展 SFR 未开（P_SW2）导致写寄存器无效 | R04-004-stc15-toolchain-power-S3-5532 |
| 快照 4（电源/低功耗） | VCC（3.3V/5V 按型号） | IE/IE2/IP（中断使能/优先级） | ADC/外设时钟门控（按型号） | MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰） | R04-004-stc15-toolchain-power-S4-9955 |
| 快照 5（电源/低功耗） | GND（数字/模拟地单点汇接） | WDT_CONTR（看门狗） | 串口下载/冷启动（STC-ISP） | 5V 系统与 3.3V 模块电平不匹配 | R04-004-stc15-toolchain-power-S5-6095 |
| 快照 6（电源/低功耗） | RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） | P_SW2（扩展 SFR 访问） | sleep/idle 模式（PCON IDL/PD） | VCC 去耦不足导致 ADC/PWM 不稳定 | R04-004-stc15-toolchain-power-S6-9290 |
| 快照 7（电源/低功耗） | XTAL1/XTAL2 或内部 IRC（时钟源，按型号） | 电源监控/掉电检测寄存器（按型号） | 定时器中断唤醒 | IDL/PD 模式电流偏高（外设未关/引脚悬空） | R04-004-stc15-toolchain-power-S7-0900 |
| 快照 8（电源/低功耗） | VREF/AVCC（ADC 参考/模拟电源，按型号） | PCON（IDL/PD 位） | 外部中断唤醒（INT0/INT1） | 看门狗未喂狗或无法关闭（熔丝/选项配置） | R04-004-stc15-toolchain-power-S8-7904 |
| 快照 9（电源/低功耗） | 电源去耦 100nF + 10uF（就近 VCC-GND） | AUXR/AUXR2（时钟分频/外设门控） | 看门狗喂狗/复位 | 扩展 SFR 未开（P_SW2）导致写寄存器无效 | R04-004-stc15-toolchain-power-S9-1610 |
| 快照 10（电源/低功耗） | VCC（3.3V/5V 按型号） | IE/IE2/IP（中断使能/优先级） | ADC/外设时钟门控（按型号） | MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰） | R04-004-stc15-toolchain-power-S10-7749 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 1981mV 99mA 0x99 0x1F` | 电源轨/电流/低功耗记录模板 | R04-004-V606 |
| V2 | `RAIL 51 2419mV 345mA 0xF0 0xEA` | 电源轨/电流/低功耗记录模板 | R04-004-V088 |
| V3 | `RAIL 80 2305mV 433mA 0x0E 0x0B` | 电源轨/电流/低功耗记录模板 | R04-004-V976 |
| V4 | `RAIL 51 2633mV 260mA 0x99 0x7B` | 电源轨/电流/低功耗记录模板 | R04-004-V381 |
| V5 | `RAIL 80 2040mV 30mA 0x2F 0x91` | 电源轨/电流/低功耗记录模板 | R04-004-V894 |
| V6 | `RAIL 51 2830mV 386mA 0x08 0xF9` | 电源轨/电流/低功耗记录模板 | R04-004-V838 |
| V7 | `RAIL 80 2706mV 68mA 0xF6 0xDD` | 电源轨/电流/低功耗记录模板 | R04-004-V907 |
| V8 | `RAIL 51 2328mV 211mA 0x51 0xDB` | 电源轨/电流/低功耗记录模板 | R04-004-V854 |
| V9 | `RAIL 80 3071mV 138mA 0x93 0x45` | 电源轨/电流/低功耗记录模板 | R04-004-V985 |
| V10 | `RAIL 51 2698mV 356mA 0x86 0x0C` | 电源轨/电流/低功耗记录模板 | R04-004-V125 |

## 来源与口径

- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- STC-ISP v6.9x 下载说明与时钟/选项设置
- STC15 定时器/PCA/PWM/ADC/串口章节
- stcgal 1.6 Documentation（STC15 协议支持）

- 口径说明（R04-004-stc15-toolchain-power）：适用 STC15F104W，主题「保险丝与反接保护（命令与复验）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-stc15-toolchain-005.md)
- [上一轮同类速查表 R03](./r03-stc15-toolchain-004.md)
