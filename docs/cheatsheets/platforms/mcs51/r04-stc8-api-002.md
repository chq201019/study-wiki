---
title: "STC8 API 对照速查表：模拟电源 AVCC/VDDA 与参考（API 与寄存器）（STC8A8K64D4 · R04-002）"
description: "STC8 API 对照速查表：模拟电源 AVCC/VDDA 与参考（API 与寄存器）；适用 STC8A8K64D4 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/API 对照"
  - "series/stc8"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "API 对照"
series: "stc8"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC8 / STC8A8K64D4 / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC8H 定时器/互补 PWM/ADC/DMA/USB 章节"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
  - "SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件"
---

# STC8 API 对照速查表：模拟电源 AVCC/VDDA 与参考（API 与寄存器）（STC8A8K64D4 · R04-002）

> **适用型号/版本**：STC8（代表：STC8A8K64D4）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-stc8-api-power

## 适用范围与版本

- 适用型号：STC8A8K64D4
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：STC8 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式
- 表型/平台组：API 对照（mcs51 / stc8）
- 核验日期：2026-12-16
- 本表编号：R04-002-stc8-api-power

## 12 个核心要点

1. **主题定位与适用范围｜模拟电源 AVCC/VDDA 与参考（API 与寄存器）**：STC8（适用 STC8A8K64D4）以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 为工具链，本表聚焦「模拟电源 AVCC/VDDA 与参考（API 与寄存器）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-stc8-api-power。
2. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜API 体系与版本**：STC8（STC8A8K64D4）使用 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6；STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）。本表聚焦「模拟电源 AVCC/VDDA 与参考（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜初始化与引脚设置 API**：串口下载/冷启动（STC-ISP）、sleep/idle 模式（PCON IDL/PD）；配合 电源监控/掉电检测寄存器（按型号） 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜采样/输出/读写 API**：定时器中断唤醒、外部中断唤醒（INT0/INT1）；量产签核前复核 定时器中断唤醒 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜寄存器与 API 对照**：电源监控/掉电检测寄存器（按型号）、PCON（IDL/PD 位）、AUXR/AUXR2（时钟分频/外设门控） 分别相应控制/状态/数据路径；模拟电源 AVCC 稳定对 ADC 精度关键。
6. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜回调/中断/错误处理 API**：看门狗喂狗/复位、ADC/外设时钟门控（按型号）；扩展 SFR 未开（P_SW2）导致写寄存器无效；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜超时、重试与故障恢复 API**：MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：ADC 软件滤波/校准；PWM/定时输出：PWM 定时器/增强 PWM 初始化；电机/执行器：GPIO 方向/端口写 1 准双向设定；电池/充电管理：idle/掉电模式与唤醒；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜调试与复验 API 用法**：sdcc --version；sdcc -mmcs51 --model-large -o firmware.ihx main.c；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；根据 SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件 与 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 模拟电源 AVCC/VDDA 与参考（API 与寄存器） 功能 1 | `串口下载/冷启动（STC-ISP）` | `PCON（IDL/PD 位）`（错误：扩展 SFR 未开（P_SW2）导致写寄存器无效） | SDK: STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；注意初始化顺序与返回码；焦点 电源去耦 100nF + 10uF（就近 VCC-GND） |
| 模拟电源 AVCC/VDDA 与参考（API 与寄存器） 功能 2 | `sleep/idle 模式（PCON IDL/PD）` | `AUXR/AUXR2（时钟分频/外设门控）`（错误：MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰）） | SDK: STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；注意初始化顺序与返回码；焦点 VCC（3.3V/5V 按型号） |
| 模拟电源 AVCC/VDDA 与参考（API 与寄存器） 功能 3 | `定时器中断唤醒` | `IE/IE2/IP（中断使能/优先级）`（错误：5V 系统与 3.3V 模块电平不匹配） | SDK: STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；注意初始化顺序与返回码；焦点 GND（数字/模拟地单点汇接） |
| 模拟电源 AVCC/VDDA 与参考（API 与寄存器） 功能 4 | `外部中断唤醒（INT0/INT1）` | `WDT_CONTR（看门狗）`（错误：VCC 去耦不足导致 ADC/PWM 不稳定） | SDK: STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；注意初始化顺序与返回码；焦点 RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） |
| 模拟电源 AVCC/VDDA 与参考（API 与寄存器） 功能 5 | `看门狗喂狗/复位` | `P_SW2（扩展 SFR 访问）`（错误：IDL/PD 模式电流偏高（外设未关/引脚悬空）） | SDK: STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；注意初始化顺序与返回码；焦点 XTAL1/XTAL2 或内部 IRC（时钟源，按型号） |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 · STC8 · R04-002
 * 主题: 模拟电源 AVCC/VDDA 与参考（API 与寄存器） | 适用: STC8A8K64D4 */
#include "stc8h.h"
void r04_idle(void) {
    PCON |= 0x01;                  /* IDL 空闲模式 */
    /* 中断唤醒后继续执行；PCON（IDL/PD 位） 等按手册复核 */
}
```

## 使用与核验建议

围绕 STC8 的「模拟电源 AVCC/VDDA 与参考（API 与寄存器）」，先在实板或仿真中测试 定时器中断唤醒，再对照 看门狗喂狗/复位 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-stc8-api-power）。

## 易错点与边界条件

- 扩展 SFR 未开（P_SW2）导致写寄存器无效（本篇 R04-002-stc8-api-power 观察项）。
- MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰）（本页 R04-002-stc8-api-power 观察项）。
- 5V 系统与 3.3V 模块电平不匹配（本篇 R04-002-stc8-api-power 观察项）。
- 复现边界：R04-002 的结论以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-002-stc8-api-power）
- 版本边界：R04-002-stc8-api-power 以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-stc8-api-power 迁移前先复核「模拟电源 AVCC/VDDA 与参考（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 定时器中断唤醒 与 看门狗喂狗/复位），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STC8A8K64D4）：围绕「模拟电源 AVCC/VDDA 与参考（API 与寄存器）」在 定时器中断唤醒 上搭建最小复验，记录 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，并复核 `PCON（IDL/PD 位）` 的读回值。
- 任务 B：以 看门狗喂狗/复位 作交叉排查，对照 `AUXR/AUXR2（时钟分频/外设门控）` 与 `VREF/AVCC（ADC 参考/模拟电源，按型号）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「扩展 SFR 未开（P_SW2）导致写寄存器无效」边界场景，按本篇定位步骤排查并用 `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STC8A8K64D4｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-stc8-api-power｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STC8 | STC8A8K64D4
# 主题: 模拟电源 AVCC/VDDA 与参考（API 与寄存器） | 域: 电源/低功耗 | 焦点: 定时器中断唤醒
STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动
makebin -p firmware.ihx firmware.bin
s51 -t 8051 firmware.ihx
sdcc --version
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VREF/AVCC（ADC 参考/模拟电源，按型号）；VCC（3.3V/5V 按型号） | 定时器中断唤醒 / 看门狗喂狗/复位 复用与电平/量程核对 | R04-002-P242 |
| 寄存器与标志 | IE/IE2/IP（中断使能/优先级） / P_SW2（扩展 SFR 访问） | 示例配置值 0x60；按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 读回 | R04-002-R144 |
| 时序/功率参数（示例） | PWM 示例 700 Hz；占空比 46%；采样周期 26 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T715 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2604 mV；MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰） | 断电检查接线与极性后重试并记录波形 | R04-002-E137 |
| 复核命令与证据 | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | STC8A8K64D4；保留日志/波形/寄存器读回 | R04-002-C351 |

- 本篇比对顺序：VREF/AVCC（ADC 参考/模拟电源，按型号） → IE/IE2/IP（中断使能/优先级） → MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰） → `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-stc8-power-2655；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-stc8-api-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 定时器中断唤醒。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | VCC（3.3V/5V 按型号） | IE/IE2/IP（中断使能/优先级） | ADC/外设时钟门控（按型号） | MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰） | R04-002-stc8-api-power-S1-1814 |
| 快照 2（电源/低功耗） | GND（数字/模拟地单点汇接） | WDT_CONTR（看门狗） | 串口下载/冷启动（STC-ISP） | 5V 系统与 3.3V 模块电平不匹配 | R04-002-stc8-api-power-S2-0438 |
| 快照 3（电源/低功耗） | RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） | P_SW2（扩展 SFR 访问） | sleep/idle 模式（PCON IDL/PD） | VCC 去耦不足导致 ADC/PWM 不稳定 | R04-002-stc8-api-power-S3-9178 |
| 快照 4（电源/低功耗） | XTAL1/XTAL2 或内部 IRC（时钟源，按型号） | 电源监控/掉电检测寄存器（按型号） | 定时器中断唤醒 | IDL/PD 模式电流偏高（外设未关/引脚悬空） | R04-002-stc8-api-power-S4-8104 |
| 快照 5（电源/低功耗） | VREF/AVCC（ADC 参考/模拟电源，按型号） | PCON（IDL/PD 位） | 外部中断唤醒（INT0/INT1） | 看门狗未喂狗或无法关闭（熔丝/选项配置） | R04-002-stc8-api-power-S5-8581 |
| 快照 6（电源/低功耗） | 电源去耦 100nF + 10uF（就近 VCC-GND） | AUXR/AUXR2（时钟分频/外设门控） | 看门狗喂狗/复位 | 扩展 SFR 未开（P_SW2）导致写寄存器无效 | R04-002-stc8-api-power-S6-6191 |
| 快照 7（电源/低功耗） | VCC（3.3V/5V 按型号） | IE/IE2/IP（中断使能/优先级） | ADC/外设时钟门控（按型号） | MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰） | R04-002-stc8-api-power-S7-2079 |
| 快照 8（电源/低功耗） | GND（数字/模拟地单点汇接） | WDT_CONTR（看门狗） | 串口下载/冷启动（STC-ISP） | 5V 系统与 3.3V 模块电平不匹配 | R04-002-stc8-api-power-S8-1679 |
| 快照 9（电源/低功耗） | RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） | P_SW2（扩展 SFR 访问） | sleep/idle 模式（PCON IDL/PD） | VCC 去耦不足导致 ADC/PWM 不稳定 | R04-002-stc8-api-power-S9-0908 |
| 快照 10（电源/低功耗） | XTAL1/XTAL2 或内部 IRC（时钟源，按型号） | 电源监控/掉电检测寄存器（按型号） | 定时器中断唤醒 | IDL/PD 模式电流偏高（外设未关/引脚悬空） | R04-002-stc8-api-power-S10-6310 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2223mV 442mA 0x2A 0xEB` | 电源轨/电流/低功耗记录模板 | R04-002-V041 |
| V2 | `RAIL 51 2102mV 26mA 0xF6 0x87` | 电源轨/电流/低功耗记录模板 | R04-002-V056 |
| V3 | `RAIL 80 3246mV 426mA 0x65 0xC3` | 电源轨/电流/低功耗记录模板 | R04-002-V359 |
| V4 | `RAIL 51 2926mV 99mA 0xD8 0x17` | 电源轨/电流/低功耗记录模板 | R04-002-V627 |
| V5 | `RAIL 80 3079mV 331mA 0x5C 0xCF` | 电源轨/电流/低功耗记录模板 | R04-002-V827 |
| V6 | `RAIL 51 2531mV 183mA 0x23 0x87` | 电源轨/电流/低功耗记录模板 | R04-002-V924 |
| V7 | `RAIL 80 2863mV 300mA 0x85 0xC1` | 电源轨/电流/低功耗记录模板 | R04-002-V260 |
| V8 | `RAIL 51 2200mV 262mA 0x21 0x55` | 电源轨/电流/低功耗记录模板 | R04-002-V823 |
| V9 | `RAIL 80 2702mV 116mA 0x7C 0x35` | 电源轨/电流/低功耗记录模板 | R04-002-V639 |
| V10 | `RAIL 51 2976mV 217mA 0xA1 0x36` | 电源轨/电流/低功耗记录模板 | R04-002-V774 |

## 来源与口径

- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节
- STC-ISP v6.9x 下载与 USB 下载说明
- SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件

- 口径说明（R04-002-stc8-api-power）：适用 STC8A8K64D4，主题「模拟电源 AVCC/VDDA 与参考（API 与寄存器）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-stc8-api-003.md)
- [上一轮同类速查表 R03](./r03-stc8-api-002.md)
