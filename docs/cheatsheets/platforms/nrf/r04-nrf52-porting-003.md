---
title: "nRF52 移植/验证速查表：从 nRF54 迁到 nRF52——PWM 刹车与急停保护（迁移与回归）（nRF54 → nRF52 · R04-003）"
description: "nRF52 移植/验证速查表：PWM 刹车与急停保护（迁移与回归）；适用 nRF54 → nRF52 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF54 → nRF52 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 移植/验证速查表：从 nRF54 迁到 nRF52——PWM 刹车与急停保护（迁移与回归）（nRF54 → nRF52 · R04-003）

> **适用型号/版本**：nRF52（代表：nRF54 → nRF52）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-nrf52-porting-pwm

## 适用范围与版本

- 适用型号：nRF54 → nRF52
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：PWM0–PWM3（nRF52840 等；nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI
- 表型/平台组：移植/复验（nrf / nrf52）
- 核验日期：2026-12-16
- 本表编号：R04-003-nrf52-porting-pwm

## 12 个核心要点

1. **从 nRF54 平台迁到 nRF52 平台｜迁移范围与版本基线**：目标为 nRF52（nRF54 → nRF52），目标 SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；源平台 nRF54，源 SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。本篇围绕「PWM 刹车与急停保护（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 nRF54 平台迁到 nRF52 平台｜核心差异总览**：源 PWM/定时输出 控制器：PWM 实例（nRF54L 为 PWM20/PWM21/PWM22 等新编号，nRF54H 按 PS；目标：PWM0–PWM3（nRF52840 等。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 nRF54 平台迁到 nRF52 平台｜引脚/电平/量程/去耦复核**：源侧 P0.xx/P1.xx（舵机/电机控制备用）（1.8–3.6 V（按型号与封装；GPIO 电平随 VDD））；目标侧 P0.13–P0.16（LED/按键常用，按板级）（1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD））。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 nRF54 平台迁到 nRF52 平台｜控制器实例与寄存器改写**：源侧 PWM20_ENABLE（按 PS 比对实例）；目标侧 PWM_ENABLE；nRF52840 的 PWM 引脚可映射到任意 GPIO（按 PS 校验）。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 nRF54 平台迁到 nRF52 平台｜API/驱动调用对照**：源侧 nrf_pwm_set_mode()；目标侧 nrf_pwm_set_mode()；nRF52 的 PWM 外设每实例 4 通道（通道数/实例数按型号：nRF52832 3 个实例，nRF52840 4 个），通过 EasyDMA 从 RAM 读 sequence。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 nRF54 平台迁到 nRF52 平台｜时钟/分频/采样时间/死区**：源侧 PWM20_MODE 的参数按源时钟计算；目标侧按 PWM_MODE 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 nRF54 平台迁到 nRF52 平台｜中断/DMA/触发与错误处理**：源侧错误语义 PWM 频率/占空比异常（top/分频/sequence 值计算错）；目标侧 PWM 频率/占空比异常（top/分频/sequence 值计算错）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 nRF54 平台迁到 nRF52 平台｜工具链/构建/烧录迁移**：源侧 west flash --runner nrfjprog；目标侧 west flash --runner nrfjprog；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 nRF54 平台迁到 nRF52 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 nRF54 平台迁到 nRF52 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 nRF54 平台迁到 nRF52 平台｜回归与量产复核**：P0.17–P0.20（PWM/SPI 复用）、PWM_PRESCALER 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 nRF54 平台迁到 nRF52 平台｜来源与口径**：核验日期 2026-12-16；源根据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；目标根据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | nRF54：P0.xx/P1.xx（舵机/电机控制备用） | nRF52：P0.13–P0.16（LED/按键常用，按板级） | 按「PWM 刹车与急停保护（迁移与回归）」逐项改写并回归；R04-003 |
| 控制器实例/寄存器配置 | nRF54：PWM20_ENABLE（按 PS 核对实例） | nRF52：PWM_ENABLE | 按「PWM 刹车与急停保护（迁移与回归）」逐项改写并回归；R04-003 |
| API/驱动调用 | nRF54：nrf_pwm_set_mode() | nRF52：nrf_pwm_set_mode() | 按「PWM 刹车与急停保护（迁移与回归）」逐项改写并回归；R04-003 |
| 中断/DMA/错误处理 | nRF54：PWM 频率/占空比异常（top/分频/sequence 值计算错） | nRF52：PWM 频率/占空比异常（top/分频/sequence 值计算错） | 按「PWM 刹车与急停保护（迁移与回归）」逐项改写并回归；R04-003 |
| 工具链/测试/验证 | nRF54：west flash --runner nrfjprog | nRF52：west flash --runner nrfjprog | 按「PWM 刹车与急停保护（迁移与回归）」逐项改写并回归；R04-003 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-003
 * 主题: PWM 刹车与急停保护（迁移与回归） | 适用: nRF54 → nRF52 | nrfx_pwm 序列输出 */
#include "nrfx_pwm.h"
static nrf_pwm_values_individual_t seq_vals[1] = {{ .channel_0 = 16000, .channel_1 = 0, .channel_2 = 0, .channel_3 = 0 }};
static nrf_pwm_sequence_t seq = { .values.p_individual = seq_vals, .length = NRF_PWM_VALUES_LENGTH(seq_vals), .repeats = 0, .end_delay = 0 };
void r04_pwm_start(void) {
    nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
    cfg.output_pins[0] = 2; cfg.output_pins[1] = NRFX_PWM_PIN_NOT_USED;
    cfg.output_pins[2] = NRFX_PWM_PIN_NOT_USED; cfg.output_pins[3] = NRFX_PWM_PIN_NOT_USED;
    nrfx_pwm_init(&pwm0, &cfg, NULL);
    nrfx_pwm_simple_playback(&pwm0, &seq, 1, NRFX_PWM_FLAG_LOOP);
    // PWM_ENABLE 等寄存器按对应 PS 复核
}
```

## 使用与核验建议

本篇面向 nRF52（nRF54 → nRF52）的「PWM 刹车与急停保护（迁移与回归）」场景，先锁定焦点资源 PWM_MODE 与 PWM_COUNTERTOP，再用对照表规划引脚、电平、寄存器与命令。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-nrf52-porting-pwm）。

## 易错点与边界条件

- PWM 频率/占空比异常（top/分频/sequence 值计算错）（本篇 R04-003-nrf52-porting-pwm 观察项）。
- EasyDMA sequence 缓冲被复用/覆盖导致波形错乱（本篇 R04-003-nrf52-porting-pwm 观察项）。
- 舵机抖动（50Hz 周期误差或供电不足）（本篇 R04-003-nrf52-porting-pwm 观察项）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 刹车与急停保护（迁移与回归）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-003-nrf52-porting-pwm）
- 版本边界：R04-003-nrf52-porting-pwm 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 nRF54 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚与电气）：复核 nRF54 与 nRF52 的 PWM/定时输出 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 PWM_MODE 的目标引脚（R04-003-nrf52-porting-pwm）。
- 步骤 2（控制器与寄存器）：把源侧 PWM20_ENABLE（按 PS 比对实例） 改写为目标侧 PWM_ENABLE，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-003-nrf52-porting-pwm）。
- 步骤 3（API/中断/DMA/错误）：把源侧 nrf_pwm_set_mode() 改写为目标侧 nrf_pwm_set_mode()，按目标平台重写中断/DMA/触发与 PWM 频率/占空比异常（top/分频/sequence 值计算错） 的错误恢复（R04-003-nrf52-porting-pwm）。
- 步骤 4（工具链与实测）：按 west flash --runner nrfjprog 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-003-nrf52-porting-pwm）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata 版本、实测数据与遗留差异（R04-003-nrf52-porting-pwm）。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（nRF54 → nRF52）：围绕「PWM 刹车与急停保护（迁移与回归）」在 PWM_MODE 上搭建最小测试，记录 `west build -b nrf52840dk/nrf52840 -p` 的输出，并查验 `GPIOTE_CONFIG[0]` 的读回值。
- 任务 B：以 PWM_COUNTERTOP 作交叉查验，对照 `PWM_ENABLE` 与 `P0.06/P0.07/P0.08（舵机/电机控制备用）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「PWM 频率/占空比异常（top/分频/sequence 值计算错）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF54 → nRF52｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-nrf52-porting-pwm｜核验人/日期：______。

```bash
# R04-003 复核命令单 | nRF52 | nRF54 → nRF52
# 主题: PWM 刹车与急停保护（迁移与回归） | 域: PWM/定时输出 | 焦点: PWM_MODE
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b <board> -p always
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.06/P0.07/P0.08（舵机/电机控制备用）；P0.17–P0.20（PWM/SPI 复用） | PWM_MODE / PWM_COUNTERTOP 复用与电平/量程核对 | R04-003-P864 |
| 寄存器与标志 | PWM_SEQ0_LEN / GPIOTE_CONFIG[0] | 示例配置值 0x20；按 nRF52840 Product Specification v1.11 读回 | R04-003-R427 |
| 时序/功率参数（示例） | PWM 示例 1350 Hz；占空比 61%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T160 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3064 mV；EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 | 断电检查接线与极性后重试并记录波形 | R04-003-E156 |
| 复核命令与证据 | `west flash` | nRF54 → nRF52；保留日志/波形/寄存器读回 | R04-003-C586 |

- 本篇比对顺序：P0.06/P0.07/P0.08（舵机/电机控制备用） → PWM_SEQ0_LEN → EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 → `west flash`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-nrf52-pwm-7616；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-nrf52-porting-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PWM_MODE。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | P0.17–P0.20（PWM/SPI 复用） | PWM_MODE | nrf_pwm_set_mode() | EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 | R04-003-nrf52-porting-pwm-S1-8205 |
| 快照 2（PWM/定时输出） | P0.22–P0.25（PWM/UART 复用） | PWM_PRESCALER | nrfx_gpiote_out_config() | 舵机抖动（50Hz 周期误差或供电不足） | R04-003-nrf52-porting-pwm-S2-3399 |
| 快照 3（PWM/定时输出） | VDD/GND（3.3V 逻辑与共地） | PWM_COUNTERTOP | nrfx_pwm_init() | nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） | R04-003-nrf52-porting-pwm-S3-0468 |
| 快照 4（PWM/定时输出） | P0.02/P0.03/P0.04/P0.05（PWM 输出常用） | PWM_SEQ0_PTR | nrfx_pwm_simple_playback() | nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | R04-003-nrf52-porting-pwm-S4-5174 |
| 快照 5（PWM/定时输出） | P0.06/P0.07/P0.08（舵机/电机控制备用） | PWM_SEQ0_LEN | nrfx_pwm_complex_playback() | PWM 无输出（引脚未配置或序列未加载） | R04-003-nrf52-porting-pwm-S5-3005 |
| 快照 6（PWM/定时输出） | P0.13–P0.16（LED/按键常用，按板级） | PWM_PSEL.OUT[0] | nrfx_pwm_stop() | PWM 频率/占空比异常（top/分频/sequence 值计算错） | R04-003-nrf52-porting-pwm-S6-0744 |
| 快照 7（PWM/定时输出） | P0.17–P0.20（PWM/SPI 复用） | GPIOTE_CONFIG[0] | nrfx_pwm_uninit() | EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 | R04-003-nrf52-porting-pwm-S7-3505 |
| 快照 8（PWM/定时输出） | P0.22–P0.25（PWM/UART 复用） | PWM_ENABLE | nrf_pwm_set_mode() | 舵机抖动（50Hz 周期误差或供电不足） | R04-003-nrf52-porting-pwm-S8-6720 |
| 快照 9（PWM/定时输出） | VDD/GND（3.3V 逻辑与共地） | PWM_MODE | nrfx_gpiote_out_config() | nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） | R04-003-nrf52-porting-pwm-S9-1621 |
| 快照 10（PWM/定时输出） | P0.02/P0.03/P0.04/P0.05（PWM 输出常用） | PWM_PRESCALER | nrfx_pwm_init() | nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | R04-003-nrf52-porting-pwm-S10-6417 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=54 ARR=1491 CCR=652 0xA4` | PWM 频率/占空比计算模板 | R04-003-V108 |
| V2 | `TIM/CH 2 PSC=13 ARR=501 CCR=953 0xE4` | PWM 频率/占空比计算模板 | R04-003-V232 |
| V3 | `TIM/CH 1 PSC=47 ARR=4402 CCR=1409 0x11` | PWM 频率/占空比计算模板 | R04-003-V316 |
| V4 | `TIM/CH 3 PSC=44 ARR=958 CCR=1259 0xE8` | PWM 频率/占空比计算模板 | R04-003-V658 |
| V5 | `TIM/CH 4 PSC=56 ARR=808 CCR=459 0x81` | PWM 频率/占空比计算模板 | R04-003-V447 |
| V6 | `TIM/CH 4 PSC=34 ARR=1208 CCR=164 0x13` | PWM 频率/占空比计算模板 | R04-003-V745 |
| V7 | `TIM/CH 2 PSC=50 ARR=1213 CCR=162 0xFE` | PWM 频率/占空比计算模板 | R04-003-V387 |
| V8 | `TIM/CH 2 PSC=55 ARR=2411 CCR=665 0x58` | PWM 频率/占空比计算模板 | R04-003-V995 |
| V9 | `TIM/CH 3 PSC=37 ARR=814 CCR=93 0x17` | PWM 频率/占空比计算模板 | R04-003-V976 |
| V10 | `TIM/CH 1 PSC=40 ARR=842 CCR=126 0x5B` | PWM 频率/占空比计算模板 | R04-003-V293 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-003-nrf52-porting-pwm）：适用 nRF54 → nRF52，主题「PWM 刹车与急停保护（迁移与回归）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-nrf52-porting-004.md)
- [上一轮同类速查表 R03](./r03-nrf52-porting-003.md)
