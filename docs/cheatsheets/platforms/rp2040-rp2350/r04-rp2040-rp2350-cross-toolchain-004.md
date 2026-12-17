---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：充电芯片使能与状态（命令与验证）（RP2040 ↔ RP2350 · R04-004）"
description: "RP2040 ↔ RP2350 工具链命令速查表：充电芯片使能与状态（命令与验证）；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 工具链命令速查表：充电芯片使能与状态（命令与验证）（RP2040 ↔ RP2350 · R04-004）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-rp2040-rp2350-cross-toolchain-battery

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：RP2040 ↔ RP2350：单节 3.7V 锂电池经充放电/保护模块接 VSYS（1.8–5.5V 输入），ADC0–ADC3 分压测压；USB 5V 与电池路径需管理；RP2350：单节 3.7V 锂电池经充放电/保护模块接 VSYS（1.8–5.5V），ADC0–ADC3 分压测压，POWMAN 低功耗管理
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16
- 本表编号：R04-004-rp2040-rp2350-cross-toolchain-battery

## 12 个核心要点

1. **主题定位与适用范围｜充电芯片使能与状态（命令与复验）**：RP2040 ↔ RP2350（适用 RP2040 ↔ RP2350）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本表聚焦「充电芯片使能与状态（命令与复验）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-rp2040-rp2350-cross-toolchain-battery。
2. **充电芯片使能与状态（命令与测试）｜工具链与版本基线**：RP2040 ↔ RP2350 使用 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换），264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **充电芯片使能与状态（命令与测试）｜安装与版本查验**：picotool info -a build/firmware.uf2；cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **充电芯片使能与状态（命令与复验）｜目标/外设设置**：评审与测试时重点看 cmake -B build -DPICO_BOARD=pico2 相应的 电池/充电管理 外设启用、引脚与时钟设置；RP2350：ADC_RESULT、RP2350：ADC_FCS 在菜单/设备树/初始化代码中校验。
5. **充电芯片使能与状态（命令与复验）｜构建与烧录命令**：cmake -B build -DPICO_BOARD=pico2；picotool info -a build/firmware.uf2。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **充电芯片使能与状态（命令与测试）｜调试与寄存器查看**：cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH；用调试器 halt 后读 RP2350：ADC_RESULT 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **充电芯片使能与状态（命令与测试）｜波形与日志测试**：电池分压到 0–3.3V（100k/100k + 100nF）接 ADC0/ADC1；用示波器/万用表/逻辑分析仪复核 RP2350：GPIO27/ADC1（NTC/电流采样 A1） 与 RP2350：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **充电芯片使能与状态（命令与复验）｜日志与错误定位**：RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发）；RP2040：Pico 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **充电芯片使能与状态（命令与复验）｜五类主题命令交叉查验**：同页还需复核 ADC/模拟采样：picotool info -a build/firmware.uf2；PWM/定时输出：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH；电源/低功耗：cmake -B build -DPICO_BOARD=pico2；电机/执行器：picotool info -a build/firmware.uf2；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **充电芯片使能与状态（命令与测试）｜批量复现与回归**：把 cmake -B build -DPICO_BOARD=pico2 与设定版本写入脚本/CI，保存 picotool info -a build/firmware.uf2 输出；每次升级 SDK/换板重跑并对比结果。
11. **充电芯片使能与状态（命令与复验）｜迁移与版本切换**：本篇为跨平台对照，涉及 RP2040 与 RP2350；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **充电芯片使能与状态（命令与复验）｜来源与核验**：核验日期 2026-12-16；基于 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（充电芯片使能与状态（命令与验证）） | `picotool info -a build/firmware.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-004 焦点: RP2350：GPIO27/ADC1（NTC/电流采样 A1）；版本 2026-12-16 核验 |
| 目标配置/编译（充电芯片使能与状态（命令与验证）） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-004 焦点: RP2350：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V）；版本 2026-12-16 核验 |
| 烧录/下载（充电芯片使能与状态（命令与验证）） | `cmake -B build -DPICO_BOARD=pico2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-004 焦点: RP2350：VBUS（USB 5V 输入，经二极管到 VSYS）；版本 2026-12-16 核验 |
| 调试/寄存器查看（充电芯片使能与状态（命令与验证）） | `picotool info -a build/firmware.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-004 焦点: RP2040：GPIO26/ADC0（电池分压采样 A0）；版本 2026-12-16 核验 |
| 波形/日志验证（充电芯片使能与状态（命令与验证）） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R04-004 焦点: RP2040：GPIO27/ADC1（NTC/电流采样 A1）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### RP2040 侧片段

```bash
# R04-004 · RP2040 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
# 主题: 充电芯片使能与状态（命令与验证） | 适用: RP2040 ↔ RP2350
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
echo 'verify R04-004 battery rp2040 done'
```

### RP2350 侧片段

```bash
# R04-004 · RP2350 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
# 主题: 充电芯片使能与状态（命令与验证） | 适用: RP2040 ↔ RP2350
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg
echo 'verify R04-004 battery rp2350 done'
```

## 使用与核验建议

处理 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「充电芯片使能与状态（命令与复验）」时，把 cmake -B build -DPICO_BOARD=pico2 作为入口、cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH 作为交叉复核项，按对照表与代码片段做最小复验。 本表为跨平台对照，涉及 RP2040 与 RP2350；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-rp2040-rp2350-cross-toolchain-battery）。

## 易错点与边界条件

- RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发）（本页 R04-004-rp2040-rp2350-cross-toolchain-battery 观察项）。
- RP2040：Pico 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS）（本篇 R04-004-rp2040-rp2350-cross-toolchain-battery 观察项）。
- RP2350：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗）（本篇 R04-004-rp2040-rp2350-cross-toolchain-battery 观察项）。
- 电气边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 cmake -B build -DPICO_BOARD=pico2 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-004-rp2040-rp2350-cross-toolchain-battery）
- 版本边界：R04-004-rp2040-rp2350-cross-toolchain-battery 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 RP2040 与 RP2350；本篇 R04-004-rp2040-rp2350-cross-toolchain-battery 迁移前先查验「充电芯片使能与状态（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 cmake -B build -DPICO_BOARD=pico2 与 cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（RP2040 ↔ RP2350）：围绕「充电芯片使能与状态（命令与复验）」在 cmake -B build -DPICO_BOARD=pico2 上搭建最小复验，记录 `picotool info -a build/firmware.uf2` 的输出，并比对 `RP2350：ADC_CS` 的读回值。
- 任务 B：以 cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH 作交叉查验，对照 `RP2350：ADC_RESULT` 与 `RP2040：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发）」边界场景，按本页定位步骤排查并用 `cmake -B build -DPICO_BOARD=pico` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本页 R04-004-rp2040-rp2350-cross-toolchain-battery｜核验人/日期：______。

```bash
# R04-004 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: 充电芯片使能与状态（命令与验证） | 域: 电池/充电管理 | 焦点: cmake -B build -DPICO_BOARD=pico2
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
cmake -B build -DPICO_BOARD=pico2
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2350：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V）；RP2040：GPIO26/ADC0（电池分压采样 A0） | cmake -B build -DPICO_BOARD=pico2 / cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH 复用与电平/量程核对 | R04-004-P475 |
| 寄存器与标志 | RP2040：ADC_FCS / RP2350：ADC_CS | 示例配置值 0x61；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R04-004-R160 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 67%；采样周期 14 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T385 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3379 mV；RP2040：Pico 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） | 断电检查接线与极性后重试并记录波形 | R04-004-E803 |
| 复核命令与证据 | `picotool info -a build/firmware.uf2` | RP2040 ↔ RP2350；保留日志/波形/寄存器读回 | R04-004-C200 |

- 本表复核顺序：RP2350：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） → RP2040：ADC_FCS → RP2040：Pico 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） → `picotool info -a build/firmware.uf2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-rp2040-rp2350-cross-battery-8699；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-rp2040-rp2350-cross-toolchain-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 cmake -B build -DPICO_BOARD=pico2。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | RP2350：GPIO26/ADC0（电池分压采样 A0） | RP2350：ADC_FCS | RP2040：adc_init() | RP2040：Pico 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） | R04-004-rp2040-rp2350-cross-toolchain-battery-S1-3407 |
| 快照 2（电池/充电管理） | RP2350：GPIO27/ADC1（NTC/电流采样 A1） | RP2350：POWMAN_*（电源管理，按 TRM） | RP2040：adc_gpio_init() | RP2350：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗） | R04-004-rp2040-rp2350-cross-toolchain-battery-S2-4647 |
| 快照 3（电池/充电管理） | RP2350：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） | RP2040：ADC_CS | RP2040：adc_select_input() | RP2350：充电模块发热/不充电（5V 不足、过放或保护板触发） | R04-004-rp2040-rp2350-cross-toolchain-battery-S3-3502 |
| 快照 4（电池/充电管理） | RP2350：VBUS（USB 5V 输入，经二极管到 VSYS） | RP2040：ADC_RESULT | RP2040：adc_read() | RP2350：Pico 2 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） | R04-004-rp2040-rp2350-cross-toolchain-battery-S4-2530 |
| 快照 5（电池/充电管理） | RP2040：GPIO26/ADC0（电池分压采样 A0） | RP2040：ADC_FCS | RP2350：adc_init() | RP2040：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗） | R04-004-rp2040-rp2350-cross-toolchain-battery-S5-8055 |
| 快照 6（电池/充电管理） | RP2040：GPIO27/ADC1（NTC/电流采样 A1） | RP2040：CLOCKS_SLEEP_EN0 | RP2350：adc_gpio_init() | RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发） | R04-004-rp2040-rp2350-cross-toolchain-battery-S6-2708 |
| 快照 7（电池/充电管理） | RP2040：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） | RP2350：ADC_CS | RP2350：adc_select_input() | RP2040：Pico 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） | R04-004-rp2040-rp2350-cross-toolchain-battery-S7-8681 |
| 快照 8（电池/充电管理） | RP2040：VBUS（USB 5V 输入，经二极管到 VSYS） | RP2350：ADC_RESULT | RP2350：adc_read() | RP2350：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗） | R04-004-rp2040-rp2350-cross-toolchain-battery-S8-7459 |
| 快照 9（电池/充电管理） | RP2350：GPIO26/ADC0（电池分压采样 A0） | RP2350：ADC_FCS | RP2040：adc_init() | RP2350：充电模块发热/不充电（5V 不足、过放或保护板触发） | R04-004-rp2040-rp2350-cross-toolchain-battery-S9-7869 |
| 快照 10（电池/充电管理） | RP2350：GPIO27/ADC1（NTC/电流采样 A1） | RP2350：POWMAN_*（电源管理，按 TRM） | RP2040：adc_gpio_init() | RP2350：Pico 2 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） | R04-004-rp2040-rp2350-cross-toolchain-battery-S10-2242 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4112mV 929mA NTC 29C 0x29 0x30` | 电池电压/电流/NTC 记录模板 | R04-004-V082 |
| V2 | `BAT 3729mV 989mA NTC 51C 0xCE 0x91` | 电池电压/电流/NTC 记录模板 | R04-004-V819 |
| V3 | `BAT 4089mV 431mA NTC 58C 0x5F 0xFE` | 电池电压/电流/NTC 记录模板 | R04-004-V441 |
| V4 | `BAT 3831mV 438mA NTC 52C 0xB0 0xAF` | 电池电压/电流/NTC 记录模板 | R04-004-V325 |
| V5 | `BAT 3938mV 272mA NTC 30C 0x59 0xDD` | 电池电压/电流/NTC 记录模板 | R04-004-V343 |
| V6 | `BAT 3572mV 1970mA NTC 39C 0x42 0xEB` | 电池电压/电流/NTC 记录模板 | R04-004-V579 |
| V7 | `BAT 3970mV 579mA NTC 59C 0xCC 0x9E` | 电池电压/电流/NTC 记录模板 | R04-004-V552 |
| V8 | `BAT 3979mV 1119mA NTC 43C 0xB0 0xA9` | 电池电压/电流/NTC 记录模板 | R04-004-V333 |
| V9 | `BAT 3919mV 1263mA NTC 36C 0x36 0xB8` | 电池电压/电流/NTC 记录模板 | R04-004-V345 |
| V10 | `BAT 3463mV 756mA NTC 47C 0x8F 0xBF` | 电池电压/电流/NTC 记录模板 | R04-004-V764 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明（R04-004-rp2040-rp2350-cross-toolchain-battery）：适用 RP2040 ↔ RP2350，主题「充电芯片使能与状态（命令与复验）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-rp2040-rp2350-cross-toolchain-005.md)
- [上一轮同类速查表 R03](./r03-rp2040-rp2350-cross-toolchain-004.md)
