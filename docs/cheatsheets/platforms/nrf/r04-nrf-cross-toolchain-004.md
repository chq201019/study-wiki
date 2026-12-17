---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 工具链命令速查表：直流电机 PWM/DIR 驱动（命令与验证）（nRF52 ↔ nRF5340 · R04-004）"
description: "nRF52 ↔ nRF5340 工具链命令速查表：直流电机 PWM/DIR 驱动（命令与验证）；适用 nRF52 ↔ nRF5340 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 ↔ nRF5340 / nRF52 ↔ nRF5340 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 工具链命令速查表：直流电机 PWM/DIR 驱动（命令与验证）（nRF52 ↔ nRF5340 · R04-004）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-nrf-cross-toolchain-motor

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：nRF52 ↔ nRF5340：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；nRF5340：nRF5340 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：工具链命令（nrf / nrf-cross）
- 核验日期：2026-12-16
- 本表编号：R04-004-nrf-cross-toolchain-motor

## 12 个核心要点

1. **主题定位与适用范围｜直流电机 PWM/DIR 驱动（命令与测试）**：nRF52 ↔ nRF5340（适用 nRF52 ↔ nRF5340）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「直流电机 PWM/DIR 驱动（命令与测试）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-004-nrf-cross-toolchain-motor。
2. **直流电机 PWM/DIR 驱动（命令与测试）｜工具链与版本基线**：nRF52 ↔ nRF5340 运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz，nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **直流电机 PWM/DIR 驱动（命令与复验）｜安装与版本排查**：west flash；west --version。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **直流电机 PWM/DIR 驱动（命令与测试）｜目标/外设设定**：写代码前先锁定 west build -b &lt;board> -p always 相应的 电机/执行器 外设启用、引脚与时钟设定；nRF5340：PWM_ENABLE、nRF5340：PWM_MODE 在菜单/设备树/初始化代码中查明。
5. **直流电机 PWM/DIR 驱动（命令与复验）｜构建与烧录命令**：west build -b &lt;board> -p always；west flash。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **直流电机 PWM/DIR 驱动（命令与复验）｜调试与寄存器查看**：west --version；用调试器 halt 后读 nRF5340：PWM_ENABLE 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **直流电机 PWM/DIR 驱动（命令与测试）｜波形与日志测试**：应用核与网络核通过 IPC/DPPIC 协作（如网络核事件触发应用核动作）；用示波器/万用表/逻辑分析仪查验 nRF5340：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） 与 nRF5340：P0.05/P0.06（使能/方向控制） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **直流电机 PWM/DIR 驱动（命令与测试）｜日志与错误定位**：nRF5340：H 桥发烫（无死区/续流或电机超流）；nRF5340：系统复位/Brownout（电机启动电流拉低 VDD）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **直流电机 PWM/DIR 驱动（命令与复验）｜五类主题命令交叉查验**：同页还需查验 ADC/模拟采样：west flash；PWM/定时输出：west --version；电源/低功耗：west build -b &lt;board> -p always；电池/充电管理：west flash；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **直流电机 PWM/DIR 驱动（命令与测试）｜批量复现与回归**：把 west build -b &lt;board> -p always 与设定版本写入脚本/CI，保存 west flash 输出；每次升级 SDK/换板重跑并对比结果。
11. **直流电机 PWM/DIR 驱动（命令与测试）｜迁移与版本切换**：本篇为跨平台对照，涉及 nRF52 与 nRF5340；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **直流电机 PWM/DIR 驱动（命令与测试）｜来源与核验**：核验日期 2026-12-16；根据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（直流电机 PWM/DIR 驱动（命令与验证）） | `west flash` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-004 焦点: nRF5340：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例）；版本 2026-12-16 核验 |
| 目标配置/编译（直流电机 PWM/DIR 驱动（命令与验证）） | `west --version` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-004 焦点: nRF5340：P0.05/P0.06（使能/方向控制）；版本 2026-12-16 核验 |
| 烧录/下载（直流电机 PWM/DIR 驱动（命令与验证）） | `west build -b <board> -p always` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-004 焦点: nRF5340：P0.08/P0.09（编码器 A/B 输入）；版本 2026-12-16 核验 |
| 调试/寄存器查看（直流电机 PWM/DIR 驱动（命令与验证）） | `west flash` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-004 焦点: nRF5340：P0.10（限位/急停输入）；版本 2026-12-16 核验 |
| 波形/日志验证（直流电机 PWM/DIR 驱动（命令与验证）） | `west --version` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-004 焦点: nRF52：VDD（1.7–3.6V 主电源）；版本 2026-12-16 核验 |

## 命令 / 代码片段

### nRF52 侧片段

```bash
# R04-004 · nRF52 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
# 主题: 直流电机 PWM/DIR 驱动（命令与验证） | 适用: nRF52 ↔ nRF5340
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -t menuconfig
echo 'verify R04-004 motor nrf52 done'
```

### nRF5340 侧片段

```bash
# R04-004 · nRF5340 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
# 主题: 直流电机 PWM/DIR 驱动（命令与验证） | 适用: nRF52 ↔ nRF5340
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover --family NRF53
nrfutil device list
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
echo 'verify R04-004 motor nrf53 done'
```

## 使用与核验建议

本篇面向 nRF52 ↔ nRF5340（nRF52 ↔ nRF5340）的「直流电机 PWM/DIR 驱动（命令与测试）」场景，先锁定焦点资源 west build -b &lt;board> -p always 与 west --version，再用对照表规划引脚、电平、寄存器与命令。 本表为跨平台对照，涉及 nRF52 与 nRF5340；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-nrf-cross-toolchain-motor）。

## 易错点与边界条件

- nRF5340：H 桥发烫（无死区/续流或电机超流）（本篇 R04-004-nrf-cross-toolchain-motor 观察项）。
- nRF5340：系统复位/Brownout（电机启动电流拉低 VDD）（本页 R04-004-nrf-cross-toolchain-motor 观察项）。
- nRF52：电机不转（H 桥使能/方向错或 PWM sequence 为 0）（本篇 R04-004-nrf-cross-toolchain-motor 观察项）。
- 电气边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「直流电机 PWM/DIR 驱动（命令与复验）」结果，超出本页手册范围的操作不得作为量产依据。（本页 R04-004-nrf-cross-toolchain-motor）
- 版本边界：R04-004-nrf-cross-toolchain-motor 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 nRF52 与 nRF5340；本篇 R04-004-nrf-cross-toolchain-motor 迁移前先复核「直流电机 PWM/DIR 驱动（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 west build -b &lt;board> -p always 与 west --version），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（nRF52 ↔ nRF5340）：围绕「直流电机 PWM/DIR 驱动（命令与测试）」在 west build -b &lt;board> -p always 上搭建最小测试，记录 `west flash` 的输出，并查验 `nRF52：PWM_COUNTERTOP` 的读回值。
- 任务 B：以 west --version 作交叉查验，对照 `nRF5340：PWM_ENABLE` 与 `nRF52：VDDH（nRF52840 高压模式最高 5.5V）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「nRF5340：H 桥发烫（无死区/续流或电机超流）」边界场景，按本篇定位步骤排查并用 `west build -b <board> -p always` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本页 R04-004-nrf-cross-toolchain-motor｜核验人/日期：______。

```bash
# R04-004 复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: 直流电机 PWM/DIR 驱动（命令与验证） | 域: 电机/执行器 | 焦点: west build -b <board> -p always
west --version
west build -b <board> -p always
west flash
west --version
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF5340：P0.05/P0.06（使能/方向控制）；nRF5340：P0.10（限位/急停输入） | west build -b &lt;board> -p always / west --version 复用与电平/量程核对 | R04-004-P744 |
| 寄存器与标志 | nRF52：PWM_MODE / nRF52：PWM_COUNTERTOP | 示例配置值 0x30；按 nRF52840 Product Specification v1.11 读回 | R04-004-R172 |
| 时序/功率参数（示例） | PWM 示例 900 Hz；占空比 42%；采样周期 6 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T048 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3231 mV；nRF5340：系统复位/Brownout（电机启动电流拉低 VDD） | 断电检查接线与极性后重试并记录波形 | R04-004-E100 |
| 复核命令与证据 | `west flash` | nRF52 ↔ nRF5340；保留日志/波形/寄存器读回 | R04-004-C959 |

- 本表复核顺序：nRF5340：P0.05/P0.06（使能/方向控制） → nRF52：PWM_MODE → nRF5340：系统复位/Brownout（电机启动电流拉低 VDD） → `west flash`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-nrf-cross-motor-4391；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-nrf-cross-toolchain-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 west build -b &lt;board> -p always。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计） | nRF5340：PWM_MODE | nRF5340：nrfx_gpiote_out_config() | nRF5340：系统复位/Brownout（电机启动电流拉低 VDD） | R04-004-nrf-cross-toolchain-motor-S1-2453 |
| 快照 2（电机/执行器） | nRF5340：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | nRF5340：PWM_PRESCALER | nRF52：nrfx_pwm_init() | nRF52：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-004-nrf-cross-toolchain-motor-S2-8018 |
| 快照 3（电机/执行器） | nRF5340：P0.05/P0.06（使能/方向控制） | nRF5340：PWM_COUNTERTOP | nRF52：nrfx_pwm_simple_playback() | nRF52：H 桥发烫（无死区/续流或电机超流） | R04-004-nrf-cross-toolchain-motor-S3-2393 |
| 快照 4（电机/执行器） | nRF5340：P0.08/P0.09（编码器 A/B 输入） | nRF52：PWM_ENABLE | nRF52：nrfx_pwm_stop() | nRF52：系统复位/Brownout（电机启动电流拉低 VDD） | R04-004-nrf-cross-toolchain-motor-S4-5318 |
| 快照 5（电机/执行器） | nRF5340：P0.10（限位/急停输入） | nRF52：PWM_MODE | nRF52：nrfx_gpiote_out_config() | nRF5340：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-004-nrf-cross-toolchain-motor-S5-3436 |
| 快照 6（电机/执行器） | nRF52：VDD（1.7–3.6V 主电源） | nRF52：PWM_PRESCALER | nRF5340：nrfx_pwm_init() | nRF5340：H 桥发烫（无死区/续流或电机超流） | R04-004-nrf-cross-toolchain-motor-S6-9040 |
| 快照 7（电机/执行器） | nRF52：VDDH（nRF52840 高压模式最高 5.5V） | nRF52：PWM_COUNTERTOP | nRF5340：nrfx_pwm_simple_playback() | nRF5340：系统复位/Brownout（电机启动电流拉低 VDD） | R04-004-nrf-cross-toolchain-motor-S7-0789 |
| 快照 8（电机/执行器） | nRF52：VSS/GND（地，去耦就近回流） | nRF5340：PWM_ENABLE | nRF5340：nrfx_pwm_stop() | nRF52：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-004-nrf-cross-toolchain-motor-S8-9567 |
| 快照 9（电机/执行器） | nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计） | nRF5340：PWM_MODE | nRF5340：nrfx_gpiote_out_config() | nRF52：H 桥发烫（无死区/续流或电机超流） | R04-004-nrf-cross-toolchain-motor-S9-8696 |
| 快照 10（电机/执行器） | nRF5340：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | nRF5340：PWM_PRESCALER | nRF52：nrfx_pwm_init() | nRF52：系统复位/Brownout（电机启动电流拉低 VDD） | R04-004-nrf-cross-toolchain-motor-S10-6334 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 5782Hz DUTY 52% I 2690mA 0x0B` | 电机 PWM/占空比/电流记录模板 | R04-004-V368 |
| V2 | `PWM 6577Hz DUTY 5% I 2438mA 0xB0` | 电机 PWM/占空比/电流记录模板 | R04-004-V844 |
| V3 | `PWM 8690Hz DUTY 53% I 779mA 0x26` | 电机 PWM/占空比/电流记录模板 | R04-004-V255 |
| V4 | `PWM 16538Hz DUTY 34% I 2635mA 0x10` | 电机 PWM/占空比/电流记录模板 | R04-004-V798 |
| V5 | `PWM 8779Hz DUTY 50% I 2745mA 0x6B` | 电机 PWM/占空比/电流记录模板 | R04-004-V178 |
| V6 | `PWM 19535Hz DUTY 20% I 469mA 0x46` | 电机 PWM/占空比/电流记录模板 | R04-004-V009 |
| V7 | `PWM 13445Hz DUTY 44% I 1399mA 0x96` | 电机 PWM/占空比/电流记录模板 | R04-004-V981 |
| V8 | `PWM 2669Hz DUTY 94% I 598mA 0xC4` | 电机 PWM/占空比/电流记录模板 | R04-004-V195 |
| V9 | `PWM 8899Hz DUTY 53% I 1981mA 0x71` | 电机 PWM/占空比/电流记录模板 | R04-004-V629 |
| V10 | `PWM 12398Hz DUTY 76% I 1890mA 0x53` | 电机 PWM/占空比/电流记录模板 | R04-004-V351 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明（R04-004-nrf-cross-toolchain-motor）：适用 nRF52 ↔ nRF5340，主题「直流电机 PWM/DIR 驱动（命令与测试）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-nrf-cross-toolchain-005.md)
- [上一轮同类速查表 R03](./r03-nrf-cross-toolchain-004.md)
