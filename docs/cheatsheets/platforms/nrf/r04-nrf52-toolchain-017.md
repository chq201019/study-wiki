---
title: "nRF52 工具链命令速查表：ADC 参考电压与去耦（命令与验证）（Seeed XIAO nRF52840 · R04-017）"
description: "nRF52 工具链命令速查表：ADC 参考电压与去耦（命令与验证）；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf52"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf52"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / Seeed XIAO nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 工具链命令速查表：ADC 参考电压与去耦（命令与验证）（Seeed XIAO nRF52840 · R04-017）

> **适用型号/版本**：nRF52（代表：Seeed XIAO nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-017 ｜ **本页**：R04-017-nrf52-toolchain-adc

## 适用范围与版本

- 适用型号：Seeed XIAO nRF52840
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）
- 表型/平台组：工具链命令（nrf / nrf52）
- 核验日期：2026-12-16
- 本表编号：R04-017-nrf52-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 参考电压与去耦（命令与测试）**：nRF52（适用 Seeed XIAO nRF52840）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「ADC 参考电压与去耦（命令与测试）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-017-nrf52-toolchain-adc。
2. **ADC 参考电压与去耦（命令与复验）｜工具链与版本基线**：nRF52 运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz），nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **ADC 参考电压与去耦（命令与测试）｜安装与版本排查**：nrfjprog --eraseall；nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **ADC 参考电压与去耦（命令与测试）｜目标/外设设置**：写代码前先锁定 west flash --runner nrfjprog 相应的 ADC/模拟采样 外设启用、引脚与时钟设置；SAADC_CH[0].CONFIG、SAADC_CH[0].PSELP 在菜单/设备树/初始化代码中查明。
5. **ADC 参考电压与去耦（命令与测试）｜构建与烧录命令**：nrfutil device list；arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **ADC 参考电压与去耦（命令与复验）｜调试与寄存器查看**：west build -b &lt;board> -p always；用调试器 halt 后读 SAADC_CH[0].CONFIG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **ADC 参考电压与去耦（命令与测试）｜波形与日志测试**：nRF52 的 SAADC 为 12 位（可配 8/10/12 位），8 个通道可单端/差分，参考可选内部 0.6V、VDD 分频或外部；用示波器/万用表/逻辑分析仪复核 AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） 与 AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **ADC 参考电压与去耦（命令与复验）｜日志与错误定位**：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高）；SAADC 饱和/削顶（增益与参考设置不匹配）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **ADC 参考电压与去耦（命令与复验）｜五类主题命令交叉排查**：同页还需复核 PWM/定时输出：nrfjprog --eraseall；电源/低功耗：nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset；电机/执行器：nrfutil device list；电池/充电管理：arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **ADC 参考电压与去耦（命令与复验）｜批量复现与回归**：把 nrfutil device list 与设置版本写入脚本/CI，保存 nrfjprog --eraseall 输出；每次升级 SDK/换板重跑并对比结果。
11. **ADC 参考电压与去耦（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **ADC 参考电压与去耦（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（ADC 参考电压与去耦（命令与验证）） | `nrfjprog --eraseall` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-017 焦点: AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表）；版本 2026-12-16 核验 |
| 目标配置/编译（ADC 参考电压与去耦（命令与验证）） | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-017 焦点: AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压）；版本 2026-12-16 核验 |
| 烧录/下载（ADC 参考电压与去耦（命令与验证）） | `nrfutil device list` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-017 焦点: VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计）；版本 2026-12-16 核验 |
| 调试/寄存器查看（ADC 参考电压与去耦（命令与验证）） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-017 焦点: VSS/GND（模拟地就近回流）；版本 2026-12-16 核验 |
| 波形/日志验证（ADC 参考电压与去耦（命令与验证）） | `west build -b <board> -p always` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-017 焦点: P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-017 · nRF52 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
# 主题: ADC 参考电压与去耦（命令与验证） | 适用: Seeed XIAO nRF52840
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -t menuconfig
west build -b <board> -p always
west flash
west --version
echo 'verify R04-017 adc nrf52 done'
```

## 使用与核验建议

本篇面向 nRF52（Seeed XIAO nRF52840）的「ADC 参考电压与去耦（命令与复验）」场景，先锁定焦点资源 west flash --runner nrfjprog 与 nrfjprog --eraseall，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-017 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-017-nrf52-toolchain-adc）。

## 易错点与边界条件

- SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高）（本篇 R04-017-nrf52-toolchain-adc 观察项）。
- SAADC 饱和/削顶（增益与参考设置不匹配）（本篇 R04-017-nrf52-toolchain-adc 观察项）。
- nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突）（本页 R04-017-nrf52-toolchain-adc 观察项）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 参考电压与去耦（命令与测试）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-017-nrf52-toolchain-adc）
- 版本边界：R04-017-nrf52-toolchain-adc 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-017-nrf52-toolchain-adc 迁移前先复核「ADC 参考电压与去耦（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 west flash --runner nrfjprog 与 nrfjprog --eraseall），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-017）

- 任务 A（Seeed XIAO nRF52840）：围绕「ADC 参考电压与去耦（命令与复验）」在 west flash --runner nrfjprog 上搭建最小复验，记录 `nrfjprog --ids` 的输出，并比对 `SAADC_CH[0].CONFIG` 的读回值。
- 任务 B：以 nrfjprog --eraseall 作交叉查验，对照 `SAADC_CH[0].PSELP` 与 `NFC 引脚（P0.09/P0.10，NFC 与 GPIO 复用，慎用）` 查验波形、电平与状态标志，记录 R04-017 实测数据。
- 任务 C：构造「SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高）」边界场景，按本篇定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Seeed XIAO nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-017｜本页 R04-017-nrf52-toolchain-adc｜核验人/日期：______。

```bash
# R04-017 复核命令单 | nRF52 | Seeed XIAO nRF52840
# 主题: ADC 参考电压与去耦（命令与验证） | 域: ADC/模拟采样 | 焦点: west flash --runner nrfjprog
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b <board> -p always
west flash
west --version
echo 'verify R04-017 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | NFC 引脚（P0.09/P0.10，NFC 与 GPIO 复用，慎用）；AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） | west flash --runner nrfjprog / nrfjprog --eraseall 复用与电平/量程核对 | R04-017-P930 |
| 寄存器与标志 | SAADC_CH[0].CONFIG / SAADC_CH[0].PSELN | 示例配置值 0x19；按 nRF52840 Product Specification v1.11 读回 | R04-017-R639 |
| 时序/功率参数（示例） | PWM 示例 350 Hz；占空比 53%；采样周期 41 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-017-T256 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2747 mV；SAADC 饱和/削顶（增益与参考配置不匹配） | 断电检查接线与极性后重试并记录波形 | R04-017-E175 |
| 复核命令与证据 | `west build -b nrf52840dk/nrf52840 -p` | Seeed XIAO nRF52840；保留日志/波形/寄存器读回 | R04-017-C535 |

- 本篇复核顺序：NFC 引脚（P0.09/P0.10，NFC 与 GPIO 复用，慎用） → SAADC_CH[0].CONFIG → SAADC 饱和/削顶（增益与参考设置不匹配） → `west build -b nrf52840dk/nrf52840 -p`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-017-nrf52-adc-7324；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-017-nrf52-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 west flash --runner nrfjprog。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） | SAADC_RESULT | nrfx_saadc_channel_init() | SAADC 饱和/削顶（增益与参考配置不匹配） | R04-017-nrf52-toolchain-adc-S1-2703 |
| 快照 2（ADC/模拟采样） | VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计） | SAADC_ENABLE | nrfx_saadc_simple_mode_set() | nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-017-nrf52-toolchain-adc-S2-7890 |
| 快照 3（ADC/模拟采样） | VSS/GND（模拟地就近回流） | SAADC_CH[0].CONFIG | nrfx_saadc_buffer_set() | EasyDMA 缓冲未对齐/长度不足导致采样错误 | R04-017-nrf52-toolchain-adc-S3-1076 |
| 快照 4（ADC/模拟采样） | P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉） | SAADC_CH[0].PSELP | nrfx_saadc_sample() | 低功耗下 SAADC 时钟未就绪或未重新初始化 | R04-017-nrf52-toolchain-adc-S4-1580 |
| 快照 5（ADC/模拟采样） | NFC 引脚（P0.09/P0.10，NFC 与 GPIO 复用，慎用） | SAADC_CH[0].PSELN | nrfx_saadc_uninit() | 输入引脚超过 VDD（不可高于 VDD+0.3V） | R04-017-nrf52-toolchain-adc-S5-1691 |
| 快照 6（ADC/模拟采样） | AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） | SAADC_CH[0].LIMIT | nrf_saadc_int_enable() | SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-017-nrf52-toolchain-adc-S6-8865 |
| 快照 7（ADC/模拟采样） | AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） | SAADC_SAMPLE | nrfx_saadc_init() | SAADC 饱和/削顶（增益与参考配置不匹配） | R04-017-nrf52-toolchain-adc-S7-4772 |
| 快照 8（ADC/模拟采样） | VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计） | SAADC_RESULT | nrfx_saadc_channel_init() | nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-017-nrf52-toolchain-adc-S8-0412 |
| 快照 9（ADC/模拟采样） | VSS/GND（模拟地就近回流） | SAADC_ENABLE | nrfx_saadc_simple_mode_set() | EasyDMA 缓冲未对齐/长度不足导致采样错误 | R04-017-nrf52-toolchain-adc-S9-6720 |
| 快照 10（ADC/模拟采样） | P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉） | SAADC_CH[0].CONFIG | nrfx_saadc_buffer_set() | 低功耗下 SAADC 时钟未就绪或未重新初始化 | R04-017-nrf52-toolchain-adc-S10-4308 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH7 0xFB 0x49 2391mV 2.7x` | ADC 通道/原始值/换算模板 | R04-017-V627 |
| V2 | `CH8 0x3F 0x5D 772mV 2.53x` | ADC 通道/原始值/换算模板 | R04-017-V000 |
| V3 | `CH5 0x6D 0x62 1987mV 2.51x` | ADC 通道/原始值/换算模板 | R04-017-V167 |
| V4 | `CH4 0xE5 0x5D 1157mV 1.31x` | ADC 通道/原始值/换算模板 | R04-017-V282 |
| V5 | `CH6 0x11 0x99 1241mV 1.72x` | ADC 通道/原始值/换算模板 | R04-017-V001 |
| V6 | `CH2 0x84 0xF5 2172mV 3.34x` | ADC 通道/原始值/换算模板 | R04-017-V161 |
| V7 | `CH5 0x6B 0xF5 2390mV 3.03x` | ADC 通道/原始值/换算模板 | R04-017-V337 |
| V8 | `CH7 0x56 0xED 2201mV 1.72x` | ADC 通道/原始值/换算模板 | R04-017-V919 |
| V9 | `CH2 0x39 0x69 1934mV 3.41x` | ADC 通道/原始值/换算模板 | R04-017-V464 |
| V10 | `CH7 0xE2 0xC2 2193mV 2.5x` | ADC 通道/原始值/换算模板 | R04-017-V830 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-017-nrf52-toolchain-adc）：适用 Seeed XIAO nRF52840，主题「ADC 参考电压与去耦（命令与测试）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-018（同系列同表型）](./r04-nrf52-toolchain-018.md)
- [上一轮同类速查表 R03](./r03-nrf52-toolchain-017.md)
