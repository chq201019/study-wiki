---
title: "STC15 移植/验证速查表：从 ATmega328P 迁到 STC15——电源路径与 USB 电池切换（迁移与回归）（ATmega328P → STC15 · R04-001）"
description: "STC15 移植/验证速查表：电源路径与 USB 电池切换（迁移与回归）；适用 ATmega328P → STC15 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/stc15"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "移植/验证"
series: "stc15"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC15 / ATmega328P → STC15 / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC-ISP v6.9x 下载说明与时钟/选项配置"
  - "STC15 定时器/PCA/PWM/ADC/串口章节"
  - "stcgal 1.6 Documentation（STC15 协议支持）"
---

# STC15 移植/验证速查表：从 ATmega328P 迁到 STC15——电源路径与 USB 电池切换（迁移与回归）（ATmega328P → STC15 · R04-001）

> **适用型号/版本**：STC15（代表：ATmega328P → STC15）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stc15-porting-battery

## 适用范围与版本

- 适用型号：ATmega328P → STC15
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：STC15 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗
- 表型/平台组：移植/复验（mcs51 / stc15）
- 核验日期：2026-12-16
- 本表编号：R04-001-stc15-porting-battery

## 12 个核心要点

1. **从 ATmega328P 平台迁到 STC15 平台｜迁移范围与版本基线**：目标为 STC15（ATmega328P → STC15），目标 SDK STC-ISP v6.9x；源平台 ATmega328P，源 SDK avr-gcc 14.2 + avr-libc 2.2.0。本篇围绕「电源路径与 USB 电池切换（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ATmega328P 平台迁到 STC15 平台｜核心差异总览**：源 电池/充电管理 控制器：ATmega328P 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压与低功耗采样；目标：STC15 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 ATmega328P 平台迁到 STC15 平台｜引脚/电平/量程/去耦比对**：源侧 RESET（复位与下载）（5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换）；目标侧 VREF/AVCC（ADC 参考/模拟电源，按型号）（5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V））。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 ATmega328P 平台迁到 STC15 平台｜控制器实例与寄存器改写**：源侧 MCUCR；目标侧 WDT_CONTR（看门狗）；低功耗用 IDL/PD + 关 ADC/外设，注意内部 IRC 与掉电唤醒设定（按手册）。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 ATmega328P 平台迁到 STC15 平台｜API/驱动调用对照**：源侧 wdt_enable()；目标侧 看门狗喂狗；STC15 电池供电：典型 2.5–5.5V（按型号），单节锂电 3.7V 可直接供 STC15W4K（按 DS 电压范围），5V 型号需 Boost 或 LDO。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ATmega328P 平台迁到 STC15 平台｜时钟/分频/采样时间/死区**：源侧 SMCR 的参数按源时钟计算；目标侧按 P1/P3（外置 ADC/状态获取） 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 ATmega328P 平台迁到 STC15 平台｜中断/DMA/触发与错误处理**：源侧错误语义 睡眠电流偏高（ADC/看门狗/引脚未关）；目标侧 低功耗电流偏高（外设未关/引脚悬空）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 ATmega328P 平台迁到 STC15 平台｜工具链/构建/烧录迁移**：源侧 avr-size --format=avr --mcu=atmega328p firmware.elf；目标侧 stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ATmega328P 平台迁到 STC15 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ATmega328P 平台迁到 STC15 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ATmega328P 平台迁到 STC15 平台｜回归与量产复核**：电池 B+/B-、保护板 P+/P- 与充电板接线点、ADC_CONTR（支持型号） 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ATmega328P 平台迁到 STC15 平台｜来源与口径**：核验日期 2026-12-16；源基于 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）；目标基于 STC15 定时器/PCA/PWM/ADC/串口章节；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | ATmega328P：RESET（复位与下载） | STC15：VREF/AVCC（ADC 参考/模拟电源，按型号） | 按「电源路径与 USB 电池切换（迁移与回归）」逐项改写并回归；R04-001 |
| 控制器实例/寄存器配置 | ATmega328P：MCUCR | STC15：WDT_CONTR（看门狗） | 按「电源路径与 USB 电池切换（迁移与回归）」逐项改写并回归；R04-001 |
| API/驱动调用 | ATmega328P：wdt_enable() | STC15：看门狗喂狗 | 按「电源路径与 USB 电池切换（迁移与回归）」逐项改写并回归；R04-001 |
| 中断/DMA/错误处理 | ATmega328P：睡眠电流偏高（ADC/看门狗/引脚未关） | STC15：低功耗电流偏高（外设未关/引脚悬空） | 按「电源路径与 USB 电池切换（迁移与回归）」逐项改写并回归；R04-001 |
| 工具链/测试/验证 | ATmega328P：avr-size --format=avr --mcu=atmega328p firmware.elf | STC15：stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex | 按「电源路径与 USB 电池切换（迁移与回归）」逐项改写并回归；R04-001 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 / Keil C51 · STC15 · R04-001
 * 主题: 电源路径与 USB 电池切换（迁移与回归） | 适用: ATmega328P → STC15 | 电池分压采样 */
#include "stc15.h"
void r04_batt_read(void) {
    P_SW2 |= 0x80;
    ADC_CONTR = 0x80; ADC_CONTR |= 0x40;
    while (!(ADC_CONTR & 0x20)) {}
    ADC_CONTR &= ~0x20;
    /* 读取 ADC_RES/ADC_RESL 换算；ADC_CONTR（支持型号） 等按手册复核 */
}
```

## 使用与核验建议

阅读本篇后可直接按 ATmega328P → STC15 的「电源路径与 USB 电池切换（迁移与回归）」查验清单比对 IE/IE2（中断） 与 P1/P3（外置 ADC/状态读出），防止把其他系列或旧版本的设定套用到本篇对象。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-stc15-porting-battery）。

## 易错点与边界条件

- 低功耗电流偏高（外设未关/引脚悬空）（本篇 R04-001-stc15-porting-battery 观察项）。
- 5V 系统与 3.3V 模块电平不匹配（本篇 R04-001-stc15-porting-battery 观察项）。
- 电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置）（本篇 R04-001-stc15-porting-battery 观察项）。
- 设定边界：IE/IE2（中断） 与 P1/P3（外置 ADC/状态读出） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 对照复位值与保留位。（本篇 R04-001-stc15-porting-battery）
- 版本边界：R04-001-stc15-porting-battery 以 STC-ISP v6.9x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATmega328P 平台迁到 STC15 平台（5 步）

- 步骤 1（引脚与电气）：比对 ATmega328P 与 STC15 的 电池/充电管理 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 IE/IE2（中断） 的目标引脚（R04-001-stc15-porting-battery）。
- 步骤 2（控制器与寄存器）：把源侧 MCUCR 改写为目标侧 WDT_CONTR（看门狗），重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-001-stc15-porting-battery）。
- 步骤 3（API/中断/DMA/错误）：把源侧 wdt_enable() 改写为目标侧 看门狗喂狗，按目标平台重写中断/DMA/触发与 低功耗电流偏高（外设未关/引脚悬空） 的错误恢复（R04-001-stc15-porting-battery）。
- 步骤 4（工具链与实测）：按 stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-001-stc15-porting-battery）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 版本、实测数据与遗留差异（R04-001-stc15-porting-battery）。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ATmega328P → STC15）：围绕「电源路径与 USB 电池切换（迁移与回归）」在 IE/IE2（中断） 上搭建最小复验，记录 `stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex` 的输出，并比对 `P1/P3（外置 ADC/状态获取）` 的读回值。
- 任务 B：以 P1/P3（外置 ADC/状态获取） 作交叉查验，对照 `ADC_CONTR（支持型号）` 与 `RST/RESET（复位）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「低功耗电流偏高（外设未关/引脚悬空）」边界场景，按本篇定位步骤排查并用 `makebin -p firmware.ihx firmware.bin` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ATmega328P → STC15｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-stc15-porting-battery｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STC15 | ATmega328P → STC15
# 主题: 电源路径与 USB 电池切换（迁移与回归） | 域: 电池/充电管理 | 焦点: IE/IE2（中断）
sdcc --version
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RST/RESET（复位）；电池 B+/B-、保护板 P+/P- 与充电板接线点 | IE/IE2（中断） / P1/P3（外置 ADC/状态读取） 复用与电平/量程核对 | R04-001-P491 |
| 寄存器与标志 | ADC_RES/ADC_RESL（支持型号） / IE/IE2（中断） | 示例配置值 0x43；按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 读回 | R04-001-R142 |
| 时序/功率参数（示例） | PWM 示例 1250 Hz；占空比 77%；采样周期 6 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T116 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3021 mV；5V 系统与 3.3V 模块电平不匹配 | 断电检查接线与极性后重试并记录波形 | R04-001-E919 |
| 复核命令与证据 | `makebin -p firmware.ihx firmware.bin` | ATmega328P → STC15；保留日志/波形/寄存器读回 | R04-001-C295 |

- 本表复核顺序：RST/RESET（复位） → ADC_RES/ADC_RESL（支持型号） → 5V 系统与 3.3V 模块电平不匹配 → `makebin -p firmware.ihx firmware.bin`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-stc15-battery-7688；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-stc15-porting-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 IE/IE2（中断）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADC_RES/ADC_RESL（支持型号） | 低电检测/比较器查询 | 5V 系统与 3.3V 模块电平不匹配 | R04-001-stc15-porting-battery-S1-9195 |
| 快照 2（电池/充电管理） | ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器） | PCON（IDL/PD） | 看门狗喂狗 | 电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） | R04-001-stc15-porting-battery-S2-9375 |
| 快照 3（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与稳压提供） | IE/IE2（中断） | 充电状态 GPIO 读取 | 充电板发热/不充电（5V 输入不足/过放/保护板触发） | R04-001-stc15-porting-battery-S3-8097 |
| 快照 4（电池/充电管理） | GND（数字/模拟地单点汇接） | WDT_CONTR（看门狗） | ADC 采样与换算 | MCU 复位（电池内阻大或稳压跌落） | R04-001-stc15-porting-battery-S4-7418 |
| 快照 5（电池/充电管理） | RST/RESET（复位） | P1/P3（外置 ADC/状态读取） | 软件/硬件滤波 | 过放损坏（无保护板或欠压阈值未实现） | R04-001-stc15-porting-battery-S5-2751 |
| 快照 6（电池/充电管理） | VREF/AVCC（ADC 参考/模拟电源，按型号） | ADC_CONTR（支持型号） | idle/掉电模式与唤醒 | 低功耗电流偏高（外设未关/引脚悬空） | R04-001-stc15-porting-battery-S6-5350 |
| 快照 7（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADC_RES/ADC_RESL（支持型号） | 低电检测/比较器查询 | 5V 系统与 3.3V 模块电平不匹配 | R04-001-stc15-porting-battery-S7-3873 |
| 快照 8（电池/充电管理） | ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器） | PCON（IDL/PD） | 看门狗喂狗 | 电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） | R04-001-stc15-porting-battery-S8-9721 |
| 快照 9（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与稳压提供） | IE/IE2（中断） | 充电状态 GPIO 读取 | 充电板发热/不充电（5V 输入不足/过放/保护板触发） | R04-001-stc15-porting-battery-S9-5148 |
| 快照 10（电池/充电管理） | GND（数字/模拟地单点汇接） | WDT_CONTR（看门狗） | ADC 采样与换算 | MCU 复位（电池内阻大或稳压跌落） | R04-001-stc15-porting-battery-S10-1203 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4060mV 136mA NTC 23C 0x29 0xEA` | 电池电压/电流/NTC 记录模板 | R04-001-V734 |
| V2 | `BAT 3536mV 1403mA NTC 36C 0x85 0x71` | 电池电压/电流/NTC 记录模板 | R04-001-V111 |
| V3 | `BAT 3703mV 1796mA NTC 48C 0x20 0x2A` | 电池电压/电流/NTC 记录模板 | R04-001-V388 |
| V4 | `BAT 3996mV 1928mA NTC 20C 0x75 0x3E` | 电池电压/电流/NTC 记录模板 | R04-001-V358 |
| V5 | `BAT 3828mV 460mA NTC 33C 0xB6 0x31` | 电池电压/电流/NTC 记录模板 | R04-001-V553 |
| V6 | `BAT 3960mV 493mA NTC 25C 0x8C 0x8C` | 电池电压/电流/NTC 记录模板 | R04-001-V255 |
| V7 | `BAT 3493mV 945mA NTC 28C 0xFD 0x7B` | 电池电压/电流/NTC 记录模板 | R04-001-V748 |
| V8 | `BAT 3845mV 528mA NTC 46C 0xDD 0x8C` | 电池电压/电流/NTC 记录模板 | R04-001-V974 |
| V9 | `BAT 3628mV 366mA NTC 35C 0x51 0xBC` | 电池电压/电流/NTC 记录模板 | R04-001-V968 |
| V10 | `BAT 3666mV 1315mA NTC 26C 0x53 0x0C` | 电池电压/电流/NTC 记录模板 | R04-001-V998 |

## 来源与口径

- STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）
- STC-ISP v6.9x 下载说明与时钟/选项设定
- STC15 定时器/PCA/PWM/ADC/串口章节
- stcgal 1.6 Documentation（STC15 协议支持）

- 口径说明（R04-001-stc15-porting-battery）：适用 ATmega328P → STC15，主题「电源路径与 USB 电池切换（迁移与回归）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stc15-porting-002.md)
- [上一轮同类速查表 R03](./r03-stc15-porting-001.md)
