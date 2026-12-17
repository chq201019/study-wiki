---
title: "nRF52 工具链命令速查表：ADC 采样时间与输入阻抗（命令与验证）（Adafruit Feather nRF52840 · R04-018）"
description: "nRF52 工具链命令速查表：ADC 采样时间与输入阻抗（命令与验证）；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 / Adafruit Feather nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 工具链命令速查表：ADC 采样时间与输入阻抗（命令与验证）（Adafruit Feather nRF52840 · R04-018）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-018 ｜ **本页**：R04-018-nrf52-toolchain-adc

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）
- 表型/平台组：工具链命令（nrf / nrf52）
- 核验日期：2026-12-16
- 本篇编号：R04-018-nrf52-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 采样时间与输入阻抗（命令与复验）**：nRF52（适用 Adafruit Feather nRF52840）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「ADC 采样时间与输入阻抗（命令与复验）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-018-nrf52-toolchain-adc。
2. **ADC 采样时间与输入阻抗（命令与复验）｜工具链与版本基线**：nRF52 运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz），nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **ADC 采样时间与输入阻抗（命令与测试）｜安装与版本排查**：west build -b &lt;board> -p always；west flash。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **ADC 采样时间与输入阻抗（命令与复验）｜目标/外设设置**：先查验 nrfutil device list 相应的 ADC/模拟采样 外设启用、引脚与时钟设置；SAADC_CH[0].PSELN、SAADC_CH[0].LIMIT 在菜单/设备树/初始化代码中校验。
5. **ADC 采样时间与输入阻抗（命令与复验）｜构建与烧录命令**：west --version；west build -b nrf52840dk/nrf52840 -p。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **ADC 采样时间与输入阻抗（命令与复验）｜调试与寄存器查看**：west flash --runner nrfjprog；用调试器 halt 后读 SAADC_CH[0].PSELN 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **ADC 采样时间与输入阻抗（命令与复验）｜波形与日志复验**：nRF52 的 SAADC 为 12 位（可配 8/10/12 位），8 个通道可单端/差分，参考可选内部 0.6V、VDD 分频或外部；用示波器/万用表/逻辑分析仪查验 VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计） 与 VSS/GND（模拟地就近回流） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **ADC 采样时间与输入阻抗（命令与复验）｜日志与错误定位**：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突）；EasyDMA 缓冲未对齐/长度不足导致采样错误；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **ADC 采样时间与输入阻抗（命令与复验）｜五类主题命令交叉排查**：同页还需复核 PWM/定时输出：west build -b &lt;board> -p always；电源/低功耗：west flash；电机/执行器：west --version；电池/充电管理：west build -b nrf52840dk/nrf52840 -p；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **ADC 采样时间与输入阻抗（命令与测试）｜批量复现与回归**：把 west --version 与设置版本写入脚本/CI，保存 west build -b &lt;board> -p always 输出；每次升级 SDK/换板重跑并对比结果。
11. **ADC 采样时间与输入阻抗（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **ADC 采样时间与输入阻抗（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（ADC 采样时间与输入阻抗（命令与验证）） | `west build -b <board> -p always` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-018 焦点: VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计）；版本 2026-12-16 核验 |
| 目标配置/编译（ADC 采样时间与输入阻抗（命令与验证）） | `west flash` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-018 焦点: VSS/GND（模拟地就近回流）；版本 2026-12-16 核验 |
| 烧录/下载（ADC 采样时间与输入阻抗（命令与验证）） | `west --version` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-018 焦点: P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉）；版本 2026-12-16 核验 |
| 调试/寄存器查看（ADC 采样时间与输入阻抗（命令与验证）） | `west build -b nrf52840dk/nrf52840 -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-018 焦点: NFC 引脚（P0.09/P0.10，NFC 与 GPIO 复用，慎用）；版本 2026-12-16 核验 |
| 波形/日志验证（ADC 采样时间与输入阻抗（命令与验证）） | `west flash --runner nrfjprog` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-018 焦点: AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-018 · nRF52 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
# 主题: ADC 采样时间与输入阻抗（命令与验证） | 适用: Adafruit Feather nRF52840
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
echo 'verify R04-018 adc nrf52 done'
```

## 使用与核验建议

本页面向 nRF52（Adafruit Feather nRF52840）的「ADC 采样时间与输入阻抗（命令与测试）」场景，先锁定焦点资源 nrfutil device list 与 west build -b &lt;board> -p always，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-018 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-018-nrf52-toolchain-adc）。

## 易错点与边界条件

- nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突）（本页 R04-018-nrf52-toolchain-adc 观察项）。
- EasyDMA 缓冲未对齐/长度不足导致采样错误（本篇 R04-018-nrf52-toolchain-adc 观察项）。
- 低功耗下 SAADC 时钟未就绪或未重新初始化（本篇 R04-018-nrf52-toolchain-adc 观察项）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 采样时间与输入阻抗（命令与测试）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-018-nrf52-toolchain-adc）
- 版本边界：R04-018-nrf52-toolchain-adc 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-018-nrf52-toolchain-adc 迁移前先比对「ADC 采样时间与输入阻抗（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 nrfutil device list 与 west build -b &lt;board> -p always），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-018）

- 任务 A（Adafruit Feather nRF52840）：围绕「ADC 采样时间与输入阻抗（命令与测试）」在 nrfutil device list 上搭建最小测试，记录 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 的输出，并复核 `SAADC_CH[0].PSELN` 的读回值。
- 任务 B：以 west build -b &lt;board> -p always 作交叉排查，对照 `SAADC_CH[0].LIMIT` 与 `AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压）` 排查波形、电平与状态标志，记录 R04-018 实测数据。
- 任务 C：构造「nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突）」边界场景，按本页定位步骤排查并用 `west flash` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-018｜本篇 R04-018-nrf52-toolchain-adc｜核验人/日期：______。

```bash
# R04-018 复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: ADC 采样时间与输入阻抗（命令与验证） | 域: ADC/模拟采样 | 焦点: nrfutil device list
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
echo 'verify R04-018 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压）；VSS/GND（模拟地就近回流） | nrfutil device list / west build -b &lt;board> -p always 复用与电平/量程核对 | R04-018-P569 |
| 寄存器与标志 | SAADC_CH[0].PSELN / SAADC_SAMPLE | 示例配置值 0x6B；按 nRF52840 Product Specification v1.11 读回 | R04-018-R160 |
| 时序/功率参数（示例） | PWM 示例 1050 Hz；占空比 51%；采样周期 30 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-018-T624 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3022 mV；EasyDMA 缓冲未对齐/长度不足导致采样错误 | 断电检查接线与极性后重试并记录波形 | R04-018-E702 |
| 复核命令与证据 | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | Adafruit Feather nRF52840；保留日志/波形/寄存器读回 | R04-018-C067 |

- 本表复核顺序：AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） → SAADC_CH[0].PSELN → EasyDMA 缓冲未对齐/长度不足导致采样错误 → `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-018-nrf52-adc-4178；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-018-nrf52-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 nrfutil device list。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | VSS/GND（模拟地就近回流） | SAADC_CH[0].CONFIG | nrfx_saadc_buffer_set() | EasyDMA 缓冲未对齐/长度不足导致采样错误 | R04-018-nrf52-toolchain-adc-S1-6967 |
| 快照 2（ADC/模拟采样） | P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉） | SAADC_CH[0].PSELP | nrfx_saadc_sample() | 低功耗下 SAADC 时钟未就绪或未重新初始化 | R04-018-nrf52-toolchain-adc-S2-5994 |
| 快照 3（ADC/模拟采样） | NFC 引脚（P0.09/P0.10，NFC 与 GPIO 复用，慎用） | SAADC_CH[0].PSELN | nrfx_saadc_uninit() | 输入引脚超过 VDD（不可高于 VDD+0.3V） | R04-018-nrf52-toolchain-adc-S3-0972 |
| 快照 4（ADC/模拟采样） | AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） | SAADC_CH[0].LIMIT | nrf_saadc_int_enable() | SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-018-nrf52-toolchain-adc-S4-6532 |
| 快照 5（ADC/模拟采样） | AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） | SAADC_SAMPLE | nrfx_saadc_init() | SAADC 饱和/削顶（增益与参考配置不匹配） | R04-018-nrf52-toolchain-adc-S5-2641 |
| 快照 6（ADC/模拟采样） | VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计） | SAADC_RESULT | nrfx_saadc_channel_init() | nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-018-nrf52-toolchain-adc-S6-9106 |
| 快照 7（ADC/模拟采样） | VSS/GND（模拟地就近回流） | SAADC_ENABLE | nrfx_saadc_simple_mode_set() | EasyDMA 缓冲未对齐/长度不足导致采样错误 | R04-018-nrf52-toolchain-adc-S7-6338 |
| 快照 8（ADC/模拟采样） | P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉） | SAADC_CH[0].CONFIG | nrfx_saadc_buffer_set() | 低功耗下 SAADC 时钟未就绪或未重新初始化 | R04-018-nrf52-toolchain-adc-S8-8103 |
| 快照 9（ADC/模拟采样） | NFC 引脚（P0.09/P0.10，NFC 与 GPIO 复用，慎用） | SAADC_CH[0].PSELP | nrfx_saadc_sample() | 输入引脚超过 VDD（不可高于 VDD+0.3V） | R04-018-nrf52-toolchain-adc-S9-2724 |
| 快照 10（ADC/模拟采样） | AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） | SAADC_CH[0].PSELN | nrfx_saadc_uninit() | SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-018-nrf52-toolchain-adc-S10-7388 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH2 0x92 0xCD 2255mV 1.98x` | ADC 通道/原始值/换算模板 | R04-018-V908 |
| V2 | `CH8 0xBF 0x91 2364mV 2.33x` | ADC 通道/原始值/换算模板 | R04-018-V518 |
| V3 | `CH5 0xA2 0xBA 1139mV 2.31x` | ADC 通道/原始值/换算模板 | R04-018-V118 |
| V4 | `CH4 0x58 0xEC 2465mV 1.37x` | ADC 通道/原始值/换算模板 | R04-018-V101 |
| V5 | `CH2 0x2D 0x87 1091mV 1.59x` | ADC 通道/原始值/换算模板 | R04-018-V626 |
| V6 | `CH4 0xDE 0x5E 1909mV 3.28x` | ADC 通道/原始值/换算模板 | R04-018-V229 |
| V7 | `CH6 0x52 0xCC 1480mV 2.23x` | ADC 通道/原始值/换算模板 | R04-018-V198 |
| V8 | `CH1 0xED 0x42 2211mV 1.6x` | ADC 通道/原始值/换算模板 | R04-018-V444 |
| V9 | `CH4 0x64 0x65 1598mV 2.29x` | ADC 通道/原始值/换算模板 | R04-018-V486 |
| V10 | `CH7 0x3F 0x24 2253mV 3.04x` | ADC 通道/原始值/换算模板 | R04-018-V819 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-018-nrf52-toolchain-adc）：适用 Adafruit Feather nRF52840，主题「ADC 采样时间与输入阻抗（命令与测试）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-019（同系列同表型）](./r04-nrf52-toolchain-019.md)
- [上一轮同类速查表 R03](./r03-nrf52-toolchain-018.md)
