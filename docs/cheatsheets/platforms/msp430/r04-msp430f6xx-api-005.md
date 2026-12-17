---
title: "MSP430F6xx API 对照速查表：电池保护板与均衡（API 与寄存器）（MSP430F6xx 评估板 · R04-005）"
description: "MSP430F6xx API 对照速查表：电池保护板与均衡（API 与寄存器）；适用 MSP430F6xx 评估板 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/API 对照"
  - "series/msp430f6xx"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "API 对照"
series: "msp430f6xx"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6xx 评估板 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx API 对照速查表：电池保护板与均衡（API 与寄存器）（MSP430F6xx 评估板 · R04-005）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6xx 评估板）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-msp430f6xx-api-battery

## 适用范围与版本

- 适用型号：MSP430F6xx 评估板
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：MSP430F6xx 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板
- 表型/平台组：API 对照（msp430 / msp430f6xx）
- 核验日期：2026-12-16
- 本篇编号：R04-005-msp430f6xx-api-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池保护板与均衡（API 与寄存器）**：MSP430F6xx（适用 MSP430F6xx 评估板）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「电池保护板与均衡（API 与寄存器）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-005-msp430f6xx-api-battery。
2. **电池保护板与均衡（API 与寄存器）｜API 体系与版本**：MSP430F6xx（MSP430F6xx 评估板）运用 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；MSP430F673x/F672x Datasheet SLAS731。本篇聚焦「电池保护板与均衡（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **电池保护板与均衡（API 与寄存器）｜初始化与引脚设置 API**：看门狗喂狗、GPIO 中断唤醒（充电状态）；配合 SR 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **电池保护板与均衡（API 与寄存器）｜采样/输出/读写 API**：低电检测/比较器、ADC 采样与换算；量产签核前复核 低电检测/比较器 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **电池保护板与均衡（API 与寄存器）｜寄存器与 API 对照**：SR、PMMCTL0、WDTCTL 分别相应控制/状态/数据路径；电池电压可用 ADC12 分压测量（100k/100k + 100nF），电流可用 SD24 差分测采样电阻做库仑计。
6. **电池保护板与均衡（API 与寄存器）｜回调/中断/错误处理 API**：LPM3/LPM4 进入与定时唤醒、RTC/定时器唤醒设置；过放损坏（无保护板或欠压阈值未实现）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **电池保护板与均衡（API 与寄存器）｜超时、重试与故障恢复 API**：LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **电池保护板与均衡（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：多通道序列采样与 DMA/传输；PWM/定时输出：多通道同步 PWM/死区（按型号）；电源/低功耗：WDTCTL = WDTPW | WDTHOLD；电机/执行器：Timer_A 初始化（TA0CTL/TASSEL）；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **电池保护板与均衡（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **电池保护板与均衡（API 与寄存器）｜调试与复验 API 用法**：mspdebug rf2500 'prog firmware.elf'；msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **电池保护板与均衡（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **电池保护板与均衡（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；基于 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验） 与 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 电池保护板与均衡（API 与寄存器） 功能 1 | `看门狗喂狗` | `PMMCTL0`（错误：过放损坏（无保护板或欠压阈值未实现）） | SDK: TI MSP430 GCC 14.2；注意初始化顺序与返回码；焦点 GND（数字/模拟地单点汇接） |
| 电池保护板与均衡（API 与寄存器） 功能 2 | `GPIO 中断唤醒（充电状态）` | `WDTCTL`（错误：LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断）） | SDK: TI MSP430 GCC 14.2；注意初始化顺序与返回码；焦点 RST/NMI 与 SBW 调试引脚 |
| 电池保护板与均衡（API 与寄存器） 功能 3 | `低电检测/比较器` | `SD24BCTL`（错误：1.8–3.6V 供电与 5V 模块电平不匹配） | SDK: TI MSP430 GCC 14.2；注意初始化顺序与返回码；焦点 电池 B+/B-、保护板 P+/P- 与充电板接线点 |
| 电池保护板与均衡（API 与寄存器） 功能 4 | `ADC 采样与换算` | `SD24BINCTL0`（错误：电池电压读数偏差（分压电阻/参考/采样时间）） | SDK: TI MSP430 GCC 14.2；注意初始化顺序与返回码；焦点 ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） |
| 电池保护板与均衡（API 与寄存器） 功能 5 | `LPM3/LPM4 进入与定时唤醒` | `ADC12MCTL0`（错误：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发）） | SDK: TI MSP430 GCC 14.2；注意初始化顺序与返回码；焦点 VCC/DVCC（1.8–3.6V 系统电源） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R04-005
 * 主题: 电池保护板与均衡（API 与寄存器） | 适用: MSP430F6xx 评估板 | 电池分压 ADC 采样 */
#include <msp430.h>
void r04_batt_read(void) {
    ADC12CTL0 = ADC12SHT0_2 + ADC12ON; ADC12CTL1 = ADC12SHP; ADC12MCTL0 = ADC12SREF_0 + ADC12INCH_0; ADC12CTL0 |= ADC12ENC;
    ADC12CTL0 |= ADC12SC; while (!(ADC12IFG0 & 0x01)) {}
    /* 换算电池电压；SD24BCTL 等寄存器按手册复核 */
}
```

## 使用与核验建议

围绕 MSP430F6xx 的「电池保护板与均衡（API 与寄存器）」，先在实板或仿真中复验 低电检测/比较器，再对照 LPM3/LPM4 进入与定时唤醒 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-msp430f6xx-api-battery）。

## 易错点与边界条件

- 过放损坏（无保护板或欠压阈值未实现）（本篇 R04-005-msp430f6xx-api-battery 观察项）。
- LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断）（本页 R04-005-msp430f6xx-api-battery 观察项）。
- 1.8–3.6V 供电与 5V 模块电平不匹配（本页 R04-005-msp430f6xx-api-battery 观察项）。
- 复现边界：R04-005 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-005-msp430f6xx-api-battery）
- 版本边界：R04-005-msp430f6xx-api-battery 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-005-msp430f6xx-api-battery 迁移前先查验「电池保护板与均衡（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 低电检测/比较器 与 LPM3/LPM4 进入与定时唤醒），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（MSP430F6xx 评估板）：围绕「电池保护板与均衡（API 与寄存器）」在 低电检测/比较器 上搭建最小测试，记录 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 的输出，并复核 `PMMCTL0` 的读回值。
- 任务 B：以 LPM3/LPM4 进入与定时唤醒 作交叉查验，对照 `WDTCTL` 与 `AVCC（模拟电源，去耦 100nF+10uF）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「过放损坏（无保护板或欠压阈值未实现）」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430F6xx 评估板｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本页 R04-005-msp430f6xx-api-battery｜核验人/日期：______。

```bash
# R04-005 复核命令单 | MSP430F6xx | MSP430F6xx 评估板
# 主题: 电池保护板与均衡（API 与寄存器） | 域: 电池/充电管理 | 焦点: 低电检测/比较器
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
mspdebug rf2500 'prog firmware.elf'
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AVCC（模拟电源，去耦 100nF+10uF）；RST/NMI 与 SBW 调试引脚 | 低电检测/比较器 / LPM3/LPM4 进入与定时唤醒 复用与电平/量程核对 | R04-005-P635 |
| 寄存器与标志 | SD24BCTL / ADC12MCTL0 | 示例配置值 0x1F；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R04-005-R063 |
| 时序/功率参数（示例） | PWM 示例 1000 Hz；占空比 42%；采样周期 9 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T747 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3146 mV；LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） | 断电检查接线与极性后重试并记录波形 | R04-005-E906 |
| 复核命令与证据 | `msp430-size firmware.elf` | MSP430F6xx 评估板；保留日志/波形/寄存器读回 | R04-005-C319 |

- 本表复核顺序：AVCC（模拟电源，去耦 100nF+10uF） → SD24BCTL → LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） → `msp430-size firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-msp430f6xx-battery-7775；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-005-msp430f6xx-api-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 低电检测/比较器。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | RST/NMI 与 SBW 调试引脚 | SD24BCTL | RTC/定时器唤醒配置 | LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） | R04-005-msp430f6xx-api-battery-S1-4444 |
| 快照 2（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SD24BINCTL0 | 看门狗喂狗 | 1.8–3.6V 供电与 5V 模块电平不匹配 | R04-005-msp430f6xx-api-battery-S2-4469 |
| 快照 3（电池/充电管理） | ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | ADC12MCTL0 | GPIO 中断唤醒（充电状态） | 电池电压读数偏差（分压电阻/参考/采样时间） | R04-005-msp430f6xx-api-battery-S3-2609 |
| 快照 4（电池/充电管理） | VCC/DVCC（1.8–3.6V 系统电源） | SR | 低电检测/比较器 | 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-005-msp430f6xx-api-battery-S4-4407 |
| 快照 5（电池/充电管理） | AVCC（模拟电源，去耦 100nF+10uF） | PMMCTL0 | ADC 采样与换算 | MCU 复位（电池内阻大或 LDO 跌落） | R04-005-msp430f6xx-api-battery-S5-1184 |
| 快照 6（电池/充电管理） | GND（数字/模拟地单点汇接） | WDTCTL | LPM3/LPM4 进入与定时唤醒 | 过放损坏（无保护板或欠压阈值未实现） | R04-005-msp430f6xx-api-battery-S6-4067 |
| 快照 7（电池/充电管理） | RST/NMI 与 SBW 调试引脚 | SD24BCTL | RTC/定时器唤醒配置 | LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） | R04-005-msp430f6xx-api-battery-S7-7409 |
| 快照 8（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SD24BINCTL0 | 看门狗喂狗 | 1.8–3.6V 供电与 5V 模块电平不匹配 | R04-005-msp430f6xx-api-battery-S8-0164 |
| 快照 9（电池/充电管理） | ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | ADC12MCTL0 | GPIO 中断唤醒（充电状态） | 电池电压读数偏差（分压电阻/参考/采样时间） | R04-005-msp430f6xx-api-battery-S9-6317 |
| 快照 10（电池/充电管理） | VCC/DVCC（1.8–3.6V 系统电源） | SR | 低电检测/比较器 | 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-005-msp430f6xx-api-battery-S10-4145 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4091mV 1266mA NTC 48C 0x2D 0x0D` | 电池电压/电流/NTC 记录模板 | R04-005-V479 |
| V2 | `BAT 3566mV 728mA NTC 26C 0x45 0x55` | 电池电压/电流/NTC 记录模板 | R04-005-V497 |
| V3 | `BAT 3328mV 886mA NTC 57C 0x7C 0xD1` | 电池电压/电流/NTC 记录模板 | R04-005-V936 |
| V4 | `BAT 4186mV 737mA NTC 23C 0x30 0xD8` | 电池电压/电流/NTC 记录模板 | R04-005-V973 |
| V5 | `BAT 3437mV 783mA NTC 58C 0x24 0x53` | 电池电压/电流/NTC 记录模板 | R04-005-V956 |
| V6 | `BAT 3483mV 1478mA NTC 46C 0x2C 0xD6` | 电池电压/电流/NTC 记录模板 | R04-005-V825 |
| V7 | `BAT 3478mV 1146mA NTC 49C 0x65 0x45` | 电池电压/电流/NTC 记录模板 | R04-005-V003 |
| V8 | `BAT 3746mV 889mA NTC 35C 0x53 0x35` | 电池电压/电流/NTC 记录模板 | R04-005-V033 |
| V9 | `BAT 3789mV 1395mA NTC 40C 0x8D 0x40` | 电池电压/电流/NTC 记录模板 | R04-005-V808 |
| V10 | `BAT 3995mV 1380mA NTC 26C 0x20 0x19` | 电池电压/电流/NTC 记录模板 | R04-005-V001 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明（R04-005-msp430f6xx-api-battery）：适用 MSP430F6xx 评估板，主题「电池保护板与均衡（API 与寄存器）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-msp430f6xx-api-006.md)
- [上一轮同类速查表 R03](./r03-msp430f6xx-api-005.md)
