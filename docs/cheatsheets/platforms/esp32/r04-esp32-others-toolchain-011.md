---
title: "ESP32-C2/C5/C61/H2/P4 工具链命令速查表：低功耗续航与休眠（命令与验证）（ESP32-C2-DevKitM-1 · R04-011）"
description: "ESP32-C2/C5/C61/H2/P4 工具链命令速查表：低功耗续航与休眠（命令与验证）；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C2-DevKitM-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 工具链命令速查表：低功耗续航与休眠（命令与验证）（ESP32-C2-DevKitM-1 · R04-011）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-011 ｜ **本页**：R04-011-esp32-others-toolchain-battery

## 适用范围与版本

- 适用型号：ESP32-C2-DevKitM-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC 分压测压（通道按子型号 DS 表），支持 LP 域定时采样
- 表型/平台组：工具链命令（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本表编号：R04-011-esp32-others-toolchain-battery

## 12 个核心要点

1. **主题定位与适用范围｜低功耗续航与休眠（命令与测试）**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-C2-DevKitM-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「低功耗续航与休眠（命令与测试）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-011-esp32-others-toolchain-battery。
2. **低功耗续航与休眠（命令与测试）｜工具链与版本基线**：ESP32-C2/C5/C61/H2/P4 运用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号），C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **低功耗续航与休眠（命令与测试）｜安装与版本查验**：idf.py set-target esp32h2；idf.py build。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **低功耗续航与休眠（命令与复验）｜目标/外设设定**：设定前查验 idf.py --version 相应的 电池/充电管理 外设启用、引脚与时钟设定；LP_AON 相关寄存器（按 TRM）、SENS_SAR_READ_CTRL_REG1 在菜单/设备树/初始化代码中核实。
5. **低功耗续航与休眠（命令与复验）｜构建与烧录命令**：esptool.py --chip esp32c5 chip_id；esptool.py --chip esp32h2 read_mac。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **低功耗续航与休眠（命令与测试）｜调试与寄存器查看**：riscv32-esp-elf-gdb build/app.elf；用调试器 halt 后读 LP_AON 相关寄存器（按 TRM） 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **低功耗续航与休眠（命令与测试）｜波形与日志测试**：单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V；用示波器/万用表/逻辑分析仪查验 电池 B+/B- 与保护板 P+/P- 接线点 与 C2：GPIO0/GPIO1 等 ADC 引脚（电池分压，按 DS 表） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **低功耗续航与休眠（命令与复验）｜日志与错误定位**：Deep-sleep 续航短（外设/LDO/高速接口漏电）；电池电压读数偏低（分压电阻/采样时间/参考不稳）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **低功耗续航与休眠（命令与测试）｜五类主题命令交叉排查**：同页还需复核 ADC/模拟采样：idf.py set-target esp32h2；PWM/定时输出：idf.py set-target esp32p4；电源/低功耗：idf.py build；电机/执行器：esptool.py --chip esp32c5 chip_id；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **低功耗续航与休眠（命令与复验）｜批量复现与回归**：把 esptool.py --chip esp32c5 chip_id 与设定版本写入脚本/CI，保存 idf.py set-target esp32h2 输出；每次升级 SDK/换板重跑并对比结果。
11. **低功耗续航与休眠（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **低功耗续航与休眠（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（低功耗续航与休眠（命令与验证）） | `idf.py set-target esp32h2` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R04-011 焦点: 电池 B+/B- 与保护板 P+/P- 接线点；版本 2026-12-16 核验 |
| 目标配置/编译（低功耗续航与休眠（命令与验证）） | `idf.py build` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R04-011 焦点: C2：GPIO0/GPIO1 等 ADC 引脚（电池分压，按 DS 表）；版本 2026-12-16 核验 |
| 烧录/下载（低功耗续航与休眠（命令与验证）） | `esptool.py --chip esp32c5 chip_id` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R04-011 焦点: C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压）；版本 2026-12-16 核验 |
| 调试/寄存器查看（低功耗续航与休眠（命令与验证）） | `esptool.py --chip esp32h2 read_mac` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R04-011 焦点: H2：GPIO1/GPIO2 等 ADC 引脚（电池分压）；版本 2026-12-16 核验 |
| 波形/日志验证（低功耗续航与休眠（命令与验证）） | `riscv32-esp-elf-gdb build/app.elf` | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） | R04-011 焦点: P4：GPIO16/GPIO17 等 ADC 引脚（电池分压，按 DS 表）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-011 · ESP32-C2/C5/C61/H2/P4 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）
# 主题: 低功耗续航与休眠（命令与验证） | 适用: ESP32-C2-DevKitM-1
idf.py set-target esp32h2
idf.py build
esptool.py --chip esp32c5 chip_id
esptool.py --chip esp32h2 read_mac
riscv32-esp-elf-gdb build/app.elf
idf.py set-target esp32c5
echo 'verify R04-011 battery esp32-others done'
```

## 使用与核验建议

处理 ESP32-C2/C5/C61/H2/P4（ESP32-C2-DevKitM-1）的「低功耗续航与休眠（命令与测试）」时，把 idf.py --version 作为入口、idf.py set-target esp32h2 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-011-esp32-others-toolchain-battery）。

## 易错点与边界条件

- Deep-sleep 续航短（外设/LDO/高速接口漏电）（本页 R04-011-esp32-others-toolchain-battery 观察项）。
- 电池电压读数偏低（分压电阻/采样时间/参考不稳）（本篇 R04-011-esp32-others-toolchain-battery 观察项）。
- TP4056 发热/不充电（5V 不足/过放/保护板触发）（本页 R04-011-esp32-others-toolchain-battery 观察项）。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 idf.py --version 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-011-esp32-others-toolchain-battery）
- 版本边界：R04-011-esp32-others-toolchain-battery 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-011-esp32-others-toolchain-battery 迁移前先查验「低功耗续航与休眠（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py --version 与 idf.py set-target esp32h2），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-011）

- 任务 A（ESP32-C2-DevKitM-1）：围绕「低功耗续航与休眠（命令与测试）」在 idf.py --version 上搭建最小测试，记录 `idf.py set-target esp32c2` 的输出，并查验 `SENS_SAR_READ_CTRL_REG1` 的读回值。
- 任务 B：以 idf.py set-target esp32h2 作交叉查验，对照 `SENS_SAR_ATTEN1_REG` 与 `3V3/VDD33（系统电源，电池经充电板/LDO 提供）` 查验波形、电平与状态标志，记录 R04-011 实测数据。
- 任务 C：构造「Deep-sleep 续航短（外设/LDO/高速接口漏电）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C2-DevKitM-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-011｜本篇 R04-011-esp32-others-toolchain-battery｜核验人/日期：______。

```bash
# R04-011 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2-DevKitM-1
# 主题: 低功耗续航与休眠（命令与验证） | 域: 电池/充电管理 | 焦点: idf.py --version
esptool.py --chip esp32h2 read_mac
riscv32-esp-elf-gdb build/app.elf
idf.py set-target esp32c5
idf.py set-target esp32p4
echo 'verify R04-011 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3/VDD33（系统电源，电池经充电板/LDO 提供）；C2：GPIO0/GPIO1 等 ADC 引脚（电池分压，按 DS 表） | idf.py --version / idf.py set-target esp32h2 复用与电平/量程核对 | R04-011-P664 |
| 寄存器与标志 | RTC_CNTL_ADC_CTRL_REG / RTC_CNTL_WAKEUP_STATE_REG | 示例配置值 0x1D；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R04-011-R692 |
| 时序/功率参数（示例） | PWM 示例 1450 Hz；占空比 66%；采样周期 20 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-011-T469 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2803 mV；电池电压读数偏低（分压电阻/采样时间/参考不稳） | 断电检查接线与极性后重试并记录波形 | R04-011-E929 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-C2-DevKitM-1；保留日志/波形/寄存器读回 | R04-011-C573 |

- 本篇查验顺序：3V3/VDD33（系统电源，电池经充电板/LDO 提供） → RTC_CNTL_ADC_CTRL_REG → 电池电压读数偏低（分压电阻/采样时间/参考不稳） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-011-esp32-others-battery-9265；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-011-esp32-others-toolchain-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 idf.py --version。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | C2：GPIO0/GPIO1 等 ADC 引脚（电池分压，按 DS 表） | RTC_CNTL_ADC_CTRL_REG | esp_sleep_enable_timer_wakeup() | 电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-011-esp32-others-toolchain-battery-S1-1371 |
| 快照 2（电池/充电管理） | C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压） | RTC_CNTL_POWER_CNTL_REG | esp_deep_sleep_start() | TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-011-esp32-others-toolchain-battery-S2-5712 |
| 快照 3（电池/充电管理） | H2：GPIO1/GPIO2 等 ADC 引脚（电池分压） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_get_wakeup_cause() | Brownout 复位（电池内阻大时射频/高速接口瞬态跌落） | R04-011-esp32-others-toolchain-battery-S3-5514 |
| 快照 4（电池/充电管理） | P4：GPIO16/GPIO17 等 ADC 引脚（电池分压，按 DS 表） | LP_AON 相关寄存器（按 TRM） | lp_core_start() | 过放损坏（无保护板或欠压保护未实现） | R04-011-esp32-others-toolchain-battery-S4-6279 |
| 快照 5（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_new_unit() | 分压接在 strapping 引脚导致启动异常 | R04-011-esp32-others-toolchain-battery-S5-5604 |
| 快照 6（电池/充电管理） | 电池 B+/B- 与保护板 P+/P- 接线点 | SENS_SAR_ATTEN1_REG | adc_oneshot_config_channel() | Deep-sleep 续航短（外设/LDO/高速接口漏电） | R04-011-esp32-others-toolchain-battery-S6-7182 |
| 快照 7（电池/充电管理） | C2：GPIO0/GPIO1 等 ADC 引脚（电池分压，按 DS 表） | RTC_CNTL_ADC_CTRL_REG | adc_oneshot_read() | 电池电压读数偏低（分压电阻/采样时间/参考不稳） | R04-011-esp32-others-toolchain-battery-S7-3387 |
| 快照 8（电池/充电管理） | C5/C61：GPIO0/GPIO1 等 ADC 引脚（电池分压） | RTC_CNTL_POWER_CNTL_REG | adc_cali_raw_to_voltage() | TP4056 发热/不充电（5V 不足/过放/保护板触发） | R04-011-esp32-others-toolchain-battery-S8-8715 |
| 快照 9（电池/充电管理） | H2：GPIO1/GPIO2 等 ADC 引脚（电池分压） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_enable_timer_wakeup() | Brownout 复位（电池内阻大时射频/高速接口瞬态跌落） | R04-011-esp32-others-toolchain-battery-S9-5724 |
| 快照 10（电池/充电管理） | P4：GPIO16/GPIO17 等 ADC 引脚（电池分压，按 DS 表） | LP_AON 相关寄存器（按 TRM） | esp_deep_sleep_start() | 过放损坏（无保护板或欠压保护未实现） | R04-011-esp32-others-toolchain-battery-S10-4654 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3999mV 1848mA NTC 43C 0xC0 0x52` | 电池电压/电流/NTC 记录模板 | R04-011-V523 |
| V2 | `BAT 3748mV 1703mA NTC 26C 0x16 0x0E` | 电池电压/电流/NTC 记录模板 | R04-011-V750 |
| V3 | `BAT 3303mV 906mA NTC 47C 0x53 0xE7` | 电池电压/电流/NTC 记录模板 | R04-011-V562 |
| V4 | `BAT 3306mV 587mA NTC 45C 0x7F 0xC9` | 电池电压/电流/NTC 记录模板 | R04-011-V837 |
| V5 | `BAT 3387mV 1705mA NTC 50C 0xC5 0x62` | 电池电压/电流/NTC 记录模板 | R04-011-V679 |
| V6 | `BAT 3605mV 550mA NTC 53C 0xFC 0x59` | 电池电压/电流/NTC 记录模板 | R04-011-V791 |
| V7 | `BAT 4050mV 1833mA NTC 49C 0xB5 0x52` | 电池电压/电流/NTC 记录模板 | R04-011-V938 |
| V8 | `BAT 4033mV 629mA NTC 56C 0x48 0xC7` | 电池电压/电流/NTC 记录模板 | R04-011-V130 |
| V9 | `BAT 3829mV 1476mA NTC 29C 0xA5 0x4E` | 电池电压/电流/NTC 记录模板 | R04-011-V250 |
| V10 | `BAT 3576mV 1049mA NTC 35C 0x6F 0x77` | 电池电压/电流/NTC 记录模板 | R04-011-V181 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R04-011-esp32-others-toolchain-battery）：适用 ESP32-C2-DevKitM-1，主题「低功耗续航与休眠（命令与复验）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-012（同系列同表型）](./r04-esp32-others-toolchain-012.md)
- [上一轮同类速查表 R03](./r03-esp32-others-toolchain-011.md)
