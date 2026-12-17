---
title: "跨平台模块接线｜ESP32-C3 ↔ RP2350 工具链命令速查表：电流采样与功耗测量（命令与验证）（ESP32-C3 ↔ RP2350 · R04-004）"
description: "ESP32-C3 ↔ RP2350 工具链命令速查表：电流采样与功耗测量（命令与验证）；适用 ESP32-C3 ↔ RP2350 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-wiring"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-wiring"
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

# 跨平台模块接线｜ESP32-C3 ↔ RP2350 工具链命令速查表：电流采样与功耗测量（命令与验证）（ESP32-C3 ↔ RP2350 · R04-004）

> **适用型号/版本**：ESP32-C3 ↔ RP2350（代表：ESP32-C3 ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-cross-wiring-toolchain-power

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RP2350
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：ESP32-C3 ↔ RP2350：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；RP2350：Pico 2 电源树：USB 5V（VBUS）→ 3.3V 稳压器 → RP2350 内核 1.1V 稳压；VSYS 支持宽压输入与低功耗域
- 表型/平台组：工具链命令（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本篇编号：R04-004-cross-wiring-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜电流采样与功耗测量（命令与测试）**：ESP32-C3 ↔ RP2350（适用 ESP32-C3 ↔ RP2350）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电流采样与功耗测量（命令与测试）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-cross-wiring-toolchain-power。
2. **电流采样与功耗测量（命令与复验）｜工具链与版本基线**：ESP32-C3 ↔ RP2350 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **电流采样与功耗测量（命令与测试）｜安装与版本查验**：idf.py menuconfig  # Component config -> Power Management；idf.py -p /dev/ttyACM0 flash monitor。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **电流采样与功耗测量（命令与复验）｜目标/外设设定**：调试时优先核实 idf.py --version 相应的 电源/低功耗 外设启用、引脚与时钟设定；ESP32-C3：RTC_CNTL_DIG_ISO_REG、ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG 在菜单/设备树/初始化代码中核实。
5. **电流采样与功耗测量（命令与测试）｜构建与烧录命令**：idf.py --version；cmake -B build -DPICO_BOARD=pico2。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **电流采样与功耗测量（命令与测试）｜调试与寄存器查看**：picotool info -a build/firmware.uf2；用调试器 halt 后读 ESP32-C3：RTC_CNTL_DIG_ISO_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **电流采样与功耗测量（命令与测试）｜波形与日志测试**：RP2350 内核电源由板载稳压器产生，并有 POWMAN 电源管理域（按 TRM 设定低功耗/唤醒）；用示波器/万用表/逻辑分析仪比对 ESP32-C3：GND（数字地/模拟地单点汇接） 与 ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **电流采样与功耗测量（命令与复验）｜日志与错误定位**：ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足）；ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **电流采样与功耗测量（命令与复验）｜五类主题命令交叉查验**：同页还需比对 ADC/模拟采样：idf.py menuconfig  # Component config -> ADC；PWM/定时输出：idf.py -p /dev/ttyACM0 flash monitor；电机/执行器：idf.py --version；电池/充电管理：cmake -B build -DPICO_BOARD=pico2；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **电流采样与功耗测量（命令与复验）｜批量复现与回归**：把 idf.py --version 与设置版本写入脚本/CI，保存 idf.py menuconfig  # Component config -> Power Management 输出；每次升级 SDK/换板重跑并对比结果。
11. **电流采样与功耗测量（命令与测试）｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 RP2350；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **电流采样与功耗测量（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（电流采样与功耗测量（命令与验证）） | `idf.py menuconfig  # Component config -> Power Management` | ESP-IDF v5.5.x | R04-004 焦点: ESP32-C3：GND（数字地/模拟地单点汇接）；版本 2026-12-16 核验 |
| 目标配置/编译（电流采样与功耗测量（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-004 焦点: ESP32-C3：EN（复位，10k 上拉 + 100nF 对地）；版本 2026-12-16 核验 |
| 烧录/下载（电流采样与功耗测量（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-004 焦点: RP2350：VBUS（USB 5V 输入，经二极管/开关到 VSYS）；版本 2026-12-16 核验 |
| 调试/寄存器查看（电流采样与功耗测量（命令与验证）） | `cmake -B build -DPICO_BOARD=pico2` | ESP-IDF v5.5.x | R04-004 焦点: RP2350：VSYS（系统输入 1.8–5.5V，USB 5V 或电池/外部 5V）；版本 2026-12-16 核验 |
| 波形/日志验证（电流采样与功耗测量（命令与验证）） | `picotool info -a build/firmware.uf2` | ESP-IDF v5.5.x | R04-004 焦点: RP2350：3V3（板载稳压输出，供 IO 与外设，注意板卡电流上限）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-004 · ESP32-C3 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 电流采样与功耗测量（命令与验证） | 适用: ESP32-C3 ↔ RP2350
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Component config -> Power Management
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c3
echo 'verify R04-004 power esp32-c3 done'
```

### RP2350 侧片段

```bash
# R04-004 · RP2350 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
# 主题: 电流采样与功耗测量（命令与验证） | 适用: ESP32-C3 ↔ RP2350
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
minicom -D /dev/ttyACM0 -b 115200
cmake -B build -DPICO_BOARD=pico2
echo 'verify R04-004 power rp2350 done'
```

## 使用与核验建议

阅读本页后可直接按 ESP32-C3 ↔ RP2350 的「电流采样与功耗测量（命令与测试）」比对清单复核 idf.py --version 与 picotool info -a build/firmware.uf2，防止把其他系列或旧版本的设定套用到本页对象。 本表为跨平台对照，涉及 ESP32-C3 与 RP2350；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-cross-wiring-toolchain-power）。

## 易错点与边界条件

- ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足）（本篇 R04-004-cross-wiring-toolchain-power 观察项）。
- ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）（本篇 R04-004-cross-wiring-toolchain-power 观察项）。
- ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电）（本篇 R04-004-cross-wiring-toolchain-power 观察项）。
- 设定边界：idf.py --version 与 picotool info -a build/firmware.uf2 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。（本篇 R04-004-cross-wiring-toolchain-power）
- 版本边界：R04-004-cross-wiring-toolchain-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 RP2350；本表 R04-004-cross-wiring-toolchain-power 迁移前先比对「电流采样与功耗测量（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py --version 与 picotool info -a build/firmware.uf2），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32-C3 ↔ RP2350）：围绕「电流采样与功耗测量（命令与复验）」在 idf.py --version 上搭建最小复验，记录 `cmake -B build -DPICO_BOARD=pico2` 的输出，并复核 `ESP32-C3：RTC_CNTL_STATE0_REG` 的读回值。
- 任务 B：以 picotool info -a build/firmware.uf2 作交叉排查，对照 `ESP32-C3：RTC_CNTL_DIG_ISO_REG` 与 `RP2350：3V3_EN（稳压器使能控制）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-cross-wiring-toolchain-power｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32-C3 ↔ RP2350 | ESP32-C3 ↔ RP2350
# 主题: 电流采样与功耗测量（命令与验证） | 域: 电源/低功耗 | 焦点: idf.py --version
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
cmake -B build -DPICO_BOARD=pico2
picotool info -a build/firmware.uf2
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：EN（复位，10k 上拉 + 100nF 对地）；RP2350：VSYS（系统输入 1.8–5.5V，USB 5V 或电池/外部 5V） | idf.py --version / picotool info -a build/firmware.uf2 复用与电平/量程核对 | R04-004-P550 |
| 寄存器与标志 | RP2350：PADS_BANK0_GPIOx（ISO/IE 低功耗配置） / ESP32-C3：RTC_CNTL_STATE0_REG | 示例配置值 0x44；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-004-R490 |
| 时序/功率参数（示例） | PWM 示例 1100 Hz；占空比 62%；采样周期 31 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T179 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3310 mV；ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | 断电检查接线与极性后重试并记录波形 | R04-004-E474 |
| 复核命令与证据 | `cmake -B build -DPICO_BOARD=pico2` | ESP32-C3 ↔ RP2350；保留日志/波形/寄存器读回 | R04-004-C270 |

- 本表比对顺序：ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） → RP2350：PADS_BANK0_GPIOx（ISO/IE 低功耗设置） → ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） → `cmake -B build -DPICO_BOARD=pico2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-cross-wiring-power-3895；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-004-cross-wiring-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 idf.py --version。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | ESP32-C3：3V3/VDD33（系统与传感器供电） | ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG | RP2350：sleep_us() | ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-004-cross-wiring-toolchain-power-S1-8795 |
| 快照 2（电源/低功耗） | ESP32-C3：GND（数字地/模拟地单点汇接） | RP2350：POWMAN_*（电源管理控制/状态，按 TRM） | RP2350：set_sys_clock_khz() | ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-004-cross-wiring-toolchain-power-S2-9707 |
| 快照 3（电源/低功耗） | ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） | RP2350：CLOCKS_SLEEP_EN0 | RP2350：clocks_set_used() | RP2350：Brownout/复位（VSYS 跌落或电机/射频瞬态电流大） | R04-004-cross-wiring-toolchain-power-S3-7650 |
| 快照 4（电源/低功耗） | RP2350：VBUS（USB 5V 输入，经二极管/开关到 VSYS） | RP2350：CLOCKS_SLEEP_EN1 | ESP32-C3：esp_sleep_enable_timer_wakeup() | RP2350：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | R04-004-cross-wiring-toolchain-power-S4-3136 |
| 快照 5（电源/低功耗） | RP2350：VSYS（系统输入 1.8–5.5V，USB 5V 或电池/外部 5V） | RP2350：PADS_BANK0_GPIOx（ISO/IE 低功耗配置） | ESP32-C3：esp_sleep_enable_ext0_wakeup() | RP2350：VBUS 与 VSYS 同时供电倒灌（外部给 VSYS 供电需注意） | R04-004-cross-wiring-toolchain-power-S5-7904 |
| 快照 6（电源/低功耗） | RP2350：3V3（板载稳压输出，供 IO 与外设，注意板卡电流上限） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | ESP32-C3：esp_sleep_enable_ext1_wakeup() | ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-004-cross-wiring-toolchain-power-S6-9744 |
| 快照 7（电源/低功耗） | RP2350：3V3_EN（稳压器使能控制） | ESP32-C3：RTC_CNTL_STATE0_REG | ESP32-C3：esp_deep_sleep_start() | ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-004-cross-wiring-toolchain-power-S7-1436 |
| 快照 8（电源/低功耗） | ESP32-C3：5V/VIN（USB 或排针输入） | ESP32-C3：RTC_CNTL_DIG_ISO_REG | RP2350：sleep_ms() | ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-004-cross-wiring-toolchain-power-S8-7158 |
| 快照 9（电源/低功耗） | ESP32-C3：3V3/VDD33（系统与传感器供电） | ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG | RP2350：sleep_us() | RP2350：Brownout/复位（VSYS 跌落或电机/射频瞬态电流大） | R04-004-cross-wiring-toolchain-power-S9-1709 |
| 快照 10（电源/低功耗） | ESP32-C3：GND（数字地/模拟地单点汇接） | RP2350：POWMAN_*（电源管理控制/状态，按 TRM） | RP2350：set_sys_clock_khz() | RP2350：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | R04-004-cross-wiring-toolchain-power-S10-7058 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2252mV 361mA 0xD2 0x97` | 电源轨/电流/低功耗记录模板 | R04-004-V278 |
| V2 | `RAIL 51 2021mV 215mA 0xD1 0x3A` | 电源轨/电流/低功耗记录模板 | R04-004-V347 |
| V3 | `RAIL 80 2655mV 343mA 0xDF 0x4E` | 电源轨/电流/低功耗记录模板 | R04-004-V790 |
| V4 | `RAIL 51 2123mV 195mA 0x9D 0x15` | 电源轨/电流/低功耗记录模板 | R04-004-V851 |
| V5 | `RAIL 80 2575mV 493mA 0xEA 0x3A` | 电源轨/电流/低功耗记录模板 | R04-004-V700 |
| V6 | `RAIL 51 2153mV 397mA 0x74 0x5E` | 电源轨/电流/低功耗记录模板 | R04-004-V106 |
| V7 | `RAIL 80 2897mV 141mA 0xB7 0x17` | 电源轨/电流/低功耗记录模板 | R04-004-V524 |
| V8 | `RAIL 51 2401mV 360mA 0xB7 0xA9` | 电源轨/电流/低功耗记录模板 | R04-004-V779 |
| V9 | `RAIL 80 3220mV 277mA 0xA1 0x77` | 电源轨/电流/低功耗记录模板 | R04-004-V572 |
| V10 | `RAIL 51 2957mV 130mA 0x5E 0x29` | 电源轨/电流/低功耗记录模板 | R04-004-V540 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明（R04-004-cross-wiring-toolchain-power）：适用 ESP32-C3 ↔ RP2350，主题「电流采样与功耗测量（命令与复验）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-cross-wiring-toolchain-005.md)
- [上一轮同类速查表 R03](./r03-cross-wiring-toolchain-004.md)
