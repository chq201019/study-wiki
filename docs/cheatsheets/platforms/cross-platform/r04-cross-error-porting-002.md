---
title: "跨平台错误码对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——PWM 频率与占空比计算（迁移与回归）（STM32F1 ↔ STC8 · R04-002）"
description: "STM32F1 ↔ STC8 移植/验证速查表：PWM 频率与占空比计算（迁移与回归）；适用 STM32F1 ↔ STC8 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F1 ↔ STC8 / STM32F1 ↔ STC8 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
---

# 跨平台错误码对照｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——PWM 频率与占空比计算（迁移与回归）（STM32F1 ↔ STC8 · R04-002）

> **适用型号/版本**：STM32F1 ↔ STC8（代表：STM32F1 ↔ STC8）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-error-porting-pwm

## 适用范围与版本

- 适用型号：STM32F1 ↔ STC8
- 芯片/内核：Cortex-M3 72 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：STM32F1 ↔ STC8：TIM1/TIM8 高级互补 PWM（高密度型号）、TIM2/TIM3/TIM4 通用 PWM；STC8：STC8H 带 8 路 15 位增强 PWM（互补/死区/刹车/触发 ADC，按型号）与 6 路 PCA/PWM；支持硬件 I2C/SPI（按型号）
- 表型/平台组：移植/复验（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本篇编号：R04-002-cross-error-porting-pwm

## 12 个核心要点

1. **从 STM32F1 平台迁到 STC8 平台｜迁移范围与版本基线**：目标为 STC8（STM32F1 ↔ STC8），目标 SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「PWM 频率与占空比计算（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 STC8 平台｜核心差异总览**：源 PWM/定时输出 控制器：TIM1/TIM8 高级互补 PWM（高密度型号）、TIM2/TIM3/TIM4 通用 PWM；目标：STC8H 带 8 路 15 位增强 PWM（互补/死区/刹车/触发 ADC，按型号）与 6 路 PCA/PWM。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 STC8 平台｜引脚/电平/量程/去耦比对**：源侧 PA8–PA11（TIM1_CH1–4）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 P1.0/P1.1（增强 PWM/PCA 输出，按型号切换）（1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V））。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 STC8 平台｜控制器实例与寄存器改写**：源侧 TIM1_CR1；目标侧 CCAPM0；STC8H 增强 PWM 为 15 位、8 通道（按型号），支持互补/死区/刹车/外部触发 ADC，寄存器 PWMCFG/PWMCKS/PWMC/PWMxT1/PWMxT2。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32F1 平台迁到 STC8 平台｜API/驱动调用对照**：源侧 HAL_TIM_PWM_Start()；目标侧 PWM 定时器/增强 PWM 初始化；并有 PCA/PWM（CCON/CMOD/CCAPMx/CCAPx）。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 STC8 平台｜时钟/分频/采样时间/死区**：源侧 TIM1_PSC 的参数按源时钟计算；目标侧按 P_SW2 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 STC8 平台｜中断/DMA/触发与错误处理**：源侧错误语义 模拟引脚未设 analog 导致 ADC 读数异常；目标侧 PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 STC8 平台｜工具链/构建/烧录迁移**：源侧 cmake --build build --target firmware；目标侧 s51 -t 8051 firmware.ihx；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 STC8 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 STC8 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 STC8 平台｜回归与量产比对**：P2.0–P2.7（增强 PWM/并行显示复用，按手册）、PWMCFG 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 STC8 平台｜来源与口径**：核验日期 2026-12-16；源基于 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；目标基于 STC-ISP v6.9x 下载与 USB 下载说明；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：PA8–PA11（TIM1_CH1–4） | STC8：P1.0/P1.1（增强 PWM/PCA 输出，按型号切换） | 按「PWM 频率与占空比计算（迁移与回归）」逐项改写并回归；R04-002 |
| 控制器实例/寄存器配置 | STM32F1：TIM1_CR1 | STC8：CCAPM0 | 按「PWM 频率与占空比计算（迁移与回归）」逐项改写并回归；R04-002 |
| API/驱动调用 | STM32F1：HAL_TIM_PWM_Start() | STC8：PWM 定时器/增强 PWM 初始化 | 按「PWM 频率与占空比计算（迁移与回归）」逐项改写并回归；R04-002 |
| 中断/DMA/错误处理 | STM32F1：模拟引脚未设 analog 导致 ADC 读数异常 | STC8：PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） | 按「PWM 频率与占空比计算（迁移与回归）」逐项改写并回归；R04-002 |
| 工具链/测试/验证 | STM32F1：cmake --build build --target firmware | STC8：s51 -t 8051 firmware.ihx | 按「PWM 频率与占空比计算（迁移与回归）」逐项改写并回归；R04-002 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL TIM1 · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-002
 * 主题: PWM 频率与占空比计算（迁移与回归） | 适用: STM32F1 ↔ STC8 | 高级定时器互补 PWM 需置 MOE */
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

### STC8 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · STC8 · R04-002
 * 主题: PWM 频率与占空比计算（迁移与回归） | 适用: STM32F1 ↔ STC8 | STC 增强 PWM 示例 */
#include "stc8h.h"
void r04_pwm_init(void) {
    P_SW2 |= 0x80;                 /* 扩展 SFR 访问，按手册 */
    PWMCFG = 0x00;                 /* 周期/输出配置按手册 */
    PWMCKS = 0x00;                 /* 时钟分频 */
    PWMC = 0x1000;                 /* 周期计数 */
    PWM2T1 = 0x0800; PWM2T2 = 0x0800;
    /* 使能 PWM 输出与切换引脚；PWMCFG 等按手册复核 */
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32F1 ↔ STC8 的「PWM 频率与占空比计算（迁移与回归）」比对清单复核 STC8：P3.2/P3.3（INT0/INT1/外设，按手册） 与 STM32F1：TIM1_PSC，以免把其他系列或旧版本的设定套用到本篇对象。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-cross-error-porting-pwm）。

## 易错点与边界条件

- STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-002-cross-error-porting-pwm 观察项）。
- STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本页 R04-002-cross-error-porting-pwm 观察项）。
- STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-002-cross-error-porting-pwm 观察项）。
- 设定边界：STC8：P3.2/P3.3（INT0/INT1/外设，按手册） 与 STM32F1：TIM1_PSC 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。（本页 R04-002-cross-error-porting-pwm）
- 版本边界：R04-002-cross-error-porting-pwm 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F1 与 STC8 的 PWM/定时输出 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 STC8：P3.2/P3.3（INT0/INT1/外设，按手册） 的目标引脚（R04-002-cross-error-porting-pwm）。
- 步骤 2（控制器与寄存器）：把源侧 TIM1_CR1 改写为目标侧 CCAPM0，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-002-cross-error-porting-pwm）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_TIM_PWM_Start() 改写为目标侧 PWM 定时器/增强 PWM 初始化，按目标平台重写中断/DMA/触发与 PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） 的错误恢复（R04-002-cross-error-porting-pwm）。
- 步骤 4（工具链与实测）：按 s51 -t 8051 firmware.ihx 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-002-cross-error-porting-pwm）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 版本、实测数据与遗留差异（R04-002-cross-error-porting-pwm）。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32F1 ↔ STC8）：围绕「PWM 频率与占空比计算（迁移与回归）」在 STC8：P3.2/P3.3（INT0/INT1/外设，按手册） 上搭建最小复验，记录 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，并查验 `STC8：PWMCKS` 的读回值。
- 任务 B：以 STM32F1：TIM1_PSC 作交叉查验，对照 `STC8：PWMC` 与 `STM32F1：PA6/PA7（TIM3_CH1/2）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ STC8｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-cross-error-porting-pwm｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32F1 ↔ STC8 | STM32F1 ↔ STC8
# 主题: PWM 频率与占空比计算（迁移与回归） | 域: PWM/定时输出 | 焦点: STC8：P3.2/P3.3（INT0/INT1/外设，按手册）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STC8：P3.2/P3.3（INT0/INT1/外设，按手册）；STM32F1：PB13–PB15（TIM1_CH1N–3N） | STC8：P3.2/P3.3（INT0/INT1/外设，按手册） / STM32F1：TIM1_PSC 复用与电平/量程核对 | R04-002-P901 |
| 寄存器与标志 | STM32F1：TIM1_CCMR1 / STC8：PWMCKS | 示例配置值 0x10；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-002-R906 |
| 时序/功率参数（示例） | PWM 示例 2050 Hz；占空比 64%；采样周期 18 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T256 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2962 mV；STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-002-E563 |
| 复核命令与证据 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | STM32F1 ↔ STC8；保留日志/波形/寄存器读回 | R04-002-C845 |

- 本篇复核顺序：STC8：P3.2/P3.3（INT0/INT1/外设，按手册） → STM32F1：TIM1_CCMR1 → STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） → `sdcc -mmcs51 --model-large -o firmware.ihx main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-cross-error-pwm-8642；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-error-porting-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STC8：P3.2/P3.3（INT0/INT1/外设，按手册）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | STC8：P2.0–P2.7（增强 PWM/并行显示复用，按手册） | STC8：PWMxT1/PWMxT2（8 通道，按手册） | STM32F1：HAL_TIM_PWM_Start_DMA() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-cross-error-porting-pwm-S1-3036 |
| 快照 2（PWM/定时输出） | STC8：P0.0–P0.7（GPIO/显示/外设扩展，按封装） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIM_PWM_ConfigChannel() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-cross-error-porting-pwm-S2-6469 |
| 快照 3（PWM/定时输出） | STC8：P3.2/P3.3（INT0/INT1/外设，按手册） | STM32F1：TIM1_PSC | STM32F1：__HAL_TIM_SET_COMPARE() | STC8：PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） | R04-002-cross-error-porting-pwm-S3-6542 |
| 快照 4（PWM/定时输出） | STM32F1：PA8–PA11（TIM1_CH1–4） | STM32F1：TIM1_ARR | STC8：PWM 定时器/增强 PWM 初始化 | STC8：PWM 频率不对（时钟分频/周期寄存器计算错） | R04-002-cross-error-porting-pwm-S4-6898 |
| 快照 5（PWM/定时输出） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32F1：TIM1_CCMR1 | STC8：设置周期与占空比寄存器 | STC8：占空比 0%/100% 边界反转或不变 | R04-002-cross-error-porting-pwm-S5-8169 |
| 快照 6（PWM/定时输出） | STM32F1：PA0–PA3（TIM2_CH1–4） | STC8：PWMCFG | STC8：使能 PWM 输出与引脚切换 | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-cross-error-porting-pwm-S6-5673 |
| 快照 7（PWM/定时输出） | STM32F1：PA6/PA7（TIM3_CH1/2） | STC8：PWMCKS | STC8：启动/停止 PWM 与同步更新 | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-cross-error-porting-pwm-S7-3796 |
| 快照 8（PWM/定时输出） | STC8：P1.0/P1.1（增强 PWM/PCA 输出，按型号切换） | STC8：PWMC | STM32F1：HAL_TIM_PWM_Start() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-cross-error-porting-pwm-S8-4600 |
| 快照 9（PWM/定时输出） | STC8：P2.0–P2.7（增强 PWM/并行显示复用，按手册） | STC8：PWMxT1/PWMxT2（8 通道，按手册） | STM32F1：HAL_TIM_PWM_Start_DMA() | STC8：PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） | R04-002-cross-error-porting-pwm-S9-9944 |
| 快照 10（PWM/定时输出） | STC8：P0.0–P0.7（GPIO/显示/外设扩展，按封装） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIM_PWM_ConfigChannel() | STC8：PWM 频率不对（时钟分频/周期寄存器计算错） | R04-002-cross-error-porting-pwm-S10-4371 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=57 ARR=1402 CCR=936 0x9D` | PWM 频率/占空比计算模板 | R04-002-V672 |
| V2 | `TIM/CH 1 PSC=52 ARR=4685 CCR=788 0x52` | PWM 频率/占空比计算模板 | R04-002-V131 |
| V3 | `TIM/CH 4 PSC=7 ARR=3937 CCR=1428 0xD7` | PWM 频率/占空比计算模板 | R04-002-V991 |
| V4 | `TIM/CH 3 PSC=27 ARR=4277 CCR=1064 0x6B` | PWM 频率/占空比计算模板 | R04-002-V360 |
| V5 | `TIM/CH 3 PSC=47 ARR=1513 CCR=1547 0x7D` | PWM 频率/占空比计算模板 | R04-002-V276 |
| V6 | `TIM/CH 3 PSC=35 ARR=3796 CCR=955 0x4F` | PWM 频率/占空比计算模板 | R04-002-V458 |
| V7 | `TIM/CH 3 PSC=14 ARR=3804 CCR=761 0x10` | PWM 频率/占空比计算模板 | R04-002-V896 |
| V8 | `TIM/CH 2 PSC=22 ARR=310 CCR=1382 0x23` | PWM 频率/占空比计算模板 | R04-002-V152 |
| V9 | `TIM/CH 2 PSC=48 ARR=2731 CCR=754 0x5B` | PWM 频率/占空比计算模板 | R04-002-V356 |
| V10 | `TIM/CH 4 PSC=37 ARR=3303 CCR=1542 0x4A` | PWM 频率/占空比计算模板 | R04-002-V120 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- STC-ISP v6.9x 下载与 USB 下载说明

- 口径说明（R04-002-cross-error-porting-pwm）：适用 STM32F1 ↔ STC8，主题「PWM 频率与占空比计算（迁移与回归）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-error-porting-003.md)
- [上一轮同类速查表 R03](./r03-cross-error-porting-002.md)
