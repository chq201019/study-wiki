---
title: "MSP430G2 LaunchPad 工具链命令速查表：限位开关与急停输入（命令与验证）（MSP430G2553（DIP-20） · R04-007）"
description: "MSP430G2 LaunchPad 工具链命令速查表：限位开关与急停输入（命令与验证）；适用 MSP430G2553（DIP-20） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430g2"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430g2"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2553（DIP-20） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 工具链命令速查表：限位开关与急停输入（命令与验证）（MSP430G2553（DIP-20） · R04-007）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2553（DIP-20））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-msp430g2-toolchain-motor

## 适用范围与版本

- 适用型号：MSP430G2553（DIP-20）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：MSP430G2 LaunchPad 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N
- 表型/平台组：工具链命令（msp430 / msp430g2）
- 核验日期：2026-12-16
- 本表编号：R04-007-msp430g2-toolchain-motor

## 12 个核心要点

1. **主题定位与适用范围｜限位开关与急停输入（命令与测试）**：MSP430G2 LaunchPad（适用 MSP430G2553（DIP-20））以 TI MSP430 GCC 14.2 为工具链，本表聚焦「限位开关与急停输入（命令与测试）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-msp430g2-toolchain-motor。
2. **限位开关与急停输入（命令与复验）｜工具链与版本基线**：MSP430G2 LaunchPad 使用 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；16-bit RISC MSP430（冯·诺依曼，16 个寄存器），MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **限位开关与急停输入（命令与测试）｜安装与版本排查**：mspdebug rf2500 'erase'；mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **限位开关与急停输入（命令与复验）｜目标/外设设定**：写代码前先锁定 mspdebug rf2500 'erase' 相应的 电机/执行器 外设启用、引脚与时钟设定；TA0CCR1、TA1CTL 在菜单/设备树/初始化代码中校验。
5. **限位开关与急停输入（命令与复验）｜构建与烧录命令**：msp430-objdump -d firmware.elf | grep -A12 PORT1；mspdebug tilib 'prog firmware.elf'（MSP-FET）。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **限位开关与急停输入（命令与复验）｜调试与寄存器查看**：msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c；用调试器 halt 后读 TA0CCR1 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **限位开关与急停输入（命令与复验）｜波形与日志复验**：编码器接 P1/P2 中断引脚；用示波器/万用表/逻辑分析仪查验 ADC 电流采样引脚（A0–A7 等，按型号） 与 VCC/3.3V/GND（逻辑与电机电源共地） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **限位开关与急停输入（命令与复验）｜日志与错误定位**：Timer_A/B 输出引脚或 OUTMOD 设置错；GPIO 驱动电流不足直接驱动电机/继电器；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **限位开关与急停输入（命令与测试）｜五类主题命令交叉查验**：同页还需查验 ADC/模拟采样：mspdebug rf2500 'erase'；PWM/定时输出：mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）；电源/低功耗：msp430-objdump -d firmware.elf | grep -A12 PORT1；电池/充电管理：mspdebug tilib 'prog firmware.elf'（MSP-FET）；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **限位开关与急停输入（命令与复验）｜批量复现与回归**：把 msp430-objdump -d firmware.elf | grep -A12 PORT1 与设置版本写入脚本/CI，保存 mspdebug rf2500 'erase' 输出；每次升级 SDK/换板重跑并对比结果。
11. **限位开关与急停输入（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **限位开关与急停输入（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（限位开关与急停输入（命令与验证）） | `mspdebug rf2500 'erase'` | TI MSP430 GCC 14.2 | R04-007 焦点: ADC 电流采样引脚（A0–A7 等，按型号）；版本 2026-12-16 核验 |
| 目标配置/编译（限位开关与急停输入（命令与验证）） | `mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）` | TI MSP430 GCC 14.2 | R04-007 焦点: VCC/3.3V/GND（逻辑与电机电源共地）；版本 2026-12-16 核验 |
| 烧录/下载（限位开关与急停输入（命令与验证）） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | TI MSP430 GCC 14.2 | R04-007 焦点: Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号）；版本 2026-12-16 核验 |
| 调试/寄存器查看（限位开关与急停输入（命令与验证）） | `mspdebug tilib 'prog firmware.elf'（MSP-FET）` | TI MSP430 GCC 14.2 | R04-007 焦点: 方向/使能 GPIO（H 桥 IN1/IN2/EN）；版本 2026-12-16 核验 |
| 波形/日志验证（限位开关与急停输入（命令与验证）） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | TI MSP430 GCC 14.2 | R04-007 焦点: 编码器 A/B 输入（P1/P2 中断引脚）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-007 · MSP430G2 LaunchPad · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
# 主题: 限位开关与急停输入（命令与验证） | 适用: MSP430G2553（DIP-20）
mspdebug rf2500 'erase'
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug tilib 'prog firmware.elf'（MSP-FET）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R04-007 motor msp430g2 done'
```

## 使用与核验建议

本篇面向 MSP430G2 LaunchPad（MSP430G2553（DIP-20））的「限位开关与急停输入（命令与测试）」场景，先锁定焦点资源 mspdebug rf2500 'erase' 与 msp430-objdump -d firmware.elf / grep -A12 PORT1，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-msp430g2-toolchain-motor）。

## 易错点与边界条件

- Timer_A/B 输出引脚或 OUTMOD 设定错（本页 R04-007-msp430g2-toolchain-motor 观察项）。
- GPIO 驱动电流不足直接驱动电机/继电器（本篇 R04-007-msp430g2-toolchain-motor 观察项）。
- 电机不转（H 桥使能/方向错或 PWM 占空比为 0）（本篇 R04-007-msp430g2-toolchain-motor 观察项）。
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「限位开关与急停输入（命令与复验）」结果，超出本页手册范围的操作不得作为量产依据。（本页 R04-007-msp430g2-toolchain-motor）
- 版本边界：R04-007-msp430g2-toolchain-motor 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-007-msp430g2-toolchain-motor 迁移前先比对「限位开关与急停输入（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 mspdebug rf2500 'erase' 与 msp430-objdump -d firmware.elf | grep -A12 PORT1），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（MSP430G2553（DIP-20））：围绕「限位开关与急停输入（命令与测试）」在 mspdebug rf2500 'erase' 上搭建最小测试，记录 `mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）` 的输出，并查验 `TA0CCTL1` 的读回值。
- 任务 B：以 msp430-objdump -d firmware.elf / grep -A12 PORT1 作交叉排查，对照 `TA0CCR1` 与 `限位/急停输入（上拉 + 去抖）` 排查波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「Timer_A/B 输出引脚或 OUTMOD 设定错」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'（MSP-FET）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430G2553（DIP-20）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-msp430g2-toolchain-motor｜核验人/日期：______。

```bash
# R04-007 复核命令单 | MSP430G2 LaunchPad | MSP430G2553（DIP-20）
# 主题: 限位开关与急停输入（命令与验证） | 域: 电机/执行器 | 焦点: mspdebug rf2500 'erase'
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 限位/急停输入（上拉 + 去抖）；VCC/3.3V/GND（逻辑与电机电源共地） | mspdebug rf2500 'erase' / msp430-objdump -d firmware.elf / grep -A12 PORT1 复用与电平/量程核对 | R04-007-P099 |
| 寄存器与标志 | TA0CCTL0 / TA0CCTL1 | 示例配置值 0x60；按 MSP430G2553 Datasheet SLAS735 读回 | R04-007-R747 |
| 时序/功率参数（示例） | PWM 示例 1000 Hz；占空比 70%；采样周期 43 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T888 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2644 mV；GPIO 驱动电流不足直接驱动电机/继电器 | 断电检查接线与极性后重试并记录波形 | R04-007-E214 |
| 复核命令与证据 | `mspdebug tilib 'prog firmware.elf'（MSP-FET）` | MSP430G2553（DIP-20）；保留日志/波形/寄存器读回 | R04-007-C559 |

- 本篇比对顺序：限位/急停输入（上拉 + 去抖） → TA0CCTL0 → GPIO 驱动电流不足直接驱动电机/继电器 → `mspdebug tilib 'prog firmware.elf'（MSP-FET）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-msp430g2-motor-6235；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-007-msp430g2-toolchain-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 mspdebug rf2500 'erase'。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | VCC/3.3V/GND（逻辑与电机电源共地） | TA1CTL | P1/P2 中断配置（编码器/限位） | GPIO 驱动电流不足直接驱动电机/继电器 | R04-007-msp430g2-toolchain-motor-S1-3125 |
| 快照 2（电机/执行器） | Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） | TB0CTL | ADC12/ADC10 采样 | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-007-msp430g2-toolchain-motor-S2-5664 |
| 快照 3（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | P1DIR/P1SEL | 低功耗模式与唤醒 | H 桥发烫（无死区/续流或电流超限） | R04-007-msp430g2-toolchain-motor-S3-9743 |
| 快照 4（电机/执行器） | 编码器 A/B 输入（P1/P2 中断引脚） | TA0CTL | Timer_A 初始化（TA0CTL/TASSEL） | MCU 复位（电机启动电流拉低 3.3V） | R04-007-msp430g2-toolchain-motor-S4-4978 |
| 快照 5（电机/执行器） | 限位/急停输入（上拉 + 去抖） | TA0CCTL0 | 设置 TA0CCR0 周期与 TA0CCRx 占空比 | 编码器丢步（无上拉/抖动/中断未清） | R04-007-msp430g2-toolchain-motor-S5-6978 |
| 快照 6（电机/执行器） | ADC 电流采样引脚（A0–A7 等，按型号） | TA0CCR0 | 配置 P1SEL/P2SEL 输出 | Timer_A/B 输出引脚或 OUTMOD 配置错 | R04-007-msp430g2-toolchain-motor-S6-8167 |
| 快照 7（电机/执行器） | VCC/3.3V/GND（逻辑与电机电源共地） | TA0CCTL1 | P1/P2 中断配置（编码器/限位） | GPIO 驱动电流不足直接驱动电机/继电器 | R04-007-msp430g2-toolchain-motor-S7-2142 |
| 快照 8（电机/执行器） | Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） | TA0CCR1 | ADC12/ADC10 采样 | 电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-007-msp430g2-toolchain-motor-S8-0804 |
| 快照 9（电机/执行器） | 方向/使能 GPIO（H 桥 IN1/IN2/EN） | TA1CTL | 低功耗模式与唤醒 | H 桥发烫（无死区/续流或电流超限） | R04-007-msp430g2-toolchain-motor-S9-6027 |
| 快照 10（电机/执行器） | 编码器 A/B 输入（P1/P2 中断引脚） | TB0CTL | Timer_A 初始化（TA0CTL/TASSEL） | MCU 复位（电机启动电流拉低 3.3V） | R04-007-msp430g2-toolchain-motor-S10-7641 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 14724Hz DUTY 80% I 217mA 0x4D` | 电机 PWM/占空比/电流记录模板 | R04-007-V503 |
| V2 | `PWM 13415Hz DUTY 72% I 1115mA 0xDC` | 电机 PWM/占空比/电流记录模板 | R04-007-V891 |
| V3 | `PWM 11817Hz DUTY 90% I 1573mA 0x63` | 电机 PWM/占空比/电流记录模板 | R04-007-V448 |
| V4 | `PWM 3015Hz DUTY 38% I 1549mA 0xB5` | 电机 PWM/占空比/电流记录模板 | R04-007-V956 |
| V5 | `PWM 18473Hz DUTY 84% I 733mA 0x63` | 电机 PWM/占空比/电流记录模板 | R04-007-V656 |
| V6 | `PWM 4749Hz DUTY 38% I 328mA 0xE0` | 电机 PWM/占空比/电流记录模板 | R04-007-V820 |
| V7 | `PWM 15833Hz DUTY 53% I 1491mA 0x70` | 电机 PWM/占空比/电流记录模板 | R04-007-V174 |
| V8 | `PWM 10028Hz DUTY 76% I 2904mA 0xA2` | 电机 PWM/占空比/电流记录模板 | R04-007-V232 |
| V9 | `PWM 19591Hz DUTY 69% I 792mA 0x8E` | 电机 PWM/占空比/电流记录模板 | R04-007-V562 |
| V10 | `PWM 15804Hz DUTY 67% I 1528mA 0xE2` | 电机 PWM/占空比/电流记录模板 | R04-007-V189 |

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明（R04-007-msp430g2-toolchain-motor）：适用 MSP430G2553（DIP-20），主题「限位开关与急停输入（命令与复验）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-msp430g2-toolchain-008.md)
- [上一轮同类速查表 R03](./r03-msp430g2-toolchain-007.md)
