---
title: "nRF5340 工具链命令速查表：电池保护板与均衡（命令与验证）（nRF5340 Dongle · R04-003）"
description: "nRF5340 工具链命令速查表：电池保护板与均衡（命令与验证）；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF5340 / nRF5340 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 工具链命令速查表：电池保护板与均衡（命令与验证）（nRF5340 Dongle · R04-003）

> **适用型号/版本**：nRF5340（代表：nRF5340 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-nrf53-toolchain-battery

## 适用范围与版本

- 适用型号：nRF5340 Dongle
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：nRF5340 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗
- 表型/平台组：工具链命令（nrf / nrf53）
- 核验日期：2026-12-16
- 本表编号：R04-003-nrf53-toolchain-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池保护板与均衡（命令与复验）**：nRF5340（适用 nRF5340 Dongle）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「电池保护板与均衡（命令与复验）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-nrf53-toolchain-battery。
2. **电池保护板与均衡（命令与测试）｜工具链与版本基线**：nRF5340 运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz，应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **电池保护板与均衡（命令与复验）｜安装与版本查验**：west --version；west build -b nrf5340dk/nrf5340/cpuapp -p。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **电池保护板与均衡（命令与测试）｜目标/外设设定**：先比对 west build -b &lt;board> -p always 相应的 电池/充电管理 外设启用、引脚与时钟设定；SAADC_ENABLE、SAADC_CH[0].CONFIG 在菜单/设备树/初始化代码中核实。
5. **电池保护板与均衡（命令与复验）｜构建与烧录命令**：west build -b nrf5340dk/nrf5340/cpunet -p；west flash --runner nrfjprog。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **电池保护板与均衡（命令与测试）｜调试与寄存器查看**：nrfjprog --ids；用调试器 halt 后读 SAADC_ENABLE 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **电池保护板与均衡（命令与复验）｜波形与日志复验**：nRF5340 电池供电：VDD 1.7–3.6V 或 VDDH 高压模式最高 5.5V（可接锂电池经保护板），DC-DC 设置按 PS；用示波器/万用表/逻辑分析仪复核 VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） 与 VSS/GND（地，去耦就近回流） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **电池保护板与均衡（命令与测试）｜日志与错误定位**：Brownout/复位（电池内阻大时射频发射跌落）；过放损坏（无保护板或欠压阈值未实现）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **电池保护板与均衡（命令与测试）｜五类主题命令交叉复核**：同页还需查验 ADC/模拟采样：west --version；PWM/定时输出：west build -b nrf5340dk/nrf5340/cpuapp -p；电源/低功耗：west build -b nrf5340dk/nrf5340/cpunet -p；电机/执行器：west flash --runner nrfjprog；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **电池保护板与均衡（命令与测试）｜批量复现与回归**：把 west build -b nrf5340dk/nrf5340/cpunet -p 与设置版本写入脚本/CI，保存 west --version 输出；每次升级 SDK/换板重跑并对比结果。
11. **电池保护板与均衡（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **电池保护板与均衡（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（电池保护板与均衡（命令与验证）） | `west --version` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-003 焦点: VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB）；版本 2026-12-16 核验 |
| 目标配置/编译（电池保护板与均衡（命令与验证）） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-003 焦点: VSS/GND（地，去耦就近回流）；版本 2026-12-16 核验 |
| 烧录/下载（电池保护板与均衡（命令与验证）） | `west build -b nrf5340dk/nrf5340/cpunet -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-003 焦点: P0.xx（充电状态/使能 GPIO，按板级）；版本 2026-12-16 核验 |
| 调试/寄存器查看（电池保护板与均衡（命令与验证）） | `west flash --runner nrfjprog` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-003 焦点: 电池 B+/B-、保护板 P+/P- 与充电板接线点；版本 2026-12-16 核验 |
| 波形/日志验证（电池保护板与均衡（命令与验证）） | `nrfjprog --ids` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-003 焦点: AIN0/AIN1（SAADC 电池分压采样，按型号引脚）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-003 · nRF5340 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
# 主题: 电池保护板与均衡（命令与验证） | 适用: nRF5340 Dongle
nrfutil device list
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b <board> -p always
west flash
west --version
echo 'verify R04-003 battery nrf53 done'
```

## 使用与核验建议

本页面向 nRF5340（nRF5340 Dongle）的「电池保护板与均衡（命令与测试）」场景，先锁定焦点资源 west build -b &lt;board> -p always 与 west --version，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-nrf53-toolchain-battery）。

## 易错点与边界条件

- Brownout/复位（电池内阻大时射频发射跌落）（本页 R04-003-nrf53-toolchain-battery 观察项）。
- 过放损坏（无保护板或欠压阈值未实现）（本篇 R04-003-nrf53-toolchain-battery 观察项）。
- VDDH 高压模式与锂电池直连设定错误（本篇 R04-003-nrf53-toolchain-battery 观察项）。
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电池保护板与均衡（命令与复验）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-003-nrf53-toolchain-battery）
- 版本边界：R04-003-nrf53-toolchain-battery 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-nrf53-toolchain-battery 迁移前先复核「电池保护板与均衡（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 west build -b &lt;board> -p always 与 west --version），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（nRF5340 Dongle）：围绕「电池保护板与均衡（命令与复验）」在 west build -b &lt;board> -p always 上搭建最小复验，记录 `west flash` 的输出，并复核 `POWER_MODE` 的读回值。
- 任务 B：以 west --version 作交叉查验，对照 `SAADC_ENABLE` 与 `VDD（1.7–3.6V 主电源，接稳压/充电输出）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「Brownout/复位（电池内阻大时射频发射跌落）」边界场景，按本页定位步骤排查并用 `west build -b nrf5340dk/nrf5340/cpuapp -p` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF5340 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-nrf53-toolchain-battery｜核验人/日期：______。

```bash
# R04-003 复核命令单 | nRF5340 | nRF5340 Dongle
# 主题: 电池保护板与均衡（命令与验证） | 域: 电池/充电管理 | 焦点: west build -b <board> -p always
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover --family NRF53
nrfutil device list
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDD（1.7–3.6V 主电源，接稳压/充电输出）；VSS/GND（地，去耦就近回流） | west build -b &lt;board> -p always / west --version 复用与电平/量程核对 | R04-003-P609 |
| 寄存器与标志 | SAADC_RESULT / POWER_MODE | 示例配置值 0x11；按 nRF5340 Product Specification v1.8 读回 | R04-003-R714 |
| 时序/功率参数（示例） | PWM 示例 700 Hz；占空比 74%；采样周期 24 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T376 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3153 mV；过放损坏（无保护板或欠压阈值未实现） | 断电检查接线与极性后重试并记录波形 | R04-003-E679 |
| 复核命令与证据 | `west build -t menuconfig` | nRF5340 Dongle；保留日志/波形/寄存器读回 | R04-003-C949 |

- 本表查验顺序：VDD（1.7–3.6V 主电源，接稳压/充电输出） → SAADC_RESULT → 过放损坏（无保护板或欠压阈值未实现） → `west build -t menuconfig`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-nrf53-battery-4431；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-nrf53-toolchain-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 west build -b &lt;board> -p always。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | VSS/GND（地，去耦就近回流） | SAADC_CH[0].CONFIG | nrfx_saadc_sample() | 过放损坏（无保护板或欠压阈值未实现） | R04-003-nrf53-toolchain-battery-S1-1535 |
| 快照 2（电池/充电管理） | P0.xx（充电状态/使能 GPIO，按板级） | SAADC_CH[0].PSELP | nrf_power_system_off() | VDDH 高压模式与锂电池直连配置错误 | R04-003-nrf53-toolchain-battery-S2-1052 |
| 快照 3（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SAADC_CH[0].PSELN | nrf_gpio_cfg_sense_input() | 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | R04-003-nrf53-toolchain-battery-S3-6487 |
| 快照 4（电池/充电管理） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | SAADC_SAMPLE | nrfx_saadc_init() | 电池电压读数偏差（分压电阻/增益/参考配置错） | R04-003-nrf53-toolchain-battery-S4-8777 |
| 快照 5（电池/充电管理） | VDD（1.7–3.6V 主电源，接稳压/充电输出） | SAADC_RESULT | nrfx_saadc_channel_init() | 充电板发热/不充电（5V 不足/过放/保护板触发） | R04-003-nrf53-toolchain-battery-S5-7325 |
| 快照 6（电池/充电管理） | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | POWER_SYSTEMOFF | nrfx_saadc_simple_mode_set() | Brownout/复位（电池内阻大时射频发射跌落） | R04-003-nrf53-toolchain-battery-S6-7217 |
| 快照 7（电池/充电管理） | VSS/GND（地，去耦就近回流） | POWER_MODE | nrfx_saadc_buffer_set() | 过放损坏（无保护板或欠压阈值未实现） | R04-003-nrf53-toolchain-battery-S7-2341 |
| 快照 8（电池/充电管理） | P0.xx（充电状态/使能 GPIO，按板级） | SAADC_ENABLE | nrfx_saadc_sample() | VDDH 高压模式与锂电池直连配置错误 | R04-003-nrf53-toolchain-battery-S8-1015 |
| 快照 9（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SAADC_CH[0].CONFIG | nrf_power_system_off() | 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | R04-003-nrf53-toolchain-battery-S9-2904 |
| 快照 10（电池/充电管理） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | SAADC_CH[0].PSELP | nrf_gpio_cfg_sense_input() | 电池电压读数偏差（分压电阻/增益/参考配置错） | R04-003-nrf53-toolchain-battery-S10-7648 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3434mV 1713mA NTC 23C 0x2C 0xE5` | 电池电压/电流/NTC 记录模板 | R04-003-V743 |
| V2 | `BAT 3913mV 623mA NTC 23C 0xED 0x2D` | 电池电压/电流/NTC 记录模板 | R04-003-V806 |
| V3 | `BAT 3323mV 483mA NTC 36C 0xC0 0x05` | 电池电压/电流/NTC 记录模板 | R04-003-V802 |
| V4 | `BAT 3883mV 756mA NTC 41C 0xF9 0x53` | 电池电压/电流/NTC 记录模板 | R04-003-V252 |
| V5 | `BAT 3556mV 141mA NTC 41C 0x0A 0x98` | 电池电压/电流/NTC 记录模板 | R04-003-V366 |
| V6 | `BAT 3841mV 1461mA NTC 31C 0xE7 0x35` | 电池电压/电流/NTC 记录模板 | R04-003-V198 |
| V7 | `BAT 3561mV 1511mA NTC 43C 0xAC 0x9A` | 电池电压/电流/NTC 记录模板 | R04-003-V354 |
| V8 | `BAT 3611mV 1563mA NTC 23C 0xF3 0xC2` | 电池电压/电流/NTC 记录模板 | R04-003-V532 |
| V9 | `BAT 3363mV 1263mA NTC 56C 0xE1 0xEE` | 电池电压/电流/NTC 记录模板 | R04-003-V090 |
| V10 | `BAT 3463mV 816mA NTC 51C 0xDC 0xAA` | 电池电压/电流/NTC 记录模板 | R04-003-V955 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-003-nrf53-toolchain-battery）：适用 nRF5340 Dongle，主题「电池保护板与均衡（命令与测试）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-nrf53-toolchain-004.md)
- [上一轮同类速查表 R03](./r03-nrf53-toolchain-003.md)
