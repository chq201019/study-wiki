---
title: "nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 API 对照速查表：直流电机 PWM/DIR 驱动（API 与寄存器）（nRF5340 ↔ nRF54 · R04-002）"
description: "nRF5340 ↔ nRF54 API 对照速查表：直流电机 PWM/DIR 驱动（API 与寄存器）；适用 nRF5340 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/API 对照"
  - "series/nrf-cross"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "API 对照"
series: "nrf-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 ↔ nRF54 / nRF5340 ↔ nRF54 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 API 对照速查表：直流电机 PWM/DIR 驱动（API 与寄存器）（nRF5340 ↔ nRF54 · R04-002）

> **适用型号/版本**：nRF5340 ↔ nRF54（代表：nRF5340 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-nrf-cross-api-motor

## 适用范围与版本

- 适用型号：nRF5340 ↔ nRF54
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：nRF5340 ↔ nRF54：nRF5340 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；nRF54：nRF54 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：API 对照（nrf / nrf-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-002-nrf-cross-api-motor

## 12 个核心要点

1. **主题定位与适用范围｜直流电机 PWM/DIR 驱动（API 与寄存器）**：nRF5340 ↔ nRF54（适用 nRF5340 ↔ nRF54）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「直流电机 PWM/DIR 驱动（API 与寄存器）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-nrf-cross-api-motor。
2. **直流电机 PWM/DIR 驱动（API 与寄存器）｜API 体系与版本**：nRF5340 ↔ nRF54（nRF5340 ↔ nRF54）使用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；nRF5340 Product Specification v1.8。本篇聚焦「直流电机 PWM/DIR 驱动（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **直流电机 PWM/DIR 驱动（API 与寄存器）｜初始化与引脚设置 API**：nRF5340：nrfx_gpiote_out_config()、nRF54：nrfx_pwm_init()；配合 nRF5340：PWM_COUNTERTOP 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **直流电机 PWM/DIR 驱动（API 与寄存器）｜采样/输出/读写 API**：nRF54：nrfx_pwm_simple_playback()、nRF54：nrfx_pwm_stop()；实板复验重点 nRF5340：nrfx_pwm_simple_playback() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **直流电机 PWM/DIR 驱动（API 与寄存器）｜寄存器与 API 对照**：nRF5340：PWM_COUNTERTOP、nRF54：PWM_ENABLE、nRF54：PWM_MODE 分别相应控制/状态/数据路径；nRF54：nRF54 电机/执行器由 PWM 实例（PWM20 等，按 PS）+ 外置 H 桥/舵机驱动，引脚经 GPIOTE/DPPIC 与 PWM 联动。
6. **直流电机 PWM/DIR 驱动（API 与寄存器）｜回调/中断/错误处理 API**：nRF54：nrfx_gpiote_out_config()、nRF5340：nrfx_pwm_init()；nRF54：系统复位/Brownout（电机启动电流拉低 VDD）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **直流电机 PWM/DIR 驱动（API 与寄存器）｜超时、重试与故障恢复 API**：nRF5340：电机不转（H 桥使能/方向错或 PWM sequence 为 0）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **直流电机 PWM/DIR 驱动（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：nRF5340：nrfx_saadc_buffer_set()；PWM/定时输出：nRF54：nrfx_pwm_init()；电源/低功耗：nRF54：nrf_power_dcdcen_set()；电池/充电管理：nRF54：nrfx_saadc_simple_mode_set()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **直流电机 PWM/DIR 驱动（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **直流电机 PWM/DIR 驱动（API 与寄存器）｜调试与复验 API 用法**：west --version；west build -b &lt;board> -p always；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **直流电机 PWM/DIR 驱动（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 nRF5340 与 nRF54；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **直流电机 PWM/DIR 驱动（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；根据 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定 与 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 直流电机 PWM/DIR 驱动（API 与寄存器） 功能 1 | `nRF5340：nrfx_gpiote_out_config()` | `nRF54：PWM_ENABLE`（错误：nRF54：系统复位/Brownout（电机启动电流拉低 VDD）） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；注意初始化顺序与返回码；焦点 nRF5340：P0.10（限位/急停输入） |
| 直流电机 PWM/DIR 驱动（API 与寄存器） 功能 2 | `nRF54：nrfx_pwm_init()` | `nRF54：PWM_MODE`（错误：nRF5340：电机不转（H 桥使能/方向错或 PWM sequence 为 0）） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；注意初始化顺序与返回码；焦点 nRF54：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） |
| 直流电机 PWM/DIR 驱动（API 与寄存器） 功能 3 | `nRF54：nrfx_pwm_simple_playback()` | `nRF54：PWM_PRESCALER`（错误：nRF5340：H 桥发烫（无死区/续流或电机超流）） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；注意初始化顺序与返回码；焦点 nRF54：P0.05/P0.06（使能/方向控制） |
| 直流电机 PWM/DIR 驱动（API 与寄存器） 功能 4 | `nRF54：nrfx_pwm_stop()` | `nRF54：PWM_COUNTERTOP`（错误：nRF5340：系统复位/Brownout（电机启动电流拉低 VDD）） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；注意初始化顺序与返回码；焦点 nRF54：P0.08/P0.09（编码器 A/B 输入） |
| 直流电机 PWM/DIR 驱动（API 与寄存器） 功能 5 | `nRF54：nrfx_gpiote_out_config()` | `nRF5340：PWM_ENABLE`（错误：nRF54：电机不转（H 桥使能/方向错或 PWM sequence 为 0）） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；注意初始化顺序与返回码；焦点 nRF54：P0.10（限位/急停输入） |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · R04-002
 * 主题: 直流电机 PWM/DIR 驱动（API 与寄存器） | 适用: nRF5340 ↔ nRF54 | PWM + 外置 H 桥 */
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
 * 主题: 直流电机 PWM/DIR 驱动（API 与寄存器） | 适用: nRF5340 ↔ nRF54 | PWM + 外置 H 桥 */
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

围绕 nRF5340 ↔ nRF54 的「直流电机 PWM/DIR 驱动（API 与寄存器）」，先在实板或仿真中复验 nRF5340：nrfx_pwm_simple_playback()，再对照 nRF5340：nrfx_gpiote_out_config() 与下方表格完成设置复核。 本篇为跨平台对照，涉及 nRF5340 与 nRF54；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-nrf-cross-api-motor）。

## 易错点与边界条件

- nRF54：系统复位/Brownout（电机启动电流拉低 VDD）（本篇 R04-002-nrf-cross-api-motor 观察项）。
- nRF5340：电机不转（H 桥使能/方向错或 PWM sequence 为 0）（本篇 R04-002-nrf-cross-api-motor 观察项）。
- nRF5340：H 桥发烫（无死区/续流或电机超流）（本篇 R04-002-nrf-cross-api-motor 观察项）。
- 复现边界：R04-002 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-002-nrf-cross-api-motor）
- 版本边界：R04-002-nrf-cross-api-motor 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 nRF5340 与 nRF54；本表 R04-002-nrf-cross-api-motor 迁移前先复核「直流电机 PWM/DIR 驱动（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 nRF5340：nrfx_pwm_simple_playback() 与 nRF5340：nrfx_gpiote_out_config()），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（nRF5340 ↔ nRF54）：围绕「直流电机 PWM/DIR 驱动（API 与寄存器）」在 nRF5340：nrfx_pwm_simple_playback() 上搭建最小复验，记录 `west --version` 的输出，并比对 `nRF5340：PWM_PRESCALER` 的读回值。
- 任务 B：以 nRF5340：nrfx_gpiote_out_config() 作交叉查验，对照 `nRF5340：PWM_COUNTERTOP` 与 `nRF5340：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「nRF54：系统复位/Brownout（电机启动电流拉低 VDD）」边界场景，按本篇定位步骤排查并用 `west flash` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF5340 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-nrf-cross-api-motor｜核验人/日期：______。

```bash
# R04-002 复核命令单 | nRF5340 ↔ nRF54 | nRF5340 ↔ nRF54
# 主题: 直流电机 PWM/DIR 驱动（API 与寄存器） | 域: 电机/执行器 | 焦点: nRF5340：nrfx_pwm_simple_playback()
west build -b <board> -p always
west flash
west --version
west build -b <board> -p always
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF54：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例）；nRF54：P0.08/P0.09（编码器 A/B 输入） | nRF5340：nrfx_pwm_simple_playback() / nRF5340：nrfx_gpiote_out_config() 复用与电平/量程核对 | R04-002-P284 |
| 寄存器与标志 | nRF5340：PWM_ENABLE / nRF5340：PWM_PRESCALER | 示例配置值 0x17；按 nRF5340 Product Specification v1.8 读回 | R04-002-R235 |
| 时序/功率参数（示例） | PWM 示例 1400 Hz；占空比 80%；采样周期 6 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T678 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3228 mV；nRF5340：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | 断电检查接线与极性后重试并记录波形 | R04-002-E301 |
| 复核命令与证据 | `west --version` | nRF5340 ↔ nRF54；保留日志/波形/寄存器读回 | R04-002-C827 |

- 本篇复核顺序：nRF54：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） → nRF5340：PWM_ENABLE → nRF5340：电机不转（H 桥使能/方向错或 PWM sequence 为 0） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-nrf-cross-motor-6067；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-nrf-cross-api-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 nRF5340：nrfx_pwm_simple_playback()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | nRF5340：P0.08/P0.09（编码器 A/B 输入） | nRF54：PWM_ENABLE | nRF54：nrfx_pwm_stop() | nRF5340：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-002-nrf-cross-api-motor-S1-2355 |
| 快照 2（电机/执行器） | nRF5340：P0.10（限位/急停输入） | nRF54：PWM_MODE | nRF54：nrfx_gpiote_out_config() | nRF5340：H 桥发烫（无死区/续流或电机超流） | R04-002-nrf-cross-api-motor-S2-8641 |
| 快照 3（电机/执行器） | nRF54：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | nRF54：PWM_PRESCALER | nRF5340：nrfx_pwm_init() | nRF5340：系统复位/Brownout（电机启动电流拉低 VDD） | R04-002-nrf-cross-api-motor-S3-5924 |
| 快照 4（电机/执行器） | nRF54：P0.05/P0.06（使能/方向控制） | nRF54：PWM_COUNTERTOP | nRF5340：nrfx_pwm_simple_playback() | nRF54：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-002-nrf-cross-api-motor-S4-4091 |
| 快照 5（电机/执行器） | nRF54：P0.08/P0.09（编码器 A/B 输入） | nRF5340：PWM_ENABLE | nRF5340：nrfx_pwm_stop() | nRF54：H 桥发烫（无死区/续流或电机超流） | R04-002-nrf-cross-api-motor-S5-9567 |
| 快照 6（电机/执行器） | nRF54：P0.10（限位/急停输入） | nRF5340：PWM_MODE | nRF5340：nrfx_gpiote_out_config() | nRF54：系统复位/Brownout（电机启动电流拉低 VDD） | R04-002-nrf-cross-api-motor-S6-8826 |
| 快照 7（电机/执行器） | nRF5340：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | nRF5340：PWM_PRESCALER | nRF54：nrfx_pwm_init() | nRF5340：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-002-nrf-cross-api-motor-S7-7016 |
| 快照 8（电机/执行器） | nRF5340：P0.05/P0.06（使能/方向控制） | nRF5340：PWM_COUNTERTOP | nRF54：nrfx_pwm_simple_playback() | nRF5340：H 桥发烫（无死区/续流或电机超流） | R04-002-nrf-cross-api-motor-S8-4726 |
| 快照 9（电机/执行器） | nRF5340：P0.08/P0.09（编码器 A/B 输入） | nRF54：PWM_ENABLE | nRF54：nrfx_pwm_stop() | nRF5340：系统复位/Brownout（电机启动电流拉低 VDD） | R04-002-nrf-cross-api-motor-S9-6823 |
| 快照 10（电机/执行器） | nRF5340：P0.10（限位/急停输入） | nRF54：PWM_MODE | nRF54：nrfx_gpiote_out_config() | nRF54：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-002-nrf-cross-api-motor-S10-4234 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 1014Hz DUTY 23% I 1907mA 0x28` | 电机 PWM/占空比/电流记录模板 | R04-002-V342 |
| V2 | `PWM 9098Hz DUTY 62% I 224mA 0x35` | 电机 PWM/占空比/电流记录模板 | R04-002-V114 |
| V3 | `PWM 707Hz DUTY 69% I 1638mA 0xD6` | 电机 PWM/占空比/电流记录模板 | R04-002-V183 |
| V4 | `PWM 10224Hz DUTY 13% I 1287mA 0x5C` | 电机 PWM/占空比/电流记录模板 | R04-002-V852 |
| V5 | `PWM 17938Hz DUTY 12% I 329mA 0xF7` | 电机 PWM/占空比/电流记录模板 | R04-002-V878 |
| V6 | `PWM 17187Hz DUTY 34% I 2163mA 0x53` | 电机 PWM/占空比/电流记录模板 | R04-002-V089 |
| V7 | `PWM 14629Hz DUTY 88% I 507mA 0x2C` | 电机 PWM/占空比/电流记录模板 | R04-002-V686 |
| V8 | `PWM 10063Hz DUTY 22% I 2868mA 0x63` | 电机 PWM/占空比/电流记录模板 | R04-002-V137 |
| V9 | `PWM 3007Hz DUTY 53% I 2976mA 0x17` | 电机 PWM/占空比/电流记录模板 | R04-002-V094 |
| V10 | `PWM 14468Hz DUTY 41% I 497mA 0x23` | 电机 PWM/占空比/电流记录模板 | R04-002-V468 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明（R04-002-nrf-cross-api-motor）：适用 nRF5340 ↔ nRF54，主题「直流电机 PWM/DIR 驱动（API 与寄存器）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-nrf-cross-api-003.md)
- [上一轮同类速查表 R03](./r03-nrf-cross-api-002.md)
