---
title: "RP2040 工具链命令速查表：模拟电源 AVCC/VDDA 与参考（命令与验证）（Pico WH · R04-015）"
description: "RP2040 工具链命令速查表：模拟电源 AVCC/VDDA 与参考（命令与验证）；适用 Pico WH 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2040"
  - "topic/power"
  - "power"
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

# RP2040 工具链命令速查表：模拟电源 AVCC/VDDA 与参考（命令与验证）（Pico WH · R04-015）

> **适用型号/版本**：RP2040（代表：Pico WH）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-015 ｜ **本页**：R04-015-rp2040-toolchain-power

## 适用范围与版本

- 适用型号：Pico WH
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：Pico 电源树：USB 5V（VBUS）→ 3.3V LDO/DC-DC（3V3 输出）→ RP2040 1.1V 内核稳压；VSYS 可接电池/外部 5V
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16
- 本表编号：R04-015-rp2040-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜模拟电源 AVCC/VDDA 与参考（命令与复验）**：RP2040（适用 Pico WH）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本篇聚焦「模拟电源 AVCC/VDDA 与参考（命令与复验）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-015-rp2040-toolchain-power。
2. **模拟电源 AVCC/VDDA 与参考（命令与复验）｜工具链与版本基线**：RP2040 运用 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；双核 Cortex-M0+ 133 MHz（无 FPU），264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **模拟电源 AVCC/VDDA 与参考（命令与复验）｜安装与版本排查**：openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg；gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **模拟电源 AVCC/VDDA 与参考（命令与复验）｜目标/外设设置**：量产签核前复核 picotool load -x build/blink.uf2 相应的 电源/低功耗 外设启用、引脚与时钟设置；CLOCKS_SLEEP_EN0、CLOCKS_SLEEP_EN1 在菜单/设备树/初始化代码中校验。
5. **模拟电源 AVCC/VDDA 与参考（命令与测试）｜构建与烧录命令**：arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ；cmake -B build -DPICO_BOARD=pico。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **模拟电源 AVCC/VDDA 与参考（命令与复验）｜调试与寄存器查看**：picotool info -a build/firmware.uf2；用调试器 halt 后读 CLOCKS_SLEEP_EN0 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **模拟电源 AVCC/VDDA 与参考（命令与测试）｜波形与日志测试**：低功耗时设置 GPIO DORMANT 与时钟门控并关闭外设；用示波器/万用表/逻辑分析仪查验 VSYS（系统输入 1.8–5.5V，Pico 典型 5V/电池 3.7V） 与 3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **模拟电源 AVCC/VDDA 与参考（命令与复验）｜日志与错误定位**：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位）；VBUS 与 VSYS 并供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **模拟电源 AVCC/VDDA 与参考（命令与复验）｜五类主题命令交叉查验**：同页还需比对 ADC/模拟采样：openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg；PWM/定时输出：gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'；电机/执行器：arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ；电池/充电管理：cmake -B build -DPICO_BOARD=pico；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **模拟电源 AVCC/VDDA 与参考（命令与测试）｜批量复现与回归**：把 arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ 与设定版本写入脚本/CI，保存 openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg 输出；每次升级 SDK/换板重跑并对比结果。
11. **模拟电源 AVCC/VDDA 与参考（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **模拟电源 AVCC/VDDA 与参考（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 Raspberry Pi RP2040 Errata（2026-12 核验） 与 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（模拟电源 AVCC/VDDA 与参考（命令与验证）） | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-015 焦点: VSYS（系统输入 1.8–5.5V，Pico 常见 5V/电池 3.7V）；版本 2026-12-16 核验 |
| 目标配置/编译（模拟电源 AVCC/VDDA 与参考（命令与验证）） | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-015 焦点: 3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡）；版本 2026-12-16 核验 |
| 烧录/下载（模拟电源 AVCC/VDDA 与参考（命令与验证）） | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-015 焦点: 3V3_EN（Pico 板上稳压器使能，拉低关断）；版本 2026-12-16 核验 |
| 调试/寄存器查看（模拟电源 AVCC/VDDA 与参考（命令与验证）） | `cmake -B build -DPICO_BOARD=pico` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-015 焦点: GND（数字地/模拟地，AGND 单点汇接）；版本 2026-12-16 核验 |
| 波形/日志验证（模拟电源 AVCC/VDDA 与参考（命令与验证）） | `picotool info -a build/firmware.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-015 焦点: RUN（复位，Pico 板按钮，低有效）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-015 · RP2040 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
# 主题: 模拟电源 AVCC/VDDA 与参考（命令与验证） | 适用: Pico WH
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
echo 'verify R04-015 power rp2040 done'
```

## 使用与核验建议

围绕 RP2040 的「模拟电源 AVCC/VDDA 与参考（命令与复验）」，先在实板或仿真中复验 picotool load -x build/blink.uf2，再对照 openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-015 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-015-rp2040-toolchain-power）。

## 易错点与边界条件

- 3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位）（本篇 R04-015-rp2040-toolchain-power 观察项）。
- VBUS 与 VSYS 并供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意）（本篇 R04-015-rp2040-toolchain-power 观察项）。
- 3V3_EN 被拉低导致 3.3V 无输出（本篇 R04-015-rp2040-toolchain-power 观察项）。
- 复现边界：R04-015 的结论以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-015-rp2040-toolchain-power）
- 版本边界：R04-015-rp2040-toolchain-power 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-015-rp2040-toolchain-power 迁移前先比对「模拟电源 AVCC/VDDA 与参考（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 picotool load -x build/blink.uf2 与 openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-015）

- 任务 A（Pico WH）：围绕「模拟电源 AVCC/VDDA 与参考（命令与复验）」在 picotool load -x build/blink.uf2 上搭建最小复验，记录 `picotool reboot -u` 的输出，并比对 `CLOCKS_SLEEP_EN1` 的读回值。
- 任务 B：以 openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg 作交叉排查，对照 `PADS_BANK0_GPIOx（DORMANT/IE 设定）` 与 `VBUS（USB 5V 输入，经二极管/开关到 VSYS）` 排查波形、电平与状态标志，记录 R04-015 实测数据。
- 任务 C：构造「3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位）」边界场景，按本页定位步骤排查并用 `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Pico WH｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-015｜本篇 R04-015-rp2040-toolchain-power｜核验人/日期：______。

```bash
# R04-015 复核命令单 | RP2040 | Pico WH
# 主题: 模拟电源 AVCC/VDDA 与参考（命令与验证） | 域: 电源/低功耗 | 焦点: picotool load -x build/blink.uf2
cmake -B build -DPICO_BOARD=pico
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo 'verify R04-015 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VBUS（USB 5V 输入，经二极管/开关到 VSYS）；3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡） | picotool load -x build/blink.uf2 / openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg 复用与电平/量程核对 | R04-015-P120 |
| 寄存器与标志 | RESETS_RESET / CLOCKS_CLK_SYS_CTRL | 示例配置值 0x51；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R04-015-R409 |
| 时序/功率参数（示例） | PWM 示例 200 Hz；占空比 56%；采样周期 35 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-015-T757 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2557 mV；VBUS 与 VSYS 同时供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意） | 断电检查接线与极性后重试并记录波形 | R04-015-E253 |
| 复核命令与证据 | `picotool info -a build/blink.uf2` | Pico WH；保留日志/波形/寄存器读回 | R04-015-C059 |

- 本表复核顺序：VBUS（USB 5V 输入，经二极管/开关到 VSYS） → RESETS_RESET → VBUS 与 VSYS 并供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意） → `picotool info -a build/blink.uf2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-015-rp2040-power-4651；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-015-rp2040-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 picotool load -x build/blink.uf2。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡） | RESETS_RESET | clocks_set_used() | VBUS 与 VSYS 同时供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意） | R04-015-rp2040-toolchain-power-S1-1547 |
| 快照 2（电源/低功耗） | 3V3_EN（Pico 板上稳压器使能，拉低关断） | WATCHDOG_CTRL | set_sys_clock_khz() | 3V3_EN 被拉低导致 3.3V 无输出 | R04-015-rp2040-toolchain-power-S2-8905 |
| 快照 3（电源/低功耗） | GND（数字地/模拟地，AGND 单点汇接） | CLOCKS_CLK_SYS_CTRL | watchdog_enable() | 低功耗电流偏高（GPIO 未 DORMANT/数字输入浮空） | R04-015-rp2040-toolchain-power-S3-2875 |
| 快照 4（电源/低功耗） | RUN（复位，Pico 板按钮，低有效） | CLOCKS_SLEEP_EN0 | watchdog_update() | Watchdog/复位后外设未重新初始化 | R04-015-rp2040-toolchain-power-S4-4197 |
| 快照 5（电源/低功耗） | VBUS（USB 5V 输入，经二极管/开关到 VSYS） | CLOCKS_SLEEP_EN1 | reset_block() | Brownout/复位（VSYS 跌落到 3.3V 稳压器压差以下或电机/射频瞬态电流大） | R04-015-rp2040-toolchain-power-S5-2606 |
| 快照 6（电源/低功耗） | VSYS（系统输入 1.8–5.5V，Pico 常见 5V/电池 3.7V） | PADS_BANK0_GPIOx（DORMANT/IE 配置） | unreset_block_wait() | 3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | R04-015-rp2040-toolchain-power-S6-8784 |
| 快照 7（电源/低功耗） | 3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡） | RESETS_RESET | sleep_ms() | VBUS 与 VSYS 同时供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意） | R04-015-rp2040-toolchain-power-S7-4000 |
| 快照 8（电源/低功耗） | 3V3_EN（Pico 板上稳压器使能，拉低关断） | WATCHDOG_CTRL | sleep_us() | 3V3_EN 被拉低导致 3.3V 无输出 | R04-015-rp2040-toolchain-power-S8-7921 |
| 快照 9（电源/低功耗） | GND（数字地/模拟地，AGND 单点汇接） | CLOCKS_CLK_SYS_CTRL | clocks_set_used() | 低功耗电流偏高（GPIO 未 DORMANT/数字输入浮空） | R04-015-rp2040-toolchain-power-S9-0528 |
| 快照 10（电源/低功耗） | RUN（复位，Pico 板按钮，低有效） | CLOCKS_SLEEP_EN0 | set_sys_clock_khz() | Watchdog/复位后外设未重新初始化 | R04-015-rp2040-toolchain-power-S10-7743 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 1841mV 482mA 0xAD 0x4A` | 电源轨/电流/低功耗记录模板 | R04-015-V915 |
| V2 | `RAIL 51 1902mV 345mA 0x43 0xA2` | 电源轨/电流/低功耗记录模板 | R04-015-V817 |
| V3 | `RAIL 80 3025mV 166mA 0xC4 0x96` | 电源轨/电流/低功耗记录模板 | R04-015-V891 |
| V4 | `RAIL 51 3146mV 194mA 0x44 0x8E` | 电源轨/电流/低功耗记录模板 | R04-015-V622 |
| V5 | `RAIL 80 2994mV 342mA 0x64 0xB0` | 电源轨/电流/低功耗记录模板 | R04-015-V443 |
| V6 | `RAIL 51 2722mV 379mA 0x52 0x49` | 电源轨/电流/低功耗记录模板 | R04-015-V071 |
| V7 | `RAIL 80 2819mV 496mA 0x00 0x4D` | 电源轨/电流/低功耗记录模板 | R04-015-V433 |
| V8 | `RAIL 51 2216mV 388mA 0x97 0x9D` | 电源轨/电流/低功耗记录模板 | R04-015-V856 |
| V9 | `RAIL 80 3008mV 44mA 0x13 0xEB` | 电源轨/电流/低功耗记录模板 | R04-015-V059 |
| V10 | `RAIL 51 2964mV 89mA 0xFF 0x04` | 电源轨/电流/低功耗记录模板 | R04-015-V757 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- Raspberry Pi RP2040 Errata（2026-12 核验）

- 口径说明（R04-015-rp2040-toolchain-power）：适用 Pico WH，主题「模拟电源 AVCC/VDDA 与参考（命令与复验）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-016（同系列同表型）](./r04-rp2040-toolchain-016.md)
- [上一轮同类速查表 R03](./r03-rp2040-toolchain-015.md)
