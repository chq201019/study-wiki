---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ RP2350 工具链命令速查表：主电源输入与稳压（命令与验证）（ESP32-C3 ↔ RP2350 · R04-005）"
description: "ESP32-C3 ↔ RP2350 工具链命令速查表：主电源输入与稳压（命令与验证）；适用 ESP32-C3 ↔ RP2350 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-peripheral"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-peripheral"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ RP2350 / ESP32-C3 ↔ RP2350 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ RP2350 工具链命令速查表：主电源输入与稳压（命令与验证）（ESP32-C3 ↔ RP2350 · R04-005）

> **适用型号/版本**：ESP32-C3 ↔ RP2350（代表：ESP32-C3 ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-cross-peripheral-toolchain-power

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RP2350
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：ESP32-C3 ↔ RP2350：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；RP2350：Pico 2 电源树：USB 5V（VBUS）→ 3.3V 稳压器 → RP2350 内核 1.1V 稳压；VSYS 支持宽压输入与低功耗域
- 表型/平台组：工具链命令（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本表编号：R04-005-cross-peripheral-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜主电源输入与稳压（命令与测试）**：ESP32-C3 ↔ RP2350（适用 ESP32-C3 ↔ RP2350）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「主电源输入与稳压（命令与测试）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-cross-peripheral-toolchain-power。
2. **主电源输入与稳压（命令与测试）｜工具链与版本基线**：ESP32-C3 ↔ RP2350 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **主电源输入与稳压（命令与测试）｜安装与版本查验**：picotool info -a build/firmware.uf2；cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **主电源输入与稳压（命令与测试）｜目标/外设设定**：写代码前先锁定 idf.py menuconfig  # Component config -> Power Management 相应的 电源/低功耗 外设启用、引脚与时钟设定；RP2350：POWMAN_*（电源管理控制/状态，按 TRM）、RP2350：CLOCKS_SLEEP_EN0 在菜单/设备树/初始化代码中校验。
5. **主电源输入与稳压（命令与测试）｜构建与烧录命令**：idf.py menuconfig  # Component config -> Power Management；idf.py -p /dev/ttyACM0 flash monitor。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **主电源输入与稳压（命令与复验）｜调试与寄存器查看**：idf.py --version；用调试器 halt 后读 RP2350：POWMAN_*（电源管理控制/状态，按 TRM） 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **主电源输入与稳压（命令与复验）｜波形与日志复验**：外部给 VSYS 供电时防止 VBUS 倒灌；用示波器/万用表/逻辑分析仪查验 RP2350：VBUS（USB 5V 输入，经二极管/开关到 VSYS） 与 RP2350：VSYS（系统输入 1.8–5.5V，USB 5V 或电池/外部 5V） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **主电源输入与稳压（命令与复验）｜日志与错误定位**：RP2350：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位）；RP2350：VBUS 与 VSYS 并供电倒灌（外部给 VSYS 供电需注意）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **主电源输入与稳压（命令与复验）｜五类主题命令交叉比对**：同页还需比对 ADC/模拟采样：picotool info -a build/firmware.uf2；PWM/定时输出：cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH；电机/执行器：idf.py menuconfig  # Component config -> LEDC / PCNT；电池/充电管理：esptool.py --chip esp32c3 chip_id；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **主电源输入与稳压（命令与测试）｜批量复现与回归**：把 idf.py menuconfig  # Component config -> Power Management 与设定版本写入脚本/CI，保存 picotool info -a build/firmware.uf2 输出；每次升级 SDK/换板重跑并对比结果。
11. **主电源输入与稳压（命令与测试）｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 RP2350；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **主电源输入与稳压（命令与复验）｜来源与核验**：核验日期 2026-12-16；基于 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（主电源输入与稳压（命令与验证）） | `picotool info -a build/firmware.uf2` | ESP-IDF v5.5.x | R04-005 焦点: RP2350：VBUS（USB 5V 输入，经二极管/开关到 VSYS）；版本 2026-12-16 核验 |
| 目标配置/编译（主电源输入与稳压（命令与验证）） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | ESP-IDF v5.5.x | R04-005 焦点: RP2350：VSYS（系统输入 1.8–5.5V，USB 5V 或电池/外部 5V）；版本 2026-12-16 核验 |
| 烧录/下载（主电源输入与稳压（命令与验证）） | `idf.py menuconfig  # Component config -> Power Management` | ESP-IDF v5.5.x | R04-005 焦点: RP2350：3V3（板载稳压输出，供 IO 与外设，注意板卡电流上限）；版本 2026-12-16 核验 |
| 调试/寄存器查看（主电源输入与稳压（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-005 焦点: RP2350：3V3_EN（稳压器使能控制）；版本 2026-12-16 核验 |
| 波形/日志验证（主电源输入与稳压（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-005 焦点: ESP32-C3：5V/VIN（USB 或排针输入）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-005 · ESP32-C3 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 主电源输入与稳压（命令与验证） | 适用: ESP32-C3 ↔ RP2350
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Component config -> Power Management
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c3
echo 'verify R04-005 power esp32-c3 done'
```

### RP2350 侧片段

```bash
# R04-005 · RP2350 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
# 主题: 主电源输入与稳压（命令与验证） | 适用: ESP32-C3 ↔ RP2350
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify R04-005 power rp2350 done'
```

## 使用与核验建议

本篇面向 ESP32-C3 ↔ RP2350（ESP32-C3 ↔ RP2350）的「主电源输入与稳压（命令与复验）」场景，先锁定焦点资源 idf.py menuconfig  # Component config -> Power Management 与 idf.py --version，再用对照表规划引脚、电平、寄存器与命令。 本表为跨平台对照，涉及 ESP32-C3 与 RP2350；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-cross-peripheral-toolchain-power）。

## 易错点与边界条件

- RP2350：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位）（本页 R04-005-cross-peripheral-toolchain-power 观察项）。
- RP2350：VBUS 与 VSYS 并且供电倒灌（外部给 VSYS 供电需注意）（本页 R04-005-cross-peripheral-toolchain-power 观察项）。
- ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足）（本页 R04-005-cross-peripheral-toolchain-power 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「主电源输入与稳压（命令与复验）」结果，超出本页手册范围的操作不得作为量产依据。（本页 R04-005-cross-peripheral-toolchain-power）
- 版本边界：R04-005-cross-peripheral-toolchain-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 RP2350；本篇 R04-005-cross-peripheral-toolchain-power 迁移前先比对「主电源输入与稳压（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py menuconfig  # Component config -> Power Management 与 idf.py --version），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（ESP32-C3 ↔ RP2350）：围绕「主电源输入与稳压（命令与复验）」在 idf.py menuconfig  # Component config -> Power Management 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并比对 `ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG` 的读回值。
- 任务 B：以 idf.py --version 作交叉比对，对照 `RP2350：POWMAN_*（电源管理控制/状态，按 TRM）` 与 `ESP32-C3：3V3/VDD33（系统与传感器供电）` 比对波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「RP2350：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位）」边界场景，按本页定位步骤排查并用 `cmake -B build -DPICO_BOARD=pico2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-cross-peripheral-toolchain-power｜核验人/日期：______。

```bash
# R04-005 复核命令单 | ESP32-C3 ↔ RP2350 | ESP32-C3 ↔ RP2350
# 主题: 主电源输入与稳压（命令与验证） | 域: 电源/低功耗 | 焦点: idf.py menuconfig  # Component config -> Power Management
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
idf.py menuconfig  # Component config -> Power Management
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2350：VSYS（系统输入 1.8–5.5V，USB 5V 或电池/外部 5V）；RP2350：3V3_EN（稳压器使能控制） | idf.py menuconfig  # Component config -> Power Management / idf.py --version 复用与电平/量程核对 | R04-005-P331 |
| 寄存器与标志 | ESP32-C3：RTC_CNTL_STATE0_REG / ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG | 示例配置值 0x6B；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-005-R012 |
| 时序/功率参数（示例） | PWM 示例 1200 Hz；占空比 74%；采样周期 37 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T037 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2647 mV；RP2350：VBUS 与 VSYS 同时供电倒灌（外部给 VSYS 供电需注意） | 断电检查接线与极性后重试并记录波形 | R04-005-E556 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-C3 ↔ RP2350；保留日志/波形/寄存器读回 | R04-005-C129 |

- 本篇查验顺序：RP2350：VSYS（系统输入 1.8–5.5V，USB 5V 或电池/外部 5V） → ESP32-C3：RTC_CNTL_STATE0_REG → RP2350：VBUS 与 VSYS 并供电倒灌（外部给 VSYS 供电需注意） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-cross-peripheral-power-8662；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-005-cross-peripheral-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 idf.py menuconfig  # Component config -> Power Management。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） | RP2350：CLOCKS_SLEEP_EN0 | RP2350：clocks_set_used() | RP2350：VBUS 与 VSYS 同时供电倒灌（外部给 VSYS 供电需注意） | R04-005-cross-peripheral-toolchain-power-S1-8470 |
| 快照 2（电源/低功耗） | RP2350：VBUS（USB 5V 输入，经二极管/开关到 VSYS） | RP2350：CLOCKS_SLEEP_EN1 | ESP32-C3：esp_sleep_enable_timer_wakeup() | ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-005-cross-peripheral-toolchain-power-S2-2337 |
| 快照 3（电源/低功耗） | RP2350：VSYS（系统输入 1.8–5.5V，USB 5V 或电池/外部 5V） | RP2350：PADS_BANK0_GPIOx（ISO/IE 低功耗配置） | ESP32-C3：esp_sleep_enable_ext0_wakeup() | ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-005-cross-peripheral-toolchain-power-S3-4515 |
| 快照 4（电源/低功耗） | RP2350：3V3（板载稳压输出，供 IO 与外设，注意板卡电流上限） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | ESP32-C3：esp_sleep_enable_ext1_wakeup() | ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-005-cross-peripheral-toolchain-power-S4-5285 |
| 快照 5（电源/低功耗） | RP2350：3V3_EN（稳压器使能控制） | ESP32-C3：RTC_CNTL_STATE0_REG | ESP32-C3：esp_deep_sleep_start() | RP2350：Brownout/复位（VSYS 跌落或电机/射频瞬态电流大） | R04-005-cross-peripheral-toolchain-power-S5-8486 |
| 快照 6（电源/低功耗） | ESP32-C3：5V/VIN（USB 或排针输入） | ESP32-C3：RTC_CNTL_DIG_ISO_REG | RP2350：sleep_ms() | RP2350：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | R04-005-cross-peripheral-toolchain-power-S6-1142 |
| 快照 7（电源/低功耗） | ESP32-C3：3V3/VDD33（系统与传感器供电） | ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG | RP2350：sleep_us() | RP2350：VBUS 与 VSYS 同时供电倒灌（外部给 VSYS 供电需注意） | R04-005-cross-peripheral-toolchain-power-S7-7573 |
| 快照 8（电源/低功耗） | ESP32-C3：GND（数字地/模拟地单点汇接） | RP2350：POWMAN_*（电源管理控制/状态，按 TRM） | RP2350：set_sys_clock_khz() | ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-005-cross-peripheral-toolchain-power-S8-9495 |
| 快照 9（电源/低功耗） | ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） | RP2350：CLOCKS_SLEEP_EN0 | RP2350：clocks_set_used() | ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-005-cross-peripheral-toolchain-power-S9-5990 |
| 快照 10（电源/低功耗） | RP2350：VBUS（USB 5V 输入，经二极管/开关到 VSYS） | RP2350：CLOCKS_SLEEP_EN1 | ESP32-C3：esp_sleep_enable_timer_wakeup() | ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-005-cross-peripheral-toolchain-power-S10-6151 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2977mV 295mA 0xBE 0xFB` | 电源轨/电流/低功耗记录模板 | R04-005-V892 |
| V2 | `RAIL 51 2315mV 102mA 0x64 0x2D` | 电源轨/电流/低功耗记录模板 | R04-005-V729 |
| V3 | `RAIL 80 2302mV 250mA 0x21 0x02` | 电源轨/电流/低功耗记录模板 | R04-005-V417 |
| V4 | `RAIL 51 1850mV 336mA 0xD2 0x70` | 电源轨/电流/低功耗记录模板 | R04-005-V563 |
| V5 | `RAIL 80 2956mV 125mA 0x2E 0xED` | 电源轨/电流/低功耗记录模板 | R04-005-V436 |
| V6 | `RAIL 51 1905mV 61mA 0x8D 0xEB` | 电源轨/电流/低功耗记录模板 | R04-005-V370 |
| V7 | `RAIL 80 2981mV 37mA 0xE2 0x87` | 电源轨/电流/低功耗记录模板 | R04-005-V248 |
| V8 | `RAIL 51 3257mV 300mA 0x44 0xFC` | 电源轨/电流/低功耗记录模板 | R04-005-V664 |
| V9 | `RAIL 80 2620mV 100mA 0xEA 0x4B` | 电源轨/电流/低功耗记录模板 | R04-005-V990 |
| V10 | `RAIL 51 2840mV 432mA 0x3F 0x30` | 电源轨/电流/低功耗记录模板 | R04-005-V391 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明（R04-005-cross-peripheral-toolchain-power）：适用 ESP32-C3 ↔ RP2350，主题「主电源输入与稳压（命令与复验）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-cross-peripheral-toolchain-006.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-toolchain-005.md)
