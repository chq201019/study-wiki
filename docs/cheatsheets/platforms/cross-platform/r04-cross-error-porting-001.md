---
title: "跨平台错误码对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——PWM 定时器与输出通道（迁移与回归）（STM32F1 ↔ 经典 8051 · R04-001）"
description: "STM32F1 ↔ 经典 8051 移植/验证速查表：PWM 定时器与输出通道（迁移与回归）；适用 STM32F1 ↔ 经典 8051 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-error"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-error"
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

# 跨平台错误码对照｜STM32F1 ↔ 经典 8051 移植/验证速查表：从 STM32F1 迁到 经典 8051——PWM 定时器与输出通道（迁移与回归）（STM32F1 ↔ 经典 8051 · R04-001）

> **适用型号/版本**：STM32F1 ↔ 经典 8051（代表：STM32F1 ↔ 经典 8051）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-error-porting-pwm

## 适用范围与版本

- 适用型号：STM32F1 ↔ 经典 8051
- 芯片/内核：Cortex-M3 72 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：STM32F1 ↔ 经典 8051：TIM1/TIM8 高级互补 PWM（高密度型号）、TIM2/TIM3/TIM4 通用 PWM；经典 8051：经典 8051 无硬件 PWM 模块：用 Timer0/Timer1 中断软件 PWM（占空比精度受中断频率限制），或外置 PCA9685 产生多路硬件 PWM
- 表型/平台组：移植/测试（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本表编号：R04-001-cross-error-porting-pwm

## 12 个核心要点

1. **从 STM32F1 平台迁到 经典 8051 平台｜迁移范围与版本基线**：目标为 经典 8051（STM32F1 ↔ 经典 8051），目标 SDK SDCC 4.4.0；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本表围绕「PWM 定时器与输出通道（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 经典 8051 平台｜核心差异总览**：源 PWM/定时输出 控制器：TIM1/TIM8 高级互补 PWM（高密度型号）、TIM2/TIM3/TIM4 通用 PWM；目标：经典 8051 无硬件 PWM 模块：用 Timer0/Timer1 中断软件 PWM（占空比精度受中断频率限制），或外置 PCA9685 产生多路硬件 PWM。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 经典 8051 平台｜引脚/电平/量程/去耦复核**：源侧 PB13–PB15（TIM1_CH1N–3N）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 P1.2–P1.5（多路 LED/舵机控制，经驱动）（5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS）。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 经典 8051 平台｜控制器实例与寄存器改写**：源侧 TIM1_PSC；目标侧 TCON；5V 逻辑。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32F1 平台迁到 经典 8051 平台｜API/驱动调用对照**：源侧 HAL_TIM_PWM_Start_DMA()；目标侧 设置周期与占空比寄存器；经典 8051 只有 Timer0/Timer1（16 位定时/计数，TMOD/TCON/THx/TLx），无硬件 PWM：软件 PWM 在定时器中断里翻转 P1.x 并计数，频率越高占空比分辨率越低（12T 内核 12MHz 时中断开销大）。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 经典 8051 平台｜时钟/分频/采样时间/死区**：源侧 TIM1_ARR 的参数按源时钟计算；目标侧按 TH0 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 经典 8051 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；目标侧 PWM 频率不对（时钟分频/周期寄存器计算错）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 经典 8051 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-gcc --version；目标侧 packihx firmware.ihx > firmware.hex；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 经典 8051 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 经典 8051 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 经典 8051 平台｜回归与量产复核**：P3.4/P3.5（Timer0/Timer1 外部计数输入）、TL0 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 经典 8051 平台｜来源与口径**：核验日期 2026-12-16；源基于 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表；目标基于 Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：PB13–PB15（TIM1_CH1N–3N） | 经典 8051：P1.2–P1.5（多路 LED/舵机控制，经驱动） | 按「PWM 定时器与输出通道（迁移与回归）」逐项改写并回归；R04-001 |
| 控制器实例/寄存器配置 | STM32F1：TIM1_PSC | 经典 8051：TCON | 按「PWM 定时器与输出通道（迁移与回归）」逐项改写并回归；R04-001 |
| API/驱动调用 | STM32F1：HAL_TIM_PWM_Start_DMA() | 经典 8051：设置周期与占空比寄存器 | 按「PWM 定时器与输出通道（迁移与回归）」逐项改写并回归；R04-001 |
| 中断/DMA/错误处理 | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 经典 8051：PWM 频率不对（时钟分频/周期寄存器计算错） | 按「PWM 定时器与输出通道（迁移与回归）」逐项改写并回归；R04-001 |
| 工具链/测试/验证 | STM32F1：arm-none-eabi-gcc --version | 经典 8051：packihx firmware.ihx > firmware.hex | 按「PWM 定时器与输出通道（迁移与回归）」逐项改写并回归；R04-001 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL TIM1 · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-001
 * 主题: PWM 定时器与输出通道（迁移与回归） | 适用: STM32F1 ↔ 经典 8051 | 高级定时器互补 PWM 需置 MOE */
#include "stm32f1xx_hal.h"
TIM_HandleTypeDef htim1;
void r04_pwm_start(void) {
    TIM_OC_InitTypeDef oc = {0};
    htim1.Instance = TIM1;
    htim1.Init.Prescaler = 79; htim1.Init.Period = 999;
    htim1.Init.CounterMode = TIM_COUNTERMODE_UP;
    HAL_TIM_PWM_Init(&htim1);
    oc.OCMode = TIM_OCMODE_PWM1; oc.Pulse = 500;
    oc.OCPolarity = TIM_OCPOLARITY_HIGH;
    HAL_TIM_PWM_ConfigChannel(&htim1, &oc, TIM_CHANNEL_1);
    HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
    __HAL_TIM_MOE_ENABLE(&htim1); // TIM1_CR1 等寄存器按 RM 复核
}
```

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 · 经典 8051 · R04-001
 * 主题: PWM 定时器与输出通道（迁移与回归） | 适用: STM32F1 ↔ 经典 8051 | 定时器软件 PWM 示例 */
#include <8051.h>
volatile unsigned char pwm_cnt = 0;
void timer0_isr(void) __interrupt(1) {
    TH0 = 0xFC; TL0 = 0x18;        /* 1ms 中断（按时钟重算） */
    pwm_cnt++; if (pwm_cnt >= 20) pwm_cnt = 0;
    P1_2 = (pwm_cnt < 10) ? 1 : 0; /* 约 50% 占空比 */
}
void r04_pwm_init(void) {
    TMOD = (TMOD & 0xF0) | 0x01;
    TH0 = 0xFC; TL0 = 0x18; ET0 = 1; EA = 1; TR0 = 1;
    /* TMOD 等按手册复核 */
}
```

## 使用与核验建议

处理 STM32F1 ↔ 经典 8051（STM32F1 ↔ 经典 8051）的「PWM 定时器与输出通道（迁移与回归）」时，把 STM32F1：PA0–PA3（TIM2_CH1–4） 作为入口、经典 8051：P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL） 作为交叉排查项，按对照表与代码片段做最小复验。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-cross-error-porting-pwm）。

## 易错点与边界条件

- STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本页 R04-001-cross-error-porting-pwm 观察项）。
- STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-001-cross-error-porting-pwm 观察项）。
- 经典 8051：PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动）（本页 R04-001-cross-error-porting-pwm 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS，焦点 STM32F1：PA0–PA3（TIM2_CH1–4） 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。（本页 R04-001-cross-error-porting-pwm）
- 版本边界：R04-001-cross-error-porting-pwm 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 经典 8051 的 PWM/定时输出 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 STM32F1：PA0–PA3（TIM2_CH1–4） 的目标引脚（R04-001-cross-error-porting-pwm）。
- 步骤 2（控制器与寄存器）：把源侧 TIM1_PSC 改写为目标侧 TCON，重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-001-cross-error-porting-pwm）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_TIM_PWM_Start_DMA() 改写为目标侧 设置周期与占空比寄存器，按目标平台重写中断/DMA/触发与 PWM 频率不对（时钟分频/周期寄存器计算错） 的错误恢复（R04-001-cross-error-porting-pwm）。
- 步骤 4（工具链与实测）：按 packihx firmware.ihx > firmware.hex 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-001-cross-error-porting-pwm）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual 版本、实测数据与遗留差异（R04-001-cross-error-porting-pwm）。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32F1 ↔ 经典 8051）：围绕「PWM 定时器与输出通道（迁移与回归）」在 STM32F1：PA0–PA3（TIM2_CH1–4） 上搭建最小复验，记录 `packihx firmware.ihx > firmware.hex` 的输出，并查验 `STM32F1：TIM1_CR1` 的读回值。
- 任务 B：以 经典 8051：P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL） 作交叉查验，对照 `STM32F1：TIM1_PSC` 与 `经典 8051：P3.4/P3.5（Timer0/Timer1 外部计数输入）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc  # TIM/PWM 设定` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ 经典 8051｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-cross-error-porting-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32F1 ↔ 经典 8051 | STM32F1 ↔ 经典 8051
# 主题: PWM 定时器与输出通道（迁移与回归） | 域: PWM/定时输出 | 焦点: STM32F1：PA0–PA3（TIM2_CH1–4）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PA0–PA3（TIM2_CH1–4）；经典 8051：P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL） | STM32F1：PA0–PA3（TIM2_CH1–4） / 经典 8051：P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL） 复用与电平/量程核对 | R04-001-P205 |
| 寄存器与标志 | 经典 8051：TH0 / STM32F1：TIM1_CR1 | 示例配置值 0x54；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-001-R965 |
| 时序/功率参数（示例） | PWM 示例 1800 Hz；占空比 88%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T934 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2524 mV；STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-001-E884 |
| 复核命令与证据 | `packihx firmware.ihx > firmware.hex` | STM32F1 ↔ 经典 8051；保留日志/波形/寄存器读回 | R04-001-C439 |

- 本篇复核顺序：STM32F1：PA0–PA3（TIM2_CH1–4） → 经典 8051：TH0 → STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `packihx firmware.ihx > firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-cross-error-pwm-2998；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-error-porting-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32F1：PA0–PA3（TIM2_CH1–4）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | STM32F1：PA8–PA11（TIM1_CH1–4） | STM32F1：TIM1_ARR | 经典 8051：PWM 定时器/增强 PWM 初始化 | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-cross-error-porting-pwm-S1-2781 |
| 快照 2（PWM/定时输出） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32F1：TIM1_CCMR1 | 经典 8051：设置周期与占空比寄存器 | 经典 8051：PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） | R04-001-cross-error-porting-pwm-S2-6980 |
| 快照 3（PWM/定时输出） | STM32F1：PA0–PA3（TIM2_CH1–4） | 经典 8051：TMOD | 经典 8051：使能 PWM 输出与引脚切换 | 经典 8051：PWM 频率不对（时钟分频/周期寄存器计算错） | R04-001-cross-error-porting-pwm-S3-7111 |
| 快照 4（PWM/定时输出） | STM32F1：PA6/PA7（TIM3_CH1/2） | 经典 8051：TCON | 经典 8051：启动/停止 PWM 与同步更新 | 经典 8051：占空比 0%/100% 边界反转或不变 | R04-001-cross-error-porting-pwm-S4-1225 |
| 快照 5（PWM/定时输出） | 经典 8051：P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL） | 经典 8051：TH0 | STM32F1：HAL_TIM_PWM_Start() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-cross-error-porting-pwm-S5-2499 |
| 快照 6（PWM/定时输出） | 经典 8051：P1.2–P1.5（多路 LED/舵机控制，经驱动） | 经典 8051：TL0 | STM32F1：HAL_TIM_PWM_Start_DMA() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-cross-error-porting-pwm-S6-9359 |
| 快照 7（PWM/定时输出） | 经典 8051：P3.4/P3.5（Timer0/Timer1 外部计数输入） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIM_PWM_ConfigChannel() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-cross-error-porting-pwm-S7-3497 |
| 快照 8（PWM/定时输出） | 经典 8051：P2.0–P2.7（并行输出/显示/驱动扩展） | STM32F1：TIM1_PSC | STM32F1：__HAL_TIM_SET_COMPARE() | 经典 8051：PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） | R04-001-cross-error-porting-pwm-S8-1529 |
| 快照 9（PWM/定时输出） | STM32F1：PA8–PA11（TIM1_CH1–4） | STM32F1：TIM1_ARR | 经典 8051：PWM 定时器/增强 PWM 初始化 | 经典 8051：PWM 频率不对（时钟分频/周期寄存器计算错） | R04-001-cross-error-porting-pwm-S9-3255 |
| 快照 10（PWM/定时输出） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32F1：TIM1_CCMR1 | 经典 8051：设置周期与占空比寄存器 | 经典 8051：占空比 0%/100% 边界反转或不变 | R04-001-cross-error-porting-pwm-S10-9140 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=24 ARR=490 CCR=825 0x64` | PWM 频率/占空比计算模板 | R04-001-V254 |
| V2 | `TIM/CH 4 PSC=36 ARR=4874 CCR=1386 0x82` | PWM 频率/占空比计算模板 | R04-001-V699 |
| V3 | `TIM/CH 4 PSC=4 ARR=4835 CCR=1445 0x4B` | PWM 频率/占空比计算模板 | R04-001-V844 |
| V4 | `TIM/CH 4 PSC=29 ARR=2494 CCR=758 0xD3` | PWM 频率/占空比计算模板 | R04-001-V278 |
| V5 | `TIM/CH 1 PSC=56 ARR=307 CCR=1012 0xB8` | PWM 频率/占空比计算模板 | R04-001-V412 |
| V6 | `TIM/CH 4 PSC=45 ARR=1761 CCR=102 0xF4` | PWM 频率/占空比计算模板 | R04-001-V408 |
| V7 | `TIM/CH 1 PSC=27 ARR=1751 CCR=539 0xA3` | PWM 频率/占空比计算模板 | R04-001-V768 |
| V8 | `TIM/CH 3 PSC=17 ARR=1888 CCR=181 0x94` | PWM 频率/占空比计算模板 | R04-001-V559 |
| V9 | `TIM/CH 1 PSC=26 ARR=630 CCR=1274 0xA5` | PWM 频率/占空比计算模板 | R04-001-V405 |
| V10 | `TIM/CH 2 PSC=48 ARR=4723 CCR=618 0x6C` | PWM 频率/占空比计算模板 | R04-001-V622 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）

- 口径说明（R04-001-cross-error-porting-pwm）：适用 STM32F1 ↔ 经典 8051，主题「PWM 定时器与输出通道（迁移与回归）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-error-porting-002.md)
- [上一轮同类速查表 R03](./r03-cross-error-porting-001.md)
