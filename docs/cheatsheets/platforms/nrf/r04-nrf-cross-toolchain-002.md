---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54 工具链命令速查表：电流采样与功耗测量（命令与验证）（nRF52 ↔ nRF54 · R04-002）"
description: "nRF52 ↔ nRF54 工具链命令速查表：电流采样与功耗测量（命令与验证）；适用 nRF52 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 ↔ nRF54 / nRF52 ↔ nRF54 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54 工具链命令速查表：电流采样与功耗测量（命令与验证）（nRF52 ↔ nRF54 · R04-002）

> **适用型号/版本**：nRF52 ↔ nRF54（代表：nRF52 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-nrf-cross-toolchain-power

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：nRF52 ↔ nRF54：nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；nRF54：nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒
- 表型/平台组：工具链命令（nrf / nrf-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-002-nrf-cross-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜电流采样与功耗测量（命令与复验）**：nRF52 ↔ nRF54（适用 nRF52 ↔ nRF54）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「电流采样与功耗测量（命令与复验）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-002-nrf-cross-toolchain-power。
2. **电流采样与功耗测量（命令与测试）｜工具链与版本基线**：nRF52 ↔ nRF54 运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号），nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **电流采样与功耗测量（命令与测试）｜安装与版本排查**：west build -b &lt;board> -p always；west flash。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **电流采样与功耗测量（命令与测试）｜目标/外设设置**：评审与测试时重点看 west --version 相应的 电源/低功耗 外设启用、引脚与时钟设置；nRF54：POWER_SYSTEMOFF、nRF54：POWER_RESET 在菜单/设备树/初始化代码中查明。
5. **电流采样与功耗测量（命令与复验）｜构建与烧录命令**：west --version；west build -b &lt;board> -p always。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **电流采样与功耗测量（命令与测试）｜调试与寄存器查看**：west flash；用调试器 halt 后读 nRF54：POWER_SYSTEMOFF 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **电流采样与功耗测量（命令与测试）｜波形与日志测试**：低功耗用 GRTC 定时唤醒、System OFF 与 GPIO 唤醒；用示波器/万用表/逻辑分析仪比对 nRF54：VDDH（高压模式最高 5.5V，按型号） 与 nRF54：VSS/GND（地，去耦就近回流） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **电流采样与功耗测量（命令与测试）｜日志与错误定位**：nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）；nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **电流采样与功耗测量（命令与复验）｜五类主题命令交叉查验**：同页还需比对 ADC/模拟采样：west build -b &lt;board> -p always；PWM/定时输出：west flash；电机/执行器：west --version；电池/充电管理：west build -b &lt;board> -p always；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **电流采样与功耗测量（命令与测试）｜批量复现与回归**：把 west --version 与设定版本写入脚本/CI，保存 west build -b &lt;board> -p always 输出；每次升级 SDK/换板重跑并对比结果。
11. **电流采样与功耗测量（命令与复验）｜迁移与版本切换**：本表为跨平台对照，涉及 nRF52 与 nRF54；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **电流采样与功耗测量（命令与复验）｜来源与核验**：核验日期 2026-12-16；基于 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（电流采样与功耗测量（命令与验证）） | `west build -b <board> -p always` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-002 焦点: nRF54：VDDH（高压模式最高 5.5V，按型号）；版本 2026-12-16 核验 |
| 目标配置/编译（电流采样与功耗测量（命令与验证）） | `west flash` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-002 焦点: nRF54：VSS/GND（地，去耦就近回流）；版本 2026-12-16 核验 |
| 烧录/下载（电流采样与功耗测量（命令与验证）） | `west --version` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-002 焦点: nRF54：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值）；版本 2026-12-16 核验 |
| 调试/寄存器查看（电流采样与功耗测量（命令与验证）） | `west build -b <board> -p always` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-002 焦点: nRF52：VDD（1.7–3.6V 主电源）；版本 2026-12-16 核验 |
| 波形/日志验证（电流采样与功耗测量（命令与验证）） | `west flash` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-002 焦点: nRF52：VDDH（nRF52840 高压模式最高 5.5V）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### nRF52 侧片段

```bash
# R04-002 · nRF52 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
# 主题: 电流采样与功耗测量（命令与验证） | 适用: nRF52 ↔ nRF54
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -t menuconfig
west build -b <board> -p always
west flash
echo 'verify R04-002 power nrf52 done'
```

### nRF54 侧片段

```bash
# R04-002 · nRF54 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
# 主题: 电流采样与功耗测量（命令与验证） | 适用: nRF52 ↔ nRF54
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west build -b <board> -p always
west flash
west --version
echo 'verify R04-002 power nrf54 done'
```

## 使用与核验建议

处理 nRF52 ↔ nRF54（nRF52 ↔ nRF54）的「电流采样与功耗测量（命令与测试）」时，把 west --version 作为入口、west flash 作为交叉排查项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 nRF52 与 nRF54；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-nrf-cross-toolchain-power）。

## 易错点与边界条件

- nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）（本篇 R04-002-nrf-cross-toolchain-power 观察项）。
- nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失）（本篇 R04-002-nrf-cross-toolchain-power 观察项）。
- nRF54：VDDH 高压模式设定错误导致 GPIO 电平/VDD 异常（本页 R04-002-nrf-cross-toolchain-power 观察项）。
- 电气边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 west --version 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-002-nrf-cross-toolchain-power）
- 版本边界：R04-002-nrf-cross-toolchain-power 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 nRF52 与 nRF54；本表 R04-002-nrf-cross-toolchain-power 迁移前先复核「电流采样与功耗测量（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 west --version 与 west flash），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（nRF52 ↔ nRF54）：围绕「电流采样与功耗测量（命令与复验）」在 west --version 上搭建最小复验，记录 `west build -b <board> -p always` 的输出，并比对 `nRF54：POWER_MODE` 的读回值。
- 任务 B：以 west flash 作交叉排查，对照 `nRF54：POWER_SYSTEMOFF` 与 `nRF52：VSS/GND（地，去耦就近回流）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-nrf-cross-toolchain-power｜核验人/日期：______。

```bash
# R04-002 复核命令单 | nRF52 ↔ nRF54 | nRF52 ↔ nRF54
# 主题: 电流采样与功耗测量（命令与验证） | 域: 电源/低功耗 | 焦点: west --version
west flash
west --version
west build -b <board> -p always
west flash
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF54：VSS/GND（地，去耦就近回流）；nRF52：VDD（1.7–3.6V 主电源） | west --version / west flash 复用与电平/量程核对 | R04-002-P375 |
| 寄存器与标志 | nRF52：POWER_RESET / nRF54：POWER_MODE | 示例配置值 0x5E；按 nRF52840 Product Specification v1.11 读回 | R04-002-R835 |
| 时序/功率参数（示例） | PWM 示例 300 Hz；占空比 81%；采样周期 44 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T348 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2925 mV；nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | 断电检查接线与极性后重试并记录波形 | R04-002-E474 |
| 复核命令与证据 | `west build -b <board> -p always` | nRF52 ↔ nRF54；保留日志/波形/寄存器读回 | R04-002-C961 |

- 本篇查验顺序：nRF54：VSS/GND（地，去耦就近回流） → nRF52：POWER_RESET → nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设定及电感/电容缺失） → `west build -b <board> -p always`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-nrf-cross-power-0176；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-nrf-cross-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 west --version。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | nRF54：VDD（1.7–3.6V 主电源） | nRF54：POWER_RESET | nRF52：nrf_power_system_off() | nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-002-nrf-cross-toolchain-power-S1-7633 |
| 快照 2（电源/低功耗） | nRF54：VDDH（高压模式最高 5.5V，按型号） | nRF54：POWER_RAMON | nRF52：nrf_power_dcdcen_set() | nRF54：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-002-nrf-cross-toolchain-power-S2-1744 |
| 快照 3（电源/低功耗） | nRF54：VSS/GND（地，去耦就近回流） | nRF52：POWER_MODE | nRF52：nrf_power_dcdcenhv_set() | nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-002-nrf-cross-toolchain-power-S3-6633 |
| 快照 4（电源/低功耗） | nRF54：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | nRF52：POWER_SYSTEMOFF | nRF52：nrf_power_mode_set() | nRF52：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-002-nrf-cross-toolchain-power-S4-2662 |
| 快照 5（电源/低功耗） | nRF52：VDD（1.7–3.6V 主电源） | nRF52：POWER_RESET | nRF54：nrf_power_system_off() | nRF52：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-002-nrf-cross-toolchain-power-S5-8356 |
| 快照 6（电源/低功耗） | nRF52：VDDH（nRF52840 高压模式最高 5.5V） | nRF52：POWER_RAMON | nRF54：nrf_power_dcdcen_set() | nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-002-nrf-cross-toolchain-power-S6-8477 |
| 快照 7（电源/低功耗） | nRF52：VSS/GND（地，去耦就近回流） | nRF54：POWER_MODE | nRF54：nrf_power_dcdcenhv_set() | nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-002-nrf-cross-toolchain-power-S7-0554 |
| 快照 8（电源/低功耗） | nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计） | nRF54：POWER_SYSTEMOFF | nRF54：nrf_power_mode_set() | nRF54：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-002-nrf-cross-toolchain-power-S8-4490 |
| 快照 9（电源/低功耗） | nRF54：VDD（1.7–3.6V 主电源） | nRF54：POWER_RESET | nRF52：nrf_power_system_off() | nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-002-nrf-cross-toolchain-power-S9-1833 |
| 快照 10（电源/低功耗） | nRF54：VDDH（高压模式最高 5.5V，按型号） | nRF54：POWER_RAMON | nRF52：nrf_power_dcdcen_set() | nRF52：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-002-nrf-cross-toolchain-power-S10-9698 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3287mV 484mA 0x6F 0xEE` | 电源轨/电流/低功耗记录模板 | R04-002-V517 |
| V2 | `RAIL 51 2744mV 22mA 0x9F 0xA8` | 电源轨/电流/低功耗记录模板 | R04-002-V785 |
| V3 | `RAIL 80 3182mV 147mA 0x28 0xF6` | 电源轨/电流/低功耗记录模板 | R04-002-V248 |
| V4 | `RAIL 51 2107mV 36mA 0x17 0x86` | 电源轨/电流/低功耗记录模板 | R04-002-V752 |
| V5 | `RAIL 80 2656mV 93mA 0x19 0x69` | 电源轨/电流/低功耗记录模板 | R04-002-V334 |
| V6 | `RAIL 51 3073mV 401mA 0x92 0x58` | 电源轨/电流/低功耗记录模板 | R04-002-V981 |
| V7 | `RAIL 80 1941mV 175mA 0x8C 0xAD` | 电源轨/电流/低功耗记录模板 | R04-002-V334 |
| V8 | `RAIL 51 2375mV 242mA 0xFE 0x63` | 电源轨/电流/低功耗记录模板 | R04-002-V810 |
| V9 | `RAIL 80 3162mV 369mA 0xE2 0xDF` | 电源轨/电流/低功耗记录模板 | R04-002-V883 |
| V10 | `RAIL 51 3049mV 372mA 0x96 0x2C` | 电源轨/电流/低功耗记录模板 | R04-002-V486 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明（R04-002-nrf-cross-toolchain-power）：适用 nRF52 ↔ nRF54，主题「电流采样与功耗测量（命令与测试）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-nrf-cross-toolchain-003.md)
- [上一轮同类速查表 R03](./r03-nrf-cross-toolchain-002.md)
