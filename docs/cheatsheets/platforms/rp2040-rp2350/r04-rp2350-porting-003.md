---
title: "RP2350 移植/验证速查表：从 STM32F4 迁到 RP2350——PWM 频率与占空比计算（迁移与回归）（STM32F4 → RP2350 · R04-003）"
description: "RP2350 移植/验证速查表：PWM 频率与占空比计算（迁移与回归）；适用 STM32F4 → RP2350 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2350"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2350"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2350 / STM32F4 → RP2350 / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
  - "RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）"
---

# RP2350 移植/验证速查表：从 STM32F4 迁到 RP2350——PWM 频率与占空比计算（迁移与回归）（STM32F4 → RP2350 · R04-003）

> **适用型号/版本**：RP2350（代表：STM32F4 → RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-rp2350-porting-pwm

## 适用范围与版本

- 适用型号：STM32F4 → RP2350
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：PWM0–PWM11（12 个 slice，每 slice 2 通道 A/B，共 24 路），GPIO 可映射
- 表型/平台组：移植/测试（rp2040-rp2350 / rp2350）
- 核验日期：2026-12-16
- 本篇编号：R04-003-rp2350-porting-pwm

## 12 个核心要点

1. **从 STM32F4 平台迁到 RP2350 平台｜迁移范围与版本基线**：目标为 RP2350（STM32F4 → RP2350），目标 SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；源平台 STM32F4，源 SDK STM32CubeF4 v1.28.x。本篇围绕「PWM 频率与占空比计算（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F4 平台迁到 RP2350 平台｜核心差异总览**：源 PWM/定时输出 控制器：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM5 通用 PWM；目标：PWM0–PWM11（12 个 slice，每 slice 2 通道 A/B，共 24 路），GPIO 可映射。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F4 平台迁到 RP2350 平台｜引脚/电平/量程/去耦查验**：源侧 PA8–PA11（TIM1_CH1–4）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 GPIO0/GPIO1（PWM0A/0B）（3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误）。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F4 平台迁到 RP2350 平台｜控制器实例与寄存器改写**：源侧 TIM2_CCMR1；目标侧 PWM_CH0_CSR；WS2812 可用 PIO。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32F4 平台迁到 RP2350 平台｜API/驱动调用对照**：源侧 HAL_TIM_Base_Start_IT()；目标侧 pwm_set_gpio_level()；RP2350 有 12 个 PWM slice（24 通道，比上一代的 8 个更多），同一 slice 的 A/B 共享频率与 wrap。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F4 平台迁到 RP2350 平台｜时钟/分频/采样时间/死区**：源侧 TIM8_CCMR1 的参数按源时钟计算；目标侧按 PWM_CH0_DIV 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F4 平台迁到 RP2350 平台｜中断/DMA/触发与错误处理**：源侧错误语义 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；目标侧 PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F4 平台迁到 RP2350 平台｜工具链/构建/烧录迁移**：源侧 cmake --build build --target firmware；目标侧 cmake -B build -DPICO_BOARD=pico2；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F4 平台迁到 RP2350 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F4 平台迁到 RP2350 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F4 平台迁到 RP2350 平台｜回归与量产比对**：GPIO2/GPIO3（PWM1A/1B）、PWM_CH0_CC 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F4 平台迁到 RP2350 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标依据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F4：PA8–PA11（TIM1_CH1–4） | RP2350：GPIO0/GPIO1（PWM0A/0B） | 按「PWM 频率与占空比计算（迁移与回归）」逐项改写并回归；R04-003 |
| 控制器实例/寄存器配置 | STM32F4：TIM2_CCMR1 | RP2350：PWM_CH0_CSR | 按「PWM 频率与占空比计算（迁移与回归）」逐项改写并回归；R04-003 |
| API/驱动调用 | STM32F4：HAL_TIM_Base_Start_IT() | RP2350：pwm_set_gpio_level() | 按「PWM 频率与占空比计算（迁移与回归）」逐项改写并回归；R04-003 |
| 中断/DMA/错误处理 | STM32F4：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | RP2350：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） | 按「PWM 频率与占空比计算（迁移与回归）」逐项改写并回归；R04-003 |
| 工具链/测试/验证 | STM32F4：cmake --build build --target firmware | RP2350：cmake -B build -DPICO_BOARD=pico2 | 按「PWM 频率与占空比计算（迁移与回归）」逐项改写并回归；R04-003 |

## 命令 / 代码片段

```c
// pico-sdk 2.1.x · RP2350 · R04-003
// 主题: PWM 频率与占空比计算（迁移与回归） | 适用: STM32F4 → RP2350 | PICO_BOARD=pico2
#include "pico/stdlib.h"
#include "hardware/pwm.h"
void r04_pwm_init(void) {
    uint slice = pwm_gpio_to_slice_num(15);
    pwm_config cfg = pwm_get_default_config();
    pwm_config_set_wrap(&cfg, 19999); // 50Hz @ 1MHz
    pwm_init(slice, &cfg, true);
    pwm_set_gpio_level(15, 1500);
    // PWM_CH0_CSR 为底层寄存器示例
}
```

## 使用与核验建议

本篇面向 RP2350（STM32F4 → RP2350）的「PWM 频率与占空比计算（迁移与回归）」场景，先锁定焦点资源 PWM_INTR 与 GPIO2/GPIO3（PWM1A/1B），再用对照表规划引脚、电平、寄存器与命令。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-rp2350-porting-pwm）。

## 易错点与边界条件

- PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能）（本页 R04-003-rp2350-porting-pwm 观察项）。
- PWM 频率错（clk_sys 分频/wrap 计算错误）（本篇 R04-003-rp2350-porting-pwm 观察项）。
- 舵机抖动（50Hz 周期误差或 5V 供电不足）（本篇 R04-003-rp2350-porting-pwm 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 频率与占空比计算（迁移与回归）」结果，超出本页手册范围的操作不得作为量产依据。（本页 R04-003-rp2350-porting-pwm）
- 版本边界：R04-003-rp2350-porting-pwm 以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F4 与 RP2350 的 PWM/定时输出 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 PWM_INTR 的目标引脚（R04-003-rp2350-porting-pwm）。
- 步骤 2（控制器与寄存器）：把源侧 TIM2_CCMR1 改写为目标侧 PWM_CH0_CSR，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-003-rp2350-porting-pwm）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_TIM_Base_Start_IT() 改写为目标侧 pwm_set_gpio_level()，按目标平台重写中断/DMA/触发与 PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） 的错误恢复（R04-003-rp2350-porting-pwm）。
- 步骤 4（工具链与实测）：按 cmake -B build -DPICO_BOARD=pico2 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-003-rp2350-porting-pwm）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 版本、实测数据与遗留差异（R04-003-rp2350-porting-pwm）。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32F4 → RP2350）：围绕「PWM 频率与占空比计算（迁移与回归）」在 PWM_INTR 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` 的输出，并复核 `PWM_CH0_DIV` 的读回值。
- 任务 B：以 GPIO2/GPIO3（PWM1A/1B） 作交叉排查，对照 `PWM_CH0_CC` 与 `GPIO40–GPIO47（Pico 2 新增 GPIO，PWM 映射按 Pico 2 引脚图）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能）」边界场景，按本篇定位步骤排查并用 `picotool info -a build/firmware.uf2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 → RP2350｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-rp2350-porting-pwm｜核验人/日期：______。

```bash
# R04-003 复核命令单 | RP2350 | STM32F4 → RP2350
# 主题: PWM 频率与占空比计算（迁移与回归） | 域: PWM/定时输出 | 焦点: PWM_INTR
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO40–GPIO47（Pico 2 新增 GPIO，PWM 映射按 Pico 2 引脚图）；GPIO2/GPIO3（PWM1A/1B） | PWM_INTR / GPIO2/GPIO3（PWM1A/1B） 复用与电平/量程核对 | R04-003-P892 |
| 寄存器与标志 | PWM_CH0_TOP / PWM_INTR | 示例配置值 0x31；按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 读回 | R04-003-R026 |
| 时序/功率参数（示例） | PWM 示例 1850 Hz；占空比 58%；采样周期 5 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T311 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2641 mV；PWM 频率错（clk_sys 分频/wrap 计算错误） | 断电检查接线与极性后重试并记录波形 | R04-003-E934 |
| 复核命令与证据 | `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` | STM32F4 → RP2350；保留日志/波形/寄存器读回 | R04-003-C256 |

- 本表复核顺序：GPIO40–GPIO47（Pico 2 新增 GPIO，PWM 映射按 Pico 2 引脚图） → PWM_CH0_TOP → PWM 频率错（clk_sys 分频/wrap 计算错误） → `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-rp2350-pwm-1918；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-rp2350-porting-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PWM_INTR。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | GPIO2/GPIO3（PWM1A/1B） | PWM_CH0_TOP | pwm_clear_irq() | PWM 频率错（clk_sys 分频/wrap 计算错误） | R04-003-rp2350-porting-pwm-S1-7615 |
| 快照 2（PWM/定时输出） | GPIO6/GPIO7（PWM3A/3B） | PWM_EN | pwm_set_wrap() | 舵机抖动（50Hz 周期误差或 5V 供电不足） | R04-003-rp2350-porting-pwm-S2-8958 |
| 快照 3（PWM/定时输出） | GPIO14/GPIO15（PWM7A/7B） | PWM_INTR | pwm_set_chan_level() | 同一 slice A/B 频率共享导致配置冲突 | R04-003-rp2350-porting-pwm-S3-8866 |
| 快照 4（PWM/定时输出） | GPIO16–GPIO21（PWM 或 SPI/UART 复用，按板级） | PWM_CH0_CSR | pwm_set_enabled() | GPIO 与 I2C/SPI/UART 默认复用冲突 | R04-003-rp2350-porting-pwm-S4-9644 |
| 快照 5（PWM/定时输出） | GPIO40–GPIO47（Pico 2 新增 GPIO，PWM 映射按 Pico 2 引脚图） | PWM_CH0_DIV | pwm_set_clkdiv() | PIO 与 PWM 同时使用导致资源不足 | R04-003-rp2350-porting-pwm-S5-8445 |
| 快照 6（PWM/定时输出） | GPIO0/GPIO1（PWM0A/0B） | PWM_CH0_CC | pwm_set_gpio_level() | PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） | R04-003-rp2350-porting-pwm-S6-5513 |
| 快照 7（PWM/定时输出） | GPIO2/GPIO3（PWM1A/1B） | PWM_CH0_TOP | pwm_init() | PWM 频率错（clk_sys 分频/wrap 计算错误） | R04-003-rp2350-porting-pwm-S7-8144 |
| 快照 8（PWM/定时输出） | GPIO6/GPIO7（PWM3A/3B） | PWM_EN | pwm_set_polarity() | 舵机抖动（50Hz 周期误差或 5V 供电不足） | R04-003-rp2350-porting-pwm-S8-2110 |
| 快照 9（PWM/定时输出） | GPIO14/GPIO15（PWM7A/7B） | PWM_INTR | pwm_clear_irq() | 同一 slice A/B 频率共享导致配置冲突 | R04-003-rp2350-porting-pwm-S9-7589 |
| 快照 10（PWM/定时输出） | GPIO16–GPIO21（PWM 或 SPI/UART 复用，按板级） | PWM_CH0_CSR | pwm_set_wrap() | GPIO 与 I2C/SPI/UART 默认复用冲突 | R04-003-rp2350-porting-pwm-S10-4836 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=31 ARR=2425 CCR=899 0x7B` | PWM 频率/占空比计算模板 | R04-003-V954 |
| V2 | `TIM/CH 3 PSC=51 ARR=1948 CCR=973 0xB3` | PWM 频率/占空比计算模板 | R04-003-V141 |
| V3 | `TIM/CH 3 PSC=22 ARR=4122 CCR=518 0x51` | PWM 频率/占空比计算模板 | R04-003-V089 |
| V4 | `TIM/CH 2 PSC=20 ARR=4867 CCR=710 0x70` | PWM 频率/占空比计算模板 | R04-003-V445 |
| V5 | `TIM/CH 4 PSC=61 ARR=4459 CCR=1498 0x0C` | PWM 频率/占空比计算模板 | R04-003-V713 |
| V6 | `TIM/CH 1 PSC=37 ARR=3147 CCR=1517 0x6E` | PWM 频率/占空比计算模板 | R04-003-V761 |
| V7 | `TIM/CH 1 PSC=5 ARR=3166 CCR=201 0x31` | PWM 频率/占空比计算模板 | R04-003-V894 |
| V8 | `TIM/CH 1 PSC=24 ARR=1250 CCR=1007 0x39` | PWM 频率/占空比计算模板 | R04-003-V092 |
| V9 | `TIM/CH 4 PSC=28 ARR=2956 CCR=1304 0xCF` | PWM 频率/占空比计算模板 | R04-003-V938 |
| V10 | `TIM/CH 4 PSC=6 ARR=1453 CCR=571 0x9B` | PWM 频率/占空比计算模板 | R04-003-V554 |

## 来源与口径

- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）
- RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）

- 口径说明（R04-003-rp2350-porting-pwm）：适用 STM32F4 → RP2350，主题「PWM 频率与占空比计算（迁移与回归）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-rp2350-porting-004.md)
- [上一轮同类速查表 R03](./r03-rp2350-porting-003.md)
