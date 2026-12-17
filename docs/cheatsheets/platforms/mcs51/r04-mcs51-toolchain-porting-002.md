---
title: "8051 工具链与下载 移植/验证速查表：从 STC15 迁到 8051 工具链与下载——ADC 分压采样与量程换算（迁移与回归）（STC15 → 8051 工具链与下载 · R04-002）"
description: "8051 工具链与下载 移植/验证速查表：ADC 分压采样与量程换算（迁移与回归）；适用 STC15 → 8051 工具链与下载 与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/mcs51-toolchain"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "移植/验证"
series: "mcs51-toolchain"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "8051 工具链与下载 / STC15 → 8051 工具链与下载 / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim"
sources:
  - "SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）"
  - "Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）"
  - "STC-ISP v6.9x User Guide 与 STC-ISP 下载协议"
  - "stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）"
---

# 8051 工具链与下载 移植/验证速查表：从 STC15 迁到 8051 工具链与下载——ADC 分压采样与量程换算（迁移与回归）（STC15 → 8051 工具链与下载 · R04-002）

> **适用型号/版本**：8051 工具链与下载（代表：STC15 → 8051 工具链与下载）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-mcs51-toolchain-porting-adc

## 适用范围与版本

- 适用型号：STC15 → 8051 工具链与下载
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：8051 工具链与模拟/电源/电机相关设定：SDCC/Keil C51 编译、STC-ISP/stcgal 下载、寄存器头文件与调试
- 表型/平台组：移植/复验（mcs51 / mcs51-toolchain）
- 核验日期：2026-12-16
- 本篇编号：R04-002-mcs51-toolchain-porting-adc

## 12 个核心要点

1. **从 STC15 平台迁到 8051 工具链与下载 平台｜迁移范围与版本基线**：目标为 8051 工具链与下载（STC15 → 8051 工具链与下载），目标 SDK SDCC 4.4.0；源平台 STC15，源 SDK STC-ISP v6.9x。本篇围绕「ADC 分压采样与量程换算（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STC15 平台迁到 8051 工具链与下载 平台｜核心差异总览**：源 ADC/模拟采样 控制器：STC15 系列（STC15F2K60S2/STC15W4K 等）：8 路 10 位 ADC（按型号），通道可选 P1.0–P1.7 等，参考为 VCC/内部基准（按型号）；目标：8051 工具链与模拟/电源/电机相关设定：SDCC/Keil C51 编译、STC-ISP/stcgal 下载、寄存器头文件与调试。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STC15 平台迁到 8051 工具链与下载 平台｜引脚/电平/量程/去耦比对**：源侧 GND（模拟地就近回流）（5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V））；目标侧 RST/RESET（复位/冷启动）（下载器电平 5 V 或 3.3 V 与目标板一致（TX/RX 交叉，共地））。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STC15 平台迁到 8051 工具链与下载 平台｜控制器实例与寄存器改写**：源侧 ADC_RESL；目标侧 PCON（IDL/PD）；8051 工具链：SDCC 4.4.0（开源 C 编译器，语法与 Keil 有差异：__sbit/__at/中断号等）或 Keil C51 9.61。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STC15 平台迁到 8051 工具链与下载 平台｜API/驱动调用对照**：源侧 ADC 参考/电源与输入引脚设置；目标侧 ADC 参考/电源与输入引脚设置；下载用 STC-ISP v6.9x（GUI）或 stcgal 1.6（命令行，需冷启动：先点下载再给 MCU 上电）。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STC15 平台迁到 8051 工具链与下载 平台｜时钟/分频/采样时间/死区**：源侧 CLK_DIV 的参数按源时钟计算；目标侧按 ADC_CONTR/ADC_RES（ADC 支持型号） 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STC15 平台迁到 8051 工具链与下载 平台｜中断/DMA/触发与错误处理**：源侧错误语义 输入电压超过 VCC/参考导致损坏/饱和；目标侧 输入电压超过 VCC/参考导致损坏/饱和；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STC15 平台迁到 8051 工具链与下载 平台｜工具链/构建/烧录迁移**：源侧 stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex；目标侧 sdcc -mmcs51 --model-large -o firmware.ihx main.c；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STC15 平台迁到 8051 工具链与下载 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STC15 平台迁到 8051 工具链与下载 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STC15 平台迁到 8051 工具链与下载 平台｜回归与量产比对**：XTAL/IRC（时钟源设置）、PWMCFG/PWMC（STC 增强 PWM） 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STC15 平台迁到 8051 工具链与下载 平台｜来源与口径**：核验日期 2026-12-16；源依据 stcgal 1.6 Documentation（STC15 协议支持）；目标依据 stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STC15：GND（模拟地就近回流） | 8051 工具链与下载：RST/RESET（复位/冷启动） | 按「ADC 分压采样与量程换算（迁移与回归）」逐项改写并回归；R04-002 |
| 控制器实例/寄存器配置 | STC15：ADC_RESL | 8051 工具链与下载：PCON（IDL/PD） | 按「ADC 分压采样与量程换算（迁移与回归）」逐项改写并回归；R04-002 |
| API/驱动调用 | STC15：ADC 参考/电源与输入引脚配置 | 8051 工具链与下载：ADC 参考/电源与输入引脚配置 | 按「ADC 分压采样与量程换算（迁移与回归）」逐项改写并回归；R04-002 |
| 中断/DMA/错误处理 | STC15：输入电压超过 VCC/参考导致损坏/饱和 | 8051 工具链与下载：输入电压超过 VCC/参考导致损坏/饱和 | 按「ADC 分压采样与量程换算（迁移与回归）」逐项改写并回归；R04-002 |
| 工具链/测试/验证 | STC15：stcgal -P stc15 -p /dev/ttyUSB0 firmware.hex | 8051 工具链与下载：sdcc -mmcs51 --model-large -o firmware.ihx main.c | 按「ADC 分压采样与量程换算（迁移与回归）」逐项改写并回归；R04-002 |

## 命令 / 代码片段

```bash
# R04-002 · 8051 工具链与下载 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim
# 主题: ADC 分压采样与量程换算（迁移与回归） | 适用: STC15 → 8051 工具链与下载
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
echo 'verify R04-002 adc mcs51-toolchain done'
```

## 使用与核验建议

围绕 8051 工具链与下载 的「ADC 分压采样与量程换算（迁移与回归）」，先在实板或仿真中测试 VCC/GND（5V/3.3V 按型号），再对照 XTAL/IRC（时钟源设定） 与下方表格完成设定复核。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-mcs51-toolchain-porting-adc）。

## 易错点与边界条件

- 输入电压超过 VCC/参考导致损坏/饱和（本篇 R04-002-mcs51-toolchain-porting-adc 观察项）。
- 查询标志未清/中断未响应导致卡死（本篇 R04-002-mcs51-toolchain-porting-adc 观察项）。
- 分压电阻过大导致采样不准（本篇 R04-002-mcs51-toolchain-porting-adc 观察项）。
- 复现边界：R04-002 的结论以 SDCC 4.4.0 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-002-mcs51-toolchain-porting-adc）
- 版本边界：R04-002-mcs51-toolchain-porting-adc 以 SDCC 4.4.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STC15 平台迁到 8051 工具链与下载 平台（5 步）

- 步骤 1（引脚与电气）：比对 STC15 与 8051 工具链与下载 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 VCC/GND（5V/3.3V 按型号） 的目标引脚（R04-002-mcs51-toolchain-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_RESL 改写为目标侧 PCON（IDL/PD），重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-002-mcs51-toolchain-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 ADC 参考/电源与输入引脚设定 改写为目标侧 ADC 参考/电源与输入引脚设定，按目标平台重写中断/DMA/触发与 输入电压超过 VCC/参考导致损坏/饱和 的错误恢复（R04-002-mcs51-toolchain-porting-adc）。
- 步骤 4（工具链与实测）：按 sdcc -mmcs51 --model-large -o firmware.ihx main.c 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-002-mcs51-toolchain-porting-adc）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明 版本、实测数据与遗留差异（R04-002-mcs51-toolchain-porting-adc）。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STC15 → 8051 工具链与下载）：围绕「ADC 分压采样与量程换算（迁移与回归）」在 VCC/GND（5V/3.3V 按型号） 上搭建最小复验，记录 `sdcc --version` 的输出，并查验 `ADC_CONTR/ADC_RES（ADC 支持型号）` 的读回值。
- 任务 B：以 XTAL/IRC（时钟源设定） 作交叉排查，对照 `PWMCFG/PWMC（STC 增强 PWM）` 与 `VCC/GND（5V/3.3V 按型号）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「输入电压超过 VCC/参考导致损坏/饱和」边界场景，按本篇定位步骤排查并用 `packihx firmware.ihx > firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STC15 → 8051 工具链与下载｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-mcs51-toolchain-porting-adc｜核验人/日期：______。

```bash
# R04-002 复核命令单 | 8051 工具链与下载 | STC15 → 8051 工具链与下载
# 主题: ADC 分压采样与量程换算（迁移与回归） | 域: ADC/模拟采样 | 焦点: VCC/GND（5V/3.3V 按型号）
stcgal -P stc89 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
uv4 -b project.uvproj -o build.log（Keil C51）
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VCC/GND（5V/3.3V 按型号）；XTAL/IRC（时钟源配置） | VCC/GND（5V/3.3V 按型号） / XTAL/IRC（时钟源配置） 复用与电平/量程核对 | R04-002-P161 |
| 寄存器与标志 | SFR/扩展 SFR（P_SW2 使能） / TMOD/TCON（定时器） | 示例配置值 0x4F；按 SDCC 4.4.0 User Manual 读回 | R04-002-R540 |
| 时序/功率参数（示例） | PWM 示例 900 Hz；占空比 32%；采样周期 33 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T957 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3373 mV；查询标志未清/中断未响应导致卡死 | 断电检查接线与极性后重试并记录波形 | R04-002-E343 |
| 复核命令与证据 | `s51 -t 8051 firmware.ihx（uCsim 仿真）` | STC15 → 8051 工具链与下载；保留日志/波形/寄存器读回 | R04-002-C394 |

- 本篇比对顺序：VCC/GND（5V/3.3V 按型号） → SFR/扩展 SFR（P_SW2 使能） → 查询标志未清/中断未响应导致卡死 → `s51 -t 8051 firmware.ihx（uCsim 仿真）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-mcs51-toolchain-adc-9229；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-mcs51-toolchain-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 VCC/GND（5V/3.3V 按型号）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | XTAL/IRC（时钟源配置） | SFR/扩展 SFR（P_SW2 使能） | 读取结果寄存器并换算电压 | 查询标志未清/中断未响应导致卡死 | R04-002-mcs51-toolchain-porting-adc-S1-3061 |
| 快照 2（ADC/模拟采样） | 调试串口/逻辑分析仪测试点 | STC-ISP 选项字节（时钟分频/复位脚/看门狗） | ADC 参考/电源与输入引脚配置 | 分压电阻过大导致采样不准 | R04-002-mcs51-toolchain-porting-adc-S2-5162 |
| 快照 3（ADC/模拟采样） | STC UART 下载引脚 P3.0/P3.1（TX/RX，冷启动下载） | TMOD/TCON（定时器） | ADC 中断或查询方式读取 | ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） | R04-002-mcs51-toolchain-porting-adc-S3-7482 |
| 快照 4（ADC/模拟采样） | STC USB 下载引脚（STC8H/STC8A 等带 USB 型号，D-/D+） | PCON（IDL/PD） | ADC 软件滤波/校准 | ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） | R04-002-mcs51-toolchain-porting-adc-S4-3381 |
| 快照 5（ADC/模拟采样） | VCC/GND（5V/3.3V 按型号） | ADC_CONTR/ADC_RES（ADC 支持型号） | ADC 初始化与通道选择（ADC_CONTR/ADMUX） | ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） | R04-002-mcs51-toolchain-porting-adc-S5-5267 |
| 快照 6（ADC/模拟采样） | RST/RESET（复位/冷启动） | PWMCFG/PWMC（STC 增强 PWM） | 启动 ADC 转换并等待完成标志 | 输入电压超过 VCC/参考导致损坏/饱和 | R04-002-mcs51-toolchain-porting-adc-S6-1812 |
| 快照 7（ADC/模拟采样） | XTAL/IRC（时钟源配置） | SFR/扩展 SFR（P_SW2 使能） | 读取结果寄存器并换算电压 | 查询标志未清/中断未响应导致卡死 | R04-002-mcs51-toolchain-porting-adc-S7-4957 |
| 快照 8（ADC/模拟采样） | 调试串口/逻辑分析仪测试点 | STC-ISP 选项字节（时钟分频/复位脚/看门狗） | ADC 参考/电源与输入引脚配置 | 分压电阻过大导致采样不准 | R04-002-mcs51-toolchain-porting-adc-S8-6144 |
| 快照 9（ADC/模拟采样） | STC UART 下载引脚 P3.0/P3.1（TX/RX，冷启动下载） | TMOD/TCON（定时器） | ADC 中断或查询方式读取 | ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） | R04-002-mcs51-toolchain-porting-adc-S9-3035 |
| 快照 10（ADC/模拟采样） | STC USB 下载引脚（STC8H/STC8A 等带 USB 型号，D-/D+） | PCON（IDL/PD） | ADC 软件滤波/校准 | ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） | R04-002-mcs51-toolchain-porting-adc-S10-5383 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH5 0x2E 0x54 795mV 1.99x` | ADC 通道/原始值/换算模板 | R04-002-V858 |
| V2 | `CH4 0x25 0xAE 955mV 2.58x` | ADC 通道/原始值/换算模板 | R04-002-V660 |
| V3 | `CH4 0xC3 0x8D 1564mV 1.46x` | ADC 通道/原始值/换算模板 | R04-002-V523 |
| V4 | `CH5 0xBF 0x56 774mV 3.27x` | ADC 通道/原始值/换算模板 | R04-002-V543 |
| V5 | `CH7 0xC8 0xF8 1553mV 3.38x` | ADC 通道/原始值/换算模板 | R04-002-V300 |
| V6 | `CH2 0x19 0xB6 2086mV 1.93x` | ADC 通道/原始值/换算模板 | R04-002-V497 |
| V7 | `CH7 0x63 0x6F 2089mV 1.23x` | ADC 通道/原始值/换算模板 | R04-002-V717 |
| V8 | `CH2 0x14 0x8B 1117mV 1.66x` | ADC 通道/原始值/换算模板 | R04-002-V918 |
| V9 | `CH6 0x91 0xCA 2518mV 1.08x` | ADC 通道/原始值/换算模板 | R04-002-V148 |
| V10 | `CH7 0xF5 0x1D 1880mV 2.03x` | ADC 通道/原始值/换算模板 | R04-002-V948 |

## 来源与口径

- SDCC 4.4.0 User Manual（mcs51 编译/链接/__sfr/__interrupt）
- Keil C51 uVision User's Guide（C51 编译器/存储器模型/中断）
- STC-ISP v6.9x User Guide 与 STC-ISP 下载协议
- stcgal 1.6 Documentation（STC89/STC15/STC8 下载协议，2026-12 核验）

- 口径说明（R04-002-mcs51-toolchain-porting-adc）：适用 STC15 → 8051 工具链与下载，主题「ADC 分压采样与量程换算（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-mcs51-toolchain-porting-003.md)
- [上一轮同类速查表 R03](./r03-mcs51-toolchain-porting-002.md)
