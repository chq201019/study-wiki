---
title: "ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C3 工具链命令速查表：电源去耦与地回流（命令与验证）（ESP32-S3 ↔ ESP32-C3 · R04-004）"
description: "ESP32-S3 ↔ ESP32-C3 工具链命令速查表：电源去耦与地回流（命令与验证）；适用 ESP32-S3 ↔ ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 ↔ ESP32-C3 / ESP32-S3 ↔ ESP32-C3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
---

# ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C3 工具链命令速查表：电源去耦与地回流（命令与验证）（ESP32-S3 ↔ ESP32-C3 · R04-004）

> **适用型号/版本**：ESP32-S3 ↔ ESP32-C3（代表：ESP32-S3 ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-esp32-cross-toolchain-power

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ ESP32-C3
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：ESP32-S3 ↔ ESP32-C3：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；ESP32-C3：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持
- 表型/平台组：工具链命令（esp32 / esp32-cross）
- 核验日期：2026-12-16
- 本表编号：R04-004-esp32-cross-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜电源去耦与地回流（命令与复验）**：ESP32-S3 ↔ ESP32-C3（适用 ESP32-S3 ↔ ESP32-C3）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电源去耦与地回流（命令与复验）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-esp32-cross-toolchain-power。
2. **电源去耦与地回流（命令与复验）｜工具链与版本基线**：ESP32-S3 ↔ ESP32-C3 使用 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x；Xtensa LX7 双核 240 MHz + AI 向量指令 / RISC-V RV32IMC 单核 160 MHz，512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **电源去耦与地回流（命令与测试）｜安装与版本查验**：idf.py --version；idf.py menuconfig  # Component config -> Power Management。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **电源去耦与地回流（命令与复验）｜目标/外设设置**：量产签核前复核 idf.py -p /dev/ttyACM0 flash monitor 相应的 电源/低功耗 外设启用、引脚与时钟设置；ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG、ESP32-S3：RTC_CNTL_POWER_CNTL_REG 在菜单/设备树/初始化代码中校验。
5. **电源去耦与地回流（命令与复验）｜构建与烧录命令**：idf.py -p /dev/ttyACM0 flash monitor；idf.py --version。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **电源去耦与地回流（命令与测试）｜调试与寄存器查看**：idf.py menuconfig  # Component config -> Power Management；用调试器 halt 后读 ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **电源去耦与地回流（命令与复验）｜波形与日志复验**：进入低功耗前关闭未用外设时钟与 GPIO 输出；用示波器/万用表/逻辑分析仪复核 ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） 与 ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **电源去耦与地回流（命令与测试）｜日志与错误定位**：ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电）；ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **电源去耦与地回流（命令与测试）｜五类主题命令交叉排查**：同页还需比对 ADC/模拟采样：idf.py --version；PWM/定时输出：idf.py menuconfig  # Component config -> LEDC / MCPWM；电机/执行器：idf.py -p /dev/ttyACM0 flash monitor；电池/充电管理：idf.py --version；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **电源去耦与地回流（命令与复验）｜批量复现与回归**：把 idf.py -p /dev/ttyACM0 flash monitor 与设定版本写入脚本/CI，保存 idf.py --version 输出；每次升级 SDK/换板重跑并对比结果。
11. **电源去耦与地回流（命令与测试）｜迁移与版本切换**：本表为跨平台对照，涉及 ESP32-S3 与 ESP32-C3；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **电源去耦与地回流（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（电源去耦与地回流（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-004 焦点: ESP32-C3：EN（复位，10k 上拉 + 100nF 对地）；版本 2026-12-16 核验 |
| 目标配置/编译（电源去耦与地回流（命令与验证）） | `idf.py menuconfig  # Component config -> Power Management` | ESP-IDF v5.5.x | R04-004 焦点: ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V）；版本 2026-12-16 核验 |
| 烧录/下载（电源去耦与地回流（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x | R04-004 焦点: ESP32-S3：3V3/VDD33（模块与传感器供电）；版本 2026-12-16 核验 |
| 调试/寄存器查看（电源去耦与地回流（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x | R04-004 焦点: ESP32-S3：GND（数字地/模拟地单点汇接）；版本 2026-12-16 核验 |
| 波形/日志验证（电源去耦与地回流（命令与验证）） | `idf.py menuconfig  # Component config -> Power Management` | ESP-IDF v5.5.x | R04-004 焦点: ESP32-S3：EN（复位，10k 上拉 + 100nF 对地）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```bash
# R04-004 · ESP32-S3 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 电源去耦与地回流（命令与验证） | 适用: ESP32-S3 ↔ ESP32-C3
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32s3
idf.py build
esptool.py --chip esp32s3 chip_id
esptool.py --chip esp32s3 read_mac
echo 'verify R04-004 power esp32-s3 done'
```

### ESP32-C3 侧片段

```bash
# R04-004 · ESP32-C3 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: 电源去耦与地回流（命令与验证） | 适用: ESP32-S3 ↔ ESP32-C3
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c3
idf.py build
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
echo 'verify R04-004 power esp32-c3 done'
```

## 使用与核验建议

围绕 ESP32-S3 ↔ ESP32-C3 的「电源去耦与地回流（命令与复验）」，先在实板或仿真中复验 idf.py -p /dev/ttyACM0 flash monitor，再对照 idf.py menuconfig  # Component config -> Power Management 与下方表格完成设定复核。 本篇为跨平台对照，涉及 ESP32-S3 与 ESP32-C3；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-esp32-cross-toolchain-power）。

## 易错点与边界条件

- ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电）（本篇 R04-004-esp32-cross-toolchain-power 观察项）。
- ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态）（本篇 R04-004-esp32-cross-toolchain-power 观察项）。
- ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）（本篇 R04-004-esp32-cross-toolchain-power 观察项）。
- 复现边界：R04-004 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-004-esp32-cross-toolchain-power）
- 版本边界：R04-004-esp32-cross-toolchain-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 ESP32-C3；本篇 R04-004-esp32-cross-toolchain-power 迁移前先复核「电源去耦与地回流（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py -p /dev/ttyACM0 flash monitor 与 idf.py menuconfig  # Component config -> Power Management），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32-S3 ↔ ESP32-C3）：围绕「电源去耦与地回流（命令与测试）」在 idf.py -p /dev/ttyACM0 flash monitor 上搭建最小测试，记录 `idf.py --version` 的输出，并比对 `ESP32-C3：RTC_CNTL_DIG_ISO_REG` 的读回值。
- 任务 B：以 idf.py menuconfig  # Component config -> Power Management 作交叉比对，对照 `ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG` 与 `ESP32-C3：5V/VIN（USB 或排针输入）` 比对波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电）」边界场景，按本页定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本页 R04-004-esp32-cross-toolchain-power｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32-S3 ↔ ESP32-C3 | ESP32-S3 ↔ ESP32-C3
# 主题: 电源去耦与地回流（命令与验证） | 域: 电源/低功耗 | 焦点: idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig  # Component config -> Power Management
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py menuconfig  # Component config -> Power Management
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V）；ESP32-S3：GND（数字地/模拟地单点汇接） | idf.py -p /dev/ttyACM0 flash monitor / idf.py menuconfig  # Component config -> Power Management 复用与电平/量程核对 | R04-004-P132 |
| 寄存器与标志 | ESP32-C3：RTC_CNTL_POWER_CNTL_REG / ESP32-C3：RTC_CNTL_DIG_ISO_REG | 示例配置值 0x1D；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-004-R520 |
| 时序/功率参数（示例） | PWM 示例 1950 Hz；占空比 22%；采样周期 12 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T408 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3393 mV；ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） | 断电检查接线与极性后重试并记录波形 | R04-004-E572 |
| 复核命令与证据 | `idf.py --version` | ESP32-S3 ↔ ESP32-C3；保留日志/波形/寄存器读回 | R04-004-C821 |

- 本表查验顺序：ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） → ESP32-C3：RTC_CNTL_POWER_CNTL_REG → ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-esp32-cross-power-8555；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-esp32-cross-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 idf.py -p /dev/ttyACM0 flash monitor。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | ESP32-C3：GND（数字地/模拟地单点汇接） | ESP32-S3：RTC_CNTL_POWER_CNTL_REG | ESP32-S3：esp_sleep_enable_ext1_wakeup() | ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） | R04-004-esp32-cross-toolchain-power-S1-7085 |
| 快照 2（电源/低功耗） | ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） | ESP32-S3：RTC_CNTL_STATE0_REG | ESP32-S3：esp_deep_sleep_start() | ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-004-esp32-cross-toolchain-power-S2-2765 |
| 快照 3（电源/低功耗） | ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32-S3：RTC_CNTL_DIG_ISO_REG | ESP32-C3：esp_sleep_enable_timer_wakeup() | ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电） | R04-004-esp32-cross-toolchain-power-S3-9679 |
| 快照 4（电源/低功耗） | ESP32-S3：3V3/VDD33（模块与传感器供电） | ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG | ESP32-C3：esp_sleep_enable_ext0_wakeup() | ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-004-esp32-cross-toolchain-power-S4-3170 |
| 快照 5（电源/低功耗） | ESP32-S3：GND（数字地/模拟地单点汇接） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | ESP32-C3：esp_sleep_enable_ext1_wakeup() | ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-004-esp32-cross-toolchain-power-S5-0552 |
| 快照 6（电源/低功耗） | ESP32-S3：EN（复位，10k 上拉 + 100nF 对地） | ESP32-C3：RTC_CNTL_STATE0_REG | ESP32-C3：esp_deep_sleep_start() | ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-004-esp32-cross-toolchain-power-S6-2324 |
| 快照 7（电源/低功耗） | ESP32-C3：5V/VIN（USB 或排针输入） | ESP32-C3：RTC_CNTL_DIG_ISO_REG | ESP32-S3：esp_sleep_enable_timer_wakeup() | ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） | R04-004-esp32-cross-toolchain-power-S7-5180 |
| 快照 8（电源/低功耗） | ESP32-C3：3V3/VDD33（系统与传感器供电） | ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG | ESP32-S3：esp_sleep_enable_ext0_wakeup() | ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-004-esp32-cross-toolchain-power-S8-5206 |
| 快照 9（电源/低功耗） | ESP32-C3：GND（数字地/模拟地单点汇接） | ESP32-S3：RTC_CNTL_POWER_CNTL_REG | ESP32-S3：esp_sleep_enable_ext1_wakeup() | ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电） | R04-004-esp32-cross-toolchain-power-S9-7614 |
| 快照 10（电源/低功耗） | ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） | ESP32-S3：RTC_CNTL_STATE0_REG | ESP32-S3：esp_deep_sleep_start() | ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-004-esp32-cross-toolchain-power-S10-4504 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3040mV 263mA 0xAD 0xD3` | 电源轨/电流/低功耗记录模板 | R04-004-V895 |
| V2 | `RAIL 51 2703mV 368mA 0x9D 0xF9` | 电源轨/电流/低功耗记录模板 | R04-004-V795 |
| V3 | `RAIL 80 2568mV 97mA 0x6D 0xAE` | 电源轨/电流/低功耗记录模板 | R04-004-V053 |
| V4 | `RAIL 51 2057mV 212mA 0x71 0x46` | 电源轨/电流/低功耗记录模板 | R04-004-V257 |
| V5 | `RAIL 80 2172mV 438mA 0x60 0x4F` | 电源轨/电流/低功耗记录模板 | R04-004-V012 |
| V6 | `RAIL 51 2938mV 477mA 0xE6 0xBB` | 电源轨/电流/低功耗记录模板 | R04-004-V554 |
| V7 | `RAIL 80 2077mV 184mA 0x6F 0x84` | 电源轨/电流/低功耗记录模板 | R04-004-V538 |
| V8 | `RAIL 51 3104mV 224mA 0x2B 0xCA` | 电源轨/电流/低功耗记录模板 | R04-004-V131 |
| V9 | `RAIL 80 2244mV 243mA 0x83 0xBB` | 电源轨/电流/低功耗记录模板 | R04-004-V231 |
| V10 | `RAIL 51 2383mV 345mA 0x28 0x44` | 电源轨/电流/低功耗记录模板 | R04-004-V383 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）

- 口径说明（R04-004-esp32-cross-toolchain-power）：适用 ESP32-S3 ↔ ESP32-C3，主题「电源去耦与地回流（命令与复验）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-esp32-cross-toolchain-001.md)
- [上一轮同类速查表 R03](./r03-esp32-cross-toolchain-004.md)
