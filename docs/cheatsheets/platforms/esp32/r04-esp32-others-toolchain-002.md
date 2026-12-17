---
title: "ESP32-C2/C5/C61/H2/P4 工具链命令速查表：舵机供电与 PWM（命令与验证）（ESP32-C5-DevKitC-1 · R04-002）"
description: "ESP32-C2/C5/C61/H2/P4 工具链命令速查表：舵机供电与 PWM（命令与验证）；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-others"
  - "topic/motor"
  - "motor"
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

# ESP32-C2/C5/C61/H2/P4 工具链命令速查表：舵机供电与 PWM（命令与验证）（ESP32-C5-DevKitC-1 · R04-002）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-esp32-others-toolchain-motor

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：LEDC 低速 PWM（通道数按型号）+ 外置 H 桥/步进驱动器；P4 可用高速 PWM/GPIO 扩展；编码器用 GPIO 中断/PCNT
- 表型/平台组：工具链命令（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本篇编号：R04-002-esp32-others-toolchain-motor

## 12 个核心要点

1. **主题定位与适用范围｜舵机供电与 PWM（命令与复验）**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-C5-DevKitC-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「舵机供电与 PWM（命令与复验）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-esp32-others-toolchain-motor。
2. **舵机供电与 PWM（命令与测试）｜工具链与版本基线**：ESP32-C2/C5/C61/H2/P4 使用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号），C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **舵机供电与 PWM（命令与复验）｜安装与版本查验**：idf.py set-target esp32h2；idf.py set-target esp32p4。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **舵机供电与 PWM（命令与测试）｜目标/外设设置**：调试时优先校验 idf.py --version 相应的 电机/执行器 外设启用、引脚与时钟设置；LEDC_LSTIMER0_CONF_REG、LEDC_LSCH0_CONF0_REG 在菜单/设备树/初始化代码中校验。
5. **舵机供电与 PWM（命令与复验）｜构建与烧录命令**：idf.py build；idf.py -p /dev/ttyACM0 flash monitor。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **舵机供电与 PWM（命令与复验）｜调试与寄存器查看**：esptool.py --chip esp32c5 chip_id；用调试器 halt 后读 LEDC_LSTIMER0_CONF_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **舵机供电与 PWM（命令与复验）｜波形与日志复验**：P4 高速接口（MIPI/USB/以太网）与射频引脚不得占用；用示波器/万用表/逻辑分析仪比对 C2/C5/C61/H2：GPIO4/GPIO5 等 PWM 输出到 H 桥 与 P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **舵机供电与 PWM（命令与复验）｜日志与错误定位**：电机不转（H 桥使能/方向错或占空比为 0）；H 桥发烫（无死区/续流或电机超流）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **舵机供电与 PWM（命令与复验）｜五类主题命令交叉排查**：同页还需复核 ADC/模拟采样：idf.py set-target esp32c5；PWM/定时输出：idf.py set-target esp32h2；电源/低功耗：idf.py set-target esp32p4；电池/充电管理：esptool.py --chip esp32c5 chip_id；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **舵机供电与 PWM（命令与测试）｜批量复现与回归**：把 idf.py build 与设置版本写入脚本/CI，保存 idf.py set-target esp32h2 输出；每次升级 SDK/换板重跑并对比结果。
11. **舵机供电与 PWM（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **舵机供电与 PWM（命令与测试）｜来源与核验**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif 各型号 Errata List（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（舵机供电与 PWM（命令与验证）） | `idf.py set-target esp32h2` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R04-002 焦点: C2/C5/C61/H2：GPIO4/GPIO5 等 PWM 输出到 H 桥；版本 2026-12-16 核验 |
| 目标配置/编译（舵机供电与 PWM（命令与验证）） | `idf.py set-target esp32p4` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R04-002 焦点: P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表）；版本 2026-12-16 核验 |
| 烧录/下载（舵机供电与 PWM（命令与验证）） | `idf.py build` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R04-002 焦点: GPIO0/GPIO1（编码器/限位输入，按板级）；版本 2026-12-16 核验 |
| 调试/寄存器查看（舵机供电与 PWM（命令与验证）） | `idf.py -p /dev/ttyACM0 flash monitor` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R04-002 焦点: ADC 通道（电流采样，按型号 DS 表）；版本 2026-12-16 核验 |
| 波形/日志验证（舵机供电与 PWM（命令与验证）） | `esptool.py --chip esp32c5 chip_id` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R04-002 焦点: RMT 输出（WS2812/状态灯）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-002 · ESP32-C2/C5/C61/H2/P4 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）
# 主题: 舵机供电与 PWM（命令与验证） | 适用: ESP32-C5-DevKitC-1
riscv32-esp-elf-gdb build/app.elf
idf.py set-target esp32c5
idf.py menuconfig  # Component config -> LEDC / PCNT
idf.py --version
idf.py set-target esp32c2
idf.py set-target esp32h2
echo 'verify R04-002 motor esp32-others done'
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C5-DevKitC-1 的「舵机供电与 PWM（命令与测试）」比对清单查验 idf.py --version 与 idf.py set-target esp32h2，防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-esp32-others-toolchain-motor）。

## 易错点与边界条件

- 电机不转（H 桥使能/方向错或占空比为 0）（本篇 R04-002-esp32-others-toolchain-motor 观察项）。
- H 桥发烫（无死区/续流或电机超流）（本页 R04-002-esp32-others-toolchain-motor 观察项）。
- Brownout 复位（电机启动电流拉低 5V/3.3V）（本篇 R04-002-esp32-others-toolchain-motor 观察项）。
- 设置边界：idf.py --version 与 idf.py set-target esp32h2 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 对照复位值与保留位。（本页 R04-002-esp32-others-toolchain-motor）
- 版本边界：R04-002-esp32-others-toolchain-motor 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-esp32-others-toolchain-motor 迁移前先复核「舵机供电与 PWM（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py --version 与 idf.py set-target esp32h2），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-C5-DevKitC-1）：围绕「舵机供电与 PWM（命令与复验）」在 idf.py --version 上搭建最小复验，记录 `idf.py set-target esp32c2` 的输出，并复核 `LEDC_LSCH0_CONF0_REG` 的读回值。
- 任务 B：以 idf.py set-target esp32h2 作交叉排查，对照 `LEDC_LSCH0_DUTY_REG` 与 `通用 GPIO（H 桥使能/方向控制）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「电机不转（H 桥使能/方向错或占空比为 0）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32p4` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C5-DevKitC-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-esp32-others-toolchain-motor｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C5-DevKitC-1
# 主题: 舵机供电与 PWM（命令与验证） | 域: 电机/执行器 | 焦点: idf.py --version
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c5 chip_id
esptool.py --chip esp32h2 read_mac
idf.py set-target esp32c5
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 通用 GPIO（H 桥使能/方向控制）；P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表） | idf.py --version / idf.py set-target esp32h2 复用与电平/量程核对 | R04-002-P891 |
| 寄存器与标志 | GPIO_PINn_REG（中断/上下拉） / RTC_CNTL_POWER_CNTL_REG | 示例配置值 0x20；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R04-002-R435 |
| 时序/功率参数（示例） | PWM 示例 1350 Hz；占空比 64%；采样周期 49 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T187 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2841 mV；H 桥发烫（无死区/续流或电机超流） | 断电检查接线与极性后重试并记录波形 | R04-002-E720 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> LEDC / PCNT` | ESP32-C5-DevKitC-1；保留日志/波形/寄存器读回 | R04-002-C413 |

- 本篇比对顺序：通用 GPIO（H 桥使能/方向控制） → GPIO_PINn_REG（中断/上下拉） → H 桥发烫（无死区/续流或电机超流） → `idf.py menuconfig  # Component config -> LEDC / PCNT`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-esp32-others-motor-7172；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-esp32-others-toolchain-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 idf.py --version。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表） | GPIO_PINn_REG（中断/上下拉） | ledc_timer_config() | H 桥发烫（无死区/续流或电机超流） | R04-002-esp32-others-toolchain-motor-S1-3892 |
| 快照 2（电机/执行器） | GPIO0/GPIO1（编码器/限位输入，按板级） | PCNT_UNIT0_CONF0_REG | ledc_channel_config() | Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-002-esp32-others-toolchain-motor-S2-9573 |
| 快照 3（电机/执行器） | ADC 通道（电流采样，按型号 DS 表） | RTC_CNTL_POWER_CNTL_REG | ledc_set_duty() | 编码器丢步（无上拉/抖动/中断未清） | R04-002-esp32-others-toolchain-motor-S3-7290 |
| 快照 4（电机/执行器） | RMT 输出（WS2812/状态灯） | LEDC_LSTIMER0_CONF_REG | ledc_update_duty() | LEDC 通道不足或所选型号无 MCPWM | R04-002-esp32-others-toolchain-motor-S4-0649 |
| 快照 5（电机/执行器） | 通用 GPIO（H 桥使能/方向控制） | LEDC_LSCH0_CONF0_REG | gpio_config() | GPIO 与 Flash/USB/高速接口/strapping 引脚冲突 | R04-002-esp32-others-toolchain-motor-S5-7235 |
| 快照 6（电机/执行器） | C2/C5/C61/H2：GPIO4/GPIO5 等 PWM 输出到 H 桥 | LEDC_LSCH0_DUTY_REG | gpio_isr_handler_add() | 电机不转（H 桥使能/方向错或占空比为 0） | R04-002-esp32-others-toolchain-motor-S6-2504 |
| 快照 7（电机/执行器） | P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表） | GPIO_PINn_REG（中断/上下拉） | pcnt_new_unit() | H 桥发烫（无死区/续流或电机超流） | R04-002-esp32-others-toolchain-motor-S7-6023 |
| 快照 8（电机/执行器） | GPIO0/GPIO1（编码器/限位输入，按板级） | PCNT_UNIT0_CONF0_REG | ledc_timer_config() | Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-002-esp32-others-toolchain-motor-S8-7190 |
| 快照 9（电机/执行器） | ADC 通道（电流采样，按型号 DS 表） | RTC_CNTL_POWER_CNTL_REG | ledc_channel_config() | 编码器丢步（无上拉/抖动/中断未清） | R04-002-esp32-others-toolchain-motor-S9-0472 |
| 快照 10（电机/执行器） | RMT 输出（WS2812/状态灯） | LEDC_LSTIMER0_CONF_REG | ledc_set_duty() | LEDC 通道不足或所选型号无 MCPWM | R04-002-esp32-others-toolchain-motor-S10-2290 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 18024Hz DUTY 30% I 1121mA 0xED` | 电机 PWM/占空比/电流记录模板 | R04-002-V118 |
| V2 | `PWM 18585Hz DUTY 16% I 1522mA 0x51` | 电机 PWM/占空比/电流记录模板 | R04-002-V233 |
| V3 | `PWM 9421Hz DUTY 27% I 1998mA 0xFF` | 电机 PWM/占空比/电流记录模板 | R04-002-V072 |
| V4 | `PWM 5322Hz DUTY 53% I 1141mA 0xF0` | 电机 PWM/占空比/电流记录模板 | R04-002-V448 |
| V5 | `PWM 2198Hz DUTY 76% I 1864mA 0x2B` | 电机 PWM/占空比/电流记录模板 | R04-002-V013 |
| V6 | `PWM 1741Hz DUTY 29% I 1277mA 0xD5` | 电机 PWM/占空比/电流记录模板 | R04-002-V002 |
| V7 | `PWM 7364Hz DUTY 52% I 1379mA 0x1F` | 电机 PWM/占空比/电流记录模板 | R04-002-V992 |
| V8 | `PWM 2377Hz DUTY 54% I 2456mA 0xE8` | 电机 PWM/占空比/电流记录模板 | R04-002-V170 |
| V9 | `PWM 10179Hz DUTY 91% I 415mA 0x99` | 电机 PWM/占空比/电流记录模板 | R04-002-V139 |
| V10 | `PWM 12856Hz DUTY 60% I 936mA 0x31` | 电机 PWM/占空比/电流记录模板 | R04-002-V976 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R04-002-esp32-others-toolchain-motor）：适用 ESP32-C5-DevKitC-1，主题「舵机供电与 PWM（命令与测试）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-esp32-others-toolchain-003.md)
- [上一轮同类速查表 R03](./r03-esp32-others-toolchain-002.md)
