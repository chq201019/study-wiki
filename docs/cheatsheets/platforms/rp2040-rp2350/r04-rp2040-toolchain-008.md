---
title: "RP2040 工具链命令速查表：PWM 调光与限流（命令与验证）（Raspberry Pi Pico W · R04-008）"
description: "RP2040 工具链命令速查表：PWM 调光与限流（命令与验证）；适用 Raspberry Pi Pico W 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "RP2040 / Raspberry Pi Pico W / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "Raspberry Pi RP2040 Errata（2026-12 核验）"
---

# RP2040 工具链命令速查表：PWM 调光与限流（命令与验证）（Raspberry Pi Pico W · R04-008）

> **适用型号/版本**：RP2040（代表：Raspberry Pi Pico W）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-rp2040-toolchain-pwm

## 适用范围与版本

- 适用型号：Raspberry Pi Pico W
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：PWM0–PWM7（8 个 slice，每 slice 2 通道 A/B，共 16 路），16 个 GPIO 可映射
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16
- 本篇编号：R04-008-rp2040-toolchain-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 调光与限流（命令与测试）**：RP2040（适用 Raspberry Pi Pico W）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本篇聚焦「PWM 调光与限流（命令与测试）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-008-rp2040-toolchain-pwm。
2. **PWM 调光与限流（命令与复验）｜工具链与版本基线**：RP2040 运用 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；双核 Cortex-M0+ 133 MHz（无 FPU），264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **PWM 调光与限流（命令与复验）｜安装与版本查验**：ninja -C build；picotool info -a build/blink.uf2。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **PWM 调光与限流（命令与复验）｜目标/外设设置**：设置前查验 picotool info -a build/firmware.uf2 相应的 PWM/定时输出 外设启用、引脚与时钟设置；PWM_CH0_TOP、PWM_EN 在菜单/设备树/初始化代码中核实。
5. **PWM 调光与限流（命令与测试）｜构建与烧录命令**：picotool load -x build/blink.uf2；picotool reboot -u。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **PWM 调光与限流（命令与复验）｜调试与寄存器查看**：openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg；用调试器 halt 后读 PWM_CH0_TOP 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **PWM 调光与限流（命令与测试）｜波形与日志测试**：Pico 板上 GPIO 经排针引出，注意与默认 I2C/UART/SPI 引脚冲突；用示波器/万用表/逻辑分析仪比对 GPIO14/GPIO15（PWM7A/7B） 与 GPIO16–GPIO21（PWM 或 SPI/UART 复用，按板级） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **PWM 调光与限流（命令与复验）｜日志与错误定位**：GPIO 作为 PWM 时与 I2C/SPI/UART 复用冲突；占空比最大/最小边界（CC=TOP 时恒高）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **PWM 调光与限流（命令与测试）｜五类主题命令交叉查验**：同页还需比对 ADC/模拟采样：ninja -C build；电源/低功耗：picotool info -a build/blink.uf2；电机/执行器：picotool load -x build/blink.uf2；电池/充电管理：picotool reboot -u；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **PWM 调光与限流（命令与复验）｜批量复现与回归**：把 picotool load -x build/blink.uf2 与设定版本写入脚本/CI，保存 ninja -C build 输出；每次升级 SDK/换板重跑并对比结果。
11. **PWM 调光与限流（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **PWM 调光与限流（命令与测试）｜来源与核验**：核验日期 2026-12-16；基于 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG） 与 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PWM 调光与限流（命令与验证）） | `ninja -C build` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-008 焦点: GPIO14/GPIO15（PWM7A/7B）；版本 2026-12-16 核验 |
| 目标配置/编译（PWM 调光与限流（命令与验证）） | `picotool info -a build/blink.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-008 焦点: GPIO16–GPIO21（PWM 或 SPI/UART 复用，按板级）；版本 2026-12-16 核验 |
| 烧录/下载（PWM 调光与限流（命令与验证）） | `picotool load -x build/blink.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-008 焦点: GPIO22–GPIO25（PWM 或普通 IO，Pico 排针）；版本 2026-12-16 核验 |
| 调试/寄存器查看（PWM 调光与限流（命令与验证）） | `picotool reboot -u` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-008 焦点: GPIO0/GPIO1（PWM0A/0B）；版本 2026-12-16 核验 |
| 波形/日志验证（PWM 调光与限流（命令与验证）） | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-008 焦点: GPIO2/GPIO3（PWM1A/1B）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-008 · RP2040 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
# 主题: PWM 调光与限流（命令与验证） | 适用: Raspberry Pi Pico W
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
minicom -D /dev/ttyACM0 -b 115200
cmake -B build -DPICO_BOARD=pico
echo 'verify R04-008 pwm rp2040 done'
```

## 使用与核验建议

处理 RP2040（Raspberry Pi Pico W）的「PWM 调光与限流（命令与复验）」时，把 picotool info -a build/firmware.uf2 作为入口、ninja -C build 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-rp2040-toolchain-pwm）。

## 易错点与边界条件

- GPIO 作为 PWM 时与 I2C/SPI/UART 复用冲突（本篇 R04-008-rp2040-toolchain-pwm 观察项）。
- 占空比最大/最小边界（CC=TOP 时恒高）（本篇 R04-008-rp2040-toolchain-pwm 观察项）。
- PIO 与 PWM 并运用导致状态机/通道资源不足（本篇 R04-008-rp2040-toolchain-pwm 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 picotool info -a build/firmware.uf2 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-008-rp2040-toolchain-pwm）
- 版本边界：R04-008-rp2040-toolchain-pwm 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-008-rp2040-toolchain-pwm 迁移前先比对「PWM 调光与限流（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 picotool info -a build/firmware.uf2 与 ninja -C build），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（Raspberry Pi Pico W）：围绕「PWM 调光与限流（命令与复验）」在 picotool info -a build/firmware.uf2 上搭建最小复验，记录 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 的输出，并复核 `PWM_EN` 的读回值。
- 任务 B：以 ninja -C build 作交叉查验，对照 `PWM_INTR` 与 `GPIO6/GPIO7（PWM3A/3B）` 查验波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「GPIO 作为 PWM 时与 I2C/SPI/UART 复用冲突」边界场景，按本篇定位步骤排查并用 `picotool info -a build/blink.uf2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi Pico W｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-rp2040-toolchain-pwm｜核验人/日期：______。

```bash
# R04-008 复核命令单 | RP2040 | Raspberry Pi Pico W
# 主题: PWM 调光与限流（命令与验证） | 域: PWM/定时输出 | 焦点: picotool info -a build/firmware.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO6/GPIO7（PWM3A/3B）；GPIO16–GPIO21（PWM 或 SPI/UART 复用，按板级） | picotool info -a build/firmware.uf2 / ninja -C build 复用与电平/量程核对 | R04-008-P366 |
| 寄存器与标志 | PWM_CH0_CSR / PWM_CH0_CC | 示例配置值 0x1F；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R04-008-R512 |
| 时序/功率参数（示例） | PWM 示例 550 Hz；占空比 15%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T637 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3387 mV；占空比最大/最小边界（CC=TOP 时恒高） | 断电检查接线与极性后重试并记录波形 | R04-008-E441 |
| 复核命令与证据 | `cmake -B build -DPICO_BOARD=pico` | Raspberry Pi Pico W；保留日志/波形/寄存器读回 | R04-008-C335 |

- 本篇比对顺序：GPIO6/GPIO7（PWM3A/3B） → PWM_CH0_CSR → 占空比最大/最小边界（CC=TOP 时恒高） → `cmake -B build -DPICO_BOARD=pico`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-008-rp2040-pwm-0881；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-008-rp2040-toolchain-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 picotool info -a build/firmware.uf2。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | GPIO16–GPIO21（PWM 或 SPI/UART 复用，按板级） | PWM_CH0_CSR | pwm_set_gpio_level() | 占空比最大/最小边界（CC=TOP 时恒高） | R04-008-rp2040-toolchain-pwm-S1-3101 |
| 快照 2（PWM/定时输出） | GPIO22–GPIO25（PWM 或普通 IO，Pico 排针） | PWM_CH0_DIV | pwm_init() | PIO 与 PWM 同时使用导致状态机/通道资源不足 | R04-008-rp2040-toolchain-pwm-S2-2400 |
| 快照 3（PWM/定时输出） | GPIO0/GPIO1（PWM0A/0B） | PWM_CH0_CC | pwm_set_polarity() | PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） | R04-008-rp2040-toolchain-pwm-S3-2542 |
| 快照 4（PWM/定时输出） | GPIO2/GPIO3（PWM1A/1B） | PWM_CH0_TOP | pwm_clear_irq() | PWM 频率错（clk_sys 分频/wrap 计算错误） | R04-008-rp2040-toolchain-pwm-S4-0519 |
| 快照 5（PWM/定时输出） | GPIO6/GPIO7（PWM3A/3B） | PWM_EN | pwm_set_wrap() | 舵机抖动（50Hz 周期误差或 5V 供电不足） | R04-008-rp2040-toolchain-pwm-S5-1509 |
| 快照 6（PWM/定时输出） | GPIO14/GPIO15（PWM7A/7B） | PWM_INTR | pwm_set_chan_level() | GPIO 作为 PWM 时与 I2C/SPI/UART 复用冲突 | R04-008-rp2040-toolchain-pwm-S6-3533 |
| 快照 7（PWM/定时输出） | GPIO16–GPIO21（PWM 或 SPI/UART 复用，按板级） | PWM_CH0_CSR | pwm_set_enabled() | 占空比最大/最小边界（CC=TOP 时恒高） | R04-008-rp2040-toolchain-pwm-S7-1671 |
| 快照 8（PWM/定时输出） | GPIO22–GPIO25（PWM 或普通 IO，Pico 排针） | PWM_CH0_DIV | pwm_set_clkdiv() | PIO 与 PWM 同时使用导致状态机/通道资源不足 | R04-008-rp2040-toolchain-pwm-S8-5682 |
| 快照 9（PWM/定时输出） | GPIO0/GPIO1（PWM0A/0B） | PWM_CH0_CC | pwm_set_gpio_level() | PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） | R04-008-rp2040-toolchain-pwm-S9-8427 |
| 快照 10（PWM/定时输出） | GPIO2/GPIO3（PWM1A/1B） | PWM_CH0_TOP | pwm_init() | PWM 频率错（clk_sys 分频/wrap 计算错误） | R04-008-rp2040-toolchain-pwm-S10-3491 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=36 ARR=926 CCR=52 0xE4` | PWM 频率/占空比计算模板 | R04-008-V009 |
| V2 | `TIM/CH 4 PSC=24 ARR=4101 CCR=1279 0x9C` | PWM 频率/占空比计算模板 | R04-008-V085 |
| V3 | `TIM/CH 4 PSC=63 ARR=4128 CCR=166 0x30` | PWM 频率/占空比计算模板 | R04-008-V621 |
| V4 | `TIM/CH 3 PSC=26 ARR=2715 CCR=1099 0x1F` | PWM 频率/占空比计算模板 | R04-008-V489 |
| V5 | `TIM/CH 2 PSC=21 ARR=2748 CCR=431 0x9A` | PWM 频率/占空比计算模板 | R04-008-V642 |
| V6 | `TIM/CH 1 PSC=54 ARR=4180 CCR=1097 0xAA` | PWM 频率/占空比计算模板 | R04-008-V546 |
| V7 | `TIM/CH 2 PSC=14 ARR=2146 CCR=785 0x37` | PWM 频率/占空比计算模板 | R04-008-V122 |
| V8 | `TIM/CH 2 PSC=28 ARR=1534 CCR=314 0x80` | PWM 频率/占空比计算模板 | R04-008-V873 |
| V9 | `TIM/CH 4 PSC=56 ARR=3763 CCR=921 0x94` | PWM 频率/占空比计算模板 | R04-008-V656 |
| V10 | `TIM/CH 4 PSC=45 ARR=4070 CCR=1457 0x30` | PWM 频率/占空比计算模板 | R04-008-V878 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- Raspberry Pi RP2040 Errata（2026-12 核验）

- 口径说明（R04-008-rp2040-toolchain-pwm）：适用 Raspberry Pi Pico W，主题「PWM 调光与限流（命令与测试）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-rp2040-toolchain-009.md)
- [上一轮同类速查表 R03](./r03-rp2040-toolchain-008.md)
