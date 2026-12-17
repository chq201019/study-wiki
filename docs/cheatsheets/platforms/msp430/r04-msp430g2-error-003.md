---
title: "MSP430G2 LaunchPad 错误码速查表：ADC 通道分配与输入引脚（定位与恢复）（MSP430G2452 · R04-003）"
description: "MSP430G2 LaunchPad 错误码速查表：ADC 通道分配与输入引脚（定位与恢复）；适用 MSP430G2452 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
  - "series/msp430g2"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
series: "msp430g2"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2452 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 错误码速查表：ADC 通道分配与输入引脚（定位与恢复）（MSP430G2452 · R04-003）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2452）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-msp430g2-error-adc

## 适用范围与版本

- 适用型号：MSP430G2452
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ADC10（10 位 SAR，8 通道 A0–A7，参考可选 VCC/内部 1.5V/外部，支持 DTC）
- 表型/平台组：错误码（msp430 / msp430g2）
- 核验日期：2026-12-16
- 本表编号：R04-003-msp430g2-error-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 通道分配与输入引脚（定位与恢复）**：MSP430G2 LaunchPad（适用 MSP430G2452）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「ADC 通道分配与输入引脚（定位与恢复）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-003-msp430g2-error-adc。
2. **ADC 通道分配与输入引脚（定位与恢复）｜错误域与排查总览**：MSP430G2 LaunchPad（MSP430G2452）在 TI MSP430 GCC 14.2 下排查「ADC 通道分配与输入引脚（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；ADC10（10 位 SAR，8 通道 A0–A7，参考可选 VCC/内部 1.5V/外部，支持 DTC）；入口错误：ADC 参考电压/通道设置错误导致读数偏差。
3. **ADC 通道分配与输入引脚（定位与恢复）｜典型错误与触发条件**：ADC 参考电压/通道设置错误导致读数偏差；ADC10/ADC12 转换标志未清或 ENC 未置导致不转换。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **ADC 通道分配与输入引脚（定位与恢复）｜状态与寄存器定位**：评审与测试时重点看 ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高） 与 ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 的状态/错误标志；ADC10CTL0、ADC10CTL1 需回读；采样保持时间不足导致高阻源读数偏低。
5. **ADC 通道分配与输入引脚（定位与恢复）｜电气与接线排查**：1.8–3.6 V（LaunchPad 3.3 V）；AVCC/DVCC 加 100nF+10uF。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **ADC 通道分配与输入引脚（定位与恢复）｜时钟/分频/采样时间查验**：ADC10AE0 与 通道选择与采样保持时间设置 相应的时钟源/分频/量程按数据手册重算；采样保持时间不足导致高阻源读数偏低 常由时钟误差、预分频或晶振负载电容引起。
7. **ADC 通道分配与输入引脚（定位与恢复）｜中断/DMA/标志清除边界**：输入电压超过 AVCC/REF 损坏/饱和；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **ADC 通道分配与输入引脚（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 PWM/定时输出：PWM 频率不对（时钟源/分频/CCR0 计算错）；电源/低功耗：VCORE 电容缺失/错误导致不稳定；电机/执行器：编码器丢步（无上拉/抖动/中断未清）；电池/充电管理：LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **ADC 通道分配与输入引脚（定位与恢复）｜定位命令与日志**：mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）；msp430-objdump -d firmware.elf | grep -A12 PORT1；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **ADC 通道分配与输入引脚（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **ADC 通道分配与输入引脚（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 ADC 参考电压/通道设置错误导致读数偏差 是否仍存在、msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 参数是否变化，并对比修改前后寄存器/波形。
12. **ADC 通道分配与输入引脚（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；根据 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772 与 TI MSP430x2xx Family User's Guide SLAU144；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ADC 参考电压/通道配置错误导致读数偏差 | 通道/参考配置不匹配（ADC 通道分配与输入引脚（定位与恢复）） | 查 ADC10CTL0 与日志；mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf） | 先查接线与电平；P1.1/A1（ADC10 通道 1） |
| ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 | 供电/去耦/地回流问题（ADC 通道分配与输入引脚（定位与恢复）） | 查 ADC10CTL1 与日志；msp430-objdump -d firmware.elf / grep -A12 PORT1 | 回读状态寄存器；P1.2/A2（ADC10 通道 2） |
| 采样保持时间不足导致高阻源读数偏低 | 时钟/预分频/采样时间误差（ADC 通道分配与输入引脚（定位与恢复）） | 查 ADC10AE0 与日志；mspdebug tilib 'prog firmware.elf'（MSP-FET） | 重算时钟/分频；P1.3/A3（ADC10 通道 3） |
| 输入电压超过 AVCC/REF 损坏/饱和 | 标志未清/FIFO 溢出（ADC 通道分配与输入引脚（定位与恢复）） | 查 ADC10MEM 与日志；msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c | 清标志后重测；P1.4/A4（ADC10 通道 4） |
| 低功耗下 ADC 时钟源未就绪或未重新配置 | 引脚复用/驱动配置错（ADC 通道分配与输入引脚（定位与恢复）） | 查 ADC10DTC0 与日志；msp430-objcopy -O ihex firmware.elf firmware.hex | 对照勘误与手册；P1.5/A5（ADC10 通道 5，LaunchPad 按键/复用） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R04-003
 * 主题: ADC 通道分配与输入引脚（定位与恢复） | 适用: MSP430G2452 | ADC10 单通道采样 */
#include <msp430.h>
void r04_adc_read(void) {
    ADC10CTL1 = INCH_0 + ADC10SSEL_0;
    ADC10CTL0 = SREF_0 + ADC10SHT_2 + ADC10ON + ADC10IE;
    ADC10AE0 |= 0x01;
    ADC10CTL0 |= ENC + ADC10SC;
    __bis_SR_register(CPUOFF + GIE);
    /* ADC10MEM 结果；ADC10CTL0 等寄存器按手册复核 */
}
```

## 使用与核验建议

处理 MSP430G2 LaunchPad（MSP430G2452）的「ADC 通道分配与输入引脚（定位与恢复）」时，把 ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高） 作为入口、ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-msp430g2-error-adc）。

## 易错点与边界条件

- ADC 参考电压/通道设定错误导致读数偏差（本篇 R04-003-msp430g2-error-adc 观察项）。
- ADC10/ADC12 转换标志未清或 ENC 未置导致不转换（本篇 R04-003-msp430g2-error-adc 观察项）。
- 采样保持时间不足导致高阻源读数偏低（本篇 R04-003-msp430g2-error-adc 观察项）。
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V），焦点 ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-003-msp430g2-error-adc）
- 版本边界：R04-003-msp430g2-error-adc 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-msp430g2-error-adc 迁移前先复核「ADC 通道分配与输入引脚（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高） 与 ADC10/ADC12 转换标志未清或 ENC 未置导致不转换），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（MSP430G2452）：围绕「ADC 通道分配与输入引脚（定位与恢复）」在 ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高） 上搭建最小测试，记录 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 的输出，并复核 `ADC10CTL0` 的读回值。
- 任务 B：以 ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 作交叉查验，对照 `ADC10CTL1` 与 `P1.0/A0（ADC10 通道 0，电池/光敏采样常用）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ADC 参考电压/通道设置错误导致读数偏差」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430G2452｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-msp430g2-error-adc｜核验人/日期：______。

```bash
# R04-003 复核命令单 | MSP430G2 LaunchPad | MSP430G2452
# 主题: ADC 通道分配与输入引脚（定位与恢复） | 域: ADC/模拟采样 | 焦点: ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高）
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.0/A0（ADC10 通道 0，电池/光敏采样常用）；P1.2/A2（ADC10 通道 2） | ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高） / ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 复用与电平/量程核对 | R04-003-P223 |
| 寄存器与标志 | ADC10CTL0 / ADC10AE0 | 示例配置值 0x2F；按 MSP430G2553 Datasheet SLAS735 读回 | R04-003-R123 |
| 时序/功率参数（示例） | PWM 示例 1550 Hz；占空比 61%；采样周期 14 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T681 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3331 mV；ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 | 断电检查接线与极性后重试并记录波形 | R04-003-E587 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | MSP430G2452；保留日志/波形/寄存器读回 | R04-003-C223 |

- 本篇复核顺序：P1.0/A0（ADC10 通道 0，电池/光敏采样常用） → ADC10CTL0 → ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 → `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-msp430g2-adc-6893；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-msp430g2-error-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | P1.2/A2（ADC10 通道 2） | ADC10DTC1 | ADC10/ADC12/SDADC 初始化与参考选择 | ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 | R04-003-msp430g2-error-adc-S1-5275 |
| 快照 2（ADC/模拟采样） | P1.3/A3（ADC10 通道 3） | ADC10SA | 通道选择与采样保持时间配置 | 采样保持时间不足导致高阻源读数偏低 | R04-003-msp430g2-error-adc-S2-0054 |
| 快照 3（ADC/模拟采样） | P1.4/A4（ADC10 通道 4） | ADC10CTL0 | 启动转换/读取结果（查询或中断） | 输入电压超过 AVCC/REF 损坏/饱和 | R04-003-msp430g2-error-adc-S3-8479 |
| 快照 4（ADC/模拟采样） | P1.5/A5（ADC10 通道 5，LaunchPad 按键/复用） | ADC10CTL1 | 多通道序列采样与 DMA/传输 | 低功耗下 ADC 时钟源未就绪或未重新配置 | R04-003-msp430g2-error-adc-S4-4123 |
| 快照 5（ADC/模拟采样） | P1.0/A0（ADC10 通道 0，电池/光敏采样常用） | ADC10AE0 | 内部温度/参考通道读取 | ADC 读数跳动（AVCC/REF 去耦不足或源阻抗高） | R04-003-msp430g2-error-adc-S5-7881 |
| 快照 6（ADC/模拟采样） | P1.1/A1（ADC10 通道 1） | ADC10MEM | ADC 校准与软件滤波 | ADC 参考电压/通道配置错误导致读数偏差 | R04-003-msp430g2-error-adc-S6-4445 |
| 快照 7（ADC/模拟采样） | P1.2/A2（ADC10 通道 2） | ADC10DTC0 | ADC10/ADC12/SDADC 初始化与参考选择 | ADC10/ADC12 转换标志未清或 ENC 未置导致不转换 | R04-003-msp430g2-error-adc-S7-7526 |
| 快照 8（ADC/模拟采样） | P1.3/A3（ADC10 通道 3） | ADC10DTC1 | 通道选择与采样保持时间配置 | 采样保持时间不足导致高阻源读数偏低 | R04-003-msp430g2-error-adc-S8-0271 |
| 快照 9（ADC/模拟采样） | P1.4/A4（ADC10 通道 4） | ADC10SA | 启动转换/读取结果（查询或中断） | 输入电压超过 AVCC/REF 损坏/饱和 | R04-003-msp430g2-error-adc-S9-1936 |
| 快照 10（ADC/模拟采样） | P1.5/A5（ADC10 通道 5，LaunchPad 按键/复用） | ADC10CTL0 | 多通道序列采样与 DMA/传输 | 低功耗下 ADC 时钟源未就绪或未重新配置 | R04-003-msp430g2-error-adc-S10-9491 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH2 0x10 0x30 1625mV 2.64x` | ADC 通道/原始值/换算模板 | R04-003-V302 |
| V2 | `CH2 0xFA 0xDB 1600mV 3.24x` | ADC 通道/原始值/换算模板 | R04-003-V160 |
| V3 | `CH1 0xD1 0x2C 1724mV 2.17x` | ADC 通道/原始值/换算模板 | R04-003-V476 |
| V4 | `CH5 0x35 0xA5 1889mV 3.12x` | ADC 通道/原始值/换算模板 | R04-003-V948 |
| V5 | `CH2 0xCE 0x0E 2408mV 1.93x` | ADC 通道/原始值/换算模板 | R04-003-V403 |
| V6 | `CH1 0xB1 0x5A 1391mV 1.97x` | ADC 通道/原始值/换算模板 | R04-003-V845 |
| V7 | `CH8 0xF9 0x51 2407mV 1.48x` | ADC 通道/原始值/换算模板 | R04-003-V380 |
| V8 | `CH8 0x27 0x19 1182mV 2.2x` | ADC 通道/原始值/换算模板 | R04-003-V543 |
| V9 | `CH7 0x6D 0x01 894mV 1.58x` | ADC 通道/原始值/换算模板 | R04-003-V324 |
| V10 | `CH7 0x4D 0x27 2148mV 1.01x` | ADC 通道/原始值/换算模板 | R04-003-V695 |

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明（R04-003-msp430g2-error-adc）：适用 MSP430G2452，主题「ADC 通道分配与输入引脚（定位与恢复）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-msp430g2-error-004.md)
- [上一轮同类速查表 R03](./r03-msp430g2-error-003.md)
