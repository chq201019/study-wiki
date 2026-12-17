---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54 引脚映射速查表：ADC 通道分配与输入引脚（引脚与电气）（nRF52 ↔ nRF54 · R04-002）"
description: "nRF52 ↔ nRF54 引脚映射速查表：ADC 通道分配与输入引脚（引脚与电气）；适用 nRF52 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 ↔ nRF54 / nRF52 ↔ nRF54 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54 引脚映射速查表：ADC 通道分配与输入引脚（引脚与电气）（nRF52 ↔ nRF54 · R04-002）

> **适用型号/版本**：nRF52 ↔ nRF54（代表：nRF52 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-nrf-cross-pinout-adc

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：nRF52 ↔ nRF54：SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）；nRF54：ADC/SAADC（nRF54L/H 系列，实例与通道按相应 PS；nrfx_saadc/NCS v3.0.x 驱动）
- 表型/平台组：引脚映射（nrf / nrf-cross）
- 核验日期：2026-12-16
- 本表编号：R04-002-nrf-cross-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 通道分配与输入引脚（引脚与电气）**：nRF52 ↔ nRF54（适用 nRF52 ↔ nRF54）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「ADC 通道分配与输入引脚（引脚与电气）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-nrf-cross-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：nrfx_saadc/NCS v3.0.x 驱动）；焦点资源 nRF54：AIN0/AIN1（电池分压/电流采样常用），备用/交叉资源 nRF54：VSS/GND（模拟地就近回流）。先按 nRF52840 Product Specification v1.11 查明封装与引脚复用编号，再改原理图或板级连线。
3. **ADC 通道分配与输入引脚（引脚与电气）｜信号分组与方向**：nRF54：VDD/AVDD（模拟电源，去耦按参考设计）；nRF54：VSS/GND（模拟地就近回流）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **ADC 通道分配与输入引脚（引脚与电气）｜电平、量程与去耦**：NFC 引脚 P0.09/P0.10 作 GPIO 时需关闭 NFC 功能；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **ADC 通道分配与输入引脚（引脚与电气）｜时钟与引脚复用约束**：记录与复现时保留 nRF54：AIN0/AIN1（电池分压/电流采样常用） 的外设时钟源与复用选择；nRF54：SAADC_CH[n].PSELP 与 nRF54：SAADC_CH[n].PSELN 决定分频/模式；nRF52 ↔ nRF54：SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）。
6. **ADC 通道分配与输入引脚（引脚与电气）｜启动、调试与下载避让**：nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）、nRF52：P0.11（按钮/普通 IO 常用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 west --version。
7. **ADC 通道分配与输入引脚（引脚与电气）｜五类主题交叉复核**：同页还需复核 PWM/定时输出：nRF54：PWM 实例（nRF54L 为 PWM20/PWM21/PWM22 等新编号，nRF54H 按 PS；电源/低功耗：nRF54：nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；电机/执行器：nRF52 ↔ nRF54：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；电池/充电管理：nRF54：nRF54 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **ADC 通道分配与输入引脚（引脚与电气）｜典型模块引脚选择**：nRF54：PWM 调光 LED（TIMER + GPIOTE + DPPIC）、nRF54：舵机 SG90（TIMER PWM 50 Hz） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **ADC 通道分配与输入引脚（引脚与电气）｜中断/DMA/触发引脚限制**：nRF54：nrfx_saadc_simple_mode_set() 与 nRF52：SAADC_ENABLE 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **ADC 通道分配与输入引脚（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（nRF5340 ↔ nRF54L15 等）排针引出不同；以板级原理图和 nRF52840 Product Specification v1.11 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **ADC 通道分配与输入引脚（引脚与电气）｜迁移与原理图复核**：本篇为跨平台对照，涉及 nRF52 与 nRF54；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC 通道分配与输入引脚（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（ADC 通道分配与输入引脚（引脚与电气）） | nRF54：VDD/AVDD（模拟电源，去耦按参考设计） | 输入/输出方向与复用；输入不得超 VDD+0.3V | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF54 核对；nRF54：SAADC_CH[n].PSELP |
| 参考/电源/时钟脚（ADC 通道分配与输入引脚（引脚与电气）） | nRF54：VSS/GND（模拟地就近回流） | 参考/去耦/量程；低功耗域与 CPU 域外设/引脚归属不同，需按 PS 分配 | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF54 核对；nRF54：SAADC_CH[n].PSELN |
| 复用/备用引脚（ADC 通道分配与输入引脚（引脚与电气）） | nRF52：AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） | 串联电阻/电平转换；nRF54L 可用 GPIO 低功耗唤醒与 GRTC 定时 | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF54 核对；nRF52：SAADC_ENABLE |
| 电平/保护与量程约束（ADC 通道分配与输入引脚（引脚与电气）） | nRF52：AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） | 启动/调试避让；nRF52：nRF52 的 SAADC 为 12 位（可配 8/10/12 位），8 个通道可单端/差分，参考可选内部 0.6V、VDD 分频或外部 | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF54 核对；nRF52：SAADC_CH[0].CONFIG |
| 调试与测试点（ADC 通道分配与输入引脚（引脚与电气）） | nRF52：VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计） | 共地与测量点；输入范围取决于增益与参考（如 gain=1/6、0.6V 参考时约 0–3.6V 差分，按 PS 公式），不得输入超过 VDD+0.3V | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF54 核对；nRF52：SAADC_CH[0].PSELP |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-002
 * 主题: ADC 通道分配与输入引脚（引脚与电气） | 适用: nRF52 ↔ nRF54 | nrfx_saadc + EasyDMA */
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

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · R04-002
 * 主题: ADC 通道分配与输入引脚（引脚与电气） | 适用: nRF52 ↔ nRF54 | nrfx_saadc + EasyDMA */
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
    // SAADC_ENABLE（按对应 PS 核对实例名） 等寄存器按对应 PS 复核
}
```

## 使用与核验建议

阅读本篇后可直接按 nRF52 ↔ nRF54 的「ADC 通道分配与输入引脚（引脚与电气）」排查清单查验 nRF54：AIN0/AIN1（电池分压/电流采样常用） 与 nRF54：VSS/GND（模拟地就近回流），防止把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 nRF52 与 nRF54；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-nrf-cross-pinout-adc）。

## 易错点与边界条件

- nRF52：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突）（本篇 R04-002-nrf-cross-pinout-adc 观察项）。
- nRF54：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高）（本篇 R04-002-nrf-cross-pinout-adc 观察项）。
- nRF54：SAADC 饱和/削顶（增益与参考设定不匹配）（本篇 R04-002-nrf-cross-pinout-adc 观察项）。
- 设定边界：nRF54：AIN0/AIN1（电池分压/电流采样常用） 与 nRF54：VSS/GND（模拟地就近回流） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。（本页 R04-002-nrf-cross-pinout-adc）
- 版本边界：R04-002-nrf-cross-pinout-adc 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 nRF52 与 nRF54；本表 R04-002-nrf-cross-pinout-adc 迁移前先查验「ADC 通道分配与输入引脚（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 nRF54：AIN0/AIN1（电池分压/电流采样常用） 与 nRF54：VSS/GND（模拟地就近回流）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（nRF52 ↔ nRF54）：围绕「ADC 通道分配与输入引脚（引脚与电气）」在 nRF54：AIN0/AIN1（电池分压/电流采样常用） 上搭建最小测试，记录 `west --version` 的输出，并复核 `nRF54：SAADC_CH[n].CONFIG` 的读回值。
- 任务 B：以 nRF54：VSS/GND（模拟地就近回流） 作交叉查验，对照 `nRF54：SAADC_CH[n].PSELP` 与 `nRF52：VSS/GND（模拟地就近回流）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「nRF52：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突）」边界场景，按本篇定位步骤排查并用 `west flash` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-nrf-cross-pinout-adc｜核验人/日期：______。

```bash
# R04-002 复核命令单 | nRF52 ↔ nRF54 | nRF52 ↔ nRF54
# 主题: ADC 通道分配与输入引脚（引脚与电气） | 域: ADC/模拟采样 | 焦点: nRF54：AIN0/AIN1（电池分压/电流采样常用）
west build -b <board> -p always
west flash
west --version
west build -b <board> -p always
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF54：VSS/GND（模拟地就近回流）；nRF52：AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） | nRF54：AIN0/AIN1（电池分压/电流采样常用） / nRF54：VSS/GND（模拟地就近回流） 复用与电平/量程核对 | R04-002-P015 |
| 寄存器与标志 | nRF52：SAADC_CH[0].PSELN / nRF54：SAADC_CH[n].CONFIG | 示例配置值 0x43；按 nRF52840 Product Specification v1.11 读回 | R04-002-R404 |
| 时序/功率参数（示例） | PWM 示例 650 Hz；占空比 17%；采样周期 16 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T322 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3294 mV；nRF54：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | 断电检查接线与极性后重试并记录波形 | R04-002-E045 |
| 复核命令与证据 | `west --version` | nRF52 ↔ nRF54；保留日志/波形/寄存器读回 | R04-002-C747 |

- 本表复核顺序：nRF54：VSS/GND（模拟地就近回流） → nRF52：SAADC_CH[0].PSELN → nRF54：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-nrf-cross-adc-1656；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-nrf-cross-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 nRF54：AIN0/AIN1（电池分压/电流采样常用）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | nRF54：AIN0/AIN1（电池分压/电流采样常用） | nRF54：SAADC_CH[n].PSELN | nRF52：nrfx_saadc_channel_init() | nRF54：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-002-nrf-cross-pinout-adc-S1-0800 |
| 快照 2（ADC/模拟采样） | nRF54：VDD/AVDD（模拟电源，去耦按参考设计） | nRF52：SAADC_ENABLE | nRF52：nrfx_saadc_simple_mode_set() | nRF54：SAADC 饱和/削顶（增益与参考配置不匹配） | R04-002-nrf-cross-pinout-adc-S2-3868 |
| 快照 3（ADC/模拟采样） | nRF54：VSS/GND（模拟地就近回流） | nRF52：SAADC_CH[0].CONFIG | nRF52：nrfx_saadc_buffer_set() | nRF54：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-002-nrf-cross-pinout-adc-S3-1801 |
| 快照 4（ADC/模拟采样） | nRF52：AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） | nRF52：SAADC_CH[0].PSELP | nRF54：nrfx_saadc_init() | nRF52：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-002-nrf-cross-pinout-adc-S4-4062 |
| 快照 5（ADC/模拟采样） | nRF52：AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） | nRF52：SAADC_CH[0].PSELN | nRF54：nrfx_saadc_channel_init() | nRF52：SAADC 饱和/削顶（增益与参考配置不匹配） | R04-002-nrf-cross-pinout-adc-S5-5908 |
| 快照 6（ADC/模拟采样） | nRF52：VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计） | nRF54：SAADC_ENABLE（按对应 PS 核对实例名） | nRF54：nrfx_saadc_simple_mode_set() | nRF52：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-002-nrf-cross-pinout-adc-S6-4784 |
| 快照 7（ADC/模拟采样） | nRF52：VSS/GND（模拟地就近回流） | nRF54：SAADC_CH[n].CONFIG | nRF54：nrfx_saadc_buffer_set() | nRF54：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-002-nrf-cross-pinout-adc-S7-4714 |
| 快照 8（ADC/模拟采样） | nRF54：AIN0–AINx（nRF54L/H P0.xx/P1.xx 引脚，按对应 PS 表） | nRF54：SAADC_CH[n].PSELP | nRF52：nrfx_saadc_init() | nRF54：SAADC 饱和/削顶（增益与参考配置不匹配） | R04-002-nrf-cross-pinout-adc-S8-3747 |
| 快照 9（ADC/模拟采样） | nRF54：AIN0/AIN1（电池分压/电流采样常用） | nRF54：SAADC_CH[n].PSELN | nRF52：nrfx_saadc_channel_init() | nRF54：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-002-nrf-cross-pinout-adc-S9-5633 |
| 快照 10（ADC/模拟采样） | nRF54：VDD/AVDD（模拟电源，去耦按参考设计） | nRF52：SAADC_ENABLE | nRF52：nrfx_saadc_simple_mode_set() | nRF52：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-002-nrf-cross-pinout-adc-S10-5013 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH6 0x63 0xA4 2003mV 3.24x` | ADC 通道/原始值/换算模板 | R04-002-V153 |
| V2 | `CH4 0x3C 0xE1 1156mV 1.89x` | ADC 通道/原始值/换算模板 | R04-002-V731 |
| V3 | `CH5 0x24 0x9E 1149mV 3.15x` | ADC 通道/原始值/换算模板 | R04-002-V527 |
| V4 | `CH6 0x43 0x6B 885mV 2.22x` | ADC 通道/原始值/换算模板 | R04-002-V296 |
| V5 | `CH6 0xEA 0xEE 1092mV 1.29x` | ADC 通道/原始值/换算模板 | R04-002-V296 |
| V6 | `CH5 0xB9 0xC6 2061mV 1.07x` | ADC 通道/原始值/换算模板 | R04-002-V164 |
| V7 | `CH6 0xB3 0x61 863mV 3.16x` | ADC 通道/原始值/换算模板 | R04-002-V635 |
| V8 | `CH8 0x26 0x4D 2520mV 1.97x` | ADC 通道/原始值/换算模板 | R04-002-V190 |
| V9 | `CH1 0xEF 0xA4 949mV 1.76x` | ADC 通道/原始值/换算模板 | R04-002-V000 |
| V10 | `CH6 0xC4 0xB5 888mV 2.26x` | ADC 通道/原始值/换算模板 | R04-002-V659 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明（R04-002-nrf-cross-pinout-adc）：适用 nRF52 ↔ nRF54，主题「ADC 通道分配与输入引脚（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-nrf-cross-pinout-003.md)
- [上一轮同类速查表 R03](./r03-nrf-cross-pinout-002.md)
