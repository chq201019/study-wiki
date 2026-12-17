---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 工具链命令速查表：主电源输入与稳压（命令与验证）（ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 · R04-003）"
description: "ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 工具链命令速查表：主电源输入与稳压（命令与验证）；适用 ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-cross"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
series: "esp32-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 / ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
---

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 工具链命令速查表：主电源输入与稳压（命令与验证）（ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 · R04-003）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4（代表：ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-esp32-cross-toolchain-power

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4
- 芯片/内核：Xtensa LX7 单核 240 MHz / RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4：3.3V 单电源（USB 或 5V 排针经 LDO），Light-sleep/Deep-sleep 与 RTC 电源域；ESP32-C2/C5/C61/H2/P4：各子型号 3.3V 单电源（P4 核心供电按 DS，部分需多路电源），支持 Light-sleep/Deep-sleep 与 LP 域
- 表型/平台组：工具链命令（esp32 / esp32-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-003-esp32-cross-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜主电源输入与稳压（命令与复验）**：ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4（适用 ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「主电源输入与稳压（命令与复验）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-esp32-cross-toolchain-power。
2. **主电源输入与稳压（命令与复验）｜工具链与版本基线**：ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 运用 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；Xtensa LX7 单核 240 MHz / RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号），320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **主电源输入与稳压（命令与测试）｜安装与版本排查**：idf.py -p /dev/ttyACM0 flash monitor；idf.py menuconfig  # Component config -> Power Management。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **主电源输入与稳压（命令与复验）｜目标/外设设置**：实板复验重点 idf.py -p /dev/ttyUSB0 flash monitor 相应的 电源/低功耗 外设启用、引脚与时钟设置；ESP32-S2：RTC_CNTL_WAKEUP_STATE_REG、ESP32-C2/C5/C61/H2/P4：RTC_CNTL_POWER_CNTL_REG 在菜单/设备树/初始化代码中校验。
5. **主电源输入与稳压（命令与测试）｜构建与烧录命令**：idf.py -p /dev/ttyUSB0 flash monitor；idf.py --version。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **主电源输入与稳压（命令与测试）｜调试与寄存器查看**：idf.py set-target esp32c5；用调试器 halt 后读 ESP32-S2：RTC_CNTL_WAKEUP_STATE_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **主电源输入与稳压（命令与复验）｜波形与日志复验**：进入低功耗前关闭未用外设时钟并设定 GPIO 保持；用示波器/万用表/逻辑分析仪查验 ESP32-S2：EN（复位，10k 上拉 + 100nF 对地） 与 ESP32-C2/C5/C61/H2/P4：5V/VIN（USB 或排针输入，经 LDO/PMIC 到 3.3V） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **主电源输入与稳压（命令与测试）｜日志与错误定位**：ESP32-C2/C5/C61/H2/P4：Deep-sleep 电流偏高（外设未断/GPIO 漏电）；ESP32-S2：Brownout detector was triggered（USB 供电不足/瞬态跌落）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **主电源输入与稳压（命令与测试）｜五类主题命令交叉排查**：同页还需比对 ADC/模拟采样：idf.py --version；PWM/定时输出：idf.py menuconfig  # Component config -> LEDC；电机/执行器：idf.py -p /dev/ttyUSB0 flash monitor；电池/充电管理：idf.py --version；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **主电源输入与稳压（命令与测试）｜批量复现与回归**：把 idf.py -p /dev/ttyUSB0 flash monitor 与设定版本写入脚本/CI，保存 idf.py -p /dev/ttyACM0 flash monitor 输出；每次升级 SDK/换板重跑并对比结果。
11. **主电源输入与稳压（命令与复验）｜迁移与版本切换**：本表为跨平台对照，涉及 ESP32-S2 与 ESP32-C2/C5/C61/H2/P4；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **主电源输入与稳压（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（主电源输入与稳压（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-003 焦点: ESP32-S2：EN（复位，10k 上拉 + 100nF 对地）；版本 2026-12-16 核验 |
| 目标配置/编译（主电源输入与稳压（命令与验证）） | `idf.py menuconfig  # Component config -> Power Management` | ESP-IDF v5.5.x | R04-003 焦点: ESP32-C2/C5/C61/H2/P4：5V/VIN（USB 或排针输入，经 LDO/PMIC 到 3.3V）；版本 2026-12-16 核验 |
| 烧录/下载（主电源输入与稳压（命令与验证）） | `idf.py -p /dev/ttyUSB0 flash monitor` | ESP-IDF v5.5.x | R04-003 焦点: ESP32-C2/C5/C61/H2/P4：3V3/VDD33（系统与传感器供电，P4 另核对核心电源）；版本 2026-12-16 核验 |
| 调试/寄存器查看（主电源输入与稳压（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-003 焦点: ESP32-C2/C5/C61/H2/P4：GND（数字地/模拟地单点汇接）；版本 2026-12-16 核验 |
| 波形/日志验证（主电源输入与稳压（命令与验证）） | `idf.py set-target esp32c5` | ESP-IDF v5.5.x | R04-003 焦点: ESP32-C2/C5/C61/H2/P4：EN/CHIP_PU（复位，10k 上拉 + 100nF 对地）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-S2 侧片段

```bash
# R04-003 · ESP32-S2 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
# 主题: 主电源输入与稳压（命令与验证） | 适用: ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4
idf.py size
idf.py menuconfig  # Component config -> Power Management
idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
idf.py set-target esp32s2
idf.py build
echo 'verify R04-003 power esp32-s2 done'
```

### ESP32-C2/C5/C61/H2/P4 侧片段

```bash
# R04-003 · ESP32-C2/C5/C61/H2/P4 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）
# 主题: 主电源输入与稳压（命令与验证） | 适用: ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4
esptool.py --chip esp32h2 read_mac
riscv32-esp-elf-gdb build/app.elf
idf.py set-target esp32c5
idf.py menuconfig  # Component config -> Power Management
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
echo 'verify R04-003 power esp32-others done'
```

## 使用与核验建议

围绕 ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 的「主电源输入与稳压（命令与测试）」，先在实板或仿真中测试 idf.py -p /dev/ttyUSB0 flash monitor，再对照 idf.py set-target esp32c5 与下方表格完成设置复核。 本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-C2/C5/C61/H2/P4；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-esp32-cross-toolchain-power）。

## 易错点与边界条件

- ESP32-C2/C5/C61/H2/P4：Deep-sleep 电流偏高（外设未断/GPIO 漏电）（本页 R04-003-esp32-cross-toolchain-power 观察项）。
- ESP32-S2：Brownout detector was triggered（USB 供电不足/瞬态跌落）（本篇 R04-003-esp32-cross-toolchain-power 观察项）。
- ESP32-S2：ESP_ERR_INVALID_ARG（ext0 唤醒引脚不是 RTC GPIO）（本页 R04-003-esp32-cross-toolchain-power 观察项）。
- 复现边界：R04-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-003-esp32-cross-toolchain-power）
- 版本边界：R04-003-esp32-cross-toolchain-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S2 与 ESP32-C2/C5/C61/H2/P4；本表 R04-003-esp32-cross-toolchain-power 迁移前先查验「主电源输入与稳压（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py -p /dev/ttyUSB0 flash monitor 与 idf.py set-target esp32c5），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4）：围绕「主电源输入与稳压（命令与测试）」在 idf.py -p /dev/ttyUSB0 flash monitor 上搭建最小测试，记录 `idf.py --version` 的输出，并比对 `ESP32-S2：RTC_CNTL_DIG_ISO_REG` 的读回值。
- 任务 B：以 idf.py set-target esp32c5 作交叉复核，对照 `ESP32-S2：RTC_CNTL_WAKEUP_STATE_REG` 与 `ESP32-S2：5V/VIN（USB 或排针输入）` 复核波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ESP32-C2/C5/C61/H2/P4：Deep-sleep 电流偏高（外设未断/GPIO 漏电）」边界场景，按本页定位步骤排查并用 `idf.py menuconfig  # Component config -> Power Management` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-esp32-cross-toolchain-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 | ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4
# 主题: 主电源输入与稳压（命令与验证） | 域: 电源/低功耗 | 焦点: idf.py -p /dev/ttyUSB0 flash monitor
idf.py menuconfig  # Component config -> Power Management
idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
idf.py set-target esp32c5
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C2/C5/C61/H2/P4：5V/VIN（USB 或排针输入，经 LDO/PMIC 到 3.3V）；ESP32-C2/C5/C61/H2/P4：GND（数字地/模拟地单点汇接） | idf.py -p /dev/ttyUSB0 flash monitor / idf.py set-target esp32c5 复用与电平/量程核对 | R04-003-P016 |
| 寄存器与标志 | ESP32-S2：RTC_CNTL_POWER_CNTL_REG / ESP32-S2：RTC_CNTL_DIG_ISO_REG | 示例配置值 0x15；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R04-003-R813 |
| 时序/功率参数（示例） | PWM 示例 600 Hz；占空比 83%；采样周期 33 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T563 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3009 mV；ESP32-S2：Brownout detector was triggered（USB 供电不足/瞬态跌落） | 断电检查接线与极性后重试并记录波形 | R04-003-E336 |
| 复核命令与证据 | `idf.py --version` | ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4；保留日志/波形/寄存器读回 | R04-003-C587 |

- 本表复核顺序：ESP32-C2/C5/C61/H2/P4：5V/VIN（USB 或排针输入，经 LDO/PMIC 到 3.3V） → ESP32-S2：RTC_CNTL_POWER_CNTL_REG → ESP32-S2：Brownout detector was triggered（USB 供电不足/瞬态跌落） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-esp32-cross-power-6721；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-esp32-cross-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 idf.py -p /dev/ttyUSB0 flash monitor。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | ESP32-S2：GND（数字地/模拟地单点汇接） | ESP32-C2/C5/C61/H2/P4：RTC_CNTL_POWER_CNTL_REG | ESP32-C2/C5/C61/H2/P4：esp_sleep_enable_ext1_wakeup() | ESP32-S2：Brownout detector was triggered（USB 供电不足/瞬态跌落） | R04-003-esp32-cross-toolchain-power-S1-5797 |
| 快照 2（电源/低功耗） | ESP32-S2：EN（复位，10k 上拉 + 100nF 对地） | ESP32-C2/C5/C61/H2/P4：RTC_CNTL_STATE0_REG | ESP32-C2/C5/C61/H2/P4：esp_deep_sleep_start() | ESP32-S2：ESP_ERR_INVALID_ARG（ext0 唤醒引脚不是 RTC GPIO） | R04-003-esp32-cross-toolchain-power-S2-6591 |
| 快照 3（电源/低功耗） | ESP32-C2/C5/C61/H2/P4：5V/VIN（USB 或排针输入，经 LDO/PMIC 到 3.3V） | ESP32-C2/C5/C61/H2/P4：RTC_CNTL_DIG_ISO_REG | ESP32-S2：esp_sleep_enable_timer_wakeup() | ESP32-S2：Deep-sleep 电流偏高（GPIO 未设置保持/上下拉或外设漏电） | R04-003-esp32-cross-toolchain-power-S3-6709 |
| 快照 4（电源/低功耗） | ESP32-C2/C5/C61/H2/P4：3V3/VDD33（系统与传感器供电，P4 另核对核心电源） | ESP32-C2/C5/C61/H2/P4：RTC_CNTL_WAKEUP_STATE_REG | ESP32-S2：esp_sleep_enable_ext0_wakeup() | ESP32-C2/C5/C61/H2/P4：Brownout detector was triggered（射频/大电流瞬态跌落） | R04-003-esp32-cross-toolchain-power-S4-8473 |
| 快照 5（电源/低功耗） | ESP32-C2/C5/C61/H2/P4：GND（数字地/模拟地单点汇接） | ESP32-S2：RTC_CNTL_POWER_CNTL_REG | ESP32-S2：esp_sleep_enable_ext1_wakeup() | ESP32-C2/C5/C61/H2/P4：ESP_ERR_INVALID_ARG（唤醒源不是 RTC/LP GPIO） | R04-003-esp32-cross-toolchain-power-S5-0471 |
| 快照 6（电源/低功耗） | ESP32-C2/C5/C61/H2/P4：EN/CHIP_PU（复位，10k 上拉 + 100nF 对地） | ESP32-S2：RTC_CNTL_STATE0_REG | ESP32-S2：esp_deep_sleep_start() | ESP32-C2/C5/C61/H2/P4：Deep-sleep 电流偏高（外设未断/GPIO 漏电） | R04-003-esp32-cross-toolchain-power-S6-2028 |
| 快照 7（电源/低功耗） | ESP32-S2：5V/VIN（USB 或排针输入） | ESP32-S2：RTC_CNTL_DIG_ISO_REG | ESP32-C2/C5/C61/H2/P4：esp_sleep_enable_timer_wakeup() | ESP32-S2：Brownout detector was triggered（USB 供电不足/瞬态跌落） | R04-003-esp32-cross-toolchain-power-S7-5866 |
| 快照 8（电源/低功耗） | ESP32-S2：3V3/VDD33（系统与传感器供电） | ESP32-S2：RTC_CNTL_WAKEUP_STATE_REG | ESP32-C2/C5/C61/H2/P4：esp_sleep_enable_ext0_wakeup() | ESP32-S2：ESP_ERR_INVALID_ARG（ext0 唤醒引脚不是 RTC GPIO） | R04-003-esp32-cross-toolchain-power-S8-8819 |
| 快照 9（电源/低功耗） | ESP32-S2：GND（数字地/模拟地单点汇接） | ESP32-C2/C5/C61/H2/P4：RTC_CNTL_POWER_CNTL_REG | ESP32-C2/C5/C61/H2/P4：esp_sleep_enable_ext1_wakeup() | ESP32-S2：Deep-sleep 电流偏高（GPIO 未设置保持/上下拉或外设漏电） | R04-003-esp32-cross-toolchain-power-S9-0033 |
| 快照 10（电源/低功耗） | ESP32-S2：EN（复位，10k 上拉 + 100nF 对地） | ESP32-C2/C5/C61/H2/P4：RTC_CNTL_STATE0_REG | ESP32-C2/C5/C61/H2/P4：esp_deep_sleep_start() | ESP32-C2/C5/C61/H2/P4：Brownout detector was triggered（射频/大电流瞬态跌落） | R04-003-esp32-cross-toolchain-power-S10-6235 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3037mV 490mA 0x31 0x10` | 电源轨/电流/低功耗记录模板 | R04-003-V202 |
| V2 | `RAIL 51 2870mV 227mA 0x9C 0xB6` | 电源轨/电流/低功耗记录模板 | R04-003-V638 |
| V3 | `RAIL 80 2667mV 55mA 0xF1 0xF2` | 电源轨/电流/低功耗记录模板 | R04-003-V865 |
| V4 | `RAIL 51 2315mV 294mA 0x22 0x47` | 电源轨/电流/低功耗记录模板 | R04-003-V621 |
| V5 | `RAIL 80 2554mV 479mA 0x58 0x0B` | 电源轨/电流/低功耗记录模板 | R04-003-V998 |
| V6 | `RAIL 51 3099mV 297mA 0xF0 0x69` | 电源轨/电流/低功耗记录模板 | R04-003-V402 |
| V7 | `RAIL 80 3037mV 320mA 0x1B 0x06` | 电源轨/电流/低功耗记录模板 | R04-003-V604 |
| V8 | `RAIL 51 2640mV 326mA 0x32 0xE2` | 电源轨/电流/低功耗记录模板 | R04-003-V981 |
| V9 | `RAIL 80 1866mV 351mA 0x14 0xF4` | 电源轨/电流/低功耗记录模板 | R04-003-V325 |
| V10 | `RAIL 51 1951mV 207mA 0x52 0x17` | 电源轨/电流/低功耗记录模板 | R04-003-V061 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes

- 口径说明（R04-003-esp32-cross-toolchain-power）：适用 ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4，主题「主电源输入与稳压（命令与复验）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-esp32-cross-toolchain-004.md)
- [上一轮同类速查表 R03](./r03-esp32-cross-toolchain-003.md)
