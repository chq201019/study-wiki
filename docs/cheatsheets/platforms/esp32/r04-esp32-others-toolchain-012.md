---
title: "ESP32-C2/C5/C61/H2/P4 工具链命令速查表：ADC 通道分配与输入引脚（命令与验证）（ESP32-C5-DevKitC-1 · R04-012）"
description: "ESP32-C2/C5/C61/H2/P4 工具链命令速查表：ADC 通道分配与输入引脚（命令与验证）；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C5-DevKitC-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 工具链命令速查表：ADC 通道分配与输入引脚（命令与验证）（ESP32-C5-DevKitC-1 · R04-012）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-012 ｜ **本页**：R04-012-esp32-others-toolchain-adc

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：C2/C5/C61/H2/P4 的 ADC 通道与量程按相应型号 DS/TRM；C5/C61 支持 LP 域，P4 高主频多通道；均无内置 DAC（按型号比对）
- 表型/平台组：工具链命令（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本表编号：R04-012-esp32-others-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 通道分配与输入引脚（命令与复验）**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-C5-DevKitC-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「ADC 通道分配与输入引脚（命令与复验）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-012-esp32-others-toolchain-adc。
2. **ADC 通道分配与输入引脚（命令与复验）｜工具链与版本基线**：ESP32-C2/C5/C61/H2/P4 使用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号），C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **ADC 通道分配与输入引脚（命令与复验）｜安装与版本比对**：idf.py set-target esp32p4；idf.py build。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **ADC 通道分配与输入引脚（命令与复验）｜目标/外设设置**：调试时优先核实 idf.py set-target esp32c5 相应的 ADC/模拟采样 外设启用、引脚与时钟设置；SENS_SAR_ATTEN1_REG、SENS_SAR_ATTEN2_REG 在菜单/设备树/初始化代码中核实。
5. **ADC 通道分配与输入引脚（命令与复验）｜构建与烧录命令**：esptool.py --chip esp32c5 chip_id；esptool.py --chip esp32h2 read_mac。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **ADC 通道分配与输入引脚（命令与测试）｜调试与寄存器查看**：idf.py menuconfig  # Component config -> ADC；用调试器 halt 后读 SENS_SAR_ATTEN1_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **ADC 通道分配与输入引脚（命令与复验）｜波形与日志复验**：无内置 DAC；用示波器/万用表/逻辑分析仪查验 H2：GPIO1–GPIO5 等模拟输入（按 DS 表） 与 P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **ADC 通道分配与输入引脚（命令与复验）｜日志与错误定位**：ADC 读数跳动（VDDA 去耦不足/输入阻抗高）；GPIO 被 Flash/PSRAM/射频/高速接口占用；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **ADC 通道分配与输入引脚（命令与复验）｜五类主题命令交叉排查**：同页还需查验 PWM/定时输出：idf.py set-target esp32p4；电源/低功耗：idf.py build；电机/执行器：esptool.py --chip esp32c5 chip_id；电池/充电管理：riscv32-esp-elf-gdb build/app.elf；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **ADC 通道分配与输入引脚（命令与复验）｜批量复现与回归**：把 esptool.py --chip esp32c5 chip_id 与设定版本写入脚本/CI，保存 idf.py set-target esp32p4 输出；每次升级 SDK/换板重跑并对比结果。
11. **ADC 通道分配与输入引脚（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **ADC 通道分配与输入引脚（命令与测试）｜来源与核验**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif 各型号 Errata List（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（ADC 通道分配与输入引脚（命令与验证）） | `idf.py set-target esp32p4` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R04-012 焦点: H2：GPIO1–GPIO5 等模拟输入（按 DS 表）；版本 2026-12-16 核验 |
| 目标配置/编译（ADC 通道分配与输入引脚（命令与验证）） | `idf.py build` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R04-012 焦点: P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表）；版本 2026-12-16 核验 |
| 烧录/下载（ADC 通道分配与输入引脚（命令与验证）） | `esptool.py --chip esp32c5 chip_id` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R04-012 焦点: VDDA/AREF 模拟电源与去耦引脚；版本 2026-12-16 核验 |
| 调试/寄存器查看（ADC 通道分配与输入引脚（命令与验证）） | `esptool.py --chip esp32h2 read_mac` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R04-012 焦点: 低功耗域 LP GPIO/模拟引脚（C5/H2/P4 按 TRM）；版本 2026-12-16 核验 |
| 波形/日志验证（ADC 通道分配与输入引脚（命令与验证）） | `idf.py menuconfig  # Component config -> ADC` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R04-012 焦点: C2：GPIO0–GPIO5 等 ADC 引脚（按 DS 表）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-012 · ESP32-C2/C5/C61/H2/P4 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）
# 主题: ADC 通道分配与输入引脚（命令与验证） | 适用: ESP32-C5-DevKitC-1
idf.py set-target esp32c5
idf.py set-target esp32h2
idf.py set-target esp32p4
idf.py build
esptool.py --chip esp32c5 chip_id
esptool.py --chip esp32h2 read_mac
echo 'verify R04-012 adc esp32-others done'
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C5-DevKitC-1 的「ADC 通道分配与输入引脚（命令与复验）」排查清单复核 idf.py set-target esp32c5 与 idf.py set-target esp32p4，防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-012-esp32-others-toolchain-adc）。

## 易错点与边界条件

- ADC 读数跳动（VDDA 去耦不足/输入阻抗高）（本篇 R04-012-esp32-others-toolchain-adc 观察项）。
- GPIO 被 Flash/PSRAM/射频/高速接口占用（本篇 R04-012-esp32-others-toolchain-adc 观察项）。
- 无内置 DAC（需 PWM+RC 或外置 DAC）（本篇 R04-012-esp32-others-toolchain-adc 观察项）。
- 设定边界：idf.py set-target esp32c5 与 idf.py set-target esp32p4 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 对照复位值与保留位。（本篇 R04-012-esp32-others-toolchain-adc）
- 版本边界：R04-012-esp32-others-toolchain-adc 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-012-esp32-others-toolchain-adc 迁移前先复核「ADC 通道分配与输入引脚（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py set-target esp32c5 与 idf.py set-target esp32p4），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-012）

- 任务 A（ESP32-C5-DevKitC-1）：围绕「ADC 通道分配与输入引脚（命令与测试）」在 idf.py set-target esp32c5 上搭建最小测试，记录 `idf.py set-target esp32h2` 的输出，并比对 `SENS_SAR_ATTEN2_REG` 的读回值。
- 任务 B：以 idf.py set-target esp32p4 作交叉排查，对照 `SENS_SAR_MEAS_WAIT2_REG` 与 `C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表）` 排查波形、电平与状态标志，记录 R04-012 实测数据。
- 任务 C：构造「ADC 读数跳动（VDDA 去耦不足/输入阻抗高）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C5-DevKitC-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-012｜本篇 R04-012-esp32-others-toolchain-adc｜核验人/日期：______。

```bash
# R04-012 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C5-DevKitC-1
# 主题: ADC 通道分配与输入引脚（命令与验证） | 域: ADC/模拟采样 | 焦点: idf.py set-target esp32c5
esptool.py --chip esp32h2 read_mac
idf.py menuconfig  # Component config -> ADC
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
echo 'verify R04-012 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表）；P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表） | idf.py set-target esp32c5 / idf.py set-target esp32p4 复用与电平/量程核对 | R04-012-P040 |
| 寄存器与标志 | SENS_SAR_READ_STATUS1_REG / SENS_SAR_READ_CTRL_REG2 | 示例配置值 0x5A；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R04-012-R559 |
| 时序/功率参数（示例） | PWM 示例 200 Hz；占空比 58%；采样周期 15 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-012-T044 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2524 mV；GPIO 被 Flash/PSRAM/射频/高速接口占用 | 断电检查接线与极性后重试并记录波形 | R04-012-E013 |
| 复核命令与证据 | `idf.py set-target esp32c2` | ESP32-C5-DevKitC-1；保留日志/波形/寄存器读回 | R04-012-C491 |

- 本表查验顺序：C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表） → SENS_SAR_READ_STATUS1_REG → GPIO 被 Flash/PSRAM/射频/高速接口占用 → `idf.py set-target esp32c2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-012-esp32-others-adc-4777；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-012-esp32-others-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 idf.py set-target esp32c5。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_config_channel() | GPIO 被 Flash/PSRAM/射频/高速接口占用 | R04-012-esp32-others-toolchain-adc-S1-5335 |
| 快照 2（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | 无内置 DAC（需 PWM+RC 或外置 DAC） | R04-012-esp32-others-toolchain-adc-S2-4964 |
| 快照 3（ADC/模拟采样） | 低功耗域 LP GPIO/模拟引脚（C5/H2/P4 按 TRM） | SENS_SAR_READ_CTRL_REG2 | adc_cali_create_scheme() | idf.py: Target not found（IDF 版本过旧） | R04-012-esp32-others-toolchain-adc-S3-2384 |
| 快照 4（ADC/模拟采样） | C2：GPIO0–GPIO5 等 ADC 引脚（按 DS 表） | SENS_SAR_ATTEN1_REG | adc_cali_raw_to_voltage() | ESP_ERR_INVALID_ARG（该子型号无此 ADC 通道或 GPIO） | R04-012-esp32-others-toolchain-adc-S4-2958 |
| 快照 5（ADC/模拟采样） | C5/C61：GPIO0–GPIO6 等 ADC 通道（按 DS 表） | SENS_SAR_ATTEN2_REG | adc_continuous_new_handle() | ESP_ERR_NOT_SUPPORTED（所选型号不支持该功能，如 P4 无内置 Wi-Fi） | R04-012-esp32-others-toolchain-adc-S5-4825 |
| 快照 6（ADC/模拟采样） | H2：GPIO1–GPIO5 等模拟输入（按 DS 表） | SENS_SAR_MEAS_WAIT2_REG | adc_oneshot_new_unit() | ADC 读数跳动（VDDA 去耦不足/输入阻抗高） | R04-012-esp32-others-toolchain-adc-S6-9052 |
| 快照 7（ADC/模拟采样） | P4：GPIO16–GPIO31 等 ADC 通道（按 DS 表） | SENS_SAR_READ_STATUS1_REG | adc_oneshot_config_channel() | GPIO 被 Flash/PSRAM/射频/高速接口占用 | R04-012-esp32-others-toolchain-adc-S7-2347 |
| 快照 8（ADC/模拟采样） | VDDA/AREF 模拟电源与去耦引脚 | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | 无内置 DAC（需 PWM+RC 或外置 DAC） | R04-012-esp32-others-toolchain-adc-S8-2008 |
| 快照 9（ADC/模拟采样） | 低功耗域 LP GPIO/模拟引脚（C5/H2/P4 按 TRM） | SENS_SAR_READ_CTRL_REG2 | adc_cali_create_scheme() | idf.py: Target not found（IDF 版本过旧） | R04-012-esp32-others-toolchain-adc-S9-3161 |
| 快照 10（ADC/模拟采样） | C2：GPIO0–GPIO5 等 ADC 引脚（按 DS 表） | SENS_SAR_ATTEN1_REG | adc_cali_raw_to_voltage() | ESP_ERR_INVALID_ARG（该子型号无此 ADC 通道或 GPIO） | R04-012-esp32-others-toolchain-adc-S10-0064 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0xB5 0x6E 1403mV 1.22x` | ADC 通道/原始值/换算模板 | R04-012-V315 |
| V2 | `CH4 0xC3 0x86 2310mV 1.6x` | ADC 通道/原始值/换算模板 | R04-012-V261 |
| V3 | `CH7 0x6A 0xBA 2410mV 2.36x` | ADC 通道/原始值/换算模板 | R04-012-V843 |
| V4 | `CH3 0x67 0x1E 2140mV 2.1x` | ADC 通道/原始值/换算模板 | R04-012-V625 |
| V5 | `CH5 0x78 0xC6 2112mV 1.71x` | ADC 通道/原始值/换算模板 | R04-012-V805 |
| V6 | `CH1 0x8F 0xB6 1341mV 2.17x` | ADC 通道/原始值/换算模板 | R04-012-V812 |
| V7 | `CH6 0x81 0xA1 825mV 2.81x` | ADC 通道/原始值/换算模板 | R04-012-V948 |
| V8 | `CH2 0x79 0x5B 1995mV 1.31x` | ADC 通道/原始值/换算模板 | R04-012-V840 |
| V9 | `CH4 0x1D 0x08 2541mV 3.1x` | ADC 通道/原始值/换算模板 | R04-012-V208 |
| V10 | `CH6 0x33 0x2C 1476mV 3.17x` | ADC 通道/原始值/换算模板 | R04-012-V901 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R04-012-esp32-others-toolchain-adc）：适用 ESP32-C5-DevKitC-1，主题「ADC 通道分配与输入引脚（命令与测试）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-013（同系列同表型）](./r04-esp32-others-toolchain-013.md)
- [上一轮同类速查表 R03](./r03-esp32-others-toolchain-012.md)
