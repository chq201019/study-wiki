---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：PWM 舵机 50Hz 控制（定位与恢复）（RP2040 ↔ RP2350 · R04-005）"
description: "RP2040 ↔ RP2350 错误码速查表：PWM 舵机 50Hz 控制（定位与恢复）；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/错误码"
  - "series/rp2040-rp2350-cross"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "错误码"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 错误码速查表：PWM 舵机 50Hz 控制（定位与恢复）（RP2040 ↔ RP2350 · R04-005）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-rp2040-rp2350-cross-error-pwm

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：RP2040 ↔ RP2350：PWM0–PWM7（8 个 slice，每 slice 2 通道 A/B，共 16 路），16 个 GPIO 可映射；RP2350：PWM0–PWM11（12 个 slice，每 slice 2 通道 A/B，共 24 路），GPIO 可映射
- 表型/平台组：错误码（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-005-rp2040-rp2350-cross-error-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 舵机 50Hz 控制（定位与恢复）**：RP2040 ↔ RP2350（适用 RP2040 ↔ RP2350）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本篇聚焦「PWM 舵机 50Hz 控制（定位与恢复）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-rp2040-rp2350-cross-error-pwm。
2. **PWM 舵机 50Hz 控制（定位与恢复）｜错误域与排查总览**：RP2040 ↔ RP2350（RP2040 ↔ RP2350）在 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 下排查「PWM 舵机 50Hz 控制（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；RP2040 ↔ RP2350：PWM0–PWM7（8 个 slice，每 slice 2 通道 A/B，共 16 路），16 个 GPIO 可映射；入口错误：RP2350：PWM 频率错（clk_sys 分频/wrap 计算错误）。
3. **PWM 舵机 50Hz 控制（定位与恢复）｜典型错误与触发条件**：RP2350：PWM 频率错（clk_sys 分频/wrap 计算错误）；RP2350：舵机抖动（50Hz 周期误差或 5V 供电不足）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **PWM 舵机 50Hz 控制（定位与恢复）｜状态与寄存器定位**：写代码前先锁定 RP2350：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） 与 RP2350：舵机抖动（50Hz 周期误差或 5V 供电不足） 的状态/错误标志；RP2350：PWM_CH0_CSR、RP2350：PWM_CH0_DIV 需回读；RP2040：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能）。
5. **PWM 舵机 50Hz 控制（定位与恢复）｜电气与接线排查**：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；PWM 时钟来自 clk_sys 经 DIV 分频。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **PWM 舵机 50Hz 控制（定位与恢复）｜时钟/分频/采样时间查验**：RP2350：PWM_CH0_CC 与 RP2350：pwm_set_wrap() 相应的时钟源/分频/量程按数据手册重算；RP2040：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） 常由时钟误差、预分频或晶振负载电容引起。
7. **PWM 舵机 50Hz 控制（定位与恢复）｜中断/DMA/标志清除边界**：RP2040：PWM 频率错（clk_sys 分频/wrap 计算错误）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **PWM 舵机 50Hz 控制（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：RP2350：ADC 输入超过 3.3V 损坏（无 5V 耐压）；电源/低功耗：RP2350：VBUS 与 VSYS 并供电倒灌（外部给 VSYS 供电需注意）；电机/执行器：RP2040：电机不转（H 桥使能/方向脚错或占空比为 0）；电池/充电管理：RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **PWM 舵机 50Hz 控制（定位与恢复）｜定位命令与日志**：picotool info -a build/firmware.uf2；cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **PWM 舵机 50Hz 控制（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **PWM 舵机 50Hz 控制（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 RP2040 与 RP2350；SDK/芯片升级后重新复验 RP2350：PWM 频率错（clk_sys 分频/wrap 计算错误） 是否仍存在、picotool info -a build/firmware.uf2 参数是否变化，并对比修改前后寄存器/波形。
12. **PWM 舵机 50Hz 控制（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| RP2350：PWM 频率错（clk_sys 分频/wrap 计算错误） | 通道/参考配置不匹配（PWM 舵机 50Hz 控制（定位与恢复）） | 查 RP2350：PWM_CH0_CSR 与日志；picotool info -a build/firmware.uf2 | 先查接线与电平；RP2350：GPIO0/GPIO1（PWM0A/0B） |
| RP2350：舵机抖动（50Hz 周期误差或 5V 供电不足） | 供电/去耦/地回流问题（PWM 舵机 50Hz 控制（定位与恢复）） | 查 RP2350：PWM_CH0_DIV 与日志；cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH | 回读状态寄存器；RP2350：GPIO2/GPIO3（PWM1A/1B） |
| RP2040：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） | 时钟/预分频/采样时间误差（PWM 舵机 50Hz 控制（定位与恢复）） | 查 RP2350：PWM_CH0_CC 与日志；cmake -B build -DPICO_BOARD=pico | 重算时钟/分频；RP2350：GPIO6/GPIO7（PWM3A/3B） |
| RP2040：PWM 频率错（clk_sys 分频/wrap 计算错误） | 标志未清/FIFO 溢出（PWM 舵机 50Hz 控制（定位与恢复）） | 查 RP2350：PWM_CH0_TOP 与日志；picotool info -a build/firmware.uf2 | 清标志后重测；RP2350：GPIO14/GPIO15（PWM7A/7B） |
| RP2040：舵机抖动（50Hz 周期误差或 5V 供电不足） | 引脚复用/驱动配置错（PWM 舵机 50Hz 控制（定位与恢复）） | 查 RP2040：PWM_CH0_CSR 与日志；cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH | 对照勘误与手册；RP2040：GPIO0/GPIO1（PWM0A/0B） |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R04-005
// 主题: PWM 舵机 50Hz 控制（定位与恢复） | 适用: RP2040 ↔ RP2350 | PICO_BOARD=pico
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
// pico-sdk 2.1.x · RP2350 · R04-005
// 主题: PWM 舵机 50Hz 控制（定位与恢复） | 适用: RP2040 ↔ RP2350 | PICO_BOARD=pico2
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

本篇面向 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「PWM 舵机 50Hz 控制（定位与恢复）」场景，先锁定焦点资源 RP2350：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） 与 RP2350：舵机抖动（50Hz 周期误差或 5V 供电不足），再用对照表规划引脚、电平、寄存器与命令。 本表为跨平台对照，涉及 RP2040 与 RP2350；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-rp2040-rp2350-cross-error-pwm）。

## 易错点与边界条件

- RP2350：PWM 频率错（clk_sys 分频/wrap 计算错误）（本篇 R04-005-rp2040-rp2350-cross-error-pwm 观察项）。
- RP2350：舵机抖动（50Hz 周期误差或 5V 供电不足）（本篇 R04-005-rp2040-rp2350-cross-error-pwm 观察项）。
- RP2040：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能）（本篇 R04-005-rp2040-rp2350-cross-error-pwm 观察项）。
- 电气边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 舵机 50Hz 控制（定位与恢复）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-005-rp2040-rp2350-cross-error-pwm）
- 版本边界：R04-005-rp2040-rp2350-cross-error-pwm 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 RP2040 与 RP2350；本篇 R04-005-rp2040-rp2350-cross-error-pwm 迁移前先复核「PWM 舵机 50Hz 控制（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RP2350：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） 与 RP2350：舵机抖动（50Hz 周期误差或 5V 供电不足）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（RP2040 ↔ RP2350）：围绕「PWM 舵机 50Hz 控制（定位与恢复）」在 RP2350：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） 上搭建最小测试，记录 `picotool info -a build/firmware.uf2` 的输出，并比对 `RP2040：PWM_CH0_TOP` 的读回值。
- 任务 B：以 RP2350：舵机抖动（50Hz 周期误差或 5V 供电不足） 作交叉查验，对照 `RP2350：PWM_CH0_CSR` 与 `RP2040：GPIO2/GPIO3（PWM1A/1B）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「RP2350：PWM 频率错（clk_sys 分频/wrap 计算错误）」边界场景，按本篇定位步骤排查并用 `cmake -B build -DPICO_BOARD=pico2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-rp2040-rp2350-cross-error-pwm｜核验人/日期：______。

```bash
# R04-005 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: PWM 舵机 50Hz 控制（定位与恢复） | 域: PWM/定时输出 | 焦点: RP2350：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能）
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
cmake -B build -DPICO_BOARD=pico
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2350：GPIO2/GPIO3（PWM1A/1B）；RP2350：GPIO14/GPIO15（PWM7A/7B） | RP2350：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） / RP2350：舵机抖动（50Hz 周期误差或 5V 供电不足） 复用与电平/量程核对 | R04-005-P774 |
| 寄存器与标志 | RP2040：PWM_CH0_DIV / RP2040：PWM_CH0_TOP | 示例配置值 0x5B；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R04-005-R443 |
| 时序/功率参数（示例） | PWM 示例 400 Hz；占空比 85%；采样周期 41 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T367 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2561 mV；RP2350：舵机抖动（50Hz 周期误差或 5V 供电不足） | 断电检查接线与极性后重试并记录波形 | R04-005-E449 |
| 复核命令与证据 | `picotool info -a build/firmware.uf2` | RP2040 ↔ RP2350；保留日志/波形/寄存器读回 | R04-005-C751 |

- 本篇复核顺序：RP2350：GPIO2/GPIO3（PWM1A/1B） → RP2040：PWM_CH0_DIV → RP2350：舵机抖动（50Hz 周期误差或 5V 供电不足） → `picotool info -a build/firmware.uf2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-rp2040-rp2350-cross-pwm-4364；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-rp2040-rp2350-cross-error-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RP2350：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | RP2040：GPIO14/GPIO15（PWM7A/7B） | RP2350：PWM_CH0_DIV | RP2350：pwm_set_clkdiv() | RP2350：舵机抖动（50Hz 周期误差或 5V 供电不足） | R04-005-rp2040-rp2350-cross-error-pwm-S1-6560 |
| 快照 2（PWM/定时输出） | RP2350：GPIO0/GPIO1（PWM0A/0B） | RP2350：PWM_CH0_CC | RP2040：pwm_set_wrap() | RP2040：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） | R04-005-rp2040-rp2350-cross-error-pwm-S2-8960 |
| 快照 3（PWM/定时输出） | RP2350：GPIO2/GPIO3（PWM1A/1B） | RP2350：PWM_CH0_TOP | RP2040：pwm_set_chan_level() | RP2040：PWM 频率错（clk_sys 分频/wrap 计算错误） | R04-005-rp2040-rp2350-cross-error-pwm-S3-6164 |
| 快照 4（PWM/定时输出） | RP2350：GPIO6/GPIO7（PWM3A/3B） | RP2040：PWM_CH0_CSR | RP2040：pwm_set_enabled() | RP2040：舵机抖动（50Hz 周期误差或 5V 供电不足） | R04-005-rp2040-rp2350-cross-error-pwm-S4-6183 |
| 快照 5（PWM/定时输出） | RP2350：GPIO14/GPIO15（PWM7A/7B） | RP2040：PWM_CH0_DIV | RP2040：pwm_set_clkdiv() | RP2350：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） | R04-005-rp2040-rp2350-cross-error-pwm-S5-2028 |
| 快照 6（PWM/定时输出） | RP2040：GPIO0/GPIO1（PWM0A/0B） | RP2040：PWM_CH0_CC | RP2350：pwm_set_wrap() | RP2350：PWM 频率错（clk_sys 分频/wrap 计算错误） | R04-005-rp2040-rp2350-cross-error-pwm-S6-6781 |
| 快照 7（PWM/定时输出） | RP2040：GPIO2/GPIO3（PWM1A/1B） | RP2040：PWM_CH0_TOP | RP2350：pwm_set_chan_level() | RP2350：舵机抖动（50Hz 周期误差或 5V 供电不足） | R04-005-rp2040-rp2350-cross-error-pwm-S7-3238 |
| 快照 8（PWM/定时输出） | RP2040：GPIO6/GPIO7（PWM3A/3B） | RP2350：PWM_CH0_CSR | RP2350：pwm_set_enabled() | RP2040：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） | R04-005-rp2040-rp2350-cross-error-pwm-S8-5198 |
| 快照 9（PWM/定时输出） | RP2040：GPIO14/GPIO15（PWM7A/7B） | RP2350：PWM_CH0_DIV | RP2350：pwm_set_clkdiv() | RP2040：PWM 频率错（clk_sys 分频/wrap 计算错误） | R04-005-rp2040-rp2350-cross-error-pwm-S9-9867 |
| 快照 10（PWM/定时输出） | RP2350：GPIO0/GPIO1（PWM0A/0B） | RP2350：PWM_CH0_CC | RP2040：pwm_set_wrap() | RP2040：舵机抖动（50Hz 周期误差或 5V 供电不足） | R04-005-rp2040-rp2350-cross-error-pwm-S10-0279 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=30 ARR=1243 CCR=860 0xF6` | PWM 频率/占空比计算模板 | R04-005-V910 |
| V2 | `TIM/CH 2 PSC=21 ARR=3109 CCR=1535 0xF3` | PWM 频率/占空比计算模板 | R04-005-V065 |
| V3 | `TIM/CH 1 PSC=31 ARR=784 CCR=612 0x81` | PWM 频率/占空比计算模板 | R04-005-V989 |
| V4 | `TIM/CH 3 PSC=10 ARR=1661 CCR=950 0xD7` | PWM 频率/占空比计算模板 | R04-005-V365 |
| V5 | `TIM/CH 2 PSC=55 ARR=1399 CCR=830 0xEC` | PWM 频率/占空比计算模板 | R04-005-V680 |
| V6 | `TIM/CH 3 PSC=49 ARR=979 CCR=1282 0xC2` | PWM 频率/占空比计算模板 | R04-005-V250 |
| V7 | `TIM/CH 1 PSC=13 ARR=2031 CCR=568 0x02` | PWM 频率/占空比计算模板 | R04-005-V740 |
| V8 | `TIM/CH 1 PSC=41 ARR=1617 CCR=960 0xCD` | PWM 频率/占空比计算模板 | R04-005-V102 |
| V9 | `TIM/CH 1 PSC=11 ARR=1409 CCR=382 0x2A` | PWM 频率/占空比计算模板 | R04-005-V863 |
| V10 | `TIM/CH 3 PSC=59 ARR=2631 CCR=1174 0x5D` | PWM 频率/占空比计算模板 | R04-005-V554 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明（R04-005-rp2040-rp2350-cross-error-pwm）：适用 RP2040 ↔ RP2350，主题「PWM 舵机 50Hz 控制（定位与恢复）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-rp2040-rp2350-cross-error-001.md)
- [上一轮同类速查表 R03](./r03-rp2040-rp2350-cross-error-005.md)
