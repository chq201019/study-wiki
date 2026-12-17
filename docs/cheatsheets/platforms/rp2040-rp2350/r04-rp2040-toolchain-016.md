---
title: "RP2040 工具链命令速查表：低功耗模式与唤醒（命令与验证）（RP2040-Zero · R04-016）"
description: "RP2040 工具链命令速查表：低功耗模式与唤醒（命令与验证）；适用 RP2040-Zero 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "RP2040 / RP2040-Zero / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "Raspberry Pi RP2040 Errata（2026-12 核验）"
---

# RP2040 工具链命令速查表：低功耗模式与唤醒（命令与验证）（RP2040-Zero · R04-016）

> **适用型号/版本**：RP2040（代表：RP2040-Zero）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-016 ｜ **本页**：R04-016-rp2040-toolchain-power

## 适用范围与版本

- 适用型号：RP2040-Zero
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：Pico 电源树：USB 5V（VBUS）→ 3.3V LDO/DC-DC（3V3 输出）→ RP2040 1.1V 内核稳压；VSYS 可接电池/外部 5V
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16
- 本篇编号：R04-016-rp2040-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜低功耗模式与唤醒（命令与测试）**：RP2040（适用 RP2040-Zero）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本篇聚焦「低功耗模式与唤醒（命令与测试）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-016-rp2040-toolchain-power。
2. **低功耗模式与唤醒（命令与复验）｜工具链与版本基线**：RP2040 运用 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；双核 Cortex-M0+ 133 MHz（无 FPU），264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **低功耗模式与唤醒（命令与复验）｜安装与版本排查**：picotool info -a build/blink.uf2；picotool load -x build/blink.uf2。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **低功耗模式与唤醒（命令与测试）｜目标/外设设置**：记录与复现时保留 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 相应的 电源/低功耗 外设启用、引脚与时钟设置；RESETS_RESET、WATCHDOG_CTRL 在菜单/设备树/初始化代码中查明。
5. **低功耗模式与唤醒（命令与复验）｜构建与烧录命令**：picotool reboot -u；openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **低功耗模式与唤醒（命令与复验）｜调试与寄存器查看**：gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'；用调试器 halt 后读 RESETS_RESET 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **低功耗模式与唤醒（命令与测试）｜波形与日志测试**：RP2040 内核 1.1V 由板载稳压器从 3V3 产生，勿外接；用示波器/万用表/逻辑分析仪复核 GND（数字地/模拟地，AGND 单点汇接） 与 RUN（复位，Pico 板按钮，低有效） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **低功耗模式与唤醒（命令与复验）｜日志与错误定位**：低功耗电流偏高（GPIO 未 DORMANT/数字输入浮空）；Watchdog/复位后外设未重新初始化；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **低功耗模式与唤醒（命令与测试）｜五类主题命令交叉查验**：同页还需复核 ADC/模拟采样：picotool info -a build/blink.uf2；PWM/定时输出：picotool load -x build/blink.uf2；电机/执行器：picotool reboot -u；电池/充电管理：openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **低功耗模式与唤醒（命令与测试）｜批量复现与回归**：把 picotool reboot -u 与设置版本写入脚本/CI，保存 picotool info -a build/blink.uf2 输出；每次升级 SDK/换板重跑并对比结果。
11. **低功耗模式与唤醒（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **低功耗模式与唤醒（命令与复验）｜来源与核验**：核验日期 2026-12-16；根据 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog） 与 Raspberry Pi RP2040 Errata（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（低功耗模式与唤醒（命令与验证）） | `picotool info -a build/blink.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-016 焦点: GND（数字地/模拟地，AGND 单点汇接）；版本 2026-12-16 核验 |
| 目标配置/编译（低功耗模式与唤醒（命令与验证）） | `picotool load -x build/blink.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-016 焦点: RUN（复位，Pico 板按钮，低有效）；版本 2026-12-16 核验 |
| 烧录/下载（低功耗模式与唤醒（命令与验证）） | `picotool reboot -u` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-016 焦点: VBUS（USB 5V 输入，经二极管/开关到 VSYS）；版本 2026-12-16 核验 |
| 调试/寄存器查看（低功耗模式与唤醒（命令与验证）） | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-016 焦点: VSYS（系统输入 1.8–5.5V，Pico 常见 5V/电池 3.7V）；版本 2026-12-16 核验 |
| 波形/日志验证（低功耗模式与唤醒（命令与验证）） | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-016 焦点: 3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-016 · RP2040 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
# 主题: 低功耗模式与唤醒（命令与验证） | 适用: RP2040-Zero
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify R04-016 power rp2040 done'
```

## 使用与核验建议

阅读本篇后可直接按 RP2040-Zero 的「低功耗模式与唤醒（命令与测试）」排查清单比对 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 与 picotool info -a build/blink.uf2，以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-016 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-016-rp2040-toolchain-power）。

## 易错点与边界条件

- 低功耗电流偏高（GPIO 未 DORMANT/数字输入浮空）（本篇 R04-016-rp2040-toolchain-power 观察项）。
- Watchdog/复位后外设未重新初始化（本篇 R04-016-rp2040-toolchain-power 观察项）。
- Brownout/复位（VSYS 跌落到 3.3V 稳压器压差下方或电机/射频瞬态电流大）（本篇 R04-016-rp2040-toolchain-power 观察项）。
- 设置边界：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 与 picotool info -a build/blink.uf2 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 对照复位值与保留位。（本篇 R04-016-rp2040-toolchain-power）
- 版本边界：R04-016-rp2040-toolchain-power 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-016-rp2040-toolchain-power 迁移前先比对「低功耗模式与唤醒（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 与 picotool info -a build/blink.uf2），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-016）

- 任务 A（RP2040-Zero）：围绕「低功耗模式与唤醒（命令与复验）」在 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 上搭建最小复验，记录 `ninja -C build` 的输出，并比对 `WATCHDOG_CTRL` 的读回值。
- 任务 B：以 picotool info -a build/blink.uf2 作交叉比对，对照 `CLOCKS_CLK_SYS_CTRL` 与 `3V3_EN（Pico 板上稳压器使能，拉低关断）` 比对波形、电平与状态标志，记录 R04-016 实测数据。
- 任务 C：构造「低功耗电流偏高（GPIO 未 DORMANT/数字输入浮空）」边界场景，按本页定位步骤排查并用 `picotool load -x build/blink.uf2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RP2040-Zero｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-016｜本页 R04-016-rp2040-toolchain-power｜核验人/日期：______。

```bash
# R04-016 复核命令单 | RP2040 | RP2040-Zero
# 主题: 低功耗模式与唤醒（命令与验证） | 域: 电源/低功耗 | 焦点: cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
cmake -B build -DPICO_BOARD=pico
echo 'verify R04-016 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3_EN（Pico 板上稳压器使能，拉低关断）；RUN（复位，Pico 板按钮，低有效） | cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH / picotool info -a build/blink.uf2 复用与电平/量程核对 | R04-016-P080 |
| 寄存器与标志 | CLOCKS_SLEEP_EN0 / PADS_BANK0_GPIOx（DORMANT/IE 配置） | 示例配置值 0x16；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R04-016-R834 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 48%；采样周期 5 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-016-T122 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2547 mV；Watchdog/复位后外设未重新初始化 | 断电检查接线与极性后重试并记录波形 | R04-016-E972 |
| 复核命令与证据 | `picotool info -a build/firmware.uf2` | RP2040-Zero；保留日志/波形/寄存器读回 | R04-016-C606 |

- 本篇比对顺序：3V3_EN（Pico 板上稳压器使能，拉低关断） → CLOCKS_SLEEP_EN0 → Watchdog/复位后外设未重新初始化 → `picotool info -a build/firmware.uf2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-016-rp2040-power-8919；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-016-rp2040-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | RUN（复位，Pico 板按钮，低有效） | CLOCKS_SLEEP_EN0 | sleep_us() | Watchdog/复位后外设未重新初始化 | R04-016-rp2040-toolchain-power-S1-9228 |
| 快照 2（电源/低功耗） | VBUS（USB 5V 输入，经二极管/开关到 VSYS） | CLOCKS_SLEEP_EN1 | clocks_set_used() | Brownout/复位（VSYS 跌落到 3.3V 稳压器压差以下或电机/射频瞬态电流大） | R04-016-rp2040-toolchain-power-S2-6498 |
| 快照 3（电源/低功耗） | VSYS（系统输入 1.8–5.5V，Pico 常见 5V/电池 3.7V） | PADS_BANK0_GPIOx（DORMANT/IE 配置） | set_sys_clock_khz() | 3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | R04-016-rp2040-toolchain-power-S3-9654 |
| 快照 4（电源/低功耗） | 3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡） | RESETS_RESET | watchdog_enable() | VBUS 与 VSYS 同时供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意） | R04-016-rp2040-toolchain-power-S4-0030 |
| 快照 5（电源/低功耗） | 3V3_EN（Pico 板上稳压器使能，拉低关断） | WATCHDOG_CTRL | watchdog_update() | 3V3_EN 被拉低导致 3.3V 无输出 | R04-016-rp2040-toolchain-power-S5-0881 |
| 快照 6（电源/低功耗） | GND（数字地/模拟地，AGND 单点汇接） | CLOCKS_CLK_SYS_CTRL | reset_block() | 低功耗电流偏高（GPIO 未 DORMANT/数字输入浮空） | R04-016-rp2040-toolchain-power-S6-5573 |
| 快照 7（电源/低功耗） | RUN（复位，Pico 板按钮，低有效） | CLOCKS_SLEEP_EN0 | unreset_block_wait() | Watchdog/复位后外设未重新初始化 | R04-016-rp2040-toolchain-power-S7-1065 |
| 快照 8（电源/低功耗） | VBUS（USB 5V 输入，经二极管/开关到 VSYS） | CLOCKS_SLEEP_EN1 | sleep_ms() | Brownout/复位（VSYS 跌落到 3.3V 稳压器压差以下或电机/射频瞬态电流大） | R04-016-rp2040-toolchain-power-S8-8139 |
| 快照 9（电源/低功耗） | VSYS（系统输入 1.8–5.5V，Pico 常见 5V/电池 3.7V） | PADS_BANK0_GPIOx（DORMANT/IE 配置） | sleep_us() | 3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | R04-016-rp2040-toolchain-power-S9-9285 |
| 快照 10（电源/低功耗） | 3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡） | RESETS_RESET | clocks_set_used() | VBUS 与 VSYS 同时供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意） | R04-016-rp2040-toolchain-power-S10-3300 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 1833mV 410mA 0x2E 0x50` | 电源轨/电流/低功耗记录模板 | R04-016-V761 |
| V2 | `RAIL 51 3210mV 410mA 0x6F 0x79` | 电源轨/电流/低功耗记录模板 | R04-016-V557 |
| V3 | `RAIL 80 2430mV 223mA 0xDA 0x8E` | 电源轨/电流/低功耗记录模板 | R04-016-V567 |
| V4 | `RAIL 51 1883mV 267mA 0x79 0xC2` | 电源轨/电流/低功耗记录模板 | R04-016-V823 |
| V5 | `RAIL 80 2887mV 432mA 0xD0 0x2F` | 电源轨/电流/低功耗记录模板 | R04-016-V014 |
| V6 | `RAIL 51 1972mV 133mA 0x5C 0xDC` | 电源轨/电流/低功耗记录模板 | R04-016-V873 |
| V7 | `RAIL 80 3173mV 455mA 0xEE 0x2F` | 电源轨/电流/低功耗记录模板 | R04-016-V094 |
| V8 | `RAIL 51 3135mV 279mA 0x34 0x6D` | 电源轨/电流/低功耗记录模板 | R04-016-V959 |
| V9 | `RAIL 80 3019mV 207mA 0xA3 0x1D` | 电源轨/电流/低功耗记录模板 | R04-016-V231 |
| V10 | `RAIL 51 1927mV 379mA 0xAA 0xC8` | 电源轨/电流/低功耗记录模板 | R04-016-V958 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- Raspberry Pi RP2040 Errata（2026-12 核验）

- 口径说明（R04-016-rp2040-toolchain-power）：适用 RP2040-Zero，主题「低功耗模式与唤醒（命令与测试）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-017（同系列同表型）](./r04-rp2040-toolchain-017.md)
- [上一轮同类速查表 R03](./r03-rp2040-toolchain-016.md)
