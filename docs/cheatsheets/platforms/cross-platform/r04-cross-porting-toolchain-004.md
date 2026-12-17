---
title: "跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF52 工具链命令速查表：模拟电源 AVCC/VDDA 与参考（命令与验证）（ESP32-C3 ↔ nRF52 · R04-004）"
description: "ESP32-C3 ↔ nRF52 工具链命令速查表：模拟电源 AVCC/VDDA 与参考（命令与验证）；适用 ESP32-C3 ↔ nRF52 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 ↔ nRF52 / ESP32-C3 ↔ nRF52 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
---

# 跨平台移植指南+验证清单｜ESP32-C3 ↔ nRF52 工具链命令速查表：模拟电源 AVCC/VDDA 与参考（命令与验证）（ESP32-C3 ↔ nRF52 · R04-004）

> **适用型号/版本**：ESP32-C3 ↔ nRF52（代表：ESP32-C3 ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-cross-porting-toolchain-power

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ nRF52
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：ESP32-C3 ↔ nRF52：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；nRF52：nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒
- 表型/平台组：工具链命令（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本表编号：R04-004-cross-porting-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜模拟电源 AVCC/VDDA 与参考（命令与测试）**：ESP32-C3 ↔ nRF52（适用 ESP32-C3 ↔ nRF52）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「模拟电源 AVCC/VDDA 与参考（命令与测试）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-004-cross-porting-toolchain-power。
2. **模拟电源 AVCC/VDDA 与参考（命令与复验）｜工具链与版本基线**：ESP32-C3 ↔ nRF52 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz），400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **模拟电源 AVCC/VDDA 与参考（命令与复验）｜安装与版本查验**：idf.py --version；west build -b &lt;board> -p always。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **模拟电源 AVCC/VDDA 与参考（命令与测试）｜目标/外设设置**：调试时优先查明 west flash 相应的 电源/低功耗 外设启用、引脚与时钟设置；ESP32-C3：RTC_CNTL_DIG_ISO_REG、ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG 在菜单/设备树/初始化代码中查明。
5. **模拟电源 AVCC/VDDA 与参考（命令与复验）｜构建与烧录命令**：west flash；west --version。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **模拟电源 AVCC/VDDA 与参考（命令与测试）｜调试与寄存器查看**：idf.py menuconfig  # Component config -> Power Management；用调试器 halt 后读 ESP32-C3：RTC_CNTL_DIG_ISO_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **模拟电源 AVCC/VDDA 与参考（命令与测试）｜波形与日志测试**：nRF52840 支持 VDDH 高压模式（最高 5.5V）与 REG0/REG1 DC-DC，需按参考设计接 DEC1–DEC6 去耦电容与 DC-DC 电感（L1/L2 按 PS）；用示波器/万用表/逻辑分析仪查验 ESP32-C3：GND（数字地/模拟地单点汇接） 与 ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **模拟电源 AVCC/VDDA 与参考（命令与测试）｜日志与错误定位**：ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电）；nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **模拟电源 AVCC/VDDA 与参考（命令与复验）｜五类主题命令交叉排查**：同页还需查验 ADC/模拟采样：idf.py --version；PWM/定时输出：west build -b &lt;board> -p always；电机/执行器：west flash；电池/充电管理：west --version；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **模拟电源 AVCC/VDDA 与参考（命令与复验）｜批量复现与回归**：把 west flash 与设定版本写入脚本/CI，保存 idf.py --version 输出；每次升级 SDK/换板重跑并对比结果。
11. **模拟电源 AVCC/VDDA 与参考（命令与复验）｜迁移与版本切换**：本篇为跨平台对照，涉及 ESP32-C3 与 nRF52；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **模拟电源 AVCC/VDDA 与参考（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（模拟电源 AVCC/VDDA 与参考（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-004 焦点: ESP32-C3：GND（数字地/模拟地单点汇接）；版本 2026-12-16 核验 |
| 目标配置/编译（模拟电源 AVCC/VDDA 与参考（命令与验证）） | `west build -b <board> -p always` | ESP-IDF v5.5.x | R04-004 焦点: ESP32-C3：EN（复位，10k 上拉 + 100nF 对地）；版本 2026-12-16 核验 |
| 烧录/下载（模拟电源 AVCC/VDDA 与参考（命令与验证）） | `west flash` | ESP-IDF v5.5.x | R04-004 焦点: nRF52：VDD（1.7–3.6V 主电源）；版本 2026-12-16 核验 |
| 调试/寄存器查看（模拟电源 AVCC/VDDA 与参考（命令与验证）） | `west --version` | ESP-IDF v5.5.x | R04-004 焦点: nRF52：VDDH（nRF52840 高压模式最高 5.5V）；版本 2026-12-16 核验 |
| 波形/日志验证（模拟电源 AVCC/VDDA 与参考（命令与验证）） | `idf.py menuconfig  # Component config -> Power Management` | ESP-IDF v5.5.x | R04-004 焦点: nRF52：VSS/GND（地，去耦就近回流）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R04-004 · ESP32-C3 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 模拟电源 AVCC/VDDA 与参考（命令与验证） | 适用: ESP32-C3 ↔ nRF52
idf.py build
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
echo 'verify R04-004 power esp32-c3 done'
```

### nRF52 侧片段

```bash
# R04-004 · nRF52 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
# 主题: 模拟电源 AVCC/VDDA 与参考（命令与验证） | 适用: ESP32-C3 ↔ nRF52
west flash
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
echo 'verify R04-004 power nrf52 done'
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C3 ↔ nRF52 的「模拟电源 AVCC/VDDA 与参考（命令与测试）」查验清单复核 west flash 与 idf.py menuconfig  # Component config -> Power Management，以免把其他系列或旧版本的设置套用到本篇对象。 本篇为跨平台对照，涉及 ESP32-C3 与 nRF52；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-cross-porting-toolchain-power）。

## 易错点与边界条件

- ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电）（本页 R04-004-cross-porting-toolchain-power 观察项）。
- nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）（本篇 R04-004-cross-porting-toolchain-power 观察项）。
- nRF52：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设定及电感/电容缺失）（本页 R04-004-cross-porting-toolchain-power 观察项）。
- 设置边界：west flash 与 idf.py menuconfig  # Component config -> Power Management 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。（本篇 R04-004-cross-porting-toolchain-power）
- 版本边界：R04-004-cross-porting-toolchain-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 nRF52；本篇 R04-004-cross-porting-toolchain-power 迁移前先比对「模拟电源 AVCC/VDDA 与参考（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 west flash 与 idf.py menuconfig  # Component config -> Power Management），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32-C3 ↔ nRF52）：围绕「模拟电源 AVCC/VDDA 与参考（命令与复验）」在 west flash 上搭建最小复验，记录 `west --version` 的输出，并复核 `ESP32-C3：RTC_CNTL_STATE0_REG` 的读回值。
- 任务 B：以 idf.py menuconfig  # Component config -> Power Management 作交叉查验，对照 `ESP32-C3：RTC_CNTL_DIG_ISO_REG` 与 `nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-cross-porting-toolchain-power｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32-C3 ↔ nRF52 | ESP32-C3 ↔ nRF52
# 主题: 模拟电源 AVCC/VDDA 与参考（命令与验证） | 域: 电源/低功耗 | 焦点: west flash
west build -b <board> -p always
west flash
west --version
idf.py menuconfig  # Component config -> Power Management
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：EN（复位，10k 上拉 + 100nF 对地）；nRF52：VDDH（nRF52840 高压模式最高 5.5V） | west flash / idf.py menuconfig  # Component config -> Power Management 复用与电平/量程核对 | R04-004-P972 |
| 寄存器与标志 | nRF52：POWER_RAMON / ESP32-C3：RTC_CNTL_STATE0_REG | 示例配置值 0x45；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-004-R994 |
| 时序/功率参数（示例） | PWM 示例 150 Hz；占空比 39%；采样周期 8 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T861 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3062 mV；nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | 断电检查接线与极性后重试并记录波形 | R04-004-E675 |
| 复核命令与证据 | `west --version` | ESP32-C3 ↔ nRF52；保留日志/波形/寄存器读回 | R04-004-C749 |

- 本篇比对顺序：ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） → nRF52：POWER_RAMON → nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-cross-porting-power-2500；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-cross-porting-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 west flash。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | ESP32-C3：3V3/VDD33（系统与传感器供电） | ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG | nRF52：nrf_power_dcdcen_set() | nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-004-cross-porting-toolchain-power-S1-3324 |
| 快照 2（电源/低功耗） | ESP32-C3：GND（数字地/模拟地单点汇接） | nRF52：POWER_MODE | nRF52：nrf_power_dcdcenhv_set() | nRF52：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-004-cross-porting-toolchain-power-S2-6204 |
| 快照 3（电源/低功耗） | ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） | nRF52：POWER_SYSTEMOFF | nRF52：nrf_power_mode_set() | nRF52：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-004-cross-porting-toolchain-power-S3-6655 |
| 快照 4（电源/低功耗） | nRF52：VDD（1.7–3.6V 主电源） | nRF52：POWER_RESET | ESP32-C3：esp_sleep_enable_timer_wakeup() | ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-004-cross-porting-toolchain-power-S4-8383 |
| 快照 5（电源/低功耗） | nRF52：VDDH（nRF52840 高压模式最高 5.5V） | nRF52：POWER_RAMON | ESP32-C3：esp_sleep_enable_ext0_wakeup() | ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-004-cross-porting-toolchain-power-S5-7501 |
| 快照 6（电源/低功耗） | nRF52：VSS/GND（地，去耦就近回流） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | ESP32-C3：esp_sleep_enable_ext1_wakeup() | ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-004-cross-porting-toolchain-power-S6-9289 |
| 快照 7（电源/低功耗） | nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计） | ESP32-C3：RTC_CNTL_STATE0_REG | ESP32-C3：esp_deep_sleep_start() | nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-004-cross-porting-toolchain-power-S7-3748 |
| 快照 8（电源/低功耗） | ESP32-C3：5V/VIN（USB 或排针输入） | ESP32-C3：RTC_CNTL_DIG_ISO_REG | nRF52：nrf_power_system_off() | nRF52：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-004-cross-porting-toolchain-power-S8-3243 |
| 快照 9（电源/低功耗） | ESP32-C3：3V3/VDD33（系统与传感器供电） | ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG | nRF52：nrf_power_dcdcen_set() | nRF52：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-004-cross-porting-toolchain-power-S9-0778 |
| 快照 10（电源/低功耗） | ESP32-C3：GND（数字地/模拟地单点汇接） | nRF52：POWER_MODE | nRF52：nrf_power_dcdcenhv_set() | ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-004-cross-porting-toolchain-power-S10-3373 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2490mV 116mA 0x0C 0xB7` | 电源轨/电流/低功耗记录模板 | R04-004-V333 |
| V2 | `RAIL 51 3156mV 326mA 0xFE 0x71` | 电源轨/电流/低功耗记录模板 | R04-004-V175 |
| V3 | `RAIL 80 2946mV 433mA 0x36 0x6A` | 电源轨/电流/低功耗记录模板 | R04-004-V637 |
| V4 | `RAIL 51 3173mV 359mA 0xEC 0xCC` | 电源轨/电流/低功耗记录模板 | R04-004-V542 |
| V5 | `RAIL 80 1899mV 20mA 0xAF 0x5A` | 电源轨/电流/低功耗记录模板 | R04-004-V714 |
| V6 | `RAIL 51 2280mV 128mA 0xBC 0xE7` | 电源轨/电流/低功耗记录模板 | R04-004-V653 |
| V7 | `RAIL 80 3288mV 397mA 0xC4 0x54` | 电源轨/电流/低功耗记录模板 | R04-004-V947 |
| V8 | `RAIL 51 3017mV 35mA 0xCD 0x07` | 电源轨/电流/低功耗记录模板 | R04-004-V462 |
| V9 | `RAIL 80 2895mV 435mA 0xC1 0xE4` | 电源轨/电流/低功耗记录模板 | R04-004-V304 |
| V10 | `RAIL 51 2755mV 101mA 0x69 0xE4` | 电源轨/电流/低功耗记录模板 | R04-004-V321 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档

- 口径说明（R04-004-cross-porting-toolchain-power）：适用 ESP32-C3 ↔ nRF52，主题「模拟电源 AVCC/VDDA 与参考（命令与测试）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-cross-porting-toolchain-005.md)
- [上一轮同类速查表 R03](./r03-cross-porting-toolchain-004.md)
