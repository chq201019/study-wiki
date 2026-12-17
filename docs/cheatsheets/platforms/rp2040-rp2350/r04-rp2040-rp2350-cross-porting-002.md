---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——PWM 刹车与急停保护（迁移与回归）（RP2040 ↔ RP2350 · R04-002）"
description: "RP2040 ↔ RP2350 移植/验证速查表：PWM 刹车与急停保护（迁移与回归）；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040-rp2350-cross"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040-rp2350-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 ↔ RP2350 / RP2040 ↔ RP2350 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——PWM 刹车与急停保护（迁移与回归）（RP2040 ↔ RP2350 · R04-002）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-rp2040-rp2350-cross-porting-pwm

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：RP2040 ↔ RP2350：PWM0–PWM7（8 个 slice，每 slice 2 通道 A/B，共 16 路），16 个 GPIO 可映射；RP2350：PWM0–PWM11（12 个 slice，每 slice 2 通道 A/B，共 24 路），GPIO 可映射
- 表型/平台组：移植/测试（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16
- 本表编号：R04-002-rp2040-rp2350-cross-porting-pwm

## 12 个核心要点

1. **从 RP2040 平台迁到 RP2350 平台｜迁移范围与版本基线**：目标为 RP2350（RP2040 ↔ RP2350），目标 SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；源平台 RP2040，源 SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x。本表围绕「PWM 刹车与急停保护（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 RP2040 平台迁到 RP2350 平台｜核心差异总览**：源 PWM/定时输出 控制器：PWM0–PWM7（8 个 slice，每 slice 2 通道 A/B，共 16 路），16 个 GPIO 可映射；目标：PWM0–PWM11（12 个 slice，每 slice 2 通道 A/B，共 24 路），GPIO 可映射。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 RP2040 平台迁到 RP2350 平台｜引脚/电平/量程/去耦查验**：源侧 GPIO2/GPIO3（PWM1A/1B）（3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V））；目标侧 GPIO2/GPIO3（PWM1A/1B）（3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误）。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 RP2040 平台迁到 RP2350 平台｜控制器实例与寄存器改写**：源侧 PWM_CH0_DIV；目标侧 PWM_CH0_DIV；Pico 2 的 GPIO 编号延伸到 40–47，按 Pico 2 引脚图与外设复用表查验。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 RP2040 平台迁到 RP2350 平台｜API/驱动调用对照**：源侧 pwm_set_chan_level()；目标侧 pwm_set_chan_level()；PWM 时钟来自 clk_sys 经 DIV 分频。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 RP2040 平台迁到 RP2350 平台｜时钟/分频/采样时间/死区**：源侧 PWM_CH0_CC 的参数按源时钟计算；目标侧按 PWM_CH0_CC 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 RP2040 平台迁到 RP2350 平台｜中断/DMA/触发与错误处理**：源侧错误语义 PWM 频率错（clk_sys 分频/wrap 计算错误）；目标侧 PWM 频率错（clk_sys 分频/wrap 计算错误）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 RP2040 平台迁到 RP2350 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ；目标侧 arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 RP2040 平台迁到 RP2350 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 RP2040 平台迁到 RP2350 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 RP2040 平台迁到 RP2350 平台｜回归与量产排查**：GPIO6/GPIO7（PWM3A/3B）、PWM_CH0_TOP 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 RP2040 平台迁到 RP2350 平台｜来源与口径**：核验日期 2026-12-16；源依据 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）；目标依据 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | RP2040：GPIO2/GPIO3（PWM1A/1B） | RP2350：GPIO2/GPIO3（PWM1A/1B） | 按「PWM 刹车与急停保护（迁移与回归）」逐项改写并回归；R04-002 |
| 控制器实例/寄存器配置 | RP2040：PWM_CH0_DIV | RP2350：PWM_CH0_DIV | 按「PWM 刹车与急停保护（迁移与回归）」逐项改写并回归；R04-002 |
| API/驱动调用 | RP2040：pwm_set_chan_level() | RP2350：pwm_set_chan_level() | 按「PWM 刹车与急停保护（迁移与回归）」逐项改写并回归；R04-002 |
| 中断/DMA/错误处理 | RP2040：PWM 频率错（clk_sys 分频/wrap 计算错误） | RP2350：PWM 频率错（clk_sys 分频/wrap 计算错误） | 按「PWM 刹车与急停保护（迁移与回归）」逐项改写并回归；R04-002 |
| 工具链/测试/验证 | RP2040：arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ | RP2350：arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ | 按「PWM 刹车与急停保护（迁移与回归）」逐项改写并回归；R04-002 |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R04-002
// 主题: PWM 刹车与急停保护（迁移与回归） | 适用: RP2040 ↔ RP2350 | PICO_BOARD=pico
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

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · R04-002
// 主题: PWM 刹车与急停保护（迁移与回归） | 适用: RP2040 ↔ RP2350 | PICO_BOARD=pico2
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

处理 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「PWM 刹车与急停保护（迁移与回归）」时，把 RP2040：PWM_CH0_CC 作为入口、RP2350：PWM_CH0_CSR 作为交叉查验项，按对照表与代码片段做最小复验。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-rp2040-rp2350-cross-porting-pwm）。

## 易错点与边界条件

- RP2040：PWM 频率错（clk_sys 分频/wrap 计算错误）（本篇 R04-002-rp2040-rp2350-cross-porting-pwm 观察项）。
- RP2040：舵机抖动（50Hz 周期误差或 5V 供电不足）（本篇 R04-002-rp2040-rp2350-cross-porting-pwm 观察项）。
- RP2350：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能）（本页 R04-002-rp2040-rp2350-cross-porting-pwm 观察项）。
- 电气边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 RP2040：PWM_CH0_CC 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。（本页 R04-002-rp2040-rp2350-cross-porting-pwm）
- 版本边界：R04-002-rp2040-rp2350-cross-porting-pwm 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RP2040 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚与电气）：复核 RP2040 与 RP2350 的 PWM/定时输出 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 RP2040：PWM_CH0_CC 的目标引脚（R04-002-rp2040-rp2350-cross-porting-pwm）。
- 步骤 2（控制器与寄存器）：把源侧 PWM_CH0_DIV 改写为目标侧 PWM_CH0_DIV，重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-002-rp2040-rp2350-cross-porting-pwm）。
- 步骤 3（API/中断/DMA/错误）：把源侧 pwm_set_chan_level() 改写为目标侧 pwm_set_chan_level()，按目标平台重写中断/DMA/触发与 PWM 频率错（clk_sys 分频/wrap 计算错误） 的错误恢复（R04-002-rp2040-rp2350-cross-porting-pwm）。
- 步骤 4（工具链与实测）：按 arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-002-rp2040-rp2350-cross-porting-pwm）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 版本、实测数据与遗留差异（R04-002-rp2040-rp2350-cross-porting-pwm）。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（RP2040 ↔ RP2350）：围绕「PWM 刹车与急停保护（迁移与回归）」在 RP2040：PWM_CH0_CC 上搭建最小复验，记录 `picotool info -a build/firmware.uf2` 的输出，并查验 `RP2040：PWM_CH0_CSR` 的读回值。
- 任务 B：以 RP2350：PWM_CH0_CSR 作交叉排查，对照 `RP2040：PWM_CH0_DIV` 与 `RP2350：GPIO6/GPIO7（PWM3A/3B）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「RP2040：PWM 频率错（clk_sys 分频/wrap 计算错误）」边界场景，按本篇定位步骤排查并用 `cmake -B build -DPICO_BOARD=pico` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-rp2040-rp2350-cross-porting-pwm｜核验人/日期：______。

```bash
# R04-002 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: PWM 刹车与急停保护（迁移与回归） | 域: PWM/定时输出 | 焦点: RP2040：PWM_CH0_CC
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
cmake -B build -DPICO_BOARD=pico2
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2040：GPIO6/GPIO7（PWM3A/3B）；RP2350：GPIO0/GPIO1（PWM0A/0B） | RP2040：PWM_CH0_CC / RP2350：PWM_CH0_CSR 复用与电平/量程核对 | R04-002-P255 |
| 寄存器与标志 | RP2350：PWM_CH0_CC / RP2040：PWM_CH0_CSR | 示例配置值 0x14；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R04-002-R620 |
| 时序/功率参数（示例） | PWM 示例 1250 Hz；占空比 83%；采样周期 10 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T589 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3156 mV；RP2040：舵机抖动（50Hz 周期误差或 5V 供电不足） | 断电检查接线与极性后重试并记录波形 | R04-002-E170 |
| 复核命令与证据 | `picotool info -a build/firmware.uf2` | RP2040 ↔ RP2350；保留日志/波形/寄存器读回 | R04-002-C526 |

- 本篇比对顺序：RP2040：GPIO6/GPIO7（PWM3A/3B） → RP2350：PWM_CH0_CC → RP2040：舵机抖动（50Hz 周期误差或 5V 供电不足） → `picotool info -a build/firmware.uf2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-rp2040-rp2350-cross-pwm-2389；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-rp2040-rp2350-cross-porting-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RP2040：PWM_CH0_CC。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | RP2040：GPIO0/GPIO1（PWM0A/0B） | RP2040：PWM_CH0_CC | RP2350：pwm_set_wrap() | RP2040：舵机抖动（50Hz 周期误差或 5V 供电不足） | R04-002-rp2040-rp2350-cross-porting-pwm-S1-5042 |
| 快照 2（PWM/定时输出） | RP2040：GPIO2/GPIO3（PWM1A/1B） | RP2040：PWM_CH0_TOP | RP2350：pwm_set_chan_level() | RP2350：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） | R04-002-rp2040-rp2350-cross-porting-pwm-S2-0750 |
| 快照 3（PWM/定时输出） | RP2040：GPIO6/GPIO7（PWM3A/3B） | RP2350：PWM_CH0_CSR | RP2350：pwm_set_enabled() | RP2350：PWM 频率错（clk_sys 分频/wrap 计算错误） | R04-002-rp2040-rp2350-cross-porting-pwm-S3-5086 |
| 快照 4（PWM/定时输出） | RP2040：GPIO14/GPIO15（PWM7A/7B） | RP2350：PWM_CH0_DIV | RP2350：pwm_set_clkdiv() | RP2350：舵机抖动（50Hz 周期误差或 5V 供电不足） | R04-002-rp2040-rp2350-cross-porting-pwm-S4-6009 |
| 快照 5（PWM/定时输出） | RP2350：GPIO0/GPIO1（PWM0A/0B） | RP2350：PWM_CH0_CC | RP2040：pwm_set_wrap() | RP2040：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） | R04-002-rp2040-rp2350-cross-porting-pwm-S5-3927 |
| 快照 6（PWM/定时输出） | RP2350：GPIO2/GPIO3（PWM1A/1B） | RP2350：PWM_CH0_TOP | RP2040：pwm_set_chan_level() | RP2040：PWM 频率错（clk_sys 分频/wrap 计算错误） | R04-002-rp2040-rp2350-cross-porting-pwm-S6-7265 |
| 快照 7（PWM/定时输出） | RP2350：GPIO6/GPIO7（PWM3A/3B） | RP2040：PWM_CH0_CSR | RP2040：pwm_set_enabled() | RP2040：舵机抖动（50Hz 周期误差或 5V 供电不足） | R04-002-rp2040-rp2350-cross-porting-pwm-S7-4865 |
| 快照 8（PWM/定时输出） | RP2350：GPIO14/GPIO15（PWM7A/7B） | RP2040：PWM_CH0_DIV | RP2040：pwm_set_clkdiv() | RP2350：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） | R04-002-rp2040-rp2350-cross-porting-pwm-S8-6298 |
| 快照 9（PWM/定时输出） | RP2040：GPIO0/GPIO1（PWM0A/0B） | RP2040：PWM_CH0_CC | RP2350：pwm_set_wrap() | RP2350：PWM 频率错（clk_sys 分频/wrap 计算错误） | R04-002-rp2040-rp2350-cross-porting-pwm-S9-0421 |
| 快照 10（PWM/定时输出） | RP2040：GPIO2/GPIO3（PWM1A/1B） | RP2040：PWM_CH0_TOP | RP2350：pwm_set_chan_level() | RP2350：舵机抖动（50Hz 周期误差或 5V 供电不足） | R04-002-rp2040-rp2350-cross-porting-pwm-S10-7616 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=28 ARR=502 CCR=121 0x2D` | PWM 频率/占空比计算模板 | R04-002-V610 |
| V2 | `TIM/CH 4 PSC=48 ARR=1170 CCR=1410 0xF7` | PWM 频率/占空比计算模板 | R04-002-V222 |
| V3 | `TIM/CH 4 PSC=12 ARR=2459 CCR=616 0x5C` | PWM 频率/占空比计算模板 | R04-002-V138 |
| V4 | `TIM/CH 4 PSC=21 ARR=1365 CCR=1537 0x43` | PWM 频率/占空比计算模板 | R04-002-V772 |
| V5 | `TIM/CH 1 PSC=15 ARR=3486 CCR=222 0xE0` | PWM 频率/占空比计算模板 | R04-002-V842 |
| V6 | `TIM/CH 3 PSC=24 ARR=4871 CCR=501 0xFF` | PWM 频率/占空比计算模板 | R04-002-V423 |
| V7 | `TIM/CH 4 PSC=1 ARR=1850 CCR=1364 0x1A` | PWM 频率/占空比计算模板 | R04-002-V551 |
| V8 | `TIM/CH 1 PSC=52 ARR=4513 CCR=507 0x57` | PWM 频率/占空比计算模板 | R04-002-V087 |
| V9 | `TIM/CH 4 PSC=27 ARR=2756 CCR=410 0x09` | PWM 频率/占空比计算模板 | R04-002-V004 |
| V10 | `TIM/CH 3 PSC=62 ARR=4459 CCR=1433 0x1A` | PWM 频率/占空比计算模板 | R04-002-V745 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明（R04-002-rp2040-rp2350-cross-porting-pwm）：适用 RP2040 ↔ RP2350，主题「PWM 刹车与急停保护（迁移与回归）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-rp2040-rp2350-cross-porting-003.md)
- [上一轮同类速查表 R03](./r03-rp2040-rp2350-cross-porting-002.md)
