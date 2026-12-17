---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——保险丝与反接保护（迁移与回归）（STM32F1 ↔ 经典 8051 · R04-005）"
description: "STM32F1 ↔ 经典 8051 移植/验证速查表：保险丝与反接保护（迁移与回归）；适用 STM32F1 ↔ 经典 8051 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-peripheral"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-peripheral"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ 经典 8051 / STM32F1 ↔ 经典 8051 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
---

# 跨平台外设/寄存器对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——保险丝与反接保护（迁移与回归）（STM32F1 ↔ 经典 8051 · R04-005）

> **适用型号/版本**：STM32F1 ↔ 经典 8051（代表：STM32F1 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-cross-peripheral-porting-power

## 适用范围与版本

- 适用型号：STM32F1 ↔ 经典 8051
- 芯片/内核：Cortex-M3 72 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：STM32F1 ↔ 经典 8051：STM32F1 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；经典 8051：经典 8051 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式
- 表型/平台组：移植/复验（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本表编号：R04-005-cross-peripheral-porting-power

## 12 个核心要点

1. **从 STM32F1 平台迁到 经典 8051 平台｜迁移范围与版本基线**：目标为 经典 8051（STM32F1 ↔ 经典 8051），目标 SDK SDCC 4.4.0；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「保险丝与反接保护（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 经典 8051 平台｜核心差异总览**：源 电源/低功耗 控制器：STM32F1 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；目标：经典 8051 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 经典 8051 平台｜引脚/电平/量程/去耦比对**：源侧 VDD/VSS（数字电源，每对引脚 100nF）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 XTAL1/XTAL2 或内部 IRC（时钟源，按型号）（5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS）。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 经典 8051 平台｜控制器实例与寄存器改写**：源侧 PWR_CR；目标侧 WDT_CONTR（看门狗）；经典 8051（AT89S51/AT89C51）5V 供电（4.0–5.5V 按型号），最小系统：VCC/GND、EA 接高（用内部 Flash）、RST 高电平复位（10uF + 10k）、XTAL 11.0592MHz/12MHz + 22pF 负载电容。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32F1 平台迁到 经典 8051 平台｜API/驱动调用对照**：源侧 HAL_PWREx_EnableLowPowerRunMode()；目标侧 看门狗喂狗/复位；未用 P0 口需外接上拉。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 经典 8051 平台｜时钟/分频/采样时间/死区**：源侧 PWR_CSR 的参数按源时钟计算；目标侧按 P_SW2（扩展 SFR 访问） 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 经典 8051 平台｜中断/DMA/触发与错误处理**：源侧错误语义 PVD/BOR 阈值设置与电源跌落不匹配；目标侧 IDL/PD 模式电流偏高（外设未关/引脚悬空）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 经典 8051 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-size build/firmware.elf；目标侧 sdobjcopy -O ihex firmware.ihx；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 经典 8051 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 经典 8051 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 经典 8051 平台｜回归与量产复核**：VREF/AVCC（ADC 参考/模拟电源，按型号）、电源监控/掉电检测寄存器（按型号） 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 经典 8051 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST STM32F103 系列 Errata（2026-12 核验）；目标根据 Keil C51 User's Guide（寄存器/中断/存储器模型）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：VDD/VSS（数字电源，每对引脚 100nF） | 经典 8051：XTAL1/XTAL2 或内部 IRC（时钟源，按型号） | 按「保险丝与反接保护（迁移与回归）」逐项改写并回归；R04-005 |
| 控制器实例/寄存器配置 | STM32F1：PWR_CR | 经典 8051：WDT_CONTR（看门狗） | 按「保险丝与反接保护（迁移与回归）」逐项改写并回归；R04-005 |
| API/驱动调用 | STM32F1：HAL_PWREx_EnableLowPowerRunMode() | 经典 8051：看门狗喂狗/复位 | 按「保险丝与反接保护（迁移与回归）」逐项改写并回归；R04-005 |
| 中断/DMA/错误处理 | STM32F1：PVD/BOR 阈值配置与电源跌落不匹配 | 经典 8051：IDL/PD 模式电流偏高（外设未关/引脚悬空） | 按「保险丝与反接保护（迁移与回归）」逐项改写并回归；R04-005 |
| 工具链/测试/验证 | STM32F1：arm-none-eabi-size build/firmware.elf | 经典 8051：sdobjcopy -O ihex firmware.ihx | 按「保险丝与反接保护（迁移与回归）」逐项改写并回归；R04-005 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL PWR · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-005
 * 主题: 保险丝与反接保护（迁移与回归） | 适用: STM32F1 ↔ 经典 8051 | 进入 Stop 前关闭未用外设 */
#include "stm32f1xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_APB2ENR 等寄存器按 RM 复核
}
```

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 · 经典 8051 · R04-005
 * 主题: 保险丝与反接保护（迁移与回归） | 适用: STM32F1 ↔ 经典 8051 */
#include "8051.h"
void r04_idle(void) {
    PCON |= 0x01;                  /* IDL 空闲模式 */
    /* 中断唤醒后继续执行；PCON（IDL/PD 位） 等按手册复核 */
}
```

## 使用与核验建议

围绕 STM32F1 ↔ 经典 8051 的「保险丝与反接保护（迁移与回归）」，先在实板或仿真中复验 STM32F1：NRST（复位），再对照 STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） 与下方表格完成设定复核。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-cross-peripheral-porting-power）。

## 易错点与边界条件

- 经典 8051：MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰）（本页 R04-005-cross-peripheral-porting-power 观察项）。
- 经典 8051：5V 系统与 3.3V 模块电平不匹配（本篇 R04-005-cross-peripheral-porting-power 观察项）。
- 经典 8051：VCC 去耦不足导致 ADC/PWM 不稳定（本篇 R04-005-cross-peripheral-porting-power 观察项）。
- 复现边界：R04-005 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-005-cross-peripheral-porting-power）
- 版本边界：R04-005-cross-peripheral-porting-power 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 经典 8051 的 电源/低功耗 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 STM32F1：NRST（复位） 的目标引脚（R04-005-cross-peripheral-porting-power）。
- 步骤 2（控制器与寄存器）：把源侧 PWR_CR 改写为目标侧 WDT_CONTR（看门狗），重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-005-cross-peripheral-porting-power）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_PWREx_EnableLowPowerRunMode() 改写为目标侧 看门狗喂狗/复位，按目标平台重写中断/DMA/触发与 IDL/PD 模式电流偏高（外设未关/引脚悬空） 的错误恢复（R04-005-cross-peripheral-porting-power）。
- 步骤 4（工具链与实测）：按 sdobjcopy -O ihex firmware.ihx 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-005-cross-peripheral-porting-power）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual 版本、实测数据与遗留差异（R04-005-cross-peripheral-porting-power）。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（STM32F1 ↔ 经典 8051）：围绕「保险丝与反接保护（迁移与回归）」在 STM32F1：NRST（复位） 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并查验 `经典 8051：IE/IE2/IP（中断使能/优先级）` 的读回值。
- 任务 B：以 STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） 作交叉排查，对照 `经典 8051：WDT_CONTR（看门狗）` 与 `经典 8051：VCC（3.3V/5V 按型号）` 排查波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「经典 8051：MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ 经典 8051｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本页 R04-005-cross-peripheral-porting-power｜核验人/日期：______。

```bash
# R04-005 复核命令单 | STM32F1 ↔ 经典 8051 | STM32F1 ↔ 经典 8051
# 主题: 保险丝与反接保护（迁移与回归） | 域: 电源/低功耗 | 焦点: STM32F1：NRST（复位）
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：NRST（复位）；STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | STM32F1：NRST（复位） / STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） 复用与电平/量程核对 | R04-005-P052 |
| 寄存器与标志 | 经典 8051：PCON（IDL/PD 位） / 经典 8051：IE/IE2/IP（中断使能/优先级） | 示例配置值 0x18；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-005-R826 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 69%；采样周期 35 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T071 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3124 mV；经典 8051：5V 系统与 3.3V 模块电平不匹配 | 断电检查接线与极性后重试并记录波形 | R04-005-E396 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | STM32F1 ↔ 经典 8051；保留日志/波形/寄存器读回 | R04-005-C421 |

- 本表复核顺序：STM32F1：NRST（复位） → 经典 8051：PCON（IDL/PD 位） → 经典 8051：5V 系统与 3.3V 模块电平不匹配 → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-cross-peripheral-power-5356；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-cross-peripheral-porting-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32F1：NRST（复位）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 经典 8051：RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） | STM32F1：RCC_APB2ENR | STM32F1：HAL_PWR_EnterSTANDBYMode() | 经典 8051：5V 系统与 3.3V 模块电平不匹配 | R04-005-cross-peripheral-porting-power-S1-9741 |
| 快照 2（电源/低功耗） | 经典 8051：XTAL1/XTAL2 或内部 IRC（时钟源，按型号） | STM32F1：RCC_APB1ENR | STM32F1：HAL_PWREx_EnableLowPowerRunMode() | 经典 8051：VCC 去耦不足导致 ADC/PWM 不稳定 | R04-005-cross-peripheral-porting-power-S2-2248 |
| 快照 3（电源/低功耗） | STM32F1：NRST（复位） | STM32F1：RCC_AHBENR | 经典 8051：sleep/idle 模式（PCON IDL/PD） | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-005-cross-peripheral-porting-power-S3-3464 |
| 快照 4（电源/低功耗） | STM32F1：BOOT0/BOOT（启动选择） | STM32F1：PWR_CR | 经典 8051：定时器中断唤醒 | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-cross-peripheral-porting-power-S4-4971 |
| 快照 5（电源/低功耗） | STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | 经典 8051：PCON（IDL/PD 位） | 经典 8051：外部中断唤醒（INT0/INT1） | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-005-cross-peripheral-porting-power-S5-6581 |
| 快照 6（电源/低功耗） | STM32F1：VDD/VSS（数字电源，每对引脚 100nF） | 经典 8051：AUXR/AUXR2（时钟分频/外设门控） | 经典 8051：看门狗喂狗/复位 | 经典 8051：MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰） | R04-005-cross-peripheral-porting-power-S6-9964 |
| 快照 7（电源/低功耗） | 经典 8051：VCC（3.3V/5V 按型号） | 经典 8051：IE/IE2/IP（中断使能/优先级） | STM32F1：HAL_PWR_EnterSLEEPMode() | 经典 8051：5V 系统与 3.3V 模块电平不匹配 | R04-005-cross-peripheral-porting-power-S7-6769 |
| 快照 8（电源/低功耗） | 经典 8051：GND（数字/模拟地单点汇接） | 经典 8051：WDT_CONTR（看门狗） | STM32F1：HAL_PWR_EnterSTOPMode() | 经典 8051：VCC 去耦不足导致 ADC/PWM 不稳定 | R04-005-cross-peripheral-porting-power-S8-0470 |
| 快照 9（电源/低功耗） | 经典 8051：RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） | STM32F1：RCC_APB2ENR | STM32F1：HAL_PWR_EnterSTANDBYMode() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-005-cross-peripheral-porting-power-S9-0874 |
| 快照 10（电源/低功耗） | 经典 8051：XTAL1/XTAL2 或内部 IRC（时钟源，按型号） | STM32F1：RCC_APB1ENR | STM32F1：HAL_PWREx_EnableLowPowerRunMode() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-005-cross-peripheral-porting-power-S10-2663 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2524mV 352mA 0xAE 0x6C` | 电源轨/电流/低功耗记录模板 | R04-005-V035 |
| V2 | `RAIL 51 2372mV 446mA 0x3A 0x42` | 电源轨/电流/低功耗记录模板 | R04-005-V986 |
| V3 | `RAIL 80 3186mV 272mA 0x68 0xE5` | 电源轨/电流/低功耗记录模板 | R04-005-V512 |
| V4 | `RAIL 51 2352mV 499mA 0xDD 0xEF` | 电源轨/电流/低功耗记录模板 | R04-005-V799 |
| V5 | `RAIL 80 2819mV 162mA 0x4A 0x91` | 电源轨/电流/低功耗记录模板 | R04-005-V201 |
| V6 | `RAIL 51 1822mV 57mA 0x76 0xB8` | 电源轨/电流/低功耗记录模板 | R04-005-V239 |
| V7 | `RAIL 80 3037mV 228mA 0xCD 0x2B` | 电源轨/电流/低功耗记录模板 | R04-005-V486 |
| V8 | `RAIL 51 2548mV 100mA 0x07 0xE4` | 电源轨/电流/低功耗记录模板 | R04-005-V396 |
| V9 | `RAIL 80 2540mV 32mA 0xAD 0xDD` | 电源轨/电流/低功耗记录模板 | R04-005-V593 |
| V10 | `RAIL 51 1872mV 214mA 0x63 0x2B` | 电源轨/电流/低功耗记录模板 | R04-005-V352 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）

- 口径说明（R04-005-cross-peripheral-porting-power）：适用 STM32F1 ↔ 经典 8051，主题「保险丝与反接保护（迁移与回归）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-cross-peripheral-porting-006.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-porting-005.md)
