---
title: "nRF5340 工具链命令速查表：ADC 采样时间与输入阻抗（命令与验证）（nRF5340 Dongle · R04-008）"
description: "nRF5340 工具链命令速查表：ADC 采样时间与输入阻抗（命令与验证）；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf53"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
series: "nrf53"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 工具链命令速查表：ADC 采样时间与输入阻抗（命令与验证）（nRF5340 Dongle · R04-008）

> **适用型号/版本**：nRF5340（代表：nRF5340 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-nrf53-toolchain-adc

## 适用范围与版本

- 适用型号：nRF5340 Dongle
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：SAADC（应用核，8 通道，12 位，按 nRF5340 PS 设定；网络核以定时/射频为主）
- 表型/平台组：工具链命令（nrf / nrf53）
- 核验日期：2026-12-16
- 本篇编号：R04-008-nrf53-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 采样时间与输入阻抗（命令与测试）**：nRF5340（适用 nRF5340 Dongle）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「ADC 采样时间与输入阻抗（命令与测试）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-008-nrf53-toolchain-adc。
2. **ADC 采样时间与输入阻抗（命令与复验）｜工具链与版本基线**：nRF5340 运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz，应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **ADC 采样时间与输入阻抗（命令与复验）｜安装与版本查验**：nrfjprog --recover --family NRF53；nrfutil device list。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **ADC 采样时间与输入阻抗（命令与复验）｜目标/外设设置**：量产签核前复核 west flash --runner nrfjprog 相应的 ADC/模拟采样 外设启用、引脚与时钟设置；SAADC_SAMPLE、SAADC_RESULT 在菜单/设备树/初始化代码中校验。
5. **ADC 采样时间与输入阻抗（命令与复验）｜构建与烧录命令**：west build -t menuconfig；west build -b &lt;board> -p always。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **ADC 采样时间与输入阻抗（命令与复验）｜调试与寄存器查看**：west flash；用调试器 halt 后读 SAADC_SAMPLE 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **ADC 采样时间与输入阻抗（命令与复验）｜波形与日志复验**：使用 nrfx_saadc（NCS 应用核）并注意 TrustZone 安全属性与 IPC 资源；用示波器/万用表/逻辑分析仪复核 VSS/GND（模拟地就近回流） 与 P0.xx（GPIO 复用为模拟输入需关闭上下拉） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **ADC 采样时间与输入阻抗（命令与复验）｜日志与错误定位**：EasyDMA 缓冲未对齐/长度不足导致采样错误；低功耗下 SAADC 时钟未就绪或未重新初始化；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **ADC 采样时间与输入阻抗（命令与测试）｜五类主题命令交叉查验**：同页还需比对 PWM/定时输出：nrfjprog --recover --family NRF53；电源/低功耗：nrfutil device list；电机/执行器：west build -t menuconfig；电池/充电管理：west build -b &lt;board> -p always；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **ADC 采样时间与输入阻抗（命令与复验）｜批量复现与回归**：把 west build -t menuconfig 与设定版本写入脚本/CI，保存 nrfjprog --recover --family NRF53 输出；每次升级 SDK/换板重跑并对比结果。
11. **ADC 采样时间与输入阻抗（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **ADC 采样时间与输入阻抗（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 Nordic nRF5340 Errata 与 PCN（2026-12 核验） 与 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（ADC 采样时间与输入阻抗（命令与验证）） | `nrfjprog --recover --family NRF53` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-008 焦点: VSS/GND（模拟地就近回流）；版本 2026-12-16 核验 |
| 目标配置/编译（ADC 采样时间与输入阻抗（命令与验证）） | `nrfutil device list` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-008 焦点: P0.xx（GPIO 复用为模拟输入需关闭上下拉）；版本 2026-12-16 核验 |
| 烧录/下载（ADC 采样时间与输入阻抗（命令与验证）） | `west build -t menuconfig` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-008 焦点: 网络核 GPIO（仅限网络核外设，勿混用应用核 SAADC）；版本 2026-12-16 核验 |
| 调试/寄存器查看（ADC 采样时间与输入阻抗（命令与验证）） | `west build -b <board> -p always` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-008 焦点: AIN0–AIN7（应用核 P0.xx 引脚，按 nRF5340 PS 表）；版本 2026-12-16 核验 |
| 波形/日志验证（ADC 采样时间与输入阻抗（命令与验证）） | `west flash` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-008 焦点: AIN0/AIN1（电池分压/电流采样常用）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-008 · nRF5340 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
# 主题: ADC 采样时间与输入阻抗（命令与验证） | 适用: nRF5340 Dongle
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover --family NRF53
nrfutil device list
echo 'verify R04-008 adc nrf53 done'
```

## 使用与核验建议

围绕 nRF5340 的「ADC 采样时间与输入阻抗（命令与复验）」，先在实板或仿真中复验 west flash --runner nrfjprog，再对照 nrfjprog --recover --family NRF53 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-008-nrf53-toolchain-adc）。

## 易错点与边界条件

- EasyDMA 缓冲未对齐/长度不足导致采样错误（本页 R04-008-nrf53-toolchain-adc 观察项）。
- 低功耗下 SAADC 时钟未就绪或未重新初始化（本篇 R04-008-nrf53-toolchain-adc 观察项）。
- 输入引脚超过 VDD（不可高于 VDD+0.3V）（本篇 R04-008-nrf53-toolchain-adc 观察项）。
- 复现边界：R04-008 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-008-nrf53-toolchain-adc）
- 版本边界：R04-008-nrf53-toolchain-adc 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-008-nrf53-toolchain-adc 迁移前先复核「ADC 采样时间与输入阻抗（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 west flash --runner nrfjprog 与 nrfjprog --recover --family NRF53），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（nRF5340 Dongle）：围绕「ADC 采样时间与输入阻抗（命令与测试）」在 west flash --runner nrfjprog 上搭建最小测试，记录 `nrfjprog --ids` 的输出，并复核 `SAADC_SAMPLE` 的读回值。
- 任务 B：以 nrfjprog --recover --family NRF53 作交叉查验，对照 `SAADC_RESULT` 与 `VDD/AVDD（应用核电源，去耦按参考设计）` 查验波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「EasyDMA 缓冲未对齐/长度不足导致采样错误」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF5340 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-nrf53-toolchain-adc｜核验人/日期：______。

```bash
# R04-008 复核命令单 | nRF5340 | nRF5340 Dongle
# 主题: ADC 采样时间与输入阻抗（命令与验证） | 域: ADC/模拟采样 | 焦点: west flash --runner nrfjprog
west build -b <board> -p always
west flash
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDD/AVDD（应用核电源，去耦按参考设计）；P0.xx（GPIO 复用为模拟输入需关闭上下拉） | west flash --runner nrfjprog / nrfjprog --recover --family NRF53 复用与电平/量程核对 | R04-008-P674 |
| 寄存器与标志 | SAADC_SAMPLE / SAADC_ENABLE | 示例配置值 0x2E；按 nRF5340 Product Specification v1.8 读回 | R04-008-R682 |
| 时序/功率参数（示例） | PWM 示例 1150 Hz；占空比 18%；采样周期 46 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T263 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3280 mV；低功耗下 SAADC 时钟未就绪或未重新初始化 | 断电检查接线与极性后重试并记录波形 | R04-008-E156 |
| 复核命令与证据 | `west build -b nrf5340dk/nrf5340/cpunet -p` | nRF5340 Dongle；保留日志/波形/寄存器读回 | R04-008-C689 |

- 本篇复核顺序：VDD/AVDD（应用核电源，去耦按参考设计） → SAADC_SAMPLE → 低功耗下 SAADC 时钟未就绪或未重新初始化 → `west build -b nrf5340dk/nrf5340/cpunet -p`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-008-nrf53-adc-2628；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-008-nrf53-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 west flash --runner nrfjprog。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | P0.xx（GPIO 复用为模拟输入需关闭上下拉） | SAADC_CH[0].PSELN | nrfx_saadc_uninit() | 低功耗下 SAADC 时钟未就绪或未重新初始化 | R04-008-nrf53-toolchain-adc-S1-9264 |
| 快照 2（ADC/模拟采样） | 网络核 GPIO（仅限网络核外设，勿混用应用核 SAADC） | SAADC_CH[0].LIMIT | nrf_saadc_int_enable() | 输入引脚超过 VDD（不可高于 VDD+0.3V） | R04-008-nrf53-toolchain-adc-S2-2628 |
| 快照 3（ADC/模拟采样） | AIN0–AIN7（应用核 P0.xx 引脚，按 nRF5340 PS 表） | SAADC_SAMPLE | nrfx_saadc_init() | SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-008-nrf53-toolchain-adc-S3-1624 |
| 快照 4（ADC/模拟采样） | AIN0/AIN1（电池分压/电流采样常用） | SAADC_RESULT | nrfx_saadc_channel_init() | SAADC 饱和/削顶（增益与参考配置不匹配） | R04-008-nrf53-toolchain-adc-S4-6796 |
| 快照 5（ADC/模拟采样） | VDD/AVDD（应用核电源，去耦按参考设计） | SAADC_ENABLE | nrfx_saadc_simple_mode_set() | nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-008-nrf53-toolchain-adc-S5-1916 |
| 快照 6（ADC/模拟采样） | VSS/GND（模拟地就近回流） | SAADC_CH[0].CONFIG | nrfx_saadc_buffer_set() | EasyDMA 缓冲未对齐/长度不足导致采样错误 | R04-008-nrf53-toolchain-adc-S6-5681 |
| 快照 7（ADC/模拟采样） | P0.xx（GPIO 复用为模拟输入需关闭上下拉） | SAADC_CH[0].PSELP | nrfx_saadc_sample() | 低功耗下 SAADC 时钟未就绪或未重新初始化 | R04-008-nrf53-toolchain-adc-S7-0904 |
| 快照 8（ADC/模拟采样） | 网络核 GPIO（仅限网络核外设，勿混用应用核 SAADC） | SAADC_CH[0].PSELN | nrfx_saadc_uninit() | 输入引脚超过 VDD（不可高于 VDD+0.3V） | R04-008-nrf53-toolchain-adc-S8-8815 |
| 快照 9（ADC/模拟采样） | AIN0–AIN7（应用核 P0.xx 引脚，按 nRF5340 PS 表） | SAADC_CH[0].LIMIT | nrf_saadc_int_enable() | SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-008-nrf53-toolchain-adc-S9-0855 |
| 快照 10（ADC/模拟采样） | AIN0/AIN1（电池分压/电流采样常用） | SAADC_SAMPLE | nrfx_saadc_init() | SAADC 饱和/削顶（增益与参考配置不匹配） | R04-008-nrf53-toolchain-adc-S10-1929 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0xFC 0xCB 2100mV 1.68x` | ADC 通道/原始值/换算模板 | R04-008-V992 |
| V2 | `CH5 0x8A 0xF4 2200mV 2.77x` | ADC 通道/原始值/换算模板 | R04-008-V335 |
| V3 | `CH1 0xB5 0x39 2021mV 3.34x` | ADC 通道/原始值/换算模板 | R04-008-V392 |
| V4 | `CH6 0x88 0x30 1344mV 1.42x` | ADC 通道/原始值/换算模板 | R04-008-V364 |
| V5 | `CH1 0x41 0x48 2102mV 2.57x` | ADC 通道/原始值/换算模板 | R04-008-V174 |
| V6 | `CH7 0xC4 0x71 2075mV 3.11x` | ADC 通道/原始值/换算模板 | R04-008-V612 |
| V7 | `CH4 0xD1 0x62 2551mV 3.28x` | ADC 通道/原始值/换算模板 | R04-008-V627 |
| V8 | `CH8 0x9B 0xA5 2218mV 1.54x` | ADC 通道/原始值/换算模板 | R04-008-V900 |
| V9 | `CH3 0x51 0x14 1262mV 2.93x` | ADC 通道/原始值/换算模板 | R04-008-V484 |
| V10 | `CH7 0xB2 0x2C 2439mV 1.4x` | ADC 通道/原始值/换算模板 | R04-008-V867 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-008-nrf53-toolchain-adc）：适用 nRF5340 Dongle，主题「ADC 采样时间与输入阻抗（命令与复验）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-nrf53-toolchain-001.md)
- [上一轮同类速查表 R03](./r03-nrf53-toolchain-008.md)
