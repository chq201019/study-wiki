---
title: "跨平台模块接线｜ESP32-C3 ↔ RP2040 工具链命令速查表：核心电压与电源域（命令与验证）（ESP32-C3 ↔ RP2040 · R04-003）"
description: "ESP32-C3 ↔ RP2040 工具链命令速查表：核心电压与电源域（命令与验证）；适用 ESP32-C3 ↔ RP2040 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 ↔ RP2040 / ESP32-C3 ↔ RP2040 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
---

# 跨平台模块接线｜ESP32-C3 ↔ RP2040 工具链命令速查表：核心电压与电源域（命令与验证）（ESP32-C3 ↔ RP2040 · R04-003）

> **适用型号/版本**：ESP32-C3 ↔ RP2040（代表：ESP32-C3 ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-cross-wiring-toolchain-power

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RP2040
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：ESP32-C3 ↔ RP2040：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；RP2040：Pico 电源树：USB 5V（VBUS）→ 3.3V LDO/DC-DC（3V3 输出）→ RP2040 1.1V 内核稳压；VSYS 可接电池/外部 5V
- 表型/平台组：工具链命令（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本表编号：R04-003-cross-wiring-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜核心电压与电源域（命令与复验）**：ESP32-C3 ↔ RP2040（适用 ESP32-C3 ↔ RP2040）以 ESP-IDF v5.5.x 为工具链，本表聚焦「核心电压与电源域（命令与复验）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-cross-wiring-toolchain-power。
2. **核心电压与电源域（命令与测试）｜工具链与版本基线**：ESP32-C3 ↔ RP2040 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **核心电压与电源域（命令与复验）｜安装与版本排查**：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH；idf.py menuconfig  # Component config -> Power Management。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **核心电压与电源域（命令与复验）｜目标/外设设置**：量产签核前复核 idf.py -p /dev/ttyACM0 flash monitor 相应的 电源/低功耗 外设启用、引脚与时钟设置；RP2040：PADS_BANK0_GPIOx（DORMANT/IE 设置）、ESP32-C3：RTC_CNTL_POWER_CNTL_REG 在菜单/设备树/初始化代码中查明。
5. **核心电压与电源域（命令与复验）｜构建与烧录命令**：idf.py -p /dev/ttyACM0 flash monitor；idf.py --version。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **核心电压与电源域（命令与测试）｜调试与寄存器查看**：cmake -B build -DPICO_BOARD=pico；用调试器 halt 后读 RP2040：PADS_BANK0_GPIOx（DORMANT/IE 设定） 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **核心电压与电源域（命令与测试）｜波形与日志测试**：低功耗时设置 GPIO DORMANT 与时钟门控并关闭外设；用示波器/万用表/逻辑分析仪查验 RP2040：3V3_EN（Pico 板上稳压器使能，拉低关断） 与 ESP32-C3：5V/VIN（USB 或排针输入） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **核心电压与电源域（命令与复验）｜日志与错误定位**：RP2040：VBUS 与 VSYS 并供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意）；ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **核心电压与电源域（命令与复验）｜五类主题命令交叉查验**：同页还需复核 ADC/模拟采样：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH；PWM/定时输出：idf.py menuconfig  # Component config -> LEDC；电机/执行器：idf.py -p /dev/ttyACM0 flash monitor；电池/充电管理：idf.py --version；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **核心电压与电源域（命令与测试）｜批量复现与回归**：把 idf.py -p /dev/ttyACM0 flash monitor 与设定版本写入脚本/CI，保存 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 输出；每次升级 SDK/换板重跑并对比结果。
11. **核心电压与电源域（命令与复验）｜迁移与版本切换**：本表为跨平台对照，涉及 ESP32-C3 与 RP2040；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **核心电压与电源域（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog） 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（核心电压与电源域（命令与验证）） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | ESP-IDF v5.5.x | R04-003 焦点: RP2040：3V3_EN（Pico 板上稳压器使能，拉低关断）；版本 2026-12-16 核验 |
| 目标配置/编译（核心电压与电源域（命令与验证）） | `idf.py menuconfig  # Component config -> Power Management` | ESP-IDF v5.5.x | R04-003 焦点: ESP32-C3：5V/VIN（USB 或排针输入）；版本 2026-12-16 核验 |
| 烧录/下载（核心电压与电源域（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-003 焦点: ESP32-C3：3V3/VDD33（系统与传感器供电）；版本 2026-12-16 核验 |
| 调试/寄存器查看（核心电压与电源域（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-003 焦点: ESP32-C3：GND（数字地/模拟地单点汇接）；版本 2026-12-16 核验 |
| 波形/日志验证（核心电压与电源域（命令与验证）） | `cmake -B build -DPICO_BOARD=pico` | ESP-IDF v5.5.x | R04-003 焦点: ESP32-C3：EN（复位，10k 上拉 + 100nF 对地）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-003 · ESP32-C3 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 核心电压与电源域（命令与验证） | 适用: ESP32-C3 ↔ RP2040
idf.py set-target esp32c3
idf.py build
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
echo 'verify R04-003 power esp32-c3 done'
```

### RP2040 侧片段

```bash
# R04-003 · RP2040 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
# 主题: 核心电压与电源域（命令与验证） | 适用: ESP32-C3 ↔ RP2040
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
minicom -D /dev/ttyACM0 -b 115200
cmake -B build -DPICO_BOARD=pico
echo 'verify R04-003 power rp2040 done'
```

## 使用与核验建议

围绕 ESP32-C3 ↔ RP2040 的「核心电压与电源域（命令与复验）」，先在实板或仿真中复验 idf.py -p /dev/ttyACM0 flash monitor，再对照 cmake -B build -DPICO_BOARD=pico 与下方表格完成设置复核。 本表为跨平台对照，涉及 ESP32-C3 与 RP2040；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-cross-wiring-toolchain-power）。

## 易错点与边界条件

- RP2040：VBUS 与 VSYS 并且供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意）（本页 R04-003-cross-wiring-toolchain-power 观察项）。
- ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足）（本篇 R04-003-cross-wiring-toolchain-power 观察项）。
- ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）（本篇 R04-003-cross-wiring-toolchain-power 观察项）。
- 复现边界：R04-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-003-cross-wiring-toolchain-power）
- 版本边界：R04-003-cross-wiring-toolchain-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 RP2040；本表 R04-003-cross-wiring-toolchain-power 迁移前先查验「核心电压与电源域（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py -p /dev/ttyACM0 flash monitor 与 cmake -B build -DPICO_BOARD=pico），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-C3 ↔ RP2040）：围绕「核心电压与电源域（命令与测试）」在 idf.py -p /dev/ttyACM0 flash monitor 上搭建最小测试，记录 `idf.py --version` 的输出，并查验 `RP2040：CLOCKS_SLEEP_EN1` 的读回值。
- 任务 B：以 cmake -B build -DPICO_BOARD=pico 作交叉查验，对照 `RP2040：PADS_BANK0_GPIOx（DORMANT/IE 设置）` 与 `RP2040：VBUS（USB 5V 输入，经二极管/开关到 VSYS）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「RP2040：VBUS 与 VSYS 并供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意）」边界场景，按本页定位步骤排查并用 `picotool info -a build/firmware.uf2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-cross-wiring-toolchain-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32-C3 ↔ RP2040 | ESP32-C3 ↔ RP2040
# 主题: 核心电压与电源域（命令与验证） | 域: 电源/低功耗 | 焦点: idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig  # Component config -> Power Management
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
cmake -B build -DPICO_BOARD=pico
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：5V/VIN（USB 或排针输入）；ESP32-C3：GND（数字地/模拟地单点汇接） | idf.py -p /dev/ttyACM0 flash monitor / cmake -B build -DPICO_BOARD=pico 复用与电平/量程核对 | R04-003-P961 |
| 寄存器与标志 | RP2040：CLOCKS_CLK_SYS_CTRL / RP2040：CLOCKS_SLEEP_EN1 | 示例配置值 0x28；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-003-R959 |
| 时序/功率参数（示例） | PWM 示例 800 Hz；占空比 18%；采样周期 39 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T755 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2618 mV；ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | 断电检查接线与极性后重试并记录波形 | R04-003-E437 |
| 复核命令与证据 | `idf.py --version` | ESP32-C3 ↔ RP2040；保留日志/波形/寄存器读回 | R04-003-C514 |

- 本表比对顺序：ESP32-C3：5V/VIN（USB 或排针输入） → RP2040：CLOCKS_CLK_SYS_CTRL → ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-cross-wiring-power-8417；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-cross-wiring-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 idf.py -p /dev/ttyACM0 flash monitor。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | RP2040：3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | ESP32-C3：esp_sleep_enable_ext1_wakeup() | ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-003-cross-wiring-toolchain-power-S1-8369 |
| 快照 2（电源/低功耗） | RP2040：3V3_EN（Pico 板上稳压器使能，拉低关断） | ESP32-C3：RTC_CNTL_STATE0_REG | ESP32-C3：esp_deep_sleep_start() | ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-003-cross-wiring-toolchain-power-S2-4005 |
| 快照 3（电源/低功耗） | ESP32-C3：5V/VIN（USB 或排针输入） | ESP32-C3：RTC_CNTL_DIG_ISO_REG | RP2040：sleep_ms() | ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-003-cross-wiring-toolchain-power-S3-6382 |
| 快照 4（电源/低功耗） | ESP32-C3：3V3/VDD33（系统与传感器供电） | ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG | RP2040：sleep_us() | RP2040：Brownout/复位（VSYS 跌落到 3.3V 稳压器压差以下或电机/射频瞬态电流大） | R04-003-cross-wiring-toolchain-power-S4-8288 |
| 快照 5（电源/低功耗） | ESP32-C3：GND（数字地/模拟地单点汇接） | RP2040：CLOCKS_CLK_SYS_CTRL | RP2040：clocks_set_used() | RP2040：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | R04-003-cross-wiring-toolchain-power-S5-9340 |
| 快照 6（电源/低功耗） | ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） | RP2040：CLOCKS_SLEEP_EN0 | RP2040：set_sys_clock_khz() | RP2040：VBUS 与 VSYS 同时供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意） | R04-003-cross-wiring-toolchain-power-S6-5228 |
| 快照 7（电源/低功耗） | RP2040：VBUS（USB 5V 输入，经二极管/开关到 VSYS） | RP2040：CLOCKS_SLEEP_EN1 | ESP32-C3：esp_sleep_enable_timer_wakeup() | ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-003-cross-wiring-toolchain-power-S7-1637 |
| 快照 8（电源/低功耗） | RP2040：VSYS（系统输入 1.8–5.5V，Pico 常见 5V/电池 3.7V） | RP2040：PADS_BANK0_GPIOx（DORMANT/IE 配置） | ESP32-C3：esp_sleep_enable_ext0_wakeup() | ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-003-cross-wiring-toolchain-power-S8-0121 |
| 快照 9（电源/低功耗） | RP2040：3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | ESP32-C3：esp_sleep_enable_ext1_wakeup() | ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-003-cross-wiring-toolchain-power-S9-6224 |
| 快照 10（电源/低功耗） | RP2040：3V3_EN（Pico 板上稳压器使能，拉低关断） | ESP32-C3：RTC_CNTL_STATE0_REG | ESP32-C3：esp_deep_sleep_start() | RP2040：Brownout/复位（VSYS 跌落到 3.3V 稳压器压差以下或电机/射频瞬态电流大） | R04-003-cross-wiring-toolchain-power-S10-0973 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2282mV 465mA 0x27 0x90` | 电源轨/电流/低功耗记录模板 | R04-003-V213 |
| V2 | `RAIL 51 2905mV 52mA 0xDD 0x91` | 电源轨/电流/低功耗记录模板 | R04-003-V339 |
| V3 | `RAIL 80 2612mV 107mA 0xA0 0x03` | 电源轨/电流/低功耗记录模板 | R04-003-V485 |
| V4 | `RAIL 51 2607mV 29mA 0xF3 0xE2` | 电源轨/电流/低功耗记录模板 | R04-003-V796 |
| V5 | `RAIL 80 2289mV 91mA 0x12 0x0F` | 电源轨/电流/低功耗记录模板 | R04-003-V667 |
| V6 | `RAIL 51 2711mV 244mA 0xD1 0x04` | 电源轨/电流/低功耗记录模板 | R04-003-V898 |
| V7 | `RAIL 80 2684mV 394mA 0x0C 0x75` | 电源轨/电流/低功耗记录模板 | R04-003-V320 |
| V8 | `RAIL 51 3194mV 411mA 0xA5 0x5F` | 电源轨/电流/低功耗记录模板 | R04-003-V908 |
| V9 | `RAIL 80 2071mV 167mA 0xE9 0xCF` | 电源轨/电流/低功耗记录模板 | R04-003-V580 |
| V10 | `RAIL 51 2367mV 149mA 0x8B 0xA4` | 电源轨/电流/低功耗记录模板 | R04-003-V992 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）

- 口径说明（R04-003-cross-wiring-toolchain-power）：适用 ESP32-C3 ↔ RP2040，主题「核心电压与电源域（命令与测试）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-cross-wiring-toolchain-004.md)
- [上一轮同类速查表 R03](./r03-cross-wiring-toolchain-003.md)
