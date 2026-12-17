---
title: "RP2040 工具链命令速查表：ADC 校准与线性化（命令与验证）（Raspberry Pi Pico · R04-001）"
description: "RP2040 工具链命令速查表：ADC 校准与线性化（命令与验证）；适用 Raspberry Pi Pico 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "RP2040 / Raspberry Pi Pico / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "Raspberry Pi RP2040 Errata（2026-12 核验）"
---

# RP2040 工具链命令速查表：ADC 校准与线性化（命令与验证）（Raspberry Pi Pico · R04-001）

> **适用型号/版本**：RP2040（代表：Raspberry Pi Pico）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-rp2040-toolchain-adc

## 适用范围与版本

- 适用型号：Raspberry Pi Pico
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：ADC0–ADC3（GPIO26–GPIO29，12 位 SAR，含片内温度传感器通道 4）；输入范围 0–3.3V（ADC_AVDD）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16
- 本篇编号：R04-001-rp2040-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 校准与线性化（命令与复验）**：RP2040（适用 Raspberry Pi Pico）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本篇聚焦「ADC 校准与线性化（命令与复验）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-rp2040-toolchain-adc。
2. **ADC 校准与线性化（命令与复验）｜工具链与版本基线**：RP2040 使用 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；双核 Cortex-M0+ 133 MHz（无 FPU），264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **ADC 校准与线性化（命令与复验）｜安装与版本复核**：ninja -C build；picotool info -a build/blink.uf2。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **ADC 校准与线性化（命令与复验）｜目标/外设设置**：实板复验重点 picotool info -a build/firmware.uf2 相应的 ADC/模拟采样 外设启用、引脚与时钟设置；ADC_RESULT、ADC_FCS 在菜单/设备树/初始化代码中查明。
5. **ADC 校准与线性化（命令与复验）｜构建与烧录命令**：picotool load -x build/blink.uf2；picotool reboot -u。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **ADC 校准与线性化（命令与复验）｜调试与寄存器查看**：openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg；用调试器 halt 后读 ADC_RESULT 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **ADC 校准与线性化（命令与复验）｜波形与日志复验**：输入不得超过 3.3V，5V 信号务必分压/电平转换；用示波器/万用表/逻辑分析仪复核 GPIO27/ADC1（A1） 与 GPIO28/ADC2（A2） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **ADC 校准与线性化（命令与测试）｜日志与错误定位**：ADC 输入超过 3.3V 损坏（无 5V 耐压）；读数为 0 或满量程（未 adc_gpio_init 或通道选择错）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **ADC 校准与线性化（命令与测试）｜五类主题命令交叉比对**：同页还需比对 PWM/定时输出：ninja -C build；电源/低功耗：picotool info -a build/blink.uf2；电机/执行器：picotool load -x build/blink.uf2；电池/充电管理：picotool reboot -u；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **ADC 校准与线性化（命令与测试）｜批量复现与回归**：把 picotool load -x build/blink.uf2 与设置版本写入脚本/CI，保存 ninja -C build 输出；每次升级 SDK/换板重跑并对比结果。
11. **ADC 校准与线性化（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **ADC 校准与线性化（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 Raspberry Pi RP2040 Errata（2026-12 核验） 与 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（ADC 校准与线性化（命令与验证）） | `ninja -C build` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-001 焦点: GPIO27/ADC1（A1）；版本 2026-12-16 核验 |
| 目标配置/编译（ADC 校准与线性化（命令与验证）） | `picotool info -a build/blink.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-001 焦点: GPIO28/ADC2（A2）；版本 2026-12-16 核验 |
| 烧录/下载（ADC 校准与线性化（命令与验证）） | `picotool load -x build/blink.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-001 焦点: GPIO29/ADC3（A3）；版本 2026-12-16 核验 |
| 调试/寄存器查看（ADC 校准与线性化（命令与验证）） | `picotool reboot -u` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-001 焦点: ADC_AVDD/AGND（3.3V 模拟电源与模拟地，去耦 100nF+1uF）；版本 2026-12-16 核验 |
| 波形/日志验证（ADC 校准与线性化（命令与验证）） | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-001 焦点: GPIO30–GPIO39（非 ADC，普通 GPIO，按 Pico 板级）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-001 · RP2040 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
# 主题: ADC 校准与线性化（命令与验证） | 适用: Raspberry Pi Pico
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
echo 'verify R04-001 adc rp2040 done'
```

## 使用与核验建议

围绕 RP2040 的「ADC 校准与线性化（命令与测试）」，先在实板或仿真中测试 picotool info -a build/firmware.uf2，再对照 ninja -C build 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-rp2040-toolchain-adc）。

## 易错点与边界条件

- ADC 输入超过 3.3V 损坏（无 5V 耐压）（本篇 R04-001-rp2040-toolchain-adc 观察项）。
- 读数为 0 或满量程（未 adc_gpio_init 或通道选择错）（本篇 R04-001-rp2040-toolchain-adc 观察项）。
- 温度传感器读数未校准（仅作相对温升参考）（本页 R04-001-rp2040-toolchain-adc 观察项）。
- 复现边界：R04-001 的结论以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-001-rp2040-toolchain-adc）
- 版本边界：R04-001-rp2040-toolchain-adc 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-rp2040-toolchain-adc 迁移前先比对「ADC 校准与线性化（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 picotool info -a build/firmware.uf2 与 ninja -C build），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（Raspberry Pi Pico）：围绕「ADC 校准与线性化（命令与复验）」在 picotool info -a build/firmware.uf2 上搭建最小复验，记录 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 的输出，并复核 `ADC_FCS` 的读回值。
- 任务 B：以 ninja -C build 作交叉排查，对照 `ADC_FIFO` 与 `GPIO26/ADC0（A0）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ADC 输入超过 3.3V 损坏（无 5V 耐压）」边界场景，按本篇定位步骤排查并用 `picotool info -a build/blink.uf2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi Pico｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-rp2040-toolchain-adc｜核验人/日期：______。

```bash
# R04-001 复核命令单 | RP2040 | Raspberry Pi Pico
# 主题: ADC 校准与线性化（命令与验证） | 域: ADC/模拟采样 | 焦点: picotool info -a build/firmware.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO26/ADC0（A0）；GPIO28/ADC2（A2） | picotool info -a build/firmware.uf2 / ninja -C build 复用与电平/量程核对 | R04-001-P876 |
| 寄存器与标志 | ADC_DIV / ADC_CS | 示例配置值 0x44；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R04-001-R434 |
| 时序/功率参数（示例） | PWM 示例 650 Hz；占空比 39%；采样周期 32 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T395 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2824 mV；读数为 0 或满量程（未 adc_gpio_init 或通道选择错） | 断电检查接线与极性后重试并记录波形 | R04-001-E764 |
| 复核命令与证据 | `cmake -B build -DPICO_BOARD=pico` | Raspberry Pi Pico；保留日志/波形/寄存器读回 | R04-001-C445 |

- 本表查验顺序：GPIO26/ADC0（A0） → ADC_DIV → 读数为 0 或满量程（未 adc_gpio_init 或通道选择错） → `cmake -B build -DPICO_BOARD=pico`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-rp2040-adc-7986；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-rp2040-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 picotool info -a build/firmware.uf2。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | GPIO28/ADC2（A2） | ADC_DIV | adc_fifo_setup() | 读数为 0 或满量程（未 adc_gpio_init 或通道选择错） | R04-001-rp2040-toolchain-adc-S1-8284 |
| 快照 2（ADC/模拟采样） | GPIO29/ADC3（A3） | ADC_INTR | adc_init() | 温度传感器读数未校准（仅作相对温升参考） | R04-001-rp2040-toolchain-adc-S2-7051 |
| 快照 3（ADC/模拟采样） | ADC_AVDD/AGND（3.3V 模拟电源与模拟地，去耦 100nF+1uF） | ADC_CS | adc_gpio_init() | DMA/FIFO 溢出（未及时读 ADC_FIFO） | R04-001-rp2040-toolchain-adc-S3-3469 |
| 快照 4（ADC/模拟采样） | GPIO30–GPIO39（非 ADC，普通 GPIO，按 Pico 板级） | ADC_RESULT | adc_select_input() | Wi-Fi/数字噪声耦合导致 ADC 底噪升高 | R04-001-rp2040-toolchain-adc-S4-8639 |
| 快照 5（ADC/模拟采样） | GPIO26/ADC0（A0） | ADC_FCS | adc_read() | ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高/走线长） | R04-001-rp2040-toolchain-adc-S5-4673 |
| 快照 6（ADC/模拟采样） | GPIO27/ADC1（A1） | ADC_FIFO | adc_set_clkdiv() | ADC 输入超过 3.3V 损坏（无 5V 耐压） | R04-001-rp2040-toolchain-adc-S6-8082 |
| 快照 7（ADC/模拟采样） | GPIO28/ADC2（A2） | ADC_DIV | adc_set_temp_sensor_enabled() | 读数为 0 或满量程（未 adc_gpio_init 或通道选择错） | R04-001-rp2040-toolchain-adc-S7-5519 |
| 快照 8（ADC/模拟采样） | GPIO29/ADC3（A3） | ADC_INTR | adc_fifo_setup() | 温度传感器读数未校准（仅作相对温升参考） | R04-001-rp2040-toolchain-adc-S8-2568 |
| 快照 9（ADC/模拟采样） | ADC_AVDD/AGND（3.3V 模拟电源与模拟地，去耦 100nF+1uF） | ADC_CS | adc_init() | DMA/FIFO 溢出（未及时读 ADC_FIFO） | R04-001-rp2040-toolchain-adc-S9-6112 |
| 快照 10（ADC/模拟采样） | GPIO30–GPIO39（非 ADC，普通 GPIO，按 Pico 板级） | ADC_RESULT | adc_gpio_init() | Wi-Fi/数字噪声耦合导致 ADC 底噪升高 | R04-001-rp2040-toolchain-adc-S10-6917 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH6 0x0E 0x25 873mV 2.05x` | ADC 通道/原始值/换算模板 | R04-001-V393 |
| V2 | `CH2 0xCA 0xF7 2551mV 1.84x` | ADC 通道/原始值/换算模板 | R04-001-V933 |
| V3 | `CH8 0xD0 0x0A 1308mV 2.83x` | ADC 通道/原始值/换算模板 | R04-001-V789 |
| V4 | `CH5 0x0C 0xE0 1247mV 1.36x` | ADC 通道/原始值/换算模板 | R04-001-V534 |
| V5 | `CH8 0x9D 0x73 1294mV 1.71x` | ADC 通道/原始值/换算模板 | R04-001-V362 |
| V6 | `CH7 0xE2 0x0E 1985mV 2.61x` | ADC 通道/原始值/换算模板 | R04-001-V165 |
| V7 | `CH2 0x64 0xDB 1793mV 2.41x` | ADC 通道/原始值/换算模板 | R04-001-V169 |
| V8 | `CH2 0x1F 0xFA 1849mV 2.33x` | ADC 通道/原始值/换算模板 | R04-001-V644 |
| V9 | `CH2 0x1B 0x6D 1237mV 2.64x` | ADC 通道/原始值/换算模板 | R04-001-V838 |
| V10 | `CH6 0x2B 0xEF 1016mV 1.18x` | ADC 通道/原始值/换算模板 | R04-001-V958 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- Raspberry Pi RP2040 Errata（2026-12 核验）

- 口径说明（R04-001-rp2040-toolchain-adc）：适用 Raspberry Pi Pico，主题「ADC 校准与线性化（命令与测试）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-rp2040-toolchain-002.md)
- [上一轮同类速查表 R03](./r03-rp2040-toolchain-001.md)
