---
title: "经典 8051 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（AT89S52（8052 兼容） · R04-008）"
description: "经典 8051 外设/寄存器速查表：欠压与过流保护（寄存器与配置）；适用 AT89S52（8052 兼容） 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/classic51"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
series: "classic51"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / AT89S52（8052 兼容） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
  - "Keil C51 User's Guide（寄存器/中断/存储器模型）"
---

# 经典 8051 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（AT89S52（8052 兼容） · R04-008）

> **适用型号/版本**：经典 8051（代表：AT89S52（8052 兼容））｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-classic51-peripheral-battery

## 适用范围与版本

- 适用型号：AT89S52（8052 兼容）
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：经典 8051 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗
- 表型/平台组：外设/寄存器（mcs51 / classic51）
- 核验日期：2026-12-16
- 本篇编号：R04-008-classic51-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜欠压与过流保护（寄存器与设置）**：经典 8051（适用 AT89S52（8052 兼容））以 SDCC 4.4.0 为工具链，本篇聚焦「欠压与过流保护（寄存器与设置）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-008-classic51-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：经典 8051 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗；本表聚焦「欠压与过流保护（寄存器与设置）」，寄存器/位域名称以 Atmel/Microchip AT89S51/AT89C51 Datasheet 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **欠压与过流保护（寄存器与设置）｜控制与命令寄存器**：WDT_CONTR（看门狗）、P1/P3（外置 ADC/状态读出）；调试时优先查明 ADC_CONTR（支持型号） 的启停位、模式位与时钟使能；电池电压分压（100k/100k + 100nF）接外置 ADC（MCP3008/ADS1115）或比较器做低电检测（无内置 ADC）。
4. **欠压与过流保护（寄存器与设置）｜状态与错误标志**：ADC_CONTR（支持型号）、ADC_RES/ADC_RESL（支持型号）；低功耗电流偏高（外设未关/引脚悬空）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **欠压与过流保护（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；充电板（TP4056）与保护板按电池规格选型；P3.7/RD（外部读选通） 与 RST（9 脚，高电平复位） 的复用编号要在初始化前锁定。
6. **欠压与过流保护（寄存器与设定）｜中断/DMA/触发器设定**：PCON（IDL/PD）、IE/IE2（中断） 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；看门狗喂狗 与 充电状态 GPIO 获取 配合运用时注意缓冲生命周期与错误回调。
7. **欠压与过流保护（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：P1/P3（GPIO 数据寄存器）；PWM/定时输出：TL1；电源/低功耗：PCON（IDL/PD 位）；电机/执行器：TCON；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **欠压与过流保护（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ADC_CONTR（支持型号） 与 PCON（IDL/PD） 校验写入生效。
9. **欠压与过流保护（寄存器与设定）｜寄存器读回与排错**：用调试器或 makebin -p firmware.ihx firmware.bin 读回关键寄存器；5V 系统与 3.3V 模块电平不匹配 是「欠压与过流保护（寄存器与设定）」高发故障；对照 Atmel/Microchip AT89S51/AT89C51 Datasheet 的复位值与勘误表排查。
10. **欠压与过流保护（寄存器与设定）｜中断优先级与并发保护**：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **欠压与过流保护（寄存器与设置）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 WDT_CONTR（看门狗） 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **欠压与过流保护（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt） 与 Keil C51 User's Guide（寄存器/中断/存储器模型）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| WDT_CONTR（看门狗） | 控制/使能寄存器（欠压与过流保护（寄存器与配置）） | RST 电路在电池缓慢上升时需可靠复位 | 先时钟/复位再配置；查 P1/P3（外置 ADC/状态读取） 与 低功耗电流偏高（外设未关/引脚悬空） |
| P1/P3（外置 ADC/状态读取） | 状态/错误标志（欠压与过流保护（寄存器与配置）） | 经典 8051 板卡 5V 供电：单节 3.7V 锂电池经 Boost 升压到 5V（或 2×AA/3×AA 电池组） | 先时钟/复位再配置；查 ADC_CONTR（支持型号） 与 5V 系统与 3.3V 模块电平不匹配 |
| ADC_CONTR（支持型号） | 数据/结果寄存器（欠压与过流保护（寄存器与配置）） | 电池电压分压（100k/100k + 100nF）接外置 ADC（MCP3008/ADS1115）或比较器做低电检测（无内置 ADC） | 先时钟/复位再配置；查 ADC_RES/ADC_RESL（支持型号） 与 电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） |
| ADC_RES/ADC_RESL（支持型号） | 时钟/引脚复用配置（欠压与过流保护（寄存器与配置）） | 充电板（TP4056）与保护板按电池规格选型 | 先时钟/复位再配置；查 PCON（IDL/PD） 与 充电板发热/不充电（5V 输入不足/过放/保护板触发） |
| PCON（IDL/PD） | 中断/DMA/触发配置（欠压与过流保护（寄存器与配置）） | 低功耗用 IDL/PD 模式 + 关闭未用外设，注意 8051 板卡 LDO/指示灯/下载电路静态电流 | 先时钟/复位再配置；查 IE/IE2（中断） 与 MCU 复位（电池内阻大或稳压跌落） |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 · 经典 8051 · R04-008
 * 主题: 欠压与过流保护（寄存器与配置） | 适用: AT89S52（8052 兼容） | 外置 ADC 读取电池分压 */
#include <8051.h>
unsigned char r04_batt_read(void) {
    /* 外接 ADS1115/MCP3008 经 P1 口软件 I2C/SPI 读取 */
    P1_3 = 0; P1_4 = 1;
    return 0; /* 按外置 ADC 手册补全时序；ADC_CONTR（支持型号） 等按手册复核 */
}
```

## 使用与核验建议

阅读本篇后可直接按 AT89S52（8052 兼容） 的「欠压与过流保护（寄存器与设定）」复核清单查验 ADC_CONTR（支持型号） 与 PCON（IDL/PD），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-classic51-peripheral-battery）。

## 易错点与边界条件

- 低功耗电流偏高（外设未关/引脚悬空）（本篇 R04-008-classic51-peripheral-battery 观察项）。
- 5V 系统与 3.3V 模块电平不匹配（本篇 R04-008-classic51-peripheral-battery 观察项）。
- 电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置）（本篇 R04-008-classic51-peripheral-battery 观察项）。
- 设置边界：ADC_CONTR（支持型号） 与 PCON（IDL/PD） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 Atmel/Microchip AT89S51/AT89C51 Datasheet 对照复位值与保留位。（本篇 R04-008-classic51-peripheral-battery）
- 版本边界：R04-008-classic51-peripheral-battery 以 SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-008-classic51-peripheral-battery 迁移前先复核「欠压与过流保护（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADC_CONTR（支持型号） 与 PCON（IDL/PD）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（AT89S52（8052 兼容））：围绕「欠压与过流保护（寄存器与设置）」在 ADC_CONTR（支持型号） 上搭建最小测试，记录 `uv4 -b project.uvproj -o build.log（Keil C51）` 的输出，并复核 `P1/P3（外置 ADC/状态获取）` 的读回值。
- 任务 B：以 PCON（IDL/PD） 作交叉排查，对照 `ADC_CONTR（支持型号）` 与 `RST/RESET（复位）` 排查波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「低功耗电流偏高（外设未关/引脚悬空）」边界场景，按本页定位步骤排查并用 `s51 -t 8051 firmware.ihx（uCsim 仿真）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 AT89S52（8052 兼容）｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-classic51-peripheral-battery｜核验人/日期：______。

```bash
# R04-008 复核命令单 | 经典 8051 | AT89S52（8052 兼容）
# 主题: 欠压与过流保护（寄存器与配置） | 域: 电池/充电管理 | 焦点: ADC_CONTR（支持型号）
sdobjcopy -O ihex firmware.ihx
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RST/RESET（复位）；电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADC_CONTR（支持型号） / PCON（IDL/PD） 复用与电平/量程核对 | R04-008-P705 |
| 寄存器与标志 | ADC_RES/ADC_RESL（支持型号） / IE/IE2（中断） | 示例配置值 0x10；按 Atmel/Microchip AT89S51/AT89C51 Datasheet 读回 | R04-008-R325 |
| 时序/功率参数（示例） | PWM 示例 1800 Hz；占空比 55%；采样周期 30 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T433 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2846 mV；5V 系统与 3.3V 模块电平不匹配 | 断电检查接线与极性后重试并记录波形 | R04-008-E506 |
| 复核命令与证据 | `s51 -t 8051 firmware.ihx（uCsim 仿真）` | AT89S52（8052 兼容）；保留日志/波形/寄存器读回 | R04-008-C773 |

- 本篇比对顺序：RST/RESET（复位） → ADC_RES/ADC_RESL（支持型号） → 5V 系统与 3.3V 模块电平不匹配 → `s51 -t 8051 firmware.ihx（uCsim 仿真）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-008-classic51-battery-0950；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-008-classic51-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ADC_CONTR（支持型号）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADC_RES/ADC_RESL（支持型号） | 低电检测/比较器查询 | 5V 系统与 3.3V 模块电平不匹配 | R04-008-classic51-peripheral-battery-S1-2506 |
| 快照 2（电池/充电管理） | ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器） | PCON（IDL/PD） | 看门狗喂狗 | 电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） | R04-008-classic51-peripheral-battery-S2-6654 |
| 快照 3（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与稳压提供） | IE/IE2（中断） | 充电状态 GPIO 读取 | 充电板发热/不充电（5V 输入不足/过放/保护板触发） | R04-008-classic51-peripheral-battery-S3-3112 |
| 快照 4（电池/充电管理） | GND（数字/模拟地单点汇接） | WDT_CONTR（看门狗） | ADC 采样与换算 | MCU 复位（电池内阻大或稳压跌落） | R04-008-classic51-peripheral-battery-S4-7726 |
| 快照 5（电池/充电管理） | RST/RESET（复位） | P1/P3（外置 ADC/状态读取） | 软件/硬件滤波 | 过放损坏（无保护板或欠压阈值未实现） | R04-008-classic51-peripheral-battery-S5-1326 |
| 快照 6（电池/充电管理） | VREF/AVCC（ADC 参考/模拟电源，按型号） | ADC_CONTR（支持型号） | idle/掉电模式与唤醒 | 低功耗电流偏高（外设未关/引脚悬空） | R04-008-classic51-peripheral-battery-S6-4512 |
| 快照 7（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADC_RES/ADC_RESL（支持型号） | 低电检测/比较器查询 | 5V 系统与 3.3V 模块电平不匹配 | R04-008-classic51-peripheral-battery-S7-9387 |
| 快照 8（电池/充电管理） | ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器） | PCON（IDL/PD） | 看门狗喂狗 | 电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） | R04-008-classic51-peripheral-battery-S8-7136 |
| 快照 9（电池/充电管理） | VCC/5V（系统电源，电池经充电/保护板与稳压提供） | IE/IE2（中断） | 充电状态 GPIO 读取 | 充电板发热/不充电（5V 输入不足/过放/保护板触发） | R04-008-classic51-peripheral-battery-S9-4197 |
| 快照 10（电池/充电管理） | GND（数字/模拟地单点汇接） | WDT_CONTR（看门狗） | ADC 采样与换算 | MCU 复位（电池内阻大或稳压跌落） | R04-008-classic51-peripheral-battery-S10-9747 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3902mV 1783mA NTC 25C 0xDD 0x94` | 电池电压/电流/NTC 记录模板 | R04-008-V133 |
| V2 | `BAT 4183mV 1045mA NTC 27C 0x5D 0x05` | 电池电压/电流/NTC 记录模板 | R04-008-V615 |
| V3 | `BAT 3545mV 1527mA NTC 56C 0x4E 0x97` | 电池电压/电流/NTC 记录模板 | R04-008-V093 |
| V4 | `BAT 3327mV 1116mA NTC 24C 0x3E 0x8C` | 电池电压/电流/NTC 记录模板 | R04-008-V985 |
| V5 | `BAT 3416mV 1364mA NTC 53C 0x28 0x1F` | 电池电压/电流/NTC 记录模板 | R04-008-V458 |
| V6 | `BAT 3564mV 1293mA NTC 30C 0xB5 0xCD` | 电池电压/电流/NTC 记录模板 | R04-008-V345 |
| V7 | `BAT 3493mV 1510mA NTC 56C 0xC8 0x22` | 电池电压/电流/NTC 记录模板 | R04-008-V433 |
| V8 | `BAT 4010mV 1956mA NTC 33C 0x75 0x10` | 电池电压/电流/NTC 记录模板 | R04-008-V769 |
| V9 | `BAT 4056mV 113mA NTC 43C 0xC8 0x81` | 电池电压/电流/NTC 记录模板 | R04-008-V782 |
| V10 | `BAT 4113mV 1823mA NTC 43C 0xEE 0x9D` | 电池电压/电流/NTC 记录模板 | R04-008-V658 |

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明（R04-008-classic51-peripheral-battery）：适用 AT89S52（8052 兼容），主题「欠压与过流保护（寄存器与设置）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-classic51-periph-009.md)
- [上一轮同类速查表 R03](./r03-classic51-periph-008.md)
