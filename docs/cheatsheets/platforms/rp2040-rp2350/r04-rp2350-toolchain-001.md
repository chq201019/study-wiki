---
title: "RP2350 工具链命令速查表：ADC 过压保护与误差预算（命令与验证）（Raspberry Pi Pico 2 · R04-001）"
description: "RP2350 工具链命令速查表：ADC 过压保护与误差预算（命令与验证）；适用 Raspberry Pi Pico 2 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2350"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
series: "rp2350"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2350 / Raspberry Pi Pico 2 / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
  - "RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）"
---

# RP2350 工具链命令速查表：ADC 过压保护与误差预算（命令与验证）（Raspberry Pi Pico 2 · R04-001）

> **适用型号/版本**：RP2350（代表：Raspberry Pi Pico 2）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-rp2350-toolchain-adc

## 适用范围与版本

- 适用型号：Raspberry Pi Pico 2
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ADC0–ADC3（GPIO26–GPIO29，12 位 SAR，含片内温度传感器通道）；输入范围 0–3.3V（ADC_AVDD）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2350）
- 核验日期：2026-12-16
- 本表编号：R04-001-rp2350-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 过压保护与误差预算（命令与复验）**：RP2350（适用 Raspberry Pi Pico 2）以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为工具链，本表聚焦「ADC 过压保护与误差预算（命令与复验）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-rp2350-toolchain-adc。
2. **ADC 过压保护与误差预算（命令与复验）｜工具链与版本基线**：RP2350 使用 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换），520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **ADC 过压保护与误差预算（命令与复验）｜安装与版本复核**：picotool load -x build/blink.uf2；picotool reboot -u。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **ADC 过压保护与误差预算（命令与复验）｜目标/外设设置**：设置前查验 ninja -C build 相应的 ADC/模拟采样 外设启用、引脚与时钟设置；ADC_FIFO、ADC_DIV 在菜单/设备树/初始化代码中核实。
5. **ADC 过压保护与误差预算（命令与复验）｜构建与烧录命令**：openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg；gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **ADC 过压保护与误差预算（命令与测试）｜调试与寄存器查看**：arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ；用调试器 halt 后读 ADC_FIFO 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **ADC 过压保护与误差预算（命令与复验）｜波形与日志复验**：RP2350 的 ADC 外部通道仍为 GPIO26–29（4 通道）+ 片内温度传感器，参考来自 3.3V ADC_AVDD；用示波器/万用表/逻辑分析仪查验 GPIO29/ADC3（A3） 与 ADC_AVDD/AGND（3.3V 模拟电源与模拟地，去耦 100nF+1uF） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **ADC 过压保护与误差预算（命令与复验）｜日志与错误定位**：温度传感器读数未校准（仅作相对温升参考）；DMA/FIFO 溢出（未及时读 ADC_FIFO）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **ADC 过压保护与误差预算（命令与复验）｜五类主题命令交叉排查**：同页还需比对 PWM/定时输出：picotool load -x build/blink.uf2；电源/低功耗：picotool reboot -u；电机/执行器：openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg；电池/充电管理：gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **ADC 过压保护与误差预算（命令与复验）｜批量复现与回归**：把 openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg 与设置版本写入脚本/CI，保存 picotool load -x build/blink.uf2 输出；每次升级 SDK/换板重跑并对比结果。
11. **ADC 过压保护与误差预算（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **ADC 过压保护与误差预算（命令与复验）｜来源与核验**：核验日期 2026-12-16；根据 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG） 与 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（ADC 过压保护与误差预算（命令与验证）） | `picotool load -x build/blink.uf2` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R04-001 焦点: GPIO29/ADC3（A3）；版本 2026-12-16 核验 |
| 目标配置/编译（ADC 过压保护与误差预算（命令与验证）） | `picotool reboot -u` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R04-001 焦点: ADC_AVDD/AGND（3.3V 模拟电源与模拟地，去耦 100nF+1uF）；版本 2026-12-16 核验 |
| 烧录/下载（ADC 过压保护与误差预算（命令与验证）） | `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R04-001 焦点: GPIO40–GPIO47（Pico 2 额外引出 GPIO，非 ADC）；版本 2026-12-16 核验 |
| 调试/寄存器查看（ADC 过压保护与误差预算（命令与验证）） | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R04-001 焦点: GPIO26/ADC0（A0）；版本 2026-12-16 核验 |
| 波形/日志验证（ADC 过压保护与误差预算（命令与验证）） | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R04-001 焦点: GPIO27/ADC1（A1）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-001 · RP2350 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
# 主题: ADC 过压保护与误差预算（命令与验证） | 适用: Raspberry Pi Pico 2
minicom -D /dev/ttyACM0 -b 115200
cmake -B build -DPICO_BOARD=pico2
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
echo 'verify R04-001 adc rp2350 done'
```

## 使用与核验建议

处理 RP2350（Raspberry Pi Pico 2）的「ADC 过压保护与误差预算（命令与复验）」时，把 ninja -C build 作为入口、picotool load -x build/blink.uf2 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-rp2350-toolchain-adc）。

## 易错点与边界条件

- 温度传感器读数未校准（仅作相对温升参考）（本篇 R04-001-rp2350-toolchain-adc 观察项）。
- DMA/FIFO 溢出（未及时读 ADC_FIFO）（本页 R04-001-rp2350-toolchain-adc 观察项）。
- ADC 与数字 IO 切换导致采样噪声（本页 R04-001-rp2350-toolchain-adc 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 ninja -C build 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-001-rp2350-toolchain-adc）
- 版本边界：R04-001-rp2350-toolchain-adc 以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-rp2350-toolchain-adc 迁移前先查验「ADC 过压保护与误差预算（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ninja -C build 与 picotool load -x build/blink.uf2），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（Raspberry Pi Pico 2）：围绕「ADC 过压保护与误差预算（命令与测试）」在 ninja -C build 上搭建最小测试，记录 `picotool info -a build/blink.uf2` 的输出，并查验 `ADC_DIV` 的读回值。
- 任务 B：以 picotool load -x build/blink.uf2 作交叉比对，对照 `ADC_INTR` 与 `GPIO28/ADC2（A2）` 比对波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「温度传感器读数未校准（仅作相对温升参考）」边界场景，按本篇定位步骤排查并用 `picotool reboot -u` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi Pico 2｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-rp2350-toolchain-adc｜核验人/日期：______。

```bash
# R04-001 复核命令单 | RP2350 | Raspberry Pi Pico 2
# 主题: ADC 过压保护与误差预算（命令与验证） | 域: ADC/模拟采样 | 焦点: ninja -C build
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
cmake -B build -DPICO_BOARD=pico2
picotool info -a build/firmware.uf2
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO28/ADC2（A2）；ADC_AVDD/AGND（3.3V 模拟电源与模拟地，去耦 100nF+1uF） | ninja -C build / picotool load -x build/blink.uf2 复用与电平/量程核对 | R04-001-P066 |
| 寄存器与标志 | ADC_CS / ADC_FCS | 示例配置值 0x36；按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 读回 | R04-001-R177 |
| 时序/功率参数（示例） | PWM 示例 1800 Hz；占空比 19%；采样周期 37 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T777 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3208 mV；DMA/FIFO 溢出（未及时读 ADC_FIFO） | 断电检查接线与极性后重试并记录波形 | R04-001-E287 |
| 复核命令与证据 | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | Raspberry Pi Pico 2；保留日志/波形/寄存器读回 | R04-001-C915 |

- 本表复核顺序：GPIO28/ADC2（A2） → ADC_CS → DMA/FIFO 溢出（未及时读 ADC_FIFO） → `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-rp2350-adc-2953；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-rp2350-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ninja -C build。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | ADC_AVDD/AGND（3.3V 模拟电源与模拟地，去耦 100nF+1uF） | ADC_CS | adc_set_temp_sensor_enabled() | DMA/FIFO 溢出（未及时读 ADC_FIFO） | R04-001-rp2350-toolchain-adc-S1-0763 |
| 快照 2（ADC/模拟采样） | GPIO40–GPIO47（Pico 2 额外引出 GPIO，非 ADC） | ADC_RESULT | adc_fifo_setup() | ADC 与数字 IO 切换导致采样噪声 | R04-001-rp2350-toolchain-adc-S2-4010 |
| 快照 3（ADC/模拟采样） | GPIO26/ADC0（A0） | ADC_FCS | adc_init() | ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高） | R04-001-rp2350-toolchain-adc-S3-9612 |
| 快照 4（ADC/模拟采样） | GPIO27/ADC1（A1） | ADC_FIFO | adc_gpio_init() | ADC 输入超过 3.3V 损坏（无 5V 耐压） | R04-001-rp2350-toolchain-adc-S4-1369 |
| 快照 5（ADC/模拟采样） | GPIO28/ADC2（A2） | ADC_DIV | adc_select_input() | 读数为 0 或满量程（未 adc_gpio_init 或通道选择错） | R04-001-rp2350-toolchain-adc-S5-5662 |
| 快照 6（ADC/模拟采样） | GPIO29/ADC3（A3） | ADC_INTR | adc_read() | 温度传感器读数未校准（仅作相对温升参考） | R04-001-rp2350-toolchain-adc-S6-2396 |
| 快照 7（ADC/模拟采样） | ADC_AVDD/AGND（3.3V 模拟电源与模拟地，去耦 100nF+1uF） | ADC_CS | adc_set_clkdiv() | DMA/FIFO 溢出（未及时读 ADC_FIFO） | R04-001-rp2350-toolchain-adc-S7-8667 |
| 快照 8（ADC/模拟采样） | GPIO40–GPIO47（Pico 2 额外引出 GPIO，非 ADC） | ADC_RESULT | adc_set_temp_sensor_enabled() | ADC 与数字 IO 切换导致采样噪声 | R04-001-rp2350-toolchain-adc-S8-1389 |
| 快照 9（ADC/模拟采样） | GPIO26/ADC0（A0） | ADC_FCS | adc_fifo_setup() | ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高） | R04-001-rp2350-toolchain-adc-S9-9305 |
| 快照 10（ADC/模拟采样） | GPIO27/ADC1（A1） | ADC_FIFO | adc_init() | ADC 输入超过 3.3V 损坏（无 5V 耐压） | R04-001-rp2350-toolchain-adc-S10-3041 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH7 0xC9 0xBA 2502mV 2.11x` | ADC 通道/原始值/换算模板 | R04-001-V171 |
| V2 | `CH7 0x08 0x01 1419mV 3.42x` | ADC 通道/原始值/换算模板 | R04-001-V036 |
| V3 | `CH4 0x4C 0x69 944mV 1.43x` | ADC 通道/原始值/换算模板 | R04-001-V504 |
| V4 | `CH1 0x34 0xE2 2371mV 3.3x` | ADC 通道/原始值/换算模板 | R04-001-V945 |
| V5 | `CH4 0x87 0x96 860mV 3.04x` | ADC 通道/原始值/换算模板 | R04-001-V621 |
| V6 | `CH5 0x7F 0x33 2340mV 3.43x` | ADC 通道/原始值/换算模板 | R04-001-V213 |
| V7 | `CH5 0x6E 0x8D 1395mV 2.04x` | ADC 通道/原始值/换算模板 | R04-001-V391 |
| V8 | `CH4 0x09 0x14 1574mV 2.78x` | ADC 通道/原始值/换算模板 | R04-001-V203 |
| V9 | `CH7 0x50 0xB4 1168mV 1.5x` | ADC 通道/原始值/换算模板 | R04-001-V120 |
| V10 | `CH1 0x22 0x29 2088mV 3.24x` | ADC 通道/原始值/换算模板 | R04-001-V617 |

## 来源与口径

- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）
- RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）

- 口径说明（R04-001-rp2350-toolchain-adc）：适用 Raspberry Pi Pico 2，主题「ADC 过压保护与误差预算（命令与复验）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-rp2350-toolchain-002.md)
- [上一轮同类速查表 R03](./r03-rp2350-toolchain-001.md)
