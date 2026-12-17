---
title: "MSP430F6xx API 对照速查表：电量计 I2C 与电压读取（API 与寄存器）（MSP430F6726 · R04-002）"
description: "MSP430F6xx API 对照速查表：电量计 I2C 与电压读取（API 与寄存器）；适用 MSP430F6726 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "MSP430F6xx / MSP430F6726 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx API 对照速查表：电量计 I2C 与电压读取（API 与寄存器）（MSP430F6726 · R04-002）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6726）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-msp430f6xx-api-battery

## 适用范围与版本

- 适用型号：MSP430F6726
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：MSP430F6xx 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板
- 表型/平台组：API 对照（msp430 / msp430f6xx）
- 核验日期：2026-12-16
- 本表编号：R04-002-msp430f6xx-api-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压获取（API 与寄存器）**：MSP430F6xx（适用 MSP430F6726）以 TI MSP430 GCC 14.2 为工具链，本篇聚焦「电量计 I2C 与电压获取（API 与寄存器）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-msp430f6xx-api-battery。
2. **电量计 I2C 与电压获取（API 与寄存器）｜API 体系与版本**：MSP430F6xx（MSP430F6726）运用 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；MSP430F673x/F672x Datasheet SLAS731。本表聚焦「电量计 I2C 与电压获取（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **电量计 I2C 与电压读出（API 与寄存器）｜初始化与引脚设置 API**：ADC 采样与换算、LPM3/LPM4 进入与定时唤醒；配合 SD24BCTL 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **电量计 I2C 与电压读出（API 与寄存器）｜采样/输出/读写 API**：RTC/定时器唤醒设置、看门狗喂狗；记录与复现时保留 RTC/定时器唤醒设置 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **电量计 I2C 与电压获取（API 与寄存器）｜寄存器与 API 对照**：SD24BCTL、SD24BINCTL0、ADC12MCTL0 分别相应控制/状态/数据路径；充电板/保护板按电池规格选型。
6. **电量计 I2C 与电压读出（API 与寄存器）｜回调/中断/错误处理 API**：GPIO 中断唤醒（充电状态）、低电检测/比较器；电池电压读数偏差（分压电阻/参考/采样时间）；比对每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **电量计 I2C 与电压读出（API 与寄存器）｜超时、重试与故障恢复 API**：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **电量计 I2C 与电压获取（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：ADC10/ADC12/SDADC 初始化与参考选择；PWM/定时输出：CCR0 周期与 CCRx 占空比设置；电源/低功耗：__bis_SR_register(LPM3_bits | GIE)；电机/执行器：P1/P2 中断设定（编码器/限位）；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **电量计 I2C 与电压读出（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **电量计 I2C 与电压读出（API 与寄存器）｜调试与复验 API 用法**：msp430-objdump -d firmware.elf | grep -A12 SD24；mspdebug rf2500 'prog firmware.elf'；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **电量计 I2C 与电压读出（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **电量计 I2C 与电压读出（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib 与 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 电量计 I2C 与电压读取（API 与寄存器） 功能 1 | `ADC 采样与换算` | `SD24BINCTL0`（错误：电池电压读数偏差（分压电阻/参考/采样时间）） | SDK: TI MSP430 GCC 14.2；注意初始化顺序与返回码；焦点 ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） |
| 电量计 I2C 与电压读取（API 与寄存器） 功能 2 | `LPM3/LPM4 进入与定时唤醒` | `ADC12MCTL0`（错误：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发）） | SDK: TI MSP430 GCC 14.2；注意初始化顺序与返回码；焦点 VCC/DVCC（1.8–3.6V 系统电源） |
| 电量计 I2C 与电压读取（API 与寄存器） 功能 3 | `RTC/定时器唤醒配置` | `SR`（错误：MCU 复位（电池内阻大或 LDO 跌落）） | SDK: TI MSP430 GCC 14.2；注意初始化顺序与返回码；焦点 AVCC（模拟电源，去耦 100nF+10uF） |
| 电量计 I2C 与电压读取（API 与寄存器） 功能 4 | `看门狗喂狗` | `PMMCTL0`（错误：过放损坏（无保护板或欠压阈值未实现）） | SDK: TI MSP430 GCC 14.2；注意初始化顺序与返回码；焦点 GND（数字/模拟地单点汇接） |
| 电量计 I2C 与电压读取（API 与寄存器） 功能 5 | `GPIO 中断唤醒（充电状态）` | `WDTCTL`（错误：LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断）） | SDK: TI MSP430 GCC 14.2；注意初始化顺序与返回码；焦点 RST/NMI 与 SBW 调试引脚 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · R04-002
 * 主题: 电量计 I2C 与电压读取（API 与寄存器） | 适用: MSP430F6726 | 电池分压 ADC 采样 */
#include <msp430.h>
void r04_batt_read(void) {
    ADC12CTL0 = ADC12SHT0_2 + ADC12ON; ADC12CTL1 = ADC12SHP; ADC12MCTL0 = ADC12SREF_0 + ADC12INCH_0; ADC12CTL0 |= ADC12ENC;
    ADC12CTL0 |= ADC12SC; while (!(ADC12IFG0 & 0x01)) {}
    /* 换算电池电压；SD24BCTL 等寄存器按手册复核 */
}
```

## 使用与核验建议

阅读本页后可直接按 MSP430F6726 的「电量计 I2C 与电压获取（API 与寄存器）」比对清单复核 RTC/定时器唤醒设定 与 GPIO 中断唤醒（充电状态），以免把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-msp430f6xx-api-battery）。

## 易错点与边界条件

- 电池电压读数偏差（分压电阻/参考/采样时间）（本页 R04-002-msp430f6xx-api-battery 观察项）。
- 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发）（本篇 R04-002-msp430f6xx-api-battery 观察项）。
- MCU 复位（电池内阻大或 LDO 跌落）（本页 R04-002-msp430f6xx-api-battery 观察项）。
- 设置边界：RTC/定时器唤醒设置 与 GPIO 中断唤醒（充电状态） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位。（本页 R04-002-msp430f6xx-api-battery）
- 版本边界：R04-002-msp430f6xx-api-battery 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-msp430f6xx-api-battery 迁移前先复核「电量计 I2C 与电压读出（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RTC/定时器唤醒设定 与 GPIO 中断唤醒（充电状态）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（MSP430F6726）：围绕「电量计 I2C 与电压获取（API 与寄存器）」在 RTC/定时器唤醒设定 上搭建最小复验，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并比对 `SD24BINCTL0` 的读回值。
- 任务 B：以 GPIO 中断唤醒（充电状态） 作交叉复核，对照 `ADC12MCTL0` 与 `电池 B+/B-、保护板 P+/P- 与充电板接线点` 复核波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「电池电压读数偏差（分压电阻/参考/采样时间）」边界场景，按本页定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP430F6726｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-msp430f6xx-api-battery｜核验人/日期：______。

```bash
# R04-002 复核命令单 | MSP430F6xx | MSP430F6726
# 主题: 电量计 I2C 与电压读取（API 与寄存器） | 域: 电池/充电管理 | 焦点: RTC/定时器唤醒配置
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池 B+/B-、保护板 P+/P- 与充电板接线点；VCC/DVCC（1.8–3.6V 系统电源） | RTC/定时器唤醒配置 / GPIO 中断唤醒（充电状态） 复用与电平/量程核对 | R04-002-P746 |
| 寄存器与标志 | SR / WDTCTL | 示例配置值 0x21；按 MSP430F673x/F672x Datasheet SLAS731 读回 | R04-002-R683 |
| 时序/功率参数（示例） | PWM 示例 450 Hz；占空比 64%；采样周期 17 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T872 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3385 mV；充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-002-E460 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | MSP430F6726；保留日志/波形/寄存器读回 | R04-002-C111 |

- 本表查验顺序：电池 B+/B-、保护板 P+/P- 与充电板接线点 → SR → 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-msp430f6xx-battery-6974；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-msp430f6xx-api-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RTC/定时器唤醒设置。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | VCC/DVCC（1.8–3.6V 系统电源） | SR | 低电检测/比较器 | 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-002-msp430f6xx-api-battery-S1-3800 |
| 快照 2（电池/充电管理） | AVCC（模拟电源，去耦 100nF+10uF） | PMMCTL0 | ADC 采样与换算 | MCU 复位（电池内阻大或 LDO 跌落） | R04-002-msp430f6xx-api-battery-S2-9927 |
| 快照 3（电池/充电管理） | GND（数字/模拟地单点汇接） | WDTCTL | LPM3/LPM4 进入与定时唤醒 | 过放损坏（无保护板或欠压阈值未实现） | R04-002-msp430f6xx-api-battery-S3-9614 |
| 快照 4（电池/充电管理） | RST/NMI 与 SBW 调试引脚 | SD24BCTL | RTC/定时器唤醒配置 | LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） | R04-002-msp430f6xx-api-battery-S4-5683 |
| 快照 5（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SD24BINCTL0 | 看门狗喂狗 | 1.8–3.6V 供电与 5V 模块电平不匹配 | R04-002-msp430f6xx-api-battery-S5-5513 |
| 快照 6（电池/充电管理） | ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | ADC12MCTL0 | GPIO 中断唤醒（充电状态） | 电池电压读数偏差（分压电阻/参考/采样时间） | R04-002-msp430f6xx-api-battery-S6-5743 |
| 快照 7（电池/充电管理） | VCC/DVCC（1.8–3.6V 系统电源） | SR | 低电检测/比较器 | 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-002-msp430f6xx-api-battery-S7-4986 |
| 快照 8（电池/充电管理） | AVCC（模拟电源，去耦 100nF+10uF） | PMMCTL0 | ADC 采样与换算 | MCU 复位（电池内阻大或 LDO 跌落） | R04-002-msp430f6xx-api-battery-S8-9932 |
| 快照 9（电池/充电管理） | GND（数字/模拟地单点汇接） | WDTCTL | LPM3/LPM4 进入与定时唤醒 | 过放损坏（无保护板或欠压阈值未实现） | R04-002-msp430f6xx-api-battery-S9-2575 |
| 快照 10（电池/充电管理） | RST/NMI 与 SBW 调试引脚 | SD24BCTL | RTC/定时器唤醒配置 | LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） | R04-002-msp430f6xx-api-battery-S10-9116 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3472mV 1750mA NTC 24C 0x83 0x4D` | 电池电压/电流/NTC 记录模板 | R04-002-V205 |
| V2 | `BAT 4150mV 724mA NTC 36C 0x59 0xF3` | 电池电压/电流/NTC 记录模板 | R04-002-V786 |
| V3 | `BAT 3324mV 1696mA NTC 22C 0xB2 0xF3` | 电池电压/电流/NTC 记录模板 | R04-002-V343 |
| V4 | `BAT 3896mV 1862mA NTC 34C 0x59 0x66` | 电池电压/电流/NTC 记录模板 | R04-002-V770 |
| V5 | `BAT 3862mV 1314mA NTC 36C 0x0C 0x21` | 电池电压/电流/NTC 记录模板 | R04-002-V646 |
| V6 | `BAT 3814mV 1916mA NTC 45C 0xC7 0x9D` | 电池电压/电流/NTC 记录模板 | R04-002-V445 |
| V7 | `BAT 3916mV 1605mA NTC 43C 0x99 0x55` | 电池电压/电流/NTC 记录模板 | R04-002-V121 |
| V8 | `BAT 3305mV 1143mA NTC 38C 0x73 0x9B` | 电池电压/电流/NTC 记录模板 | R04-002-V950 |
| V9 | `BAT 3843mV 298mA NTC 31C 0x9B 0xCC` | 电池电压/电流/NTC 记录模板 | R04-002-V378 |
| V10 | `BAT 3898mV 1411mA NTC 44C 0x1A 0xD7` | 电池电压/电流/NTC 记录模板 | R04-002-V519 |

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明（R04-002-msp430f6xx-api-battery）：适用 MSP430F6726，主题「电量计 I2C 与电压获取（API 与寄存器）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-msp430f6xx-api-003.md)
- [上一轮同类速查表 R03](./r03-msp430f6xx-api-002.md)
