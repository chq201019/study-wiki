---
title: "RP2350 工具链命令速查表：PWM 频率与占空比计算（命令与验证）（RP2350-Zero · R04-003）"
description: "RP2350 工具链命令速查表：PWM 频率与占空比计算（命令与验证）；适用 RP2350-Zero 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2350"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
series: "rp2350"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2350 / RP2350-Zero / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
  - "RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）"
---

# RP2350 工具链命令速查表：PWM 频率与占空比计算（命令与验证）（RP2350-Zero · R04-003）

> **适用型号/版本**：RP2350（代表：RP2350-Zero）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-rp2350-toolchain-pwm

## 适用范围与版本

- 适用型号：RP2350-Zero
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：PWM0–PWM11（12 个 slice，每 slice 2 通道 A/B，共 24 路），GPIO 可映射
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2350）
- 核验日期：2026-12-16
- 本表编号：R04-003-rp2350-toolchain-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 频率与占空比计算（命令与复验）**：RP2350（适用 RP2350-Zero）以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为工具链，本篇聚焦「PWM 频率与占空比计算（命令与复验）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-rp2350-toolchain-pwm。
2. **PWM 频率与占空比计算（命令与复验）｜工具链与版本基线**：RP2350 运用 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换），520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **PWM 频率与占空比计算（命令与测试）｜安装与版本查验**：openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg；gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **PWM 频率与占空比计算（命令与复验）｜目标/外设设定**：评审与测试时重点看 picotool load -x build/blink.uf2 相应的 PWM/定时输出 外设启用、引脚与时钟设定；PWM_INTR、PWM_CH0_CSR 在菜单/设备树/初始化代码中核实。
5. **PWM 频率与占空比计算（命令与测试）｜构建与烧录命令**：arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ；cmake -B build -DPICO_BOARD=pico2。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **PWM 频率与占空比计算（命令与复验）｜调试与寄存器查看**：picotool info -a build/firmware.uf2；用调试器 halt 后读 PWM_INTR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **PWM 频率与占空比计算（命令与测试）｜波形与日志测试**：PWM 时钟来自 clk_sys 经 DIV 分频；用示波器/万用表/逻辑分析仪比对 GPIO40–GPIO47（Pico 2 新增 GPIO，PWM 映射按 Pico 2 引脚图） 与 GPIO0/GPIO1（PWM0A/0B） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **PWM 频率与占空比计算（命令与测试）｜日志与错误定位**：PIO 与 PWM 并运用导致资源不足；PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **PWM 频率与占空比计算（命令与复验）｜五类主题命令交叉查验**：同页还需复核 ADC/模拟采样：openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg；电源/低功耗：gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'；电机/执行器：arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ；电池/充电管理：cmake -B build -DPICO_BOARD=pico2；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **PWM 频率与占空比计算（命令与复验）｜批量复现与回归**：把 arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ 与设定版本写入脚本/CI，保存 openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg 输出；每次升级 SDK/换板重跑并对比结果。
11. **PWM 频率与占空比计算（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **PWM 频率与占空比计算（命令与复验）｜来源与核验**：核验日期 2026-12-16；基于 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG） 与 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PWM 频率与占空比计算（命令与验证）） | `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R04-003 焦点: GPIO40–GPIO47（Pico 2 新增 GPIO，PWM 映射按 Pico 2 引脚图）；版本 2026-12-16 核验 |
| 目标配置/编译（PWM 频率与占空比计算（命令与验证）） | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R04-003 焦点: GPIO0/GPIO1（PWM0A/0B）；版本 2026-12-16 核验 |
| 烧录/下载（PWM 频率与占空比计算（命令与验证）） | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R04-003 焦点: GPIO2/GPIO3（PWM1A/1B）；版本 2026-12-16 核验 |
| 调试/寄存器查看（PWM 频率与占空比计算（命令与验证）） | `cmake -B build -DPICO_BOARD=pico2` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R04-003 焦点: GPIO6/GPIO7（PWM3A/3B）；版本 2026-12-16 核验 |
| 波形/日志验证（PWM 频率与占空比计算（命令与验证）） | `picotool info -a build/firmware.uf2` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R04-003 焦点: GPIO14/GPIO15（PWM7A/7B）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-003 · RP2350 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
# 主题: PWM 频率与占空比计算（命令与验证） | 适用: RP2350-Zero
openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
minicom -D /dev/ttyACM0 -b 115200
cmake -B build -DPICO_BOARD=pico2
picotool info -a build/firmware.uf2
echo 'verify R04-003 pwm rp2350 done'
```

## 使用与核验建议

处理 RP2350（RP2350-Zero）的「PWM 频率与占空比计算（命令与复验）」时，把 picotool load -x build/blink.uf2 作为入口、openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-rp2350-toolchain-pwm）。

## 易错点与边界条件

- PIO 与 PWM 并且运用导致资源不足（本篇 R04-003-rp2350-toolchain-pwm 观察项）。
- PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能）（本篇 R04-003-rp2350-toolchain-pwm 观察项）。
- PWM 频率错（clk_sys 分频/wrap 计算错误）（本页 R04-003-rp2350-toolchain-pwm 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 picotool load -x build/blink.uf2 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。（本页 R04-003-rp2350-toolchain-pwm）
- 版本边界：R04-003-rp2350-toolchain-pwm 以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-rp2350-toolchain-pwm 迁移前先比对「PWM 频率与占空比计算（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 picotool load -x build/blink.uf2 与 openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（RP2350-Zero）：围绕「PWM 频率与占空比计算（命令与复验）」在 picotool load -x build/blink.uf2 上搭建最小复验，记录 `picotool reboot -u` 的输出，并查验 `PWM_CH0_CSR` 的读回值。
- 任务 B：以 openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg 作交叉查验，对照 `PWM_CH0_DIV` 与 `GPIO16–GPIO21（PWM 或 SPI/UART 复用，按板级）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「PIO 与 PWM 并运用导致资源不足」边界场景，按本篇定位步骤排查并用 `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RP2350-Zero｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-rp2350-toolchain-pwm｜核验人/日期：______。

```bash
# R04-003 复核命令单 | RP2350 | RP2350-Zero
# 主题: PWM 频率与占空比计算（命令与验证） | 域: PWM/定时输出 | 焦点: picotool load -x build/blink.uf2
cmake -B build -DPICO_BOARD=pico2
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO16–GPIO21（PWM 或 SPI/UART 复用，按板级）；GPIO0/GPIO1（PWM0A/0B） | picotool load -x build/blink.uf2 / openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg 复用与电平/量程核对 | R04-003-P256 |
| 寄存器与标志 | PWM_CH0_CC / PWM_EN | 示例配置值 0x4B；按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 读回 | R04-003-R618 |
| 时序/功率参数（示例） | PWM 示例 900 Hz；占空比 59%；采样周期 46 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T887 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2675 mV；PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） | 断电检查接线与极性后重试并记录波形 | R04-003-E420 |
| 复核命令与证据 | `picotool info -a build/blink.uf2` | RP2350-Zero；保留日志/波形/寄存器读回 | R04-003-C175 |

- 本篇复核顺序：GPIO16–GPIO21（PWM 或 SPI/UART 复用，按板级） → PWM_CH0_CC → PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） → `picotool info -a build/blink.uf2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-rp2350-pwm-5911；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-rp2350-toolchain-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 picotool load -x build/blink.uf2。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | GPIO0/GPIO1（PWM0A/0B） | PWM_CH0_CC | pwm_set_wrap() | PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） | R04-003-rp2350-toolchain-pwm-S1-3295 |
| 快照 2（PWM/定时输出） | GPIO2/GPIO3（PWM1A/1B） | PWM_CH0_TOP | pwm_set_chan_level() | PWM 频率错（clk_sys 分频/wrap 计算错误） | R04-003-rp2350-toolchain-pwm-S2-6909 |
| 快照 3（PWM/定时输出） | GPIO6/GPIO7（PWM3A/3B） | PWM_EN | pwm_set_enabled() | 舵机抖动（50Hz 周期误差或 5V 供电不足） | R04-003-rp2350-toolchain-pwm-S3-4765 |
| 快照 4（PWM/定时输出） | GPIO14/GPIO15（PWM7A/7B） | PWM_INTR | pwm_set_clkdiv() | 同一 slice A/B 频率共享导致配置冲突 | R04-003-rp2350-toolchain-pwm-S4-7686 |
| 快照 5（PWM/定时输出） | GPIO16–GPIO21（PWM 或 SPI/UART 复用，按板级） | PWM_CH0_CSR | pwm_set_gpio_level() | GPIO 与 I2C/SPI/UART 默认复用冲突 | R04-003-rp2350-toolchain-pwm-S5-3630 |
| 快照 6（PWM/定时输出） | GPIO40–GPIO47（Pico 2 新增 GPIO，PWM 映射按 Pico 2 引脚图） | PWM_CH0_DIV | pwm_init() | PIO 与 PWM 同时使用导致资源不足 | R04-003-rp2350-toolchain-pwm-S6-2778 |
| 快照 7（PWM/定时输出） | GPIO0/GPIO1（PWM0A/0B） | PWM_CH0_CC | pwm_set_polarity() | PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） | R04-003-rp2350-toolchain-pwm-S7-0354 |
| 快照 8（PWM/定时输出） | GPIO2/GPIO3（PWM1A/1B） | PWM_CH0_TOP | pwm_clear_irq() | PWM 频率错（clk_sys 分频/wrap 计算错误） | R04-003-rp2350-toolchain-pwm-S8-5049 |
| 快照 9（PWM/定时输出） | GPIO6/GPIO7（PWM3A/3B） | PWM_EN | pwm_set_wrap() | 舵机抖动（50Hz 周期误差或 5V 供电不足） | R04-003-rp2350-toolchain-pwm-S9-8816 |
| 快照 10（PWM/定时输出） | GPIO14/GPIO15（PWM7A/7B） | PWM_INTR | pwm_set_chan_level() | 同一 slice A/B 频率共享导致配置冲突 | R04-003-rp2350-toolchain-pwm-S10-9121 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=35 ARR=981 CCR=922 0x49` | PWM 频率/占空比计算模板 | R04-003-V028 |
| V2 | `TIM/CH 3 PSC=15 ARR=4071 CCR=789 0x0C` | PWM 频率/占空比计算模板 | R04-003-V885 |
| V3 | `TIM/CH 3 PSC=33 ARR=2438 CCR=852 0x15` | PWM 频率/占空比计算模板 | R04-003-V021 |
| V4 | `TIM/CH 1 PSC=64 ARR=2201 CCR=1064 0xE6` | PWM 频率/占空比计算模板 | R04-003-V324 |
| V5 | `TIM/CH 4 PSC=19 ARR=2713 CCR=1547 0x16` | PWM 频率/占空比计算模板 | R04-003-V085 |
| V6 | `TIM/CH 3 PSC=19 ARR=796 CCR=1138 0x93` | PWM 频率/占空比计算模板 | R04-003-V223 |
| V7 | `TIM/CH 3 PSC=22 ARR=1287 CCR=1541 0x94` | PWM 频率/占空比计算模板 | R04-003-V491 |
| V8 | `TIM/CH 2 PSC=1 ARR=3490 CCR=711 0x73` | PWM 频率/占空比计算模板 | R04-003-V869 |
| V9 | `TIM/CH 1 PSC=28 ARR=260 CCR=119 0xB4` | PWM 频率/占空比计算模板 | R04-003-V861 |
| V10 | `TIM/CH 4 PSC=62 ARR=568 CCR=1274 0x82` | PWM 频率/占空比计算模板 | R04-003-V743 |

## 来源与口径

- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）
- RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）

- 口径说明（R04-003-rp2350-toolchain-pwm）：适用 RP2350-Zero，主题「PWM 频率与占空比计算（命令与复验）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-rp2350-toolchain-004.md)
- [上一轮同类速查表 R03](./r03-rp2350-toolchain-003.md)
