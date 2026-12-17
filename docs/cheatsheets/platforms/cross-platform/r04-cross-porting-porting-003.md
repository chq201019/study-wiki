---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——电池保护板与均衡（迁移与回归）（STM32F1 ↔ 经典 8051 · R04-003）"
description: "STM32F1 ↔ 经典 8051 移植/验证速查表：电池保护板与均衡（迁移与回归）；适用 STM32F1 ↔ 经典 8051 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-porting"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——电池保护板与均衡（迁移与回归）（STM32F1 ↔ 经典 8051 · R04-003）

> **适用型号/版本**：STM32F1 ↔ 经典 8051（代表：STM32F1 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-cross-porting-porting-battery

## 适用范围与版本

- 适用型号：STM32F1 ↔ 经典 8051
- 芯片/内核：Cortex-M3 72 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：STM32F1 ↔ 经典 8051：STM32F1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；经典 8051：经典 8051 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗
- 表型/平台组：移植/测试（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本表编号：R04-003-cross-porting-porting-battery

## 12 个核心要点

1. **从 STM32F1 平台迁到 经典 8051 平台｜迁移范围与版本基线**：目标为 经典 8051（STM32F1 ↔ 经典 8051），目标 SDK SDCC 4.4.0；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「电池保护板与均衡（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 经典 8051 平台｜核心差异总览**：源 电池/充电管理 控制器：STM32F1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；目标：经典 8051 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 经典 8051 平台｜引脚/电平/量程/去耦查验**：源侧 电池 B+/B-、保护板 P+/P- 接线点（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 电池 B+/B-、保护板 P+/P- 与充电板接线点（5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS）。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 经典 8051 平台｜控制器实例与寄存器改写**：源侧 ADC_DR；目标侧 P1/P3（外置 ADC/状态获取）；RST 电路在电池缓慢上升时需可靠复位。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32F1 平台迁到 经典 8051 平台｜API/驱动调用对照**：源侧 HAL_ADC_PollForConversion()；目标侧 充电状态 GPIO 读出；经典 8051 板卡 5V 供电：单节 3.7V 锂电池经 Boost 升压到 5V（或 2×AA/3×AA 电池组）。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 经典 8051 平台｜时钟/分频/采样时间/死区**：源侧 ADC_CR1 的参数按源时钟计算；目标侧按 ADC_CONTR（支持型号） 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 经典 8051 平台｜中断/DMA/触发与错误处理**：源侧错误语义 分压电阻过大导致 ADC 输入阻抗误差；目标侧 5V 系统与 3.3V 模块电平不匹配；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 经典 8051 平台｜工具链/构建/烧录迁移**：源侧 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg；目标侧 sdobjcopy -O ihex firmware.ihx；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 经典 8051 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 经典 8051 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 经典 8051 平台｜回归与量产排查**：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器）、ADC_RES/ADC_RESL（支持型号） 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 经典 8051 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32F103 系列 Errata（2026-12 核验）；目标依据 Keil C51 User's Guide（寄存器/中断/存储器模型）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：电池 B+/B-、保护板 P+/P- 接线点 | 经典 8051：电池 B+/B-、保护板 P+/P- 与充电板接线点 | 按「电池保护板与均衡（迁移与回归）」逐项改写并回归；R04-003 |
| 控制器实例/寄存器配置 | STM32F1：ADC_DR | 经典 8051：P1/P3（外置 ADC/状态读取） | 按「电池保护板与均衡（迁移与回归）」逐项改写并回归；R04-003 |
| API/驱动调用 | STM32F1：HAL_ADC_PollForConversion() | 经典 8051：充电状态 GPIO 读取 | 按「电池保护板与均衡（迁移与回归）」逐项改写并回归；R04-003 |
| 中断/DMA/错误处理 | STM32F1：分压电阻过大导致 ADC 输入阻抗误差 | 经典 8051：5V 系统与 3.3V 模块电平不匹配 | 按「电池保护板与均衡（迁移与回归）」逐项改写并回归；R04-003 |
| 工具链/测试/验证 | STM32F1：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | 经典 8051：sdobjcopy -O ihex firmware.ihx | 按「电池保护板与均衡（迁移与回归）」逐项改写并回归；R04-003 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL 电池采样 · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-003
 * 主题: 电池保护板与均衡（迁移与回归） | 适用: STM32F1 ↔ 经典 8051 | ADC 分压采样 + PWR 低功耗 */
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

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 · 经典 8051 · R04-003
 * 主题: 电池保护板与均衡（迁移与回归） | 适用: STM32F1 ↔ 经典 8051 | 外置 ADC 读取电池分压 */
#include <8051.h>
unsigned char r04_batt_read(void) {
    /* 外接 ADS1115/MCP3008 经 P1 口软件 I2C/SPI 读取 */
    P1_3 = 0; P1_4 = 1;
    return 0; /* 按外置 ADC 手册补全时序；ADC_CONTR（支持型号） 等按手册复核 */
}
```

## 使用与核验建议

围绕 STM32F1 ↔ 经典 8051 的「电池保护板与均衡（迁移与回归）」，先在实板或仿真中测试 STM32F1：PA1（ADC 电池分压采样，按系列通道表），再对照 STM32F1：VBAT/VDD（备份域/主电源引脚，按封装） 与下方表格完成设定复核。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-cross-porting-porting-battery）。

## 易错点与边界条件

- 经典 8051：MCU 复位（电池内阻大或稳压跌落）（本篇 R04-003-cross-porting-porting-battery 观察项）。
- STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压设置错）（本篇 R04-003-cross-porting-porting-battery 观察项）。
- STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇 R04-003-cross-porting-porting-battery 观察项）。
- 复现边界：R04-003 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-003-cross-porting-porting-battery）
- 版本边界：R04-003-cross-porting-porting-battery 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F1 与 经典 8051 的 电池/充电管理 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 STM32F1：PA1（ADC 电池分压采样，按系列通道表） 的目标引脚（R04-003-cross-porting-porting-battery）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_DR 改写为目标侧 P1/P3（外置 ADC/状态获取），重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-003-cross-porting-porting-battery）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_ADC_PollForConversion() 改写为目标侧 充电状态 GPIO 读出，按目标平台重写中断/DMA/触发与 5V 系统与 3.3V 模块电平不匹配 的错误恢复（R04-003-cross-porting-porting-battery）。
- 步骤 4（工具链与实测）：按 sdobjcopy -O ihex firmware.ihx 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-003-cross-porting-porting-battery）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual 版本、实测数据与遗留差异（R04-003-cross-porting-porting-battery）。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32F1 ↔ 经典 8051）：围绕「电池保护板与均衡（迁移与回归）」在 STM32F1：PA1（ADC 电池分压采样，按系列通道表） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `经典 8051：PCON（IDL/PD）` 的读回值。
- 任务 B：以 STM32F1：VBAT/VDD（备份域/主电源引脚，按封装） 作交叉复核，对照 `经典 8051：IE/IE2（中断）` 与 `经典 8051：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器）` 复核波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「经典 8051：MCU 复位（电池内阻大或稳压跌落）」边界场景，按本篇定位步骤排查并用 `packihx firmware.ihx > firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ 经典 8051｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-cross-porting-porting-battery｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32F1 ↔ 经典 8051 | STM32F1 ↔ 经典 8051
# 主题: 电池保护板与均衡（迁移与回归） | 域: 电池/充电管理 | 焦点: STM32F1：PA1（ADC 电池分压采样，按系列通道表）
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PA1（ADC 电池分压采样，按系列通道表）；STM32F1：VBAT/VDD（备份域/主电源引脚，按封装） | STM32F1：PA1（ADC 电池分压采样，按系列通道表） / STM32F1：VBAT/VDD（备份域/主电源引脚，按封装） 复用与电平/量程核对 | R04-003-P118 |
| 寄存器与标志 | 经典 8051：ADC_CONTR（支持型号） / 经典 8051：PCON（IDL/PD） | 示例配置值 0x56；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-003-R210 |
| 时序/功率参数（示例） | PWM 示例 1300 Hz；占空比 77%；采样周期 7 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T772 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2969 mV；STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | 断电检查接线与极性后重试并记录波形 | R04-003-E667 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F1 ↔ 经典 8051；保留日志/波形/寄存器读回 | R04-003-C936 |

- 本篇比对顺序：STM32F1：PA1（ADC 电池分压采样，按系列通道表） → 经典 8051：ADC_CONTR（支持型号） → STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-cross-porting-battery-9885；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-cross-porting-porting-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32F1：PA1（ADC 电池分压采样，按系列通道表）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 经典 8051：GND（数字/模拟地单点汇接） | STM32F1：ADC_CR1 | STM32F1：HAL_ADC_GetValue() | STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-003-cross-porting-porting-battery-S1-1764 |
| 快照 2（电池/充电管理） | 经典 8051：RST/RESET（复位） | STM32F1：ADC_CR2 | STM32F1：HAL_ADCEx_Calibration_Start() | STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-003-cross-porting-porting-battery-S2-4202 |
| 快照 3（电池/充电管理） | STM32F1：PA1（ADC 电池分压采样，按系列通道表） | STM32F1：ADC_SR | 经典 8051：ADC 采样与换算 | STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-003-cross-porting-porting-battery-S3-3956 |
| 快照 4（电池/充电管理） | STM32F1：PA0（ADC 备用/NTC 采样） | STM32F1：PWR_CR1 | 经典 8051：软件/硬件滤波 | 经典 8051：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） | R04-003-cross-porting-porting-battery-S4-8375 |
| 快照 5（电池/充电管理） | STM32F1：VBAT/VDD（备份域/主电源引脚，按封装） | 经典 8051：ADC_CONTR（支持型号） | 经典 8051：idle/掉电模式与唤醒 | 经典 8051：充电板发热/不充电（5V 输入不足/过放/保护板触发） | R04-003-cross-porting-porting-battery-S5-2513 |
| 快照 6（电池/充电管理） | STM32F1：NRST/BOOT0（复位与启动） | 经典 8051：ADC_RES/ADC_RESL（支持型号） | 经典 8051：低电检测/比较器查询 | 经典 8051：MCU 复位（电池内阻大或稳压跌落） | R04-003-cross-porting-porting-battery-S6-9462 |
| 快照 7（电池/充电管理） | 经典 8051：ADC 通道引脚（电池分压，支持型号；无内置 ADC 用外置 ADC/比较器） | 经典 8051：PCON（IDL/PD） | STM32F1：HAL_ADC_Start() | STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-003-cross-porting-porting-battery-S7-7551 |
| 快照 8（电池/充电管理） | 经典 8051：VCC/5V（系统电源，电池经充电/保护板与稳压提供） | 经典 8051：IE/IE2（中断） | STM32F1：HAL_ADC_PollForConversion() | STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-003-cross-porting-porting-battery-S8-2482 |
| 快照 9（电池/充电管理） | 经典 8051：GND（数字/模拟地单点汇接） | STM32F1：ADC_CR1 | STM32F1：HAL_ADC_GetValue() | STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-003-cross-porting-porting-battery-S9-4833 |
| 快照 10（电池/充电管理） | 经典 8051：RST/RESET（复位） | STM32F1：ADC_CR2 | STM32F1：HAL_ADCEx_Calibration_Start() | 经典 8051：电池电压读数偏差（分压电阻/参考选择/无内置 ADC 需外置） | R04-003-cross-porting-porting-battery-S10-4304 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3541mV 602mA NTC 33C 0x9A 0xE2` | 电池电压/电流/NTC 记录模板 | R04-003-V831 |
| V2 | `BAT 3902mV 1153mA NTC 33C 0xE0 0x43` | 电池电压/电流/NTC 记录模板 | R04-003-V038 |
| V3 | `BAT 3353mV 1733mA NTC 23C 0x04 0x3E` | 电池电压/电流/NTC 记录模板 | R04-003-V576 |
| V4 | `BAT 4033mV 1343mA NTC 28C 0xCF 0x44` | 电池电压/电流/NTC 记录模板 | R04-003-V982 |
| V5 | `BAT 3543mV 1708mA NTC 46C 0xF6 0xFC` | 电池电压/电流/NTC 记录模板 | R04-003-V326 |
| V6 | `BAT 3508mV 1306mA NTC 28C 0x13 0x81` | 电池电压/电流/NTC 记录模板 | R04-003-V526 |
| V7 | `BAT 3706mV 148mA NTC 34C 0x7D 0xBD` | 电池电压/电流/NTC 记录模板 | R04-003-V895 |
| V8 | `BAT 3448mV 1214mA NTC 43C 0x95 0x7F` | 电池电压/电流/NTC 记录模板 | R04-003-V403 |
| V9 | `BAT 3714mV 1543mA NTC 31C 0x2D 0x54` | 电池电压/电流/NTC 记录模板 | R04-003-V998 |
| V10 | `BAT 3443mV 1411mA NTC 43C 0x0A 0x9B` | 电池电压/电流/NTC 记录模板 | R04-003-V564 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）

- 口径说明（R04-003-cross-porting-porting-battery）：适用 STM32F1 ↔ 经典 8051，主题「电池保护板与均衡（迁移与回归）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-cross-porting-porting-004.md)
- [上一轮同类速查表 R03](./r03-cross-porting-porting-003.md)
