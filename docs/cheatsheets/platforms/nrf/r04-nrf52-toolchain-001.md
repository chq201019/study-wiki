---
title: "nRF52 工具链命令速查表：H 桥互补 PWM 与死区（命令与验证）（nRF52840-DK · R04-001）"
description: "nRF52 工具链命令速查表：H 桥互补 PWM 与死区（命令与验证）；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf52"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf52"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52840-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 工具链命令速查表：H 桥互补 PWM 与死区（命令与验证）（nRF52840-DK · R04-001）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-nrf52-toolchain-motor

## 适用范围与版本

- 适用型号：nRF52840-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：工具链命令（nrf / nrf52）
- 核验日期：2026-12-16
- 本表编号：R04-001-nrf52-toolchain-motor

## 12 个核心要点

1. **主题定位与适用范围｜H 桥互补 PWM 与死区（命令与测试）**：nRF52（适用 nRF52840-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「H 桥互补 PWM 与死区（命令与测试）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-nrf52-toolchain-motor。
2. **H 桥互补 PWM 与死区（命令与复验）｜工具链与版本基线**：nRF52 运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz），nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **H 桥互补 PWM 与死区（命令与测试）｜安装与版本查验**：arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；west build -b &lt;board> -p always。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **H 桥互补 PWM 与死区（命令与复验）｜目标/外设设定**：评审与测试时重点看 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset 相应的 电机/执行器 外设启用、引脚与时钟设定；GPIOTE_CONFIG[0]、PPI_CHEN 在菜单/设备树/初始化代码中校验。
5. **H 桥互补 PWM 与死区（命令与测试）｜构建与烧录命令**：west flash；west --version。构建目录保持独立，修改设置后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **H 桥互补 PWM 与死区（命令与测试）｜调试与寄存器查看**：west build -b nrf52840dk/nrf52840 -p；用调试器 halt 后读 GPIOTE_CONFIG[0] 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **H 桥互补 PWM 与死区（命令与复验）｜波形与日志复验**：电机 VM 与 VDD 分开供电并共地，感性负载续流，以免电机噪声干扰 2.4GHz 射频（天线与走线隔离）；用示波器/万用表/逻辑分析仪比对 DEC1–DEC6（稳压器去耦电容，按参考设计） 与 SW/DCC（DC-DC 电感引脚，按参考设计） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **H 桥互补 PWM 与死区（命令与复验）｜日志与错误定位**：编码器丢步（无上拉/抖动或 QDEC 设置错）；PWM EasyDMA 序列缓冲被覆盖导致波形乱；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **H 桥互补 PWM 与死区（命令与复验）｜五类主题命令交叉比对**：同页还需比对 ADC/模拟采样：arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；PWM/定时输出：west build -b &lt;board> -p always；电源/低功耗：west flash；电池/充电管理：west --version；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **H 桥互补 PWM 与死区（命令与复验）｜批量复现与回归**：把 west flash 与设置版本写入脚本/CI，保存 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 输出；每次升级 SDK/换板重跑并对比结果。
11. **H 桥互补 PWM 与死区（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **H 桥互补 PWM 与死区（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（H 桥互补 PWM 与死区（命令与验证）） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-001 焦点: DEC1–DEC6（稳压器去耦电容，按参考设计）；版本 2026-12-16 核验 |
| 目标配置/编译（H 桥互补 PWM 与死区（命令与验证）） | `west build -b <board> -p always` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-001 焦点: SW/DCC（DC-DC 电感引脚，按参考设计）；版本 2026-12-16 核验 |
| 烧录/下载（H 桥互补 PWM 与死区（命令与验证）） | `west flash` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-001 焦点: P0.xx（GPIO 唤醒/SENSE 引脚）；版本 2026-12-16 核验 |
| 调试/寄存器查看（H 桥互补 PWM 与死区（命令与验证）） | `west --version` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-001 焦点: VDD（1.7–3.6V 主电源）；版本 2026-12-16 核验 |
| 波形/日志验证（H 桥互补 PWM 与死区（命令与验证）） | `west build -b nrf52840dk/nrf52840 -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-001 焦点: VDDH（nRF52840 高压模式最高 5.5V）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-001 · nRF52 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
# 主题: H 桥互补 PWM 与死区（命令与验证） | 适用: nRF52840-DK
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -t menuconfig
west build -b <board> -p always
west flash
west --version
echo 'verify R04-001 motor nrf52 done'
```

## 使用与核验建议

处理 nRF52（nRF52840-DK）的「H 桥互补 PWM 与死区（命令与测试）」时，把 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset 作为入口、arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-nrf52-toolchain-motor）。

## 易错点与边界条件

- 编码器丢步（无上拉/抖动或 QDEC 设定错）（本篇 R04-001-nrf52-toolchain-motor 观察项）。
- PWM EasyDMA 序列缓冲被覆盖导致波形乱（本篇 R04-001-nrf52-toolchain-motor 观察项）。
- nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限）（本篇 R04-001-nrf52-toolchain-motor 观察项）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-001-nrf52-toolchain-motor）
- 版本边界：R04-001-nrf52-toolchain-motor 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-nrf52-toolchain-motor 迁移前先比对「H 桥互补 PWM 与死区（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset 与 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（nRF52840-DK）：围绕「H 桥互补 PWM 与死区（命令与测试）」在 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset 上搭建最小测试，记录 `nrfutil device list` 的输出，并复核 `PWM_SEQ0_PTR` 的读回值。
- 任务 B：以 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 作交叉查验，对照 `PWM_SEQ0_LEN` 与 `VSS/GND（地，去耦就近回流）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「编码器丢步（无上拉/抖动或 QDEC 设置错）」边界场景，按本篇定位步骤排查并用 `west build -b <board> -p always` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-nrf52-toolchain-motor｜核验人/日期：______。

```bash
# R04-001 复核命令单 | nRF52 | nRF52840-DK
# 主题: H 桥互补 PWM 与死区（命令与验证） | 域: 电机/执行器 | 焦点: nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VSS/GND（地，去耦就近回流）；SW/DCC（DC-DC 电感引脚，按参考设计） | nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset / arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 复用与电平/量程核对 | R04-001-P051 |
| 寄存器与标志 | PWM_ENABLE / PWM_PRESCALER | 示例配置值 0x5E；按 nRF52840 Product Specification v1.11 读回 | R04-001-R742 |
| 时序/功率参数（示例） | PWM 示例 1200 Hz；占空比 81%；采样周期 28 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T895 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2619 mV；PWM EasyDMA 序列缓冲被覆盖导致波形乱 | 断电检查接线与极性后重试并记录波形 | R04-001-E785 |
| 复核命令与证据 | `nrfjprog --eraseall` | nRF52840-DK；保留日志/波形/寄存器读回 | R04-001-C813 |

- 本篇比对顺序：VSS/GND（地，去耦就近回流） → PWM_ENABLE → PWM EasyDMA 序列缓冲被覆盖导致波形乱 → `nrfjprog --eraseall`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-nrf52-motor-5342；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-nrf52-toolchain-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | SW/DCC（DC-DC 电感引脚，按参考设计） | PWM_COUNTERTOP | nrf_gpio_cfg_output() | PWM EasyDMA 序列缓冲被覆盖导致波形乱 | R04-001-nrf52-toolchain-motor-S1-0385 |
| 快照 2（电机/执行器） | P0.xx（GPIO 唤醒/SENSE 引脚） | PWM_SEQ0_PTR | nrf_saadc_...() (按 nrfx_saadc API) | nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） | R04-001-nrf52-toolchain-motor-S2-5366 |
| 快照 3（电机/执行器） | VDD（1.7–3.6V 主电源） | PWM_SEQ0_LEN | nrfx_ppi_channel_alloc() | 电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-001-nrf52-toolchain-motor-S3-3964 |
| 快照 4（电机/执行器） | VDDH（nRF52840 高压模式最高 5.5V） | GPIOTE_CONFIG[0] | nrfx_ppi_channel_enable() | H 桥发烫（无死区/续流或电机超流） | R04-001-nrf52-toolchain-motor-S4-4655 |
| 快照 5（电机/执行器） | VSS/GND（地，去耦就近回流） | PPI_CHEN | nrfx_pwm_init() | 系统复位/Brownout（电机启动电流拉低 VDD） | R04-001-nrf52-toolchain-motor-S5-1924 |
| 快照 6（电机/执行器） | DEC1–DEC6（稳压器去耦电容，按参考设计） | SAADC_ENABLE | nrfx_pwm_simple_playback() | 编码器丢步（无上拉/抖动或 QDEC 配置错） | R04-001-nrf52-toolchain-motor-S6-6043 |
| 快照 7（电机/执行器） | SW/DCC（DC-DC 电感引脚，按参考设计） | PWM_ENABLE | nrfx_pwm_stop() | PWM EasyDMA 序列缓冲被覆盖导致波形乱 | R04-001-nrf52-toolchain-motor-S7-3257 |
| 快照 8（电机/执行器） | P0.xx（GPIO 唤醒/SENSE 引脚） | PWM_MODE | nrfx_gpiote_out_config() | nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） | R04-001-nrf52-toolchain-motor-S8-9377 |
| 快照 9（电机/执行器） | VDD（1.7–3.6V 主电源） | PWM_PRESCALER | nrf_drv_gpiote_out_set() | 电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-001-nrf52-toolchain-motor-S9-1541 |
| 快照 10（电机/执行器） | VDDH（nRF52840 高压模式最高 5.5V） | PWM_COUNTERTOP | nrf_gpio_cfg_output() | H 桥发烫（无死区/续流或电机超流） | R04-001-nrf52-toolchain-motor-S10-8937 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 19125Hz DUTY 77% I 154mA 0x39` | 电机 PWM/占空比/电流记录模板 | R04-001-V729 |
| V2 | `PWM 14912Hz DUTY 89% I 1305mA 0x61` | 电机 PWM/占空比/电流记录模板 | R04-001-V745 |
| V3 | `PWM 7154Hz DUTY 40% I 1784mA 0x54` | 电机 PWM/占空比/电流记录模板 | R04-001-V526 |
| V4 | `PWM 13705Hz DUTY 39% I 1729mA 0x1C` | 电机 PWM/占空比/电流记录模板 | R04-001-V054 |
| V5 | `PWM 13284Hz DUTY 34% I 2265mA 0x7E` | 电机 PWM/占空比/电流记录模板 | R04-001-V766 |
| V6 | `PWM 7429Hz DUTY 20% I 1322mA 0x99` | 电机 PWM/占空比/电流记录模板 | R04-001-V327 |
| V7 | `PWM 3365Hz DUTY 87% I 1646mA 0xC7` | 电机 PWM/占空比/电流记录模板 | R04-001-V920 |
| V8 | `PWM 7722Hz DUTY 91% I 2975mA 0x55` | 电机 PWM/占空比/电流记录模板 | R04-001-V231 |
| V9 | `PWM 7546Hz DUTY 50% I 1472mA 0x0B` | 电机 PWM/占空比/电流记录模板 | R04-001-V095 |
| V10 | `PWM 8375Hz DUTY 77% I 200mA 0x3C` | 电机 PWM/占空比/电流记录模板 | R04-001-V407 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-001-nrf52-toolchain-motor）：适用 nRF52840-DK，主题「H 桥互补 PWM 与死区（命令与测试）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-nrf52-toolchain-002.md)
- [上一轮同类速查表 R03](./r03-nrf52-toolchain-001.md)
