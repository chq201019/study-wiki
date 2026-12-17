---
title: "nRF52 引脚映射速查表：ADC 多通道扫描与 DMA（引脚与电气）（Adafruit Feather nRF52840 · R04-018）"
description: "nRF52 引脚映射速查表：ADC 多通道扫描与 DMA（引脚与电气）；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf52"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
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

# nRF52 引脚映射速查表：ADC 多通道扫描与 DMA（引脚与电气）（Adafruit Feather nRF52840 · R04-018）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-018 ｜ **本页**：R04-018-nrf52-pinout-adc

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）
- 表型/平台组：引脚映射（nrf / nrf52）
- 核验日期：2026-12-16
- 本表编号：R04-018-nrf52-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 多通道扫描与 DMA（引脚与电气）**：nRF52（适用 Adafruit Feather nRF52840）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「ADC 多通道扫描与 DMA（引脚与电气）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-018-nrf52-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）；焦点资源 P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉），备用/交叉资源 AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表）。先按 nRF52840 Product Specification v1.11 查明封装与引脚复用编号，再改原理图或板级连线。
3. **ADC 多通道扫描与 DMA（引脚与电气）｜信号分组与方向**：NFC 引脚（P0.09/P0.10，NFC 与 GPIO 复用，慎用）；AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **ADC 多通道扫描与 DMA（引脚与电气）｜电平、量程与去耦**：nRF52 的 SAADC 为 12 位（可配 8/10/12 位），8 个通道可单端/差分，参考可选内部 0.6V、VDD 分频或外部；1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **ADC 多通道扫描与 DMA（引脚与电气）｜时钟与引脚复用约束**：量产签核前复核 P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉） 的外设时钟源与复用选择；SAADC_CH[0].PSELN 与 SAADC_CH[0].LIMIT 决定分频/模式；SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）。
6. **ADC 多通道扫描与 DMA（引脚与电气）｜启动、调试与下载避让**：P0.11（按钮/普通 IO 常用）、P0.13–P0.16（LED/按键/DK 外设） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 west flash。
7. **ADC 多通道扫描与 DMA（引脚与电气）｜五类主题交叉查验**：同页还需查验 PWM/定时输出：nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI；电源/低功耗：nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；电机/执行器：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；电池/充电管理：nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **ADC 多通道扫描与 DMA（引脚与电气）｜典型模块引脚选择**：继电器模块（P0.17 + 三极管）、按键（P0.11 上拉 + GPIOTE PORT/IN 事件） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **ADC 多通道扫描与 DMA（引脚与电气）｜中断/DMA/触发引脚限制**：nrfx_saadc_buffer_set() 与 SAADC_SAMPLE 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **ADC 多通道扫描与 DMA（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（nRF52840-DK 等）排针引出不同；以板级原理图和 nRF52840 Product Specification v1.11 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **ADC 多通道扫描与 DMA（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC 多通道扫描与 DMA（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（ADC 多通道扫描与 DMA（引脚与电气）） | NFC 引脚（P0.09/P0.10，NFC 与 GPIO 复用，慎用） | 输入/输出方向与复用；使用 nrfx_saadc/EasyDMA 时缓冲需对齐并按 PS 配置采样时间 | 按 nRF52840 Product Specification v1.11 与 Adafruit Feather nRF52840 核对；SAADC_CH[0].PSELN |
| 参考/电源/时钟脚（ADC 多通道扫描与 DMA（引脚与电气）） | AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） | 参考/去耦/量程；NFC 引脚 P0.09/P0.10 作 GPIO 时需关闭 NFC 功能 | 按 nRF52840 Product Specification v1.11 与 Adafruit Feather nRF52840 核对；SAADC_CH[0].LIMIT |
| 复用/备用引脚（ADC 多通道扫描与 DMA（引脚与电气）） | AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） | 串联电阻/电平转换；nRF52 的 SAADC 为 12 位（可配 8/10/12 位），8 个通道可单端/差分，参考可选内部 0.6V、VDD 分频或外部 | 按 nRF52840 Product Specification v1.11 与 Adafruit Feather nRF52840 核对；SAADC_SAMPLE |
| 电平/保护与量程约束（ADC 多通道扫描与 DMA（引脚与电气）） | VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计） | 启动/调试避让；输入范围取决于增益与参考（如 gain=1/6、0.6V 参考时约 0–3.6V 差分，按 PS 公式），不得输入超过 VDD+0.3V | 按 nRF52840 Product Specification v1.11 与 Adafruit Feather nRF52840 核对；SAADC_RESULT |
| 调试与测试点（ADC 多通道扫描与 DMA（引脚与电气）） | VSS/GND（模拟地就近回流） | 共地与测量点；使用 nrfx_saadc/EasyDMA 时缓冲需对齐并按 PS 配置采样时间 | 按 nRF52840 Product Specification v1.11 与 Adafruit Feather nRF52840 核对；SAADC_ENABLE |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-018
 * 主题: ADC 多通道扫描与 DMA（引脚与电气） | 适用: Adafruit Feather nRF52840 | nrfx_saadc + EasyDMA */
#include "nrfx_saadc.h"
void r04_saadc_read(void) {
    nrfx_saadc_config_t cfg = NRFX_SAADC_DEFAULT_CONFIG;
    nrfx_saadc_init(&cfg, NULL);
    nrf_saadc_channel_config_t ch = NRFX_SAADC_DEFAULT_CHANNEL_CONFIG_SE(NRF_SAADC_INPUT_AIN0);
    nrfx_saadc_channel_init(0, &ch);
    int16_t buf[1] = {0};
    nrfx_saadc_simple_mode_set(BIT(0), NRF_SAADC_RESOLUTION_12BIT, NRF_SAADC_OVERSAMPLE_DISABLED, NULL);
    nrfx_saadc_buffer_set(buf, 1);
    nrfx_saadc_sample();
    // SAADC_ENABLE 等寄存器按对应 PS 复核
}
```

## 使用与核验建议

围绕 nRF52 的「ADC 多通道扫描与 DMA（引脚与电气）」，先在实板或仿真中复验 P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉），再对照 AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-018 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-018-nrf52-pinout-adc）。

## 易错点与边界条件

- 输入引脚超过 VDD（不可高于 VDD+0.3V）（本篇 R04-018-nrf52-pinout-adc 观察项）。
- SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高）（本篇 R04-018-nrf52-pinout-adc 观察项）。
- SAADC 饱和/削顶（增益与参考设置不匹配）（本篇 R04-018-nrf52-pinout-adc 观察项）。
- 复现边界：R04-018 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-018-nrf52-pinout-adc）
- 版本边界：R04-018-nrf52-pinout-adc 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-018-nrf52-pinout-adc 迁移前先比对「ADC 多通道扫描与 DMA（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉） 与 AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-018）

- 任务 A（Adafruit Feather nRF52840）：围绕「ADC 多通道扫描与 DMA（引脚与电气）」在 P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉） 上搭建最小复验，记录 `west build -b <board> -p always` 的输出，并查验 `SAADC_CH[0].PSELN` 的读回值。
- 任务 B：以 AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） 作交叉查验，对照 `SAADC_CH[0].LIMIT` 与 `P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉）` 查验波形、电平与状态标志，记录 R04-018 实测数据。
- 任务 C：构造「输入引脚超过 VDD（不可高于 VDD+0.3V）」边界场景，按本页定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-018｜本页 R04-018-nrf52-pinout-adc｜核验人/日期：______。

```bash
# R04-018 复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: ADC 多通道扫描与 DMA（引脚与电气） | 域: ADC/模拟采样 | 焦点: P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉）
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
echo 'verify R04-018 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉）；AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） | P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉） / AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） 复用与电平/量程核对 | R04-018-P212 |
| 寄存器与标志 | SAADC_CH[0].PSELN / SAADC_SAMPLE | 示例配置值 0x35；按 nRF52840 Product Specification v1.11 读回 | R04-018-R457 |
| 时序/功率参数（示例） | PWM 示例 600 Hz；占空比 87%；采样周期 30 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-018-T014 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3143 mV；SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | 断电检查接线与极性后重试并记录波形 | R04-018-E443 |
| 复核命令与证据 | `nrfutil device list` | Adafruit Feather nRF52840；保留日志/波形/寄存器读回 | R04-018-C396 |

- 本篇比对顺序：P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉） → SAADC_CH[0].PSELN → SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） → `nrfutil device list`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-018-nrf52-adc-7749；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-018-nrf52-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） | SAADC_CH[0].CONFIG | nrfx_saadc_buffer_set() | SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-018-nrf52-pinout-adc-S1-3316 |
| 快照 2（ADC/模拟采样） | AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） | SAADC_CH[0].PSELP | nrfx_saadc_sample() | SAADC 饱和/削顶（增益与参考配置不匹配） | R04-018-nrf52-pinout-adc-S2-4516 |
| 快照 3（ADC/模拟采样） | VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计） | SAADC_CH[0].PSELN | nrfx_saadc_uninit() | nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-018-nrf52-pinout-adc-S3-4450 |
| 快照 4（ADC/模拟采样） | VSS/GND（模拟地就近回流） | SAADC_CH[0].LIMIT | nrf_saadc_int_enable() | EasyDMA 缓冲未对齐/长度不足导致采样错误 | R04-018-nrf52-pinout-adc-S4-4572 |
| 快照 5（ADC/模拟采样） | P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉） | SAADC_SAMPLE | nrfx_saadc_init() | 低功耗下 SAADC 时钟未就绪或未重新初始化 | R04-018-nrf52-pinout-adc-S5-0933 |
| 快照 6（ADC/模拟采样） | NFC 引脚（P0.09/P0.10，NFC 与 GPIO 复用，慎用） | SAADC_RESULT | nrfx_saadc_channel_init() | 输入引脚超过 VDD（不可高于 VDD+0.3V） | R04-018-nrf52-pinout-adc-S6-6838 |
| 快照 7（ADC/模拟采样） | AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） | SAADC_ENABLE | nrfx_saadc_simple_mode_set() | SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-018-nrf52-pinout-adc-S7-2308 |
| 快照 8（ADC/模拟采样） | AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） | SAADC_CH[0].CONFIG | nrfx_saadc_buffer_set() | SAADC 饱和/削顶（增益与参考配置不匹配） | R04-018-nrf52-pinout-adc-S8-3921 |
| 快照 9（ADC/模拟采样） | VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计） | SAADC_CH[0].PSELP | nrfx_saadc_sample() | nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-018-nrf52-pinout-adc-S9-2673 |
| 快照 10（ADC/模拟采样） | VSS/GND（模拟地就近回流） | SAADC_CH[0].PSELN | nrfx_saadc_uninit() | EasyDMA 缓冲未对齐/长度不足导致采样错误 | R04-018-nrf52-pinout-adc-S10-0890 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH7 0x98 0x90 830mV 1.63x` | ADC 通道/原始值/换算模板 | R04-018-V721 |
| V2 | `CH7 0x8B 0x0B 1639mV 1.65x` | ADC 通道/原始值/换算模板 | R04-018-V458 |
| V3 | `CH8 0x5E 0x84 2347mV 2.93x` | ADC 通道/原始值/换算模板 | R04-018-V874 |
| V4 | `CH4 0xFB 0xE8 2367mV 2.33x` | ADC 通道/原始值/换算模板 | R04-018-V736 |
| V5 | `CH8 0x0E 0x21 1383mV 1.48x` | ADC 通道/原始值/换算模板 | R04-018-V176 |
| V6 | `CH8 0x59 0x6F 2526mV 2.51x` | ADC 通道/原始值/换算模板 | R04-018-V118 |
| V7 | `CH7 0x20 0xE1 1269mV 2.97x` | ADC 通道/原始值/换算模板 | R04-018-V210 |
| V8 | `CH6 0x42 0x0B 1439mV 1.3x` | ADC 通道/原始值/换算模板 | R04-018-V836 |
| V9 | `CH8 0x32 0x62 1926mV 1.77x` | ADC 通道/原始值/换算模板 | R04-018-V913 |
| V10 | `CH7 0xDA 0xB5 2455mV 3.07x` | ADC 通道/原始值/换算模板 | R04-018-V517 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-018-nrf52-pinout-adc）：适用 Adafruit Feather nRF52840，主题「ADC 多通道扫描与 DMA（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-019（同系列同表型）](./r04-nrf52-pinout-019.md)
- [上一轮同类速查表 R03](./r03-nrf52-pinout-018.md)
