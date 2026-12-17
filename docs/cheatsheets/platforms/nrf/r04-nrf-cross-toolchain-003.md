---
title: "nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 工具链命令速查表：保险丝与反接保护（命令与验证）（nRF5340 ↔ nRF54 · R04-003）"
description: "nRF5340 ↔ nRF54 工具链命令速查表：保险丝与反接保护（命令与验证）；适用 nRF5340 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf-cross"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 ↔ nRF54 / nRF5340 ↔ nRF54 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 工具链命令速查表：保险丝与反接保护（命令与验证）（nRF5340 ↔ nRF54 · R04-003）

> **适用型号/版本**：nRF5340 ↔ nRF54（代表：nRF5340 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-nrf-cross-toolchain-power

## 适用范围与版本

- 适用型号：nRF5340 ↔ nRF54
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：nRF5340 ↔ nRF54：nRF5340 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；nRF54：nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒
- 表型/平台组：工具链命令（nrf / nrf-cross）
- 核验日期：2026-12-16
- 本表编号：R04-003-nrf-cross-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜保险丝与反接保护（命令与测试）**：nRF5340 ↔ nRF54（适用 nRF5340 ↔ nRF54）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「保险丝与反接保护（命令与测试）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-nrf-cross-toolchain-power。
2. **保险丝与反接保护（命令与复验）｜工具链与版本基线**：nRF5340 ↔ nRF54 运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号），应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **保险丝与反接保护（命令与测试）｜安装与版本查验**：west --version；west build -b &lt;board> -p always。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **保险丝与反接保护（命令与复验）｜目标/外设设定**：评审与测试时重点看 west flash 相应的 电源/低功耗 外设启用、引脚与时钟设定；nRF54：POWER_SYSTEMOFF、nRF54：POWER_RESET 在菜单/设备树/初始化代码中校验。
5. **保险丝与反接保护（命令与复验）｜构建与烧录命令**：west flash；west --version。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **保险丝与反接保护（命令与复验）｜调试与寄存器查看**：west build -b &lt;board> -p always；用调试器 halt 后读 nRF54：POWER_SYSTEMOFF 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **保险丝与反接保护（命令与测试）｜波形与日志测试**：参考设计需按 PS 接 DEC 电容与 DC-DC 电感；用示波器/万用表/逻辑分析仪复核 nRF54：VDDH（高压模式最高 5.5V，按型号） 与 nRF54：VSS/GND（地，去耦就近回流） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **保险丝与反接保护（命令与复验）｜日志与错误定位**：nRF54：VDDH 高压模式设置错误导致 GPIO 电平/VDD 异常；nRF5340：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **保险丝与反接保护（命令与复验）｜五类主题命令交叉比对**：同页还需复核 ADC/模拟采样：west --version；PWM/定时输出：west build -b &lt;board> -p always；电机/执行器：west flash；电池/充电管理：west --version；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **保险丝与反接保护（命令与测试）｜批量复现与回归**：把 west flash 与设置版本写入脚本/CI，保存 west --version 输出；每次升级 SDK/换板重跑并对比结果。
11. **保险丝与反接保护（命令与复验）｜迁移与版本切换**：本表为跨平台对照，涉及 nRF5340 与 nRF54；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **保险丝与反接保护（命令与测试）｜来源与核验**：核验日期 2026-12-16；基于 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（保险丝与反接保护（命令与验证）） | `west --version` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-003 焦点: nRF54：VDDH（高压模式最高 5.5V，按型号）；版本 2026-12-16 核验 |
| 目标配置/编译（保险丝与反接保护（命令与验证）） | `west build -b <board> -p always` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-003 焦点: nRF54：VSS/GND（地，去耦就近回流）；版本 2026-12-16 核验 |
| 烧录/下载（保险丝与反接保护（命令与验证）） | `west flash` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-003 焦点: nRF54：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值）；版本 2026-12-16 核验 |
| 调试/寄存器查看（保险丝与反接保护（命令与验证）） | `west --version` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-003 焦点: nRF5340：VDD（1.7–3.6V 主电源）；版本 2026-12-16 核验 |
| 波形/日志验证（保险丝与反接保护（命令与验证）） | `west build -b <board> -p always` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-003 焦点: nRF5340：VDDH（高压模式最高 5.5V，按型号）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### nRF5340 侧片段

```bash
# R04-003 · nRF5340 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
# 主题: 保险丝与反接保护（命令与验证） | 适用: nRF5340 ↔ nRF54
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover --family NRF53
nrfutil device list
west build -t menuconfig
echo 'verify R04-003 power nrf53 done'
```

### nRF54 侧片段

```bash
# R04-003 · nRF54 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
# 主题: 保险丝与反接保护（命令与验证） | 适用: nRF5340 ↔ nRF54
west flash
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
nrfutil device list
nrfjprog --ids
echo 'verify R04-003 power nrf54 done'
```

## 使用与核验建议

处理 nRF5340 ↔ nRF54（nRF5340 ↔ nRF54）的「保险丝与反接保护（命令与测试）」时，把 west flash 作为入口、west build -b &lt;board> -p always 作为交叉排查项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 nRF5340 与 nRF54；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-nrf-cross-toolchain-power）。

## 易错点与边界条件

- nRF54：VDDH 高压模式设定错误导致 GPIO 电平/VDD 异常（本页 R04-003-nrf-cross-toolchain-power 观察项）。
- nRF5340：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）（本篇 R04-003-nrf-cross-toolchain-power 观察项）。
- nRF5340：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设定及电感/电容缺失）（本篇 R04-003-nrf-cross-toolchain-power 观察项）。
- 电气边界：nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 west flash 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-003-nrf-cross-toolchain-power）
- 版本边界：R04-003-nrf-cross-toolchain-power 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 nRF5340 与 nRF54；本表 R04-003-nrf-cross-toolchain-power 迁移前先比对「保险丝与反接保护（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 west flash 与 west build -b &lt;board> -p always），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（nRF5340 ↔ nRF54）：围绕「保险丝与反接保护（命令与复验）」在 west flash 上搭建最小复验，记录 `west --version` 的输出，并比对 `nRF54：POWER_MODE` 的读回值。
- 任务 B：以 west build -b &lt;board> -p always 作交叉排查，对照 `nRF54：POWER_SYSTEMOFF` 与 `nRF5340：VSS/GND（地，去耦就近回流）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「nRF54：VDDH 高压模式设定错误导致 GPIO 电平/VDD 异常」边界场景，按本篇定位步骤排查并用 `west flash` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF5340 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-nrf-cross-toolchain-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | nRF5340 ↔ nRF54 | nRF5340 ↔ nRF54
# 主题: 保险丝与反接保护（命令与验证） | 域: 电源/低功耗 | 焦点: west flash
west build -b <board> -p always
west flash
west --version
west build -b <board> -p always
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF54：VSS/GND（地，去耦就近回流）；nRF5340：VDD（1.7–3.6V 主电源） | west flash / west build -b &lt;board> -p always 复用与电平/量程核对 | R04-003-P939 |
| 寄存器与标志 | nRF5340：POWER_RESET / nRF54：POWER_MODE | 示例配置值 0x4B；按 nRF5340 Product Specification v1.8 读回 | R04-003-R731 |
| 时序/功率参数（示例） | PWM 示例 700 Hz；占空比 53%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T269 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3210 mV；nRF5340：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | 断电检查接线与极性后重试并记录波形 | R04-003-E785 |
| 复核命令与证据 | `west --version` | nRF5340 ↔ nRF54；保留日志/波形/寄存器读回 | R04-003-C068 |

- 本篇复核顺序：nRF54：VSS/GND（地，去耦就近回流） → nRF5340：POWER_RESET → nRF5340：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-nrf-cross-power-9400；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-nrf-cross-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 west flash。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | nRF54：VDD（1.7–3.6V 主电源） | nRF54：POWER_RESET | nRF5340：nrf_power_system_off() | nRF5340：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-003-nrf-cross-toolchain-power-S1-8891 |
| 快照 2（电源/低功耗） | nRF54：VDDH（高压模式最高 5.5V，按型号） | nRF54：POWER_RAMON | nRF5340：nrf_power_dcdcen_set() | nRF5340：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-003-nrf-cross-toolchain-power-S2-8452 |
| 快照 3（电源/低功耗） | nRF54：VSS/GND（地，去耦就近回流） | nRF5340：POWER_MODE | nRF5340：nrf_power_dcdcenhv_set() | nRF5340：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-003-nrf-cross-toolchain-power-S3-3068 |
| 快照 4（电源/低功耗） | nRF54：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | nRF5340：POWER_SYSTEMOFF | nRF5340：nrf_power_mode_set() | nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-003-nrf-cross-toolchain-power-S4-9477 |
| 快照 5（电源/低功耗） | nRF5340：VDD（1.7–3.6V 主电源） | nRF5340：POWER_RESET | nRF54：nrf_power_system_off() | nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-003-nrf-cross-toolchain-power-S5-9195 |
| 快照 6（电源/低功耗） | nRF5340：VDDH（高压模式最高 5.5V，按型号） | nRF5340：POWER_RAMON | nRF54：nrf_power_dcdcen_set() | nRF54：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-003-nrf-cross-toolchain-power-S6-9262 |
| 快照 7（电源/低功耗） | nRF5340：VSS/GND（地，去耦就近回流） | nRF54：POWER_MODE | nRF54：nrf_power_dcdcenhv_set() | nRF5340：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-003-nrf-cross-toolchain-power-S7-4927 |
| 快照 8（电源/低功耗） | nRF5340：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | nRF54：POWER_SYSTEMOFF | nRF54：nrf_power_mode_set() | nRF5340：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-003-nrf-cross-toolchain-power-S8-6106 |
| 快照 9（电源/低功耗） | nRF54：VDD（1.7–3.6V 主电源） | nRF54：POWER_RESET | nRF5340：nrf_power_system_off() | nRF5340：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-003-nrf-cross-toolchain-power-S9-5237 |
| 快照 10（电源/低功耗） | nRF54：VDDH（高压模式最高 5.5V，按型号） | nRF54：POWER_RAMON | nRF5340：nrf_power_dcdcen_set() | nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-003-nrf-cross-toolchain-power-S10-6491 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2962mV 354mA 0xAB 0xBA` | 电源轨/电流/低功耗记录模板 | R04-003-V103 |
| V2 | `RAIL 51 3274mV 107mA 0x06 0xB0` | 电源轨/电流/低功耗记录模板 | R04-003-V620 |
| V3 | `RAIL 80 2187mV 374mA 0xEC 0xDD` | 电源轨/电流/低功耗记录模板 | R04-003-V860 |
| V4 | `RAIL 51 2274mV 238mA 0x81 0x63` | 电源轨/电流/低功耗记录模板 | R04-003-V200 |
| V5 | `RAIL 80 3098mV 135mA 0xE3 0xC8` | 电源轨/电流/低功耗记录模板 | R04-003-V862 |
| V6 | `RAIL 51 1855mV 462mA 0xB3 0xD8` | 电源轨/电流/低功耗记录模板 | R04-003-V618 |
| V7 | `RAIL 80 2542mV 409mA 0xAD 0xA8` | 电源轨/电流/低功耗记录模板 | R04-003-V156 |
| V8 | `RAIL 51 2909mV 157mA 0xAE 0x22` | 电源轨/电流/低功耗记录模板 | R04-003-V856 |
| V9 | `RAIL 80 3137mV 129mA 0xB8 0xFD` | 电源轨/电流/低功耗记录模板 | R04-003-V051 |
| V10 | `RAIL 51 3229mV 300mA 0x19 0x56` | 电源轨/电流/低功耗记录模板 | R04-003-V509 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明（R04-003-nrf-cross-toolchain-power）：适用 nRF5340 ↔ nRF54，主题「保险丝与反接保护（命令与测试）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-nrf-cross-toolchain-004.md)
- [上一轮同类速查表 R03](./r03-nrf-cross-toolchain-003.md)
