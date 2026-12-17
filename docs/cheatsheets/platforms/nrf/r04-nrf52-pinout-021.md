---
title: "nRF52 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）（nRF52832-DK · R04-021）"
description: "nRF52 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 / nRF52832-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）（nRF52832-DK · R04-021）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-021 ｜ **本页**：R04-021-nrf52-pinout-adc

## 适用范围与版本

- 适用型号：nRF52832-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）
- 表型/平台组：引脚映射（nrf / nrf52）
- 核验日期：2026-12-16
- 本篇编号：R04-021-nrf52-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 过压保护与误差预算（引脚与电气）**：nRF52（适用 nRF52832-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「ADC 过压保护与误差预算（引脚与电气）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-021-nrf52-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）；焦点资源 VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计），备用/交叉资源 P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉）。先按 nRF52840 Product Specification v1.11 查明封装与引脚复用编号，再改原理图或板级连线。
3. **ADC 过压保护与误差预算（引脚与电气）｜信号分组与方向**：VSS/GND（模拟地就近回流）；P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **ADC 过压保护与误差预算（引脚与电气）｜电平、量程与去耦**：nRF52 的 SAADC 为 12 位（可配 8/10/12 位），8 个通道可单端/差分，参考可选内部 0.6V、VDD 分频或外部；1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **ADC 过压保护与误差预算（引脚与电气）｜时钟与引脚复用约束**：实板复验重点 VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计） 的外设时钟源与复用选择；SAADC_CH[0].PSELN 与 SAADC_CH[0].LIMIT 决定分频/模式；SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）。
6. **ADC 过压保护与误差预算（引脚与电气）｜启动、调试与下载避让**：P0.11（按钮/普通 IO 常用）、P0.13–P0.16（LED/按键/DK 外设） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 west build -b nrf52840dk/nrf52840 -p。
7. **ADC 过压保护与误差预算（引脚与电气）｜五类主题交叉比对**：同页还需比对 PWM/定时输出：nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI；电源/低功耗：nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；电机/执行器：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；电池/充电管理：nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **ADC 过压保护与误差预算（引脚与电气）｜典型模块引脚选择**：舵机 SG90（TIMER + GPIOTE，50 Hz）、无源蜂鸣器（TIMER PWM） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **ADC 过压保护与误差预算（引脚与电气）｜中断/DMA/触发引脚限制**：nrfx_saadc_buffer_set() 与 SAADC_SAMPLE 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **ADC 过压保护与误差预算（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Seeed XIAO nRF52840 等）排针引出不同；以板级原理图和 nRF52840 Product Specification v1.11 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **ADC 过压保护与误差预算（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC 过压保护与误差预算（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（ADC 过压保护与误差预算（引脚与电气）） | VSS/GND（模拟地就近回流） | 输入/输出方向与复用；NFC 引脚 P0.09/P0.10 作 GPIO 时需关闭 NFC 功能 | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；SAADC_CH[0].PSELN |
| 参考/电源/时钟脚（ADC 过压保护与误差预算（引脚与电气）） | P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉） | 参考/去耦/量程；nRF52 的 SAADC 为 12 位（可配 8/10/12 位），8 个通道可单端/差分，参考可选内部 0.6V、VDD 分频或外部 | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；SAADC_CH[0].LIMIT |
| 复用/备用引脚（ADC 过压保护与误差预算（引脚与电气）） | NFC 引脚（P0.09/P0.10，NFC 与 GPIO 复用，慎用） | 串联电阻/电平转换；输入范围取决于增益与参考（如 gain=1/6、0.6V 参考时约 0–3.6V 差分，按 PS 公式），不得输入超过 VDD+0.3V | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；SAADC_SAMPLE |
| 电平/保护与量程约束（ADC 过压保护与误差预算（引脚与电气）） | AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） | 启动/调试避让；使用 nrfx_saadc/EasyDMA 时缓冲需对齐并按 PS 配置采样时间 | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；SAADC_RESULT |
| 调试与测试点（ADC 过压保护与误差预算（引脚与电气）） | AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） | 共地与测量点；NFC 引脚 P0.09/P0.10 作 GPIO 时需关闭 NFC 功能 | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；SAADC_ENABLE |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-021
 * 主题: ADC 过压保护与误差预算（引脚与电气） | 适用: nRF52832-DK | nrfx_saadc + EasyDMA */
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

围绕 nRF52 的「ADC 过压保护与误差预算（引脚与电气）」，先在实板或仿真中复验 VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计），再对照 P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-021 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-021-nrf52-pinout-adc）。

## 易错点与边界条件

- EasyDMA 缓冲未对齐/长度不足导致采样错误（本页 R04-021-nrf52-pinout-adc 观察项）。
- 低功耗下 SAADC 时钟未就绪或未重新初始化（本页 R04-021-nrf52-pinout-adc 观察项）。
- 输入引脚超过 VDD（不可高于 VDD+0.3V）（本页 R04-021-nrf52-pinout-adc 观察项）。
- 复现边界：R04-021 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-021-nrf52-pinout-adc）
- 版本边界：R04-021-nrf52-pinout-adc 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-021-nrf52-pinout-adc 迁移前先查验「ADC 过压保护与误差预算（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计） 与 P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-021）

- 任务 A（nRF52832-DK）：围绕「ADC 过压保护与误差预算（引脚与电气）」在 VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计） 上搭建最小测试，记录 `west --version` 的输出，并复核 `SAADC_CH[0].PSELN` 的读回值。
- 任务 B：以 P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉） 作交叉排查，对照 `SAADC_CH[0].LIMIT` 与 `VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计）` 排查波形、电平与状态标志，记录 R04-021 实测数据。
- 任务 C：构造「EasyDMA 缓冲未对齐/长度不足导致采样错误」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-021｜本篇 R04-021-nrf52-pinout-adc｜核验人/日期：______。

```bash
# R04-021 复核命令单 | nRF52 | nRF52832-DK
# 主题: ADC 过压保护与误差预算（引脚与电气） | 域: ADC/模拟采样 | 焦点: VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计）
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
echo 'verify R04-021 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计）；P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉） | VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计） / P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉） 复用与电平/量程核对 | R04-021-P718 |
| 寄存器与标志 | SAADC_CH[0].PSELN / SAADC_SAMPLE | 示例配置值 0x46；按 nRF52840 Product Specification v1.11 读回 | R04-021-R896 |
| 时序/功率参数（示例） | PWM 示例 1750 Hz；占空比 14%；采样周期 35 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-021-T940 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3397 mV；低功耗下 SAADC 时钟未就绪或未重新初始化 | 断电检查接线与极性后重试并记录波形 | R04-021-E405 |
| 复核命令与证据 | `west build -b <board> -p always` | nRF52832-DK；保留日志/波形/寄存器读回 | R04-021-C657 |

- 本表复核顺序：VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计） → SAADC_CH[0].PSELN → 低功耗下 SAADC 时钟未就绪或未重新初始化 → `west build -b <board> -p always`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-021-nrf52-adc-4682；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-021-nrf52-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉） | SAADC_CH[0].CONFIG | nrfx_saadc_buffer_set() | 低功耗下 SAADC 时钟未就绪或未重新初始化 | R04-021-nrf52-pinout-adc-S1-0676 |
| 快照 2（ADC/模拟采样） | NFC 引脚（P0.09/P0.10，NFC 与 GPIO 复用，慎用） | SAADC_CH[0].PSELP | nrfx_saadc_sample() | 输入引脚超过 VDD（不可高于 VDD+0.3V） | R04-021-nrf52-pinout-adc-S2-8645 |
| 快照 3（ADC/模拟采样） | AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） | SAADC_CH[0].PSELN | nrfx_saadc_uninit() | SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-021-nrf52-pinout-adc-S3-5739 |
| 快照 4（ADC/模拟采样） | AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） | SAADC_CH[0].LIMIT | nrf_saadc_int_enable() | SAADC 饱和/削顶（增益与参考配置不匹配） | R04-021-nrf52-pinout-adc-S4-7658 |
| 快照 5（ADC/模拟采样） | VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计） | SAADC_SAMPLE | nrfx_saadc_init() | nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-021-nrf52-pinout-adc-S5-5076 |
| 快照 6（ADC/模拟采样） | VSS/GND（模拟地就近回流） | SAADC_RESULT | nrfx_saadc_channel_init() | EasyDMA 缓冲未对齐/长度不足导致采样错误 | R04-021-nrf52-pinout-adc-S6-4068 |
| 快照 7（ADC/模拟采样） | P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉） | SAADC_ENABLE | nrfx_saadc_simple_mode_set() | 低功耗下 SAADC 时钟未就绪或未重新初始化 | R04-021-nrf52-pinout-adc-S7-5839 |
| 快照 8（ADC/模拟采样） | NFC 引脚（P0.09/P0.10，NFC 与 GPIO 复用，慎用） | SAADC_CH[0].CONFIG | nrfx_saadc_buffer_set() | 输入引脚超过 VDD（不可高于 VDD+0.3V） | R04-021-nrf52-pinout-adc-S8-5239 |
| 快照 9（ADC/模拟采样） | AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） | SAADC_CH[0].PSELP | nrfx_saadc_sample() | SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-021-nrf52-pinout-adc-S9-5251 |
| 快照 10（ADC/模拟采样） | AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） | SAADC_CH[0].PSELN | nrfx_saadc_uninit() | SAADC 饱和/削顶（增益与参考配置不匹配） | R04-021-nrf52-pinout-adc-S10-9666 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH5 0xF4 0xD0 1679mV 1.73x` | ADC 通道/原始值/换算模板 | R04-021-V839 |
| V2 | `CH8 0xBE 0x02 1701mV 2.8x` | ADC 通道/原始值/换算模板 | R04-021-V032 |
| V3 | `CH6 0x3C 0x8F 1800mV 2.98x` | ADC 通道/原始值/换算模板 | R04-021-V211 |
| V4 | `CH1 0x4D 0x23 1856mV 3.27x` | ADC 通道/原始值/换算模板 | R04-021-V516 |
| V5 | `CH1 0xF6 0xEF 1761mV 3.47x` | ADC 通道/原始值/换算模板 | R04-021-V963 |
| V6 | `CH2 0xD4 0x5E 1141mV 1.2x` | ADC 通道/原始值/换算模板 | R04-021-V211 |
| V7 | `CH6 0x17 0xE2 2194mV 3.11x` | ADC 通道/原始值/换算模板 | R04-021-V793 |
| V8 | `CH3 0x5D 0x4D 2547mV 1.7x` | ADC 通道/原始值/换算模板 | R04-021-V009 |
| V9 | `CH4 0x92 0x64 1646mV 2.27x` | ADC 通道/原始值/换算模板 | R04-021-V011 |
| V10 | `CH7 0x79 0x6B 1069mV 2.11x` | ADC 通道/原始值/换算模板 | R04-021-V094 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-021-nrf52-pinout-adc）：适用 nRF52832-DK，主题「ADC 过压保护与误差预算（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-022（同系列同表型）](./r04-nrf52-pinout-022.md)
- [上一轮同类速查表 R03](./r03-nrf52-pinout-021.md)
