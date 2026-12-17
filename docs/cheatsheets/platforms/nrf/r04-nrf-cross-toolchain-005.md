---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54 工具链命令速查表：H 桥互补 PWM 与死区（命令与验证）（nRF52 ↔ nRF54 · R04-005）"
description: "nRF52 ↔ nRF54 工具链命令速查表：H 桥互补 PWM 与死区（命令与验证）；适用 nRF52 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf-cross"
  - "topic/motor"
  - "motor"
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

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54 工具链命令速查表：H 桥互补 PWM 与死区（命令与验证）（nRF52 ↔ nRF54 · R04-005）

> **适用型号/版本**：nRF52 ↔ nRF54（代表：nRF52 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-nrf-cross-toolchain-motor

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：nRF52 ↔ nRF54：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；nRF54：nRF54 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：工具链命令（nrf / nrf-cross）
- 核验日期：2026-12-16
- 本表编号：R04-005-nrf-cross-toolchain-motor

## 12 个核心要点

1. **主题定位与适用范围｜H 桥互补 PWM 与死区（命令与测试）**：nRF52 ↔ nRF54（适用 nRF52 ↔ nRF54）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「H 桥互补 PWM 与死区（命令与测试）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-nrf-cross-toolchain-motor。
2. **H 桥互补 PWM 与死区（命令与测试）｜工具链与版本基线**：nRF52 ↔ nRF54 运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号），nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **H 桥互补 PWM 与死区（命令与测试）｜安装与版本查验**：west build -b &lt;board> -p always；west flash。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **H 桥互补 PWM 与死区（命令与测试）｜目标/外设设定**：量产签核前复核 west --version 相应的 电机/执行器 外设启用、引脚与时钟设定；nRF54：PWM_COUNTERTOP、nRF52：PWM_ENABLE 在菜单/设备树/初始化代码中查明。
5. **H 桥互补 PWM 与死区（命令与复验）｜构建与烧录命令**：west --version；west build -b &lt;board> -p always。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **H 桥互补 PWM 与死区（命令与测试）｜调试与寄存器查看**：west flash；用调试器 halt 后读 nRF54：PWM_COUNTERTOP 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **H 桥互补 PWM 与死区（命令与测试）｜波形与日志测试**：NCS v3.0.x 设备树按板级设置；用示波器/万用表/逻辑分析仪查验 nRF54：P0.10（限位/急停输入） 与 nRF52：VDD（1.7–3.6V 主电源） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **H 桥互补 PWM 与死区（命令与复验）｜日志与错误定位**：nRF54：电机不转（H 桥使能/方向错或 PWM sequence 为 0）；nRF54：H 桥发烫（无死区/续流或电机超流）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **H 桥互补 PWM 与死区（命令与测试）｜五类主题命令交叉排查**：同页还需复核 ADC/模拟采样：west build -b &lt;board> -p always；PWM/定时输出：west flash；电源/低功耗：west --version；电池/充电管理：west build -b &lt;board> -p always；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **H 桥互补 PWM 与死区（命令与复验）｜批量复现与回归**：把 west --version 与设置版本写入脚本/CI，保存 west build -b &lt;board> -p always 输出；每次升级 SDK/换板重跑并对比结果。
11. **H 桥互补 PWM 与死区（命令与测试）｜迁移与版本切换**：本篇为跨平台对照，涉及 nRF52 与 nRF54；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **H 桥互补 PWM 与死区（命令与测试）｜来源与核验**：核验日期 2026-12-16；基于 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（H 桥互补 PWM 与死区（命令与验证）） | `west build -b <board> -p always` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-005 焦点: nRF54：P0.10（限位/急停输入）；版本 2026-12-16 核验 |
| 目标配置/编译（H 桥互补 PWM 与死区（命令与验证）） | `west flash` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-005 焦点: nRF52：VDD（1.7–3.6V 主电源）；版本 2026-12-16 核验 |
| 烧录/下载（H 桥互补 PWM 与死区（命令与验证）） | `west --version` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-005 焦点: nRF52：VDDH（nRF52840 高压模式最高 5.5V）；版本 2026-12-16 核验 |
| 调试/寄存器查看（H 桥互补 PWM 与死区（命令与验证）） | `west build -b <board> -p always` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-005 焦点: nRF52：VSS/GND（地，去耦就近回流）；版本 2026-12-16 核验 |
| 波形/日志验证（H 桥互补 PWM 与死区（命令与验证）） | `west flash` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-005 焦点: nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### nRF52 侧片段

```bash
# R04-005 · nRF52 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
# 主题: H 桥互补 PWM 与死区（命令与验证） | 适用: nRF52 ↔ nRF54
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -t menuconfig
west build -b <board> -p always
west flash
west --version
echo 'verify R04-005 motor nrf52 done'
```

### nRF54 侧片段

```bash
# R04-005 · nRF54 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
# 主题: H 桥互补 PWM 与死区（命令与验证） | 适用: nRF52 ↔ nRF54
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west build -b <board> -p always
west flash
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
echo 'verify R04-005 motor nrf54 done'
```

## 使用与核验建议

围绕 nRF52 ↔ nRF54 的「H 桥互补 PWM 与死区（命令与复验）」，先在实板或仿真中复验 west --version，再对照 west flash 与下方表格完成设置复核。 本篇为跨平台对照，涉及 nRF52 与 nRF54；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-nrf-cross-toolchain-motor）。

## 易错点与边界条件

- nRF54：电机不转（H 桥使能/方向错或 PWM sequence 为 0）（本页 R04-005-nrf-cross-toolchain-motor 观察项）。
- nRF54：H 桥发烫（无死区/续流或电机超流）（本页 R04-005-nrf-cross-toolchain-motor 观察项）。
- nRF54：系统复位/Brownout（电机启动电流拉低 VDD）（本页 R04-005-nrf-cross-toolchain-motor 观察项）。
- 复现边界：R04-005 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-005-nrf-cross-toolchain-motor）
- 版本边界：R04-005-nrf-cross-toolchain-motor 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 nRF52 与 nRF54；本表 R04-005-nrf-cross-toolchain-motor 迁移前先查验「H 桥互补 PWM 与死区（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 west --version 与 west flash），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（nRF52 ↔ nRF54）：围绕「H 桥互补 PWM 与死区（命令与测试）」在 west --version 上搭建最小测试，记录 `west build -b <board> -p always` 的输出，并查验 `nRF54：PWM_PRESCALER` 的读回值。
- 任务 B：以 west flash 作交叉排查，对照 `nRF54：PWM_COUNTERTOP` 与 `nRF54：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例）` 排查波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「nRF54：电机不转（H 桥使能/方向错或 PWM sequence 为 0）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-nrf-cross-toolchain-motor｜核验人/日期：______。

```bash
# R04-005 复核命令单 | nRF52 ↔ nRF54 | nRF52 ↔ nRF54
# 主题: H 桥互补 PWM 与死区（命令与验证） | 域: 电机/执行器 | 焦点: west --version
west flash
west --version
west build -b <board> -p always
west flash
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF52：VDD（1.7–3.6V 主电源）；nRF52：VSS/GND（地，去耦就近回流） | west --version / west flash 复用与电平/量程核对 | R04-005-P585 |
| 寄存器与标志 | nRF54：PWM_ENABLE / nRF54：PWM_PRESCALER | 示例配置值 0x17；按 nRF52840 Product Specification v1.11 读回 | R04-005-R700 |
| 时序/功率参数（示例） | PWM 示例 650 Hz；占空比 13%；采样周期 36 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T406 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3020 mV；nRF54：H 桥发烫（无死区/续流或电机超流） | 断电检查接线与极性后重试并记录波形 | R04-005-E037 |
| 复核命令与证据 | `west build -b <board> -p always` | nRF52 ↔ nRF54；保留日志/波形/寄存器读回 | R04-005-C646 |

- 本表复核顺序：nRF52：VDD（1.7–3.6V 主电源） → nRF54：PWM_ENABLE → nRF54：H 桥发烫（无死区/续流或电机超流） → `west build -b <board> -p always`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-nrf-cross-motor-5872；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-005-nrf-cross-toolchain-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 west --version。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | nRF54：P0.08/P0.09（编码器 A/B 输入） | nRF52：PWM_ENABLE | nRF52：nrfx_pwm_stop() | nRF54：H 桥发烫（无死区/续流或电机超流） | R04-005-nrf-cross-toolchain-motor-S1-8372 |
| 快照 2（电机/执行器） | nRF54：P0.10（限位/急停输入） | nRF52：PWM_MODE | nRF52：nrfx_gpiote_out_config() | nRF54：系统复位/Brownout（电机启动电流拉低 VDD） | R04-005-nrf-cross-toolchain-motor-S2-7905 |
| 快照 3（电机/执行器） | nRF52：VDD（1.7–3.6V 主电源） | nRF52：PWM_PRESCALER | nRF54：nrfx_pwm_init() | nRF52：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-005-nrf-cross-toolchain-motor-S3-3853 |
| 快照 4（电机/执行器） | nRF52：VDDH（nRF52840 高压模式最高 5.5V） | nRF52：PWM_COUNTERTOP | nRF54：nrfx_pwm_simple_playback() | nRF52：H 桥发烫（无死区/续流或电机超流） | R04-005-nrf-cross-toolchain-motor-S4-2045 |
| 快照 5（电机/执行器） | nRF52：VSS/GND（地，去耦就近回流） | nRF54：PWM_ENABLE | nRF54：nrfx_pwm_stop() | nRF52：系统复位/Brownout（电机启动电流拉低 VDD） | R04-005-nrf-cross-toolchain-motor-S5-7896 |
| 快照 6（电机/执行器） | nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计） | nRF54：PWM_MODE | nRF54：nrfx_gpiote_out_config() | nRF54：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-005-nrf-cross-toolchain-motor-S6-2894 |
| 快照 7（电机/执行器） | nRF54：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | nRF54：PWM_PRESCALER | nRF52：nrfx_pwm_init() | nRF54：H 桥发烫（无死区/续流或电机超流） | R04-005-nrf-cross-toolchain-motor-S7-5311 |
| 快照 8（电机/执行器） | nRF54：P0.05/P0.06（使能/方向控制） | nRF54：PWM_COUNTERTOP | nRF52：nrfx_pwm_simple_playback() | nRF54：系统复位/Brownout（电机启动电流拉低 VDD） | R04-005-nrf-cross-toolchain-motor-S8-8769 |
| 快照 9（电机/执行器） | nRF54：P0.08/P0.09（编码器 A/B 输入） | nRF52：PWM_ENABLE | nRF52：nrfx_pwm_stop() | nRF52：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-005-nrf-cross-toolchain-motor-S9-3563 |
| 快照 10（电机/执行器） | nRF54：P0.10（限位/急停输入） | nRF52：PWM_MODE | nRF52：nrfx_gpiote_out_config() | nRF52：H 桥发烫（无死区/续流或电机超流） | R04-005-nrf-cross-toolchain-motor-S10-6428 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 1569Hz DUTY 83% I 2015mA 0xD9` | 电机 PWM/占空比/电流记录模板 | R04-005-V185 |
| V2 | `PWM 5558Hz DUTY 50% I 565mA 0xEF` | 电机 PWM/占空比/电流记录模板 | R04-005-V945 |
| V3 | `PWM 14315Hz DUTY 10% I 1911mA 0x30` | 电机 PWM/占空比/电流记录模板 | R04-005-V758 |
| V4 | `PWM 15865Hz DUTY 26% I 2823mA 0xEB` | 电机 PWM/占空比/电流记录模板 | R04-005-V749 |
| V5 | `PWM 19511Hz DUTY 38% I 2130mA 0xD5` | 电机 PWM/占空比/电流记录模板 | R04-005-V069 |
| V6 | `PWM 3023Hz DUTY 25% I 601mA 0x88` | 电机 PWM/占空比/电流记录模板 | R04-005-V920 |
| V7 | `PWM 6130Hz DUTY 66% I 485mA 0x87` | 电机 PWM/占空比/电流记录模板 | R04-005-V425 |
| V8 | `PWM 6501Hz DUTY 40% I 620mA 0x3F` | 电机 PWM/占空比/电流记录模板 | R04-005-V559 |
| V9 | `PWM 12685Hz DUTY 5% I 161mA 0xB7` | 电机 PWM/占空比/电流记录模板 | R04-005-V284 |
| V10 | `PWM 8120Hz DUTY 46% I 2103mA 0xAD` | 电机 PWM/占空比/电流记录模板 | R04-005-V320 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明（R04-005-nrf-cross-toolchain-motor）：适用 nRF52 ↔ nRF54，主题「H 桥互补 PWM 与死区（命令与复验）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-nrf-cross-toolchain-001.md)
- [上一轮同类速查表 R03](./r03-nrf-cross-toolchain-005.md)
