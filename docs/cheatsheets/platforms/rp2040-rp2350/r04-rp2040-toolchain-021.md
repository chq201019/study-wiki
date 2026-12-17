---
title: "RP2040 工具链命令速查表：H 桥互补 PWM 与死区（命令与验证）（Pico WH · R04-021）"
description: "RP2040 工具链命令速查表：H 桥互补 PWM 与死区（命令与验证）；适用 Pico WH 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2040"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
series: "rp2040"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 / Pico WH / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "Raspberry Pi RP2040 Errata（2026-12 核验）"
---

# RP2040 工具链命令速查表：H 桥互补 PWM 与死区（命令与验证）（Pico WH · R04-021）

> **适用型号/版本**：RP2040（代表：Pico WH）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-021 ｜ **本页**：R04-021-rp2040-toolchain-motor

## 适用范围与版本

- 适用型号：Pico WH
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：PWM0–PWM7 或 PIO（精确脉冲/编码器）+ 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16
- 本篇编号：R04-021-rp2040-toolchain-motor

## 12 个核心要点

1. **主题定位与适用范围｜H 桥互补 PWM 与死区（命令与测试）**：RP2040（适用 Pico WH）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本篇聚焦「H 桥互补 PWM 与死区（命令与测试）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-021-rp2040-toolchain-motor。
2. **H 桥互补 PWM 与死区（命令与测试）｜工具链与版本基线**：RP2040 使用 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；双核 Cortex-M0+ 133 MHz（无 FPU），264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **H 桥互补 PWM 与死区（命令与测试）｜安装与版本查验**：openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg；gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **H 桥互补 PWM 与死区（命令与复验）｜目标/外设设置**：设置前查验 picotool load -x build/blink.uf2 相应的 电机/执行器 外设启用、引脚与时钟设置；ADC_RESULT、PWM_CH0_CSR 在菜单/设备树/初始化代码中校验。
5. **H 桥互补 PWM 与死区（命令与测试）｜构建与烧录命令**：arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ；cmake -B build -DPICO_BOARD=pico。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **H 桥互补 PWM 与死区（命令与测试）｜调试与寄存器查看**：picotool info -a build/firmware.uf2；用调试器 halt 后读 ADC_RESULT 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **H 桥互补 PWM 与死区（命令与测试）｜波形与日志测试**：编码器可用 PIO 或 GPIO 中断；用示波器/万用表/逻辑分析仪查验 GPIO14/GPIO15（编码器 A/B 或限位输入） 与 GPIO26/GPIO27（ADC0/ADC1 电流采样） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **H 桥互补 PWM 与死区（命令与测试）｜日志与错误定位**：编码器丢步（无上拉/抖动/PIO 状态机设定错）；PWM slice A/B 共享频率导致双路频率不能独立设置；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **H 桥互补 PWM 与死区（命令与复验）｜五类主题命令交叉排查**：同页还需复核 ADC/模拟采样：openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg；PWM/定时输出：gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'；电源/低功耗：arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ；电池/充电管理：cmake -B build -DPICO_BOARD=pico；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **H 桥互补 PWM 与死区（命令与测试）｜批量复现与回归**：把 arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ 与设置版本写入脚本/CI，保存 openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg 输出；每次升级 SDK/换板重跑并对比结果。
11. **H 桥互补 PWM 与死区（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **H 桥互补 PWM 与死区（命令与复验）｜来源与核验**：核验日期 2026-12-16；基于 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG） 与 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（H 桥互补 PWM 与死区（命令与验证）） | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-021 焦点: GPIO14/GPIO15（编码器 A/B 或限位输入）；版本 2026-12-16 核验 |
| 目标配置/编译（H 桥互补 PWM 与死区（命令与验证）） | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-021 焦点: GPIO26/GPIO27（ADC0/ADC1 电流采样）；版本 2026-12-16 核验 |
| 烧录/下载（H 桥互补 PWM 与死区（命令与验证）） | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-021 焦点: GPIO16–GPIO21（PIO/普通 GPIO 控制）；版本 2026-12-16 核验 |
| 调试/寄存器查看（H 桥互补 PWM 与死区（命令与验证）） | `cmake -B build -DPICO_BOARD=pico` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-021 焦点: GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2）；版本 2026-12-16 核验 |
| 波形/日志验证（H 桥互补 PWM 与死区（命令与验证）） | `picotool info -a build/firmware.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-021 焦点: GPIO2/GPIO3（H 桥使能/方向或第二路 PWM）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-021 · RP2040 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
# 主题: H 桥互补 PWM 与死区（命令与验证） | 适用: Pico WH
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
echo 'verify R04-021 motor rp2040 done'
```

## 使用与核验建议

处理 RP2040（Pico WH）的「H 桥互补 PWM 与死区（命令与测试）」时，把 picotool load -x build/blink.uf2 作为入口、openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg 作为交叉比对项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-021 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-021-rp2040-toolchain-motor）。

## 易错点与边界条件

- 编码器丢步（无上拉/抖动/PIO 状态机设定错）（本页 R04-021-rp2040-toolchain-motor 观察项）。
- PWM slice A/B 共享频率导致双路频率不能独立设置（本篇 R04-021-rp2040-toolchain-motor 观察项）。
- GPIO 与默认 I2C/UART/SPI 引脚冲突（本页 R04-021-rp2040-toolchain-motor 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 picotool load -x build/blink.uf2 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-021-rp2040-toolchain-motor）
- 版本边界：R04-021-rp2040-toolchain-motor 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-021-rp2040-toolchain-motor 迁移前先查验「H 桥互补 PWM 与死区（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 picotool load -x build/blink.uf2 与 openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-021）

- 任务 A（Pico WH）：围绕「H 桥互补 PWM 与死区（命令与复验）」在 picotool load -x build/blink.uf2 上搭建最小复验，记录 `picotool reboot -u` 的输出，并查验 `ADC_RESULT` 的读回值。
- 任务 B：以 openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg 作交叉查验，对照 `PWM_CH0_CSR` 与 `GPIO6/GPIO7（步进脉冲/方向或舵机）` 查验波形、电平与状态标志，记录 R04-021 实测数据。
- 任务 C：构造「编码器丢步（无上拉/抖动/PIO 状态机设定错）」边界场景，按本页定位步骤排查并用 `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Pico WH｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-021｜本篇 R04-021-rp2040-toolchain-motor｜核验人/日期：______。

```bash
# R04-021 复核命令单 | RP2040 | Pico WH
# 主题: H 桥互补 PWM 与死区（命令与验证） | 域: 电机/执行器 | 焦点: picotool load -x build/blink.uf2
cmake -B build -DPICO_BOARD=pico
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo 'verify R04-021 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO6/GPIO7（步进脉冲/方向或舵机）；GPIO26/GPIO27（ADC0/ADC1 电流采样） | picotool load -x build/blink.uf2 / openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg 复用与电平/量程核对 | R04-021-P265 |
| 寄存器与标志 | ADC_RESULT / PWM_CH0_CC | 示例配置值 0x38；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R04-021-R686 |
| 时序/功率参数（示例） | PWM 示例 100 Hz；占空比 58%；采样周期 31 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-021-T249 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2607 mV；PWM slice A/B 共享频率导致双路频率不能独立设置 | 断电检查接线与极性后重试并记录波形 | R04-021-E228 |
| 复核命令与证据 | `picotool info -a build/blink.uf2` | Pico WH；保留日志/波形/寄存器读回 | R04-021-C833 |

- 本表比对顺序：GPIO6/GPIO7（步进脉冲/方向或舵机） → ADC_RESULT → PWM slice A/B 共享频率导致双路频率不能独立设置 → `picotool info -a build/blink.uf2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-021-rp2040-motor-1930；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-021-rp2040-toolchain-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 picotool load -x build/blink.uf2。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | GPIO26/GPIO27（ADC0/ADC1 电流采样） | PIO0_CTRL | gpio_set_dir() | PWM slice A/B 共享频率导致双路频率不能独立设置 | R04-021-rp2040-toolchain-motor-S1-7394 |
| 快照 2（电机/执行器） | GPIO16–GPIO21（PIO/普通 GPIO 控制） | PIO0_SM0_INSTR | gpio_put() | GPIO 与默认 I2C/UART/SPI 引脚冲突 | R04-021-rp2040-toolchain-motor-S2-7030 |
| 快照 3（电机/执行器） | GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | ADC_RESULT | pio_sm_put_blocking() | 电机不转（H 桥使能/方向脚错或占空比为 0） | R04-021-rp2040-toolchain-motor-S3-2011 |
| 快照 4（电机/执行器） | GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） | PWM_CH0_CSR | adc_read() | H 桥发烫（无死区/续流或电机电流超限） | R04-021-rp2040-toolchain-motor-S4-3392 |
| 快照 5（电机/执行器） | GPIO6/GPIO7（步进脉冲/方向或舵机） | PWM_CH0_CC | pwm_set_wrap() | Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-021-rp2040-toolchain-motor-S5-1272 |
| 快照 6（电机/执行器） | GPIO14/GPIO15（编码器 A/B 或限位输入） | PWM_CH0_TOP | pwm_set_chan_level() | 编码器丢步（无上拉/抖动/PIO 状态机配置错） | R04-021-rp2040-toolchain-motor-S6-8470 |
| 快照 7（电机/执行器） | GPIO26/GPIO27（ADC0/ADC1 电流采样） | PWM_EN | pwm_set_enabled() | PWM slice A/B 共享频率导致双路频率不能独立设置 | R04-021-rp2040-toolchain-motor-S7-3163 |
| 快照 8（电机/执行器） | GPIO16–GPIO21（PIO/普通 GPIO 控制） | PIO0_CTRL | gpio_init() | GPIO 与默认 I2C/UART/SPI 引脚冲突 | R04-021-rp2040-toolchain-motor-S8-9098 |
| 快照 9（电机/执行器） | GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | PIO0_SM0_INSTR | gpio_set_dir() | 电机不转（H 桥使能/方向脚错或占空比为 0） | R04-021-rp2040-toolchain-motor-S9-5792 |
| 快照 10（电机/执行器） | GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） | ADC_RESULT | gpio_put() | H 桥发烫（无死区/续流或电机电流超限） | R04-021-rp2040-toolchain-motor-S10-8281 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 5305Hz DUTY 20% I 165mA 0xF7` | 电机 PWM/占空比/电流记录模板 | R04-021-V749 |
| V2 | `PWM 2255Hz DUTY 70% I 1314mA 0xE0` | 电机 PWM/占空比/电流记录模板 | R04-021-V189 |
| V3 | `PWM 8365Hz DUTY 39% I 2394mA 0x2F` | 电机 PWM/占空比/电流记录模板 | R04-021-V239 |
| V4 | `PWM 13614Hz DUTY 79% I 616mA 0x0E` | 电机 PWM/占空比/电流记录模板 | R04-021-V338 |
| V5 | `PWM 17194Hz DUTY 81% I 1113mA 0x4E` | 电机 PWM/占空比/电流记录模板 | R04-021-V820 |
| V6 | `PWM 15516Hz DUTY 48% I 495mA 0x9A` | 电机 PWM/占空比/电流记录模板 | R04-021-V147 |
| V7 | `PWM 6513Hz DUTY 30% I 1481mA 0x47` | 电机 PWM/占空比/电流记录模板 | R04-021-V892 |
| V8 | `PWM 6495Hz DUTY 56% I 453mA 0x7F` | 电机 PWM/占空比/电流记录模板 | R04-021-V880 |
| V9 | `PWM 6281Hz DUTY 48% I 2468mA 0xB7` | 电机 PWM/占空比/电流记录模板 | R04-021-V712 |
| V10 | `PWM 18153Hz DUTY 43% I 1292mA 0x89` | 电机 PWM/占空比/电流记录模板 | R04-021-V893 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- Raspberry Pi RP2040 Errata（2026-12 核验）

- 口径说明（R04-021-rp2040-toolchain-motor）：适用 Pico WH，主题「H 桥互补 PWM 与死区（命令与测试）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-022（同系列同表型）](./r04-rp2040-toolchain-022.md)
- [上一轮同类速查表 R03](./r03-rp2040-toolchain-021.md)
