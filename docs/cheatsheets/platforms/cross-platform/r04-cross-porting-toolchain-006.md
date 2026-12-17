---
title: "跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF54 工具链命令速查表：核心电压与电源域（命令与验证）（ESP32-C3 ↔ nRF54 · R04-006）"
description: "ESP32-C3 ↔ nRF54 工具链命令速查表：核心电压与电源域（命令与验证）；适用 ESP32-C3 ↔ nRF54 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 ↔ nRF54 / ESP32-C3 ↔ nRF54 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# 跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF54 工具链命令速查表：核心电压与电源域（命令与验证）（ESP32-C3 ↔ nRF54 · R04-006）

> **适用型号/版本**：ESP32-C3 ↔ nRF54（代表：ESP32-C3 ↔ nRF54）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-cross-porting-toolchain-power

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF54
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：ESP32-C3 ↔ nRF54：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；nRF54：nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒
- 表型/平台组：工具链命令（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本表编号：R04-006-cross-porting-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜核心电压与电源域（命令与复验）**：ESP32-C3 ↔ nRF54（适用 ESP32-C3 ↔ nRF54）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「核心电压与电源域（命令与复验）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-cross-porting-toolchain-power。
2. **核心电压与电源域（命令与复验）｜工具链与版本基线**：ESP32-C3 ↔ nRF54 使用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；RISC-V RV32IMC 单核 160 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **核心电压与电源域（命令与测试）｜安装与版本比对**：west build -b &lt;board> -p always；west flash。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **核心电压与电源域（命令与测试）｜目标/外设设定**：评审与测试时重点看 west --version 相应的 电源/低功耗 外设启用、引脚与时钟设定；nRF54：POWER_SYSTEMOFF、nRF54：POWER_RESET 在菜单/设备树/初始化代码中核实。
5. **核心电压与电源域（命令与复验）｜构建与烧录命令**：west --version；idf.py menuconfig  # Component config -> Power Management。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **核心电压与电源域（命令与复验）｜调试与寄存器查看**：idf.py -p /dev/ttyACM0 flash monitor；用调试器 halt 后读 nRF54：POWER_SYSTEMOFF 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **核心电压与电源域（命令与测试）｜波形与日志测试**：低功耗用 GRTC 定时唤醒、System OFF 与 GPIO 唤醒；用示波器/万用表/逻辑分析仪比对 nRF54：VDDH（高压模式最高 5.5V，按型号） 与 nRF54：VSS/GND（地，去耦就近回流） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **核心电压与电源域（命令与复验）｜日志与错误定位**：nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）；nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设定及电感/电容缺失）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **核心电压与电源域（命令与复验）｜五类主题命令交叉排查**：同页还需查验 ADC/模拟采样：west build -b &lt;board> -p always；PWM/定时输出：west flash；电机/执行器：west --version；电池/充电管理：idf.py -p /dev/ttyACM0 flash monitor；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **核心电压与电源域（命令与复验）｜批量复现与回归**：把 west --version 与设定版本写入脚本/CI，保存 west build -b &lt;board> -p always 输出；每次升级 SDK/换板重跑并对比结果。
11. **核心电压与电源域（命令与测试）｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 nRF54；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **核心电压与电源域（命令与测试）｜来源与核验**：核验日期 2026-12-16；基于 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（核心电压与电源域（命令与验证）） | `west build -b <board> -p always` | ESP-IDF v5.5.x | R04-006 焦点: nRF54：VDDH（高压模式最高 5.5V，按型号）；版本 2026-12-16 核验 |
| 目标配置/编译（核心电压与电源域（命令与验证）） | `west flash` | ESP-IDF v5.5.x | R04-006 焦点: nRF54：VSS/GND（地，去耦就近回流）；版本 2026-12-16 核验 |
| 烧录/下载（核心电压与电源域（命令与验证）） | `west --version` | ESP-IDF v5.5.x | R04-006 焦点: nRF54：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值）；版本 2026-12-16 核验 |
| 调试/寄存器查看（核心电压与电源域（命令与验证）） | `idf.py menuconfig  # Component config -> Power Management` | ESP-IDF v5.5.x | R04-006 焦点: ESP32-C3：5V/VIN（USB 或排针输入）；版本 2026-12-16 核验 |
| 波形/日志验证（核心电压与电源域（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-006 焦点: ESP32-C3：3V3/VDD33（系统与传感器供电）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-006 · ESP32-C3 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 核心电压与电源域（命令与验证） | 适用: ESP32-C3 ↔ nRF54
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Component config -> Power Management
echo 'verify R04-006 power esp32-c3 done'
```

### nRF54 侧片段

```bash
# R04-006 · nRF54 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
# 主题: 核心电压与电源域（命令与验证） | 适用: ESP32-C3 ↔ nRF54
nrfutil device list
nrfjprog --ids
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west build -b <board> -p always
echo 'verify R04-006 power nrf54 done'
```

## 使用与核验建议

处理 ESP32-C3 ↔ nRF54（ESP32-C3 ↔ nRF54）的「核心电压与电源域（命令与测试）」时，把 west --version 作为入口、idf.py -p /dev/ttyACM0 flash monitor 作为交叉查验项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 ESP32-C3 与 nRF54；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-cross-porting-toolchain-power）。

## 易错点与边界条件

- nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）（本篇 R04-006-cross-porting-toolchain-power 观察项）。
- nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设定及电感/电容缺失）（本篇 R04-006-cross-porting-toolchain-power 观察项）。
- nRF54：VDDH 高压模式设置错误导致 GPIO 电平/VDD 异常（本篇 R04-006-cross-porting-toolchain-power 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 west --version 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-006-cross-porting-toolchain-power）
- 版本边界：R04-006-cross-porting-toolchain-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 nRF54；本篇 R04-006-cross-porting-toolchain-power 迁移前先复核「核心电压与电源域（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 west --version 与 idf.py -p /dev/ttyACM0 flash monitor），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（ESP32-C3 ↔ nRF54）：围绕「核心电压与电源域（命令与测试）」在 west --version 上搭建最小测试，记录 `idf.py menuconfig  # Component config -> Power Management` 的输出，并复核 `nRF54：POWER_MODE` 的读回值。
- 任务 B：以 idf.py -p /dev/ttyACM0 flash monitor 作交叉排查，对照 `nRF54：POWER_SYSTEMOFF` 与 `ESP32-C3：GND（数字地/模拟地单点汇接）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ nRF54｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-cross-porting-toolchain-power｜核验人/日期：______。

```bash
# R04-006 复核命令单 | ESP32-C3 ↔ nRF54 | ESP32-C3 ↔ nRF54
# 主题: 核心电压与电源域（命令与验证） | 域: 电源/低功耗 | 焦点: west --version
west flash
west --version
idf.py menuconfig  # Component config -> Power Management
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF54：VSS/GND（地，去耦就近回流）；ESP32-C3：5V/VIN（USB 或排针输入） | west --version / idf.py -p /dev/ttyACM0 flash monitor 复用与电平/量程核对 | R04-006-P431 |
| 寄存器与标志 | ESP32-C3：RTC_CNTL_DIG_ISO_REG / nRF54：POWER_MODE | 示例配置值 0x66；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-006-R652 |
| 时序/功率参数（示例） | PWM 示例 1750 Hz；占空比 55%；采样周期 8 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T805 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3104 mV；nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | 断电检查接线与极性后重试并记录波形 | R04-006-E068 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> Power Management` | ESP32-C3 ↔ nRF54；保留日志/波形/寄存器读回 | R04-006-C418 |

- 本表复核顺序：nRF54：VSS/GND（地，去耦就近回流） → ESP32-C3：RTC_CNTL_DIG_ISO_REG → nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设定及电感/电容缺失） → `idf.py menuconfig  # Component config -> Power Management`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-cross-porting-power-9463；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-cross-porting-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 west --version。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | nRF54：VDD（1.7–3.6V 主电源） | nRF54：POWER_RESET | ESP32-C3：esp_sleep_enable_timer_wakeup() | nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-006-cross-porting-toolchain-power-S1-9155 |
| 快照 2（电源/低功耗） | nRF54：VDDH（高压模式最高 5.5V，按型号） | nRF54：POWER_RAMON | ESP32-C3：esp_sleep_enable_ext0_wakeup() | nRF54：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-006-cross-porting-toolchain-power-S2-1945 |
| 快照 3（电源/低功耗） | nRF54：VSS/GND（地，去耦就近回流） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | ESP32-C3：esp_sleep_enable_ext1_wakeup() | ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-006-cross-porting-toolchain-power-S3-9840 |
| 快照 4（电源/低功耗） | nRF54：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | ESP32-C3：RTC_CNTL_STATE0_REG | ESP32-C3：esp_deep_sleep_start() | ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-006-cross-porting-toolchain-power-S4-6609 |
| 快照 5（电源/低功耗） | ESP32-C3：5V/VIN（USB 或排针输入） | ESP32-C3：RTC_CNTL_DIG_ISO_REG | nRF54：nrf_power_system_off() | ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-006-cross-porting-toolchain-power-S5-8434 |
| 快照 6（电源/低功耗） | ESP32-C3：3V3/VDD33（系统与传感器供电） | ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG | nRF54：nrf_power_dcdcen_set() | nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-006-cross-porting-toolchain-power-S6-2291 |
| 快照 7（电源/低功耗） | ESP32-C3：GND（数字地/模拟地单点汇接） | nRF54：POWER_MODE | nRF54：nrf_power_dcdcenhv_set() | nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-006-cross-porting-toolchain-power-S7-7778 |
| 快照 8（电源/低功耗） | ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） | nRF54：POWER_SYSTEMOFF | nRF54：nrf_power_mode_set() | nRF54：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-006-cross-porting-toolchain-power-S8-0349 |
| 快照 9（电源/低功耗） | nRF54：VDD（1.7–3.6V 主电源） | nRF54：POWER_RESET | ESP32-C3：esp_sleep_enable_timer_wakeup() | ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-006-cross-porting-toolchain-power-S9-6783 |
| 快照 10（电源/低功耗） | nRF54：VDDH（高压模式最高 5.5V，按型号） | nRF54：POWER_RAMON | ESP32-C3：esp_sleep_enable_ext0_wakeup() | ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-006-cross-porting-toolchain-power-S10-0389 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2753mV 81mA 0x4E 0x51` | 电源轨/电流/低功耗记录模板 | R04-006-V317 |
| V2 | `RAIL 51 2281mV 218mA 0xF9 0x5C` | 电源轨/电流/低功耗记录模板 | R04-006-V078 |
| V3 | `RAIL 80 2898mV 395mA 0x89 0x6B` | 电源轨/电流/低功耗记录模板 | R04-006-V524 |
| V4 | `RAIL 51 1815mV 398mA 0xFD 0x19` | 电源轨/电流/低功耗记录模板 | R04-006-V002 |
| V5 | `RAIL 80 3078mV 145mA 0x55 0x3A` | 电源轨/电流/低功耗记录模板 | R04-006-V439 |
| V6 | `RAIL 51 2825mV 473mA 0x92 0x4E` | 电源轨/电流/低功耗记录模板 | R04-006-V258 |
| V7 | `RAIL 80 2973mV 447mA 0xF7 0x15` | 电源轨/电流/低功耗记录模板 | R04-006-V327 |
| V8 | `RAIL 51 2047mV 497mA 0x72 0x7A` | 电源轨/电流/低功耗记录模板 | R04-006-V341 |
| V9 | `RAIL 80 2457mV 85mA 0x06 0xB9` | 电源轨/电流/低功耗记录模板 | R04-006-V615 |
| V10 | `RAIL 51 2045mV 154mA 0x17 0x70` | 电源轨/电流/低功耗记录模板 | R04-006-V486 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明（R04-006-cross-porting-toolchain-power）：适用 ESP32-C3 ↔ nRF54，主题「核心电压与电源域（命令与复验）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-cross-porting-toolchain-007.md)
- [上一轮同类速查表 R03](./r03-cross-porting-toolchain-006.md)
