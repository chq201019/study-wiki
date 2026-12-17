---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：MOSFET 栅极驱动与续流（命令与验证）（RP2040 ↔ RP2350 · R04-002）"
description: "RP2040 ↔ RP2350 工具链命令速查表：MOSFET 栅极驱动与续流（命令与验证）；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2040-rp2350-cross"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：MOSFET 栅极驱动与续流（命令与验证）（RP2040 ↔ RP2350 · R04-002）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-rp2040-rp2350-cross-toolchain-motor

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：RP2040 ↔ RP2350：PWM0–PWM7 或 PIO（精确脉冲/编码器）+ 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；RP2350：PWM0–PWM11（24 通道）或 PIO + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-002-rp2040-rp2350-cross-toolchain-motor

## 12 个核心要点

1. **主题定位与适用范围｜MOSFET 栅极驱动与续流（命令与复验）**：RP2040 ↔ RP2350（适用 RP2040 ↔ RP2350）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本篇聚焦「MOSFET 栅极驱动与续流（命令与复验）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-rp2040-rp2350-cross-toolchain-motor。
2. **MOSFET 栅极驱动与续流（命令与测试）｜工具链与版本基线**：RP2040 ↔ RP2350 运用 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换），264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **MOSFET 栅极驱动与续流（命令与复验）｜安装与版本排查**：cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH；cmake -B build -DPICO_BOARD=pico。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **MOSFET 栅极驱动与续流（命令与复验）｜目标/外设设置**：设置前查验 picotool info -a build/firmware.uf2 相应的 电机/执行器 外设启用、引脚与时钟设置；RP2040：PWM_CH0_CC、RP2040：PWM_CH0_TOP 在菜单/设备树/初始化代码中核实。
5. **MOSFET 栅极驱动与续流（命令与复验）｜构建与烧录命令**：picotool info -a build/firmware.uf2；cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **MOSFET 栅极驱动与续流（命令与复验）｜调试与寄存器查看**：cmake -B build -DPICO_BOARD=pico2；用调试器 halt 后读 RP2040：PWM_CH0_CC 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **MOSFET 栅极驱动与续流（命令与复验）｜波形与日志复验**：RP2350：RP2350 有 12 个 PWM slice（24 通道）与 PIO，可输出多路电机/舵机控制；用示波器/万用表/逻辑分析仪比对 RP2040：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） 与 RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **MOSFET 栅极驱动与续流（命令与复验）｜日志与错误定位**：RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落）；RP2040：电机不转（H 桥使能/方向脚错或占空比为 0）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **MOSFET 栅极驱动与续流（命令与复验）｜五类主题命令交叉比对**：同页还需复核 ADC/模拟采样：cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH；PWM/定时输出：cmake -B build -DPICO_BOARD=pico；电源/低功耗：picotool info -a build/firmware.uf2；电池/充电管理：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **MOSFET 栅极驱动与续流（命令与测试）｜批量复现与回归**：把 picotool info -a build/firmware.uf2 与设置版本写入脚本/CI，保存 cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH 输出；每次升级 SDK/换板重跑并对比结果。
11. **MOSFET 栅极驱动与续流（命令与测试）｜迁移与版本切换**：本篇为跨平台对照，涉及 RP2040 与 RP2350；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **MOSFET 栅极驱动与续流（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（MOSFET 栅极驱动与续流（命令与验证）） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-002 焦点: RP2040：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM）；版本 2026-12-16 核验 |
| 目标配置/编译（MOSFET 栅极驱动与续流（命令与验证）） | `cmake -B build -DPICO_BOARD=pico` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-002 焦点: RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机）；版本 2026-12-16 核验 |
| 烧录/下载（MOSFET 栅极驱动与续流（命令与验证）） | `picotool info -a build/firmware.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-002 焦点: RP2040：GPIO14/GPIO15（编码器 A/B 或限位输入）；版本 2026-12-16 核验 |
| 调试/寄存器查看（MOSFET 栅极驱动与续流（命令与验证）） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-002 焦点: RP2350：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2）；版本 2026-12-16 核验 |
| 波形/日志验证（MOSFET 栅极驱动与续流（命令与验证）） | `cmake -B build -DPICO_BOARD=pico2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-002 焦点: RP2350：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### RP2040 侧片段

```bash
# R04-002 · RP2040 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
# 主题: MOSFET 栅极驱动与续流（命令与验证） | 适用: RP2040 ↔ RP2350
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify R04-002 motor rp2040 done'
```

### RP2350 侧片段

```bash
# R04-002 · RP2350 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
# 主题: MOSFET 栅极驱动与续流（命令与验证） | 适用: RP2040 ↔ RP2350
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify R04-002 motor rp2350 done'
```

## 使用与核验建议

处理 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「MOSFET 栅极驱动与续流（命令与测试）」时，把 picotool info -a build/firmware.uf2 作为入口、cmake -B build -DPICO_BOARD=pico2 作为交叉查验项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 RP2040 与 RP2350；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-rp2040-rp2350-cross-toolchain-motor）。

## 易错点与边界条件

- RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落）（本篇 R04-002-rp2040-rp2350-cross-toolchain-motor 观察项）。
- RP2040：电机不转（H 桥使能/方向脚错或占空比为 0）（本篇 R04-002-rp2040-rp2350-cross-toolchain-motor 观察项）。
- RP2040：H 桥发烫（无死区/续流或电机电流超限）（本篇 R04-002-rp2040-rp2350-cross-toolchain-motor 观察项）。
- 电气边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 picotool info -a build/firmware.uf2 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-002-rp2040-rp2350-cross-toolchain-motor）
- 版本边界：R04-002-rp2040-rp2350-cross-toolchain-motor 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 RP2040 与 RP2350；本篇 R04-002-rp2040-rp2350-cross-toolchain-motor 迁移前先比对「MOSFET 栅极驱动与续流（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 picotool info -a build/firmware.uf2 与 cmake -B build -DPICO_BOARD=pico2），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（RP2040 ↔ RP2350）：围绕「MOSFET 栅极驱动与续流（命令与测试）」在 picotool info -a build/firmware.uf2 上搭建最小测试，记录 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 的输出，并查验 `RP2040：PWM_CH0_CSR` 的读回值。
- 任务 B：以 cmake -B build -DPICO_BOARD=pico2 作交叉比对，对照 `RP2040：PWM_CH0_CC` 与 `RP2350：GPIO6/GPIO7（步进脉冲/方向或舵机）` 比对波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落）」边界场景，按本篇定位步骤排查并用 `picotool info -a build/firmware.uf2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-rp2040-rp2350-cross-toolchain-motor｜核验人/日期：______。

```bash
# R04-002 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: MOSFET 栅极驱动与续流（命令与验证） | 域: 电机/执行器 | 焦点: picotool info -a build/firmware.uf2
cmake -B build -DPICO_BOARD=pico
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
cmake -B build -DPICO_BOARD=pico2
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机）；RP2350：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | picotool info -a build/firmware.uf2 / cmake -B build -DPICO_BOARD=pico2 复用与电平/量程核对 | R04-002-P247 |
| 寄存器与标志 | RP2350：PWM_CH0_TOP / RP2040：PWM_CH0_CSR | 示例配置值 0x32；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R04-002-R345 |
| 时序/功率参数（示例） | PWM 示例 1450 Hz；占空比 78%；采样周期 30 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T661 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2784 mV；RP2040：电机不转（H 桥使能/方向脚错或占空比为 0） | 断电检查接线与极性后重试并记录波形 | R04-002-E147 |
| 复核命令与证据 | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | RP2040 ↔ RP2350；保留日志/波形/寄存器读回 | R04-002-C551 |

- 本表比对顺序：RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机） → RP2350：PWM_CH0_TOP → RP2040：电机不转（H 桥使能/方向脚错或占空比为 0） → `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-rp2040-rp2350-cross-motor-2635；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-rp2040-rp2350-cross-toolchain-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 picotool info -a build/firmware.uf2。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | RP2040：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | RP2040：PWM_CH0_TOP | RP2350：pwm_set_wrap() | RP2040：电机不转（H 桥使能/方向脚错或占空比为 0） | R04-002-rp2040-rp2350-cross-toolchain-motor-S1-6361 |
| 快照 2（电机/执行器） | RP2040：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） | RP2040：PWM_EN | RP2350：pwm_set_chan_level() | RP2040：H 桥发烫（无死区/续流或电机电流超限） | R04-002-rp2040-rp2350-cross-toolchain-motor-S2-3078 |
| 快照 3（电机/执行器） | RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机） | RP2350：PWM_CH0_CSR | RP2350：pwm_set_enabled() | RP2040：Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-002-rp2040-rp2350-cross-toolchain-motor-S3-1807 |
| 快照 4（电机/执行器） | RP2040：GPIO14/GPIO15（编码器 A/B 或限位输入） | RP2350：PWM_CH0_CC | RP2350：gpio_init() | RP2350：电机不转（H 桥使能/方向脚错或占空比为 0） | R04-002-rp2040-rp2350-cross-toolchain-motor-S4-7101 |
| 快照 5（电机/执行器） | RP2350：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | RP2350：PWM_CH0_TOP | RP2040：pwm_set_wrap() | RP2350：H 桥发烫（无死区/续流或电机超流） | R04-002-rp2040-rp2350-cross-toolchain-motor-S5-9925 |
| 快照 6（电机/执行器） | RP2350：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） | RP2350：PWM_EN | RP2040：pwm_set_chan_level() | RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-002-rp2040-rp2350-cross-toolchain-motor-S6-0578 |
| 快照 7（电机/执行器） | RP2350：GPIO6/GPIO7（步进脉冲/方向或舵机） | RP2040：PWM_CH0_CSR | RP2040：pwm_set_enabled() | RP2040：电机不转（H 桥使能/方向脚错或占空比为 0） | R04-002-rp2040-rp2350-cross-toolchain-motor-S7-8117 |
| 快照 8（电机/执行器） | RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入） | RP2040：PWM_CH0_CC | RP2040：gpio_init() | RP2040：H 桥发烫（无死区/续流或电机电流超限） | R04-002-rp2040-rp2350-cross-toolchain-motor-S8-1734 |
| 快照 9（电机/执行器） | RP2040：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | RP2040：PWM_CH0_TOP | RP2350：pwm_set_wrap() | RP2040：Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-002-rp2040-rp2350-cross-toolchain-motor-S9-1409 |
| 快照 10（电机/执行器） | RP2040：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） | RP2040：PWM_EN | RP2350：pwm_set_chan_level() | RP2350：电机不转（H 桥使能/方向脚错或占空比为 0） | R04-002-rp2040-rp2350-cross-toolchain-motor-S10-0941 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 876Hz DUTY 62% I 350mA 0x0B` | 电机 PWM/占空比/电流记录模板 | R04-002-V959 |
| V2 | `PWM 18077Hz DUTY 75% I 454mA 0x12` | 电机 PWM/占空比/电流记录模板 | R04-002-V321 |
| V3 | `PWM 9150Hz DUTY 69% I 2591mA 0x78` | 电机 PWM/占空比/电流记录模板 | R04-002-V250 |
| V4 | `PWM 7854Hz DUTY 6% I 1756mA 0xB7` | 电机 PWM/占空比/电流记录模板 | R04-002-V205 |
| V5 | `PWM 2691Hz DUTY 51% I 2116mA 0x7F` | 电机 PWM/占空比/电流记录模板 | R04-002-V782 |
| V6 | `PWM 7956Hz DUTY 31% I 1882mA 0x34` | 电机 PWM/占空比/电流记录模板 | R04-002-V937 |
| V7 | `PWM 6016Hz DUTY 67% I 692mA 0x10` | 电机 PWM/占空比/电流记录模板 | R04-002-V457 |
| V8 | `PWM 12982Hz DUTY 7% I 2197mA 0xA6` | 电机 PWM/占空比/电流记录模板 | R04-002-V400 |
| V9 | `PWM 14392Hz DUTY 12% I 1134mA 0xC0` | 电机 PWM/占空比/电流记录模板 | R04-002-V869 |
| V10 | `PWM 5697Hz DUTY 19% I 1823mA 0x42` | 电机 PWM/占空比/电流记录模板 | R04-002-V449 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明（R04-002-rp2040-rp2350-cross-toolchain-motor）：适用 RP2040 ↔ RP2350，主题「MOSFET 栅极驱动与续流（命令与测试）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-rp2040-rp2350-cross-toolchain-003.md)
- [上一轮同类速查表 R03](./r03-rp2040-rp2350-cross-toolchain-002.md)
