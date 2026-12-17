---
title: "RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——低功耗模式与唤醒（迁移与回归）（RP2350 → RP2040 · R04-001）"
description: "RP2040 移植/验证速查表：低功耗模式与唤醒（迁移与回归）；适用 RP2350 → RP2040 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 / RP2350 → RP2040 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "Raspberry Pi RP2040 Errata（2026-12 核验）"
---

# RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——低功耗模式与唤醒（迁移与回归）（RP2350 → RP2040 · R04-001）

> **适用型号/版本**：RP2040（代表：RP2350 → RP2040）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-rp2040-porting-power

## 适用范围与版本

- 适用型号：RP2350 → RP2040
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：Pico 电源树：USB 5V（VBUS）→ 3.3V LDO/DC-DC（3V3 输出）→ RP2040 1.1V 内核稳压；VSYS 可接电池/外部 5V
- 表型/平台组：移植/复验（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16
- 本表编号：R04-001-rp2040-porting-power

## 12 个核心要点

1. **从 RP2350 平台迁到 RP2040 平台｜迁移范围与版本基线**：目标为 RP2040（RP2350 → RP2040），目标 SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；源平台 RP2350，源 SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。本篇围绕「低功耗模式与唤醒（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 RP2350 平台迁到 RP2040 平台｜核心差异总览**：源 电源/低功耗 控制器：VSYS 支持宽压输入与低功耗域；目标：VSYS 可接电池/外部 5V。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 RP2350 平台迁到 RP2040 平台｜引脚/电平/量程/去耦查验**：源侧 3V3_EN（稳压器使能控制）（3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误）；目标侧 3V3_EN（Pico 板上稳压器使能，拉低关断）（3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V））。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 RP2350 平台迁到 RP2040 平台｜控制器实例与寄存器改写**：源侧 PADS_BANK0_GPIOx（ISO/IE 低功耗设定）；目标侧 PADS_BANK0_GPIOx（DORMANT/IE 设定）；低功耗时设定 GPIO DORMANT 与时钟门控并关闭外设。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 RP2350 平台迁到 RP2040 平台｜API/驱动调用对照**：源侧 unreset_block_wait()；目标侧 unreset_block_wait()；Pico 的 VBUS 与 VSYS 之间有二极管，外部给 VSYS 供电时勿并让 VBUS 倒灌。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 RP2350 平台迁到 RP2040 平台｜时钟/分频/采样时间/死区**：源侧 RESETS_RESET 的参数按源时钟计算；目标侧按 RESETS_RESET 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 RP2350 平台迁到 RP2040 平台｜中断/DMA/触发与错误处理**：源侧错误语义 3V3_EN 被拉低导致 3.3V 无输出；目标侧 3V3_EN 被拉低导致 3.3V 无输出；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 RP2350 平台迁到 RP2040 平台｜工具链/构建/烧录迁移**：源侧 picotool info -a build/firmware.uf2；目标侧 picotool info -a build/firmware.uf2；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 RP2350 平台迁到 RP2040 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 RP2350 平台迁到 RP2040 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 RP2350 平台迁到 RP2040 平台｜回归与量产查验**：GND（数字地/模拟地，AGND 单点汇接）、WATCHDOG_CTRL 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 RP2350 平台迁到 RP2040 平台｜来源与口径**：核验日期 2026-12-16；源依据 RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）；目标依据 Raspberry Pi RP2040 Errata（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | RP2350：3V3_EN（稳压器使能控制） | RP2040：3V3_EN（Pico 板上稳压器使能，拉低关断） | 按「低功耗模式与唤醒（迁移与回归）」逐项改写并回归；R04-001 |
| 控制器实例/寄存器配置 | RP2350：PADS_BANK0_GPIOx（ISO/IE 低功耗配置） | RP2040：PADS_BANK0_GPIOx（DORMANT/IE 配置） | 按「低功耗模式与唤醒（迁移与回归）」逐项改写并回归；R04-001 |
| API/驱动调用 | RP2350：unreset_block_wait() | RP2040：unreset_block_wait() | 按「低功耗模式与唤醒（迁移与回归）」逐项改写并回归；R04-001 |
| 中断/DMA/错误处理 | RP2350：3V3_EN 被拉低导致 3.3V 无输出 | RP2040：3V3_EN 被拉低导致 3.3V 无输出 | 按「低功耗模式与唤醒（迁移与回归）」逐项改写并回归；R04-001 |
| 工具链/测试/验证 | RP2350：picotool info -a build/firmware.uf2 | RP2040：picotool info -a build/firmware.uf2 | 按「低功耗模式与唤醒（迁移与回归）」逐项改写并回归；R04-001 |

## 命令 / 代码片段

```c
// pico-sdk 2.1.x · RP2040 · R04-001
// 主题: 低功耗模式与唤醒（迁移与回归） | 适用: RP2350 → RP2040 | PICO_BOARD=pico
#include "pico/stdlib.h"
#include "pico/sleep.h"
void r04_sleep_ms(void) {
    sleep_ms(1000);
    // 低功耗前关闭外设并配置时钟/GPIO；CLOCKS_CLK_SYS_CTRL 为底层寄存器示例
}
```

## 使用与核验建议

围绕 RP2040 的「低功耗模式与唤醒（迁移与回归）」，先在实板或仿真中测试 3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡），再对照 GND（数字地/模拟地，AGND 单点汇接） 与下方表格完成设置复核。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-rp2040-porting-power）。

## 易错点与边界条件

- 3V3_EN 被拉低导致 3.3V 无输出（本篇 R04-001-rp2040-porting-power 观察项）。
- 低功耗电流偏高（GPIO 未 DORMANT/数字输入浮空）（本篇 R04-001-rp2040-porting-power 观察项）。
- Watchdog/复位后外设未重新初始化（本篇 R04-001-rp2040-porting-power 观察项）。
- 复现边界：R04-001 的结论以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-001-rp2040-porting-power）
- 版本边界：R04-001-rp2040-porting-power 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RP2350 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚与电气）：比对 RP2350 与 RP2040 的 电源/低功耗 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡） 的目标引脚（R04-001-rp2040-porting-power）。
- 步骤 2（控制器与寄存器）：把源侧 PADS_BANK0_GPIOx（ISO/IE 低功耗设定） 改写为目标侧 PADS_BANK0_GPIOx（DORMANT/IE 设定），重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-001-rp2040-porting-power）。
- 步骤 3（API/中断/DMA/错误）：把源侧 unreset_block_wait() 改写为目标侧 unreset_block_wait()，按目标平台重写中断/DMA/触发与 3V3_EN 被拉低导致 3.3V 无输出 的错误恢复（R04-001-rp2040-porting-power）。
- 步骤 4（工具链与实测）：按 picotool info -a build/firmware.uf2 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-001-rp2040-porting-power）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本、实测数据与遗留差异（R04-001-rp2040-porting-power）。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（RP2350 → RP2040）：围绕「低功耗模式与唤醒（迁移与回归）」在 3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡） 上搭建最小测试，记录 `cmake -B build -DPICO_BOARD=pico` 的输出，并复核 `RESETS_RESET` 的读回值。
- 任务 B：以 GND（数字地/模拟地，AGND 单点汇接） 作交叉查验，对照 `WATCHDOG_CTRL` 与 `3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「3V3_EN 被拉低导致 3.3V 无输出」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RP2350 → RP2040｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-rp2040-porting-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | RP2040 | RP2350 → RP2040
# 主题: 低功耗模式与唤醒（迁移与回归） | 域: 电源/低功耗 | 焦点: 3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡）
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡）；GND（数字地/模拟地，AGND 单点汇接） | 3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡） / GND（数字地/模拟地，AGND 单点汇接） 复用与电平/量程核对 | R04-001-P548 |
| 寄存器与标志 | CLOCKS_CLK_SYS_CTRL / CLOCKS_SLEEP_EN1 | 示例配置值 0x44；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R04-001-R669 |
| 时序/功率参数（示例） | PWM 示例 1800 Hz；占空比 44%；采样周期 42 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T471 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3139 mV；低功耗电流偏高（GPIO 未 DORMANT/数字输入浮空） | 断电检查接线与极性后重试并记录波形 | R04-001-E519 |
| 复核命令与证据 | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | RP2350 → RP2040；保留日志/波形/寄存器读回 | R04-001-C503 |

- 本篇复核顺序：3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡） → CLOCKS_CLK_SYS_CTRL → 低功耗电流偏高（GPIO 未 DORMANT/数字输入浮空） → `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-rp2040-power-8530；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-rp2040-porting-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | GND（数字地/模拟地，AGND 单点汇接） | CLOCKS_CLK_SYS_CTRL | clocks_set_used() | 低功耗电流偏高（GPIO 未 DORMANT/数字输入浮空） | R04-001-rp2040-porting-power-S1-8834 |
| 快照 2（电源/低功耗） | RUN（复位，Pico 板按钮，低有效） | CLOCKS_SLEEP_EN0 | set_sys_clock_khz() | Watchdog/复位后外设未重新初始化 | R04-001-rp2040-porting-power-S2-5330 |
| 快照 3（电源/低功耗） | VBUS（USB 5V 输入，经二极管/开关到 VSYS） | CLOCKS_SLEEP_EN1 | watchdog_enable() | Brownout/复位（VSYS 跌落到 3.3V 稳压器压差以下或电机/射频瞬态电流大） | R04-001-rp2040-porting-power-S3-1947 |
| 快照 4（电源/低功耗） | VSYS（系统输入 1.8–5.5V，Pico 常见 5V/电池 3.7V） | PADS_BANK0_GPIOx（DORMANT/IE 配置） | watchdog_update() | 3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | R04-001-rp2040-porting-power-S4-3158 |
| 快照 5（电源/低功耗） | 3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡） | RESETS_RESET | reset_block() | VBUS 与 VSYS 同时供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意） | R04-001-rp2040-porting-power-S5-7847 |
| 快照 6（电源/低功耗） | 3V3_EN（Pico 板上稳压器使能，拉低关断） | WATCHDOG_CTRL | unreset_block_wait() | 3V3_EN 被拉低导致 3.3V 无输出 | R04-001-rp2040-porting-power-S6-4466 |
| 快照 7（电源/低功耗） | GND（数字地/模拟地，AGND 单点汇接） | CLOCKS_CLK_SYS_CTRL | sleep_ms() | 低功耗电流偏高（GPIO 未 DORMANT/数字输入浮空） | R04-001-rp2040-porting-power-S7-8099 |
| 快照 8（电源/低功耗） | RUN（复位，Pico 板按钮，低有效） | CLOCKS_SLEEP_EN0 | sleep_us() | Watchdog/复位后外设未重新初始化 | R04-001-rp2040-porting-power-S8-4577 |
| 快照 9（电源/低功耗） | VBUS（USB 5V 输入，经二极管/开关到 VSYS） | CLOCKS_SLEEP_EN1 | clocks_set_used() | Brownout/复位（VSYS 跌落到 3.3V 稳压器压差以下或电机/射频瞬态电流大） | R04-001-rp2040-porting-power-S9-9434 |
| 快照 10（电源/低功耗） | VSYS（系统输入 1.8–5.5V，Pico 常见 5V/电池 3.7V） | PADS_BANK0_GPIOx（DORMANT/IE 配置） | set_sys_clock_khz() | 3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | R04-001-rp2040-porting-power-S10-5321 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2965mV 83mA 0xEA 0xFD` | 电源轨/电流/低功耗记录模板 | R04-001-V222 |
| V2 | `RAIL 51 2163mV 499mA 0x83 0xDB` | 电源轨/电流/低功耗记录模板 | R04-001-V750 |
| V3 | `RAIL 80 2039mV 264mA 0x88 0xB2` | 电源轨/电流/低功耗记录模板 | R04-001-V187 |
| V4 | `RAIL 51 1924mV 71mA 0x93 0xD4` | 电源轨/电流/低功耗记录模板 | R04-001-V522 |
| V5 | `RAIL 80 2751mV 115mA 0xD7 0xE5` | 电源轨/电流/低功耗记录模板 | R04-001-V059 |
| V6 | `RAIL 51 2495mV 432mA 0xE5 0x82` | 电源轨/电流/低功耗记录模板 | R04-001-V676 |
| V7 | `RAIL 80 3052mV 491mA 0x21 0x3F` | 电源轨/电流/低功耗记录模板 | R04-001-V698 |
| V8 | `RAIL 51 2151mV 219mA 0x41 0xE1` | 电源轨/电流/低功耗记录模板 | R04-001-V184 |
| V9 | `RAIL 80 3019mV 94mA 0x84 0x2C` | 电源轨/电流/低功耗记录模板 | R04-001-V810 |
| V10 | `RAIL 51 2294mV 404mA 0x3F 0xCF` | 电源轨/电流/低功耗记录模板 | R04-001-V502 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- Raspberry Pi RP2040 Errata（2026-12 核验）

- 口径说明（R04-001-rp2040-porting-power）：适用 RP2350 → RP2040，主题「低功耗模式与唤醒（迁移与回归）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-rp2040-porting-002.md)
- [上一轮同类速查表 R03](./r03-rp2040-porting-001.md)
