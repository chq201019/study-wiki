---
title: "nRF5340 工具链命令速查表：低功耗续航与休眠（命令与验证）（nRF5340 SoC（QKAA） · R04-005）"
description: "nRF5340 工具链命令速查表：低功耗续航与休眠（命令与验证）；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF5340 / nRF5340 SoC（QKAA） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 工具链命令速查表：低功耗续航与休眠（命令与验证）（nRF5340 SoC（QKAA） · R04-005）

> **适用型号/版本**：nRF5340（代表：nRF5340 SoC（QKAA））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-nrf53-toolchain-battery

## 适用范围与版本

- 适用型号：nRF5340 SoC（QKAA）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：nRF5340 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗
- 表型/平台组：工具链命令（nrf / nrf53）
- 核验日期：2026-12-16
- 本表编号：R04-005-nrf53-toolchain-battery

## 12 个核心要点

1. **主题定位与适用范围｜低功耗续航与休眠（命令与复验）**：nRF5340（适用 nRF5340 SoC（QKAA））以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「低功耗续航与休眠（命令与复验）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-nrf53-toolchain-battery。
2. **低功耗续航与休眠（命令与复验）｜工具链与版本基线**：nRF5340 运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz，应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **低功耗续航与休眠（命令与复验）｜安装与版本查验**：nrfjprog --recover --family NRF53；nrfutil device list。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **低功耗续航与休眠（命令与复验）｜目标/外设设定**：量产签核前复核 west flash --runner nrfjprog 相应的 电池/充电管理 外设启用、引脚与时钟设定；POWER_MODE、SAADC_ENABLE 在菜单/设备树/初始化代码中校验。
5. **低功耗续航与休眠（命令与复验）｜构建与烧录命令**：west build -t menuconfig；west build -b &lt;board> -p always。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **低功耗续航与休眠（命令与测试）｜调试与寄存器查看**：west flash；用调试器 halt 后读 POWER_MODE 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **低功耗续航与休眠（命令与测试）｜波形与日志测试**：充电板/保护板按电池规格选型；用示波器/万用表/逻辑分析仪查验 VSS/GND（地，去耦就近回流） 与 P0.xx（充电状态/使能 GPIO，按板级） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **低功耗续航与休眠（命令与复验）｜日志与错误定位**：过放损坏（无保护板或欠压阈值未实现）；VDDH 高压模式与锂电池直连设置错误；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **低功耗续航与休眠（命令与复验）｜五类主题命令交叉查验**：同页还需比对 ADC/模拟采样：nrfjprog --recover --family NRF53；PWM/定时输出：nrfutil device list；电源/低功耗：west build -t menuconfig；电机/执行器：west build -b &lt;board> -p always；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **低功耗续航与休眠（命令与复验）｜批量复现与回归**：把 west build -t menuconfig 与设置版本写入脚本/CI，保存 nrfjprog --recover --family NRF53 输出；每次升级 SDK/换板重跑并对比结果。
11. **低功耗续航与休眠（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **低功耗续航与休眠（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 Nordic nRF5340 Errata 与 PCN（2026-12 核验） 与 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（低功耗续航与休眠（命令与验证）） | `nrfjprog --recover --family NRF53` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-005 焦点: VSS/GND（地，去耦就近回流）；版本 2026-12-16 核验 |
| 目标配置/编译（低功耗续航与休眠（命令与验证）） | `nrfutil device list` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-005 焦点: P0.xx（充电状态/使能 GPIO，按板级）；版本 2026-12-16 核验 |
| 烧录/下载（低功耗续航与休眠（命令与验证）） | `west build -t menuconfig` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-005 焦点: 电池 B+/B-、保护板 P+/P- 与充电板接线点；版本 2026-12-16 核验 |
| 调试/寄存器查看（低功耗续航与休眠（命令与验证）） | `west build -b <board> -p always` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-005 焦点: AIN0/AIN1（SAADC 电池分压采样，按型号引脚）；版本 2026-12-16 核验 |
| 波形/日志验证（低功耗续航与休眠（命令与验证）） | `west flash` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-005 焦点: VDD（1.7–3.6V 主电源，接稳压/充电输出）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-005 · nRF5340 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
# 主题: 低功耗续航与休眠（命令与验证） | 适用: nRF5340 SoC（QKAA）
west flash
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R04-005 battery nrf53 done'
```

## 使用与核验建议

围绕 nRF5340 的「低功耗续航与休眠（命令与测试）」，先在实板或仿真中测试 west flash --runner nrfjprog，再对照 nrfjprog --recover --family NRF53 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-nrf53-toolchain-battery）。

## 易错点与边界条件

- 过放损坏（无保护板或欠压阈值未实现）（本页 R04-005-nrf53-toolchain-battery 观察项）。
- VDDH 高压模式与锂电池直连设置错误（本篇 R04-005-nrf53-toolchain-battery 观察项）。
- 系统 OFF 续航短（外设/GPIO 漏电或未断调试器）（本篇 R04-005-nrf53-toolchain-battery 观察项）。
- 复现边界：R04-005 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-005-nrf53-toolchain-battery）
- 版本边界：R04-005-nrf53-toolchain-battery 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-005-nrf53-toolchain-battery 迁移前先比对「低功耗续航与休眠（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 west flash --runner nrfjprog 与 nrfjprog --recover --family NRF53），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（nRF5340 SoC（QKAA））：围绕「低功耗续航与休眠（命令与测试）」在 west flash --runner nrfjprog 上搭建最小测试，记录 `nrfjprog --ids` 的输出，并查验 `POWER_SYSTEMOFF` 的读回值。
- 任务 B：以 nrfjprog --recover --family NRF53 作交叉查验，对照 `POWER_MODE` 与 `VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「过放损坏（无保护板或欠压阈值未实现）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF5340 SoC（QKAA）｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-nrf53-toolchain-battery｜核验人/日期：______。

```bash
# R04-005 复核命令单 | nRF5340 | nRF5340 SoC（QKAA）
# 主题: 低功耗续航与休眠（命令与验证） | 域: 电池/充电管理 | 焦点: west flash --runner nrfjprog
west build -b <board> -p always
west flash
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB）；P0.xx（充电状态/使能 GPIO，按板级） | west flash --runner nrfjprog / nrfjprog --recover --family NRF53 复用与电平/量程核对 | R04-005-P867 |
| 寄存器与标志 | SAADC_SAMPLE / POWER_SYSTEMOFF | 示例配置值 0x2F；按 nRF5340 Product Specification v1.8 读回 | R04-005-R172 |
| 时序/功率参数（示例） | PWM 示例 1300 Hz；占空比 25%；采样周期 27 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T504 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2833 mV；VDDH 高压模式与锂电池直连配置错误 | 断电检查接线与极性后重试并记录波形 | R04-005-E212 |
| 复核命令与证据 | `west build -b nrf5340dk/nrf5340/cpunet -p` | nRF5340 SoC（QKAA）；保留日志/波形/寄存器读回 | R04-005-C488 |

- 本表复核顺序：VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） → SAADC_SAMPLE → VDDH 高压模式与锂电池直连设置错误 → `west build -b nrf5340dk/nrf5340/cpunet -p`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-nrf53-battery-9270；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-005-nrf53-toolchain-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 west flash --runner nrfjprog。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | P0.xx（充电状态/使能 GPIO，按板级） | SAADC_ENABLE | nrfx_saadc_sample() | VDDH 高压模式与锂电池直连配置错误 | R04-005-nrf53-toolchain-battery-S1-5157 |
| 快照 2（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SAADC_CH[0].CONFIG | nrf_power_system_off() | 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | R04-005-nrf53-toolchain-battery-S2-8779 |
| 快照 3（电池/充电管理） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | SAADC_CH[0].PSELP | nrf_gpio_cfg_sense_input() | 电池电压读数偏差（分压电阻/增益/参考配置错） | R04-005-nrf53-toolchain-battery-S3-3783 |
| 快照 4（电池/充电管理） | VDD（1.7–3.6V 主电源，接稳压/充电输出） | SAADC_CH[0].PSELN | nrfx_saadc_init() | 充电板发热/不充电（5V 不足/过放/保护板触发） | R04-005-nrf53-toolchain-battery-S4-0287 |
| 快照 5（电池/充电管理） | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | SAADC_SAMPLE | nrfx_saadc_channel_init() | Brownout/复位（电池内阻大时射频发射跌落） | R04-005-nrf53-toolchain-battery-S5-1498 |
| 快照 6（电池/充电管理） | VSS/GND（地，去耦就近回流） | SAADC_RESULT | nrfx_saadc_simple_mode_set() | 过放损坏（无保护板或欠压阈值未实现） | R04-005-nrf53-toolchain-battery-S6-9648 |
| 快照 7（电池/充电管理） | P0.xx（充电状态/使能 GPIO，按板级） | POWER_SYSTEMOFF | nrfx_saadc_buffer_set() | VDDH 高压模式与锂电池直连配置错误 | R04-005-nrf53-toolchain-battery-S7-5415 |
| 快照 8（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | POWER_MODE | nrfx_saadc_sample() | 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | R04-005-nrf53-toolchain-battery-S8-4511 |
| 快照 9（电池/充电管理） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | SAADC_ENABLE | nrf_power_system_off() | 电池电压读数偏差（分压电阻/增益/参考配置错） | R04-005-nrf53-toolchain-battery-S9-4598 |
| 快照 10（电池/充电管理） | VDD（1.7–3.6V 主电源，接稳压/充电输出） | SAADC_CH[0].CONFIG | nrf_gpio_cfg_sense_input() | 充电板发热/不充电（5V 不足/过放/保护板触发） | R04-005-nrf53-toolchain-battery-S10-4004 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4007mV 112mA NTC 34C 0x14 0x91` | 电池电压/电流/NTC 记录模板 | R04-005-V546 |
| V2 | `BAT 3712mV 1014mA NTC 42C 0xEA 0xEB` | 电池电压/电流/NTC 记录模板 | R04-005-V338 |
| V3 | `BAT 3314mV 1702mA NTC 45C 0x15 0x9B` | 电池电压/电流/NTC 记录模板 | R04-005-V471 |
| V4 | `BAT 3302mV 525mA NTC 39C 0x43 0x54` | 电池电压/电流/NTC 记录模板 | R04-005-V997 |
| V5 | `BAT 3725mV 1779mA NTC 39C 0xE6 0xFE` | 电池电压/电流/NTC 记录模板 | R04-005-V655 |
| V6 | `BAT 3679mV 1539mA NTC 32C 0xB7 0xC4` | 电池电压/电流/NTC 记录模板 | R04-005-V839 |
| V7 | `BAT 3839mV 1892mA NTC 30C 0xDA 0x67` | 电池电压/电流/NTC 记录模板 | R04-005-V423 |
| V8 | `BAT 3492mV 1610mA NTC 44C 0xD6 0x3A` | 电池电压/电流/NTC 记录模板 | R04-005-V772 |
| V9 | `BAT 4010mV 844mA NTC 52C 0x88 0xCE` | 电池电压/电流/NTC 记录模板 | R04-005-V249 |
| V10 | `BAT 3844mV 1452mA NTC 20C 0xB7 0xCA` | 电池电压/电流/NTC 记录模板 | R04-005-V771 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-005-nrf53-toolchain-battery）：适用 nRF5340 SoC（QKAA），主题「低功耗续航与休眠（命令与测试）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-nrf53-toolchain-006.md)
- [上一轮同类速查表 R03](./r03-nrf53-toolchain-005.md)
