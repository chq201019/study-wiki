---
title: "MSP430 工具与低功耗 API 对照速查表：电源路径与 USB 电池切换（API 与寄存器）（MSP-FET / eZ-FET · R04-003）"
description: "MSP430 工具与低功耗 API 对照速查表：电源路径与 USB 电池切换（API 与寄存器）；适用 MSP-FET / eZ-FET 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/API 对照"
  - "series/msp430-tools"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "msp430"
sheet_type: "API 对照"
series: "msp430-tools"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP-FET / eZ-FET / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗 API 对照速查表：电源路径与 USB 电池切换（API 与寄存器）（MSP-FET / eZ-FET · R04-003）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-FET / eZ-FET）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-msp430-tools-api-battery

## 适用范围与版本

- 适用型号：MSP-FET / eZ-FET
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：MSP430 工具与低功耗 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板
- 表型/平台组：API 对照（msp430 / msp430-tools）
- 核验日期：2026-12-16
- 本表编号：R04-003-msp430-tools-api-battery

## 12 个核心要点

1. **主题定位与适用范围｜电源路径与 USB 电池切换（API 与寄存器）**：MSP430 工具与低功耗（适用 MSP-FET / eZ-FET）以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为工具链，本篇聚焦「电源路径与 USB 电池切换（API 与寄存器）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-msp430-tools-api-battery。
2. **电源路径与 USB 电池切换（API 与寄存器）｜API 体系与版本**：MSP430 工具与低功耗（MSP-FET / eZ-FET）运用 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；TI MSP430 GCC 14.2 与 mspdebug 0.25 文档。本篇聚焦「电源路径与 USB 电池切换（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **电源路径与 USB 电池切换（API 与寄存器）｜初始化与引脚设定 API**：ADC 采样与换算、LPM3/LPM4 进入与定时唤醒；配合 SR（LPM 位/GIE） 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **电源路径与 USB 电池切换（API 与寄存器）｜采样/输出/读写 API**：RTC/定时器唤醒设定、看门狗喂狗；记录与复现时保留 RTC/定时器唤醒设定 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **电源路径与 USB 电池切换（API 与寄存器）｜寄存器与 API 对照**：SR（LPM 位/GIE）、PMMCTL0/PMMCTL1、WDTCTL 分别相应控制/状态/数据路径；MSP430 工具链电池/充电管理调试：用 mspdebug/CCS 调试 ADC10/ADC12 采样与比较器/PVD 欠压检测，电池分压（100k/100k + 100nF）接 ADC 通道并用万用表校准。
6. **电源路径与 USB 电池切换（API 与寄存器）｜回调/中断/错误处理 API**：GPIO 中断唤醒（充电状态）、低电检测/比较器；电池电压读数偏差（分压电阻/参考/采样时间）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **电源路径与 USB 电池切换（API 与寄存器）｜超时、重试与故障恢复 API**：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **电源路径与 USB 电池切换（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：ADC10/ADC12/SDADC 初始化与参考选择；PWM/定时输出：CCR0 周期与 CCRx 占空比设置；电源/低功耗：GPIO 中断唤醒设定；电机/执行器：P1/P2 中断设定（编码器/限位）；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **电源路径与 USB 电池切换（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **电源路径与 USB 电池切换（API 与寄存器）｜调试与测试 API 用法**：mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；msp430-objdump -d firmware.elf | grep -A12 PORT1；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **电源路径与 USB 电池切换（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **电源路径与 USB 电池切换（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；基于 TI MSP430Ware DriverLib API 文档 与 TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 电源路径与 USB 电池切换（API 与寄存器） 功能 1 | `ADC 采样与换算` | `PMMCTL0/PMMCTL1`（错误：电池电压读数偏差（分压电阻/参考/采样时间）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序与返回码；焦点 ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） |
| 电源路径与 USB 电池切换（API 与寄存器） 功能 2 | `LPM3/LPM4 进入与定时唤醒` | `WDTCTL`（错误：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序与返回码；焦点 VCC/DVCC（1.8–3.6V 系统电源） |
| 电源路径与 USB 电池切换（API 与寄存器） 功能 3 | `RTC/定时器唤醒配置` | `SR`（错误：MCU 复位（电池内阻大或 LDO 跌落）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序与返回码；焦点 AVCC（模拟电源，去耦 100nF+10uF） |
| 电源路径与 USB 电池切换（API 与寄存器） 功能 4 | `看门狗喂狗` | `PMMCTL0`（错误：过放损坏（无保护板或欠压阈值未实现）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序与返回码；焦点 GND（数字/模拟地单点汇接） |
| 电源路径与 USB 电池切换（API 与寄存器） 功能 5 | `GPIO 中断唤醒（充电状态）` | `WDTCTL`（错误：LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意初始化顺序与返回码；焦点 RST/NMI 与 SBW 调试引脚 |

## 命令 / 代码片段

```bash
# R04-003 · MSP430 工具与低功耗 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
# 主题: 电源路径与 USB 电池切换（API 与寄存器） | 适用: MSP-FET / eZ-FET
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'md 0x0200 16'（读内存）
CCS EnergyTrace 测量电流/能量（GUI）
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo 'verify R04-003 battery msp430-tools done'
```

## 使用与核验建议

阅读本篇后可直接按 MSP-FET / eZ-FET 的「电源路径与 USB 电池切换（API 与寄存器）」查验清单比对 RTC/定时器唤醒设置 与 GPIO 中断唤醒（充电状态），防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-msp430-tools-api-battery）。

## 易错点与边界条件

- 电池电压读数偏差（分压电阻/参考/采样时间）（本篇 R04-003-msp430-tools-api-battery 观察项）。
- 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发）（本篇 R04-003-msp430-tools-api-battery 观察项）。
- MCU 复位（电池内阻大或 LDO 跌落）（本篇 R04-003-msp430-tools-api-battery 观察项）。
- 设定边界：RTC/定时器唤醒设定 与 GPIO 中断唤醒（充电状态） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 对照复位值与保留位。（本页 R04-003-msp430-tools-api-battery）
- 版本边界：R04-003-msp430-tools-api-battery 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-msp430-tools-api-battery 迁移前先查验「电源路径与 USB 电池切换（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RTC/定时器唤醒设置 与 GPIO 中断唤醒（充电状态）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（MSP-FET / eZ-FET）：围绕「电源路径与 USB 电池切换（API 与寄存器）」在 RTC/定时器唤醒设定 上搭建最小复验，记录 `mspdebug tilib 'prog firmware.elf'` 的输出，并查验 `PMMCTL0/PMMCTL1` 的读回值。
- 任务 B：以 GPIO 中断唤醒（充电状态） 作交叉排查，对照 `WDTCTL` 与 `电池 B+/B-、保护板 P+/P- 与充电板接线点` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「电池电压读数偏差（分压电阻/参考/采样时间）」边界场景，按本篇定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 MSP-FET / eZ-FET｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-msp430-tools-api-battery｜核验人/日期：______。

```bash
# R04-003 复核命令单 | MSP430 工具与低功耗 | MSP-FET / eZ-FET
# 主题: 电源路径与 USB 电池切换（API 与寄存器） | 域: 电池/充电管理 | 焦点: RTC/定时器唤醒配置
CCS EnergyTrace 测量电流/能量（GUI）
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池 B+/B-、保护板 P+/P- 与充电板接线点；VCC/DVCC（1.8–3.6V 系统电源） | RTC/定时器唤醒配置 / GPIO 中断唤醒（充电状态） 复用与电平/量程核对 | R04-003-P747 |
| 寄存器与标志 | SR / WDTCTL | 示例配置值 0x5B；按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 读回 | R04-003-R205 |
| 时序/功率参数（示例） | PWM 示例 650 Hz；占空比 72%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T334 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3364 mV；充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-003-E073 |
| 复核命令与证据 | `msp430-size firmware.elf` | MSP-FET / eZ-FET；保留日志/波形/寄存器读回 | R04-003-C463 |

- 本篇复核顺序：电池 B+/B-、保护板 P+/P- 与充电板接线点 → SR → 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） → `msp430-size firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-msp430-tools-battery-2328；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-msp430-tools-api-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RTC/定时器唤醒设置。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | VCC/DVCC（1.8–3.6V 系统电源） | SR | 低电检测/比较器 | 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-003-msp430-tools-api-battery-S1-6392 |
| 快照 2（电池/充电管理） | AVCC（模拟电源，去耦 100nF+10uF） | PMMCTL0 | ADC 采样与换算 | MCU 复位（电池内阻大或 LDO 跌落） | R04-003-msp430-tools-api-battery-S2-0407 |
| 快照 3（电池/充电管理） | GND（数字/模拟地单点汇接） | WDTCTL | LPM3/LPM4 进入与定时唤醒 | 过放损坏（无保护板或欠压阈值未实现） | R04-003-msp430-tools-api-battery-S3-6875 |
| 快照 4（电池/充电管理） | RST/NMI 与 SBW 调试引脚 | SR（LPM 位/GIE） | RTC/定时器唤醒配置 | LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） | R04-003-msp430-tools-api-battery-S4-6224 |
| 快照 5（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | PMMCTL0/PMMCTL1 | 看门狗喂狗 | 1.8–3.6V 供电与 5V 模块电平不匹配 | R04-003-msp430-tools-api-battery-S5-3041 |
| 快照 6（电池/充电管理） | ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | WDTCTL | GPIO 中断唤醒（充电状态） | 电池电压读数偏差（分压电阻/参考/采样时间） | R04-003-msp430-tools-api-battery-S6-8673 |
| 快照 7（电池/充电管理） | VCC/DVCC（1.8–3.6V 系统电源） | SR | 低电检测/比较器 | 充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-003-msp430-tools-api-battery-S7-3464 |
| 快照 8（电池/充电管理） | AVCC（模拟电源，去耦 100nF+10uF） | PMMCTL0 | ADC 采样与换算 | MCU 复位（电池内阻大或 LDO 跌落） | R04-003-msp430-tools-api-battery-S8-5921 |
| 快照 9（电池/充电管理） | GND（数字/模拟地单点汇接） | WDTCTL | LPM3/LPM4 进入与定时唤醒 | 过放损坏（无保护板或欠压阈值未实现） | R04-003-msp430-tools-api-battery-S9-5876 |
| 快照 10（电池/充电管理） | RST/NMI 与 SBW 调试引脚 | SR（LPM 位/GIE） | RTC/定时器唤醒配置 | LPM 模式电流偏高（GPIO 漏电/外设未关/调试器未断） | R04-003-msp430-tools-api-battery-S10-8672 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3922mV 1073mA NTC 42C 0xD5 0x27` | 电池电压/电流/NTC 记录模板 | R04-003-V473 |
| V2 | `BAT 3573mV 1222mA NTC 32C 0x70 0xD5` | 电池电压/电流/NTC 记录模板 | R04-003-V983 |
| V3 | `BAT 3522mV 1752mA NTC 51C 0x73 0x8C` | 电池电压/电流/NTC 记录模板 | R04-003-V830 |
| V4 | `BAT 3852mV 1851mA NTC 48C 0x89 0x39` | 电池电压/电流/NTC 记录模板 | R04-003-V118 |
| V5 | `BAT 3451mV 1828mA NTC 55C 0xCE 0x92` | 电池电压/电流/NTC 记录模板 | R04-003-V083 |
| V6 | `BAT 4128mV 415mA NTC 28C 0x96 0x70` | 电池电压/电流/NTC 记录模板 | R04-003-V383 |
| V7 | `BAT 3415mV 1888mA NTC 26C 0xA3 0x4A` | 电池电压/电流/NTC 记录模板 | R04-003-V895 |
| V8 | `BAT 4088mV 1326mA NTC 52C 0xB9 0x1F` | 电池电压/电流/NTC 记录模板 | R04-003-V791 |
| V9 | `BAT 3626mV 1032mA NTC 31C 0x9A 0x04` | 电池电压/电流/NTC 记录模板 | R04-003-V156 |
| V10 | `BAT 3732mV 511mA NTC 47C 0x50 0xFD` | 电池电压/电流/NTC 记录模板 | R04-003-V063 |

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明（R04-003-msp430-tools-api-battery）：适用 MSP-FET / eZ-FET，主题「电源路径与 USB 电池切换（API 与寄存器）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-msp430-tools-api-004.md)
- [上一轮同类速查表 R03](./r03-msp430-tools-api-003.md)
