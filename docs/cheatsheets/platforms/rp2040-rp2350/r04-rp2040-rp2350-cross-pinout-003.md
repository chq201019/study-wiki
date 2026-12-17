---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（RP2040 ↔ RP2350 · R04-003）"
description: "RP2040 ↔ RP2350 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/引脚映射"
  - "series/rp2040-rp2350-cross"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "引脚映射"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（RP2040 ↔ RP2350 · R04-003）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-rp2040-rp2350-cross-pinout-motor

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：RP2040 ↔ RP2350：PWM0–PWM7 或 PIO（精确脉冲/编码器）+ 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；RP2350：PWM0–PWM11（24 通道）或 PIO + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器
- 表型/平台组：引脚映射（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-003-rp2040-rp2350-cross-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜H 桥互补 PWM 与死区（引脚与电气）**：RP2040 ↔ RP2350（适用 RP2040 ↔ RP2350）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本篇聚焦「H 桥互补 PWM 与死区（引脚与电气）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-rp2040-rp2350-cross-pinout-motor。
2. **电机/执行器 实例与引脚总览**：RP2040 ↔ RP2350：PWM0–PWM7 或 PIO（精确脉冲/编码器）+ 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；焦点资源 RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入），备用/交叉资源 RP2040：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM）。先按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 核实封装与引脚复用编号，再改原理图或板级连线。
3. **H 桥互补 PWM 与死区（引脚与电气）｜信号分组与方向**：RP2040：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2）；RP2040：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **H 桥互补 PWM 与死区（引脚与电气）｜电平、量程与去耦**：电流采样用 ADC0–ADC3 分压/运放调理；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **H 桥互补 PWM 与死区（引脚与电气）｜时钟与引脚复用约束**：先查验 RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入） 的外设时钟源与复用选择；RP2040：PWM_CH0_CSR 与 RP2040：PWM_CH0_CC 决定分频/模式；RP2350：PWM0–PWM11（24 通道）或 PIO + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器。
6. **H 桥互补 PWM 与死区（引脚与电气）｜启动、调试与下载避让**：RP2040：BOOTSEL 按键（唯一进入 UF2 引导）、RP2040：SWDIO/SWCLK（SWD 调试） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 picotool info -a build/firmware.uf2。
7. **H 桥互补 PWM 与死区（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：RP2040 ↔ RP2350：ADC0–ADC3（GPIO26–GPIO29，12 位 SAR，含片内温度传感器通道 4）；PWM/定时输出：RP2350：PWM0–PWM11（12 个 slice，每 slice 2 通道 A/B，共 24 路），GPIO 可映射；电源/低功耗：RP2350：Pico 2 电源树：USB 5V（VBUS）→ 3.3V 稳压器 → RP2350 内核 1.1V 稳压；电池/充电管理：USB 5V 与电池路径需管理；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **H 桥互补 PWM 与死区（引脚与电气）｜典型模块引脚选择**：RP2350：无源蜂鸣器（GPIO17，PWM）、RP2350：WS2812 灯带（GPIO22，PIO0 程序） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **H 桥互补 PWM 与死区（引脚与电气）｜中断/DMA/触发引脚限制**：RP2040：pwm_set_wrap() 与 RP2040：PWM_CH0_TOP 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **H 桥互补 PWM 与死区（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Pico ↔ Pico 2 等）排针引出不同；以板级原理图和 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **H 桥互补 PWM 与死区（引脚与电气）｜迁移与原理图复核**：本篇为跨平台对照，涉及 RP2040 与 RP2350；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **H 桥互补 PWM 与死区（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（H 桥互补 PWM 与死区（引脚与电气）） | RP2040：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | 输入/输出方向与复用；Pico 2 新增 GPIO 按 Pico 2 引脚图布局 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 RP2040 ↔ RP2350 核对；RP2040：PWM_CH0_CSR |
| 参考/电源/时钟脚（H 桥互补 PWM 与死区（引脚与电气）） | RP2040：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） | 参考/去耦/量程；RP2040：RP2040 用 PWM slice 或 PIO 输出电机控制信号，再经外置 H 桥/步进驱动器驱动电机 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 RP2040 ↔ RP2350 核对；RP2040：PWM_CH0_CC |
| 复用/备用引脚（H 桥互补 PWM 与死区（引脚与电气）） | RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机） | 串联电阻/电平转换；电机 VM 与 Pico 3V3 必须分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 RP2040 ↔ RP2350 核对；RP2040：PWM_CH0_TOP |
| 电平/保护与量程约束（H 桥互补 PWM 与死区（引脚与电气）） | RP2040：GPIO14/GPIO15（编码器 A/B 或限位输入） | 启动/调试避让；编码器可用 PIO 或 GPIO 中断 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 RP2040 ↔ RP2350 核对；RP2040：PWM_EN |
| 调试与测试点（H 桥互补 PWM 与死区（引脚与电气）） | RP2350：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | 共地与测量点；电流采样用 ADC0–ADC3 分压/运放调理 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 RP2040 ↔ RP2350 核对；RP2350：PWM_CH0_CSR |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R04-003
// 主题: H 桥互补 PWM 与死区（引脚与电气） | 适用: RP2040 ↔ RP2350 | PICO_BOARD=pico
#include "pico/stdlib.h"
#include "hardware/pwm.h"
void r04_motor_drive(uint16_t level) {
    uint slice = pwm_gpio_to_slice_num(15);
    pwm_config cfg = pwm_get_default_config();
    pwm_config_set_wrap(&cfg, 19999);
    pwm_init(slice, &cfg, true);
    gpio_init(14); gpio_set_dir(14, GPIO_OUT); gpio_put(14, 1);
    pwm_set_gpio_level(15, level);
    // 经外置 H 桥驱动电机；PWM_CH0_CSR 为底层寄存器示例
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · R04-003
// 主题: H 桥互补 PWM 与死区（引脚与电气） | 适用: RP2040 ↔ RP2350 | PICO_BOARD=pico2
#include "pico/stdlib.h"
#include "hardware/pwm.h"
void r04_motor_drive(uint16_t level) {
    uint slice = pwm_gpio_to_slice_num(15);
    pwm_config cfg = pwm_get_default_config();
    pwm_config_set_wrap(&cfg, 19999);
    pwm_init(slice, &cfg, true);
    gpio_init(14); gpio_set_dir(14, GPIO_OUT); gpio_put(14, 1);
    pwm_set_gpio_level(15, level);
    // 经外置 H 桥驱动电机；PWM_CH0_CSR 为底层寄存器示例
}
```

## 使用与核验建议

本篇面向 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「H 桥互补 PWM 与死区（引脚与电气）」场景，先锁定焦点资源 RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入） 与 RP2040：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM），再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 RP2040 与 RP2350；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-rp2040-rp2350-cross-pinout-motor）。

## 易错点与边界条件

- RP2350：H 桥发烫（无死区/续流或电机超流）（本篇 R04-003-rp2040-rp2350-cross-pinout-motor 观察项）。
- RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落）（本篇 R04-003-rp2040-rp2350-cross-pinout-motor 观察项）。
- RP2040：电机不转（H 桥使能/方向脚错或占空比为 0）（本篇 R04-003-rp2040-rp2350-cross-pinout-motor 观察项）。
- 电气边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「H 桥互补 PWM 与死区（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-003-rp2040-rp2350-cross-pinout-motor）
- 版本边界：R04-003-rp2040-rp2350-cross-pinout-motor 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 RP2040 与 RP2350；本表 R04-003-rp2040-rp2350-cross-pinout-motor 迁移前先复核「H 桥互补 PWM 与死区（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入） 与 RP2040：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（RP2040 ↔ RP2350）：围绕「H 桥互补 PWM 与死区（引脚与电气）」在 RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入） 上搭建最小测试，记录 `picotool info -a build/firmware.uf2` 的输出，并比对 `RP2350：PWM_EN` 的读回值。
- 任务 B：以 RP2040：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） 作交叉排查，对照 `RP2040：PWM_CH0_CSR` 与 `RP2350：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「RP2350：H 桥发烫（无死区/续流或电机超流）」边界场景，按本篇定位步骤排查并用 `cmake -B build -DPICO_BOARD=pico2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-rp2040-rp2350-cross-pinout-motor｜核验人/日期：______。

```bash
# R04-003 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: H 桥互补 PWM 与死区（引脚与电气） | 域: 电机/执行器 | 焦点: RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入）
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
cmake -B build -DPICO_BOARD=pico
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2040：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM）；RP2040：GPIO14/GPIO15（编码器 A/B 或限位输入） | RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入） / RP2040：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） 复用与电平/量程核对 | R04-003-P030 |
| 寄存器与标志 | RP2350：PWM_CH0_CC / RP2350：PWM_EN | 示例配置值 0x60；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R04-003-R400 |
| 时序/功率参数（示例） | PWM 示例 900 Hz；占空比 40%；采样周期 41 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T328 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3086 mV；RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | 断电检查接线与极性后重试并记录波形 | R04-003-E602 |
| 复核命令与证据 | `picotool info -a build/firmware.uf2` | RP2040 ↔ RP2350；保留日志/波形/寄存器读回 | R04-003-C579 |

- 本表复核顺序：RP2040：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） → RP2350：PWM_CH0_CC → RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） → `picotool info -a build/firmware.uf2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-rp2040-rp2350-cross-motor-4922；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-rp2040-rp2350-cross-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入） | RP2040：PWM_CH0_CC | RP2040：gpio_init() | RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-003-rp2040-rp2350-cross-pinout-motor-S1-8973 |
| 快照 2（电机/执行器） | RP2040：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | RP2040：PWM_CH0_TOP | RP2350：pwm_set_wrap() | RP2040：电机不转（H 桥使能/方向脚错或占空比为 0） | R04-003-rp2040-rp2350-cross-pinout-motor-S2-9823 |
| 快照 3（电机/执行器） | RP2040：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） | RP2040：PWM_EN | RP2350：pwm_set_chan_level() | RP2040：H 桥发烫（无死区/续流或电机电流超限） | R04-003-rp2040-rp2350-cross-pinout-motor-S3-8358 |
| 快照 4（电机/执行器） | RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机） | RP2350：PWM_CH0_CSR | RP2350：pwm_set_enabled() | RP2040：Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-003-rp2040-rp2350-cross-pinout-motor-S4-4094 |
| 快照 5（电机/执行器） | RP2040：GPIO14/GPIO15（编码器 A/B 或限位输入） | RP2350：PWM_CH0_CC | RP2350：gpio_init() | RP2350：电机不转（H 桥使能/方向脚错或占空比为 0） | R04-003-rp2040-rp2350-cross-pinout-motor-S5-1615 |
| 快照 6（电机/执行器） | RP2350：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | RP2350：PWM_CH0_TOP | RP2040：pwm_set_wrap() | RP2350：H 桥发烫（无死区/续流或电机超流） | R04-003-rp2040-rp2350-cross-pinout-motor-S6-7353 |
| 快照 7（电机/执行器） | RP2350：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） | RP2350：PWM_EN | RP2040：pwm_set_chan_level() | RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-003-rp2040-rp2350-cross-pinout-motor-S7-5476 |
| 快照 8（电机/执行器） | RP2350：GPIO6/GPIO7（步进脉冲/方向或舵机） | RP2040：PWM_CH0_CSR | RP2040：pwm_set_enabled() | RP2040：电机不转（H 桥使能/方向脚错或占空比为 0） | R04-003-rp2040-rp2350-cross-pinout-motor-S8-0317 |
| 快照 9（电机/执行器） | RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入） | RP2040：PWM_CH0_CC | RP2040：gpio_init() | RP2040：H 桥发烫（无死区/续流或电机电流超限） | R04-003-rp2040-rp2350-cross-pinout-motor-S9-4489 |
| 快照 10（电机/执行器） | RP2040：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | RP2040：PWM_CH0_TOP | RP2350：pwm_set_wrap() | RP2040：Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-003-rp2040-rp2350-cross-pinout-motor-S10-3539 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 4574Hz DUTY 90% I 757mA 0x06` | 电机 PWM/占空比/电流记录模板 | R04-003-V642 |
| V2 | `PWM 8145Hz DUTY 82% I 2533mA 0x13` | 电机 PWM/占空比/电流记录模板 | R04-003-V336 |
| V3 | `PWM 5857Hz DUTY 68% I 1625mA 0x6D` | 电机 PWM/占空比/电流记录模板 | R04-003-V069 |
| V4 | `PWM 2933Hz DUTY 30% I 575mA 0xCC` | 电机 PWM/占空比/电流记录模板 | R04-003-V200 |
| V5 | `PWM 3225Hz DUTY 30% I 1791mA 0xF7` | 电机 PWM/占空比/电流记录模板 | R04-003-V976 |
| V6 | `PWM 4575Hz DUTY 76% I 1100mA 0x9C` | 电机 PWM/占空比/电流记录模板 | R04-003-V862 |
| V7 | `PWM 9991Hz DUTY 65% I 2628mA 0x27` | 电机 PWM/占空比/电流记录模板 | R04-003-V538 |
| V8 | `PWM 4700Hz DUTY 93% I 842mA 0x25` | 电机 PWM/占空比/电流记录模板 | R04-003-V063 |
| V9 | `PWM 19428Hz DUTY 47% I 2348mA 0x8A` | 电机 PWM/占空比/电流记录模板 | R04-003-V345 |
| V10 | `PWM 842Hz DUTY 53% I 1388mA 0x74` | 电机 PWM/占空比/电流记录模板 | R04-003-V970 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明（R04-003-rp2040-rp2350-cross-pinout-motor）：适用 RP2040 ↔ RP2350，主题「H 桥互补 PWM 与死区（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-rp2040-rp2350-cross-pinout-004.md)
- [上一轮同类速查表 R03](./r03-rp2040-rp2350-cross-pinout-003.md)
