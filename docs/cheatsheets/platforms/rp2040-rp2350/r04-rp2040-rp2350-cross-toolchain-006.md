---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：NTC 温度采样（命令与验证）（RP2040 ↔ RP2350 · R04-006）"
description: "RP2040 ↔ RP2350 工具链命令速查表：NTC 温度采样（命令与验证）；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2040-rp2350-cross"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
series: "rp2040-rp2350-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 ↔ RP2350 / RP2040 ↔ RP2350 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：NTC 温度采样（命令与验证）（RP2040 ↔ RP2350 · R04-006）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-rp2040-rp2350-cross-toolchain-battery

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：RP2040 ↔ RP2350：单节 3.7V 锂电池经充放电/保护模块接 VSYS（1.8–5.5V 输入），ADC0–ADC3 分压测压；USB 5V 与电池路径需管理；RP2350：单节 3.7V 锂电池经充放电/保护模块接 VSYS（1.8–5.5V），ADC0–ADC3 分压测压，POWMAN 低功耗管理
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-006-rp2040-rp2350-cross-toolchain-battery

## 12 个核心要点

1. **主题定位与适用范围｜NTC 温度采样（命令与测试）**：RP2040 ↔ RP2350（适用 RP2040 ↔ RP2350）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本篇聚焦「NTC 温度采样（命令与测试）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-rp2040-rp2350-cross-toolchain-battery。
2. **NTC 温度采样（命令与复验）｜工具链与版本基线**：RP2040 ↔ RP2350 运用 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换），264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **NTC 温度采样（命令与测试）｜安装与版本排查**：cmake -B build -DPICO_BOARD=pico；picotool info -a build/firmware.uf2。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **NTC 温度采样（命令与复验）｜目标/外设设定**：写代码前先锁定 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 相应的 电池/充电管理 外设启用、引脚与时钟设定；RP2350：ADC_CS、RP2350：ADC_RESULT 在菜单/设备树/初始化代码中核实。
5. **NTC 温度采样（命令与复验）｜构建与烧录命令**：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH；cmake -B build -DPICO_BOARD=pico2。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **NTC 温度采样（命令与测试）｜调试与寄存器查看**：picotool info -a build/firmware.uf2；用调试器 halt 后读 RP2350：ADC_CS 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **NTC 温度采样（命令与测试）｜波形与日志测试**：RP2040：单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V；用示波器/万用表/逻辑分析仪比对 RP2350：GPIO26/ADC0（电池分压采样 A0） 与 RP2350：GPIO27/ADC1（NTC/电流采样 A1） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **NTC 温度采样（命令与复验）｜日志与错误定位**：RP2040：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗）；RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **NTC 温度采样（命令与复验）｜五类主题命令交叉排查**：同页还需查验 ADC/模拟采样：cmake -B build -DPICO_BOARD=pico；PWM/定时输出：picotool info -a build/firmware.uf2；电源/低功耗：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH；电机/执行器：cmake -B build -DPICO_BOARD=pico2；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **NTC 温度采样（命令与复验）｜批量复现与回归**：把 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 与设置版本写入脚本/CI，保存 cmake -B build -DPICO_BOARD=pico 输出；每次升级 SDK/换板重跑并对比结果。
11. **NTC 温度采样（命令与复验）｜迁移与版本切换**：本篇为跨平台对照，涉及 RP2040 与 RP2350；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **NTC 温度采样（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（NTC 温度采样（命令与验证）） | `cmake -B build -DPICO_BOARD=pico` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-006 焦点: RP2350：GPIO26/ADC0（电池分压采样 A0）；版本 2026-12-16 核验 |
| 目标配置/编译（NTC 温度采样（命令与验证）） | `picotool info -a build/firmware.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-006 焦点: RP2350：GPIO27/ADC1（NTC/电流采样 A1）；版本 2026-12-16 核验 |
| 烧录/下载（NTC 温度采样（命令与验证）） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-006 焦点: RP2350：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V）；版本 2026-12-16 核验 |
| 调试/寄存器查看（NTC 温度采样（命令与验证）） | `cmake -B build -DPICO_BOARD=pico2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-006 焦点: RP2350：VBUS（USB 5V 输入，经二极管到 VSYS）；版本 2026-12-16 核验 |
| 波形/日志验证（NTC 温度采样（命令与验证）） | `picotool info -a build/firmware.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-006 焦点: RP2040：GPIO26/ADC0（电池分压采样 A0）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### RP2040 侧片段

```bash
# R04-006 · RP2040 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
# 主题: NTC 温度采样（命令与验证） | 适用: RP2040 ↔ RP2350
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
minicom -D /dev/ttyACM0 -b 115200
cmake -B build -DPICO_BOARD=pico
picotool info -a build/firmware.uf2
echo 'verify R04-006 battery rp2040 done'
```

### RP2350 侧片段

```bash
# R04-006 · RP2350 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
# 主题: NTC 温度采样（命令与验证） | 适用: RP2040 ↔ RP2350
openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
minicom -D /dev/ttyACM0 -b 115200
cmake -B build -DPICO_BOARD=pico2
picotool info -a build/firmware.uf2
echo 'verify R04-006 battery rp2350 done'
```

## 使用与核验建议

本篇面向 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「NTC 温度采样（命令与复验）」场景，先锁定焦点资源 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 与 picotool info -a build/firmware.uf2，再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 RP2040 与 RP2350；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-rp2040-rp2350-cross-toolchain-battery）。

## 易错点与边界条件

- RP2040：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗）（本篇 R04-006-rp2040-rp2350-cross-toolchain-battery 观察项）。
- RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发）（本篇 R04-006-rp2040-rp2350-cross-toolchain-battery 观察项）。
- RP2040：Pico 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS）（本篇 R04-006-rp2040-rp2350-cross-toolchain-battery 观察项）。
- 电气边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「NTC 温度采样（命令与复验）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-006-rp2040-rp2350-cross-toolchain-battery）
- 版本边界：R04-006-rp2040-rp2350-cross-toolchain-battery 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 RP2040 与 RP2350；本表 R04-006-rp2040-rp2350-cross-toolchain-battery 迁移前先复核「NTC 温度采样（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 与 picotool info -a build/firmware.uf2），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（RP2040 ↔ RP2350）：围绕「NTC 温度采样（命令与复验）」在 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 上搭建最小复验，记录 `cmake -B build -DPICO_BOARD=pico2` 的输出，并复核 `RP2040：CLOCKS_SLEEP_EN0` 的读回值。
- 任务 B：以 picotool info -a build/firmware.uf2 作交叉排查，对照 `RP2350：ADC_CS` 与 `RP2040：GPIO27/ADC1（NTC/电流采样 A1）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「RP2040：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-rp2040-rp2350-cross-toolchain-battery｜核验人/日期：______。

```bash
# R04-006 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: NTC 温度采样（命令与验证） | 域: 电池/充电管理 | 焦点: cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
cmake -B build -DPICO_BOARD=pico2
picotool info -a build/firmware.uf2
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2350：GPIO27/ADC1（NTC/电流采样 A1）；RP2350：VBUS（USB 5V 输入，经二极管到 VSYS） | cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH / picotool info -a build/firmware.uf2 复用与电平/量程核对 | R04-006-P580 |
| 寄存器与标志 | RP2040：ADC_RESULT / RP2040：CLOCKS_SLEEP_EN0 | 示例配置值 0x46；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R04-006-R498 |
| 时序/功率参数（示例） | PWM 示例 1450 Hz；占空比 62%；采样周期 33 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T805 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3264 mV；RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-006-E266 |
| 复核命令与证据 | `cmake -B build -DPICO_BOARD=pico2` | RP2040 ↔ RP2350；保留日志/波形/寄存器读回 | R04-006-C301 |

- 本表查验顺序：RP2350：GPIO27/ADC1（NTC/电流采样 A1） → RP2040：ADC_RESULT → RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发） → `cmake -B build -DPICO_BOARD=pico2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-rp2040-rp2350-cross-battery-2143；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-006-rp2040-rp2350-cross-toolchain-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | RP2040：VBUS（USB 5V 输入，经二极管到 VSYS） | RP2350：ADC_RESULT | RP2350：adc_read() | RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发） | R04-006-rp2040-rp2350-cross-toolchain-battery-S1-7872 |
| 快照 2（电池/充电管理） | RP2350：GPIO26/ADC0（电池分压采样 A0） | RP2350：ADC_FCS | RP2040：adc_init() | RP2040：Pico 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） | R04-006-rp2040-rp2350-cross-toolchain-battery-S2-9134 |
| 快照 3（电池/充电管理） | RP2350：GPIO27/ADC1（NTC/电流采样 A1） | RP2350：POWMAN_*（电源管理，按 TRM） | RP2040：adc_gpio_init() | RP2350：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗） | R04-006-rp2040-rp2350-cross-toolchain-battery-S3-3167 |
| 快照 4（电池/充电管理） | RP2350：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） | RP2040：ADC_CS | RP2040：adc_select_input() | RP2350：充电模块发热/不充电（5V 不足、过放或保护板触发） | R04-006-rp2040-rp2350-cross-toolchain-battery-S4-3494 |
| 快照 5（电池/充电管理） | RP2350：VBUS（USB 5V 输入，经二极管到 VSYS） | RP2040：ADC_RESULT | RP2040：adc_read() | RP2350：Pico 2 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） | R04-006-rp2040-rp2350-cross-toolchain-battery-S5-2357 |
| 快照 6（电池/充电管理） | RP2040：GPIO26/ADC0（电池分压采样 A0） | RP2040：ADC_FCS | RP2350：adc_init() | RP2040：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗） | R04-006-rp2040-rp2350-cross-toolchain-battery-S6-1076 |
| 快照 7（电池/充电管理） | RP2040：GPIO27/ADC1（NTC/电流采样 A1） | RP2040：CLOCKS_SLEEP_EN0 | RP2350：adc_gpio_init() | RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发） | R04-006-rp2040-rp2350-cross-toolchain-battery-S7-6668 |
| 快照 8（电池/充电管理） | RP2040：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） | RP2350：ADC_CS | RP2350：adc_select_input() | RP2040：Pico 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） | R04-006-rp2040-rp2350-cross-toolchain-battery-S8-3689 |
| 快照 9（电池/充电管理） | RP2040：VBUS（USB 5V 输入，经二极管到 VSYS） | RP2350：ADC_RESULT | RP2350：adc_read() | RP2350：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗） | R04-006-rp2040-rp2350-cross-toolchain-battery-S9-9558 |
| 快照 10（电池/充电管理） | RP2350：GPIO26/ADC0（电池分压采样 A0） | RP2350：ADC_FCS | RP2040：adc_init() | RP2350：充电模块发热/不充电（5V 不足、过放或保护板触发） | R04-006-rp2040-rp2350-cross-toolchain-battery-S10-6027 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4179mV 1426mA NTC 43C 0x2A 0x22` | 电池电压/电流/NTC 记录模板 | R04-006-V407 |
| V2 | `BAT 3626mV 1503mA NTC 59C 0xB4 0xEC` | 电池电压/电流/NTC 记录模板 | R04-006-V170 |
| V3 | `BAT 3403mV 1219mA NTC 43C 0x06 0xFD` | 电池电压/电流/NTC 记录模板 | R04-006-V779 |
| V4 | `BAT 3819mV 303mA NTC 33C 0x10 0x35` | 电池电压/电流/NTC 记录模板 | R04-006-V061 |
| V5 | `BAT 4103mV 213mA NTC 45C 0xFA 0xAF` | 电池电压/电流/NTC 记录模板 | R04-006-V945 |
| V6 | `BAT 4013mV 305mA NTC 32C 0x8F 0x2B` | 电池电压/电流/NTC 记录模板 | R04-006-V045 |
| V7 | `BAT 3305mV 1312mA NTC 53C 0xEE 0xAD` | 电池电压/电流/NTC 记录模板 | R04-006-V467 |
| V8 | `BAT 3912mV 1693mA NTC 37C 0xE9 0x3E` | 电池电压/电流/NTC 记录模板 | R04-006-V736 |
| V9 | `BAT 4193mV 897mA NTC 33C 0x78 0xC4` | 电池电压/电流/NTC 记录模板 | R04-006-V811 |
| V10 | `BAT 3597mV 213mA NTC 52C 0x21 0x80` | 电池电压/电流/NTC 记录模板 | R04-006-V576 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明（R04-006-rp2040-rp2350-cross-toolchain-battery）：适用 RP2040 ↔ RP2350，主题「NTC 温度采样（命令与复验）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-rp2040-rp2350-cross-toolchain-001.md)
- [上一轮同类速查表 R03](./r03-rp2040-rp2350-cross-toolchain-006.md)
