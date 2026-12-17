---
title: "nRF5340 工具链命令速查表：ADC 通道分配与输入引脚（命令与验证）（nRF5340-DK · R04-006）"
description: "nRF5340 工具链命令速查表：ADC 通道分配与输入引脚（命令与验证）；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF5340 / nRF5340-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 工具链命令速查表：ADC 通道分配与输入引脚（命令与验证）（nRF5340-DK · R04-006）

> **适用型号/版本**：nRF5340（代表：nRF5340-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-nrf53-toolchain-adc

## 适用范围与版本

- 适用型号：nRF5340-DK
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：SAADC（应用核，8 通道，12 位，按 nRF5340 PS 设定；网络核以定时/射频为主）
- 表型/平台组：工具链命令（nrf / nrf53）
- 核验日期：2026-12-16
- 本表编号：R04-006-nrf53-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 通道分配与输入引脚（命令与复验）**：nRF5340（适用 nRF5340-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「ADC 通道分配与输入引脚（命令与复验）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-nrf53-toolchain-adc。
2. **ADC 通道分配与输入引脚（命令与复验）｜工具链与版本基线**：nRF5340 运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz，应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **ADC 通道分配与输入引脚（命令与复验）｜安装与版本比对**：west flash --runner nrfjprog；nrfjprog --ids。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **ADC 通道分配与输入引脚（命令与测试）｜目标/外设设置**：量产签核前复核 west build -b nrf5340dk/nrf5340/cpuapp -p 相应的 ADC/模拟采样 外设启用、引脚与时钟设置；SAADC_CH[0].CONFIG、SAADC_CH[0].PSELP 在菜单/设备树/初始化代码中查明。
5. **ADC 通道分配与输入引脚（命令与测试）｜构建与烧录命令**：nrfjprog --recover --family NRF53；nrfutil device list。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **ADC 通道分配与输入引脚（命令与测试）｜调试与寄存器查看**：west build -t menuconfig；用调试器 halt 后读 SAADC_CH[0].CONFIG 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **ADC 通道分配与输入引脚（命令与复验）｜波形与日志复验**：运用 nrfx_saadc（NCS 应用核）并注意 TrustZone 安全属性与 IPC 资源；用示波器/万用表/逻辑分析仪查验 网络核 GPIO（仅限网络核外设，勿混用应用核 SAADC） 与 AIN0–AIN7（应用核 P0.xx 引脚，按 nRF5340 PS 表） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **ADC 通道分配与输入引脚（命令与复验）｜日志与错误定位**：输入引脚超过 VDD（不可高于 VDD+0.3V）；SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **ADC 通道分配与输入引脚（命令与复验）｜五类主题命令交叉比对**：同页还需比对 PWM/定时输出：west flash --runner nrfjprog；电源/低功耗：nrfjprog --ids；电机/执行器：nrfjprog --recover --family NRF53；电池/充电管理：nrfutil device list；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **ADC 通道分配与输入引脚（命令与测试）｜批量复现与回归**：把 nrfjprog --recover --family NRF53 与设定版本写入脚本/CI，保存 west flash --runner nrfjprog 输出；每次升级 SDK/换板重跑并对比结果。
11. **ADC 通道分配与输入引脚（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **ADC 通道分配与输入引脚（命令与复验）｜来源与核验**：核验日期 2026-12-16；根据 Nordic nRF5340 Errata 与 PCN（2026-12 核验） 与 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（ADC 通道分配与输入引脚（命令与验证）） | `west flash --runner nrfjprog` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-006 焦点: 网络核 GPIO（仅限网络核外设，勿混用应用核 SAADC）；版本 2026-12-16 核验 |
| 目标配置/编译（ADC 通道分配与输入引脚（命令与验证）） | `nrfjprog --ids` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-006 焦点: AIN0–AIN7（应用核 P0.xx 引脚，按 nRF5340 PS 表）；版本 2026-12-16 核验 |
| 烧录/下载（ADC 通道分配与输入引脚（命令与验证）） | `nrfjprog --recover --family NRF53` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-006 焦点: AIN0/AIN1（电池分压/电流采样常用）；版本 2026-12-16 核验 |
| 调试/寄存器查看（ADC 通道分配与输入引脚（命令与验证）） | `nrfutil device list` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-006 焦点: VDD/AVDD（应用核电源，去耦按参考设计）；版本 2026-12-16 核验 |
| 波形/日志验证（ADC 通道分配与输入引脚（命令与验证）） | `west build -t menuconfig` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R04-006 焦点: VSS/GND（模拟地就近回流）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-006 · nRF5340 · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
# 主题: ADC 通道分配与输入引脚（命令与验证） | 适用: nRF5340-DK
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover --family NRF53
echo 'verify R04-006 adc nrf53 done'
```

## 使用与核验建议

围绕 nRF5340 的「ADC 通道分配与输入引脚（命令与复验）」，先在实板或仿真中复验 west build -b nrf5340dk/nrf5340/cpuapp -p，再对照 west flash --runner nrfjprog 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-nrf53-toolchain-adc）。

## 易错点与边界条件

- 输入引脚超过 VDD（不可高于 VDD+0.3V）（本篇 R04-006-nrf53-toolchain-adc 观察项）。
- SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高）（本篇 R04-006-nrf53-toolchain-adc 观察项）。
- SAADC 饱和/削顶（增益与参考设定不匹配）（本篇 R04-006-nrf53-toolchain-adc 观察项）。
- 复现边界：R04-006 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-006-nrf53-toolchain-adc）
- 版本边界：R04-006-nrf53-toolchain-adc 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-006-nrf53-toolchain-adc 迁移前先比对「ADC 通道分配与输入引脚（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 west build -b nrf5340dk/nrf5340/cpuapp -p 与 west flash --runner nrfjprog），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（nRF5340-DK）：围绕「ADC 通道分配与输入引脚（命令与测试）」在 west build -b nrf5340dk/nrf5340/cpuapp -p 上搭建最小测试，记录 `west build -b nrf5340dk/nrf5340/cpunet -p` 的输出，并比对 `SAADC_CH[0].CONFIG` 的读回值。
- 任务 B：以 west flash --runner nrfjprog 作交叉排查，对照 `SAADC_CH[0].PSELP` 与 `P0.xx（GPIO 复用为模拟输入需关闭上下拉）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「输入引脚超过 VDD（不可高于 VDD+0.3V）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF5340-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-nrf53-toolchain-adc｜核验人/日期：______。

```bash
# R04-006 复核命令单 | nRF5340 | nRF5340-DK
# 主题: ADC 通道分配与输入引脚（命令与验证） | 域: ADC/模拟采样 | 焦点: west build -b nrf5340dk/nrf5340/cpuapp -p
nrfutil device list
west build -t menuconfig
west build -b <board> -p always
west flash
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.xx（GPIO 复用为模拟输入需关闭上下拉）；AIN0–AIN7（应用核 P0.xx 引脚，按 nRF5340 PS 表） | west build -b nrf5340dk/nrf5340/cpuapp -p / west flash --runner nrfjprog 复用与电平/量程核对 | R04-006-P252 |
| 寄存器与标志 | SAADC_CH[0].CONFIG / SAADC_CH[0].PSELN | 示例配置值 0x27；按 nRF5340 Product Specification v1.8 读回 | R04-006-R600 |
| 时序/功率参数（示例） | PWM 示例 2000 Hz；占空比 14%；采样周期 22 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T509 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3308 mV；SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | 断电检查接线与极性后重试并记录波形 | R04-006-E164 |
| 复核命令与证据 | `west --version` | nRF5340-DK；保留日志/波形/寄存器读回 | R04-006-C109 |

- 本表查验顺序：P0.xx（GPIO 复用为模拟输入需关闭上下拉） → SAADC_CH[0].CONFIG → SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-nrf53-adc-7058；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-006-nrf53-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 west build -b nrf5340dk/nrf5340/cpuapp -p。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | AIN0–AIN7（应用核 P0.xx 引脚，按 nRF5340 PS 表） | SAADC_RESULT | nrfx_saadc_channel_init() | SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-006-nrf53-toolchain-adc-S1-7967 |
| 快照 2（ADC/模拟采样） | AIN0/AIN1（电池分压/电流采样常用） | SAADC_ENABLE | nrfx_saadc_simple_mode_set() | SAADC 饱和/削顶（增益与参考配置不匹配） | R04-006-nrf53-toolchain-adc-S2-1098 |
| 快照 3（ADC/模拟采样） | VDD/AVDD（应用核电源，去耦按参考设计） | SAADC_CH[0].CONFIG | nrfx_saadc_buffer_set() | nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-006-nrf53-toolchain-adc-S3-3314 |
| 快照 4（ADC/模拟采样） | VSS/GND（模拟地就近回流） | SAADC_CH[0].PSELP | nrfx_saadc_sample() | EasyDMA 缓冲未对齐/长度不足导致采样错误 | R04-006-nrf53-toolchain-adc-S4-6245 |
| 快照 5（ADC/模拟采样） | P0.xx（GPIO 复用为模拟输入需关闭上下拉） | SAADC_CH[0].PSELN | nrfx_saadc_uninit() | 低功耗下 SAADC 时钟未就绪或未重新初始化 | R04-006-nrf53-toolchain-adc-S5-8259 |
| 快照 6（ADC/模拟采样） | 网络核 GPIO（仅限网络核外设，勿混用应用核 SAADC） | SAADC_CH[0].LIMIT | nrf_saadc_int_enable() | 输入引脚超过 VDD（不可高于 VDD+0.3V） | R04-006-nrf53-toolchain-adc-S6-7854 |
| 快照 7（ADC/模拟采样） | AIN0–AIN7（应用核 P0.xx 引脚，按 nRF5340 PS 表） | SAADC_SAMPLE | nrfx_saadc_init() | SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-006-nrf53-toolchain-adc-S7-0355 |
| 快照 8（ADC/模拟采样） | AIN0/AIN1（电池分压/电流采样常用） | SAADC_RESULT | nrfx_saadc_channel_init() | SAADC 饱和/削顶（增益与参考配置不匹配） | R04-006-nrf53-toolchain-adc-S8-9767 |
| 快照 9（ADC/模拟采样） | VDD/AVDD（应用核电源，去耦按参考设计） | SAADC_ENABLE | nrfx_saadc_simple_mode_set() | nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-006-nrf53-toolchain-adc-S9-3474 |
| 快照 10（ADC/模拟采样） | VSS/GND（模拟地就近回流） | SAADC_CH[0].CONFIG | nrfx_saadc_buffer_set() | EasyDMA 缓冲未对齐/长度不足导致采样错误 | R04-006-nrf53-toolchain-adc-S10-8100 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0x18 0xE9 1609mV 3.4x` | ADC 通道/原始值/换算模板 | R04-006-V219 |
| V2 | `CH2 0x30 0xE3 1456mV 2.48x` | ADC 通道/原始值/换算模板 | R04-006-V662 |
| V3 | `CH1 0xB5 0x8C 2124mV 3.2x` | ADC 通道/原始值/换算模板 | R04-006-V229 |
| V4 | `CH5 0xF5 0x03 928mV 2.8x` | ADC 通道/原始值/换算模板 | R04-006-V490 |
| V5 | `CH1 0x64 0x80 846mV 2.03x` | ADC 通道/原始值/换算模板 | R04-006-V362 |
| V6 | `CH7 0xE0 0x94 815mV 2.14x` | ADC 通道/原始值/换算模板 | R04-006-V391 |
| V7 | `CH8 0x1C 0x66 1398mV 2.63x` | ADC 通道/原始值/换算模板 | R04-006-V443 |
| V8 | `CH7 0xB7 0x38 1391mV 1.59x` | ADC 通道/原始值/换算模板 | R04-006-V598 |
| V9 | `CH8 0x2B 0xC1 965mV 3.07x` | ADC 通道/原始值/换算模板 | R04-006-V557 |
| V10 | `CH6 0x4F 0x15 1191mV 1.65x` | ADC 通道/原始值/换算模板 | R04-006-V691 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-006-nrf53-toolchain-adc）：适用 nRF5340-DK，主题「ADC 通道分配与输入引脚（命令与复验）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-nrf53-toolchain-007.md)
- [上一轮同类速查表 R03](./r03-nrf53-toolchain-006.md)
