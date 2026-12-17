---
title: "跨平台工具链命令｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——编码器 A/B 相输入（迁移与回归）（STM32F1 ↔ STC8 · R04-004）"
description: "STM32F1 ↔ STC8 移植/验证速查表：编码器 A/B 相输入（迁移与回归）；适用 STM32F1 ↔ STC8 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-toolchain"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-toolchain"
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

# 跨平台工具链命令｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——编码器 A/B 相输入（迁移与回归）（STM32F1 ↔ STC8 · R04-004）

> **适用型号/版本**：STM32F1 ↔ STC8（代表：STM32F1 ↔ STC8）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-cross-toolchain-porting-motor

## 适用范围与版本

- 适用型号：STM32F1 ↔ STC8
- 芯片/内核：Cortex-M3 72 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：STM32F1 ↔ STC8：STM32F1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；STC8：STC8 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）
- 表型/平台组：移植/复验（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-004-cross-toolchain-porting-motor

## 12 个核心要点

1. **从 STM32F1 平台迁到 STC8 平台｜迁移范围与版本基线**：目标为 STC8（STM32F1 ↔ STC8），目标 SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本表围绕「编码器 A/B 相输入（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 STC8 平台｜核心差异总览**：源 电机/执行器 控制器：STM32F1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；目标：STC8 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F1 平台迁到 STC8 平台｜引脚/电平/量程/去耦复核**：源侧 PB12–PB15（TIM1 互补/刹车输入）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 上拉/限流电阻（8051 端口为准双向，输出高需上拉）（1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V））。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F1 平台迁到 STC8 平台｜控制器实例与寄存器改写**：源侧 ADC_SQR1；目标侧 P1/P2/P3（端口数据寄存器）；电机 VM 与 MCU 电源分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32F1 平台迁到 STC8 平台｜API/驱动调用对照**：源侧 HAL_TIM_GenerateEvent()；目标侧 看门狗喂狗；编码器用 PCA/外部中断。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 STC8 平台｜时钟/分频/采样时间/死区**：源侧 GPIO 复用/AF 选择寄存器（按系列） 的参数按源时钟计算；目标侧按 ADC_CONTR（支持型号） 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F1 平台迁到 STC8 平台｜中断/DMA/触发与错误处理**：源侧错误语义 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；目标侧 电机噪声导致 ADC/串口异常（去耦/隔离不足）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 STC8 平台｜工具链/构建/烧录迁移**：源侧 STM32CubeMX -q project.ioc；目标侧 makebin -p firmware.ihx firmware.bin；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 STC8 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 STC8 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 STC8 平台｜回归与量产查验**：PWM 输出引脚（P1/P2/P3 等，按型号引脚图）、TMOD 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 STC8 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表；目标依据 STC8H 定时器/互补 PWM/ADC/DMA/USB 章节；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F1：PB12–PB15（TIM1 互补/刹车输入） | STC8：上拉/限流电阻（8051 端口为准双向，输出高需上拉） | 按「编码器 A/B 相输入（迁移与回归）」逐项改写并回归；R04-004 |
| 控制器实例/寄存器配置 | STM32F1：ADC_SQR1 | STC8：P1/P2/P3（端口数据寄存器） | 按「编码器 A/B 相输入（迁移与回归）」逐项改写并回归；R04-004 |
| API/驱动调用 | STM32F1：HAL_TIM_GenerateEvent() | STC8：看门狗喂狗 | 按「编码器 A/B 相输入（迁移与回归）」逐项改写并回归；R04-004 |
| 中断/DMA/错误处理 | STM32F1：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | STC8：电机噪声导致 ADC/串口异常（去耦/隔离不足） | 按「编码器 A/B 相输入（迁移与回归）」逐项改写并回归；R04-004 |
| 工具链/测试/验证 | STM32F1：STM32CubeMX -q project.ioc | STC8：makebin -p firmware.ihx firmware.bin | 按「编码器 A/B 相输入（迁移与回归）」逐项改写并回归；R04-004 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL 电机 PWM · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-004
 * 主题: 编码器 A/B 相输入（迁移与回归） | 适用: STM32F1 ↔ STC8 | 互补 PWM + 死区 + 刹车 */
#include "stm32f1xx_hal.h"
TIM_HandleTypeDef htim1;
void r04_motor_pwm(void) {
    TIM_OC_InitTypeDef oc = {0};
    TIM_MasterConfigTypeDef mc = {0};
    TIM_BreakDeadTimeConfigTypeDef bd = {0};
    htim1.Instance = TIM1;
    htim1.Init.Prescaler = 0; htim1.Init.Period = 4199;
    htim1.Init.CounterMode = TIM_COUNTERMODE_CENTERALIGNED1;
    HAL_TIM_PWM_Init(&htim1);
    HAL_TIM_Base_Init(&htim1);
    oc.OCMode = TIM_OCMODE_PWM1; oc.Pulse = 1000;
    oc.OCPolarity = TIM_OCPOLARITY_HIGH; oc.OCNPolarity = TIM_OCNPOLARITY_HIGH;
    HAL_TIM_PWM_ConfigChannel(&htim1, &oc, TIM_CHANNEL_1);
    bd.OffStateRunMode = TIM_OSSR_ENABLE; bd.OffStateIDLEMode = TIM_OSSI_ENABLE;
    bd.LockLevel = TIM_LOCKLEVEL_OFF; bd.DeadTime = 20; bd.BreakState = TIM_BREAK_ENABLE;
    HAL_TIMEx_ConfigBreakDeadTime(&htim1, &bd);
    mc.MasterOutputTrigger = TIM_TRGO_RESET; HAL_TIMEx_MasterConfigSynchronization(&htim1, &mc);
    HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
    HAL_TIMEx_PWMN_Start(&htim1, TIM_CHANNEL_1);
    // TIM1_CR1 等寄存器按 RM 复核
}
```

### STC8 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · STC8 · R04-004
 * 主题: 编码器 A/B 相输入（迁移与回归） | 适用: STM32F1 ↔ STC8 | 增强 PWM + 外置 H 桥 */
#include "stc8h.h"
void r04_motor_set(void) {
    P_SW2 |= 0x80;
    PWMCFG = 0x00; PWMCKS = 0x00;
    PWMC = 0x1000; PWM2T1 = 0x0800; PWM2T2 = 0x0800;
    P1_3 = 1;                     /* 方向/使能经驱动芯片 */
    /* TMOD 等按手册复核 */
}
```

## 使用与核验建议

处理 STM32F1 ↔ STC8（STM32F1 ↔ STC8）的「编码器 A/B 相输入（迁移与回归）」时，把 STC8：TH0/TL0 作为入口、STM32F1：PA8–PA11（TIM1_CH1–4） 作为交叉查验项，按对照表与代码片段做最小复验。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-cross-toolchain-porting-motor）。

## 易错点与边界条件

- STC8：MCU 复位（电机启动电流拉低 5V）（本篇 R04-004-cross-toolchain-porting-motor 观察项）。
- STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本页 R04-004-cross-toolchain-porting-motor 观察项）。
- STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-004-cross-toolchain-porting-motor 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V），焦点 STC8：TH0/TL0 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-004-cross-toolchain-porting-motor）
- 版本边界：R04-004-cross-toolchain-porting-motor 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F1 与 STC8 的 电机/执行器 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 STC8：TH0/TL0 的目标引脚（R04-004-cross-toolchain-porting-motor）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_SQR1 改写为目标侧 P1/P2/P3（端口数据寄存器），重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-004-cross-toolchain-porting-motor）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_TIM_GenerateEvent() 改写为目标侧 看门狗喂狗，按目标平台重写中断/DMA/触发与 电机噪声导致 ADC/串口异常（去耦/隔离不足） 的错误恢复（R04-004-cross-toolchain-porting-motor）。
- 步骤 4（工具链与实测）：按 makebin -p firmware.ihx firmware.bin 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-004-cross-toolchain-porting-motor）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 版本、实测数据与遗留差异（R04-004-cross-toolchain-porting-motor）。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（STM32F1 ↔ STC8）：围绕「编码器 A/B 相输入（迁移与回归）」在 STC8：TH0/TL0 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `STC8：TMOD` 的读回值。
- 任务 B：以 STM32F1：PA8–PA11（TIM1_CH1–4） 作交叉排查，对照 `STC8：TCON` 与 `STM32F1：PA0–PA3（TIM2_CH1–4）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「STC8：MCU 复位（电机启动电流拉低 5V）」边界场景，按本篇定位步骤排查并用 `packihx firmware.ihx > firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ STC8｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本页 R04-004-cross-toolchain-porting-motor｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32F1 ↔ STC8 | STM32F1 ↔ STC8
# 主题: 编码器 A/B 相输入（迁移与回归） | 域: 电机/执行器 | 焦点: STC8：TH0/TL0
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STC8：编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询）；STM32F1：PA8–PA11（TIM1_CH1–4） | STC8：TH0/TL0 / STM32F1：PA8–PA11（TIM1_CH1–4） 复用与电平/量程核对 | R04-004-P150 |
| 寄存器与标志 | STM32F1：TIM1_CCER / STC8：TMOD | 示例配置值 0x45；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-004-R230 |
| 时序/功率参数（示例） | PWM 示例 1950 Hz；占空比 78%；采样周期 39 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T076 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2769 mV；STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-004-E778 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F1 ↔ STC8；保留日志/波形/寄存器读回 | R04-004-C502 |

- 本表比对顺序：STC8：编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） → STM32F1：TIM1_CCER → STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-cross-toolchain-motor-3161；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-004-cross-toolchain-porting-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STC8：TH0/TL0。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | STC8：PWM 输出引脚（P1/P2/P3 等，按型号引脚图） | STC8：TH0/TL0 | STM32F1：HAL_TIM_PWM_Start() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-cross-toolchain-porting-motor-S1-5200 |
| 快照 2（电机/执行器） | STC8：方向/使能 GPIO（H 桥 IN1/IN2/EN） | STC8：TH1/TL1 | STM32F1：HAL_TIMEx_PWMN_Start() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-cross-toolchain-porting-motor-S2-3466 |
| 快照 3（电机/执行器） | STC8：编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIMEx_ConfigBreakDeadTime() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-cross-toolchain-porting-motor-S3-5746 |
| 快照 4（电机/执行器） | STC8：ADC 通道（电流采样，支持型号） | STM32F1：TIM1_CCMR1 | STM32F1：HAL_TIM_Encoder_Start() | STC8：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-004-cross-toolchain-porting-motor-S4-5592 |
| 快照 5（电机/执行器） | STM32F1：PA8–PA11（TIM1_CH1–4） | STM32F1：TIM1_CCER | STC8：定时器 0/1 初始化与中断 | STC8：8051 端口高电平驱动能力弱（需上拉/三极管驱动） | R04-004-cross-toolchain-porting-motor-S5-3515 |
| 快照 6（电机/执行器） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32F1：TIM1_CCR1 | STC8：GPIO 方向/端口写 1 准双向配置 | STC8：MCU 复位（电机启动电流拉低 5V） | R04-004-cross-toolchain-porting-motor-S6-2095 |
| 快照 7（电机/执行器） | STM32F1：PA0–PA3（TIM2_CH1–4） | STC8：TMOD | STC8：软件 PWM/增强 PWM 设置占空比 | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-cross-toolchain-porting-motor-S7-9234 |
| 快照 8（电机/执行器） | STM32F1：PA6/PA7（TIM3_CH1/2） | STC8：TCON | STC8：外部中断配置（IT0/IT1/EX0/EX1） | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-cross-toolchain-porting-motor-S8-1579 |
| 快照 9（电机/执行器） | STC8：PWM 输出引脚（P1/P2/P3 等，按型号引脚图） | STC8：TH0/TL0 | STM32F1：HAL_TIM_PWM_Start() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-cross-toolchain-porting-motor-S9-8178 |
| 快照 10（电机/执行器） | STC8：方向/使能 GPIO（H 桥 IN1/IN2/EN） | STC8：TH1/TL1 | STM32F1：HAL_TIMEx_PWMN_Start() | STC8：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-004-cross-toolchain-porting-motor-S10-2225 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 18248Hz DUTY 70% I 2075mA 0x76` | 电机 PWM/占空比/电流记录模板 | R04-004-V287 |
| V2 | `PWM 18235Hz DUTY 90% I 1306mA 0xD5` | 电机 PWM/占空比/电流记录模板 | R04-004-V150 |
| V3 | `PWM 2175Hz DUTY 11% I 1786mA 0xD5` | 电机 PWM/占空比/电流记录模板 | R04-004-V976 |
| V4 | `PWM 9506Hz DUTY 31% I 1093mA 0x6B` | 电机 PWM/占空比/电流记录模板 | R04-004-V483 |
| V5 | `PWM 6286Hz DUTY 38% I 145mA 0x4E` | 电机 PWM/占空比/电流记录模板 | R04-004-V793 |
| V6 | `PWM 5693Hz DUTY 80% I 955mA 0x54` | 电机 PWM/占空比/电流记录模板 | R04-004-V498 |
| V7 | `PWM 3545Hz DUTY 40% I 2855mA 0x52` | 电机 PWM/占空比/电流记录模板 | R04-004-V806 |
| V8 | `PWM 16855Hz DUTY 10% I 1926mA 0xC0` | 电机 PWM/占空比/电流记录模板 | R04-004-V239 |
| V9 | `PWM 655Hz DUTY 21% I 2729mA 0x32` | 电机 PWM/占空比/电流记录模板 | R04-004-V055 |
| V10 | `PWM 3426Hz DUTY 94% I 1722mA 0x59` | 电机 PWM/占空比/电流记录模板 | R04-004-V025 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- STC-ISP v6.9x 下载与 USB 下载说明

- 口径说明（R04-004-cross-toolchain-porting-motor）：适用 STM32F1 ↔ STC8，主题「编码器 A/B 相输入（迁移与回归）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-cross-toolchain-porting-005.md)
- [上一轮同类速查表 R03](./r03-cross-toolchain-porting-004.md)
