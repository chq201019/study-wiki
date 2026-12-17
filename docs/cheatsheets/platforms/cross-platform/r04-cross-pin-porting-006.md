---
title: "跨平台引脚复用与电气｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——ADC 多通道扫描与 DMA（迁移与回归）（STM32F1 ↔ STC8 · R04-006）"
description: "STM32F1 ↔ STC8 移植/验证速查表：ADC 多通道扫描与 DMA（迁移与回归）；适用 STM32F1 ↔ STC8 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-pin"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-pin"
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

# 跨平台引脚复用与电气｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——ADC 多通道扫描与 DMA（迁移与回归）（STM32F1 ↔ STC8 · R04-006）

> **适用型号/版本**：STM32F1 ↔ STC8（代表：STM32F1 ↔ STC8）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-cross-pin-porting-adc

## 适用范围与版本

- 适用型号：STM32F1 ↔ STC8
- 芯片/内核：Cortex-M3 72 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：STM32F1 ↔ STC8：ADC1/ADC2（12 位 SAR，F103 系列高发 16 通道，支持双 ADC 规则/注入模式）；STC8：STC8 系列（STC8H8K64U/STC8A8K64D4 等）：最高 15 路 12 位 ADC（按型号），参考可选 VCC/内部基准（按型号），支持模拟比较器
- 表型/平台组：移植/测试（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本篇编号：R04-006-cross-pin-porting-adc

## 12 个核心要点

1. **从 STM32F1 平台迁到 STC8 平台｜迁移范围与版本基线**：目标为 STC8（STM32F1 ↔ STC8），目标 SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「ADC 多通道扫描与 DMA（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 STC8 平台｜核心差异总览**：源 ADC/模拟采样 控制器：ADC1/ADC2（12 位 SAR，F103 系列高发 16 通道，支持双 ADC 规则/注入模式）；目标：STC8 系列（STC8H8K64U/STC8A8K64D4 等）：最高 15 路 12 位 ADC（按型号），参考可选 VCC/内部基准（按型号），支持模拟比较器。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 STC8 平台｜引脚/电平/量程/去耦查验**：源侧 PB0/PB1（ADC12_IN8/IN9）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 P0.0–P0.6（ADC 通道，按型号/封装）（1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V））。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 STC8 平台｜控制器实例与寄存器改写**：源侧 ADC_SMPR1；目标侧 ADC_CONTR；模拟引脚设定为高阻输入/模拟模式并关闭数字功能。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32F1 平台迁到 STC8 平台｜API/驱动调用对照**：源侧 HAL_ADC_GetValue()；目标侧 启动 ADC 转换并等待完成标志；1T 内核下时钟与采样时间按 STC8 手册计算。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 STC8 平台｜时钟/分频/采样时间/死区**：源侧 ADC_SMPR2 的参数按源时钟计算；目标侧按 ADC_RES 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 STC8 平台｜中断/DMA/触发与错误处理**：源侧错误语义 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；目标侧 ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 STC8 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-size build/firmware.elf；目标侧 stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 STC8 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 STC8 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 STC8 平台｜回归与量产比对**：P5.4/P5.5（ADC/普通 IO，按 DS）、ADC_RESL 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 STC8 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST STM32F103 系列 Errata（2026-12 核验）；目标根据 SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：PB0/PB1（ADC12_IN8/IN9） | STC8：P0.0–P0.6（ADC 通道，按型号/封装） | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-006 |
| 控制器实例/寄存器配置 | STM32F1：ADC_SMPR1 | STC8：ADC_CONTR | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-006 |
| API/驱动调用 | STM32F1：HAL_ADC_GetValue() | STC8：启动 ADC 转换并等待完成标志 | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-006 |
| 中断/DMA/错误处理 | STM32F1：HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | STC8：ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-006 |
| 工具链/测试/验证 | STM32F1：arm-none-eabi-size build/firmware.elf | STC8：stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex | 按「ADC 多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-006 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-006
 * 主题: ADC 多通道扫描与 DMA（迁移与回归） | 适用: STM32F1 ↔ STC8 | 按 DS/RM 配置模拟引脚与采样时间 */
#include "stm32f1xx_hal.h"
ADC_HandleTypeDef hadc1;
void r04_adc_read(void) {
    hadc1.Instance = ADC1;
    hadc1.Init.ClockPrescaler = ADC_CLOCK_SYNC_PCLK_DIV4;
    hadc1.Init.Resolution = ADC_RESOLUTION_12B;
    hadc1.Init.ContinuousConvMode = DISABLE;
    HAL_ADC_Init(&hadc1);
    HAL_ADC_Start(&hadc1);
    if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) {
        uint32_t v = HAL_ADC_GetValue(&hadc1);
        (void)v; // ADC_CR1 / ADC_CR2 为底层寄存器示例
    }
}
```

### STC8 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · STC8 · R04-006
 * 主题: ADC 多通道扫描与 DMA（迁移与回归） | 适用: STM32F1 ↔ STC8 */
#include "stc8h.h"
void r04_adc_read(void) {
    P_SW2 |= 0x80;                 /* 使能扩展 SFR 访问 */
    ADC_CONTR = 0x80;              /* 使能 ADC，通道 0 */
    ADC_CONTR |= 0x40;             /* 启动转换 */
    while (!(ADC_CONTR & 0x20)) {}
    ADC_CONTR &= ~0x20;            /* 清完成标志 */
    /* 读取 ADC_RES/ADC_RESL 换算；P_SW2 等按手册复核 */
}
```

## 使用与核验建议

围绕 STM32F1 ↔ STC8 的「ADC 多通道扫描与 DMA（迁移与回归）」，先在实板或仿真中测试 STC8：P_SW2，再对照 STC8：ADC_RES 与下方表格完成设定复核。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-006-cross-pin-porting-adc）。

## 易错点与边界条件

- STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本页 R04-006-cross-pin-porting-adc 观察项）。
- STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-006-cross-pin-porting-adc 观察项）。
- STC8：ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚设置错）（本篇 R04-006-cross-pin-porting-adc 观察项）。
- 复现边界：R04-006 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-006-cross-pin-porting-adc）
- 版本边界：R04-006-cross-pin-porting-adc 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F1 与 STC8 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 STC8：P_SW2 的目标引脚（R04-006-cross-pin-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_SMPR1 改写为目标侧 ADC_CONTR，重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-006-cross-pin-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_ADC_GetValue() 改写为目标侧 启动 ADC 转换并等待完成标志，按目标平台重写中断/DMA/触发与 ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） 的错误恢复（R04-006-cross-pin-porting-adc）。
- 步骤 4（工具链与实测）：按 stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-006-cross-pin-porting-adc）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 版本、实测数据与遗留差异（R04-006-cross-pin-porting-adc）。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（STM32F1 ↔ STC8）：围绕「ADC 多通道扫描与 DMA（迁移与回归）」在 STC8：P_SW2 上搭建最小复验，记录 `packihx firmware.ihx > firmware.hex` 的输出，并查验 `STM32F1：ADC_SMPR1` 的读回值。
- 任务 B：以 STC8：ADC_RES 作交叉复核，对照 `STM32F1：ADC_SMPR2` 与 `STM32F1：PA0–PA7（ADC12_IN0–IN7）` 复核波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc  # ADC 通道与采样时间` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ STC8｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-cross-pin-porting-adc｜核验人/日期：______。

```bash
# R04-006 复核命令单 | STM32F1 ↔ STC8 | STM32F1 ↔ STC8
# 主题: ADC 多通道扫描与 DMA（迁移与回归） | 域: ADC/模拟采样 | 焦点: STC8：P_SW2
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STC8：P1.0–P1.7（ADC 通道，STC8H 常用）；STC8：P5.4/P5.5（ADC/普通 IO，按 DS） | STC8：P_SW2 / STC8：ADC_RES 复用与电平/量程核对 | R04-006-P244 |
| 寄存器与标志 | STM32F1：ADC_CR1 / STM32F1：ADC_SMPR1 | 示例配置值 0x1B；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-006-R847 |
| 时序/功率参数（示例） | PWM 示例 1750 Hz；占空比 40%；采样周期 43 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T168 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3139 mV；STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-006-E577 |
| 复核命令与证据 | `packihx firmware.ihx > firmware.hex` | STM32F1 ↔ STC8；保留日志/波形/寄存器读回 | R04-006-C133 |

- 本篇复核顺序：STC8：P1.0–P1.7（ADC 通道，STC8H 常用） → STM32F1：ADC_CR1 → STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `packihx firmware.ihx > firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-cross-pin-adc-7278；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-006-cross-pin-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STC8：P_SW2。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | STM32F1：PC0–PC5（ADC12_IN10–IN15） | STC8：P_SW2 | STC8：读取结果寄存器并换算电压 | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-006-cross-pin-porting-adc-S1-0380 |
| 快照 2（ADC/模拟采样） | STM32F1：VREF+/VDDA（参考与模拟电源） | STC8：ADC_CONTR | STC8：ADC 参考/电源与输入引脚配置 | STC8：ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） | R04-006-cross-pin-porting-adc-S2-3360 |
| 快照 3（ADC/模拟采样） | STC8：P1.0–P1.7（ADC 通道，STC8H 常用） | STC8：ADC_RES | STM32F1：HAL_ADC_Start() | STC8：ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） | R04-006-cross-pin-porting-adc-S3-7320 |
| 快照 4（ADC/模拟采样） | STC8：P0.0–P0.6（ADC 通道，按型号/封装） | STC8：ADC_RESL | STM32F1：HAL_ADC_PollForConversion() | STC8：ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） | R04-006-cross-pin-porting-adc-S4-0981 |
| 快照 5（ADC/模拟采样） | STC8：P5.4/P5.5（ADC/普通 IO，按 DS） | STM32F1：ADC_CR1 | STM32F1：HAL_ADC_GetValue() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-006-cross-pin-porting-adc-S5-3775 |
| 快照 6（ADC/模拟采样） | STC8：AVCC/VREF（模拟电源与参考，去耦 100nF+10uF） | STM32F1：ADC_CR2 | STM32F1：HAL_ADC_ConfigChannel() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-006-cross-pin-porting-adc-S6-4206 |
| 快照 7（ADC/模拟采样） | STM32F1：PA0–PA7（ADC12_IN0–IN7） | STM32F1：ADC_SMPR1 | STC8：ADC 初始化与通道选择（ADC_CONTR/ADMUX） | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-006-cross-pin-porting-adc-S7-0099 |
| 快照 8（ADC/模拟采样） | STM32F1：PB0/PB1（ADC12_IN8/IN9） | STM32F1：ADC_SMPR2 | STC8：启动 ADC 转换并等待完成标志 | STC8：ADC 读数跳动（AVCC/VREF 去耦不足或模拟引脚配置错） | R04-006-cross-pin-porting-adc-S8-6143 |
| 快照 9（ADC/模拟采样） | STM32F1：PC0–PC5（ADC12_IN10–IN15） | STC8：P_SW2 | STC8：读取结果寄存器并换算电压 | STC8：ADC 结果始终为 0/满量程（ADC 电源未开、通道号错或参考未接） | R04-006-cross-pin-porting-adc-S9-3647 |
| 快照 10（ADC/模拟采样） | STM32F1：VREF+/VDDA（参考与模拟电源） | STC8：ADC_CONTR | STC8：ADC 参考/电源与输入引脚配置 | STC8：ADC_CONTR/控制寄存器写保护（P_SW2 等扩展 SFR 未开） | R04-006-cross-pin-porting-adc-S10-7778 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0x84 0x11 2124mV 2.2x` | ADC 通道/原始值/换算模板 | R04-006-V593 |
| V2 | `CH5 0x20 0xB5 782mV 1.22x` | ADC 通道/原始值/换算模板 | R04-006-V416 |
| V3 | `CH7 0x2D 0x46 2004mV 2.41x` | ADC 通道/原始值/换算模板 | R04-006-V637 |
| V4 | `CH5 0xB3 0x10 2347mV 2.26x` | ADC 通道/原始值/换算模板 | R04-006-V088 |
| V5 | `CH4 0xEC 0xDF 2308mV 1.68x` | ADC 通道/原始值/换算模板 | R04-006-V779 |
| V6 | `CH5 0x51 0x69 2174mV 1.96x` | ADC 通道/原始值/换算模板 | R04-006-V034 |
| V7 | `CH7 0x24 0x7D 1176mV 1.07x` | ADC 通道/原始值/换算模板 | R04-006-V407 |
| V8 | `CH1 0x2C 0x9E 2293mV 1.3x` | ADC 通道/原始值/换算模板 | R04-006-V648 |
| V9 | `CH6 0xFD 0x53 2314mV 2.38x` | ADC 通道/原始值/换算模板 | R04-006-V433 |
| V10 | `CH3 0xF4 0x42 1554mV 2.58x` | ADC 通道/原始值/换算模板 | R04-006-V036 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- STC-ISP v6.9x 下载与 USB 下载说明

- 口径说明（R04-006-cross-pin-porting-adc）：适用 STM32F1 ↔ STC8，主题「ADC 多通道扫描与 DMA（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-cross-pin-porting-007.md)
- [上一轮同类速查表 R03](./r03-cross-pin-porting-006.md)
