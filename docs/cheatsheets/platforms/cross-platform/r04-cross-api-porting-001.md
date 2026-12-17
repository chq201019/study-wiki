---
title: "跨平台 API 对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——欠压与过流保护（迁移与回归）（STM32F1 ↔ STC8 · R04-001）"
description: "STM32F1 ↔ STC8 移植/验证速查表：欠压与过流保护（迁移与回归）；适用 STM32F1 ↔ STC8 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ STC8 / STM32F1 ↔ STC8 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
---

# 跨平台 API 对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——欠压与过流保护（迁移与回归）（STM32F1 ↔ STC8 · R04-001）

> **适用型号/版本**：STM32F1 ↔ STC8（代表：STM32F1 ↔ STC8）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-api-porting-battery

## 适用范围与版本

- 适用型号：STM32F1 ↔ STC8
- 芯片/内核：Cortex-M3 72 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：STM32F1 ↔ STC8：STM32F1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；STC8：STC8 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗
- 表型/平台组：移植/复验（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本表编号：R04-001-cross-api-porting-battery

## 12 个核心要点

1. **从 STM32F1 平台迁到 STC8 平台｜迁移范围与版本基线**：目标为 STC8（STM32F1 ↔ STC8），目标 SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「欠压与过流保护（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 STC8 平台｜核心差异总览**：源 电池/充电管理 控制器：STM32F1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；目标：STC8 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 STC8 平台｜引脚/电平/量程/去耦比对**：源侧 PA0（ADC 备用/NTC 采样）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 VCC/5V（系统电源，电池经充电/保护板与稳压提供）（1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V））。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 STC8 平台｜控制器实例与寄存器改写**：源侧 ADC_CR2；目标侧 ADC_RES/ADC_RESL（支持型号）；低功耗用 IDL/PD + 关 ADC/外设/端口高阻，注意 USB/UART 下载电路漏电。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32F1 平台迁到 STC8 平台｜API/驱动调用对照**：源侧 HAL_PWR_PVD_IRQHandler()；目标侧 软件/硬件滤波；STC8H 带 USB 下载时 VBUS 检测电路按参考设计。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 STC8 平台｜时钟/分频/采样时间/死区**：源侧 ADC_SR 的参数按源时钟计算；目标侧按 PCON（IDL/PD） 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 STC8 平台｜中断/DMA/触发与错误处理**：源侧错误语义 充电板不充电/发热（5V 输入不足、电池过放或保护板触发）；目标侧 充电板发热/不充电（5V 输入不足/过放/保护板触发）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 STC8 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-size build/firmware.elf；目标侧 sdcc --version；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 STC8 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 STC8 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 STC8 平台｜回归与量产查验**：GND（数字/模拟地单点汇接）、IE/IE2（中断） 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 STC8 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST STM32F103 系列 Errata（2026-12 核验）；目标根据 SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：PA0（ADC 备用/NTC 采样） | STC8：VCC/5V（系统电源，电池经充电/保护板与稳压提供） | 按「欠压与过流保护（迁移与回归）」逐项改写并回归；R04-001 |
| 控制器实例/寄存器配置 | STM32F1：ADC_CR2 | STC8：ADC_RES/ADC_RESL（支持型号） | 按「欠压与过流保护（迁移与回归）」逐项改写并回归；R04-001 |
| API/驱动调用 | STM32F1：HAL_PWR_PVD_IRQHandler() | STC8：软件/硬件滤波 | 按「欠压与过流保护（迁移与回归）」逐项改写并回归；R04-001 |
| 中断/DMA/错误处理 | STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | STC8：充电板发热/不充电（5V 输入不足/过放/保护板触发） | 按「欠压与过流保护（迁移与回归）」逐项改写并回归；R04-001 |
| 工具链/测试/验证 | STM32F1：arm-none-eabi-size build/firmware.elf | STC8：sdcc --version | 按「欠压与过流保护（迁移与回归）」逐项改写并回归；R04-001 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL 电池采样 · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-001
 * 主题: 欠压与过流保护（迁移与回归） | 适用: STM32F1 ↔ STC8 | ADC 分压采样 + PWR 低功耗 */
#include "stm32f1xx_hal.h"
ADC_HandleTypeDef hadc1;
void r04_battery_sample(uint32_t *raw) {
    hadc1.Instance = ADC1;
    hadc1.Init.ClockPrescaler = ADC_CLOCK_SYNC_PCLK_DIV4;
    hadc1.Init.Resolution = ADC_RESOLUTION_12B;
    HAL_ADC_Init(&hadc1);
    HAL_ADC_Start(&hadc1);
    if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) *raw = HAL_ADC_GetValue(&hadc1);
    // 换算电压并乘分压比；ADC_CR1 等寄存器按 RM 复核
}
```

### STC8 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · STC8 · R04-001
 * 主题: 欠压与过流保护（迁移与回归） | 适用: STM32F1 ↔ STC8 | 电池分压采样 */
#include "stc8h.h"
void r04_batt_read(void) {
    P_SW2 |= 0x80;
    ADC_CONTR = 0x80; ADC_CONTR |= 0x40;
    while (!(ADC_CONTR & 0x20)) {}
    ADC_CONTR &= ~0x20;
    /* 读取 ADC_RES/ADC_RESL 换算；ADC_CONTR（支持型号） 等按手册复核 */
}
```

## 使用与核验建议

围绕 STM32F1 ↔ STC8 的「欠压与过流保护（迁移与回归）」，先在实板或仿真中测试 STM32F1：ADC_CR1，再对照 STM32F1：ADC_SR 与下方表格完成设定复核。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-cross-api-porting-battery）。

## 易错点与边界条件

- STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇 R04-001-cross-api-porting-battery 观察项）。
- STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本篇 R04-001-cross-api-porting-battery 观察项）。
- STC8：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置）（本页 R04-001-cross-api-porting-battery 观察项）。
- 复现边界：R04-001 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-001-cross-api-porting-battery）
- 版本边界：R04-001-cross-api-porting-battery 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F1 与 STC8 的 电池/充电管理 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 STM32F1：ADC_CR1 的目标引脚（R04-001-cross-api-porting-battery）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_CR2 改写为目标侧 ADC_RES/ADC_RESL（支持型号），重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-001-cross-api-porting-battery）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_PWR_PVD_IRQHandler() 改写为目标侧 软件/硬件滤波，按目标平台重写中断/DMA/触发与 充电板发热/不充电（5V 输入不足/过放/保护板触发） 的错误恢复（R04-001-cross-api-porting-battery）。
- 步骤 4（工具链与实测）：按 sdcc --version 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-001-cross-api-porting-battery）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 版本、实测数据与遗留差异（R04-001-cross-api-porting-battery）。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32F1 ↔ STC8）：围绕「欠压与过流保护（迁移与回归）」在 STM32F1：ADC_CR1 上搭建最小复验，记录 `packihx firmware.ihx > firmware.hex` 的输出，并复核 `STC8：PCON（IDL/PD）` 的读回值。
- 任务 B：以 STM32F1：ADC_SR 作交叉查验，对照 `STC8：IE/IE2（中断）` 与 `STC8：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ STC8｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-cross-api-porting-battery｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32F1 ↔ STC8 | STM32F1 ↔ STC8
# 主题: 欠压与过流保护（迁移与回归） | 域: 电池/充电管理 | 焦点: STM32F1：ADC_CR1
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PA1（ADC 电池分压采样，按系列通道表）；STM32F1：VBAT/VDD（备份域/主电源引脚，按封装） | STM32F1：ADC_CR1 / STM32F1：ADC_SR 复用与电平/量程核对 | R04-001-P581 |
| 寄存器与标志 | STC8：ADC_CONTR（支持型号） / STC8：PCON（IDL/PD） | 示例配置值 0x45；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-001-R636 |
| 时序/功率参数（示例） | PWM 示例 1350 Hz；占空比 10%；采样周期 10 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T963 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3017 mV；STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | 断电检查接线与极性后重试并记录波形 | R04-001-E481 |
| 复核命令与证据 | `packihx firmware.ihx > firmware.hex` | STM32F1 ↔ STC8；保留日志/波形/寄存器读回 | R04-001-C905 |

- 本篇复核顺序：STM32F1：PA1（ADC 电池分压采样，按系列通道表） → STC8：ADC_CONTR（支持型号） → STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） → `packihx firmware.ihx > firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-cross-api-battery-6722；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-api-porting-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32F1：ADC_CR1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | STC8：GND（数字/模拟地单点汇接） | STM32F1：ADC_CR1 | STM32F1：HAL_ADC_GetValue() | STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-001-cross-api-porting-battery-S1-2083 |
| 快照 2（电池/充电管理） | STC8：RST/RESET（复位） | STM32F1：ADC_CR2 | STM32F1：HAL_ADCEx_Calibration_Start() | STC8：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） | R04-001-cross-api-porting-battery-S2-2303 |
| 快照 3（电池/充电管理） | STM32F1：PA1（ADC 电池分压采样，按系列通道表） | STM32F1：ADC_SR | STC8：ADC 采样与换算 | STC8：充电板发热/不充电（5V 输入不足/过放/保护板触发） | R04-001-cross-api-porting-battery-S3-6671 |
| 快照 4（电池/充电管理） | STM32F1：PA0（ADC 备用/NTC 采样） | STM32F1：PWR_CR1 | STC8：软件/硬件滤波 | STC8：MCU 复位（电池内阻大或稳压跌落） | R04-001-cross-api-porting-battery-S4-8595 |
| 快照 5（电池/充电管理） | STM32F1：VBAT/VDD（备份域/主电源引脚，按封装） | STC8：ADC_CONTR（支持型号） | STC8：idle/掉电模式与唤醒 | STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-001-cross-api-porting-battery-S5-1199 |
| 快照 6（电池/充电管理） | STM32F1：NRST/BOOT0（复位与启动） | STC8：ADC_RES/ADC_RESL（支持型号） | STC8：低电检测/比较器查询 | STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-001-cross-api-porting-battery-S6-3172 |
| 快照 7（电池/充电管理） | STC8：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器） | STC8：PCON（IDL/PD） | STM32F1：HAL_ADC_Start() | STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-001-cross-api-porting-battery-S7-7341 |
| 快照 8（电池/充电管理） | STC8：VCC/5V（系统电源，电池经充电/保护板与稳压提供） | STC8：IE/IE2（中断） | STM32F1：HAL_ADC_PollForConversion() | STC8：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） | R04-001-cross-api-porting-battery-S8-5126 |
| 快照 9（电池/充电管理） | STC8：GND（数字/模拟地单点汇接） | STM32F1：ADC_CR1 | STM32F1：HAL_ADC_GetValue() | STC8：充电板发热/不充电（5V 输入不足/过放/保护板触发） | R04-001-cross-api-porting-battery-S9-9720 |
| 快照 10（电池/充电管理） | STC8：RST/RESET（复位） | STM32F1：ADC_CR2 | STM32F1：HAL_ADCEx_Calibration_Start() | STC8：MCU 复位（电池内阻大或稳压跌落） | R04-001-cross-api-porting-battery-S10-9884 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3934mV 938mA NTC 31C 0xF5 0xD5` | 电池电压/电流/NTC 记录模板 | R04-001-V990 |
| V2 | `BAT 4038mV 811mA NTC 39C 0xDA 0x8F` | 电池电压/电流/NTC 记录模板 | R04-001-V092 |
| V3 | `BAT 3311mV 1599mA NTC 49C 0xFE 0x05` | 电池电压/电流/NTC 记录模板 | R04-001-V476 |
| V4 | `BAT 3899mV 1329mA NTC 59C 0x45 0xBC` | 电池电压/电流/NTC 记录模板 | R04-001-V014 |
| V5 | `BAT 3329mV 699mA NTC 55C 0xEB 0x85` | 电池电压/电流/NTC 记录模板 | R04-001-V074 |
| V6 | `BAT 3799mV 655mA NTC 44C 0xCF 0x71` | 电池电压/电流/NTC 记录模板 | R04-001-V007 |
| V7 | `BAT 3855mV 1784mA NTC 45C 0x4B 0x38` | 电池电压/电流/NTC 记录模板 | R04-001-V300 |
| V8 | `BAT 3584mV 865mA NTC 56C 0x8A 0x6B` | 电池电压/电流/NTC 记录模板 | R04-001-V115 |
| V9 | `BAT 3365mV 236mA NTC 28C 0x12 0xC2` | 电池电压/电流/NTC 记录模板 | R04-001-V323 |
| V10 | `BAT 3336mV 568mA NTC 20C 0x1D 0x84` | 电池电压/电流/NTC 记录模板 | R04-001-V886 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- STC-ISP v6.9x 下载与 USB 下载说明

- 口径说明（R04-001-cross-api-porting-battery）：适用 STM32F1 ↔ STC8，主题「欠压与过流保护（迁移与回归）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-api-porting-002.md)
- [上一轮同类速查表 R03](./r03-cross-api-porting-001.md)
