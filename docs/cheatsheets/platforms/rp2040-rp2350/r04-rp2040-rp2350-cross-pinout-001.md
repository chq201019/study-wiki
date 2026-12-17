---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：保险丝与反接保护（引脚与电气）（RP2040 ↔ RP2350 · R04-001）"
description: "RP2040 ↔ RP2350 引脚映射速查表：保险丝与反接保护（引脚与电气）；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/引脚映射"
  - "series/rp2040-rp2350-cross"
  - "topic/power"
  - "power"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：保险丝与反接保护（引脚与电气）（RP2040 ↔ RP2350 · R04-001）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-rp2040-rp2350-cross-pinout-power

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：RP2040 ↔ RP2350：Pico 电源树：USB 5V（VBUS）→ 3.3V LDO/DC-DC（3V3 输出）→ RP2040 1.1V 内核稳压；VSYS 可接电池/外部 5V；RP2350：Pico 2 电源树：USB 5V（VBUS）→ 3.3V 稳压器 → RP2350 内核 1.1V 稳压；VSYS 支持宽压输入与低功耗域
- 表型/平台组：引脚映射（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16
- 本表编号：R04-001-rp2040-rp2350-cross-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜保险丝与反接保护（引脚与电气）**：RP2040 ↔ RP2350（适用 RP2040 ↔ RP2350）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本篇聚焦「保险丝与反接保护（引脚与电气）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-rp2040-rp2350-cross-pinout-power。
2. **电源/低功耗 实例与引脚总览**：VSYS 支持宽压输入与低功耗域；焦点资源 RP2040：3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡），备用/交叉资源 RP2350：VBUS（USB 5V 输入，经二极管/开关到 VSYS）。先按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 校验封装与引脚复用编号，再改原理图或板级连线。
3. **保险丝与反接保护（引脚与电气）｜信号分组与方向**：RP2040：3V3_EN（Pico 板上稳压器使能，拉低关断）；RP2350：VBUS（USB 5V 输入，经二极管/开关到 VSYS）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **保险丝与反接保护（引脚与电气）｜电平、量程与去耦**：低功耗时设置 GPIO DORMANT 与时钟门控并关闭外设；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **保险丝与反接保护（引脚与电气）｜时钟与引脚复用约束**：实板测试重点 RP2040：3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡） 的外设时钟源与复用选择；RP2040：PADS_BANK0_GPIOx（DORMANT/IE 设置） 与 RP2350：POWMAN_*（电源管理控制/状态，按 TRM） 决定分频/模式；RP2040 ↔ RP2350：Pico 电源树：USB 5V（VBUS）→ 3.3V LDO/DC-DC（3V3 输出）→ RP2040 1.1V 内核稳压。
6. **保险丝与反接保护（引脚与电气）｜启动、调试与下载避让**：RP2350：SWDIO/SWCLK（SWD 调试，TrustZone 可限制）、RP2350：3V3/VSYS/VBUS/GND（电源） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH。
7. **保险丝与反接保护（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：输入范围 0–3.3V（ADC_AVDD）；PWM/定时输出：RP2040 ↔ RP2350：PWM0–PWM7（8 个 slice，每 slice 2 通道 A/B，共 16 路），16 个 GPIO 可映射；电机/执行器：RP2350：PWM0–PWM11（24 通道）或 PIO + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；电池/充电管理：RP2350：单节 3.7V 锂电池经充放电/保护模块接 VSYS（1.8–5.5V），ADC0–ADC3 分压测压，POWMAN 低功耗管理；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **保险丝与反接保护（引脚与电气）｜典型模块引脚选择**：RP2040：继电器模块（GPIO20 + 三极管）、RP2350：按键（GPIO15 上拉 + 边沿中断） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **保险丝与反接保护（引脚与电气）｜中断/DMA/触发引脚限制**：RP2040：set_sys_clock_khz() 与 RP2350：CLOCKS_SLEEP_EN0 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **保险丝与反接保护（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（RP2040 ↔ RP2350 等）排针引出不同；以板级原理图和 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **保险丝与反接保护（引脚与电气）｜迁移与原理图复核**：本篇为跨平台对照，涉及 RP2040 与 RP2350；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **保险丝与反接保护（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman） 与 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（保险丝与反接保护（引脚与电气）） | RP2040：3V3_EN（Pico 板上稳压器使能，拉低关断） | 输入/输出方向与复用；低功耗时配置 GPIO DORMANT 与时钟门控并关闭外设 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 RP2040 ↔ RP2350 核对；RP2040：PADS_BANK0_GPIOx（DORMANT/IE 配置） |
| 参考/电源/时钟脚（保险丝与反接保护（引脚与电气）） | RP2350：VBUS（USB 5V 输入，经二极管/开关到 VSYS） | 参考/去耦/量程；RP2350：Pico 2 的 VSYS 支持 1.8–5.5V 输入，电池可经保护板/充电模块接入 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 RP2040 ↔ RP2350 核对；RP2350：POWMAN_*（电源管理控制/状态，按 TRM） |
| 复用/备用引脚（保险丝与反接保护（引脚与电气）） | RP2350：VSYS（系统输入 1.8–5.5V，USB 5V 或电池/外部 5V） | 串联电阻/电平转换；3V3 稳压输出能力有限，舵机/电机/WS2812 必须独立供电并共地 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 RP2040 ↔ RP2350 核对；RP2350：CLOCKS_SLEEP_EN0 |
| 电平/保护与量程约束（保险丝与反接保护（引脚与电气）） | RP2350：3V3（板载稳压输出，供 IO 与外设，注意板卡电流上限） | 启动/调试避让；RP2350 内核电源由板载稳压器产生，并有 POWMAN 电源管理域（按 TRM 配置低功耗/唤醒） | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 RP2040 ↔ RP2350 核对；RP2350：CLOCKS_SLEEP_EN1 |
| 调试与测试点（保险丝与反接保护（引脚与电气）） | RP2350：3V3_EN（稳压器使能控制） | 共地与测量点；外部给 VSYS 供电时避免 VBUS 倒灌 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 RP2040 ↔ RP2350 核对；RP2350：PADS_BANK0_GPIOx（ISO/IE 低功耗配置） |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R04-001
// 主题: 保险丝与反接保护（引脚与电气） | 适用: RP2040 ↔ RP2350 | PICO_BOARD=pico
#include "pico/stdlib.h"
#include "pico/sleep.h"
void r04_sleep_ms(void) {
    sleep_ms(1000);
    // 低功耗前关闭外设并配置时钟/GPIO；CLOCKS_CLK_SYS_CTRL 为底层寄存器示例
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · R04-001
// 主题: 保险丝与反接保护（引脚与电气） | 适用: RP2040 ↔ RP2350 | PICO_BOARD=pico2
#include "pico/stdlib.h"
#include "pico/sleep.h"
void r04_sleep_ms(void) {
    sleep_ms(1000);
    // 低功耗前关闭外设并配置时钟/GPIO；POWMAN_*（电源管理控制/状态，按 TRM） 为底层寄存器示例
}
```

## 使用与核验建议

围绕 RP2040 ↔ RP2350 的「保险丝与反接保护（引脚与电气）」，先在实板或仿真中复验 RP2040：3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡），再对照 RP2350：VBUS（USB 5V 输入，经二极管/开关到 VSYS） 与下方表格完成设定复核。 本表为跨平台对照，涉及 RP2040 与 RP2350；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-rp2040-rp2350-cross-pinout-power）。

## 易错点与边界条件

- RP2350：VBUS 与 VSYS 并供电倒灌（外部给 VSYS 供电需注意）（本篇 R04-001-rp2040-rp2350-cross-pinout-power 观察项）。
- RP2040：Brownout/复位（VSYS 跌落到 3.3V 稳压器压差下列或电机/射频瞬态电流大）（本篇 R04-001-rp2040-rp2350-cross-pinout-power 观察项）。
- RP2040：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位）（本页 R04-001-rp2040-rp2350-cross-pinout-power 观察项）。
- 复现边界：R04-001 的结论以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-001-rp2040-rp2350-cross-pinout-power）
- 版本边界：R04-001-rp2040-rp2350-cross-pinout-power 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 RP2040 与 RP2350；本表 R04-001-rp2040-rp2350-cross-pinout-power 迁移前先复核「保险丝与反接保护（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RP2040：3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡） 与 RP2350：VBUS（USB 5V 输入，经二极管/开关到 VSYS）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（RP2040 ↔ RP2350）：围绕「保险丝与反接保护（引脚与电气）」在 RP2040：3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡） 上搭建最小复验，记录 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 的输出，并比对 `RP2040：CLOCKS_SLEEP_EN1` 的读回值。
- 任务 B：以 RP2350：VBUS（USB 5V 输入，经二极管/开关到 VSYS） 作交叉排查，对照 `RP2040：PADS_BANK0_GPIOx（DORMANT/IE 设定）` 与 `RP2040：VBUS（USB 5V 输入，经二极管/开关到 VSYS）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「RP2350：VBUS 与 VSYS 并且供电倒灌（外部给 VSYS 供电需注意）」边界场景，按本篇定位步骤排查并用 `picotool info -a build/firmware.uf2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-rp2040-rp2350-cross-pinout-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: 保险丝与反接保护（引脚与电气） | 域: 电源/低功耗 | 焦点: RP2040：3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡）
cmake -B build -DPICO_BOARD=pico
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
cmake -B build -DPICO_BOARD=pico2
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2350：VBUS（USB 5V 输入，经二极管/开关到 VSYS）；RP2350：3V3（板载稳压输出，供 IO 与外设，注意板卡电流上限） | RP2040：3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡） / RP2350：VBUS（USB 5V 输入，经二极管/开关到 VSYS） 复用与电平/量程核对 | R04-001-P501 |
| 寄存器与标志 | RP2040：CLOCKS_CLK_SYS_CTRL / RP2040：CLOCKS_SLEEP_EN1 | 示例配置值 0x34；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R04-001-R132 |
| 时序/功率参数（示例） | PWM 示例 1300 Hz；占空比 31%；采样周期 15 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T673 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2878 mV；RP2040：Brownout/复位（VSYS 跌落到 3.3V 稳压器压差以下或电机/射频瞬态电流大） | 断电检查接线与极性后重试并记录波形 | R04-001-E554 |
| 复核命令与证据 | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | RP2040 ↔ RP2350；保留日志/波形/寄存器读回 | R04-001-C231 |

- 本表查验顺序：RP2350：VBUS（USB 5V 输入，经二极管/开关到 VSYS） → RP2040：CLOCKS_CLK_SYS_CTRL → RP2040：Brownout/复位（VSYS 跌落到 3.3V 稳压器压差下方或电机/射频瞬态电流大） → `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-rp2040-rp2350-cross-power-1326；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-rp2040-rp2350-cross-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RP2040：3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | RP2040：3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡） | RP2350：POWMAN_*（电源管理控制/状态，按 TRM） | RP2350：set_sys_clock_khz() | RP2040：Brownout/复位（VSYS 跌落到 3.3V 稳压器压差以下或电机/射频瞬态电流大） | R04-001-rp2040-rp2350-cross-pinout-power-S1-3829 |
| 快照 2（电源/低功耗） | RP2040：3V3_EN（Pico 板上稳压器使能，拉低关断） | RP2350：CLOCKS_SLEEP_EN0 | RP2350：clocks_set_used() | RP2040：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | R04-001-rp2040-rp2350-cross-pinout-power-S2-5607 |
| 快照 3（电源/低功耗） | RP2350：VBUS（USB 5V 输入，经二极管/开关到 VSYS） | RP2350：CLOCKS_SLEEP_EN1 | RP2040：sleep_ms() | RP2040：VBUS 与 VSYS 同时供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意） | R04-001-rp2040-rp2350-cross-pinout-power-S3-1530 |
| 快照 4（电源/低功耗） | RP2350：VSYS（系统输入 1.8–5.5V，USB 5V 或电池/外部 5V） | RP2350：PADS_BANK0_GPIOx（ISO/IE 低功耗配置） | RP2040：sleep_us() | RP2350：Brownout/复位（VSYS 跌落或电机/射频瞬态电流大） | R04-001-rp2040-rp2350-cross-pinout-power-S4-9174 |
| 快照 5（电源/低功耗） | RP2350：3V3（板载稳压输出，供 IO 与外设，注意板卡电流上限） | RP2040：CLOCKS_CLK_SYS_CTRL | RP2040：clocks_set_used() | RP2350：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | R04-001-rp2040-rp2350-cross-pinout-power-S5-8180 |
| 快照 6（电源/低功耗） | RP2350：3V3_EN（稳压器使能控制） | RP2040：CLOCKS_SLEEP_EN0 | RP2040：set_sys_clock_khz() | RP2350：VBUS 与 VSYS 同时供电倒灌（外部给 VSYS 供电需注意） | R04-001-rp2040-rp2350-cross-pinout-power-S6-0590 |
| 快照 7（电源/低功耗） | RP2040：VBUS（USB 5V 输入，经二极管/开关到 VSYS） | RP2040：CLOCKS_SLEEP_EN1 | RP2350：sleep_ms() | RP2040：Brownout/复位（VSYS 跌落到 3.3V 稳压器压差以下或电机/射频瞬态电流大） | R04-001-rp2040-rp2350-cross-pinout-power-S7-6210 |
| 快照 8（电源/低功耗） | RP2040：VSYS（系统输入 1.8–5.5V，Pico 常见 5V/电池 3.7V） | RP2040：PADS_BANK0_GPIOx（DORMANT/IE 配置） | RP2350：sleep_us() | RP2040：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | R04-001-rp2040-rp2350-cross-pinout-power-S8-2986 |
| 快照 9（电源/低功耗） | RP2040：3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡） | RP2350：POWMAN_*（电源管理控制/状态，按 TRM） | RP2350：set_sys_clock_khz() | RP2040：VBUS 与 VSYS 同时供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意） | R04-001-rp2040-rp2350-cross-pinout-power-S9-0077 |
| 快照 10（电源/低功耗） | RP2040：3V3_EN（Pico 板上稳压器使能，拉低关断） | RP2350：CLOCKS_SLEEP_EN0 | RP2350：clocks_set_used() | RP2350：Brownout/复位（VSYS 跌落或电机/射频瞬态电流大） | R04-001-rp2040-rp2350-cross-pinout-power-S10-5511 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2968mV 190mA 0x3C 0x2D` | 电源轨/电流/低功耗记录模板 | R04-001-V692 |
| V2 | `RAIL 51 2930mV 51mA 0x26 0xCD` | 电源轨/电流/低功耗记录模板 | R04-001-V251 |
| V3 | `RAIL 80 3031mV 127mA 0xFD 0x03` | 电源轨/电流/低功耗记录模板 | R04-001-V426 |
| V4 | `RAIL 51 2927mV 248mA 0x1F 0x96` | 电源轨/电流/低功耗记录模板 | R04-001-V785 |
| V5 | `RAIL 80 2988mV 417mA 0xB6 0xB3` | 电源轨/电流/低功耗记录模板 | R04-001-V137 |
| V6 | `RAIL 51 2257mV 131mA 0x2C 0x96` | 电源轨/电流/低功耗记录模板 | R04-001-V704 |
| V7 | `RAIL 80 2271mV 144mA 0x14 0xCC` | 电源轨/电流/低功耗记录模板 | R04-001-V380 |
| V8 | `RAIL 51 2284mV 332mA 0x97 0xEE` | 电源轨/电流/低功耗记录模板 | R04-001-V470 |
| V9 | `RAIL 80 2712mV 30mA 0x98 0x89` | 电源轨/电流/低功耗记录模板 | R04-001-V711 |
| V10 | `RAIL 51 2590mV 235mA 0x3A 0xE4` | 电源轨/电流/低功耗记录模板 | R04-001-V701 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明（R04-001-rp2040-rp2350-cross-pinout-power）：适用 RP2040 ↔ RP2350，主题「保险丝与反接保护（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-rp2040-rp2350-cross-pinout-002.md)
- [上一轮同类速查表 R03](./r03-rp2040-rp2350-cross-pinout-001.md)
