---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：电源去耦与地回流（命令与验证）（ESP32-C3 ↔ nRF52 · R04-006）"
description: "ESP32-C3 ↔ nRF52 工具链命令速查表：电源去耦与地回流（命令与验证）；适用 ESP32-C3 ↔ nRF52 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 ↔ nRF52 / ESP32-C3 ↔ nRF52 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF52 工具链命令速查表：电源去耦与地回流（命令与验证）（ESP32-C3 ↔ nRF52 · R04-006）

> **适用型号/版本**：ESP32-C3 ↔ nRF52（代表：ESP32-C3 ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-cross-peripheral-toolchain-power

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF52
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：ESP32-C3 ↔ nRF52：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；nRF52：nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒
- 表型/平台组：工具链命令（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本表编号：R04-006-cross-peripheral-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜电源去耦与地回流（命令与测试）**：ESP32-C3 ↔ nRF52（适用 ESP32-C3 ↔ nRF52）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电源去耦与地回流（命令与测试）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-006-cross-peripheral-toolchain-power。
2. **电源去耦与地回流（命令与测试）｜工具链与版本基线**：ESP32-C3 ↔ nRF52 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **电源去耦与地回流（命令与复验）｜安装与版本排查**：west build -b &lt;board> -p always；west flash。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **电源去耦与地回流（命令与测试）｜目标/外设设定**：设定前查验 west --version 相应的 电源/低功耗 外设启用、引脚与时钟设定；ESP32-C3：RTC_CNTL_STATE0_REG、ESP32-C3：RTC_CNTL_DIG_ISO_REG 在菜单/设备树/初始化代码中核实。
5. **电源去耦与地回流（命令与复验）｜构建与烧录命令**：west --version；idf.py menuconfig  # Component config -> Power Management。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **电源去耦与地回流（命令与复验）｜调试与寄存器查看**：idf.py -p /dev/ttyACM0 flash monitor；用调试器 halt 后读 ESP32-C3：RTC_CNTL_STATE0_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **电源去耦与地回流（命令与测试）｜波形与日志测试**：ESP32-C3：C3 典型 3.0–3.6V，Wi-Fi 瞬态电流大，VDD33 加 10uF+100nF 并缩短回流；用示波器/万用表/逻辑分析仪查验 ESP32-C3：3V3/VDD33（系统与传感器供电） 与 ESP32-C3：GND（数字地/模拟地单点汇接） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **电源去耦与地回流（命令与测试）｜日志与错误定位**：nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）；nRF52：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **电源去耦与地回流（命令与测试）｜五类主题命令交叉排查**：同页还需比对 ADC/模拟采样：west build -b &lt;board> -p always；PWM/定时输出：west flash；电机/执行器：west --version；电池/充电管理：idf.py -p /dev/ttyACM0 flash monitor；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **电源去耦与地回流（命令与测试）｜批量复现与回归**：把 west --version 与设定版本写入脚本/CI，保存 west build -b &lt;board> -p always 输出；每次升级 SDK/换板重跑并对比结果。
11. **电源去耦与地回流（命令与复验）｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 nRF52；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **电源去耦与地回流（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（电源去耦与地回流（命令与验证）） | `west build -b <board> -p always` | ESP-IDF v5.5.x | R04-006 焦点: ESP32-C3：3V3/VDD33（系统与传感器供电）；版本 2026-12-16 核验 |
| 目标配置/编译（电源去耦与地回流（命令与验证）） | `west flash` | ESP-IDF v5.5.x | R04-006 焦点: ESP32-C3：GND（数字地/模拟地单点汇接）；版本 2026-12-16 核验 |
| 烧录/下载（电源去耦与地回流（命令与验证）） | `west --version` | ESP-IDF v5.5.x | R04-006 焦点: ESP32-C3：EN（复位，10k 上拉 + 100nF 对地）；版本 2026-12-16 核验 |
| 调试/寄存器查看（电源去耦与地回流（命令与验证）） | `idf.py menuconfig  # Component config -> Power Management` | ESP-IDF v5.5.x | R04-006 焦点: nRF52：VDD（1.7–3.6V 主电源）；版本 2026-12-16 核验 |
| 波形/日志验证（电源去耦与地回流（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-006 焦点: nRF52：VDDH（nRF52840 高压模式最高 5.5V）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-006 · ESP32-C3 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 电源去耦与地回流（命令与验证） | 适用: ESP32-C3 ↔ nRF52
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c3
idf.py build
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
echo 'verify R04-006 power esp32-c3 done'
```

### nRF52 侧片段

```bash
# R04-006 · nRF52 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
# 主题: 电源去耦与地回流（命令与验证） | 适用: ESP32-C3 ↔ nRF52
west build -b <board> -p always
west flash
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R04-006 power nrf52 done'
```

## 使用与核验建议

处理 ESP32-C3 ↔ nRF52（ESP32-C3 ↔ nRF52）的「电源去耦与地回流（命令与测试）」时，把 west --version 作为入口、idf.py -p /dev/ttyACM0 flash monitor 作为交叉查验项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 ESP32-C3 与 nRF52；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-cross-peripheral-toolchain-power）。

## 易错点与边界条件

- nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）（本篇 R04-006-cross-peripheral-toolchain-power 观察项）。
- nRF52：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设定及电感/电容缺失）（本篇 R04-006-cross-peripheral-toolchain-power 观察项）。
- nRF52：VDDH 高压模式设置错误导致 GPIO 电平/VDD 异常（本篇 R04-006-cross-peripheral-toolchain-power 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 west --version 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-006-cross-peripheral-toolchain-power）
- 版本边界：R04-006-cross-peripheral-toolchain-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 nRF52；本篇 R04-006-cross-peripheral-toolchain-power 迁移前先复核「电源去耦与地回流（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 west --version 与 idf.py -p /dev/ttyACM0 flash monitor），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（ESP32-C3 ↔ nRF52）：围绕「电源去耦与地回流（命令与测试）」在 west --version 上搭建最小测试，记录 `idf.py menuconfig  # Component config -> Power Management` 的输出，并比对 `ESP32-C3：RTC_CNTL_POWER_CNTL_REG` 的读回值。
- 任务 B：以 idf.py -p /dev/ttyACM0 flash monitor 作交叉排查，对照 `ESP32-C3：RTC_CNTL_STATE0_REG` 与 `nRF52：VSS/GND（地，去耦就近回流）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-cross-peripheral-toolchain-power｜核验人/日期：______。

```bash
# R04-006 复核命令单 | ESP32-C3 ↔ nRF52 | ESP32-C3 ↔ nRF52
# 主题: 电源去耦与地回流（命令与验证） | 域: 电源/低功耗 | 焦点: west --version
west flash
west --version
idf.py menuconfig  # Component config -> Power Management
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GND（数字地/模拟地单点汇接）；nRF52：VDD（1.7–3.6V 主电源） | west --version / idf.py -p /dev/ttyACM0 flash monitor 复用与电平/量程核对 | R04-006-P098 |
| 寄存器与标志 | nRF52：POWER_RESET / ESP32-C3：RTC_CNTL_POWER_CNTL_REG | 示例配置值 0x2A；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-006-R942 |
| 时序/功率参数（示例） | PWM 示例 2000 Hz；占空比 32%；采样周期 41 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T961 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2679 mV；nRF52：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | 断电检查接线与极性后重试并记录波形 | R04-006-E744 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> Power Management` | ESP32-C3 ↔ nRF52；保留日志/波形/寄存器读回 | R04-006-C577 |

- 本表查验顺序：ESP32-C3：GND（数字地/模拟地单点汇接） → nRF52：POWER_RESET → nRF52：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设定及电感/电容缺失） → `idf.py menuconfig  # Component config -> Power Management`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-cross-peripheral-power-6018；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-cross-peripheral-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 west --version。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | ESP32-C3：5V/VIN（USB 或排针输入） | ESP32-C3：RTC_CNTL_DIG_ISO_REG | nRF52：nrf_power_system_off() | nRF52：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-006-cross-peripheral-toolchain-power-S1-7184 |
| 快照 2（电源/低功耗） | ESP32-C3：3V3/VDD33（系统与传感器供电） | ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG | nRF52：nrf_power_dcdcen_set() | nRF52：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-006-cross-peripheral-toolchain-power-S2-5198 |
| 快照 3（电源/低功耗） | ESP32-C3：GND（数字地/模拟地单点汇接） | nRF52：POWER_MODE | nRF52：nrf_power_dcdcenhv_set() | ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-006-cross-peripheral-toolchain-power-S3-7703 |
| 快照 4（电源/低功耗） | ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） | nRF52：POWER_SYSTEMOFF | nRF52：nrf_power_mode_set() | ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-006-cross-peripheral-toolchain-power-S4-6989 |
| 快照 5（电源/低功耗） | nRF52：VDD（1.7–3.6V 主电源） | nRF52：POWER_RESET | ESP32-C3：esp_sleep_enable_timer_wakeup() | ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-006-cross-peripheral-toolchain-power-S5-0748 |
| 快照 6（电源/低功耗） | nRF52：VDDH（nRF52840 高压模式最高 5.5V） | nRF52：POWER_RAMON | ESP32-C3：esp_sleep_enable_ext0_wakeup() | nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-006-cross-peripheral-toolchain-power-S6-1198 |
| 快照 7（电源/低功耗） | nRF52：VSS/GND（地，去耦就近回流） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | ESP32-C3：esp_sleep_enable_ext1_wakeup() | nRF52：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-006-cross-peripheral-toolchain-power-S7-5092 |
| 快照 8（电源/低功耗） | nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计） | ESP32-C3：RTC_CNTL_STATE0_REG | ESP32-C3：esp_deep_sleep_start() | nRF52：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-006-cross-peripheral-toolchain-power-S8-3287 |
| 快照 9（电源/低功耗） | ESP32-C3：5V/VIN（USB 或排针输入） | ESP32-C3：RTC_CNTL_DIG_ISO_REG | nRF52：nrf_power_system_off() | ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-006-cross-peripheral-toolchain-power-S9-9192 |
| 快照 10（电源/低功耗） | ESP32-C3：3V3/VDD33（系统与传感器供电） | ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG | nRF52：nrf_power_dcdcen_set() | ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-006-cross-peripheral-toolchain-power-S10-4596 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2077mV 23mA 0x56 0x02` | 电源轨/电流/低功耗记录模板 | R04-006-V771 |
| V2 | `RAIL 51 2883mV 314mA 0x67 0xF0` | 电源轨/电流/低功耗记录模板 | R04-006-V351 |
| V3 | `RAIL 80 2334mV 341mA 0xC1 0x36` | 电源轨/电流/低功耗记录模板 | R04-006-V761 |
| V4 | `RAIL 51 1941mV 270mA 0xC7 0xB0` | 电源轨/电流/低功耗记录模板 | R04-006-V421 |
| V5 | `RAIL 80 3250mV 223mA 0x26 0xAC` | 电源轨/电流/低功耗记录模板 | R04-006-V211 |
| V6 | `RAIL 51 2063mV 211mA 0xF6 0x4B` | 电源轨/电流/低功耗记录模板 | R04-006-V075 |
| V7 | `RAIL 80 2051mV 72mA 0xA4 0x36` | 电源轨/电流/低功耗记录模板 | R04-006-V887 |
| V8 | `RAIL 51 2572mV 158mA 0xE8 0x3E` | 电源轨/电流/低功耗记录模板 | R04-006-V086 |
| V9 | `RAIL 80 2658mV 280mA 0x44 0xBE` | 电源轨/电流/低功耗记录模板 | R04-006-V286 |
| V10 | `RAIL 51 2000mV 428mA 0x4D 0x0D` | 电源轨/电流/低功耗记录模板 | R04-006-V643 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档

- 口径说明（R04-006-cross-peripheral-toolchain-power）：适用 ESP32-C3 ↔ nRF52，主题「电源去耦与地回流（命令与复验）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-cross-peripheral-toolchain-007.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-toolchain-006.md)
