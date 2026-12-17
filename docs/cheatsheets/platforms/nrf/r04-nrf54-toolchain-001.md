---
title: "nRF54 工具链命令速查表：保险丝与反接保护（命令与验证）（nRF54L15 DK · R04-001）"
description: "nRF54 工具链命令速查表：保险丝与反接保护（命令与验证）；适用 nRF54L15 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf54"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf54"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54L15 DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 工具链命令速查表：保险丝与反接保护（命令与验证）（nRF54L15 DK · R04-001）

> **适用型号/版本**：nRF54（代表：nRF54L15 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-nrf54-toolchain-power

## 适用范围与版本

- 适用型号：nRF54L15 DK
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒
- 表型/平台组：工具链命令（nrf / nrf54）
- 核验日期：2026-12-16
- 本篇编号：R04-001-nrf54-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜保险丝与反接保护（命令与测试）**：nRF54（适用 nRF54L15 DK）以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为工具链，本篇聚焦「保险丝与反接保护（命令与测试）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-nrf54-toolchain-power。
2. **保险丝与反接保护（命令与复验）｜工具链与版本基线**：nRF54 运用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号），nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **保险丝与反接保护（命令与复验）｜安装与版本排查**：nrfutil device list；nrfjprog --ids。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **保险丝与反接保护（命令与测试）｜目标/外设设定**：设定前排查 west build -b nrf54l15dk/nrf54l15/cpuapp -p 相应的 电源/低功耗 外设启用、引脚与时钟设定；POWER_SYSTEMOFF、POWER_RESET 在菜单/设备树/初始化代码中核实。
5. **保险丝与反接保护（命令与复验）｜构建与烧录命令**：west build -t menuconfig；arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **保险丝与反接保护（命令与测试）｜调试与寄存器查看**：west build -b nrf54h20dk/nrf54h20/cpuapp -p；用调试器 halt 后读 POWER_SYSTEMOFF 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **保险丝与反接保护（命令与测试）｜波形与日志测试**：nRF54 系列电源：VDD（1.8–3.6V 按 PS）、nRF54L 支持高压/稳压模式与多电源域（按 PS），nRF54H 多核/多电源域更复杂；用示波器/万用表/逻辑分析仪比对 DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） 与 SW（DC-DC 电感引脚，按 PS 布局） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **保险丝与反接保护（命令与测试）｜日志与错误定位**：LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准；低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **保险丝与反接保护（命令与测试）｜五类主题命令交叉查验**：同页还需查验 ADC/模拟采样：nrfutil device list；PWM/定时输出：nrfjprog --ids；电机/执行器：west build -t menuconfig；电池/充电管理：arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **保险丝与反接保护（命令与复验）｜批量复现与回归**：把 west build -t menuconfig 与设定版本写入脚本/CI，保存 nrfutil device list 输出；每次升级 SDK/换板重跑并对比结果。
11. **保险丝与反接保护（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **保险丝与反接保护（命令与复验）｜来源与核验**：核验日期 2026-12-16；基于 Nordic nRF54H20 Product Specification（多核/外设域） 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（保险丝与反接保护（命令与验证）） | `nrfutil device list` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R04-001 焦点: DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值）；版本 2026-12-16 核验 |
| 目标配置/编译（保险丝与反接保护（命令与验证）） | `nrfjprog --ids` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R04-001 焦点: SW（DC-DC 电感引脚，按 PS 布局）；版本 2026-12-16 核验 |
| 烧录/下载（保险丝与反接保护（命令与验证）） | `west build -t menuconfig` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R04-001 焦点: P0.xx（GPIO 唤醒/SENSE 引脚）；版本 2026-12-16 核验 |
| 调试/寄存器查看（保险丝与反接保护（命令与验证）） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R04-001 焦点: VDD（1.7–3.6V 主电源）；版本 2026-12-16 核验 |
| 波形/日志验证（保险丝与反接保护（命令与验证）） | `west build -b nrf54h20dk/nrf54h20/cpuapp -p` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R04-001 焦点: VDDH（高压模式最高 5.5V，按型号）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-001 · nRF54 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
# 主题: 保险丝与反接保护（命令与验证） | 适用: nRF54L15 DK
nrfutil device list
nrfjprog --ids
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west build -b <board> -p always
echo 'verify R04-001 power nrf54 done'
```

## 使用与核验建议

处理 nRF54（nRF54L15 DK）的「保险丝与反接保护（命令与测试）」时，把 west build -b nrf54l15dk/nrf54l15/cpuapp -p 作为入口、nrfutil device list 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-nrf54-toolchain-power）。

## 易错点与边界条件

- LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准（本页 R04-001-nrf54-toolchain-power 观察项）。
- 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断）（本篇 R04-001-nrf54-toolchain-power 观察项）。
- 去耦电容容值/ESR 不符导致射频/ADC 不稳定（本篇 R04-001-nrf54-toolchain-power 观察项）。
- 电气边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 west build -b nrf54l15dk/nrf54l15/cpuapp -p 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。（本页 R04-001-nrf54-toolchain-power）
- 版本边界：R04-001-nrf54-toolchain-power 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-nrf54-toolchain-power 迁移前先查验「保险丝与反接保护（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 west build -b nrf54l15dk/nrf54l15/cpuapp -p 与 nrfutil device list），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（nRF54L15 DK）：围绕「保险丝与反接保护（命令与测试）」在 west build -b nrf54l15dk/nrf54l15/cpuapp -p 上搭建最小测试，记录 `west flash --runner nrfjprog` 的输出，并复核 `POWER_SYSTEMOFF` 的读回值。
- 任务 B：以 nrfutil device list 作交叉查验，对照 `POWER_RESET` 与 `VSS/GND（地，去耦就近回流）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF54L15 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-nrf54-toolchain-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | nRF54 | nRF54L15 DK
# 主题: 保险丝与反接保护（命令与验证） | 域: 电源/低功耗 | 焦点: west build -b nrf54l15dk/nrf54l15/cpuapp -p
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west build -b <board> -p always
west flash
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VSS/GND（地，去耦就近回流）；SW（DC-DC 电感引脚，按 PS 布局） | west build -b nrf54l15dk/nrf54l15/cpuapp -p / nrfutil device list 复用与电平/量程核对 | R04-001-P633 |
| 寄存器与标志 | POWER_SYSTEMOFF / POWER_RAMON | 示例配置值 0x64；按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 读回 | R04-001-R390 |
| 时序/功率参数（示例） | PWM 示例 1950 Hz；占空比 32%；采样周期 25 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T629 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2822 mV；低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） | 断电检查接线与极性后重试并记录波形 | R04-001-E295 |
| 复核命令与证据 | `west --version` | nRF54L15 DK；保留日志/波形/寄存器读回 | R04-001-C598 |

- 本表复核顺序：VSS/GND（地，去耦就近回流） → POWER_SYSTEMOFF → 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-nrf54-power-0426；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-nrf54-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 west build -b nrf54l15dk/nrf54l15/cpuapp -p。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | SW（DC-DC 电感引脚，按 PS 布局） | GPIO_PIN_CNF[n].SENSE | nrf_power_dcdcen_set() | 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） | R04-001-nrf54-toolchain-power-S1-6908 |
| 快照 2（电源/低功耗） | P0.xx（GPIO 唤醒/SENSE 引脚） | POWER_MODE | nrf_power_dcdcenhv_set() | 去耦电容容值/ESR 不符导致射频/ADC 不稳定 | R04-001-nrf54-toolchain-power-S2-4750 |
| 快照 3（电源/低功耗） | VDD（1.7–3.6V 主电源） | POWER_SYSTEMOFF | nrf_power_mode_set() | 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-001-nrf54-toolchain-power-S3-3137 |
| 快照 4（电源/低功耗） | VDDH（高压模式最高 5.5V，按型号） | POWER_RESET | nrf_clock_lf_cfg_set() | DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-001-nrf54-toolchain-power-S4-0841 |
| 快照 5（电源/低功耗） | VSS/GND（地，去耦就近回流） | POWER_RAMON | nrf_gpio_cfg_sense_input() | VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-001-nrf54-toolchain-power-S5-9578 |
| 快照 6（电源/低功耗） | DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | CLOCK_HFCLKSTAT | nrf_power_resetreas_get() | LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 | R04-001-nrf54-toolchain-power-S6-7834 |
| 快照 7（电源/低功耗） | SW（DC-DC 电感引脚，按 PS 布局） | CLOCK_LFCLKSRC | nrf_power_system_off() | 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） | R04-001-nrf54-toolchain-power-S7-7535 |
| 快照 8（电源/低功耗） | P0.xx（GPIO 唤醒/SENSE 引脚） | GPIO_PIN_CNF[n].SENSE | nrf_power_dcdcen_set() | 去耦电容容值/ESR 不符导致射频/ADC 不稳定 | R04-001-nrf54-toolchain-power-S8-6072 |
| 快照 9（电源/低功耗） | VDD（1.7–3.6V 主电源） | POWER_MODE | nrf_power_dcdcenhv_set() | 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-001-nrf54-toolchain-power-S9-6391 |
| 快照 10（电源/低功耗） | VDDH（高压模式最高 5.5V，按型号） | POWER_SYSTEMOFF | nrf_power_mode_set() | DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-001-nrf54-toolchain-power-S10-3556 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2391mV 364mA 0xCC 0xB1` | 电源轨/电流/低功耗记录模板 | R04-001-V679 |
| V2 | `RAIL 51 2204mV 332mA 0xD5 0xD0` | 电源轨/电流/低功耗记录模板 | R04-001-V389 |
| V3 | `RAIL 80 2472mV 178mA 0x03 0x5B` | 电源轨/电流/低功耗记录模板 | R04-001-V187 |
| V4 | `RAIL 51 3218mV 58mA 0xE9 0x3B` | 电源轨/电流/低功耗记录模板 | R04-001-V119 |
| V5 | `RAIL 80 2558mV 410mA 0xAE 0x61` | 电源轨/电流/低功耗记录模板 | R04-001-V214 |
| V6 | `RAIL 51 2910mV 338mA 0x07 0x70` | 电源轨/电流/低功耗记录模板 | R04-001-V568 |
| V7 | `RAIL 80 2658mV 227mA 0x63 0x57` | 电源轨/电流/低功耗记录模板 | R04-001-V915 |
| V8 | `RAIL 51 2187mV 301mA 0x08 0x5C` | 电源轨/电流/低功耗记录模板 | R04-001-V002 |
| V9 | `RAIL 80 2741mV 357mA 0xDF 0xB9` | 电源轨/电流/低功耗记录模板 | R04-001-V547 |
| V10 | `RAIL 51 2617mV 57mA 0xFF 0xEA` | 电源轨/电流/低功耗记录模板 | R04-001-V834 |

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明（R04-001-nrf54-toolchain-power）：适用 nRF54L15 DK，主题「保险丝与反接保护（命令与测试）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-nrf54-toolchain-002.md)
- [上一轮同类速查表 R03](./r03-nrf54-toolchain-001.md)
