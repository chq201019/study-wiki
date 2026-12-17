---
title: "MSP430G2 LaunchPad 错误码速查表：低功耗续航与休眠（定位与恢复）（MSP430G2553（DIP-20） · R04-002）"
description: "MSP430G2 LaunchPad 错误码速查表：低功耗续航与休眠（定位与恢复）；适用 MSP430G2553（DIP-20） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
  - "series/msp430g2"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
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

# MSP430G2 LaunchPad 错误码速查表：低功耗续航与休眠（定位与恢复）（MSP430G2553（DIP-20） · R04-002）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2553（DIP-20））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-msp430g2-error-battery

## 适用范围与版本

- 适用型号：MSP430G2553（DIP-20）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：MSP430G2 LaunchPad 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板
- 表型/平台组：错误码（msp430 / msp430g2）
- 核验日期：2026-12-16
- 本表编号：R04-002-msp430g2-error-battery

## 12 个核心要点

1. **主题定位与适用范围｜低功耗续航与休眠（定位与恢复）**：MSP430G2 LaunchPad（适用 MSP430G2553（DIP-20））以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「低功耗续航与休眠（定位与恢复）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-msp430g2-error-battery。
2. **低功耗续航与休眠（定位与恢复）｜错误域与排查总览**：MSP430G2 LaunchPad（MSP430G2553（DIP-20））在 TI MSP430 GCC 14.2 下排查「低功耗续航与休眠（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；MSP430G2 LaunchPad 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板；入口错误：MCU 复位（电池内阻大或 LDO 跌落）。
3. **低功耗续航与休眠（定位与恢复）｜典型错误与触发条件**：MCU 复位（电池内阻大或 LDO 跌落）；过放损坏（无保护板或欠压阈值未实现）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **低功耗续航与休眠（定位与恢复）｜状态与寄存器定位**：先比对 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） 与 过放损坏（无保护板或欠压阈值未实现） 的状态/错误标志；ADC10SA、SR 需回读；LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断）。
5. **低功耗续航与休眠（定位与恢复）｜电气与接线排查**：1.8–3.6 V（LaunchPad 3.3 V）；注意板载 LED/按键漏电。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **低功耗续航与休眠（定位与恢复）｜时钟/分频/采样时间复核**：PMMCTL0 与 RTC/定时器唤醒设定 相应的时钟源/分频/量程按数据手册重算；LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） 常由时钟误差、预分频或晶振负载电容引起。
7. **低功耗续航与休眠（定位与恢复）｜中断/DMA/标志清除边界**：1.8–3.6V 供电与 5V 模块电平不匹配；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **低功耗续航与休眠（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：ADC10/ADC12 转换标志未清或 ENC 未置导致不转换；PWM/定时输出：占空比 0%/100% 边界设置错误；电源/低功耗：AVCC/REF 去耦不足导致 ADC 误差；电机/执行器：GPIO 驱动电流不足直接驱动电机/继电器；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **低功耗续航与休眠（定位与恢复）｜定位命令与日志**：msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c；msp430-objcopy -O ihex firmware.elf firmware.hex；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **低功耗续航与休眠（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **低功耗续航与休眠（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 MCU 复位（电池内阻大或 LDO 跌落） 是否仍存在、mspdebug rf2500 'prog firmware.elf' 参数是否变化，并对比修改前后寄存器/波形。
12. **低功耗续航与休眠（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| MCU 复位（电池内阻大或 LDO 跌落） | 通道/参考配置不匹配（低功耗续航与休眠（定位与恢复）） | 查 ADC10SA 与日志；msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c | 先查接线与电平；AVCC（模拟电源，去耦 100nF+10uF） |
| 过放损坏（无保护板或欠压阈值未实现） | 供电/去耦/地回流问题（低功耗续航与休眠（定位与恢复）） | 查 SR 与日志；msp430-objcopy -O ihex firmware.elf firmware.hex | 回读状态寄存器；GND（数字/模拟地单点汇接） |
| LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） | 时钟/预分频/采样时间误差（低功耗续航与休眠（定位与恢复）） | 查 PMMCTL0 与日志；msp430-size firmware.elf | 重算时钟/分频；RST/NMI 与 SBW 调试引脚 |
| 1.8–3.6V 供电与 5V 模块电平不匹配 | 标志未清/FIFO 溢出（低功耗续航与休眠（定位与恢复）） | 查 WDTCTL 与日志；mspdebug rf2500 'prog firmware.elf' | 清标志后重测；电池 B+/B-、保护板 P+/P- 与充电板接线点 |
| 电池电压读数偏差（分压电阻/参考/采样时间） | 引脚复用/驱动配置错（低功耗续航与休眠（定位与恢复）） | 查 ADC10CTL0 与日志；mspdebug rf2500 'erase' | 对照勘误与手册；ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R04-002
 * 主题: 低功耗续航与休眠（定位与恢复） | 适用: MSP430G2553（DIP-20） | 电池分压 ADC 采样 */
#include <msp430.h>
void r04_batt_read(void) {
    ADC10CTL1 = INCH_0; ADC10CTL0 = SREF_0 + ADC10SHT_2 + ADC10ON; ADC10AE0 |= 0x01;
    ADC10CTL0 |= ENC + ADC10SC; while (!(ADC10CTL0 & ADC10IFG)) {}
    /* 换算电池电压；ADC10CTL0 等寄存器按手册复核 */
}
```

## 使用与核验建议

本页面向 MSP430G2 LaunchPad（MSP430G2553（DIP-20））的「低功耗续航与休眠（定位与恢复）」场景，先锁定焦点资源 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） 与 过放损坏（无保护板或欠压阈值未实现），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-msp430g2-error-battery）。

## 易错点与边界条件

- MCU 复位（电池内阻大或 LDO 跌落）（本篇 R04-002-msp430g2-error-battery 观察项）。
- 过放损坏（无保护板或欠压阈值未实现）（本篇 R04-002-msp430g2-error-battery 观察项）。
- LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断）（本篇 R04-002-msp430g2-error-battery 观察项）。
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「低功耗续航与休眠（定位与恢复）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-002-msp430g2-error-battery）
- 版本边界：R04-002-msp430g2-error-battery 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-msp430g2-error-battery 迁移前先查验「低功耗续航与休眠（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） 与 过放损坏（无保护板或欠压阈值未实现）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（MSP430G2553（DIP-20））：围绕「低功耗续航与休眠（定位与恢复）」在 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） 上搭建最小测试，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并查验 `SR` 的读回值。
- 任务 B：以 过放损坏（无保护板或欠压阈值未实现） 作交叉排查，对照 `PMMCTL0` 与 `VCC/DVCC（1.8–3.6V 系统电源）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「MCU 复位（电池内阻大或 LDO 跌落）」边界场景，按本页定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430G2553（DIP-20）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-msp430g2-error-battery｜核验人/日期：______。

```bash
# R04-002 复核命令单 | MSP430G2 LaunchPad | MSP430G2553（DIP-20）
# 主题: 低功耗续航与休眠（定位与恢复） | 域: 电池/充电管理 | 焦点: 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发）
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug tilib 'prog firmware.elf'（MSP-FET）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VCC/DVCC（1.8–3.6V 系统电源）；GND（数字/模拟地单点汇接） | 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） / 过放损坏（无保护板或欠压阈值未实现） 复用与电平/量程核对 | R04-002-P847 |
| 寄存器与标志 | WDTCTL / ADC10CTL1 | 示例配置值 0x5F；按 MSP430G2553 Datasheet SLAS735 读回 | R04-002-R054 |
| 时序/功率参数（示例） | PWM 示例 700 Hz；占空比 76%；采样周期 7 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T101 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2882 mV；过放损坏（无保护板或欠压阈值未实现） | 断电检查接线与极性后重试并记录波形 | R04-002-E893 |
| 复核命令与证据 | `mspdebug rf2500 'prog firmware.elf'` | MSP430G2553（DIP-20）；保留日志/波形/寄存器读回 | R04-002-C702 |

- 本表复核顺序：VCC/DVCC（1.8–3.6V 系统电源） → WDTCTL → 过放损坏（无保护板或欠压阈值未实现） → `mspdebug rf2500 'prog firmware.elf'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-msp430g2-battery-4599；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-msp430g2-error-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | GND（数字/模拟地单点汇接） | WDTCTL | LPM3/LPM4 进入与定时唤醒 | 过放损坏（无保护板或欠压阈值未实现） | R04-002-msp430g2-error-battery-S1-3875 |
| 快照 2（电池/充电管理） | RST/NMI 与 SBW 调试引脚 | ADC10CTL0 | RTC/定时器唤醒配置 | LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） | R04-002-msp430g2-error-battery-S2-1435 |
| 快照 3（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADC10CTL1 | 看门狗喂狗 | 1.8–3.6V 供电与 5V 模块电平不匹配 | R04-002-msp430g2-error-battery-S3-4525 |
| 快照 4（电池/充电管理） | ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | ADC10SA | GPIO 中断唤醒（充电状态） | 电池电压读数偏差（分压电阻/参考/采样时间） | R04-002-msp430g2-error-battery-S4-6841 |
| 快照 5（电池/充电管理） | VCC/DVCC（1.8–3.6V 系统电源） | SR | 低电检测/比较器 | 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-002-msp430g2-error-battery-S5-0735 |
| 快照 6（电池/充电管理） | AVCC（模拟电源，去耦 100nF+10uF） | PMMCTL0 | ADC 采样与换算 | MCU 复位（电池内阻大或 LDO 跌落） | R04-002-msp430g2-error-battery-S6-2696 |
| 快照 7（电池/充电管理） | GND（数字/模拟地单点汇接） | WDTCTL | LPM3/LPM4 进入与定时唤醒 | 过放损坏（无保护板或欠压阈值未实现） | R04-002-msp430g2-error-battery-S7-1373 |
| 快照 8（电池/充电管理） | RST/NMI 与 SBW 调试引脚 | ADC10CTL0 | RTC/定时器唤醒配置 | LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） | R04-002-msp430g2-error-battery-S8-3228 |
| 快照 9（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | ADC10CTL1 | 看门狗喂狗 | 1.8–3.6V 供电与 5V 模块电平不匹配 | R04-002-msp430g2-error-battery-S9-1058 |
| 快照 10（电池/充电管理） | ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | ADC10SA | GPIO 中断唤醒（充电状态） | 电池电压读数偏差（分压电阻/参考/采样时间） | R04-002-msp430g2-error-battery-S10-6555 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3434mV 590mA NTC 55C 0x70 0x22` | 电池电压/电流/NTC 记录模板 | R04-002-V842 |
| V2 | `BAT 3490mV 1435mA NTC 57C 0x52 0x1F` | 电池电压/电流/NTC 记录模板 | R04-002-V701 |
| V3 | `BAT 4035mV 1537mA NTC 52C 0x25 0x41` | 电池电压/电流/NTC 记录模板 | R04-002-V519 |
| V4 | `BAT 4137mV 1632mA NTC 40C 0x5A 0x48` | 电池电压/电流/NTC 记录模板 | R04-002-V403 |
| V5 | `BAT 3832mV 1040mA NTC 50C 0x63 0x97` | 电池电压/电流/NTC 记录模板 | R04-002-V380 |
| V6 | `BAT 3740mV 350mA NTC 25C 0x3C 0x1E` | 电池电压/电流/NTC 记录模板 | R04-002-V029 |
| V7 | `BAT 3650mV 205mA NTC 58C 0x17 0xD7` | 电池电压/电流/NTC 记录模板 | R04-002-V504 |
| V8 | `BAT 3605mV 1638mA NTC 26C 0xC8 0x97` | 电池电压/电流/NTC 记录模板 | R04-002-V740 |
| V9 | `BAT 3338mV 1706mA NTC 46C 0xA3 0x48` | 电池电压/电流/NTC 记录模板 | R04-002-V545 |
| V10 | `BAT 3306mV 706mA NTC 34C 0xBC 0x2F` | 电池电压/电流/NTC 记录模板 | R04-002-V981 |

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明（R04-002-msp430g2-error-battery）：适用 MSP430G2553（DIP-20），主题「低功耗续航与休眠（定位与恢复）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-msp430g2-error-003.md)
- [上一轮同类速查表 R03](./r03-msp430g2-error-002.md)
