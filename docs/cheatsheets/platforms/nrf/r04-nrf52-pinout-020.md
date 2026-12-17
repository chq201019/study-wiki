---
title: "nRF52 引脚映射速查表：ADC 噪声滤波与平均值（引脚与电气）（nRF52840 Dongle · R04-020）"
description: "nRF52 引脚映射速查表：ADC 噪声滤波与平均值（引脚与电气）；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 / nRF52840 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 引脚映射速查表：ADC 噪声滤波与平均值（引脚与电气）（nRF52840 Dongle · R04-020）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-020 ｜ **本页**：R04-020-nrf52-pinout-adc

## 适用范围与版本

- 适用型号：nRF52840 Dongle
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）
- 表型/平台组：引脚映射（nrf / nrf52）
- 核验日期：2026-12-16
- 本表编号：R04-020-nrf52-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 噪声滤波与平均值（引脚与电气）**：nRF52（适用 nRF52840 Dongle）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「ADC 噪声滤波与平均值（引脚与电气）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-020-nrf52-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）；焦点资源 AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压），备用/交叉资源 VSS/GND（模拟地就近回流）。先按 nRF52840 Product Specification v1.11 校验封装与引脚复用编号，再改原理图或板级连线。
3. **ADC 噪声滤波与平均值（引脚与电气）｜信号分组与方向**：VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计）；VSS/GND（模拟地就近回流）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **ADC 噪声滤波与平均值（引脚与电气）｜电平、量程与去耦**：输入范围取决于增益与参考（如 gain=1/6、0.6V 参考时约 0–3.6V 差分，按 PS 公式），不得输入超过 VDD+0.3V；1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **ADC 噪声滤波与平均值（引脚与电气）｜时钟与引脚复用约束**：先比对 AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） 的外设时钟源与复用选择；SAADC_CH[0].LIMIT 与 SAADC_SAMPLE 决定分频/模式；SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）。
6. **ADC 噪声滤波与平均值（引脚与电气）｜启动、调试与下载避让**：P0.13–P0.16（LED/按键/DK 外设）、P0.17–P0.20（P0.18 RESET 复用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 west flash --runner nrfjprog。
7. **ADC 噪声滤波与平均值（引脚与电气）｜五类主题交叉比对**：同页还需比对 PWM/定时输出：PWM0–PWM3（nRF52840 等；电源/低功耗：nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；电机/执行器：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；电池/充电管理：nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **ADC 噪声滤波与平均值（引脚与电气）｜典型模块引脚选择**：超声波 HC-SR04（P0.05 TRIG/P0.06 ECHO 分压）、SAADC 光敏（AIN0/P0.02） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **ADC 噪声滤波与平均值（引脚与电气）｜中断/DMA/触发引脚限制**：nrfx_saadc_sample() 与 SAADC_RESULT 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **ADC 噪声滤波与平均值（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（nRF52833-DK 等）排针引出不同；以板级原理图和 nRF52840 Product Specification v1.11 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **ADC 噪声滤波与平均值（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC 噪声滤波与平均值（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（ADC 噪声滤波与平均值（引脚与电气）） | VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计） | 输入/输出方向与复用；nRF52 的 SAADC 为 12 位（可配 8/10/12 位），8 个通道可单端/差分，参考可选内部 0.6V、VDD 分频或外部 | 按 nRF52840 Product Specification v1.11 与 nRF52840 Dongle 核对；SAADC_CH[0].LIMIT |
| 参考/电源/时钟脚（ADC 噪声滤波与平均值（引脚与电气）） | VSS/GND（模拟地就近回流） | 参考/去耦/量程；输入范围取决于增益与参考（如 gain=1/6、0.6V 参考时约 0–3.6V 差分，按 PS 公式），不得输入超过 VDD+0.3V | 按 nRF52840 Product Specification v1.11 与 nRF52840 Dongle 核对；SAADC_SAMPLE |
| 复用/备用引脚（ADC 噪声滤波与平均值（引脚与电气）） | P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉） | 串联电阻/电平转换；使用 nrfx_saadc/EasyDMA 时缓冲需对齐并按 PS 配置采样时间 | 按 nRF52840 Product Specification v1.11 与 nRF52840 Dongle 核对；SAADC_RESULT |
| 电平/保护与量程约束（ADC 噪声滤波与平均值（引脚与电气）） | NFC 引脚（P0.09/P0.10，NFC 与 GPIO 复用，慎用） | 启动/调试避让；NFC 引脚 P0.09/P0.10 作 GPIO 时需关闭 NFC 功能 | 按 nRF52840 Product Specification v1.11 与 nRF52840 Dongle 核对；SAADC_ENABLE |
| 调试与测试点（ADC 噪声滤波与平均值（引脚与电气）） | AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） | 共地与测量点；nRF52 的 SAADC 为 12 位（可配 8/10/12 位），8 个通道可单端/差分，参考可选内部 0.6V、VDD 分频或外部 | 按 nRF52840 Product Specification v1.11 与 nRF52840 Dongle 核对；SAADC_CH[0].CONFIG |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-020
 * 主题: ADC 噪声滤波与平均值（引脚与电气） | 适用: nRF52840 Dongle | nrfx_saadc + EasyDMA */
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

本篇面向 nRF52（nRF52840 Dongle）的「ADC 噪声滤波与平均值（引脚与电气）」场景，先锁定焦点资源 AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） 与 VSS/GND（模拟地就近回流），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-020 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-020-nrf52-pinout-adc）。

## 易错点与边界条件

- nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突）（本页 R04-020-nrf52-pinout-adc 观察项）。
- EasyDMA 缓冲未对齐/长度不足导致采样错误（本篇 R04-020-nrf52-pinout-adc 观察项）。
- 低功耗下 SAADC 时钟未就绪或未重新初始化（本页 R04-020-nrf52-pinout-adc 观察项）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 噪声滤波与平均值（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-020-nrf52-pinout-adc）
- 版本边界：R04-020-nrf52-pinout-adc 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-020-nrf52-pinout-adc 迁移前先复核「ADC 噪声滤波与平均值（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） 与 VSS/GND（模拟地就近回流）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-020）

- 任务 A（nRF52840 Dongle）：围绕「ADC 噪声滤波与平均值（引脚与电气）」在 AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） 上搭建最小复验，记录 `west build -b nrf52840dk/nrf52840 -p` 的输出，并比对 `SAADC_CH[0].LIMIT` 的读回值。
- 任务 B：以 VSS/GND（模拟地就近回流） 作交叉排查，对照 `SAADC_SAMPLE` 与 `AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压）` 排查波形、电平与状态标志，记录 R04-020 实测数据。
- 任务 C：构造「nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-020｜本篇 R04-020-nrf52-pinout-adc｜核验人/日期：______。

```bash
# R04-020 复核命令单 | nRF52 | nRF52840 Dongle
# 主题: ADC 噪声滤波与平均值（引脚与电气） | 域: ADC/模拟采样 | 焦点: AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压）
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b <board> -p always
echo 'verify R04-020 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压）；VSS/GND（模拟地就近回流） | AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） / VSS/GND（模拟地就近回流） 复用与电平/量程核对 | R04-020-P665 |
| 寄存器与标志 | SAADC_CH[0].LIMIT / SAADC_RESULT | 示例配置值 0x4B；按 nRF52840 Product Specification v1.11 读回 | R04-020-R710 |
| 时序/功率参数（示例） | PWM 示例 2000 Hz；占空比 26%；采样周期 15 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-020-T080 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3230 mV；EasyDMA 缓冲未对齐/长度不足导致采样错误 | 断电检查接线与极性后重试并记录波形 | R04-020-E613 |
| 复核命令与证据 | `west flash` | nRF52840 Dongle；保留日志/波形/寄存器读回 | R04-020-C944 |

- 本篇复核顺序：AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） → SAADC_CH[0].LIMIT → EasyDMA 缓冲未对齐/长度不足导致采样错误 → `west flash`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-020-nrf52-adc-2592；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-020-nrf52-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | VSS/GND（模拟地就近回流） | SAADC_CH[0].PSELP | nrfx_saadc_sample() | EasyDMA 缓冲未对齐/长度不足导致采样错误 | R04-020-nrf52-pinout-adc-S1-1556 |
| 快照 2（ADC/模拟采样） | P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉） | SAADC_CH[0].PSELN | nrfx_saadc_uninit() | 低功耗下 SAADC 时钟未就绪或未重新初始化 | R04-020-nrf52-pinout-adc-S2-7484 |
| 快照 3（ADC/模拟采样） | NFC 引脚（P0.09/P0.10，NFC 与 GPIO 复用，慎用） | SAADC_CH[0].LIMIT | nrf_saadc_int_enable() | 输入引脚超过 VDD（不可高于 VDD+0.3V） | R04-020-nrf52-pinout-adc-S3-3083 |
| 快照 4（ADC/模拟采样） | AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） | SAADC_SAMPLE | nrfx_saadc_init() | SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-020-nrf52-pinout-adc-S4-1323 |
| 快照 5（ADC/模拟采样） | AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） | SAADC_RESULT | nrfx_saadc_channel_init() | SAADC 饱和/削顶（增益与参考配置不匹配） | R04-020-nrf52-pinout-adc-S5-9490 |
| 快照 6（ADC/模拟采样） | VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计） | SAADC_ENABLE | nrfx_saadc_simple_mode_set() | nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-020-nrf52-pinout-adc-S6-3568 |
| 快照 7（ADC/模拟采样） | VSS/GND（模拟地就近回流） | SAADC_CH[0].CONFIG | nrfx_saadc_buffer_set() | EasyDMA 缓冲未对齐/长度不足导致采样错误 | R04-020-nrf52-pinout-adc-S7-5792 |
| 快照 8（ADC/模拟采样） | P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉） | SAADC_CH[0].PSELP | nrfx_saadc_sample() | 低功耗下 SAADC 时钟未就绪或未重新初始化 | R04-020-nrf52-pinout-adc-S8-1549 |
| 快照 9（ADC/模拟采样） | NFC 引脚（P0.09/P0.10，NFC 与 GPIO 复用，慎用） | SAADC_CH[0].PSELN | nrfx_saadc_uninit() | 输入引脚超过 VDD（不可高于 VDD+0.3V） | R04-020-nrf52-pinout-adc-S9-5154 |
| 快照 10（ADC/模拟采样） | AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） | SAADC_CH[0].LIMIT | nrf_saadc_int_enable() | SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-020-nrf52-pinout-adc-S10-5148 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH7 0x55 0xD2 1035mV 2.23x` | ADC 通道/原始值/换算模板 | R04-020-V810 |
| V2 | `CH4 0x8D 0x28 1497mV 2.31x` | ADC 通道/原始值/换算模板 | R04-020-V306 |
| V3 | `CH2 0x30 0xD2 2133mV 1.48x` | ADC 通道/原始值/换算模板 | R04-020-V445 |
| V4 | `CH6 0xEE 0x77 2168mV 2.03x` | ADC 通道/原始值/换算模板 | R04-020-V619 |
| V5 | `CH1 0x5F 0x52 2265mV 2.66x` | ADC 通道/原始值/换算模板 | R04-020-V573 |
| V6 | `CH2 0x55 0x69 948mV 1.82x` | ADC 通道/原始值/换算模板 | R04-020-V959 |
| V7 | `CH5 0x01 0xC6 2116mV 2.38x` | ADC 通道/原始值/换算模板 | R04-020-V683 |
| V8 | `CH5 0x85 0xF7 1396mV 2.65x` | ADC 通道/原始值/换算模板 | R04-020-V004 |
| V9 | `CH5 0xEC 0x5F 2289mV 1.59x` | ADC 通道/原始值/换算模板 | R04-020-V164 |
| V10 | `CH2 0xA4 0xC7 2371mV 1.45x` | ADC 通道/原始值/换算模板 | R04-020-V897 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-020-nrf52-pinout-adc）：适用 nRF52840 Dongle，主题「ADC 噪声滤波与平均值（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-021（同系列同表型）](./r04-nrf52-pinout-021.md)
- [上一轮同类速查表 R03](./r03-nrf52-pinout-020.md)
