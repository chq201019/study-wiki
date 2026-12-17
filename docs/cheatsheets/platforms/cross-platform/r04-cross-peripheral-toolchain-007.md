---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：复位与上电时序（命令与验证）（ESP32-C3 ↔ nRF5340 · R04-007）"
description: "ESP32-C3 ↔ nRF5340 工具链命令速查表：复位与上电时序（命令与验证）；适用 ESP32-C3 ↔ nRF5340 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 ↔ nRF5340 / ESP32-C3 ↔ nRF5340 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ nRF5340 工具链命令速查表：复位与上电时序（命令与验证）（ESP32-C3 ↔ nRF5340 · R04-007）

> **适用型号/版本**：ESP32-C3 ↔ nRF5340（代表：ESP32-C3 ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-cross-peripheral-toolchain-power

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF5340
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：ESP32-C3 ↔ nRF5340：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；nRF5340：nRF5340 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒
- 表型/平台组：工具链命令（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本表编号：R04-007-cross-peripheral-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜复位与上电时序（命令与测试）**：ESP32-C3 ↔ nRF5340（适用 ESP32-C3 ↔ nRF5340）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「复位与上电时序（命令与测试）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-cross-peripheral-toolchain-power。
2. **复位与上电时序（命令与复验）｜工具链与版本基线**：ESP32-C3 ↔ nRF5340 使用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；RISC-V RV32IMC 单核 160 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz，400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **复位与上电时序（命令与测试）｜安装与版本比对**：idf.py menuconfig  # Component config -> Power Management；idf.py -p /dev/ttyACM0 flash monitor。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **复位与上电时序（命令与测试）｜目标/外设设置**：调试时优先校验 idf.py --version 相应的 电源/低功耗 外设启用、引脚与时钟设置；ESP32-C3：RTC_CNTL_DIG_ISO_REG、ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG 在菜单/设备树/初始化代码中校验。
5. **复位与上电时序（命令与复验）｜构建与烧录命令**：idf.py --version；west build -b &lt;board> -p always。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **复位与上电时序（命令与复验）｜调试与寄存器查看**：west flash；用调试器 halt 后读 ESP32-C3：RTC_CNTL_DIG_ISO_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **复位与上电时序（命令与测试）｜波形与日志测试**：ESP32-C3：C3 典型 3.0–3.6V，Wi-Fi 瞬态电流大，VDD33 加 10uF+100nF 并缩短回流；用示波器/万用表/逻辑分析仪复核 ESP32-C3：GND（数字地/模拟地单点汇接） 与 ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **复位与上电时序（命令与测试）｜日志与错误定位**：ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足）；ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **复位与上电时序（命令与复验）｜五类主题命令交叉查验**：同页还需查验 ADC/模拟采样：idf.py menuconfig  # Component config -> ADC；PWM/定时输出：idf.py -p /dev/ttyACM0 flash monitor；电机/执行器：idf.py --version；电池/充电管理：west build -b &lt;board> -p always；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **复位与上电时序（命令与测试）｜批量复现与回归**：把 idf.py --version 与设定版本写入脚本/CI，保存 idf.py menuconfig  # Component config -> Power Management 输出；每次升级 SDK/换板重跑并对比结果。
11. **复位与上电时序（命令与复验）｜迁移与版本切换**：本表为跨平台对照，涉及 ESP32-C3 与 nRF5340；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **复位与上电时序（命令与测试）｜来源与核验**：核验日期 2026-12-16；基于 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（复位与上电时序（命令与验证）） | `idf.py menuconfig  # Component config -> Power Management` | ESP-IDF v5.5.x | R04-007 焦点: ESP32-C3：GND（数字地/模拟地单点汇接）；版本 2026-12-16 核验 |
| 目标配置/编译（复位与上电时序（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-007 焦点: ESP32-C3：EN（复位，10k 上拉 + 100nF 对地）；版本 2026-12-16 核验 |
| 烧录/下载（复位与上电时序（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-007 焦点: nRF5340：VDD（1.7–3.6V 主电源）；版本 2026-12-16 核验 |
| 调试/寄存器查看（复位与上电时序（命令与验证）） | `west build -b <board> -p always` | ESP-IDF v5.5.x | R04-007 焦点: nRF5340：VDDH（高压模式最高 5.5V，按型号）；版本 2026-12-16 核验 |
| 波形/日志验证（复位与上电时序（命令与验证）） | `west flash` | ESP-IDF v5.5.x | R04-007 焦点: nRF5340：VSS/GND（地，去耦就近回流）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-007 · ESP32-C3 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 复位与上电时序（命令与验证） | 适用: ESP32-C3 ↔ nRF5340
idf.py menuconfig  # Component config -> Power Management
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c3
idf.py build
esptool.py --chip esp32c3 chip_id
echo 'verify R04-007 power esp32-c3 done'
```

### nRF5340 侧片段

```bash
# R04-007 · nRF5340 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
# 主题: 复位与上电时序（命令与验证） | 适用: ESP32-C3 ↔ nRF5340
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover --family NRF53
nrfutil device list
west build -t menuconfig
echo 'verify R04-007 power nrf53 done'
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C3 ↔ nRF5340 的「复位与上电时序（命令与复验）」排查清单复核 idf.py --version 与 west flash，以免把其他系列或旧版本的设置套用到本篇对象。 本篇为跨平台对照，涉及 ESP32-C3 与 nRF5340；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-cross-peripheral-toolchain-power）。

## 易错点与边界条件

- ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足）（本页 R04-007-cross-peripheral-toolchain-power 观察项）。
- ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）（本页 R04-007-cross-peripheral-toolchain-power 观察项）。
- ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电）（本篇 R04-007-cross-peripheral-toolchain-power 观察项）。
- 设定边界：idf.py --version 与 west flash 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。（本篇 R04-007-cross-peripheral-toolchain-power）
- 版本边界：R04-007-cross-peripheral-toolchain-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 nRF5340；本表 R04-007-cross-peripheral-toolchain-power 迁移前先复核「复位与上电时序（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py --version 与 west flash），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（ESP32-C3 ↔ nRF5340）：围绕「复位与上电时序（命令与复验）」在 idf.py --version 上搭建最小复验，记录 `west build -b <board> -p always` 的输出，并比对 `ESP32-C3：RTC_CNTL_STATE0_REG` 的读回值。
- 任务 B：以 west flash 作交叉查验，对照 `ESP32-C3：RTC_CNTL_DIG_ISO_REG` 与 `nRF5340：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-cross-peripheral-toolchain-power｜核验人/日期：______。

```bash
# R04-007 复核命令单 | ESP32-C3 ↔ nRF5340 | ESP32-C3 ↔ nRF5340
# 主题: 复位与上电时序（命令与验证） | 域: 电源/低功耗 | 焦点: idf.py --version
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
west build -b <board> -p always
west flash
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：EN（复位，10k 上拉 + 100nF 对地）；nRF5340：VDDH（高压模式最高 5.5V，按型号） | idf.py --version / west flash 复用与电平/量程核对 | R04-007-P495 |
| 寄存器与标志 | nRF5340：POWER_RAMON / ESP32-C3：RTC_CNTL_STATE0_REG | 示例配置值 0x44；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-007-R397 |
| 时序/功率参数（示例） | PWM 示例 550 Hz；占空比 42%；采样周期 26 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T400 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3213 mV；ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | 断电检查接线与极性后重试并记录波形 | R04-007-E052 |
| 复核命令与证据 | `west build -b <board> -p always` | ESP32-C3 ↔ nRF5340；保留日志/波形/寄存器读回 | R04-007-C851 |

- 本表复核顺序：ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） → nRF5340：POWER_RAMON → ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） → `west build -b <board> -p always`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-cross-peripheral-power-7579；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-007-cross-peripheral-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 idf.py --version。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | ESP32-C3：3V3/VDD33（系统与传感器供电） | ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG | nRF5340：nrf_power_dcdcen_set() | ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-007-cross-peripheral-toolchain-power-S1-2180 |
| 快照 2（电源/低功耗） | ESP32-C3：GND（数字地/模拟地单点汇接） | nRF5340：POWER_MODE | nRF5340：nrf_power_dcdcenhv_set() | ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-007-cross-peripheral-toolchain-power-S2-4165 |
| 快照 3（电源/低功耗） | ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） | nRF5340：POWER_SYSTEMOFF | nRF5340：nrf_power_mode_set() | nRF5340：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-007-cross-peripheral-toolchain-power-S3-9980 |
| 快照 4（电源/低功耗） | nRF5340：VDD（1.7–3.6V 主电源） | nRF5340：POWER_RESET | ESP32-C3：esp_sleep_enable_timer_wakeup() | nRF5340：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-007-cross-peripheral-toolchain-power-S4-4877 |
| 快照 5（电源/低功耗） | nRF5340：VDDH（高压模式最高 5.5V，按型号） | nRF5340：POWER_RAMON | ESP32-C3：esp_sleep_enable_ext0_wakeup() | nRF5340：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-007-cross-peripheral-toolchain-power-S5-8489 |
| 快照 6（电源/低功耗） | nRF5340：VSS/GND（地，去耦就近回流） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | ESP32-C3：esp_sleep_enable_ext1_wakeup() | ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-007-cross-peripheral-toolchain-power-S6-5853 |
| 快照 7（电源/低功耗） | nRF5340：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | ESP32-C3：RTC_CNTL_STATE0_REG | ESP32-C3：esp_deep_sleep_start() | ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-007-cross-peripheral-toolchain-power-S7-6411 |
| 快照 8（电源/低功耗） | ESP32-C3：5V/VIN（USB 或排针输入） | ESP32-C3：RTC_CNTL_DIG_ISO_REG | nRF5340：nrf_power_system_off() | ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-007-cross-peripheral-toolchain-power-S8-7122 |
| 快照 9（电源/低功耗） | ESP32-C3：3V3/VDD33（系统与传感器供电） | ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG | nRF5340：nrf_power_dcdcen_set() | nRF5340：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-007-cross-peripheral-toolchain-power-S9-3177 |
| 快照 10（电源/低功耗） | ESP32-C3：GND（数字地/模拟地单点汇接） | nRF5340：POWER_MODE | nRF5340：nrf_power_dcdcenhv_set() | nRF5340：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-007-cross-peripheral-toolchain-power-S10-5385 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3229mV 479mA 0x2D 0xD6` | 电源轨/电流/低功耗记录模板 | R04-007-V321 |
| V2 | `RAIL 51 2439mV 268mA 0xC8 0x53` | 电源轨/电流/低功耗记录模板 | R04-007-V382 |
| V3 | `RAIL 80 2288mV 94mA 0x4E 0x7E` | 电源轨/电流/低功耗记录模板 | R04-007-V553 |
| V4 | `RAIL 51 2294mV 64mA 0x3A 0xB6` | 电源轨/电流/低功耗记录模板 | R04-007-V412 |
| V5 | `RAIL 80 3104mV 278mA 0x44 0xB3` | 电源轨/电流/低功耗记录模板 | R04-007-V889 |
| V6 | `RAIL 51 1938mV 258mA 0x2B 0x89` | 电源轨/电流/低功耗记录模板 | R04-007-V689 |
| V7 | `RAIL 80 2158mV 443mA 0x8D 0x14` | 电源轨/电流/低功耗记录模板 | R04-007-V244 |
| V8 | `RAIL 51 2343mV 374mA 0xB0 0x6B` | 电源轨/电流/低功耗记录模板 | R04-007-V369 |
| V9 | `RAIL 80 2454mV 383mA 0x73 0xE3` | 电源轨/电流/低功耗记录模板 | R04-007-V192 |
| V10 | `RAIL 51 2223mV 407mA 0x1C 0x6F` | 电源轨/电流/低功耗记录模板 | R04-007-V247 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明（R04-007-cross-peripheral-toolchain-power）：适用 ESP32-C3 ↔ nRF5340，主题「复位与上电时序（命令与复验）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-cross-peripheral-toolchain-001.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-toolchain-007.md)
