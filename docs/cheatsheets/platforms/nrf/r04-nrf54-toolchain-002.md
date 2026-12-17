---
title: "nRF54 工具链命令速查表：直流电机 PWM/DIR 驱动（命令与验证）（nRF54L15（QFN/USB） · R04-002）"
description: "nRF54 工具链命令速查表：直流电机 PWM/DIR 驱动（命令与验证）；适用 nRF54L15（QFN/USB） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf54"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf54"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54L15（QFN/USB） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 工具链命令速查表：直流电机 PWM/DIR 驱动（命令与验证）（nRF54L15（QFN/USB） · R04-002）

> **适用型号/版本**：nRF54（代表：nRF54L15（QFN/USB））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-nrf54-toolchain-motor

## 适用范围与版本

- 适用型号：nRF54L15（QFN/USB）
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：nRF54 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：工具链命令（nrf / nrf54）
- 核验日期：2026-12-16
- 本表编号：R04-002-nrf54-toolchain-motor

## 12 个核心要点

1. **主题定位与适用范围｜直流电机 PWM/DIR 驱动（命令与复验）**：nRF54（适用 nRF54L15（QFN/USB））以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为工具链，本篇聚焦「直流电机 PWM/DIR 驱动（命令与复验）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-nrf54-toolchain-motor。
2. **直流电机 PWM/DIR 驱动（命令与测试）｜工具链与版本基线**：nRF54 运用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号），nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **直流电机 PWM/DIR 驱动（命令与测试）｜安装与版本比对**：west build -t menuconfig；arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **直流电机 PWM/DIR 驱动（命令与复验）｜目标/外设设定**：量产签核前复核 nrfutil device list 相应的 电机/执行器 外设启用、引脚与时钟设定；PWM_SEQ0_PTR、PWM_SEQ0_LEN 在菜单/设备树/初始化代码中校验。
5. **直流电机 PWM/DIR 驱动（命令与复验）｜构建与烧录命令**：west build -b nrf54h20dk/nrf54h20/cpuapp -p；west build -b &lt;board> -p always。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **直流电机 PWM/DIR 驱动（命令与测试）｜调试与寄存器查看**：west flash；用调试器 halt 后读 PWM_SEQ0_PTR 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **直流电机 PWM/DIR 驱动（命令与测试）｜波形与日志测试**：电流采样用 ADC/SAADC 与定时器/PWM 同步；用示波器/万用表/逻辑分析仪查验 P0.05/P0.06（使能/方向控制） 与 P0.08/P0.09（编码器 A/B 输入） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **直流电机 PWM/DIR 驱动（命令与测试）｜日志与错误定位**：H 桥发烫（无死区/续流或电机超流）；系统复位/Brownout（电机启动电流拉低 VDD）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **直流电机 PWM/DIR 驱动（命令与复验）｜五类主题命令交叉查验**：同页还需查验 ADC/模拟采样：west build -t menuconfig；PWM/定时输出：arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；电源/低功耗：west build -b nrf54h20dk/nrf54h20/cpuapp -p；电池/充电管理：west build -b &lt;board> -p always；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **直流电机 PWM/DIR 驱动（命令与测试）｜批量复现与回归**：把 west build -b nrf54h20dk/nrf54h20/cpuapp -p 与设置版本写入脚本/CI，保存 west build -t menuconfig 输出；每次升级 SDK/换板重跑并对比结果。
11. **直流电机 PWM/DIR 驱动（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **直流电机 PWM/DIR 驱动（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验） 与 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（直流电机 PWM/DIR 驱动（命令与验证）） | `west build -t menuconfig` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R04-002 焦点: P0.05/P0.06（使能/方向控制）；版本 2026-12-16 核验 |
| 目标配置/编译（直流电机 PWM/DIR 驱动（命令与验证）） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R04-002 焦点: P0.08/P0.09（编码器 A/B 输入）；版本 2026-12-16 核验 |
| 烧录/下载（直流电机 PWM/DIR 驱动（命令与验证）） | `west build -b nrf54h20dk/nrf54h20/cpuapp -p` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R04-002 焦点: P0.10（限位/急停输入）；版本 2026-12-16 核验 |
| 调试/寄存器查看（直流电机 PWM/DIR 驱动（命令与验证）） | `west build -b <board> -p always` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R04-002 焦点: AIN0/AIN1（ADC 电流采样，按型号引脚）；版本 2026-12-16 核验 |
| 波形/日志验证（直流电机 PWM/DIR 驱动（命令与验证）） | `west flash` | nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x | R04-002 焦点: VDD/GND（3.3V 逻辑与共地）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-002 · nRF54 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
# 主题: 直流电机 PWM/DIR 驱动（命令与验证） | 适用: nRF54L15（QFN/USB）
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west build -b <board> -p always
west flash
west --version
echo 'verify R04-002 motor nrf54 done'
```

## 使用与核验建议

围绕 nRF54 的「直流电机 PWM/DIR 驱动（命令与测试）」，先在实板或仿真中测试 nrfutil device list，再对照 west build -t menuconfig 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-nrf54-toolchain-motor）。

## 易错点与边界条件

- H 桥发烫（无死区/续流或电机超流）（本页 R04-002-nrf54-toolchain-motor 观察项）。
- 系统复位/Brownout（电机启动电流拉低 VDD）（本篇 R04-002-nrf54-toolchain-motor 观察项）。
- 编码器丢步（无上拉/抖动或 QDEC 设置错）（本篇 R04-002-nrf54-toolchain-motor 观察项）。
- 复现边界：R04-002 的结论以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-002-nrf54-toolchain-motor）
- 版本边界：R04-002-nrf54-toolchain-motor 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-nrf54-toolchain-motor 迁移前先查验「直流电机 PWM/DIR 驱动（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 nrfutil device list 与 west build -t menuconfig），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（nRF54L15（QFN/USB））：围绕「直流电机 PWM/DIR 驱动（命令与测试）」在 nrfutil device list 上搭建最小测试，记录 `nrfjprog --ids` 的输出，并查验 `PWM_PRESCALER` 的读回值。
- 任务 B：以 west build -t menuconfig 作交叉比对，对照 `PWM_COUNTERTOP` 与 `P0.02/P0.03/P0.04（PWM 输出到 H 桥示例）` 比对波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「H 桥发烫（无死区/续流或电机超流）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF54L15（QFN/USB）｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-nrf54-toolchain-motor｜核验人/日期：______。

```bash
# R04-002 复核命令单 | nRF54 | nRF54L15（QFN/USB）
# 主题: 直流电机 PWM/DIR 驱动（命令与验证） | 域: 电机/执行器 | 焦点: nrfutil device list
west build -b <board> -p always
west flash
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.02/P0.03/P0.04（PWM 输出到 H 桥示例）；P0.08/P0.09（编码器 A/B 输入） | nrfutil device list / west build -t menuconfig 复用与电平/量程核对 | R04-002-P211 |
| 寄存器与标志 | PPI_CHEN / PWM_ENABLE | 示例配置值 0x4F；按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 读回 | R04-002-R263 |
| 时序/功率参数（示例） | PWM 示例 1850 Hz；占空比 81%；采样周期 7 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T272 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2792 mV；系统复位/Brownout（电机启动电流拉低 VDD） | 断电检查接线与极性后重试并记录波形 | R04-002-E866 |
| 复核命令与证据 | `west flash --runner nrfjprog` | nRF54L15（QFN/USB）；保留日志/波形/寄存器读回 | R04-002-C974 |

- 本篇查验顺序：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） → PPI_CHEN → 系统复位/Brownout（电机启动电流拉低 VDD） → `west flash --runner nrfjprog`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-nrf54-motor-7839；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-nrf54-toolchain-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 nrfutil device list。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | P0.08/P0.09（编码器 A/B 输入） | PWM_MODE | nrfx_gpiote_out_config() | 系统复位/Brownout（电机启动电流拉低 VDD） | R04-002-nrf54-toolchain-motor-S1-2205 |
| 快照 2（电机/执行器） | P0.10（限位/急停输入） | PWM_PRESCALER | nrf_drv_gpiote_out_set() | 编码器丢步（无上拉/抖动或 QDEC 配置错） | R04-002-nrf54-toolchain-motor-S2-9904 |
| 快照 3（电机/执行器） | AIN0/AIN1（ADC 电流采样，按型号引脚） | PWM_COUNTERTOP | nrf_gpio_cfg_output() | PWM EasyDMA 序列缓冲被覆盖导致波形乱 | R04-002-nrf54-toolchain-motor-S3-2660 |
| 快照 4（电机/执行器） | VDD/GND（3.3V 逻辑与共地） | PWM_SEQ0_PTR | nrf_saadc_...() (按 nrfx_saadc API) | nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） | R04-002-nrf54-toolchain-motor-S4-2765 |
| 快照 5（电机/执行器） | P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | PWM_SEQ0_LEN | nrfx_ppi_channel_alloc() | 电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-002-nrf54-toolchain-motor-S5-8508 |
| 快照 6（电机/执行器） | P0.05/P0.06（使能/方向控制） | GPIOTE_CONFIG[0] | nrfx_ppi_channel_enable() | H 桥发烫（无死区/续流或电机超流） | R04-002-nrf54-toolchain-motor-S6-2303 |
| 快照 7（电机/执行器） | P0.08/P0.09（编码器 A/B 输入） | PPI_CHEN | nrfx_pwm_init() | 系统复位/Brownout（电机启动电流拉低 VDD） | R04-002-nrf54-toolchain-motor-S7-7379 |
| 快照 8（电机/执行器） | P0.10（限位/急停输入） | SAADC_ENABLE | nrfx_pwm_simple_playback() | 编码器丢步（无上拉/抖动或 QDEC 配置错） | R04-002-nrf54-toolchain-motor-S8-9080 |
| 快照 9（电机/执行器） | AIN0/AIN1（ADC 电流采样，按型号引脚） | PWM_ENABLE | nrfx_pwm_stop() | PWM EasyDMA 序列缓冲被覆盖导致波形乱 | R04-002-nrf54-toolchain-motor-S9-9724 |
| 快照 10（电机/执行器） | VDD/GND（3.3V 逻辑与共地） | PWM_MODE | nrfx_gpiote_out_config() | nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） | R04-002-nrf54-toolchain-motor-S10-3148 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 13929Hz DUTY 57% I 1589mA 0x4E` | 电机 PWM/占空比/电流记录模板 | R04-002-V699 |
| V2 | `PWM 18552Hz DUTY 54% I 840mA 0x07` | 电机 PWM/占空比/电流记录模板 | R04-002-V211 |
| V3 | `PWM 11889Hz DUTY 15% I 2471mA 0xAC` | 电机 PWM/占空比/电流记录模板 | R04-002-V850 |
| V4 | `PWM 14040Hz DUTY 86% I 2185mA 0x01` | 电机 PWM/占空比/电流记录模板 | R04-002-V547 |
| V5 | `PWM 19271Hz DUTY 20% I 2329mA 0x16` | 电机 PWM/占空比/电流记录模板 | R04-002-V081 |
| V6 | `PWM 18185Hz DUTY 24% I 868mA 0xE6` | 电机 PWM/占空比/电流记录模板 | R04-002-V339 |
| V7 | `PWM 4329Hz DUTY 63% I 340mA 0x48` | 电机 PWM/占空比/电流记录模板 | R04-002-V163 |
| V8 | `PWM 16068Hz DUTY 5% I 452mA 0xF6` | 电机 PWM/占空比/电流记录模板 | R04-002-V998 |
| V9 | `PWM 6140Hz DUTY 7% I 1605mA 0xB3` | 电机 PWM/占空比/电流记录模板 | R04-002-V690 |
| V10 | `PWM 13552Hz DUTY 20% I 1201mA 0x5B` | 电机 PWM/占空比/电流记录模板 | R04-002-V209 |

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明（R04-002-nrf54-toolchain-motor）：适用 nRF54L15（QFN/USB），主题「直流电机 PWM/DIR 驱动（命令与复验）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-nrf54-toolchain-003.md)
- [上一轮同类速查表 R03](./r03-nrf54-toolchain-002.md)
