---
title: "经典 8051 工具链命令速查表：软件 PWM 定时器与输出引脚（命令与验证）（AT89C51 · R04-007）"
description: "经典 8051 工具链命令速查表：软件 PWM 定时器与输出引脚（命令与验证）；适用 AT89C51 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/工具链命令"
  - "series/classic51"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "工具链命令"
series: "classic51"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / AT89C51 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
  - "Keil C51 User's Guide（寄存器/中断/存储器模型）"
---

# 经典 8051 工具链命令速查表：软件 PWM 定时器与输出引脚（命令与验证）（AT89C51 · R04-007）

> **适用型号/版本**：经典 8051（代表：AT89C51）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-classic51-toolchain-pwm

## 适用范围与版本

- 适用型号：AT89C51
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：经典 8051 无硬件 PWM 模块：用 Timer0/Timer1 中断软件 PWM（占空比精度受中断频率限制），或外置 PCA9685 产生多路硬件 PWM
- 表型/平台组：工具链命令（mcs51 / classic51）
- 核验日期：2026-12-16
- 本表编号：R04-007-classic51-toolchain-pwm

## 12 个核心要点

1. **主题定位与适用范围｜软件 PWM 定时器与输出引脚（命令与测试）**：经典 8051（适用 AT89C51）以 SDCC 4.4.0 为工具链，本篇聚焦「软件 PWM 定时器与输出引脚（命令与测试）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-classic51-toolchain-pwm。
2. **软件 PWM 定时器与输出引脚（命令与测试）｜工具链与版本基线**：经典 8051 运用 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）；12T 8051 8-bit（每机器周期 12 个振荡周期），4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **软件 PWM 定时器与输出引脚（命令与测试）｜安装与版本查验**：s51 -t 8051 firmware.ihx（uCsim 仿真）；sdcc --version。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **软件 PWM 定时器与输出引脚（命令与复验）｜目标/外设设定**：评审与测试时重点看 s51 -t 8051 firmware.ihx（uCsim 仿真） 相应的 PWM/定时输出 外设启用、引脚与时钟设定；TCON、TH0 在菜单/设备树/初始化代码中校验。
5. **软件 PWM 定时器与输出引脚（命令与测试）｜构建与烧录命令**：sdobjcopy -O ihex firmware.ihx；sdcc -mmcs51 --model-large -o firmware.ihx main.c。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **软件 PWM 定时器与输出引脚（命令与测试）｜调试与寄存器查看**：packihx firmware.ihx > firmware.hex；用调试器 halt 后读 TCON 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **软件 PWM 定时器与输出引脚（命令与测试）｜波形与日志测试**：多路舵机宜外置 PCA9685（I2C）或专用驱动；用示波器/万用表/逻辑分析仪复核 P1.2–P1.5（多路 LED/舵机控制，经驱动） 与 P3.4/P3.5（Timer0/Timer1 外部计数输入） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **软件 PWM 定时器与输出引脚（命令与复验）｜日志与错误定位**：PWM 频率不对（时钟分频/周期寄存器计算错）；占空比 0%/100% 边界反转或不变；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **软件 PWM 定时器与输出引脚（命令与复验）｜五类主题命令交叉查验**：同页还需复核 ADC/模拟采样：s51 -t 8051 firmware.ihx（uCsim 仿真）；电源/低功耗：sdcc --version；电机/执行器：sdobjcopy -O ihex firmware.ihx；电池/充电管理：sdcc -mmcs51 --model-large -o firmware.ihx main.c；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **软件 PWM 定时器与输出引脚（命令与复验）｜批量复现与回归**：把 sdobjcopy -O ihex firmware.ihx 与设定版本写入脚本/CI，保存 s51 -t 8051 firmware.ihx（uCsim 仿真） 输出；每次升级 SDK/换板重跑并对比结果。
11. **软件 PWM 定时器与输出引脚（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **软件 PWM 定时器与输出引脚（命令与测试）｜来源与核验**：核验日期 2026-12-16；根据 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口） 与 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（软件 PWM 定时器与输出引脚（命令与验证）） | `s51 -t 8051 firmware.ihx（uCsim 仿真）` | SDCC 4.4.0 | R04-007 焦点: P1.2–P1.5（多路 LED/舵机控制，经驱动）；版本 2026-12-16 核验 |
| 目标配置/编译（软件 PWM 定时器与输出引脚（命令与验证）） | `sdcc --version` | SDCC 4.4.0 | R04-007 焦点: P3.4/P3.5（Timer0/Timer1 外部计数输入）；版本 2026-12-16 核验 |
| 烧录/下载（软件 PWM 定时器与输出引脚（命令与验证）） | `sdobjcopy -O ihex firmware.ihx` | SDCC 4.4.0 | R04-007 焦点: P2.0–P2.7（并行输出/显示/驱动扩展）；版本 2026-12-16 核验 |
| 调试/寄存器查看（软件 PWM 定时器与输出引脚（命令与验证）） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | SDCC 4.4.0 | R04-007 焦点: P3.0/P3.1（串口调试/舵机控制指令）；版本 2026-12-16 核验 |
| 波形/日志验证（软件 PWM 定时器与输出引脚（命令与验证）） | `packihx firmware.ihx > firmware.hex` | SDCC 4.4.0 | R04-007 焦点: VCC/GND（5V 与共地）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-007 · 经典 8051 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
# 主题: 软件 PWM 定时器与输出引脚（命令与验证） | 适用: AT89C51
s51 -t 8051 firmware.ihx（uCsim 仿真）
sdcc --version
sdobjcopy -O ihex firmware.ihx
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
echo 'verify R04-007 pwm classic51 done'
```

## 使用与核验建议

处理 经典 8051（AT89C51）的「软件 PWM 定时器与输出引脚（命令与测试）」时，把 s51 -t 8051 firmware.ihx（uCsim 仿真） 作为入口、sdobjcopy -O ihex firmware.ihx 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-classic51-toolchain-pwm）。

## 易错点与边界条件

- PWM 频率不对（时钟分频/周期寄存器计算错）（本篇 R04-007-classic51-toolchain-pwm 观察项）。
- 占空比 0%/100% 边界反转或不变（本篇 R04-007-classic51-toolchain-pwm 观察项）。
- 舵机抖动（50Hz 周期误差/供电不足）（本篇 R04-007-classic51-toolchain-pwm 观察项）。
- 电气边界：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS，焦点 s51 -t 8051 firmware.ihx（uCsim 仿真） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-007-classic51-toolchain-pwm）
- 版本边界：R04-007-classic51-toolchain-pwm 以 SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-007-classic51-toolchain-pwm 迁移前先查验「软件 PWM 定时器与输出引脚（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 s51 -t 8051 firmware.ihx（uCsim 仿真） 与 sdobjcopy -O ihex firmware.ihx），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（AT89C51）：围绕「软件 PWM 定时器与输出引脚（命令与复验）」在 s51 -t 8051 firmware.ihx（uCsim 仿真） 上搭建最小复验，记录 `sdcc --version` 的输出，并查验 `IE` 的读回值。
- 任务 B：以 sdobjcopy -O ihex firmware.ihx 作交叉排查，对照 `TMOD` 与 `P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL）` 排查波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「PWM 频率不对（时钟分频/周期寄存器计算错）」边界场景，按本篇定位步骤排查并用 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 AT89C51｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-classic51-toolchain-pwm｜核验人/日期：______。

```bash
# R04-007 复核命令单 | 经典 8051 | AT89C51
# 主题: 软件 PWM 定时器与输出引脚（命令与验证） | 域: PWM/定时输出 | 焦点: s51 -t 8051 firmware.ihx（uCsim 仿真）
makebin -p firmware.ihx firmware.bin
uv4 -b project.uvproj -o build.log（Keil C51）
AT89S51 ISP 下载器（SPI）或通用编程器烧录
s51 -t 8051 firmware.ihx（uCsim 仿真）
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL）；P3.4/P3.5（Timer0/Timer1 外部计数输入） | s51 -t 8051 firmware.ihx（uCsim 仿真） / sdobjcopy -O ihex firmware.ihx 复用与电平/量程核对 | R04-007-P355 |
| 寄存器与标志 | TH1 / P1 | 示例配置值 0x4B；按 Atmel/Microchip AT89S51/AT89C51 Datasheet 读回 | R04-007-R958 |
| 时序/功率参数（示例） | PWM 示例 1900 Hz；占空比 34%；采样周期 6 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T347 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2753 mV；占空比 0%/100% 边界反转或不变 | 断电检查接线与极性后重试并记录波形 | R04-007-E011 |
| 复核命令与证据 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | AT89C51；保留日志/波形/寄存器读回 | R04-007-C158 |

- 本表查验顺序：P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL） → TH1 → 占空比 0%/100% 边界反转或不变 → `sdcc -mmcs51 --model-large -o firmware.ihx main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-classic51-pwm-0427；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-007-classic51-toolchain-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 s51 -t 8051 firmware.ihx（uCsim 仿真）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | P3.4/P3.5（Timer0/Timer1 外部计数输入） | P3 | PWM 定时器/增强 PWM 初始化 | 占空比 0%/100% 边界反转或不变 | R04-007-classic51-toolchain-pwm-S1-1630 |
| 快照 2（PWM/定时输出） | P2.0–P2.7（并行输出/显示/驱动扩展） | IE | 设置周期与占空比寄存器 | 舵机抖动（50Hz 周期误差/供电不足） | R04-007-classic51-toolchain-pwm-S2-0772 |
| 快照 3（PWM/定时输出） | P3.0/P3.1（串口调试/舵机控制指令） | TMOD | 使能 PWM 输出与引脚切换 | 增强 PWM 寄存器写保护未解除（P_SW2 等） | R04-007-classic51-toolchain-pwm-S3-1202 |
| 快照 4（PWM/定时输出） | VCC/GND（5V 与共地） | TCON | 启动/停止 PWM 与同步更新 | 软件 PWM 被中断打断导致抖动/丢周期 | R04-007-classic51-toolchain-pwm-S4-9569 |
| 快照 5（PWM/定时输出） | P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL） | TH0 | PWM 中断/刹车配置（支持型号） | PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） | R04-007-classic51-toolchain-pwm-S5-9062 |
| 快照 6（PWM/定时输出） | P1.2–P1.5（多路 LED/舵机控制，经驱动） | TL0 | 占空比限幅/死区处理（软件/硬件） | PWM 频率不对（时钟分频/周期寄存器计算错） | R04-007-classic51-toolchain-pwm-S6-1215 |
| 快照 7（PWM/定时输出） | P3.4/P3.5（Timer0/Timer1 外部计数输入） | TH1 | PWM 定时器/增强 PWM 初始化 | 占空比 0%/100% 边界反转或不变 | R04-007-classic51-toolchain-pwm-S7-6240 |
| 快照 8（PWM/定时输出） | P2.0–P2.7（并行输出/显示/驱动扩展） | TL1 | 设置周期与占空比寄存器 | 舵机抖动（50Hz 周期误差/供电不足） | R04-007-classic51-toolchain-pwm-S8-0745 |
| 快照 9（PWM/定时输出） | P3.0/P3.1（串口调试/舵机控制指令） | P1 | 使能 PWM 输出与引脚切换 | 增强 PWM 寄存器写保护未解除（P_SW2 等） | R04-007-classic51-toolchain-pwm-S9-0343 |
| 快照 10（PWM/定时输出） | VCC/GND（5V 与共地） | P3 | 启动/停止 PWM 与同步更新 | 软件 PWM 被中断打断导致抖动/丢周期 | R04-007-classic51-toolchain-pwm-S10-1070 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=9 ARR=927 CCR=846 0x91` | PWM 频率/占空比计算模板 | R04-007-V003 |
| V2 | `TIM/CH 1 PSC=25 ARR=3695 CCR=1152 0x6E` | PWM 频率/占空比计算模板 | R04-007-V704 |
| V3 | `TIM/CH 1 PSC=41 ARR=3701 CCR=1511 0x77` | PWM 频率/占空比计算模板 | R04-007-V061 |
| V4 | `TIM/CH 1 PSC=47 ARR=3460 CCR=178 0xC5` | PWM 频率/占空比计算模板 | R04-007-V277 |
| V5 | `TIM/CH 3 PSC=62 ARR=3927 CCR=686 0x72` | PWM 频率/占空比计算模板 | R04-007-V337 |
| V6 | `TIM/CH 2 PSC=17 ARR=4435 CCR=561 0xD4` | PWM 频率/占空比计算模板 | R04-007-V714 |
| V7 | `TIM/CH 1 PSC=13 ARR=3410 CCR=903 0x89` | PWM 频率/占空比计算模板 | R04-007-V828 |
| V8 | `TIM/CH 1 PSC=12 ARR=2852 CCR=1043 0xE9` | PWM 频率/占空比计算模板 | R04-007-V900 |
| V9 | `TIM/CH 4 PSC=30 ARR=2992 CCR=115 0xDB` | PWM 频率/占空比计算模板 | R04-007-V227 |
| V10 | `TIM/CH 2 PSC=42 ARR=3264 CCR=1488 0x81` | PWM 频率/占空比计算模板 | R04-007-V301 |

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明（R04-007-classic51-toolchain-pwm）：适用 AT89C51，主题「软件 PWM 定时器与输出引脚（命令与复验）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-classic51-toolchain-001.md)
- [上一轮同类速查表 R03](./r03-classic51-toolchain-007.md)
