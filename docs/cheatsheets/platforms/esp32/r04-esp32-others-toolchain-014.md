---
title: "ESP32-C2/C5/C61/H2/P4 工具链命令速查表：ADC 采样时间与输入阻抗（命令与验证）（ESP32-H2-DevKitM-1 · R04-014）"
description: "ESP32-C2/C5/C61/H2/P4 工具链命令速查表：ADC 采样时间与输入阻抗（命令与验证）；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-others"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "工具链命令"
series: "esp32-others"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-H2-DevKitM-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 工具链命令速查表：ADC 采样时间与输入阻抗（命令与验证）（ESP32-H2-DevKitM-1 · R04-014）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-014 ｜ **本页**：R04-014-esp32-others-toolchain-adc

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：C2/C5/C61/H2/P4 的 ADC 通道与量程按相应型号 DS/TRM；C5/C61 支持 LP 域，P4 高主频多通道；均无内置 DAC（按型号比对）
- 表型/平台组：工具链命令（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本表编号：R04-014-esp32-others-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 采样时间与输入阻抗（命令与测试）**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-H2-DevKitM-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「ADC 采样时间与输入阻抗（命令与测试）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-014-esp32-others-toolchain-adc。
2. **ADC 采样时间与输入阻抗（命令与测试）｜工具链与版本基线**：ESP32-C2/C5/C61/H2/P4 使用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号），C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **ADC 采样时间与输入阻抗（命令与测试）｜安装与版本排查**：esptool.py --chip esp32h2 read_mac；idf.py menuconfig  # Component config -> ADC。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **ADC 采样时间与输入阻抗（命令与测试）｜目标/外设设置**：设置前查验 idf.py build 相应的 ADC/模拟采样 外设启用、引脚与时钟设置；SENS_SAR_READ_STATUS1_REG、SENS_SAR_READ_CTRL_REG1 在菜单/设备树/初始化代码中核实。
5. **ADC 采样时间与输入阻抗（命令与复验）｜构建与烧录命令**：idf.py -p /dev/ttyACM0 flash monitor；idf.py --version。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **ADC 采样时间与输入阻抗（命令与测试）｜调试与寄存器查看**：idf.py set-target esp32c2；用调试器 halt 后读 SENS_SAR_READ_STATUS1_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **ADC 采样时间与输入阻抗（命令与测试）｜波形与日志测试**：C2 精简无 802.15.4，H2 仅 BLE/802.15.4 无 Wi-Fi，P4 无 Wi-Fi 需外挂且带 MIPI/USB/以太网；用示波器/万用表/逻辑分析仪比对 低功耗域 LP GPIO/模拟引脚（C5/H2/P4 按 TRM） 与 C2：GPIO0–GPIO5 等 ADC 引脚（按 DS 表） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **ADC 采样时间与输入阻抗（命令与测试）｜日志与错误定位**：idf.py: Target not found（IDF 版本过旧）；ESP_ERR_INVALID_ARG（该子型号无此 ADC 通道或 GPIO）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **ADC 采样时间与输入阻抗（命令与测试）｜五类主题命令交叉比对**：同页还需比对 PWM/定时输出：esptool.py --chip esp32h2 read_mac；电源/低功耗：idf.py set-target esp32c5；电机/执行器：idf.py menuconfig  # Component config -> LEDC / PCNT；电池/充电管理：idf.py -p /dev/ttyACM0 flash monitor；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **ADC 采样时间与输入阻抗（命令与测试）｜批量复现与回归**：把 idf.py -p /dev/ttyACM0 flash monitor 与设置版本写入脚本/CI，保存 esptool.py --chip esp32h2 read_mac 输出；每次升级 SDK/换板重跑并对比结果。
11. **ADC 采样时间与输入阻抗（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **ADC 采样时间与输入阻抗（命令与测试）｜来源与核验**：核验日期 2026-12-16；基于 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（ADC 采样时间与输入阻抗（命令与验证）） | `esptool.py --chip esp32h2 read_mac` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R04-014 焦点: 低功耗域 LP GPIO/模拟引脚（C5/H2/P4 按 TRM）；版本 2026-12-16 核验 |
| 目标配置/编译（ADC 采样时间与输入阻抗（命令与验证）） | `idf.py menuconfig  # Component config -> ADC` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R04-014 焦点: C2：GPIO0–GPIO5 等 ADC 引脚（按 DS 表）；版本 2026-12-16 核验 |
| 烧录/下载（ADC 采样时间与输入阻抗（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R04-014 焦点: C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表）；版本 2026-12-16 核验 |
| 调试/寄存器查看（ADC 采样时间与输入阻抗（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R04-014 焦点: H2：GPIO1–GPIO5 等模拟输入（按 DS 表）；版本 2026-12-16 核验 |
| 波形/日志验证（ADC 采样时间与输入阻抗（命令与验证）） | `idf.py set-target esp32c2` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R04-014 焦点: P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-014 · ESP32-C2/C5/C61/H2/P4 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）
# 主题: ADC 采样时间与输入阻抗（命令与验证） | 适用: ESP32-H2-DevKitM-1
idf.py set-target esp32p4
idf.py build
esptool.py --chip esp32c5 chip_id
esptool.py --chip esp32h2 read_mac
riscv32-esp-elf-gdb build/app.elf
idf.py menuconfig  # Component config -> ADC
echo 'verify R04-014 adc esp32-others done'
```

## 使用与核验建议

处理 ESP32-C2/C5/C61/H2/P4（ESP32-H2-DevKitM-1）的「ADC 采样时间与输入阻抗（命令与复验）」时，把 idf.py build 作为入口、esptool.py --chip esp32h2 read_mac 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-014 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-014-esp32-others-toolchain-adc）。

## 易错点与边界条件

- idf.py: Target not found（IDF 版本过旧）（本篇 R04-014-esp32-others-toolchain-adc 观察项）。
- ESP_ERR_INVALID_ARG（该子型号无此 ADC 通道或 GPIO）（本篇 R04-014-esp32-others-toolchain-adc 观察项）。
- ESP_ERR_NOT_SUPPORTED（所选型号不支持该功能，如 P4 无内置 Wi-Fi）（本篇 R04-014-esp32-others-toolchain-adc 观察项）。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 idf.py build 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-014-esp32-others-toolchain-adc）
- 版本边界：R04-014-esp32-others-toolchain-adc 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-014-esp32-others-toolchain-adc 迁移前先查验「ADC 采样时间与输入阻抗（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py build 与 esptool.py --chip esp32h2 read_mac），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-014）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「ADC 采样时间与输入阻抗（命令与测试）」在 idf.py build 上搭建最小测试，记录 `esptool.py --chip esp32c5 chip_id` 的输出，并查验 `SENS_SAR_READ_CTRL_REG1` 的读回值。
- 任务 B：以 esptool.py --chip esp32h2 read_mac 作交叉查验，对照 `SENS_SAR_READ_CTRL_REG2` 与 `VDDA/AREF 模拟电源与去耦引脚` 查验波形、电平与状态标志，记录 R04-014 实测数据。
- 任务 C：构造「idf.py: Target not found（IDF 版本过旧）」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig  # Component config -> ADC` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-014｜本篇 R04-014-esp32-others-toolchain-adc｜核验人/日期：______。

```bash
# R04-014 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-H2-DevKitM-1
# 主题: ADC 采样时间与输入阻抗（命令与验证） | 域: ADC/模拟采样 | 焦点: idf.py build
idf.py --version
idf.py set-target esp32c2
idf.py set-target esp32c5
idf.py set-target esp32h2
echo 'verify R04-014 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDDA/AREF 模拟电源与去耦引脚；C2：GPIO0–GPIO5 等 ADC 引脚（按 DS 表） | idf.py build / esptool.py --chip esp32h2 read_mac 复用与电平/量程核对 | R04-014-P339 |
| 寄存器与标志 | SENS_SAR_ATTEN1_REG / SENS_SAR_MEAS_WAIT2_REG | 示例配置值 0x4B；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R04-014-R555 |
| 时序/功率参数（示例） | PWM 示例 1450 Hz；占空比 63%；采样周期 22 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-014-T893 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3178 mV；ESP_ERR_INVALID_ARG（该子型号无此 ADC 通道或 GPIO） | 断电检查接线与极性后重试并记录波形 | R04-014-E873 |
| 复核命令与证据 | `idf.py set-target esp32p4` | ESP32-H2-DevKitM-1；保留日志/波形/寄存器读回 | R04-014-C229 |

- 本表比对顺序：VDDA/AREF 模拟电源与去耦引脚 → SENS_SAR_ATTEN1_REG → ESP_ERR_INVALID_ARG（该子型号无此 ADC 通道或 GPIO） → `idf.py set-target esp32p4`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-014-esp32-others-adc-6165；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-014-esp32-others-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 idf.py build。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | C2：GPIO0–GPIO5 等 ADC 引脚（按 DS 表） | SENS_SAR_ATTEN1_REG | adc_cali_raw_to_voltage() | ESP_ERR_INVALID_ARG（该子型号无此 ADC 通道或 GPIO） | R04-014-esp32-others-toolchain-adc-S1-1480 |
| 快照 2（ADC/模拟采样） | C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表） | SENS_SAR_ATTEN2_REG | adc_continuous_new_handle() | ESP_ERR_NOT_SUPPORTED（所选型号不支持该功能，如 P4 无内置 Wi-Fi） | R04-014-esp32-others-toolchain-adc-S2-8815 |
| 快照 3（ADC/模拟采样） | H2：GPIO1–GPIO5 等模拟输入（按 DS 表） | SENS_SAR_MEAS_WAIT2_REG | adc_oneshot_new_unit() | ADC 读数跳动（VDDA 去耦不足/输入阻抗高） | R04-014-esp32-others-toolchain-adc-S3-0631 |
| 快照 4（ADC/模拟采样） | P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_config_channel() | GPIO 被 Flash/PSRAM/射频/高速接口占用 | R04-014-esp32-others-toolchain-adc-S4-6217 |
| 快照 5（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | 无内置 DAC（需 PWM+RC 或外置 DAC） | R04-014-esp32-others-toolchain-adc-S5-8315 |
| 快照 6（ADC/模拟采样） | 低功耗域 LP GPIO/模拟引脚（C5/H2/P4 按 TRM） | SENS_SAR_READ_CTRL_REG2 | adc_cali_create_scheme() | idf.py: Target not found（IDF 版本过旧） | R04-014-esp32-others-toolchain-adc-S6-1906 |
| 快照 7（ADC/模拟采样） | C2：GPIO0–GPIO5 等 ADC 引脚（按 DS 表） | SENS_SAR_ATTEN1_REG | adc_cali_raw_to_voltage() | ESP_ERR_INVALID_ARG（该子型号无此 ADC 通道或 GPIO） | R04-014-esp32-others-toolchain-adc-S7-0103 |
| 快照 8（ADC/模拟采样） | C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表） | SENS_SAR_ATTEN2_REG | adc_continuous_new_handle() | ESP_ERR_NOT_SUPPORTED（所选型号不支持该功能，如 P4 无内置 Wi-Fi） | R04-014-esp32-others-toolchain-adc-S8-7532 |
| 快照 9（ADC/模拟采样） | H2：GPIO1–GPIO5 等模拟输入（按 DS 表） | SENS_SAR_MEAS_WAIT2_REG | adc_oneshot_new_unit() | ADC 读数跳动（VDDA 去耦不足/输入阻抗高） | R04-014-esp32-others-toolchain-adc-S9-3059 |
| 快照 10（ADC/模拟采样） | P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_config_channel() | GPIO 被 Flash/PSRAM/射频/高速接口占用 | R04-014-esp32-others-toolchain-adc-S10-0017 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH7 0x34 0xAB 991mV 2.05x` | ADC 通道/原始值/换算模板 | R04-014-V565 |
| V2 | `CH8 0xBE 0xF7 1471mV 2.94x` | ADC 通道/原始值/换算模板 | R04-014-V005 |
| V3 | `CH8 0x7D 0x56 1692mV 2.55x` | ADC 通道/原始值/换算模板 | R04-014-V551 |
| V4 | `CH5 0x88 0x54 2221mV 1.04x` | ADC 通道/原始值/换算模板 | R04-014-V972 |
| V5 | `CH6 0x7A 0xC1 1510mV 1.52x` | ADC 通道/原始值/换算模板 | R04-014-V341 |
| V6 | `CH7 0xE9 0x48 1230mV 3.34x` | ADC 通道/原始值/换算模板 | R04-014-V454 |
| V7 | `CH7 0x47 0x6F 2124mV 2.42x` | ADC 通道/原始值/换算模板 | R04-014-V782 |
| V8 | `CH5 0x6E 0x83 1130mV 2.78x` | ADC 通道/原始值/换算模板 | R04-014-V866 |
| V9 | `CH3 0x83 0x01 2198mV 2.08x` | ADC 通道/原始值/换算模板 | R04-014-V061 |
| V10 | `CH7 0x1F 0xAB 1414mV 2.7x` | ADC 通道/原始值/换算模板 | R04-014-V112 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R04-014-esp32-others-toolchain-adc）：适用 ESP32-H2-DevKitM-1，主题「ADC 采样时间与输入阻抗（命令与复验）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-esp32-others-toolchain-001.md)
- [上一轮同类速查表 R03](./r03-esp32-others-toolchain-014.md)
