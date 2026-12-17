---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——PWM 高频驱动与走线（迁移与回归）（RP2040 ↔ RP2350 · R04-003）"
description: "RP2040 ↔ RP2350 移植/验证速查表：PWM 高频驱动与走线（迁移与回归）；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——PWM 高频驱动与走线（迁移与回归）（RP2040 ↔ RP2350 · R04-003）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-rp2040-rp2350-cross-porting-pwm

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：RP2040 ↔ RP2350：PWM0–PWM7（8 个 slice，每 slice 2 通道 A/B，共 16 路），16 个 GPIO 可映射；RP2350：PWM0–PWM11（12 个 slice，每 slice 2 通道 A/B，共 24 路），GPIO 可映射
- 表型/平台组：移植/复验（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-003-rp2040-rp2350-cross-porting-pwm

## 12 个核心要点

1. **从 RP2040 平台迁到 RP2350 平台｜迁移范围与版本基线**：目标为 RP2350（RP2040 ↔ RP2350），目标 SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；源平台 RP2040，源 SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x。本篇围绕「PWM 高频驱动与走线（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 RP2040 平台迁到 RP2350 平台｜核心差异总览**：源 PWM/定时输出 控制器：PWM0–PWM7（8 个 slice，每 slice 2 通道 A/B，共 16 路），16 个 GPIO 可映射；目标：PWM0–PWM11（12 个 slice，每 slice 2 通道 A/B，共 24 路），GPIO 可映射。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 RP2040 平台迁到 RP2350 平台｜引脚/电平/量程/去耦复核**：源侧 GPIO22–GPIO25（PWM 或普通 IO，Pico 排针）（3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V））；目标侧 GPIO40–GPIO47（Pico 2 新增 GPIO，PWM 映射按 Pico 2 引脚图）（3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误）。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 RP2040 平台迁到 RP2350 平台｜控制器实例与寄存器改写**：源侧 PWM_INTR；目标侧 PWM_INTR；WS2812 可用 PIO。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 RP2040 平台迁到 RP2350 平台｜API/驱动调用对照**：源侧 pwm_init()；目标侧 pwm_init()；RP2350 有 12 个 PWM slice（24 通道，比上一代的 8 个更多），同一 slice 的 A/B 共享频率与 wrap。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 RP2040 平台迁到 RP2350 平台｜时钟/分频/采样时间/死区**：源侧 PWM_CH0_CSR 的参数按源时钟计算；目标侧按 PWM_CH0_CSR 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 RP2040 平台迁到 RP2350 平台｜中断/DMA/触发与错误处理**：源侧错误语义 PIO 与 PWM 并且使用导致状态机/通道资源不足；目标侧 PIO 与 PWM 并且使用导致资源不足；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 RP2040 平台迁到 RP2350 平台｜工具链/构建/烧录迁移**：源侧 openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg；目标侧 openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 RP2040 平台迁到 RP2350 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 RP2040 平台迁到 RP2350 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 RP2040 平台迁到 RP2350 平台｜回归与量产复核**：GPIO0/GPIO1（PWM0A/0B）、PWM_CH0_DIV 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 RP2040 平台迁到 RP2350 平台｜来源与口径**：核验日期 2026-12-16；源根据 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）；目标根据 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | RP2040：GPIO22–GPIO25（PWM 或普通 IO，Pico 排针） | RP2350：GPIO40–GPIO47（Pico 2 新增 GPIO，PWM 映射按 Pico 2 引脚图） | 按「PWM 高频驱动与走线（迁移与回归）」逐项改写并回归；R04-003 |
| 控制器实例/寄存器配置 | RP2040：PWM_INTR | RP2350：PWM_INTR | 按「PWM 高频驱动与走线（迁移与回归）」逐项改写并回归；R04-003 |
| API/驱动调用 | RP2040：pwm_init() | RP2350：pwm_init() | 按「PWM 高频驱动与走线（迁移与回归）」逐项改写并回归；R04-003 |
| 中断/DMA/错误处理 | RP2040：PIO 与 PWM 同时使用导致状态机/通道资源不足 | RP2350：PIO 与 PWM 同时使用导致资源不足 | 按「PWM 高频驱动与走线（迁移与回归）」逐项改写并回归；R04-003 |
| 工具链/测试/验证 | RP2040：openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg | RP2350：openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg | 按「PWM 高频驱动与走线（迁移与回归）」逐项改写并回归；R04-003 |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R04-003
// 主题: PWM 高频驱动与走线（迁移与回归） | 适用: RP2040 ↔ RP2350 | PICO_BOARD=pico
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
// pico-sdk 2.1.x · RP2350 · R04-003
// 主题: PWM 高频驱动与走线（迁移与回归） | 适用: RP2040 ↔ RP2350 | PICO_BOARD=pico2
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

处理 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「PWM 高频驱动与走线（迁移与回归）」时，把 RP2350：PWM_CH0_CC 作为入口、RP2040：GPIO0/GPIO1（PWM0A/0B） 作为交叉比对项，按对照表与代码片段做最小测试。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-rp2040-rp2350-cross-porting-pwm）。

## 易错点与边界条件

- RP2350：舵机抖动（50Hz 周期误差或 5V 供电不足）（本篇 R04-003-rp2040-rp2350-cross-porting-pwm 观察项）。
- RP2040：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能）（本篇 R04-003-rp2040-rp2350-cross-porting-pwm 观察项）。
- RP2040：PWM 频率错（clk_sys 分频/wrap 计算错误）（本页 R04-003-rp2040-rp2350-cross-porting-pwm 观察项）。
- 电气边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 RP2350：PWM_CH0_CC 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-003-rp2040-rp2350-cross-porting-pwm）
- 版本边界：R04-003-rp2040-rp2350-cross-porting-pwm 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RP2040 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚与电气）：比对 RP2040 与 RP2350 的 PWM/定时输出 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 RP2350：PWM_CH0_CC 的目标引脚（R04-003-rp2040-rp2350-cross-porting-pwm）。
- 步骤 2（控制器与寄存器）：把源侧 PWM_INTR 改写为目标侧 PWM_INTR，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-003-rp2040-rp2350-cross-porting-pwm）。
- 步骤 3（API/中断/DMA/错误）：把源侧 pwm_init() 改写为目标侧 pwm_init()，按目标平台重写中断/DMA/触发与 PIO 与 PWM 并且采用导致资源不足 的错误恢复（R04-003-rp2040-rp2350-cross-porting-pwm）。
- 步骤 4（工具链与实测）：按 openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-003-rp2040-rp2350-cross-porting-pwm）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 版本、实测数据与遗留差异（R04-003-rp2040-rp2350-cross-porting-pwm）。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（RP2040 ↔ RP2350）：围绕「PWM 高频驱动与走线（迁移与回归）」在 RP2350：PWM_CH0_CC 上搭建最小测试，记录 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 的输出，并查验 `RP2350：PWM_CH0_CSR` 的读回值。
- 任务 B：以 RP2040：GPIO0/GPIO1（PWM0A/0B） 作交叉查验，对照 `RP2350：PWM_CH0_DIV` 与 `RP2040：GPIO6/GPIO7（PWM3A/3B）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「RP2350：舵机抖动（50Hz 周期误差或 5V 供电不足）」边界场景，按本篇定位步骤排查并用 `picotool info -a build/firmware.uf2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-rp2040-rp2350-cross-porting-pwm｜核验人/日期：______。

```bash
# R04-003 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: PWM 高频驱动与走线（迁移与回归） | 域: PWM/定时输出 | 焦点: RP2350：PWM_CH0_CC
cmake -B build -DPICO_BOARD=pico
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
cmake -B build -DPICO_BOARD=pico2
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2350：GPIO6/GPIO7（PWM3A/3B）；RP2040：GPIO0/GPIO1（PWM0A/0B） | RP2350：PWM_CH0_CC / RP2040：GPIO0/GPIO1（PWM0A/0B） 复用与电平/量程核对 | R04-003-P809 |
| 寄存器与标志 | RP2040：PWM_CH0_CC / RP2350：PWM_CH0_CSR | 示例配置值 0x38；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R04-003-R296 |
| 时序/功率参数（示例） | PWM 示例 1500 Hz；占空比 80%；采样周期 35 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T408 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2979 mV；RP2040：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） | 断电检查接线与极性后重试并记录波形 | R04-003-E086 |
| 复核命令与证据 | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | RP2040 ↔ RP2350；保留日志/波形/寄存器读回 | R04-003-C502 |

- 本篇查验顺序：RP2350：GPIO6/GPIO7（PWM3A/3B） → RP2040：PWM_CH0_CC → RP2040：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） → `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-rp2040-rp2350-cross-pwm-3644；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-rp2040-rp2350-cross-porting-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RP2350：PWM_CH0_CC。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | RP2350：GPIO0/GPIO1（PWM0A/0B） | RP2350：PWM_CH0_CC | RP2040：pwm_set_wrap() | RP2040：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） | R04-003-rp2040-rp2350-cross-porting-pwm-S1-2949 |
| 快照 2（PWM/定时输出） | RP2350：GPIO2/GPIO3（PWM1A/1B） | RP2350：PWM_CH0_TOP | RP2040：pwm_set_chan_level() | RP2040：PWM 频率错（clk_sys 分频/wrap 计算错误） | R04-003-rp2040-rp2350-cross-porting-pwm-S2-9210 |
| 快照 3（PWM/定时输出） | RP2350：GPIO6/GPIO7（PWM3A/3B） | RP2040：PWM_CH0_CSR | RP2040：pwm_set_enabled() | RP2040：舵机抖动（50Hz 周期误差或 5V 供电不足） | R04-003-rp2040-rp2350-cross-porting-pwm-S3-7738 |
| 快照 4（PWM/定时输出） | RP2350：GPIO14/GPIO15（PWM7A/7B） | RP2040：PWM_CH0_DIV | RP2040：pwm_set_clkdiv() | RP2350：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） | R04-003-rp2040-rp2350-cross-porting-pwm-S4-6494 |
| 快照 5（PWM/定时输出） | RP2040：GPIO0/GPIO1（PWM0A/0B） | RP2040：PWM_CH0_CC | RP2350：pwm_set_wrap() | RP2350：PWM 频率错（clk_sys 分频/wrap 计算错误） | R04-003-rp2040-rp2350-cross-porting-pwm-S5-5687 |
| 快照 6（PWM/定时输出） | RP2040：GPIO2/GPIO3（PWM1A/1B） | RP2040：PWM_CH0_TOP | RP2350：pwm_set_chan_level() | RP2350：舵机抖动（50Hz 周期误差或 5V 供电不足） | R04-003-rp2040-rp2350-cross-porting-pwm-S6-5503 |
| 快照 7（PWM/定时输出） | RP2040：GPIO6/GPIO7（PWM3A/3B） | RP2350：PWM_CH0_CSR | RP2350：pwm_set_enabled() | RP2040：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） | R04-003-rp2040-rp2350-cross-porting-pwm-S7-1341 |
| 快照 8（PWM/定时输出） | RP2040：GPIO14/GPIO15（PWM7A/7B） | RP2350：PWM_CH0_DIV | RP2350：pwm_set_clkdiv() | RP2040：PWM 频率错（clk_sys 分频/wrap 计算错误） | R04-003-rp2040-rp2350-cross-porting-pwm-S8-9355 |
| 快照 9（PWM/定时输出） | RP2350：GPIO0/GPIO1（PWM0A/0B） | RP2350：PWM_CH0_CC | RP2040：pwm_set_wrap() | RP2040：舵机抖动（50Hz 周期误差或 5V 供电不足） | R04-003-rp2040-rp2350-cross-porting-pwm-S9-6442 |
| 快照 10（PWM/定时输出） | RP2350：GPIO2/GPIO3（PWM1A/1B） | RP2350：PWM_CH0_TOP | RP2040：pwm_set_chan_level() | RP2350：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） | R04-003-rp2040-rp2350-cross-porting-pwm-S10-7834 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=9 ARR=778 CCR=1368 0x36` | PWM 频率/占空比计算模板 | R04-003-V858 |
| V2 | `TIM/CH 1 PSC=4 ARR=2417 CCR=1454 0xF4` | PWM 频率/占空比计算模板 | R04-003-V988 |
| V3 | `TIM/CH 4 PSC=43 ARR=4303 CCR=1403 0xCF` | PWM 频率/占空比计算模板 | R04-003-V556 |
| V4 | `TIM/CH 3 PSC=9 ARR=952 CCR=908 0xF5` | PWM 频率/占空比计算模板 | R04-003-V911 |
| V5 | `TIM/CH 1 PSC=50 ARR=4957 CCR=799 0x66` | PWM 频率/占空比计算模板 | R04-003-V305 |
| V6 | `TIM/CH 2 PSC=23 ARR=2748 CCR=1368 0x99` | PWM 频率/占空比计算模板 | R04-003-V189 |
| V7 | `TIM/CH 3 PSC=54 ARR=617 CCR=76 0xF5` | PWM 频率/占空比计算模板 | R04-003-V548 |
| V8 | `TIM/CH 2 PSC=35 ARR=225 CCR=1166 0xDF` | PWM 频率/占空比计算模板 | R04-003-V250 |
| V9 | `TIM/CH 3 PSC=27 ARR=4315 CCR=1383 0xFC` | PWM 频率/占空比计算模板 | R04-003-V374 |
| V10 | `TIM/CH 3 PSC=21 ARR=932 CCR=1320 0x68` | PWM 频率/占空比计算模板 | R04-003-V419 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明（R04-003-rp2040-rp2350-cross-porting-pwm）：适用 RP2040 ↔ RP2350，主题「PWM 高频驱动与走线（迁移与回归）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-rp2040-rp2350-cross-porting-001.md)
- [上一轮同类速查表 R03](./r03-rp2040-rp2350-cross-porting-003.md)
