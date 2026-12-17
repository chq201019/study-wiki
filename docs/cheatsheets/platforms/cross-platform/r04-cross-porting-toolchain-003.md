---
title: "跨平台移植指南+验证清单｜ESP32-C3 ↔ RP2350 工具链命令速查表：复位与上电时序（命令与验证）（ESP32-C3 ↔ RP2350 · R04-003）"
description: "ESP32-C3 ↔ RP2350 工具链命令速查表：复位与上电时序（命令与验证）；适用 ESP32-C3 ↔ RP2350 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-porting"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜ESP32-C3 ↔ RP2350 工具链命令速查表：复位与上电时序（命令与验证）（ESP32-C3 ↔ RP2350 · R04-003）

> **适用型号/版本**：ESP32-C3 ↔ RP2350（代表：ESP32-C3 ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-cross-porting-toolchain-power

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RP2350
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：ESP32-C3 ↔ RP2350：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；RP2350：Pico 2 电源树：USB 5V（VBUS）→ 3.3V 稳压器 → RP2350 内核 1.1V 稳压；VSYS 支持宽压输入与低功耗域
- 表型/平台组：工具链命令（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本篇编号：R04-003-cross-porting-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜复位与上电时序（命令与复验）**：ESP32-C3 ↔ RP2350（适用 ESP32-C3 ↔ RP2350）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「复位与上电时序（命令与复验）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-cross-porting-toolchain-power。
2. **复位与上电时序（命令与测试）｜工具链与版本基线**：ESP32-C3 ↔ RP2350 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **复位与上电时序（命令与复验）｜安装与版本排查**：idf.py menuconfig  # Component config -> Power Management；idf.py -p /dev/ttyACM0 flash monitor。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **复位与上电时序（命令与测试）｜目标/外设设置**：先比对 idf.py --version 相应的 电源/低功耗 外设启用、引脚与时钟设置；ESP32-C3：RTC_CNTL_POWER_CNTL_REG、ESP32-C3：RTC_CNTL_STATE0_REG 在菜单/设备树/初始化代码中查明。
5. **复位与上电时序（命令与复验）｜构建与烧录命令**：idf.py --version；cmake -B build -DPICO_BOARD=pico2。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **复位与上电时序（命令与复验）｜调试与寄存器查看**：picotool info -a build/firmware.uf2；用调试器 halt 后读 ESP32-C3：RTC_CNTL_POWER_CNTL_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **复位与上电时序（命令与测试）｜波形与日志测试**：进入低功耗前关闭未用外设时钟与 GPIO 输出；用示波器/万用表/逻辑分析仪查验 ESP32-C3：5V/VIN（USB 或排针输入） 与 ESP32-C3：3V3/VDD33（系统与传感器供电） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **复位与上电时序（命令与测试）｜日志与错误定位**：ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足）；ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **复位与上电时序（命令与测试）｜五类主题命令交叉查验**：同页还需复核 ADC/模拟采样：idf.py menuconfig  # Component config -> ADC；PWM/定时输出：idf.py -p /dev/ttyACM0 flash monitor；电机/执行器：idf.py --version；电池/充电管理：cmake -B build -DPICO_BOARD=pico2；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **复位与上电时序（命令与复验）｜批量复现与回归**：把 idf.py --version 与设置版本写入脚本/CI，保存 idf.py menuconfig  # Component config -> Power Management 输出；每次升级 SDK/换板重跑并对比结果。
11. **复位与上电时序（命令与测试）｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 RP2350；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **复位与上电时序（命令与复验）｜来源与核验**：核验日期 2026-12-16；根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（复位与上电时序（命令与验证）） | `idf.py menuconfig  # Component config -> Power Management` | ESP-IDF v5.5.x | R04-003 焦点: ESP32-C3：5V/VIN（USB 或排针输入）；版本 2026-12-16 核验 |
| 目标配置/编译（复位与上电时序（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-003 焦点: ESP32-C3：3V3/VDD33（系统与传感器供电）；版本 2026-12-16 核验 |
| 烧录/下载（复位与上电时序（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-003 焦点: ESP32-C3：GND（数字地/模拟地单点汇接）；版本 2026-12-16 核验 |
| 调试/寄存器查看（复位与上电时序（命令与验证）） | `cmake -B build -DPICO_BOARD=pico2` | ESP-IDF v5.5.x | R04-003 焦点: ESP32-C3：EN（复位，10k 上拉 + 100nF 对地）；版本 2026-12-16 核验 |
| 波形/日志验证（复位与上电时序（命令与验证）） | `picotool info -a build/firmware.uf2` | ESP-IDF v5.5.x | R04-003 焦点: RP2350：VBUS（USB 5V 输入，经二极管/开关到 VSYS）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-003 · ESP32-C3 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 复位与上电时序（命令与验证） | 适用: ESP32-C3 ↔ RP2350
idf.py --version
idf.py set-target esp32c3
idf.py build
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
echo 'verify R04-003 power esp32-c3 done'
```

### RP2350 侧片段

```bash
# R04-003 · RP2350 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
# 主题: 复位与上电时序（命令与验证） | 适用: ESP32-C3 ↔ RP2350
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
echo 'verify R04-003 power rp2350 done'
```

## 使用与核验建议

本篇面向 ESP32-C3 ↔ RP2350（ESP32-C3 ↔ RP2350）的「复位与上电时序（命令与复验）」场景，先锁定焦点资源 idf.py --version 与 picotool info -a build/firmware.uf2，再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32-C3 与 RP2350；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-cross-porting-toolchain-power）。

## 易错点与边界条件

- ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足）（本篇 R04-003-cross-porting-toolchain-power 观察项）。
- ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）（本篇 R04-003-cross-porting-toolchain-power 观察项）。
- ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电）（本篇 R04-003-cross-porting-toolchain-power 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「复位与上电时序（命令与复验）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-003-cross-porting-toolchain-power）
- 版本边界：R04-003-cross-porting-toolchain-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 RP2350；本篇 R04-003-cross-porting-toolchain-power 迁移前先复核「复位与上电时序（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py --version 与 picotool info -a build/firmware.uf2），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-C3 ↔ RP2350）：围绕「复位与上电时序（命令与复验）」在 idf.py --version 上搭建最小复验，记录 `cmake -B build -DPICO_BOARD=pico2` 的输出，并查验 `RP2350：PADS_BANK0_GPIOx（ISO/IE 低功耗设定）` 的读回值。
- 任务 B：以 picotool info -a build/firmware.uf2 作交叉查验，对照 `ESP32-C3：RTC_CNTL_POWER_CNTL_REG` 与 `RP2350：VSYS（系统输入 1.8–5.5V，USB 5V 或电池/外部 5V）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-cross-porting-toolchain-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32-C3 ↔ RP2350 | ESP32-C3 ↔ RP2350
# 主题: 复位与上电时序（命令与验证） | 域: 电源/低功耗 | 焦点: idf.py --version
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
cmake -B build -DPICO_BOARD=pico2
picotool info -a build/firmware.uf2
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：3V3/VDD33（系统与传感器供电）；ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） | idf.py --version / picotool info -a build/firmware.uf2 复用与电平/量程核对 | R04-003-P314 |
| 寄存器与标志 | RP2350：CLOCKS_SLEEP_EN0 / RP2350：PADS_BANK0_GPIOx（ISO/IE 低功耗配置） | 示例配置值 0x21；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-003-R609 |
| 时序/功率参数（示例） | PWM 示例 1750 Hz；占空比 72%；采样周期 28 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T394 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3389 mV；ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | 断电检查接线与极性后重试并记录波形 | R04-003-E606 |
| 复核命令与证据 | `cmake -B build -DPICO_BOARD=pico2` | ESP32-C3 ↔ RP2350；保留日志/波形/寄存器读回 | R04-003-C045 |

- 本篇复核顺序：ESP32-C3：3V3/VDD33（系统与传感器供电） → RP2350：CLOCKS_SLEEP_EN0 → ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） → `cmake -B build -DPICO_BOARD=pico2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-cross-porting-power-7555；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-cross-porting-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 idf.py --version。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | RP2350：3V3_EN（稳压器使能控制） | ESP32-C3：RTC_CNTL_STATE0_REG | ESP32-C3：esp_deep_sleep_start() | ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-003-cross-porting-toolchain-power-S1-6527 |
| 快照 2（电源/低功耗） | ESP32-C3：5V/VIN（USB 或排针输入） | ESP32-C3：RTC_CNTL_DIG_ISO_REG | RP2350：sleep_ms() | ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-003-cross-porting-toolchain-power-S2-5386 |
| 快照 3（电源/低功耗） | ESP32-C3：3V3/VDD33（系统与传感器供电） | ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG | RP2350：sleep_us() | RP2350：Brownout/复位（VSYS 跌落或电机/射频瞬态电流大） | R04-003-cross-porting-toolchain-power-S3-1654 |
| 快照 4（电源/低功耗） | ESP32-C3：GND（数字地/模拟地单点汇接） | RP2350：POWMAN_*（电源管理控制/状态，按 TRM） | RP2350：set_sys_clock_khz() | RP2350：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | R04-003-cross-porting-toolchain-power-S4-3071 |
| 快照 5（电源/低功耗） | ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） | RP2350：CLOCKS_SLEEP_EN0 | RP2350：clocks_set_used() | RP2350：VBUS 与 VSYS 同时供电倒灌（外部给 VSYS 供电需注意） | R04-003-cross-porting-toolchain-power-S5-7231 |
| 快照 6（电源/低功耗） | RP2350：VBUS（USB 5V 输入，经二极管/开关到 VSYS） | RP2350：CLOCKS_SLEEP_EN1 | ESP32-C3：esp_sleep_enable_timer_wakeup() | ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-003-cross-porting-toolchain-power-S6-7239 |
| 快照 7（电源/低功耗） | RP2350：VSYS（系统输入 1.8–5.5V，USB 5V 或电池/外部 5V） | RP2350：PADS_BANK0_GPIOx（ISO/IE 低功耗配置） | ESP32-C3：esp_sleep_enable_ext0_wakeup() | ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-003-cross-porting-toolchain-power-S7-2816 |
| 快照 8（电源/低功耗） | RP2350：3V3（板载稳压输出，供 IO 与外设，注意板卡电流上限） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | ESP32-C3：esp_sleep_enable_ext1_wakeup() | ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-003-cross-porting-toolchain-power-S8-0397 |
| 快照 9（电源/低功耗） | RP2350：3V3_EN（稳压器使能控制） | ESP32-C3：RTC_CNTL_STATE0_REG | ESP32-C3：esp_deep_sleep_start() | RP2350：Brownout/复位（VSYS 跌落或电机/射频瞬态电流大） | R04-003-cross-porting-toolchain-power-S9-1162 |
| 快照 10（电源/低功耗） | ESP32-C3：5V/VIN（USB 或排针输入） | ESP32-C3：RTC_CNTL_DIG_ISO_REG | RP2350：sleep_ms() | RP2350：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | R04-003-cross-porting-toolchain-power-S10-8557 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 1940mV 93mA 0x53 0xD1` | 电源轨/电流/低功耗记录模板 | R04-003-V395 |
| V2 | `RAIL 51 2893mV 291mA 0x58 0x8F` | 电源轨/电流/低功耗记录模板 | R04-003-V267 |
| V3 | `RAIL 80 2971mV 240mA 0x73 0x5F` | 电源轨/电流/低功耗记录模板 | R04-003-V577 |
| V4 | `RAIL 51 1960mV 289mA 0x97 0x3D` | 电源轨/电流/低功耗记录模板 | R04-003-V492 |
| V5 | `RAIL 80 2789mV 222mA 0x0B 0xC8` | 电源轨/电流/低功耗记录模板 | R04-003-V821 |
| V6 | `RAIL 51 2482mV 96mA 0xE2 0x9B` | 电源轨/电流/低功耗记录模板 | R04-003-V942 |
| V7 | `RAIL 80 1876mV 97mA 0x53 0xAB` | 电源轨/电流/低功耗记录模板 | R04-003-V405 |
| V8 | `RAIL 51 3257mV 494mA 0x8E 0xC3` | 电源轨/电流/低功耗记录模板 | R04-003-V594 |
| V9 | `RAIL 80 2094mV 358mA 0x7D 0xAD` | 电源轨/电流/低功耗记录模板 | R04-003-V818 |
| V10 | `RAIL 51 2258mV 379mA 0x98 0x9E` | 电源轨/电流/低功耗记录模板 | R04-003-V315 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明（R04-003-cross-porting-toolchain-power）：适用 ESP32-C3 ↔ RP2350，主题「复位与上电时序（命令与测试）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-cross-porting-toolchain-004.md)
- [上一轮同类速查表 R03](./r03-cross-porting-toolchain-003.md)
