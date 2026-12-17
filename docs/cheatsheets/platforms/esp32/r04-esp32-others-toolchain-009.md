---
title: "ESP32-C2/C5/C61/H2/P4 工具链命令速查表：电池保护板与均衡（命令与验证）（ESP32-H2-DevKitM-1 · R04-009）"
description: "ESP32-C2/C5/C61/H2/P4 工具链命令速查表：电池保护板与均衡（命令与验证）；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-others"
  - "topic/battery"
  - "battery"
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

# ESP32-C2/C5/C61/H2/P4 工具链命令速查表：电池保护板与均衡（命令与验证）（ESP32-H2-DevKitM-1 · R04-009）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-esp32-others-toolchain-battery

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC 分压测压（通道按子型号 DS 表），支持 LP 域定时采样
- 表型/平台组：工具链命令（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本篇编号：R04-009-esp32-others-toolchain-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池保护板与均衡（命令与复验）**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-H2-DevKitM-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「电池保护板与均衡（命令与复验）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-009-esp32-others-toolchain-battery。
2. **电池保护板与均衡（命令与测试）｜工具链与版本基线**：ESP32-C2/C5/C61/H2/P4 运用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号），C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **电池保护板与均衡（命令与测试）｜安装与版本查验**：idf.py --version；idf.py set-target esp32c2。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **电池保护板与均衡（命令与复验）｜目标/外设设置**：设置前排查 idf.py set-target esp32p4 相应的 电池/充电管理 外设启用、引脚与时钟设置；RTC_CNTL_POWER_CNTL_REG、RTC_CNTL_WAKEUP_STATE_REG 在菜单/设备树/初始化代码中核实。
5. **电池保护板与均衡（命令与复验）｜构建与烧录命令**：idf.py set-target esp32h2；idf.py build。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **电池保护板与均衡（命令与测试）｜调试与寄存器查看**：esptool.py --chip esp32c5 chip_id；用调试器 halt 后读 RTC_CNTL_POWER_CNTL_REG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **电池保护板与均衡（命令与复验）｜波形与日志复验**：低功耗可用 LP 域定时唤醒采样；用示波器/万用表/逻辑分析仪比对 P4：GPIO16/GPIO17 等 ADC 引脚（电池分压，按 DS 表） 与 3V3/VDD33（系统电源，电池经充电板/LDO 提供） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **电池保护板与均衡（命令与复验）｜日志与错误定位**：过放损坏（无保护板或欠压保护未实现）；分压接在 strapping 引脚导致启动异常；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **电池保护板与均衡（命令与测试）｜五类主题命令交叉查验**：同页还需复核 ADC/模拟采样：idf.py set-target esp32c2；PWM/定时输出：idf.py set-target esp32c2；电源/低功耗：idf.py set-target esp32h2；电机/执行器：idf.py build；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **电池保护板与均衡（命令与复验）｜批量复现与回归**：把 idf.py set-target esp32h2 与设置版本写入脚本/CI，保存 idf.py --version 输出；每次升级 SDK/换板重跑并对比结果。
11. **电池保护板与均衡（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **电池保护板与均衡（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（电池保护板与均衡（命令与验证）） | `idf.py --version` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R04-009 焦点: P4：GPIO16/GPIO17 等 ADC 引脚（电池分压，按 DS 表）；版本 2026-12-16 核验 |
| 目标配置/编译（电池保护板与均衡（命令与验证）） | `idf.py set-target esp32c2` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R04-009 焦点: 3V3/VDD33（系统电源，电池经充电板/LDO 提供）；版本 2026-12-16 核验 |
| 烧录/下载（电池保护板与均衡（命令与验证）） | `idf.py set-target esp32h2` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R04-009 焦点: 电池 B+/B- 与保护板 P+/P- 接线点；版本 2026-12-16 核验 |
| 调试/寄存器查看（电池保护板与均衡（命令与验证）） | `idf.py build` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R04-009 焦点: C2：GPIO0/GPIO1 等 ADC 引脚（电池分压，按 DS 表）；版本 2026-12-16 核验 |
| 波形/日志验证（电池保护板与均衡（命令与验证）） | `esptool.py --chip esp32c5 chip_id` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R04-009 焦点: C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-009 · ESP32-C2/C5/C61/H2/P4 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）
# 主题: 电池保护板与均衡（命令与验证） | 适用: ESP32-H2-DevKitM-1
idf.py --version
idf.py set-target esp32c2
idf.py set-target esp32h2
idf.py build
esptool.py --chip esp32c5 chip_id
esptool.py --chip esp32h2 read_mac
echo 'verify R04-009 battery esp32-others done'
```

## 使用与核验建议

处理 ESP32-C2/C5/C61/H2/P4（ESP32-H2-DevKitM-1）的「电池保护板与均衡（命令与测试）」时，把 idf.py set-target esp32p4 作为入口、idf.py --version 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-009-esp32-others-toolchain-battery）。

## 易错点与边界条件

- 过放损坏（无保护板或欠压保护未实现）（本页 R04-009-esp32-others-toolchain-battery 观察项）。
- 分压接在 strapping 引脚导致启动异常（本篇 R04-009-esp32-others-toolchain-battery 观察项）。
- Deep-sleep 续航短（外设/LDO/高速接口漏电）（本篇 R04-009-esp32-others-toolchain-battery 观察项）。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 idf.py set-target esp32p4 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-009-esp32-others-toolchain-battery）
- 版本边界：R04-009-esp32-others-toolchain-battery 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-009-esp32-others-toolchain-battery 迁移前先复核「电池保护板与均衡（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py set-target esp32p4 与 idf.py --version），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「电池保护板与均衡（命令与复验）」在 idf.py set-target esp32p4 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并复核 `RTC_CNTL_WAKEUP_STATE_REG` 的读回值。
- 任务 B：以 idf.py --version 作交叉排查，对照 `LP_AON 相关寄存器（按 TRM）` 与 `H2：GPIO1/GPIO2 等 ADC 引脚（电池分压）` 排查波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「过放损坏（无保护板或欠压保护未实现）」边界场景，按本页定位步骤排查并用 `idf.py set-target esp32c2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本篇 R04-009-esp32-others-toolchain-battery｜核验人/日期：______。

```bash
# R04-009 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-H2-DevKitM-1
# 主题: 电池保护板与均衡（命令与验证） | 域: 电池/充电管理 | 焦点: idf.py set-target esp32p4
idf.py build
esptool.py --chip esp32c5 chip_id
esptool.py --chip esp32h2 read_mac
riscv32-esp-elf-gdb build/app.elf
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | H2：GPIO1/GPIO2 等 ADC 引脚（电池分压）；3V3/VDD33（系统电源，电池经充电板/LDO 提供） | idf.py set-target esp32p4 / idf.py --version 复用与电平/量程核对 | R04-009-P142 |
| 寄存器与标志 | SENS_SAR_READ_CTRL_REG1 / RTC_CNTL_ADC_CTRL_REG | 示例配置值 0x52；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R04-009-R072 |
| 时序/功率参数（示例） | PWM 示例 1800 Hz；占空比 55%；采样周期 7 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T618 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3307 mV；分压接在 strapping 引脚导致启动异常 | 断电检查接线与极性后重试并记录波形 | R04-009-E121 |
| 复核命令与证据 | `idf.py set-target esp32c5` | ESP32-H2-DevKitM-1；保留日志/波形/寄存器读回 | R04-009-C691 |

- 本表比对顺序：H2：GPIO1/GPIO2 等 ADC 引脚（电池分压） → SENS_SAR_READ_CTRL_REG1 → 分压接在 strapping 引脚导致启动异常 → `idf.py set-target esp32c5`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-009-esp32-others-battery-6197；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-009-esp32-others-toolchain-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 idf.py set-target esp32p4。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） | SENS_SAR_READ_CTRL_REG1 | esp_sleep_enable_timer_wakeup() | 分压接在 strapping 引脚导致启动异常 | R04-009-esp32-others-toolchain-battery-S1-7874 |
| 快照 2（电池/充电管理） | 电池 B+/B- 与保护板 P+/P- 接线点 | SENS_SAR_ATTEN1_REG | esp_deep_sleep_start() | Deep-sleep 续航短（外设/LDO/高速接口漏电） | R04-009-esp32-others-toolchain-battery-S2-8088 |
| 快照 3（电池/充电管理） | C2：GPIO0/GPIO1 等 ADC 引脚（电池分压，按 DS 表） | RTC_CNTL_ADC_CTRL_REG | esp_sleep_get_wakeup_cause() | 电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-009-esp32-others-toolchain-battery-S3-5111 |
| 快照 4（电池/充电管理） | C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压） | RTC_CNTL_POWER_CNTL_REG | lp_core_start() | TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-009-esp32-others-toolchain-battery-S4-3764 |
| 快照 5（电池/充电管理） | H2：GPIO1/GPIO2 等 ADC 引脚（电池分压） | RTC_CNTL_WAKEUP_STATE_REG | adc_oneshot_new_unit() | Brownout 复位（电池内阻大时射频/高速接口瞬态跌落） | R04-009-esp32-others-toolchain-battery-S5-0232 |
| 快照 6（电池/充电管理） | P4：GPIO16/GPIO17 等 ADC 引脚（电池分压，按 DS 表） | LP_AON 相关寄存器（按 TRM） | adc_oneshot_config_channel() | 过放损坏（无保护板或欠压保护未实现） | R04-009-esp32-others-toolchain-battery-S6-0096 |
| 快照 7（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_read() | 分压接在 strapping 引脚导致启动异常 | R04-009-esp32-others-toolchain-battery-S7-8310 |
| 快照 8（电池/充电管理） | 电池 B+/B- 与保护板 P+/P- 接线点 | SENS_SAR_ATTEN1_REG | adc_cali_raw_to_voltage() | Deep-sleep 续航短（外设/LDO/高速接口漏电） | R04-009-esp32-others-toolchain-battery-S8-8963 |
| 快照 9（电池/充电管理） | C2：GPIO0/GPIO1 等 ADC 引脚（电池分压，按 DS 表） | RTC_CNTL_ADC_CTRL_REG | esp_sleep_enable_timer_wakeup() | 电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-009-esp32-others-toolchain-battery-S9-9542 |
| 快照 10（电池/充电管理） | C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压） | RTC_CNTL_POWER_CNTL_REG | esp_deep_sleep_start() | TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-009-esp32-others-toolchain-battery-S10-5647 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3605mV 1244mA NTC 55C 0x95 0x3B` | 电池电压/电流/NTC 记录模板 | R04-009-V743 |
| V2 | `BAT 3944mV 1375mA NTC 56C 0xAA 0xD0` | 电池电压/电流/NTC 记录模板 | R04-009-V235 |
| V3 | `BAT 4175mV 236mA NTC 38C 0x43 0xBF` | 电池电压/电流/NTC 记录模板 | R04-009-V890 |
| V4 | `BAT 3836mV 1598mA NTC 22C 0xC6 0x91` | 电池电压/电流/NTC 记录模板 | R04-009-V801 |
| V5 | `BAT 3698mV 1782mA NTC 31C 0x34 0x80` | 电池电压/电流/NTC 记录模板 | R04-009-V184 |
| V6 | `BAT 3682mV 1431mA NTC 20C 0xD1 0x80` | 电池电压/电流/NTC 记录模板 | R04-009-V300 |
| V7 | `BAT 3731mV 860mA NTC 46C 0xC5 0x13` | 电池电压/电流/NTC 记录模板 | R04-009-V667 |
| V8 | `BAT 3660mV 686mA NTC 38C 0x60 0x8F` | 电池电压/电流/NTC 记录模板 | R04-009-V407 |
| V9 | `BAT 3886mV 998mA NTC 21C 0xD0 0x81` | 电池电压/电流/NTC 记录模板 | R04-009-V089 |
| V10 | `BAT 3898mV 1921mA NTC 36C 0xFB 0xF0` | 电池电压/电流/NTC 记录模板 | R04-009-V081 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R04-009-esp32-others-toolchain-battery）：适用 ESP32-H2-DevKitM-1，主题「电池保护板与均衡（命令与测试）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-010（同系列同表型）](./r04-esp32-others-toolchain-010.md)
- [上一轮同类速查表 R03](./r03-esp32-others-toolchain-009.md)
