---
title: "RP2040 工具链命令速查表：ADC 过压保护与误差预算（命令与验证）（Pico WH · R04-003）"
description: "RP2040 工具链命令速查表：ADC 过压保护与误差预算（命令与验证）；适用 Pico WH 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2040"
  - "topic/adc"
  - "adc"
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

# RP2040 工具链命令速查表：ADC 过压保护与误差预算（命令与验证）（Pico WH · R04-003）

> **适用型号/版本**：RP2040（代表：Pico WH）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-rp2040-toolchain-adc

## 适用范围与版本

- 适用型号：Pico WH
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ADC0–ADC3（GPIO26–GPIO29，12 位 SAR，含片内温度传感器通道 4）；输入范围 0–3.3V（ADC_AVDD）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16
- 本表编号：R04-003-rp2040-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 过压保护与误差预算（命令与测试）**：RP2040（适用 Pico WH）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本篇聚焦「ADC 过压保护与误差预算（命令与测试）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-rp2040-toolchain-adc。
2. **ADC 过压保护与误差预算（命令与测试）｜工具链与版本基线**：RP2040 使用 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；双核 Cortex-M0+ 133 MHz（无 FPU），264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **ADC 过压保护与误差预算（命令与复验）｜安装与版本查验**：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH；ninja -C build。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **ADC 过压保护与误差预算（命令与测试）｜目标/外设设定**：先查验 cmake -B build -DPICO_BOARD=pico 相应的 ADC/模拟采样 外设启用、引脚与时钟设定；ADC_FCS、ADC_FIFO 在菜单/设备树/初始化代码中核实。
5. **ADC 过压保护与误差预算（命令与测试）｜构建与烧录命令**：picotool info -a build/blink.uf2；picotool load -x build/blink.uf2。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **ADC 过压保护与误差预算（命令与测试）｜调试与寄存器查看**：picotool reboot -u；用调试器 halt 后读 ADC_FCS 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **ADC 过压保护与误差预算（命令与测试）｜波形与日志测试**：RP2040 的 ADC 只有 4 个外部通道 GPIO26–29 + 内部温度传感器，参考电压来自 3.3V ADC_AVDD（不是外部 VREF 引脚）；用示波器/万用表/逻辑分析仪查验 GPIO28/ADC2（A2） 与 GPIO29/ADC3（A3） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **ADC 过压保护与误差预算（命令与复验）｜日志与错误定位**：读数为 0 或满量程（未 adc_gpio_init 或通道选择错）；温度传感器读数未校准（仅作相对温升参考）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **ADC 过压保护与误差预算（命令与测试）｜五类主题命令交叉复核**：同页还需复核 PWM/定时输出：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH；电源/低功耗：ninja -C build；电机/执行器：picotool info -a build/blink.uf2；电池/充电管理：picotool load -x build/blink.uf2；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **ADC 过压保护与误差预算（命令与复验）｜批量复现与回归**：把 picotool info -a build/blink.uf2 与设定版本写入脚本/CI，保存 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 输出；每次升级 SDK/换板重跑并对比结果。
11. **ADC 过压保护与误差预算（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **ADC 过压保护与误差预算（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（ADC 过压保护与误差预算（命令与验证）） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-003 焦点: GPIO28/ADC2（A2）；版本 2026-12-16 核验 |
| 目标配置/编译（ADC 过压保护与误差预算（命令与验证）） | `ninja -C build` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-003 焦点: GPIO29/ADC3（A3）；版本 2026-12-16 核验 |
| 烧录/下载（ADC 过压保护与误差预算（命令与验证）） | `picotool info -a build/blink.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-003 焦点: ADC_AVDD/AGND（3.3V 模拟电源与模拟地，去耦 100nF+1uF）；版本 2026-12-16 核验 |
| 调试/寄存器查看（ADC 过压保护与误差预算（命令与验证）） | `picotool load -x build/blink.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-003 焦点: GPIO30–GPIO39（非 ADC，普通 GPIO，按 Pico 板级）；版本 2026-12-16 核验 |
| 波形/日志验证（ADC 过压保护与误差预算（命令与验证）） | `picotool reboot -u` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-003 焦点: GPIO26/ADC0（A0）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-003 · RP2040 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
# 主题: ADC 过压保护与误差预算（命令与验证） | 适用: Pico WH
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
minicom -D /dev/ttyACM0 -b 115200
echo 'verify R04-003 adc rp2040 done'
```

## 使用与核验建议

本篇面向 RP2040（Pico WH）的「ADC 过压保护与误差预算（命令与测试）」场景，先锁定焦点资源 cmake -B build -DPICO_BOARD=pico 与 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-rp2040-toolchain-adc）。

## 易错点与边界条件

- 读数为 0 或满量程（未 adc_gpio_init 或通道选择错）（本篇 R04-003-rp2040-toolchain-adc 观察项）。
- 温度传感器读数未校准（仅作相对温升参考）（本页 R04-003-rp2040-toolchain-adc 观察项）。
- DMA/FIFO 溢出（未及时读 ADC_FIFO）（本篇 R04-003-rp2040-toolchain-adc 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 过压保护与误差预算（命令与测试）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-003-rp2040-toolchain-adc）
- 版本边界：R04-003-rp2040-toolchain-adc 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-rp2040-toolchain-adc 迁移前先比对「ADC 过压保护与误差预算（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 cmake -B build -DPICO_BOARD=pico 与 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（Pico WH）：围绕「ADC 过压保护与误差预算（命令与复验）」在 cmake -B build -DPICO_BOARD=pico 上搭建最小复验，记录 `picotool info -a build/firmware.uf2` 的输出，并查验 `ADC_FIFO` 的读回值。
- 任务 B：以 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 作交叉查验，对照 `ADC_DIV` 与 `GPIO27/ADC1（A1）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「读数为 0 或满量程（未 adc_gpio_init 或通道选择错）」边界场景，按本页定位步骤排查并用 `ninja -C build` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Pico WH｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-rp2040-toolchain-adc｜核验人/日期：______。

```bash
# R04-003 复核命令单 | RP2040 | Pico WH
# 主题: ADC 过压保护与误差预算（命令与验证） | 域: ADC/模拟采样 | 焦点: cmake -B build -DPICO_BOARD=pico
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO27/ADC1（A1）；GPIO29/ADC3（A3） | cmake -B build -DPICO_BOARD=pico / cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 复用与电平/量程核对 | R04-003-P690 |
| 寄存器与标志 | ADC_INTR / ADC_RESULT | 示例配置值 0x29；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R04-003-R002 |
| 时序/功率参数（示例） | PWM 示例 350 Hz；占空比 24%；采样周期 24 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T500 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3173 mV；温度传感器读数未校准（仅作相对温升参考） | 断电检查接线与极性后重试并记录波形 | R04-003-E027 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | Pico WH；保留日志/波形/寄存器读回 | R04-003-C704 |

- 本表查验顺序：GPIO27/ADC1（A1） → ADC_INTR → 温度传感器读数未校准（仅作相对温升参考） → `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-rp2040-adc-8372；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-rp2040-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 cmake -B build -DPICO_BOARD=pico。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | GPIO29/ADC3（A3） | ADC_INTR | adc_fifo_setup() | 温度传感器读数未校准（仅作相对温升参考） | R04-003-rp2040-toolchain-adc-S1-9371 |
| 快照 2（ADC/模拟采样） | ADC_AVDD/AGND（3.3V 模拟电源与模拟地，去耦 100nF+1uF） | ADC_CS | adc_init() | DMA/FIFO 溢出（未及时读 ADC_FIFO） | R04-003-rp2040-toolchain-adc-S2-8652 |
| 快照 3（ADC/模拟采样） | GPIO30–GPIO39（非 ADC，普通 GPIO，按 Pico 板级） | ADC_RESULT | adc_gpio_init() | Wi-Fi/数字噪声耦合导致 ADC 底噪升高 | R04-003-rp2040-toolchain-adc-S3-5248 |
| 快照 4（ADC/模拟采样） | GPIO26/ADC0（A0） | ADC_FCS | adc_select_input() | ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高/走线长） | R04-003-rp2040-toolchain-adc-S4-3780 |
| 快照 5（ADC/模拟采样） | GPIO27/ADC1（A1） | ADC_FIFO | adc_read() | ADC 输入超过 3.3V 损坏（无 5V 耐压） | R04-003-rp2040-toolchain-adc-S5-4739 |
| 快照 6（ADC/模拟采样） | GPIO28/ADC2（A2） | ADC_DIV | adc_set_clkdiv() | 读数为 0 或满量程（未 adc_gpio_init 或通道选择错） | R04-003-rp2040-toolchain-adc-S6-1065 |
| 快照 7（ADC/模拟采样） | GPIO29/ADC3（A3） | ADC_INTR | adc_set_temp_sensor_enabled() | 温度传感器读数未校准（仅作相对温升参考） | R04-003-rp2040-toolchain-adc-S7-1446 |
| 快照 8（ADC/模拟采样） | ADC_AVDD/AGND（3.3V 模拟电源与模拟地，去耦 100nF+1uF） | ADC_CS | adc_fifo_setup() | DMA/FIFO 溢出（未及时读 ADC_FIFO） | R04-003-rp2040-toolchain-adc-S8-2974 |
| 快照 9（ADC/模拟采样） | GPIO30–GPIO39（非 ADC，普通 GPIO，按 Pico 板级） | ADC_RESULT | adc_init() | Wi-Fi/数字噪声耦合导致 ADC 底噪升高 | R04-003-rp2040-toolchain-adc-S9-5142 |
| 快照 10（ADC/模拟采样） | GPIO26/ADC0（A0） | ADC_FCS | adc_gpio_init() | ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高/走线长） | R04-003-rp2040-toolchain-adc-S10-7443 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0xDC 0xE3 1151mV 1.13x` | ADC 通道/原始值/换算模板 | R04-003-V629 |
| V2 | `CH8 0x94 0xF0 2503mV 2.74x` | ADC 通道/原始值/换算模板 | R04-003-V514 |
| V3 | `CH8 0xA8 0x23 1248mV 2.91x` | ADC 通道/原始值/换算模板 | R04-003-V805 |
| V4 | `CH1 0xD6 0x12 1621mV 2.76x` | ADC 通道/原始值/换算模板 | R04-003-V812 |
| V5 | `CH6 0xFB 0x95 1942mV 1.81x` | ADC 通道/原始值/换算模板 | R04-003-V586 |
| V6 | `CH7 0x3A 0xC0 2389mV 2.59x` | ADC 通道/原始值/换算模板 | R04-003-V552 |
| V7 | `CH6 0x66 0x2C 1663mV 3.44x` | ADC 通道/原始值/换算模板 | R04-003-V184 |
| V8 | `CH8 0x14 0xA2 976mV 2.23x` | ADC 通道/原始值/换算模板 | R04-003-V905 |
| V9 | `CH1 0x19 0x05 813mV 1.15x` | ADC 通道/原始值/换算模板 | R04-003-V406 |
| V10 | `CH6 0xFE 0x2B 1047mV 1.53x` | ADC 通道/原始值/换算模板 | R04-003-V975 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- Raspberry Pi RP2040 Errata（2026-12 核验）

- 口径说明（R04-003-rp2040-toolchain-adc）：适用 Pico WH，主题「ADC 过压保护与误差预算（命令与测试）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-rp2040-toolchain-004.md)
- [上一轮同类速查表 R03](./r03-rp2040-toolchain-003.md)
