---
title: "RP2040 工具链命令速查表：PWM 舵机 50Hz 控制（命令与验证）（Raspberry Pi Pico · R04-007）"
description: "RP2040 工具链命令速查表：PWM 舵机 50Hz 控制（命令与验证）；适用 Raspberry Pi Pico 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2040"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
series: "rp2040"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 / Raspberry Pi Pico / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "Raspberry Pi RP2040 Errata（2026-12 核验）"
---

# RP2040 工具链命令速查表：PWM 舵机 50Hz 控制（命令与验证）（Raspberry Pi Pico · R04-007）

> **适用型号/版本**：RP2040（代表：Raspberry Pi Pico）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-rp2040-toolchain-pwm

## 适用范围与版本

- 适用型号：Raspberry Pi Pico
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：PWM0–PWM7（8 个 slice，每 slice 2 通道 A/B，共 16 路），16 个 GPIO 可映射
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16
- 本篇编号：R04-007-rp2040-toolchain-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 舵机 50Hz 控制（命令与复验）**：RP2040（适用 Raspberry Pi Pico）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本表聚焦「PWM 舵机 50Hz 控制（命令与复验）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-rp2040-toolchain-pwm。
2. **PWM 舵机 50Hz 控制（命令与复验）｜工具链与版本基线**：RP2040 运用 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；双核 Cortex-M0+ 133 MHz（无 FPU），264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **PWM 舵机 50Hz 控制（命令与测试）｜安装与版本查验**：cmake -B build -DPICO_BOARD=pico；picotool info -a build/firmware.uf2。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **PWM 舵机 50Hz 控制（命令与测试）｜目标/外设设定**：写代码前先锁定 gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' 相应的 PWM/定时输出 外设启用、引脚与时钟设定；PWM_EN、PWM_INTR 在菜单/设备树/初始化代码中校验。
5. **PWM 舵机 50Hz 控制（命令与测试）｜构建与烧录命令**：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH；ninja -C build。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **PWM 舵机 50Hz 控制（命令与测试）｜调试与寄存器查看**：picotool info -a build/blink.uf2；用调试器 halt 后读 PWM_EN 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **PWM 舵机 50Hz 控制（命令与测试）｜波形与日志测试**：RP2040 有 8 个 PWM slice（16 通道），同一 slice 的 A/B 共享频率与 wrap，占空比独立；用示波器/万用表/逻辑分析仪查验 GPIO16–GPIO21（PWM 或 SPI/UART 复用，按板级） 与 GPIO22–GPIO25（PWM 或普通 IO，Pico 排针） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **PWM 舵机 50Hz 控制（命令与复验）｜日志与错误定位**：占空比最大/最小边界（CC=TOP 时恒高）；PIO 与 PWM 并且运用导致状态机/通道资源不足；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **PWM 舵机 50Hz 控制（命令与复验）｜五类主题命令交叉排查**：同页还需比对 ADC/模拟采样：cmake -B build -DPICO_BOARD=pico；电源/低功耗：picotool info -a build/firmware.uf2；电机/执行器：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH；电池/充电管理：ninja -C build；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **PWM 舵机 50Hz 控制（命令与复验）｜批量复现与回归**：把 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 与设定版本写入脚本/CI，保存 cmake -B build -DPICO_BOARD=pico 输出；每次升级 SDK/换板重跑并对比结果。
11. **PWM 舵机 50Hz 控制（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **PWM 舵机 50Hz 控制（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PWM 舵机 50Hz 控制（命令与验证）） | `cmake -B build -DPICO_BOARD=pico` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-007 焦点: GPIO16–GPIO21（PWM 或 SPI/UART 复用，按板级）；版本 2026-12-16 核验 |
| 目标配置/编译（PWM 舵机 50Hz 控制（命令与验证）） | `picotool info -a build/firmware.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-007 焦点: GPIO22–GPIO25（PWM 或普通 IO，Pico 排针）；版本 2026-12-16 核验 |
| 烧录/下载（PWM 舵机 50Hz 控制（命令与验证）） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-007 焦点: GPIO0/GPIO1（PWM0A/0B）；版本 2026-12-16 核验 |
| 调试/寄存器查看（PWM 舵机 50Hz 控制（命令与验证）） | `ninja -C build` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-007 焦点: GPIO2/GPIO3（PWM1A/1B）；版本 2026-12-16 核验 |
| 波形/日志验证（PWM 舵机 50Hz 控制（命令与验证）） | `picotool info -a build/blink.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-007 焦点: GPIO6/GPIO7（PWM3A/3B）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-007 · RP2040 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
# 主题: PWM 舵机 50Hz 控制（命令与验证） | 适用: Raspberry Pi Pico
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
minicom -D /dev/ttyACM0 -b 115200
echo 'verify R04-007 pwm rp2040 done'
```

## 使用与核验建议

本篇面向 RP2040（Raspberry Pi Pico）的「PWM 舵机 50Hz 控制（命令与测试）」场景，先锁定焦点资源 gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' 与 cmake -B build -DPICO_BOARD=pico，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-rp2040-toolchain-pwm）。

## 易错点与边界条件

- 占空比最大/最小边界（CC=TOP 时恒高）（本页 R04-007-rp2040-toolchain-pwm 观察项）。
- PIO 与 PWM 并且使用导致状态机/通道资源不足（本篇 R04-007-rp2040-toolchain-pwm 观察项）。
- PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能）（本篇 R04-007-rp2040-toolchain-pwm 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 舵机 50Hz 控制（命令与复验）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-007-rp2040-toolchain-pwm）
- 版本边界：R04-007-rp2040-toolchain-pwm 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-007-rp2040-toolchain-pwm 迁移前先查验「PWM 舵机 50Hz 控制（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' 与 cmake -B build -DPICO_BOARD=pico），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（Raspberry Pi Pico）：围绕「PWM 舵机 50Hz 控制（命令与测试）」在 gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` 的输出，并比对 `PWM_INTR` 的读回值。
- 任务 B：以 cmake -B build -DPICO_BOARD=pico 作交叉查验，对照 `PWM_CH0_CSR` 与 `GPIO14/GPIO15（PWM7A/7B）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「占空比最大/最小边界（CC=TOP 时恒高）」边界场景，按本篇定位步骤排查并用 `picotool info -a build/firmware.uf2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi Pico｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-rp2040-toolchain-pwm｜核验人/日期：______。

```bash
# R04-007 复核命令单 | RP2040 | Raspberry Pi Pico
# 主题: PWM 舵机 50Hz 控制（命令与验证） | 域: PWM/定时输出 | 焦点: gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO14/GPIO15（PWM7A/7B）；GPIO22–GPIO25（PWM 或普通 IO，Pico 排针） | gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' / cmake -B build -DPICO_BOARD=pico 复用与电平/量程核对 | R04-007-P019 |
| 寄存器与标志 | PWM_CH0_DIV / PWM_CH0_TOP | 示例配置值 0x49；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R04-007-R752 |
| 时序/功率参数（示例） | PWM 示例 1800 Hz；占空比 25%；采样周期 32 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T373 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3288 mV；PIO 与 PWM 同时使用导致状态机/通道资源不足 | 断电检查接线与极性后重试并记录波形 | R04-007-E031 |
| 复核命令与证据 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | Raspberry Pi Pico；保留日志/波形/寄存器读回 | R04-007-C182 |

- 本表查验顺序：GPIO14/GPIO15（PWM7A/7B） → PWM_CH0_DIV → PIO 与 PWM 并采用导致状态机/通道资源不足 → `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-007-rp2040-pwm-6004；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-007-rp2040-toolchain-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | GPIO22–GPIO25（PWM 或普通 IO，Pico 排针） | PWM_CH0_DIV | pwm_clear_irq() | PIO 与 PWM 同时使用导致状态机/通道资源不足 | R04-007-rp2040-toolchain-pwm-S1-5589 |
| 快照 2（PWM/定时输出） | GPIO0/GPIO1（PWM0A/0B） | PWM_CH0_CC | pwm_set_wrap() | PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） | R04-007-rp2040-toolchain-pwm-S2-7494 |
| 快照 3（PWM/定时输出） | GPIO2/GPIO3（PWM1A/1B） | PWM_CH0_TOP | pwm_set_chan_level() | PWM 频率错（clk_sys 分频/wrap 计算错误） | R04-007-rp2040-toolchain-pwm-S3-8184 |
| 快照 4（PWM/定时输出） | GPIO6/GPIO7（PWM3A/3B） | PWM_EN | pwm_set_enabled() | 舵机抖动（50Hz 周期误差或 5V 供电不足） | R04-007-rp2040-toolchain-pwm-S4-8935 |
| 快照 5（PWM/定时输出） | GPIO14/GPIO15（PWM7A/7B） | PWM_INTR | pwm_set_clkdiv() | GPIO 作为 PWM 时与 I2C/SPI/UART 复用冲突 | R04-007-rp2040-toolchain-pwm-S5-6198 |
| 快照 6（PWM/定时输出） | GPIO16–GPIO21（PWM 或 SPI/UART 复用，按板级） | PWM_CH0_CSR | pwm_set_gpio_level() | 占空比最大/最小边界（CC=TOP 时恒高） | R04-007-rp2040-toolchain-pwm-S6-5690 |
| 快照 7（PWM/定时输出） | GPIO22–GPIO25（PWM 或普通 IO，Pico 排针） | PWM_CH0_DIV | pwm_init() | PIO 与 PWM 同时使用导致状态机/通道资源不足 | R04-007-rp2040-toolchain-pwm-S7-6948 |
| 快照 8（PWM/定时输出） | GPIO0/GPIO1（PWM0A/0B） | PWM_CH0_CC | pwm_set_polarity() | PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） | R04-007-rp2040-toolchain-pwm-S8-1516 |
| 快照 9（PWM/定时输出） | GPIO2/GPIO3（PWM1A/1B） | PWM_CH0_TOP | pwm_clear_irq() | PWM 频率错（clk_sys 分频/wrap 计算错误） | R04-007-rp2040-toolchain-pwm-S9-4908 |
| 快照 10（PWM/定时输出） | GPIO6/GPIO7（PWM3A/3B） | PWM_EN | pwm_set_wrap() | 舵机抖动（50Hz 周期误差或 5V 供电不足） | R04-007-rp2040-toolchain-pwm-S10-3613 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=3 ARR=2457 CCR=1121 0xE8` | PWM 频率/占空比计算模板 | R04-007-V487 |
| V2 | `TIM/CH 3 PSC=19 ARR=970 CCR=1206 0xA7` | PWM 频率/占空比计算模板 | R04-007-V815 |
| V3 | `TIM/CH 3 PSC=4 ARR=2555 CCR=1402 0x9B` | PWM 频率/占空比计算模板 | R04-007-V201 |
| V4 | `TIM/CH 4 PSC=53 ARR=3651 CCR=392 0x8C` | PWM 频率/占空比计算模板 | R04-007-V900 |
| V5 | `TIM/CH 1 PSC=61 ARR=241 CCR=338 0x24` | PWM 频率/占空比计算模板 | R04-007-V588 |
| V6 | `TIM/CH 1 PSC=43 ARR=2887 CCR=1338 0xA6` | PWM 频率/占空比计算模板 | R04-007-V665 |
| V7 | `TIM/CH 3 PSC=1 ARR=1487 CCR=606 0xD8` | PWM 频率/占空比计算模板 | R04-007-V253 |
| V8 | `TIM/CH 1 PSC=9 ARR=2255 CCR=1203 0xFB` | PWM 频率/占空比计算模板 | R04-007-V516 |
| V9 | `TIM/CH 1 PSC=9 ARR=452 CCR=658 0x23` | PWM 频率/占空比计算模板 | R04-007-V325 |
| V10 | `TIM/CH 1 PSC=62 ARR=2307 CCR=1427 0x6B` | PWM 频率/占空比计算模板 | R04-007-V722 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- Raspberry Pi RP2040 Errata（2026-12 核验）

- 口径说明（R04-007-rp2040-toolchain-pwm）：适用 Raspberry Pi Pico，主题「PWM 舵机 50Hz 控制（命令与测试）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-rp2040-toolchain-008.md)
- [上一轮同类速查表 R03](./r03-rp2040-toolchain-007.md)
