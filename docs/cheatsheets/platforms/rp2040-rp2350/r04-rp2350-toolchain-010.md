---
title: "RP2350 工具链命令速查表：主电源输入与稳压（命令与验证）（Pimoroni Pico Plus 2 · R04-010）"
description: "RP2350 工具链命令速查表：主电源输入与稳压（命令与验证）；适用 Pimoroni Pico Plus 2 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2350"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
series: "rp2350"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2350 / Pimoroni Pico Plus 2 / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
  - "RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）"
---

# RP2350 工具链命令速查表：主电源输入与稳压（命令与验证）（Pimoroni Pico Plus 2 · R04-010）

> **适用型号/版本**：RP2350（代表：Pimoroni Pico Plus 2）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-010 ｜ **本页**：R04-010-rp2350-toolchain-power

## 适用范围与版本

- 适用型号：Pimoroni Pico Plus 2
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：Pico 2 电源树：USB 5V（VBUS）→ 3.3V 稳压器 → RP2350 内核 1.1V 稳压；VSYS 支持宽压输入与低功耗域
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2350）
- 核验日期：2026-12-16
- 本篇编号：R04-010-rp2350-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜主电源输入与稳压（命令与复验）**：RP2350（适用 Pimoroni Pico Plus 2）以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为工具链，本篇聚焦「主电源输入与稳压（命令与复验）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-010-rp2350-toolchain-power。
2. **主电源输入与稳压（命令与测试）｜工具链与版本基线**：RP2350 运用 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换），520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **主电源输入与稳压（命令与测试）｜安装与版本查验**：picotool info -a build/blink.uf2；picotool load -x build/blink.uf2。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **主电源输入与稳压（命令与复验）｜目标/外设设定**：写代码前先锁定 cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH 相应的 电源/低功耗 外设启用、引脚与时钟设定；POWMAN_*（电源管理控制/状态，按 TRM）、CLOCKS_SLEEP_EN0 在菜单/设备树/初始化代码中校验。
5. **主电源输入与稳压（命令与测试）｜构建与烧录命令**：picotool reboot -u；openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **主电源输入与稳压（命令与测试）｜调试与寄存器查看**：gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'；用调试器 halt 后读 POWMAN_*（电源管理控制/状态，按 TRM） 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **主电源输入与稳压（命令与测试）｜波形与日志测试**：低功耗前后按 pico-sdk 设置时钟与 GPIO ISO；用示波器/万用表/逻辑分析仪比对 VBUS（USB 5V 输入，经二极管/开关到 VSYS） 与 VSYS（系统输入 1.8–5.5V，USB 5V 或电池/外部 5V） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **主电源输入与稳压（命令与复验）｜日志与错误定位**：Brownout/复位（VSYS 跌落或电机/射频瞬态电流大）；3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **主电源输入与稳压（命令与测试）｜五类主题命令交叉排查**：同页还需复核 ADC/模拟采样：picotool info -a build/blink.uf2；PWM/定时输出：picotool load -x build/blink.uf2；电机/执行器：picotool reboot -u；电池/充电管理：openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **主电源输入与稳压（命令与测试）｜批量复现与回归**：把 picotool reboot -u 与设置版本写入脚本/CI，保存 picotool info -a build/blink.uf2 输出；每次升级 SDK/换板重跑并对比结果。
11. **主电源输入与稳压（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **主电源输入与稳压（命令与复验）｜来源与核验**：核验日期 2026-12-16；根据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（主电源输入与稳压（命令与验证）） | `picotool info -a build/blink.uf2` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R04-010 焦点: VBUS（USB 5V 输入，经二极管/开关到 VSYS）；版本 2026-12-16 核验 |
| 目标配置/编译（主电源输入与稳压（命令与验证）） | `picotool load -x build/blink.uf2` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R04-010 焦点: VSYS（系统输入 1.8–5.5V，USB 5V 或电池/外部 5V）；版本 2026-12-16 核验 |
| 烧录/下载（主电源输入与稳压（命令与验证）） | `picotool reboot -u` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R04-010 焦点: 3V3（板载稳压输出，供 IO 与外设，注意板卡电流上限）；版本 2026-12-16 核验 |
| 调试/寄存器查看（主电源输入与稳压（命令与验证）） | `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R04-010 焦点: 3V3_EN（稳压器使能控制）；版本 2026-12-16 核验 |
| 波形/日志验证（主电源输入与稳压（命令与验证）） | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R04-010 焦点: GND/AGND（数字地/模拟地单点汇接）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-010 · RP2350 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
# 主题: 主电源输入与稳压（命令与验证） | 适用: Pimoroni Pico Plus 2
cmake -B build -DPICO_BOARD=pico2
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
echo 'verify R04-010 power rp2350 done'
```

## 使用与核验建议

本篇面向 RP2350（Pimoroni Pico Plus 2）的「主电源输入与稳压（命令与复验）」场景，先锁定焦点资源 cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH 与 picotool info -a build/blink.uf2，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-010-rp2350-toolchain-power）。

## 易错点与边界条件

- Brownout/复位（VSYS 跌落或电机/射频瞬态电流大）（本页 R04-010-rp2350-toolchain-power 观察项）。
- 3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位）（本篇 R04-010-rp2350-toolchain-power 观察项）。
- VBUS 与 VSYS 并供电倒灌（外部给 VSYS 供电需注意）（本篇 R04-010-rp2350-toolchain-power 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「主电源输入与稳压（命令与测试）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-010-rp2350-toolchain-power）
- 版本边界：R04-010-rp2350-toolchain-power 以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-010-rp2350-toolchain-power 迁移前先查验「主电源输入与稳压（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH 与 picotool info -a build/blink.uf2），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-010）

- 任务 A（Pimoroni Pico Plus 2）：围绕「主电源输入与稳压（命令与测试）」在 cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH 上搭建最小测试，记录 `ninja -C build` 的输出，并复核 `CLOCKS_SLEEP_EN0` 的读回值。
- 任务 B：以 picotool info -a build/blink.uf2 作交叉排查，对照 `CLOCKS_SLEEP_EN1` 与 `RUN（复位，低有效）` 排查波形、电平与状态标志，记录 R04-010 实测数据。
- 任务 C：构造「Brownout/复位（VSYS 跌落或电机/射频瞬态电流大）」边界场景，按本篇定位步骤排查并用 `picotool load -x build/blink.uf2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Pimoroni Pico Plus 2｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-010｜本篇 R04-010-rp2350-toolchain-power｜核验人/日期：______。

```bash
# R04-010 复核命令单 | RP2350 | Pimoroni Pico Plus 2
# 主题: 主电源输入与稳压（命令与验证） | 域: 电源/低功耗 | 焦点: cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
cmake -B build -DPICO_BOARD=pico2
echo 'verify R04-010 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RUN（复位，低有效）；VSYS（系统输入 1.8–5.5V，USB 5V 或电池/外部 5V） | cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH / picotool info -a build/blink.uf2 复用与电平/量程核对 | R04-010-P423 |
| 寄存器与标志 | PADS_BANK0_GPIOx（ISO/IE 低功耗配置） / WATCHDOG_CTRL | 示例配置值 0x57；按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 读回 | R04-010-R252 |
| 时序/功率参数（示例） | PWM 示例 450 Hz；占空比 14%；采样周期 10 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-010-T366 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2551 mV；3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | 断电检查接线与极性后重试并记录波形 | R04-010-E101 |
| 复核命令与证据 | `picotool info -a build/firmware.uf2` | Pimoroni Pico Plus 2；保留日志/波形/寄存器读回 | R04-010-C897 |

- 本表复核顺序：RUN（复位，低有效） → PADS_BANK0_GPIOx（ISO/IE 低功耗设定） → 3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） → `picotool info -a build/firmware.uf2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-010-rp2350-power-0168；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-010-rp2350-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | VSYS（系统输入 1.8–5.5V，USB 5V 或电池/外部 5V） | PADS_BANK0_GPIOx（ISO/IE 低功耗配置） | unreset_block_wait() | 3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | R04-010-rp2350-toolchain-power-S1-3762 |
| 快照 2（电源/低功耗） | 3V3（板载稳压输出，供 IO 与外设，注意板卡电流上限） | RESETS_RESET | sleep_ms() | VBUS 与 VSYS 同时供电倒灌（外部给 VSYS 供电需注意） | R04-010-rp2350-toolchain-power-S2-6072 |
| 快照 3（电源/低功耗） | 3V3_EN（稳压器使能控制） | WATCHDOG_CTRL | sleep_us() | 3V3_EN 被拉低导致 3.3V 无输出 | R04-010-rp2350-toolchain-power-S3-6570 |
| 快照 4（电源/低功耗） | GND/AGND（数字地/模拟地单点汇接） | POWMAN_*（电源管理控制/状态，按 TRM） | set_sys_clock_khz() | 低功耗电流偏高（GPIO 未 ISO/DORMANT、外设时钟未关） | R04-010-rp2350-toolchain-power-S4-5185 |
| 快照 5（电源/低功耗） | RUN（复位，低有效） | CLOCKS_SLEEP_EN0 | clocks_set_used() | 内核电压/时钟切换配置错误导致启动失败 | R04-010-rp2350-toolchain-power-S5-0638 |
| 快照 6（电源/低功耗） | VBUS（USB 5V 输入，经二极管/开关到 VSYS） | CLOCKS_SLEEP_EN1 | watchdog_enable() | Brownout/复位（VSYS 跌落或电机/射频瞬态电流大） | R04-010-rp2350-toolchain-power-S6-3684 |
| 快照 7（电源/低功耗） | VSYS（系统输入 1.8–5.5V，USB 5V 或电池/外部 5V） | PADS_BANK0_GPIOx（ISO/IE 低功耗配置） | watchdog_update() | 3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | R04-010-rp2350-toolchain-power-S7-3555 |
| 快照 8（电源/低功耗） | 3V3（板载稳压输出，供 IO 与外设，注意板卡电流上限） | RESETS_RESET | reset_block() | VBUS 与 VSYS 同时供电倒灌（外部给 VSYS 供电需注意） | R04-010-rp2350-toolchain-power-S8-9214 |
| 快照 9（电源/低功耗） | 3V3_EN（稳压器使能控制） | WATCHDOG_CTRL | unreset_block_wait() | 3V3_EN 被拉低导致 3.3V 无输出 | R04-010-rp2350-toolchain-power-S9-8721 |
| 快照 10（电源/低功耗） | GND/AGND（数字地/模拟地单点汇接） | POWMAN_*（电源管理控制/状态，按 TRM） | sleep_ms() | 低功耗电流偏高（GPIO 未 ISO/DORMANT、外设时钟未关） | R04-010-rp2350-toolchain-power-S10-9499 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 1888mV 490mA 0xC2 0xFB` | 电源轨/电流/低功耗记录模板 | R04-010-V564 |
| V2 | `RAIL 51 2210mV 486mA 0xAD 0x2A` | 电源轨/电流/低功耗记录模板 | R04-010-V067 |
| V3 | `RAIL 80 2446mV 174mA 0x45 0xC3` | 电源轨/电流/低功耗记录模板 | R04-010-V133 |
| V4 | `RAIL 51 2134mV 130mA 0x07 0x75` | 电源轨/电流/低功耗记录模板 | R04-010-V469 |
| V5 | `RAIL 80 2930mV 380mA 0x21 0x7B` | 电源轨/电流/低功耗记录模板 | R04-010-V307 |
| V6 | `RAIL 51 2940mV 147mA 0x29 0xA0` | 电源轨/电流/低功耗记录模板 | R04-010-V152 |
| V7 | `RAIL 80 2707mV 334mA 0x1A 0x7A` | 电源轨/电流/低功耗记录模板 | R04-010-V506 |
| V8 | `RAIL 51 3194mV 102mA 0x69 0xB6` | 电源轨/电流/低功耗记录模板 | R04-010-V368 |
| V9 | `RAIL 80 2062mV 471mA 0x0E 0xA5` | 电源轨/电流/低功耗记录模板 | R04-010-V755 |
| V10 | `RAIL 51 2971mV 62mA 0xE2 0x57` | 电源轨/电流/低功耗记录模板 | R04-010-V183 |

## 来源与口径

- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）
- RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）

- 口径说明（R04-010-rp2350-toolchain-power）：适用 Pimoroni Pico Plus 2，主题「主电源输入与稳压（命令与复验）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-rp2350-toolchain-001.md)
- [上一轮同类速查表 R03](./r03-rp2350-toolchain-010.md)
