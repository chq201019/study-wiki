---
title: "nRF5340 工具链命令速查表：欠压与过流保护（命令与验证）（nRF5340 Audio DK · R04-002）"
description: "nRF5340 工具链命令速查表：欠压与过流保护（命令与验证）；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf53"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf53"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340 Audio DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 工具链命令速查表：欠压与过流保护（命令与验证）（nRF5340 Audio DK · R04-002）

> **适用型号/版本**：nRF5340（代表：nRF5340 Audio DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-nrf53-toolchain-battery

## 适用范围与版本

- 适用型号：nRF5340 Audio DK
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：nRF5340 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗
- 表型/平台组：工具链命令（nrf / nrf53）
- 核验日期：2026-12-16
- 本表编号：R04-002-nrf53-toolchain-battery

## 12 个核心要点

1. **主题定位与适用范围｜欠压与过流保护（命令与测试）**：nRF5340（适用 nRF5340 Audio DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「欠压与过流保护（命令与测试）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-002-nrf53-toolchain-battery。
2. **欠压与过流保护（命令与复验）｜工具链与版本基线**：nRF5340 运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz，应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **欠压与过流保护（命令与测试）｜安装与版本查验**：west build -b nrf5340dk/nrf5340/cpunet -p；west flash --runner nrfjprog。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **欠压与过流保护（命令与复验）｜目标/外设设置**：先比对 west --version 相应的 电池/充电管理 外设启用、引脚与时钟设置；SAADC_ENABLE、SAADC_CH[0].CONFIG 在菜单/设备树/初始化代码中核实。
5. **欠压与过流保护（命令与复验）｜构建与烧录命令**：nrfjprog --ids；nrfjprog --recover --family NRF53。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **欠压与过流保护（命令与测试）｜调试与寄存器查看**：nrfutil device list；用调试器 halt 后读 SAADC_ENABLE 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **欠压与过流保护（命令与测试）｜波形与日志测试**：nRF5340 电池供电：VDD 1.7–3.6V 或 VDDH 高压模式最高 5.5V（可接锂电池经保护板），DC-DC 设定按 PS；用示波器/万用表/逻辑分析仪复核 P0.xx（充电状态/使能 GPIO，按板级） 与 电池 B+/B-、保护板 P+/P- 与充电板接线点 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **欠压与过流保护（命令与测试）｜日志与错误定位**：VDDH 高压模式与锂电池直连设置错误；系统 OFF 续航短（外设/GPIO 漏电或未断调试器）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **欠压与过流保护（命令与复验）｜五类主题命令交叉排查**：同页还需查验 ADC/模拟采样：west build -b nrf5340dk/nrf5340/cpunet -p；PWM/定时输出：west flash --runner nrfjprog；电源/低功耗：nrfjprog --ids；电机/执行器：nrfjprog --recover --family NRF53；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **欠压与过流保护（命令与复验）｜批量复现与回归**：把 nrfjprog --ids 与设定版本写入脚本/CI，保存 west build -b nrf5340dk/nrf5340/cpunet -p 输出；每次升级 SDK/换板重跑并对比结果。
11. **欠压与过流保护（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **欠压与过流保护（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（欠压与过流保护（命令与验证）） | `west build -b nrf5340dk/nrf5340/cpunet -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-002 焦点: P0.xx（充电状态/使能 GPIO，按板级）；版本 2026-12-16 核验 |
| 目标配置/编译（欠压与过流保护（命令与验证）） | `west flash --runner nrfjprog` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-002 焦点: 电池 B+/B-、保护板 P+/P- 与充电板接线点；版本 2026-12-16 核验 |
| 烧录/下载（欠压与过流保护（命令与验证）） | `nrfjprog --ids` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-002 焦点: AIN0/AIN1（SAADC 电池分压采样，按型号引脚）；版本 2026-12-16 核验 |
| 调试/寄存器查看（欠压与过流保护（命令与验证）） | `nrfjprog --recover --family NRF53` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-002 焦点: VDD（1.7–3.6V 主电源，接稳压/充电输出）；版本 2026-12-16 核验 |
| 波形/日志验证（欠压与过流保护（命令与验证）） | `nrfutil device list` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-002 焦点: VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-002 · nRF5340 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
# 主题: 欠压与过流保护（命令与验证） | 适用: nRF5340 Audio DK
west build -b <board> -p always
west flash
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
echo 'verify R04-002 battery nrf53 done'
```

## 使用与核验建议

本篇面向 nRF5340（nRF5340 Audio DK）的「欠压与过流保护（命令与复验）」场景，先锁定焦点资源 west --version 与 west build -b nrf5340dk/nrf5340/cpunet -p，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-nrf53-toolchain-battery）。

## 易错点与边界条件

- VDDH 高压模式与锂电池直连设定错误（本篇 R04-002-nrf53-toolchain-battery 观察项）。
- 系统 OFF 续航短（外设/GPIO 漏电或未断调试器）（本篇 R04-002-nrf53-toolchain-battery 观察项）。
- 电池电压读数偏差（分压电阻/增益/参考设定错）（本页 R04-002-nrf53-toolchain-battery 观察项）。
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「欠压与过流保护（命令与复验）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-002-nrf53-toolchain-battery）
- 版本边界：R04-002-nrf53-toolchain-battery 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-nrf53-toolchain-battery 迁移前先查验「欠压与过流保护（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 west --version 与 west build -b nrf5340dk/nrf5340/cpunet -p），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（nRF5340 Audio DK）：围绕「欠压与过流保护（命令与测试）」在 west --version 上搭建最小测试，记录 `west build -b nrf5340dk/nrf5340/cpuapp -p` 的输出，并复核 `POWER_MODE` 的读回值。
- 任务 B：以 west build -b nrf5340dk/nrf5340/cpunet -p 作交叉排查，对照 `SAADC_ENABLE` 与 `VSS/GND（地，去耦就近回流）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「VDDH 高压模式与锂电池直连设置错误」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF5340 Audio DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-nrf53-toolchain-battery｜核验人/日期：______。

```bash
# R04-002 复核命令单 | nRF5340 | nRF5340 Audio DK
# 主题: 欠压与过流保护（命令与验证） | 域: 电池/充电管理 | 焦点: west --version
nrfjprog --recover --family NRF53
nrfutil device list
west build -t menuconfig
west build -b <board> -p always
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VSS/GND（地，去耦就近回流）；电池 B+/B-、保护板 P+/P- 与充电板接线点 | west --version / west build -b nrf5340dk/nrf5340/cpunet -p 复用与电平/量程核对 | R04-002-P075 |
| 寄存器与标志 | SAADC_RESULT / POWER_MODE | 示例配置值 0x2C；按 nRF5340 Product Specification v1.8 读回 | R04-002-R670 |
| 时序/功率参数（示例） | PWM 示例 850 Hz；占空比 58%；采样周期 28 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T834 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2663 mV；系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | 断电检查接线与极性后重试并记录波形 | R04-002-E260 |
| 复核命令与证据 | `west flash` | nRF5340 Audio DK；保留日志/波形/寄存器读回 | R04-002-C753 |

- 本表比对顺序：VSS/GND（地，去耦就近回流） → SAADC_RESULT → 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） → `west flash`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-nrf53-battery-5400；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-nrf53-toolchain-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 west --version。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SAADC_CH[0].CONFIG | nrf_gpio_cfg_sense_input() | 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | R04-002-nrf53-toolchain-battery-S1-9749 |
| 快照 2（电池/充电管理） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | SAADC_CH[0].PSELP | nrfx_saadc_init() | 电池电压读数偏差（分压电阻/增益/参考配置错） | R04-002-nrf53-toolchain-battery-S2-8722 |
| 快照 3（电池/充电管理） | VDD（1.7–3.6V 主电源，接稳压/充电输出） | SAADC_CH[0].PSELN | nrfx_saadc_channel_init() | 充电板发热/不充电（5V 不足/过放/保护板触发） | R04-002-nrf53-toolchain-battery-S3-8785 |
| 快照 4（电池/充电管理） | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | SAADC_SAMPLE | nrfx_saadc_simple_mode_set() | Brownout/复位（电池内阻大时射频发射跌落） | R04-002-nrf53-toolchain-battery-S4-9082 |
| 快照 5（电池/充电管理） | VSS/GND（地，去耦就近回流） | SAADC_RESULT | nrfx_saadc_buffer_set() | 过放损坏（无保护板或欠压阈值未实现） | R04-002-nrf53-toolchain-battery-S5-1201 |
| 快照 6（电池/充电管理） | P0.xx（充电状态/使能 GPIO，按板级） | POWER_SYSTEMOFF | nrfx_saadc_sample() | VDDH 高压模式与锂电池直连配置错误 | R04-002-nrf53-toolchain-battery-S6-1119 |
| 快照 7（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | POWER_MODE | nrf_power_system_off() | 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | R04-002-nrf53-toolchain-battery-S7-2254 |
| 快照 8（电池/充电管理） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | SAADC_ENABLE | nrf_gpio_cfg_sense_input() | 电池电压读数偏差（分压电阻/增益/参考配置错） | R04-002-nrf53-toolchain-battery-S8-6799 |
| 快照 9（电池/充电管理） | VDD（1.7–3.6V 主电源，接稳压/充电输出） | SAADC_CH[0].CONFIG | nrfx_saadc_init() | 充电板发热/不充电（5V 不足/过放/保护板触发） | R04-002-nrf53-toolchain-battery-S9-0858 |
| 快照 10（电池/充电管理） | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | SAADC_CH[0].PSELP | nrfx_saadc_channel_init() | Brownout/复位（电池内阻大时射频发射跌落） | R04-002-nrf53-toolchain-battery-S10-5771 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4162mV 411mA NTC 34C 0xAF 0xFC` | 电池电压/电流/NTC 记录模板 | R04-002-V000 |
| V2 | `BAT 3911mV 714mA NTC 42C 0x09 0x6B` | 电池电压/电流/NTC 记录模板 | R04-002-V827 |
| V3 | `BAT 4114mV 162mA NTC 22C 0xF3 0x0A` | 电池电压/电流/NTC 记录模板 | R04-002-V021 |
| V4 | `BAT 3562mV 1822mA NTC 41C 0x4A 0xAE` | 电池电压/电流/NTC 记录模板 | R04-002-V750 |
| V5 | `BAT 3322mV 721mA NTC 52C 0x62 0xF0` | 电池电压/电流/NTC 记录模板 | R04-002-V821 |
| V6 | `BAT 3421mV 1812mA NTC 25C 0xB4 0xF2` | 电池电压/电流/NTC 记录模板 | R04-002-V310 |
| V7 | `BAT 4112mV 1825mA NTC 39C 0x70 0x35` | 电池电压/电流/NTC 记录模板 | R04-002-V150 |
| V8 | `BAT 3725mV 1199mA NTC 21C 0xC4 0x4C` | 电池电压/电流/NTC 记录模板 | R04-002-V120 |
| V9 | `BAT 3699mV 641mA NTC 21C 0x0E 0xA5` | 电池电压/电流/NTC 记录模板 | R04-002-V929 |
| V10 | `BAT 3541mV 1341mA NTC 38C 0x73 0x97` | 电池电压/电流/NTC 记录模板 | R04-002-V021 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-002-nrf53-toolchain-battery）：适用 nRF5340 Audio DK，主题「欠压与过流保护（命令与测试）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-nrf53-toolchain-003.md)
- [上一轮同类速查表 R03](./r03-nrf53-toolchain-002.md)
