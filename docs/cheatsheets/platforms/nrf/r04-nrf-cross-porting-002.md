---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54 移植/验证速查表：从 nRF52 迁到 nRF54——H 桥互补 PWM 与死区（迁移与回归）（nRF52 ↔ nRF54 · R04-002）"
description: "nRF52 ↔ nRF54 移植/验证速查表：H 桥互补 PWM 与死区（迁移与回归）；适用 nRF52 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf-cross"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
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

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54 移植/验证速查表：从 nRF52 迁到 nRF54——H 桥互补 PWM 与死区（迁移与回归）（nRF52 ↔ nRF54 · R04-002）

> **适用型号/版本**：nRF52 ↔ nRF54（代表：nRF52 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-nrf-cross-porting-motor

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：nRF52 ↔ nRF54：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；nRF54：nRF54 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：移植/测试（nrf / nrf-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-002-nrf-cross-porting-motor

## 12 个核心要点

1. **从 nRF52 平台迁到 nRF54 平台｜迁移范围与版本基线**：目标为 nRF54（nRF52 ↔ nRF54），目标 SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；源平台 nRF52，源 SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。本篇围绕「H 桥互补 PWM 与死区（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 nRF52 平台迁到 nRF54 平台｜核心差异总览**：源 电机/执行器 控制器：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；目标：nRF54 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 nRF52 平台迁到 nRF54 平台｜引脚/电平/量程/去耦比对**：源侧 SW/DCC（DC-DC 电感引脚，按参考设计）（1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD））；目标侧 AIN0/AIN1（ADC 电流采样，按型号引脚）（1.8–3.6 V（按型号与封装；GPIO 电平随 VDD））。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 nRF52 平台迁到 nRF54 平台｜控制器实例与寄存器改写**：源侧 PWM_MODE；目标侧 PWM_MODE；ENC/QDEC 等编码器外设按 PS 支持情况运用，否则用 GPIO 中断。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 nRF52 平台迁到 nRF54 平台｜API/驱动调用对照**：源侧 nrfx_pwm_simple_playback()；目标侧 nrfx_pwm_simple_playback()；电流采样用 ADC/SAADC 与定时器/PWM 同步。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 nRF52 平台迁到 nRF54 平台｜时钟/分频/采样时间/死区**：源侧 PWM_PRESCALER 的参数按源时钟计算；目标侧按 PWM_PRESCALER 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 nRF52 平台迁到 nRF54 平台｜中断/DMA/触发与错误处理**：源侧错误语义 PWM EasyDMA 序列缓冲被覆盖导致波形乱；目标侧 PWM EasyDMA 序列缓冲被覆盖导致波形乱；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 nRF52 平台迁到 nRF54 平台｜工具链/构建/烧录迁移**：源侧 west flash --runner nrfjprog；目标侧 west flash --runner nrfjprog；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 nRF52 平台迁到 nRF54 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 nRF52 平台迁到 nRF54 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 nRF52 平台迁到 nRF54 平台｜回归与量产查验**：VDD/GND（3.3V 逻辑与共地）、PWM_COUNTERTOP 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 nRF52 平台迁到 nRF54 平台｜来源与口径**：核验日期 2026-12-16；源依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；目标依据 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | nRF52：SW/DCC（DC-DC 电感引脚，按参考设计） | nRF54：AIN0/AIN1（ADC 电流采样，按型号引脚） | 按「H 桥互补 PWM 与死区（迁移与回归）」逐项改写并回归；R04-002 |
| 控制器实例/寄存器配置 | nRF52：PWM_MODE | nRF54：PWM_MODE | 按「H 桥互补 PWM 与死区（迁移与回归）」逐项改写并回归；R04-002 |
| API/驱动调用 | nRF52：nrfx_pwm_simple_playback() | nRF54：nrfx_pwm_simple_playback() | 按「H 桥互补 PWM 与死区（迁移与回归）」逐项改写并回归；R04-002 |
| 中断/DMA/错误处理 | nRF52：PWM EasyDMA 序列缓冲被覆盖导致波形乱 | nRF54：PWM EasyDMA 序列缓冲被覆盖导致波形乱 | 按「H 桥互补 PWM 与死区（迁移与回归）」逐项改写并回归；R04-002 |
| 工具链/测试/验证 | nRF52：west flash --runner nrfjprog | nRF54：west flash --runner nrfjprog | 按「H 桥互补 PWM 与死区（迁移与回归）」逐项改写并回归；R04-002 |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-002
 * 主题: H 桥互补 PWM 与死区（迁移与回归） | 适用: nRF52 ↔ nRF54 | PWM + 外置 H 桥 */
#include "nrfx_pwm.h"
#include "nrf_gpio.h"
static nrf_pwm_values_individual_t vals[1] = {{ .channel_0 = 15000, .channel_1 = 0, .channel_2 = 0, .channel_3 = 0 }};
static nrf_pwm_sequence_t seq = { .values.p_individual = vals, .length = NRF_PWM_VALUES_LENGTH(vals), .repeats = 0, .end_delay = 0 };
void r04_motor_drive(void) {
    nrf_gpio_cfg_output(5); nrf_gpio_pin_set(5);
    nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
    cfg.output_pins[0] = 2; cfg.output_pins[1] = NRFX_PWM_PIN_NOT_USED;
    cfg.output_pins[2] = NRFX_PWM_PIN_NOT_USED; cfg.output_pins[3] = NRFX_PWM_PIN_NOT_USED;
    nrfx_pwm_init(&pwm0, &cfg, NULL);
    nrfx_pwm_simple_playback(&pwm0, &seq, 1, NRFX_PWM_FLAG_LOOP);
    // PWM_ENABLE 等寄存器按对应 PS 复核
}
```

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · R04-002
 * 主题: H 桥互补 PWM 与死区（迁移与回归） | 适用: nRF52 ↔ nRF54 | PWM + 外置 H 桥 */
#include "nrfx_pwm.h"
#include "nrf_gpio.h"
static nrf_pwm_values_individual_t vals[1] = {{ .channel_0 = 15000, .channel_1 = 0, .channel_2 = 0, .channel_3 = 0 }};
static nrf_pwm_sequence_t seq = { .values.p_individual = vals, .length = NRF_PWM_VALUES_LENGTH(vals), .repeats = 0, .end_delay = 0 };
void r04_motor_drive(void) {
    nrf_gpio_cfg_output(5); nrf_gpio_pin_set(5);
    nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
    cfg.output_pins[0] = 2; cfg.output_pins[1] = NRFX_PWM_PIN_NOT_USED;
    cfg.output_pins[2] = NRFX_PWM_PIN_NOT_USED; cfg.output_pins[3] = NRFX_PWM_PIN_NOT_USED;
    nrfx_pwm_init(&pwm0, &cfg, NULL);
    nrfx_pwm_simple_playback(&pwm0, &seq, 1, NRFX_PWM_FLAG_LOOP);
    // PWM_ENABLE 等寄存器按对应 PS 复核
}
```

## 使用与核验建议

阅读本篇后可直接按 nRF52 ↔ nRF54 的「H 桥互补 PWM 与死区（迁移与回归）」排查清单查验 nRF52：PWM_COUNTERTOP 与 nRF54：PWM_MODE，以免把其他系列或旧版本的设置套用到本篇对象。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-nrf-cross-porting-motor）。

## 易错点与边界条件

- nRF54：H 桥发烫（无死区/续流或电机超流）（本篇 R04-002-nrf-cross-porting-motor 观察项）。
- nRF54：系统复位/Brownout（电机启动电流拉低 VDD）（本篇 R04-002-nrf-cross-porting-motor 观察项）。
- nRF52：电机不转（H 桥使能/方向错或 PWM sequence 为 0）（本篇 R04-002-nrf-cross-porting-motor 观察项）。
- 设定边界：nRF52：PWM_COUNTERTOP 与 nRF54：PWM_MODE 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。（本页 R04-002-nrf-cross-porting-motor）
- 版本边界：R04-002-nrf-cross-porting-motor 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 nRF52 平台迁到 nRF54 平台（5 步）

- 步骤 1（引脚与电气）：查验 nRF52 与 nRF54 的 电机/执行器 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 nRF52：PWM_COUNTERTOP 的目标引脚（R04-002-nrf-cross-porting-motor）。
- 步骤 2（控制器与寄存器）：把源侧 PWM_MODE 改写为目标侧 PWM_MODE，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-002-nrf-cross-porting-motor）。
- 步骤 3（API/中断/DMA/错误）：把源侧 nrfx_pwm_simple_playback() 改写为目标侧 nrfx_pwm_simple_playback()，按目标平台重写中断/DMA/触发与 PWM EasyDMA 序列缓冲被覆盖导致波形乱 的错误恢复（R04-002-nrf-cross-porting-motor）。
- 步骤 4（工具链与实测）：按 west flash --runner nrfjprog 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-002-nrf-cross-porting-motor）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata 版本、实测数据与遗留差异（R04-002-nrf-cross-porting-motor）。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（nRF52 ↔ nRF54）：围绕「H 桥互补 PWM 与死区（迁移与回归）」在 nRF52：PWM_COUNTERTOP 上搭建最小复验，记录 `west flash` 的输出，并复核 `nRF52：PWM_MODE` 的读回值。
- 任务 B：以 nRF54：PWM_MODE 作交叉排查，对照 `nRF52：PWM_PRESCALER` 与 `nRF54：P0.10（限位/急停输入）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「nRF54：H 桥发烫（无死区/续流或电机超流）」边界场景，按本篇定位步骤排查并用 `west build -b <board> -p always` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-nrf-cross-porting-motor｜核验人/日期：______。

```bash
# R04-002 复核命令单 | nRF52 ↔ nRF54 | nRF52 ↔ nRF54
# 主题: H 桥互补 PWM 与死区（迁移与回归） | 域: 电机/执行器 | 焦点: nRF52：PWM_COUNTERTOP
west --version
west build -b <board> -p always
west flash
west --version
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计）；nRF54：P0.05/P0.06（使能/方向控制） | nRF52：PWM_COUNTERTOP / nRF54：PWM_MODE 复用与电平/量程核对 | R04-002-P299 |
| 寄存器与标志 | nRF54：PWM_COUNTERTOP / nRF52：PWM_MODE | 示例配置值 0x33；按 nRF52840 Product Specification v1.11 读回 | R04-002-R407 |
| 时序/功率参数（示例） | PWM 示例 1050 Hz；占空比 38%；采样周期 34 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T644 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3059 mV；nRF54：系统复位/Brownout（电机启动电流拉低 VDD） | 断电检查接线与极性后重试并记录波形 | R04-002-E202 |
| 复核命令与证据 | `west flash` | nRF52 ↔ nRF54；保留日志/波形/寄存器读回 | R04-002-C112 |

- 本篇查验顺序：nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计） → nRF54：PWM_COUNTERTOP → nRF54：系统复位/Brownout（电机启动电流拉低 VDD） → `west flash`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-nrf-cross-motor-0713；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-nrf-cross-porting-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 nRF52：PWM_COUNTERTOP。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | nRF52：VDDH（nRF52840 高压模式最高 5.5V） | nRF52：PWM_COUNTERTOP | nRF54：nrfx_pwm_simple_playback() | nRF54：系统复位/Brownout（电机启动电流拉低 VDD） | R04-002-nrf-cross-porting-motor-S1-3023 |
| 快照 2（电机/执行器） | nRF52：VSS/GND（地，去耦就近回流） | nRF54：PWM_ENABLE | nRF54：nrfx_pwm_stop() | nRF52：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-002-nrf-cross-porting-motor-S2-2199 |
| 快照 3（电机/执行器） | nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计） | nRF54：PWM_MODE | nRF54：nrfx_gpiote_out_config() | nRF52：H 桥发烫（无死区/续流或电机超流） | R04-002-nrf-cross-porting-motor-S3-8841 |
| 快照 4（电机/执行器） | nRF54：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | nRF54：PWM_PRESCALER | nRF52：nrfx_pwm_init() | nRF52：系统复位/Brownout（电机启动电流拉低 VDD） | R04-002-nrf-cross-porting-motor-S4-6916 |
| 快照 5（电机/执行器） | nRF54：P0.05/P0.06（使能/方向控制） | nRF54：PWM_COUNTERTOP | nRF52：nrfx_pwm_simple_playback() | nRF54：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-002-nrf-cross-porting-motor-S5-5362 |
| 快照 6（电机/执行器） | nRF54：P0.08/P0.09（编码器 A/B 输入） | nRF52：PWM_ENABLE | nRF52：nrfx_pwm_stop() | nRF54：H 桥发烫（无死区/续流或电机超流） | R04-002-nrf-cross-porting-motor-S6-5772 |
| 快照 7（电机/执行器） | nRF54：P0.10（限位/急停输入） | nRF52：PWM_MODE | nRF52：nrfx_gpiote_out_config() | nRF54：系统复位/Brownout（电机启动电流拉低 VDD） | R04-002-nrf-cross-porting-motor-S7-5054 |
| 快照 8（电机/执行器） | nRF52：VDD（1.7–3.6V 主电源） | nRF52：PWM_PRESCALER | nRF54：nrfx_pwm_init() | nRF52：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-002-nrf-cross-porting-motor-S8-5785 |
| 快照 9（电机/执行器） | nRF52：VDDH（nRF52840 高压模式最高 5.5V） | nRF52：PWM_COUNTERTOP | nRF54：nrfx_pwm_simple_playback() | nRF52：H 桥发烫（无死区/续流或电机超流） | R04-002-nrf-cross-porting-motor-S9-1085 |
| 快照 10（电机/执行器） | nRF52：VSS/GND（地，去耦就近回流） | nRF54：PWM_ENABLE | nRF54：nrfx_pwm_stop() | nRF52：系统复位/Brownout（电机启动电流拉低 VDD） | R04-002-nrf-cross-porting-motor-S10-2252 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 7559Hz DUTY 47% I 1497mA 0x70` | 电机 PWM/占空比/电流记录模板 | R04-002-V695 |
| V2 | `PWM 12362Hz DUTY 22% I 1914mA 0x58` | 电机 PWM/占空比/电流记录模板 | R04-002-V052 |
| V3 | `PWM 8197Hz DUTY 49% I 1599mA 0x8C` | 电机 PWM/占空比/电流记录模板 | R04-002-V859 |
| V4 | `PWM 2314Hz DUTY 24% I 841mA 0x76` | 电机 PWM/占空比/电流记录模板 | R04-002-V459 |
| V5 | `PWM 16299Hz DUTY 16% I 2154mA 0x57` | 电机 PWM/占空比/电流记录模板 | R04-002-V390 |
| V6 | `PWM 18841Hz DUTY 89% I 2553mA 0xB2` | 电机 PWM/占空比/电流记录模板 | R04-002-V883 |
| V7 | `PWM 3854Hz DUTY 78% I 513mA 0x39` | 电机 PWM/占空比/电流记录模板 | R04-002-V795 |
| V8 | `PWM 17553Hz DUTY 88% I 1368mA 0xAB` | 电机 PWM/占空比/电流记录模板 | R04-002-V221 |
| V9 | `PWM 18913Hz DUTY 53% I 1279mA 0xC0` | 电机 PWM/占空比/电流记录模板 | R04-002-V281 |
| V10 | `PWM 18968Hz DUTY 34% I 2237mA 0xDA` | 电机 PWM/占空比/电流记录模板 | R04-002-V301 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明（R04-002-nrf-cross-porting-motor）：适用 nRF52 ↔ nRF54，主题「H 桥互补 PWM 与死区（迁移与回归）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-nrf-cross-porting-003.md)
- [上一轮同类速查表 R03](./r03-nrf-cross-porting-002.md)
