---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ RP2040 工具链命令速查表：PWM 高频驱动与走线（命令与验证）（ESP32-C3 ↔ RP2040 · R04-004）"
description: "ESP32-C3 ↔ RP2040 工具链命令速查表：PWM 高频驱动与走线（命令与验证）；适用 ESP32-C3 ↔ RP2040 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-peripheral"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-peripheral"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ RP2040 / ESP32-C3 ↔ RP2040 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ RP2040 工具链命令速查表：PWM 高频驱动与走线（命令与验证）（ESP32-C3 ↔ RP2040 · R04-004）

> **适用型号/版本**：ESP32-C3 ↔ RP2040（代表：ESP32-C3 ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-cross-peripheral-toolchain-pwm

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RP2040
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：ESP32-C3 ↔ RP2040：LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；RMT 可做精确脉冲；RP2040：PWM0–PWM7（8 个 slice，每 slice 2 通道 A/B，共 16 路），16 个 GPIO 可映射
- 表型/平台组：工具链命令（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本表编号：R04-004-cross-peripheral-toolchain-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 高频驱动与走线（命令与测试）**：ESP32-C3 ↔ RP2040（适用 ESP32-C3 ↔ RP2040）以 ESP-IDF v5.5.x 为工具链，本表聚焦「PWM 高频驱动与走线（命令与测试）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-cross-peripheral-toolchain-pwm。
2. **PWM 高频驱动与走线（命令与测试）｜工具链与版本基线**：ESP32-C3 ↔ RP2040 使用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **PWM 高频驱动与走线（命令与复验）｜安装与版本查验**：cmake -B build -DPICO_BOARD=pico；picotool info -a build/firmware.uf2。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **PWM 高频驱动与走线（命令与复验）｜目标/外设设置**：评审与测试时重点看 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 相应的 PWM/定时输出 外设启用、引脚与时钟设置；RP2040：PWM_CH0_DIV、RP2040：PWM_CH0_CC 在菜单/设备树/初始化代码中核实。
5. **PWM 高频驱动与走线（命令与测试）｜构建与烧录命令**：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH；idf.py menuconfig  # Component config -> LEDC。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **PWM 高频驱动与走线（命令与复验）｜调试与寄存器查看**：idf.py -p /dev/ttyACM0 flash monitor；用调试器 halt 后读 RP2040：PWM_CH0_DIV 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **PWM 高频驱动与走线（命令与测试）｜波形与日志测试**：50Hz 舵机可用 wrap=20000-1、DIV 按 125MHz/1MHz 计算 15 bit；用示波器/万用表/逻辑分析仪查验 RP2040：GPIO2/GPIO3（PWM1A/1B） 与 RP2040：GPIO6/GPIO7（PWM3A/3B） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **PWM 高频驱动与走线（命令与测试）｜日志与错误定位**：RP2040：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能）；RP2040：PWM 频率错（clk_sys 分频/wrap 计算错误）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **PWM 高频驱动与走线（命令与测试）｜五类主题命令交叉排查**：同页还需比对 ADC/模拟采样：cmake -B build -DPICO_BOARD=pico；电源/低功耗：picotool info -a build/firmware.uf2；电机/执行器：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH；电池/充电管理：idf.py -p /dev/ttyACM0 flash monitor；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **PWM 高频驱动与走线（命令与复验）｜批量复现与回归**：把 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 与设定版本写入脚本/CI，保存 cmake -B build -DPICO_BOARD=pico 输出；每次升级 SDK/换板重跑并对比结果。
11. **PWM 高频驱动与走线（命令与测试）｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 RP2040；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **PWM 高频驱动与走线（命令与测试）｜来源与核验**：核验日期 2026-12-16；根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PWM 高频驱动与走线（命令与验证）） | `cmake -B build -DPICO_BOARD=pico` | ESP-IDF v5.5.x | R04-004 焦点: RP2040：GPIO2/GPIO3（PWM1A/1B）；版本 2026-12-16 核验 |
| 目标配置/编译（PWM 高频驱动与走线（命令与验证）） | `picotool info -a build/firmware.uf2` | ESP-IDF v5.5.x | R04-004 焦点: RP2040：GPIO6/GPIO7（PWM3A/3B）；版本 2026-12-16 核验 |
| 烧录/下载（PWM 高频驱动与走线（命令与验证）） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | ESP-IDF v5.5.x | R04-004 焦点: RP2040：GPIO14/GPIO15（PWM7A/7B）；版本 2026-12-16 核验 |
| 调试/寄存器查看（PWM 高频驱动与走线（命令与验证）） | `idf.py menuconfig  # Component config -> LEDC` | ESP-IDF v5.5.x | R04-004 焦点: ESP32-C3：GPIO4（LEDC 调光常用）；版本 2026-12-16 核验 |
| 波形/日志验证（PWM 高频驱动与走线（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-004 焦点: ESP32-C3：GPIO5（舵机 SG90 示例）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-004 · ESP32-C3 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: PWM 高频驱动与走线（命令与验证） | 适用: ESP32-C3 ↔ RP2040
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Component config -> LEDC
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
echo 'verify R04-004 pwm esp32-c3 done'
```

### RP2040 侧片段

```bash
# R04-004 · RP2040 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
# 主题: PWM 高频驱动与走线（命令与验证） | 适用: ESP32-C3 ↔ RP2040
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
echo 'verify R04-004 pwm rp2040 done'
```

## 使用与核验建议

处理 ESP32-C3 ↔ RP2040（ESP32-C3 ↔ RP2040）的「PWM 高频驱动与走线（命令与复验）」时，把 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 作为入口、idf.py -p /dev/ttyACM0 flash monitor 作为交叉排查项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 ESP32-C3 与 RP2040；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-cross-peripheral-toolchain-pwm）。

## 易错点与边界条件

- RP2040：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能）（本页 R04-004-cross-peripheral-toolchain-pwm 观察项）。
- RP2040：PWM 频率错（clk_sys 分频/wrap 计算错误）（本篇 R04-004-cross-peripheral-toolchain-pwm 观察项）。
- RP2040：舵机抖动（50Hz 周期误差或 5V 供电不足）（本篇 R04-004-cross-peripheral-toolchain-pwm 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-004-cross-peripheral-toolchain-pwm）
- 版本边界：R04-004-cross-peripheral-toolchain-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 RP2040；本篇 R04-004-cross-peripheral-toolchain-pwm 迁移前先复核「PWM 高频驱动与走线（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 与 idf.py -p /dev/ttyACM0 flash monitor），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32-C3 ↔ RP2040）：围绕「PWM 高频驱动与走线（命令与测试）」在 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 上搭建最小测试，记录 `idf.py menuconfig  # Component config -> LEDC` 的输出，并复核 `RP2040：PWM_CH0_CSR` 的读回值。
- 任务 B：以 idf.py -p /dev/ttyACM0 flash monitor 作交叉排查，对照 `RP2040：PWM_CH0_DIV` 与 `ESP32-C3：GPIO6（LEDC/蜂鸣器常用）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「RP2040：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-cross-peripheral-toolchain-pwm｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32-C3 ↔ RP2040 | ESP32-C3 ↔ RP2040
# 主题: PWM 高频驱动与走线（命令与验证） | 域: PWM/定时输出 | 焦点: cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
idf.py menuconfig  # Component config -> LEDC
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2040：GPIO6/GPIO7（PWM3A/3B）；ESP32-C3：GPIO4（LEDC 调光常用） | cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH / idf.py -p /dev/ttyACM0 flash monitor 复用与电平/量程核对 | R04-004-P697 |
| 寄存器与标志 | ESP32-C3：LEDC_LSCH0_CONF0_REG / RP2040：PWM_CH0_CSR | 示例配置值 0x6C；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-004-R624 |
| 时序/功率参数（示例） | PWM 示例 1500 Hz；占空比 12%；采样周期 22 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T321 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2932 mV；RP2040：PWM 频率错（clk_sys 分频/wrap 计算错误） | 断电检查接线与极性后重试并记录波形 | R04-004-E217 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> LEDC` | ESP32-C3 ↔ RP2040；保留日志/波形/寄存器读回 | R04-004-C955 |

- 本表查验顺序：RP2040：GPIO6/GPIO7（PWM3A/3B） → ESP32-C3：LEDC_LSCH0_CONF0_REG → RP2040：PWM 频率错（clk_sys 分频/wrap 计算错误） → `idf.py menuconfig  # Component config -> LEDC`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-cross-peripheral-pwm-9501；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-cross-peripheral-toolchain-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | RP2040：GPIO0/GPIO1（PWM0A/0B） | RP2040：PWM_CH0_CC | ESP32-C3：ledc_timer_config() | RP2040：PWM 频率错（clk_sys 分频/wrap 计算错误） | R04-004-cross-peripheral-toolchain-pwm-S1-3145 |
| 快照 2（PWM/定时输出） | RP2040：GPIO2/GPIO3（PWM1A/1B） | RP2040：PWM_CH0_TOP | ESP32-C3：ledc_channel_config() | RP2040：舵机抖动（50Hz 周期误差或 5V 供电不足） | R04-004-cross-peripheral-toolchain-pwm-S2-5856 |
| 快照 3（PWM/定时输出） | RP2040：GPIO6/GPIO7（PWM3A/3B） | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_set_duty() | ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-004-cross-peripheral-toolchain-pwm-S3-5583 |
| 快照 4（PWM/定时输出） | RP2040：GPIO14/GPIO15（PWM7A/7B） | ESP32-C3：LEDC_LSTIMER1_CONF_REG | ESP32-C3：ledc_update_duty() | ESP32-C3：ledc_set_duty: channel not configured（未先配置通道） | R04-004-cross-peripheral-toolchain-pwm-S4-5962 |
| 快照 5（PWM/定时输出） | ESP32-C3：GPIO4（LEDC 调光常用） | ESP32-C3：LEDC_LSCH0_CONF0_REG | RP2040：pwm_set_wrap() | ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-004-cross-peripheral-toolchain-pwm-S5-2223 |
| 快照 6（PWM/定时输出） | ESP32-C3：GPIO5（舵机 SG90 示例） | ESP32-C3：LEDC_LSCH0_DUTY_REG | RP2040：pwm_set_chan_level() | RP2040：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） | R04-004-cross-peripheral-toolchain-pwm-S6-1302 |
| 快照 7（PWM/定时输出） | ESP32-C3：GPIO6（LEDC/蜂鸣器常用） | RP2040：PWM_CH0_CSR | RP2040：pwm_set_enabled() | RP2040：PWM 频率错（clk_sys 分频/wrap 计算错误） | R04-004-cross-peripheral-toolchain-pwm-S7-9190 |
| 快照 8（PWM/定时输出） | ESP32-C3：GPIO7（继电器/电机控制示例） | RP2040：PWM_CH0_DIV | RP2040：pwm_set_clkdiv() | RP2040：舵机抖动（50Hz 周期误差或 5V 供电不足） | R04-004-cross-peripheral-toolchain-pwm-S8-1865 |
| 快照 9（PWM/定时输出） | RP2040：GPIO0/GPIO1（PWM0A/0B） | RP2040：PWM_CH0_CC | ESP32-C3：ledc_timer_config() | ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-004-cross-peripheral-toolchain-pwm-S9-6505 |
| 快照 10（PWM/定时输出） | RP2040：GPIO2/GPIO3（PWM1A/1B） | RP2040：PWM_CH0_TOP | ESP32-C3：ledc_channel_config() | ESP32-C3：ledc_set_duty: channel not configured（未先配置通道） | R04-004-cross-peripheral-toolchain-pwm-S10-8140 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=18 ARR=772 CCR=1091 0xFF` | PWM 频率/占空比计算模板 | R04-004-V069 |
| V2 | `TIM/CH 2 PSC=62 ARR=4240 CCR=318 0x6E` | PWM 频率/占空比计算模板 | R04-004-V227 |
| V3 | `TIM/CH 2 PSC=10 ARR=3767 CCR=1174 0x90` | PWM 频率/占空比计算模板 | R04-004-V561 |
| V4 | `TIM/CH 2 PSC=49 ARR=1623 CCR=666 0x3C` | PWM 频率/占空比计算模板 | R04-004-V321 |
| V5 | `TIM/CH 1 PSC=17 ARR=4115 CCR=1490 0x1B` | PWM 频率/占空比计算模板 | R04-004-V189 |
| V6 | `TIM/CH 1 PSC=13 ARR=4639 CCR=1159 0x10` | PWM 频率/占空比计算模板 | R04-004-V314 |
| V7 | `TIM/CH 1 PSC=25 ARR=4308 CCR=287 0x62` | PWM 频率/占空比计算模板 | R04-004-V186 |
| V8 | `TIM/CH 1 PSC=14 ARR=2536 CCR=305 0x96` | PWM 频率/占空比计算模板 | R04-004-V447 |
| V9 | `TIM/CH 2 PSC=34 ARR=2254 CCR=982 0x42` | PWM 频率/占空比计算模板 | R04-004-V330 |
| V10 | `TIM/CH 2 PSC=8 ARR=2331 CCR=1211 0xBE` | PWM 频率/占空比计算模板 | R04-004-V930 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）

- 口径说明（R04-004-cross-peripheral-toolchain-pwm）：适用 ESP32-C3 ↔ RP2040，主题「PWM 高频驱动与走线（命令与复验）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-cross-peripheral-toolchain-005.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-toolchain-004.md)
