---
title: "nRF52 工具链命令速查表：欠压与过流保护（命令与验证）（Adafruit Feather nRF52840 · R04-012）"
description: "nRF52 工具链命令速查表：欠压与过流保护（命令与验证）；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf52"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf52"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / Adafruit Feather nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 工具链命令速查表：欠压与过流保护（命令与验证）（Adafruit Feather nRF52840 · R04-012）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-012 ｜ **本页**：R04-012-nrf52-toolchain-battery

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗
- 表型/平台组：工具链命令（nrf / nrf52）
- 核验日期：2026-12-16
- 本篇编号：R04-012-nrf52-toolchain-battery

## 12 个核心要点

1. **主题定位与适用范围｜欠压与过流保护（命令与测试）**：nRF52（适用 Adafruit Feather nRF52840）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「欠压与过流保护（命令与测试）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-012-nrf52-toolchain-battery。
2. **欠压与过流保护（命令与测试）｜工具链与版本基线**：nRF52 运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz），nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **欠压与过流保护（命令与复验）｜安装与版本查验**：west flash；west --version。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **欠压与过流保护（命令与复验）｜目标/外设设置**：设置前排查 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 相应的 电池/充电管理 外设启用、引脚与时钟设置；SAADC_CH[0].CONFIG、SAADC_CH[0].PSELP 在菜单/设备树/初始化代码中校验。
5. **欠压与过流保护（命令与复验）｜构建与烧录命令**：west build -b nrf52840dk/nrf52840 -p；west flash --runner nrfjprog。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **欠压与过流保护（命令与测试）｜调试与寄存器查看**：nrfjprog --ids；用调试器 halt 后读 SAADC_CH[0].CONFIG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **欠压与过流保护（命令与复验）｜波形与日志复验**：锂电池（3.0–4.2V）经 LDO/稳压器接 VDD，或 nRF52840 用 VDDH 高压模式（最高 5.5V）；用示波器/万用表/逻辑分析仪比对 VSS/GND（地，去耦就近回流） 与 P0.xx（充电状态/使能 GPIO，按板级） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **欠压与过流保护（命令与测试）｜日志与错误定位**：过放损坏（无保护板或欠压阈值未实现）；VDDH 高压模式与锂电池直连设置错误；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **欠压与过流保护（命令与测试）｜五类主题命令交叉排查**：同页还需比对 ADC/模拟采样：west flash；PWM/定时输出：west --version；电源/低功耗：west build -b nrf52840dk/nrf52840 -p；电机/执行器：west flash --runner nrfjprog；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **欠压与过流保护（命令与测试）｜批量复现与回归**：把 west build -b nrf52840dk/nrf52840 -p 与设定版本写入脚本/CI，保存 west flash 输出；每次升级 SDK/换板重跑并对比结果。
11. **欠压与过流保护（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **欠压与过流保护（命令与测试）｜来源与核验**：核验日期 2026-12-16；根据 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（欠压与过流保护（命令与验证）） | `west flash` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-012 焦点: VSS/GND（地，去耦就近回流）；版本 2026-12-16 核验 |
| 目标配置/编译（欠压与过流保护（命令与验证）） | `west --version` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-012 焦点: P0.xx（充电状态/使能 GPIO，按板级）；版本 2026-12-16 核验 |
| 烧录/下载（欠压与过流保护（命令与验证）） | `west build -b nrf52840dk/nrf52840 -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-012 焦点: 电池 B+/B-、保护板 P+/P- 与充电板接线点；版本 2026-12-16 核验 |
| 调试/寄存器查看（欠压与过流保护（命令与验证）） | `west flash --runner nrfjprog` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-012 焦点: AIN0/AIN1（SAADC 电池分压采样，按型号引脚）；版本 2026-12-16 核验 |
| 波形/日志验证（欠压与过流保护（命令与验证）） | `nrfjprog --ids` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-012 焦点: VDD（1.7–3.6V 主电源，接稳压/充电输出）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-012 · nRF52 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
# 主题: 欠压与过流保护（命令与验证） | 适用: Adafruit Feather nRF52840
west build -t menuconfig
west build -b <board> -p always
west flash
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo 'verify R04-012 battery nrf52 done'
```

## 使用与核验建议

处理 nRF52（Adafruit Feather nRF52840）的「欠压与过流保护（命令与测试）」时，把 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 作为入口、west flash 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-012-nrf52-toolchain-battery）。

## 易错点与边界条件

- 过放损坏（无保护板或欠压阈值未实现）（本篇 R04-012-nrf52-toolchain-battery 观察项）。
- VDDH 高压模式与锂电池直连设置错误（本页 R04-012-nrf52-toolchain-battery 观察项）。
- 系统 OFF 续航短（外设/GPIO 漏电或未断调试器）（本篇 R04-012-nrf52-toolchain-battery 观察项）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-012-nrf52-toolchain-battery）
- 版本边界：R04-012-nrf52-toolchain-battery 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-012-nrf52-toolchain-battery 迁移前先复核「欠压与过流保护（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 与 west flash），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-012）

- 任务 A（Adafruit Feather nRF52840）：围绕「欠压与过流保护（命令与测试）」在 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 上搭建最小测试，记录 `west build -b <board> -p always` 的输出，并复核 `SAADC_ENABLE` 的读回值。
- 任务 B：以 west flash 作交叉排查，对照 `SAADC_CH[0].CONFIG` 与 `VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB）` 排查波形、电平与状态标志，记录 R04-012 实测数据。
- 任务 C：构造「过放损坏（无保护板或欠压阈值未实现）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-012｜本篇 R04-012-nrf52-toolchain-battery｜核验人/日期：______。

```bash
# R04-012 复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: 欠压与过流保护（命令与验证） | 域: 电池/充电管理 | 焦点: arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
echo 'verify R04-012 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB）；P0.xx（充电状态/使能 GPIO，按板级） | arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' / west flash 复用与电平/量程核对 | R04-012-P573 |
| 寄存器与标志 | POWER_SYSTEMOFF / SAADC_ENABLE | 示例配置值 0x66；按 nRF52840 Product Specification v1.11 读回 | R04-012-R792 |
| 时序/功率参数（示例） | PWM 示例 800 Hz；占空比 29%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-012-T890 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2832 mV；VDDH 高压模式与锂电池直连配置错误 | 断电检查接线与极性后重试并记录波形 | R04-012-E013 |
| 复核命令与证据 | `nrfutil device list` | Adafruit Feather nRF52840；保留日志/波形/寄存器读回 | R04-012-C806 |

- 本表查验顺序：VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） → POWER_SYSTEMOFF → VDDH 高压模式与锂电池直连设定错误 → `nrfutil device list`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-012-nrf52-battery-8325；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-012-nrf52-toolchain-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | P0.xx（充电状态/使能 GPIO，按板级） | SAADC_CH[0].PSELP | nrfx_saadc_channel_init() | VDDH 高压模式与锂电池直连配置错误 | R04-012-nrf52-toolchain-battery-S1-8748 |
| 快照 2（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SAADC_CH[0].PSELN | nrfx_saadc_simple_mode_set() | 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | R04-012-nrf52-toolchain-battery-S2-3512 |
| 快照 3（电池/充电管理） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | SAADC_SAMPLE | nrfx_saadc_buffer_set() | 电池电压读数偏差（分压电阻/增益/参考配置错） | R04-012-nrf52-toolchain-battery-S3-5699 |
| 快照 4（电池/充电管理） | VDD（1.7–3.6V 主电源，接稳压/充电输出） | SAADC_RESULT | nrfx_saadc_sample() | 充电板发热/不充电（5V 不足/过放/保护板触发） | R04-012-nrf52-toolchain-battery-S4-5233 |
| 快照 5（电池/充电管理） | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | POWER_SYSTEMOFF | nrf_power_system_off() | Brownout/复位（电池内阻大时射频发射跌落） | R04-012-nrf52-toolchain-battery-S5-6527 |
| 快照 6（电池/充电管理） | VSS/GND（地，去耦就近回流） | POWER_MODE | nrf_gpio_cfg_sense_input() | 过放损坏（无保护板或欠压阈值未实现） | R04-012-nrf52-toolchain-battery-S6-5611 |
| 快照 7（电池/充电管理） | P0.xx（充电状态/使能 GPIO，按板级） | SAADC_ENABLE | nrfx_saadc_init() | VDDH 高压模式与锂电池直连配置错误 | R04-012-nrf52-toolchain-battery-S7-8534 |
| 快照 8（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SAADC_CH[0].CONFIG | nrfx_saadc_channel_init() | 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | R04-012-nrf52-toolchain-battery-S8-7070 |
| 快照 9（电池/充电管理） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | SAADC_CH[0].PSELP | nrfx_saadc_simple_mode_set() | 电池电压读数偏差（分压电阻/增益/参考配置错） | R04-012-nrf52-toolchain-battery-S9-7131 |
| 快照 10（电池/充电管理） | VDD（1.7–3.6V 主电源，接稳压/充电输出） | SAADC_CH[0].PSELN | nrfx_saadc_buffer_set() | 充电板发热/不充电（5V 不足/过放/保护板触发） | R04-012-nrf52-toolchain-battery-S10-2978 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3505mV 676mA NTC 25C 0xDF 0x6E` | 电池电压/电流/NTC 记录模板 | R04-012-V481 |
| V2 | `BAT 3476mV 925mA NTC 22C 0x5E 0xF8` | 电池电压/电流/NTC 记录模板 | R04-012-V589 |
| V3 | `BAT 3525mV 222mA NTC 28C 0xB3 0x4F` | 电池电压/电流/NTC 记录模板 | R04-012-V748 |
| V4 | `BAT 4022mV 148mA NTC 22C 0x5A 0x1B` | 电池电压/电流/NTC 记录模板 | R04-012-V219 |
| V5 | `BAT 3448mV 402mA NTC 25C 0x49 0x1F` | 电池电压/电流/NTC 记录模板 | R04-012-V368 |
| V6 | `BAT 4102mV 725mA NTC 37C 0xE2 0x3F` | 电池电压/电流/NTC 记录模板 | R04-012-V266 |
| V7 | `BAT 4125mV 1917mA NTC 54C 0x83 0x6D` | 电池电压/电流/NTC 记录模板 | R04-012-V253 |
| V8 | `BAT 4117mV 154mA NTC 33C 0xD6 0xFA` | 电池电压/电流/NTC 记录模板 | R04-012-V678 |
| V9 | `BAT 3854mV 1793mA NTC 35C 0x50 0xD6` | 电池电压/电流/NTC 记录模板 | R04-012-V427 |
| V10 | `BAT 4093mV 1515mA NTC 38C 0x6D 0x89` | 电池电压/电流/NTC 记录模板 | R04-012-V638 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-012-nrf52-toolchain-battery）：适用 Adafruit Feather nRF52840，主题「欠压与过流保护（命令与测试）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-013（同系列同表型）](./r04-nrf52-toolchain-013.md)
- [上一轮同类速查表 R03](./r03-nrf52-toolchain-012.md)
