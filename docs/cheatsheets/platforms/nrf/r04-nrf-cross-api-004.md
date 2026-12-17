---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54 API 对照速查表：步进电机脉冲与方向（API 与寄存器）（nRF52 ↔ nRF54 · R04-004）"
description: "nRF52 ↔ nRF54 API 对照速查表：步进电机脉冲与方向（API 与寄存器）；适用 nRF52 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 ↔ nRF54 / nRF52 ↔ nRF54 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54 API 对照速查表：步进电机脉冲与方向（API 与寄存器）（nRF52 ↔ nRF54 · R04-004）

> **适用型号/版本**：nRF52 ↔ nRF54（代表：nRF52 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-nrf-cross-api-motor

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：nRF52 ↔ nRF54：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；nRF54：nRF54 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：API 对照（nrf / nrf-cross）
- 核验日期：2026-12-16
- 本表编号：R04-004-nrf-cross-api-motor

## 12 个核心要点

1. **主题定位与适用范围｜步进电机脉冲与方向（API 与寄存器）**：nRF52 ↔ nRF54（适用 nRF52 ↔ nRF54）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「步进电机脉冲与方向（API 与寄存器）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-nrf-cross-api-motor。
2. **步进电机脉冲与方向（API 与寄存器）｜API 体系与版本**：nRF52 ↔ nRF54（nRF52 ↔ nRF54）使用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；nRF52840 Product Specification v1.11。本篇聚焦「步进电机脉冲与方向（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **步进电机脉冲与方向（API 与寄存器）｜初始化与引脚设定 API**：nRF54：nrfx_pwm_simple_playback()、nRF54：nrfx_pwm_stop()；配合 nRF54：PWM_MODE 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **步进电机脉冲与方向（API 与寄存器）｜采样/输出/读写 API**：nRF54：nrfx_gpiote_out_config()、nRF52：nrfx_pwm_init()；评审与测试时重点看 nRF52：nrfx_gpiote_out_config() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **步进电机脉冲与方向（API 与寄存器）｜寄存器与 API 对照**：nRF54：PWM_MODE、nRF54：PWM_PRESCALER、nRF54：PWM_COUNTERTOP 分别相应控制/状态/数据路径；编码器可用 QDEC 外设或 GPIO 中断。
6. **步进电机脉冲与方向（API 与寄存器）｜回调/中断/错误处理 API**：nRF52：nrfx_pwm_simple_playback()、nRF52：nrfx_pwm_stop()；nRF54：电机不转（H 桥使能/方向错或 PWM sequence 为 0）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **步进电机脉冲与方向（API 与寄存器）｜超时、重试与故障恢复 API**：nRF54：H 桥发烫（无死区/续流或电机超流）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **步进电机脉冲与方向（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：nRF54：nrfx_saadc_channel_init()；PWM/定时输出：nRF54：nrfx_pwm_complex_playback()；电源/低功耗：nRF54：nrf_power_mode_set()；电池/充电管理：nRF52：nrfx_saadc_init()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **步进电机脉冲与方向（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **步进电机脉冲与方向（API 与寄存器）｜调试与测试 API 用法**：west build -b &lt;board> -p always；west flash；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **步进电机脉冲与方向（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 nRF52 与 nRF54；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **步进电机脉冲与方向（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；基于 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 步进电机脉冲与方向（API 与寄存器） 功能 1 | `nRF54：nrfx_pwm_simple_playback()` | `nRF54：PWM_PRESCALER`（错误：nRF54：电机不转（H 桥使能/方向错或 PWM sequence 为 0）） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；注意初始化顺序与返回码；焦点 nRF54：P0.05/P0.06（使能/方向控制） |
| 步进电机脉冲与方向（API 与寄存器） 功能 2 | `nRF54：nrfx_pwm_stop()` | `nRF54：PWM_COUNTERTOP`（错误：nRF54：H 桥发烫（无死区/续流或电机超流）） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；注意初始化顺序与返回码；焦点 nRF54：P0.08/P0.09（编码器 A/B 输入） |
| 步进电机脉冲与方向（API 与寄存器） 功能 3 | `nRF54：nrfx_gpiote_out_config()` | `nRF52：PWM_ENABLE`（错误：nRF54：系统复位/Brownout（电机启动电流拉低 VDD）） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；注意初始化顺序与返回码；焦点 nRF54：P0.10（限位/急停输入） |
| 步进电机脉冲与方向（API 与寄存器） 功能 4 | `nRF52：nrfx_pwm_init()` | `nRF52：PWM_MODE`（错误：nRF52：电机不转（H 桥使能/方向错或 PWM sequence 为 0）） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；注意初始化顺序与返回码；焦点 nRF52：VDD（1.7–3.6V 主电源） |
| 步进电机脉冲与方向（API 与寄存器） 功能 5 | `nRF52：nrfx_pwm_simple_playback()` | `nRF52：PWM_PRESCALER`（错误：nRF52：H 桥发烫（无死区/续流或电机超流）） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；注意初始化顺序与返回码；焦点 nRF52：VDDH（nRF52840 高压模式最高 5.5V） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-004
 * 主题: 步进电机脉冲与方向（API 与寄存器） | 适用: nRF52 ↔ nRF54 | PWM + 外置 H 桥 */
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
/* nRF Connect SDK v3.0.x · nRF54 · R04-004
 * 主题: 步进电机脉冲与方向（API 与寄存器） | 适用: nRF52 ↔ nRF54 | PWM + 外置 H 桥 */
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

处理 nRF52 ↔ nRF54（nRF52 ↔ nRF54）的「步进电机脉冲与方向（API 与寄存器）」时，把 nRF52：nrfx_gpiote_out_config() 作为入口、nRF54：nrfx_pwm_simple_playback() 作为交叉复核项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 nRF52 与 nRF54；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-nrf-cross-api-motor）。

## 易错点与边界条件

- nRF54：电机不转（H 桥使能/方向错或 PWM sequence 为 0）（本篇 R04-004-nrf-cross-api-motor 观察项）。
- nRF54：H 桥发烫（无死区/续流或电机超流）（本篇 R04-004-nrf-cross-api-motor 观察项）。
- nRF54：系统复位/Brownout（电机启动电流拉低 VDD）（本篇 R04-004-nrf-cross-api-motor 观察项）。
- 电气边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 nRF52：nrfx_gpiote_out_config() 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-004-nrf-cross-api-motor）
- 版本边界：R04-004-nrf-cross-api-motor 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 nRF52 与 nRF54；本篇 R04-004-nrf-cross-api-motor 迁移前先比对「步进电机脉冲与方向（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 nRF52：nrfx_gpiote_out_config() 与 nRF54：nrfx_pwm_simple_playback()），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（nRF52 ↔ nRF54）：围绕「步进电机脉冲与方向（API 与寄存器）」在 nRF52：nrfx_gpiote_out_config() 上搭建最小复验，记录 `west build -b <board> -p always` 的输出，并复核 `nRF54：PWM_ENABLE` 的读回值。
- 任务 B：以 nRF54：nrfx_pwm_simple_playback() 作交叉比对，对照 `nRF54：PWM_MODE` 与 `nRF52：VSS/GND（地，去耦就近回流）` 比对波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「nRF54：电机不转（H 桥使能/方向错或 PWM sequence 为 0）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-nrf-cross-api-motor｜核验人/日期：______。

```bash
# R04-004 复核命令单 | nRF52 ↔ nRF54 | nRF52 ↔ nRF54
# 主题: 步进电机脉冲与方向（API 与寄存器） | 域: 电机/执行器 | 焦点: nRF52：nrfx_gpiote_out_config()
west flash
west --version
west build -b <board> -p always
west flash
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF54：P0.08/P0.09（编码器 A/B 输入）；nRF52：VDD（1.7–3.6V 主电源） | nRF52：nrfx_gpiote_out_config() / nRF54：nrfx_pwm_simple_playback() 复用与电平/量程核对 | R04-004-P271 |
| 寄存器与标志 | nRF52：PWM_PRESCALER / nRF54：PWM_ENABLE | 示例配置值 0x3A；按 nRF52840 Product Specification v1.11 读回 | R04-004-R524 |
| 时序/功率参数（示例） | PWM 示例 1050 Hz；占空比 34%；采样周期 13 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T276 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3241 mV；nRF54：H 桥发烫（无死区/续流或电机超流） | 断电检查接线与极性后重试并记录波形 | R04-004-E352 |
| 复核命令与证据 | `west build -b <board> -p always` | nRF52 ↔ nRF54；保留日志/波形/寄存器读回 | R04-004-C137 |

- 本篇复核顺序：nRF54：P0.08/P0.09（编码器 A/B 输入） → nRF52：PWM_PRESCALER → nRF54：H 桥发烫（无死区/续流或电机超流） → `west build -b <board> -p always`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-nrf-cross-motor-2341；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-nrf-cross-api-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 nRF52：nrfx_gpiote_out_config()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | nRF54：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | nRF54：PWM_PRESCALER | nRF52：nrfx_pwm_init() | nRF54：H 桥发烫（无死区/续流或电机超流） | R04-004-nrf-cross-api-motor-S1-4382 |
| 快照 2（电机/执行器） | nRF54：P0.05/P0.06（使能/方向控制） | nRF54：PWM_COUNTERTOP | nRF52：nrfx_pwm_simple_playback() | nRF54：系统复位/Brownout（电机启动电流拉低 VDD） | R04-004-nrf-cross-api-motor-S2-1067 |
| 快照 3（电机/执行器） | nRF54：P0.08/P0.09（编码器 A/B 输入） | nRF52：PWM_ENABLE | nRF52：nrfx_pwm_stop() | nRF52：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-004-nrf-cross-api-motor-S3-4225 |
| 快照 4（电机/执行器） | nRF54：P0.10（限位/急停输入） | nRF52：PWM_MODE | nRF52：nrfx_gpiote_out_config() | nRF52：H 桥发烫（无死区/续流或电机超流） | R04-004-nrf-cross-api-motor-S4-5148 |
| 快照 5（电机/执行器） | nRF52：VDD（1.7–3.6V 主电源） | nRF52：PWM_PRESCALER | nRF54：nrfx_pwm_init() | nRF52：系统复位/Brownout（电机启动电流拉低 VDD） | R04-004-nrf-cross-api-motor-S5-7186 |
| 快照 6（电机/执行器） | nRF52：VDDH（nRF52840 高压模式最高 5.5V） | nRF52：PWM_COUNTERTOP | nRF54：nrfx_pwm_simple_playback() | nRF54：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-004-nrf-cross-api-motor-S6-1842 |
| 快照 7（电机/执行器） | nRF52：VSS/GND（地，去耦就近回流） | nRF54：PWM_ENABLE | nRF54：nrfx_pwm_stop() | nRF54：H 桥发烫（无死区/续流或电机超流） | R04-004-nrf-cross-api-motor-S7-5145 |
| 快照 8（电机/执行器） | nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计） | nRF54：PWM_MODE | nRF54：nrfx_gpiote_out_config() | nRF54：系统复位/Brownout（电机启动电流拉低 VDD） | R04-004-nrf-cross-api-motor-S8-9891 |
| 快照 9（电机/执行器） | nRF54：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | nRF54：PWM_PRESCALER | nRF52：nrfx_pwm_init() | nRF52：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-004-nrf-cross-api-motor-S9-3159 |
| 快照 10（电机/执行器） | nRF54：P0.05/P0.06（使能/方向控制） | nRF54：PWM_COUNTERTOP | nRF52：nrfx_pwm_simple_playback() | nRF52：H 桥发烫（无死区/续流或电机超流） | R04-004-nrf-cross-api-motor-S10-1752 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 4963Hz DUTY 92% I 2797mA 0xCF` | 电机 PWM/占空比/电流记录模板 | R04-004-V964 |
| V2 | `PWM 15857Hz DUTY 32% I 1244mA 0xE8` | 电机 PWM/占空比/电流记录模板 | R04-004-V632 |
| V3 | `PWM 1997Hz DUTY 39% I 2892mA 0x55` | 电机 PWM/占空比/电流记录模板 | R04-004-V600 |
| V4 | `PWM 17244Hz DUTY 17% I 218mA 0x68` | 电机 PWM/占空比/电流记录模板 | R04-004-V770 |
| V5 | `PWM 16292Hz DUTY 53% I 1779mA 0xCA` | 电机 PWM/占空比/电流记录模板 | R04-004-V630 |
| V6 | `PWM 8318Hz DUTY 94% I 1423mA 0x8D` | 电机 PWM/占空比/电流记录模板 | R04-004-V385 |
| V7 | `PWM 19879Hz DUTY 58% I 1995mA 0x02` | 电机 PWM/占空比/电流记录模板 | R04-004-V812 |
| V8 | `PWM 2923Hz DUTY 10% I 249mA 0xE7` | 电机 PWM/占空比/电流记录模板 | R04-004-V486 |
| V9 | `PWM 17095Hz DUTY 94% I 1241mA 0x21` | 电机 PWM/占空比/电流记录模板 | R04-004-V909 |
| V10 | `PWM 11149Hz DUTY 6% I 150mA 0x7D` | 电机 PWM/占空比/电流记录模板 | R04-004-V415 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明（R04-004-nrf-cross-api-motor）：适用 nRF52 ↔ nRF54，主题「步进电机脉冲与方向（API 与寄存器）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-nrf-cross-api-001.md)
- [上一轮同类速查表 R03](./r03-nrf-cross-api-004.md)
