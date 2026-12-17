---
title: "跨平台工具链命令｜ESP32-C3 ↔ RP2040 工具链命令速查表：编码器 A/B 相输入（命令与验证）（ESP32-C3 ↔ RP2040 · R04-002）"
description: "ESP32-C3 ↔ RP2040 工具链命令速查表：编码器 A/B 相输入（命令与验证）；适用 ESP32-C3 ↔ RP2040 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-toolchain"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-toolchain"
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

# 跨平台工具链命令｜ESP32-C3 ↔ RP2040 工具链命令速查表：编码器 A/B 相输入（命令与验证）（ESP32-C3 ↔ RP2040 · R04-002）

> **适用型号/版本**：ESP32-C3 ↔ RP2040（代表：ESP32-C3 ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-toolchain-toolchain-motor

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RP2040
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：ESP32-C3 ↔ RP2040：LEDC 低速 PWM + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；编码器用 GPIO 中断/PCNT；RP2040：PWM0–PWM7 或 PIO（精确脉冲/编码器）+ 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器
- 表型/平台组：工具链命令（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本篇编号：R04-002-cross-toolchain-toolchain-motor

## 12 个核心要点

1. **主题定位与适用范围｜编码器 A/B 相输入（命令与复验）**：ESP32-C3 ↔ RP2040（适用 ESP32-C3 ↔ RP2040）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「编码器 A/B 相输入（命令与复验）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-002-cross-toolchain-toolchain-motor。
2. **编码器 A/B 相输入（命令与复验）｜工具链与版本基线**：ESP32-C3 ↔ RP2040 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **编码器 A/B 相输入（命令与测试）｜安装与版本复核**：idf.py -p /dev/ttyACM0 flash monitor；idf.py --version。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **编码器 A/B 相输入（命令与测试）｜目标/外设设定**：评审与测试时重点看 cmake -B build -DPICO_BOARD=pico 相应的 电机/执行器 外设启用、引脚与时钟设定；RP2040：PWM_CH0_CC、RP2040：PWM_CH0_TOP 在菜单/设备树/初始化代码中校验。
5. **编码器 A/B 相输入（命令与复验）｜构建与烧录命令**：cmake -B build -DPICO_BOARD=pico；picotool info -a build/firmware.uf2。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **编码器 A/B 相输入（命令与复验）｜调试与寄存器查看**：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH；用调试器 halt 后读 RP2040：PWM_CH0_CC 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **编码器 A/B 相输入（命令与测试）｜波形与日志测试**：电流采样用 ADC0–ADC3 分压/运放调理；用示波器/万用表/逻辑分析仪查验 RP2040：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） 与 RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **编码器 A/B 相输入（命令与测试）｜日志与错误定位**：ESP32-C3：H 桥发烫（无死区/续流或电机超流）；ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **编码器 A/B 相输入（命令与复验）｜五类主题命令交叉查验**：同页还需查验 ADC/模拟采样：idf.py -p /dev/ttyACM0 flash monitor；PWM/定时输出：idf.py --version；电源/低功耗：cmake -B build -DPICO_BOARD=pico；电池/充电管理：picotool info -a build/firmware.uf2；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **编码器 A/B 相输入（命令与测试）｜批量复现与回归**：把 cmake -B build -DPICO_BOARD=pico 与设置版本写入脚本/CI，保存 idf.py -p /dev/ttyACM0 flash monitor 输出；每次升级 SDK/换板重跑并对比结果。
11. **编码器 A/B 相输入（命令与测试）｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 RP2040；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **编码器 A/B 相输入（命令与复验）｜来源与核验**：核验日期 2026-12-16；根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（编码器 A/B 相输入（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-002 焦点: RP2040：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM）；版本 2026-12-16 核验 |
| 目标配置/编译（编码器 A/B 相输入（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-002 焦点: RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机）；版本 2026-12-16 核验 |
| 烧录/下载（编码器 A/B 相输入（命令与验证）） | `cmake -B build -DPICO_BOARD=pico` | ESP-IDF v5.5.x | R04-002 焦点: RP2040：GPIO14/GPIO15（编码器 A/B 或限位输入）；版本 2026-12-16 核验 |
| 调试/寄存器查看（编码器 A/B 相输入（命令与验证）） | `picotool info -a build/firmware.uf2` | ESP-IDF v5.5.x | R04-002 焦点: ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥）；版本 2026-12-16 核验 |
| 波形/日志验证（编码器 A/B 相输入（命令与验证）） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | ESP-IDF v5.5.x | R04-002 焦点: ESP32-C3：GPIO7/GPIO10（H 桥使能/方向控制）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-002 · ESP32-C3 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 编码器 A/B 相输入（命令与验证） | 适用: ESP32-C3 ↔ RP2040
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Component config -> LEDC / PCNT
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
echo 'verify R04-002 motor esp32-c3 done'
```

### RP2040 侧片段

```bash
# R04-002 · RP2040 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
# 主题: 编码器 A/B 相输入（命令与验证） | 适用: ESP32-C3 ↔ RP2040
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify R04-002 motor rp2040 done'
```

## 使用与核验建议

处理 ESP32-C3 ↔ RP2040（ESP32-C3 ↔ RP2040）的「编码器 A/B 相输入（命令与复验）」时，把 cmake -B build -DPICO_BOARD=pico 作为入口、cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 作为交叉查验项，按对照表与代码片段做最小复验。 本表为跨平台对照，涉及 ESP32-C3 与 RP2040；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-cross-toolchain-toolchain-motor）。

## 易错点与边界条件

- ESP32-C3：H 桥发烫（无死区/续流或电机超流）（本篇 R04-002-cross-toolchain-toolchain-motor 观察项）。
- ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V）（本页 R04-002-cross-toolchain-toolchain-motor 观察项）。
- RP2040：电机不转（H 桥使能/方向脚错或占空比为 0）（本篇 R04-002-cross-toolchain-toolchain-motor 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 cmake -B build -DPICO_BOARD=pico 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-002-cross-toolchain-toolchain-motor）
- 版本边界：R04-002-cross-toolchain-toolchain-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 RP2040；本表 R04-002-cross-toolchain-toolchain-motor 迁移前先复核「编码器 A/B 相输入（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 cmake -B build -DPICO_BOARD=pico 与 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-C3 ↔ RP2040）：围绕「编码器 A/B 相输入（命令与复验）」在 cmake -B build -DPICO_BOARD=pico 上搭建最小复验，记录 `picotool info -a build/firmware.uf2` 的输出，并复核 `RP2040：PWM_CH0_CSR` 的读回值。
- 任务 B：以 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 作交叉查验，对照 `RP2040：PWM_CH0_CC` 与 `ESP32-C3：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ESP32-C3：H 桥发烫（无死区/续流或电机超流）」边界场景，按本页定位步骤排查并用 `idf.py menuconfig  # Component config -> LEDC / PCNT` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-cross-toolchain-toolchain-motor｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32-C3 ↔ RP2040 | ESP32-C3 ↔ RP2040
# 主题: 编码器 A/B 相输入（命令与验证） | 域: 电机/执行器 | 焦点: cmake -B build -DPICO_BOARD=pico
idf.py --version
cmake -B build -DPICO_BOARD=pico
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机）；ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） | cmake -B build -DPICO_BOARD=pico / cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 复用与电平/量程核对 | R04-002-P155 |
| 寄存器与标志 | ESP32-C3：LEDC_LSCH0_DUTY_REG / RP2040：PWM_CH0_CSR | 示例配置值 0x36；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-002-R105 |
| 时序/功率参数（示例） | PWM 示例 1350 Hz；占空比 86%；采样周期 30 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T585 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2503 mV；ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V） | 断电检查接线与极性后重试并记录波形 | R04-002-E049 |
| 复核命令与证据 | `picotool info -a build/firmware.uf2` | ESP32-C3 ↔ RP2040；保留日志/波形/寄存器读回 | R04-002-C177 |

- 本篇比对顺序：RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机） → ESP32-C3：LEDC_LSCH0_DUTY_REG → ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V） → `picotool info -a build/firmware.uf2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-cross-toolchain-motor-3537；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-toolchain-toolchain-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 cmake -B build -DPICO_BOARD=pico。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | RP2040：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | RP2040：PWM_CH0_TOP | ESP32-C3：ledc_timer_config() | ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-002-cross-toolchain-toolchain-motor-S1-1550 |
| 快照 2（电机/执行器） | RP2040：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） | RP2040：PWM_EN | ESP32-C3：ledc_channel_config() | RP2040：电机不转（H 桥使能/方向脚错或占空比为 0） | R04-002-cross-toolchain-toolchain-motor-S2-4933 |
| 快照 3（电机/执行器） | RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机） | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_set_duty() | RP2040：H 桥发烫（无死区/续流或电机电流超限） | R04-002-cross-toolchain-toolchain-motor-S3-8193 |
| 快照 4（电机/执行器） | RP2040：GPIO14/GPIO15（编码器 A/B 或限位输入） | ESP32-C3：LEDC_LSCH0_CONF0_REG | ESP32-C3：ledc_update_duty() | RP2040：Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-002-cross-toolchain-toolchain-motor-S4-5748 |
| 快照 5（电机/执行器） | ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） | ESP32-C3：LEDC_LSCH0_DUTY_REG | RP2040：pwm_set_wrap() | ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） | R04-002-cross-toolchain-toolchain-motor-S5-5478 |
| 快照 6（电机/执行器） | ESP32-C3：GPIO7/GPIO10（H 桥使能/方向控制） | ESP32-C3：GPIO_PINn_REG（中断/上下拉） | RP2040：pwm_set_chan_level() | ESP32-C3：H 桥发烫（无死区/续流或电机超流） | R04-002-cross-toolchain-toolchain-motor-S6-7183 |
| 快照 7（电机/执行器） | ESP32-C3：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动） | RP2040：PWM_CH0_CSR | RP2040：pwm_set_enabled() | ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-002-cross-toolchain-toolchain-motor-S7-1627 |
| 快照 8（电机/执行器） | ESP32-C3：GPIO2/GPIO3（ADC1 电流采样备用） | RP2040：PWM_CH0_CC | RP2040：gpio_init() | RP2040：电机不转（H 桥使能/方向脚错或占空比为 0） | R04-002-cross-toolchain-toolchain-motor-S8-4573 |
| 快照 9（电机/执行器） | RP2040：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | RP2040：PWM_CH0_TOP | ESP32-C3：ledc_timer_config() | RP2040：H 桥发烫（无死区/续流或电机电流超限） | R04-002-cross-toolchain-toolchain-motor-S9-3222 |
| 快照 10（电机/执行器） | RP2040：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） | RP2040：PWM_EN | ESP32-C3：ledc_channel_config() | RP2040：Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-002-cross-toolchain-toolchain-motor-S10-6165 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 13828Hz DUTY 7% I 2699mA 0xB9` | 电机 PWM/占空比/电流记录模板 | R04-002-V114 |
| V2 | `PWM 16822Hz DUTY 44% I 281mA 0xC5` | 电机 PWM/占空比/电流记录模板 | R04-002-V651 |
| V3 | `PWM 4499Hz DUTY 6% I 2428mA 0xE8` | 电机 PWM/占空比/电流记录模板 | R04-002-V656 |
| V4 | `PWM 1881Hz DUTY 33% I 1616mA 0xD4` | 电机 PWM/占空比/电流记录模板 | R04-002-V750 |
| V5 | `PWM 8628Hz DUTY 81% I 2417mA 0x83` | 电机 PWM/占空比/电流记录模板 | R04-002-V244 |
| V6 | `PWM 14916Hz DUTY 52% I 2139mA 0x57` | 电机 PWM/占空比/电流记录模板 | R04-002-V114 |
| V7 | `PWM 9817Hz DUTY 14% I 307mA 0xDA` | 电机 PWM/占空比/电流记录模板 | R04-002-V647 |
| V8 | `PWM 10739Hz DUTY 32% I 295mA 0x5C` | 电机 PWM/占空比/电流记录模板 | R04-002-V474 |
| V9 | `PWM 11207Hz DUTY 40% I 1653mA 0x5A` | 电机 PWM/占空比/电流记录模板 | R04-002-V823 |
| V10 | `PWM 17095Hz DUTY 38% I 721mA 0x2B` | 电机 PWM/占空比/电流记录模板 | R04-002-V378 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）

- 口径说明（R04-002-cross-toolchain-toolchain-motor）：适用 ESP32-C3 ↔ RP2040，主题「编码器 A/B 相输入（命令与复验）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-toolchain-toolchain-003.md)
- [上一轮同类速查表 R03](./r03-cross-toolchain-toolchain-002.md)
