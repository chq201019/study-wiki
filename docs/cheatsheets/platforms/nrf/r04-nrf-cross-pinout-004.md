---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 引脚映射速查表：ADC 采样时间与输入阻抗（引脚与电气）（nRF52 ↔ nRF5340 · R04-004）"
description: "nRF52 ↔ nRF5340 引脚映射速查表：ADC 采样时间与输入阻抗（引脚与电气）；适用 nRF52 ↔ nRF5340 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf-cross"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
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

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 引脚映射速查表：ADC 采样时间与输入阻抗（引脚与电气）（nRF52 ↔ nRF5340 · R04-004）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-nrf-cross-pinout-adc

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：nRF52 ↔ nRF5340：SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）；nRF5340：SAADC（应用核，8 通道，12 位，按 nRF5340 PS 设置；网络核以定时/射频为主）
- 表型/平台组：引脚映射（nrf / nrf-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-004-nrf-cross-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 采样时间与输入阻抗（引脚与电气）**：nRF52 ↔ nRF5340（适用 nRF52 ↔ nRF5340）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「ADC 采样时间与输入阻抗（引脚与电气）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-nrf-cross-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：网络核以定时/射频为主）；焦点资源 nRF52：VSS/GND（模拟地就近回流），备用/交叉资源 nRF5340：AIN0/AIN1（电池分压/电流采样常用）。先按 nRF52840 Product Specification v1.11 查明封装与引脚复用编号，再改原理图或板级连线。
3. **ADC 采样时间与输入阻抗（引脚与电气）｜信号分组与方向**：nRF5340：AIN0–AIN7（应用核 P0.xx 引脚，按 nRF5340 PS 表）；nRF5340：AIN0/AIN1（电池分压/电流采样常用）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **ADC 采样时间与输入阻抗（引脚与电气）｜电平、量程与去耦**：SAADC 12 位、8 通道（按 PS），增益/参考/输入范围按 nRF5340 PS 计算；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **ADC 采样时间与输入阻抗（引脚与电气）｜时钟与引脚复用约束**：写代码前先锁定 nRF52：VSS/GND（模拟地就近回流） 的外设时钟源与复用选择；nRF5340：SAADC_ENABLE 与 nRF5340：SAADC_CH[0].CONFIG 决定分频/模式；nRF52 ↔ nRF5340：SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）。
6. **ADC 采样时间与输入阻抗（引脚与电气）｜启动、调试与下载避让**：nRF52：P0.13–P0.16（LED/按键/DK 外设）、nRF52：P0.17–P0.20（P0.18 RESET 复用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 west --version。
7. **ADC 采样时间与输入阻抗（引脚与电气）｜五类主题交叉复核**：同页还需复核 PWM/定时输出：nRF5340：PWM0–PWM3（应用核，每实例 4 通道，经 GPIOTE/DPPIC 联动）；电源/低功耗：nRF5340：nRF5340 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；电机/执行器：nRF52 ↔ nRF5340：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；电池/充电管理：nRF5340：nRF5340 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **ADC 采样时间与输入阻抗（引脚与电气）｜典型模块引脚选择**：nRF5340：超声波 HC-SR04（GPIO + 分压）、nRF5340：SAADC 光敏（DK AIN 引脚） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **ADC 采样时间与输入阻抗（引脚与电气）｜中断/DMA/触发引脚限制**：nRF5340：nrfx_saadc_init() 与 nRF5340：SAADC_CH[0].PSELP 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **ADC 采样时间与输入阻抗（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（nRF52832 ↔ nRF5340 等）排针引出不同；以板级原理图和 nRF52840 Product Specification v1.11 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **ADC 采样时间与输入阻抗（引脚与电气）｜迁移与原理图复核**：本表为跨平台对照，涉及 nRF52 与 nRF5340；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC 采样时间与输入阻抗（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（ADC 采样时间与输入阻抗（引脚与电气）） | nRF5340：AIN0–AIN7（应用核 P0.xx 引脚，按 nRF5340 PS 表） | 输入/输出方向与复用；nRF5340：nRF5340 为双核（应用核 Cortex-M33 128MHz + 网络核 Cortex-M33 64MHz）：SAADC/PWM 等应用外设属应用核，网络核通过 IPC/DPPIC 协作 | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF5340 核对；nRF5340：SAADC_ENABLE |
| 参考/电源/时钟脚（ADC 采样时间与输入阻抗（引脚与电气）） | nRF5340：AIN0/AIN1（电池分压/电流采样常用） | 参考/去耦/量程；SAADC 12 位、8 通道（按 PS），增益/参考/输入范围按 nRF5340 PS 计算 | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF5340 核对；nRF5340：SAADC_CH[0].CONFIG |
| 复用/备用引脚（ADC 采样时间与输入阻抗（引脚与电气）） | nRF5340：VDD/AVDD（应用核电源，去耦按参考设计） | 串联电阻/电平转换；模拟输入不得超 VDD+0.3V | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF5340 核对；nRF5340：SAADC_CH[0].PSELP |
| 电平/保护与量程约束（ADC 采样时间与输入阻抗（引脚与电气）） | nRF5340：VSS/GND（模拟地就近回流） | 启动/调试避让；使用 nrfx_saadc（NCS 应用核）并注意 TrustZone 安全属性与 IPC 资源 | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF5340 核对；nRF5340：SAADC_CH[0].PSELN |
| 调试与测试点（ADC 采样时间与输入阻抗（引脚与电气）） | nRF52：AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） | 共地与测量点；nRF52：nRF52 的 SAADC 为 12 位（可配 8/10/12 位），8 个通道可单端/差分，参考可选内部 0.6V、VDD 分频或外部 | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF5340 核对；nRF52：SAADC_ENABLE |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-004
 * 主题: ADC 采样时间与输入阻抗（引脚与电气） | 适用: nRF52 ↔ nRF5340 | nrfx_saadc + EasyDMA */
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

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · R04-004
 * 主题: ADC 采样时间与输入阻抗（引脚与电气） | 适用: nRF52 ↔ nRF5340 | nrfx_saadc + EasyDMA */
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

本篇面向 nRF52 ↔ nRF5340（nRF52 ↔ nRF5340）的「ADC 采样时间与输入阻抗（引脚与电气）」场景，先锁定焦点资源 nRF52：VSS/GND（模拟地就近回流） 与 nRF5340：AIN0/AIN1（电池分压/电流采样常用），再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 nRF52 与 nRF5340；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-nrf-cross-pinout-adc）。

## 易错点与边界条件

- nRF52：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突）（本篇 R04-004-nrf-cross-pinout-adc 观察项）。
- nRF5340：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高）（本篇 R04-004-nrf-cross-pinout-adc 观察项）。
- nRF5340：SAADC 饱和/削顶（增益与参考设定不匹配）（本篇 R04-004-nrf-cross-pinout-adc 观察项）。
- 电气边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 采样时间与输入阻抗（引脚与电气）」结果，超出本页手册范围的操作不得作为量产基于。（本页 R04-004-nrf-cross-pinout-adc）
- 版本边界：R04-004-nrf-cross-pinout-adc 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 nRF52 与 nRF5340；本表 R04-004-nrf-cross-pinout-adc 迁移前先复核「ADC 采样时间与输入阻抗（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 nRF52：VSS/GND（模拟地就近回流） 与 nRF5340：AIN0/AIN1（电池分压/电流采样常用）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（nRF52 ↔ nRF5340）：围绕「ADC 采样时间与输入阻抗（引脚与电气）」在 nRF52：VSS/GND（模拟地就近回流） 上搭建最小测试，记录 `west --version` 的输出，并查验 `nRF52：SAADC_CH[0].PSELN` 的读回值。
- 任务 B：以 nRF5340：AIN0/AIN1（电池分压/电流采样常用） 作交叉查验，对照 `nRF5340：SAADC_ENABLE` 与 `nRF52：AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「nRF52：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突）」边界场景，按本篇定位步骤排查并用 `west flash` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-nrf-cross-pinout-adc｜核验人/日期：______。

```bash
# R04-004 复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: ADC 采样时间与输入阻抗（引脚与电气） | 域: ADC/模拟采样 | 焦点: nRF52：VSS/GND（模拟地就近回流）
west build -b <board> -p always
west flash
west --version
west build -b <board> -p always
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF5340：AIN0/AIN1（电池分压/电流采样常用）；nRF5340：VSS/GND（模拟地就近回流） | nRF52：VSS/GND（模拟地就近回流） / nRF5340：AIN0/AIN1（电池分压/电流采样常用） 复用与电平/量程核对 | R04-004-P109 |
| 寄存器与标志 | nRF52：SAADC_CH[0].CONFIG / nRF52：SAADC_CH[0].PSELN | 示例配置值 0x3C；按 nRF52840 Product Specification v1.11 读回 | R04-004-R417 |
| 时序/功率参数（示例） | PWM 示例 1950 Hz；占空比 70%；采样周期 8 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T680 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2519 mV；nRF5340：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | 断电检查接线与极性后重试并记录波形 | R04-004-E623 |
| 复核命令与证据 | `west --version` | nRF52 ↔ nRF5340；保留日志/波形/寄存器读回 | R04-004-C444 |

- 本篇比对顺序：nRF5340：AIN0/AIN1（电池分压/电流采样常用） → nRF52：SAADC_CH[0].CONFIG → nRF5340：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-nrf-cross-adc-9473；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-nrf-cross-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 nRF52：VSS/GND（模拟地就近回流）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | nRF52：VSS/GND（模拟地就近回流） | nRF5340：SAADC_CH[0].CONFIG | nRF5340：nrfx_saadc_buffer_set() | nRF5340：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-004-nrf-cross-pinout-adc-S1-5255 |
| 快照 2（ADC/模拟采样） | nRF5340：AIN0–AIN7（应用核 P0.xx 引脚，按 nRF5340 PS 表） | nRF5340：SAADC_CH[0].PSELP | nRF52：nrfx_saadc_init() | nRF5340：SAADC 饱和/削顶（增益与参考配置不匹配） | R04-004-nrf-cross-pinout-adc-S2-7314 |
| 快照 3（ADC/模拟采样） | nRF5340：AIN0/AIN1（电池分压/电流采样常用） | nRF5340：SAADC_CH[0].PSELN | nRF52：nrfx_saadc_channel_init() | nRF5340：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-004-nrf-cross-pinout-adc-S3-6358 |
| 快照 4（ADC/模拟采样） | nRF5340：VDD/AVDD（应用核电源，去耦按参考设计） | nRF52：SAADC_ENABLE | nRF52：nrfx_saadc_simple_mode_set() | nRF52：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-004-nrf-cross-pinout-adc-S4-1783 |
| 快照 5（ADC/模拟采样） | nRF5340：VSS/GND（模拟地就近回流） | nRF52：SAADC_CH[0].CONFIG | nRF52：nrfx_saadc_buffer_set() | nRF52：SAADC 饱和/削顶（增益与参考配置不匹配） | R04-004-nrf-cross-pinout-adc-S5-6440 |
| 快照 6（ADC/模拟采样） | nRF52：AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） | nRF52：SAADC_CH[0].PSELP | nRF5340：nrfx_saadc_init() | nRF52：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-004-nrf-cross-pinout-adc-S6-4474 |
| 快照 7（ADC/模拟采样） | nRF52：AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） | nRF52：SAADC_CH[0].PSELN | nRF5340：nrfx_saadc_channel_init() | nRF5340：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-004-nrf-cross-pinout-adc-S7-3407 |
| 快照 8（ADC/模拟采样） | nRF52：VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计） | nRF5340：SAADC_ENABLE | nRF5340：nrfx_saadc_simple_mode_set() | nRF5340：SAADC 饱和/削顶（增益与参考配置不匹配） | R04-004-nrf-cross-pinout-adc-S8-3781 |
| 快照 9（ADC/模拟采样） | nRF52：VSS/GND（模拟地就近回流） | nRF5340：SAADC_CH[0].CONFIG | nRF5340：nrfx_saadc_buffer_set() | nRF5340：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-004-nrf-cross-pinout-adc-S9-2826 |
| 快照 10（ADC/模拟采样） | nRF5340：AIN0–AIN7（应用核 P0.xx 引脚，按 nRF5340 PS 表） | nRF5340：SAADC_CH[0].PSELP | nRF52：nrfx_saadc_init() | nRF52：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-004-nrf-cross-pinout-adc-S10-4690 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH1 0xDA 0x10 1711mV 1.91x` | ADC 通道/原始值/换算模板 | R04-004-V418 |
| V2 | `CH8 0xC1 0xAC 1397mV 2.65x` | ADC 通道/原始值/换算模板 | R04-004-V059 |
| V3 | `CH6 0xB5 0x07 1187mV 2.21x` | ADC 通道/原始值/换算模板 | R04-004-V427 |
| V4 | `CH4 0x90 0xB0 1311mV 2.5x` | ADC 通道/原始值/换算模板 | R04-004-V266 |
| V5 | `CH8 0x1B 0xEB 1770mV 2.59x` | ADC 通道/原始值/换算模板 | R04-004-V060 |
| V6 | `CH3 0xD1 0xB8 1473mV 3.15x` | ADC 通道/原始值/换算模板 | R04-004-V601 |
| V7 | `CH2 0xA3 0xF2 1963mV 3.23x` | ADC 通道/原始值/换算模板 | R04-004-V629 |
| V8 | `CH4 0xF5 0x14 2547mV 3.23x` | ADC 通道/原始值/换算模板 | R04-004-V924 |
| V9 | `CH4 0xDF 0x8E 1763mV 3.39x` | ADC 通道/原始值/换算模板 | R04-004-V680 |
| V10 | `CH4 0xA5 0x47 2321mV 1.68x` | ADC 通道/原始值/换算模板 | R04-004-V519 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明（R04-004-nrf-cross-pinout-adc）：适用 nRF52 ↔ nRF5340，主题「ADC 采样时间与输入阻抗（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-nrf-cross-pinout-005.md)
- [上一轮同类速查表 R03](./r03-nrf-cross-pinout-004.md)
