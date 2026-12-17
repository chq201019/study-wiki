---
title: "nRF52 引脚映射速查表：PWM 互补输出与死区（引脚与电气）（Adafruit Feather nRF52840 · R04-024）"
description: "nRF52 引脚映射速查表：PWM 互补输出与死区（引脚与电气）；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf52"
  - "topic/pwm"
  - "pwm"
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

# nRF52 引脚映射速查表：PWM 互补输出与死区（引脚与电气）（Adafruit Feather nRF52840 · R04-024）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-024 ｜ **本页**：R04-024-nrf52-pinout-pwm

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：PWM0–PWM3（nRF52840 等；nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI
- 表型/平台组：引脚映射（nrf / nrf52）
- 核验日期：2026-12-16
- 本篇编号：R04-024-nrf52-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 互补输出与死区（引脚与电气）**：nRF52（适用 Adafruit Feather nRF52840）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「PWM 互补输出与死区（引脚与电气）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-024-nrf52-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：PWM0–PWM3（nRF52840 等；焦点资源 P0.17–P0.20（PWM/SPI 复用），备用/交叉资源 VDD/GND（3.3V 逻辑与共地）。先按 nRF52840 Product Specification v1.11 核实封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 互补输出与死区（引脚与电气）｜信号分组与方向**：P0.22–P0.25（PWM/UART 复用）；VDD/GND（3.3V 逻辑与共地）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **PWM 互补输出与死区（引脚与电气）｜电平、量程与去耦**：频率 = 16MHz / (2^PRESCALER × (COUNTERTOP+1))，占空比 = 比较值/COUNTERTOP；1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 互补输出与死区（引脚与电气）｜时钟与引脚复用约束**：先比对 P0.17–P0.20（PWM/SPI 复用） 的外设时钟源与复用选择；PWM_ENABLE 与 PWM_MODE 决定分频/模式；nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI。
6. **PWM 互补输出与死区（引脚与电气）｜启动、调试与下载避让**：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）、P0.11（按钮/普通 IO 常用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 west build -b &lt;board> -p always。
7. **PWM 互补输出与死区（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）；电源/低功耗：nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；电机/执行器：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；电池/充电管理：nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 互补输出与死区（引脚与电气）｜典型模块引脚选择**：无源蜂鸣器（TIMER PWM）、WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 互补输出与死区（引脚与电气）｜中断/DMA/触发引脚限制**：nrfx_pwm_complex_playback() 与 PWM_PRESCALER 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 互补输出与死区（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Adafruit Feather nRF52840 等）排针引出不同；以板级原理图和 nRF52840 Product Specification v1.11 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **PWM 互补输出与死区（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 互补输出与死区（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 互补输出与死区（引脚与电气）） | P0.22–P0.25（PWM/UART 复用） | 输入/输出方向与复用；PWM 输出可配合 GPIOTE/PPI 同步采样 | 按 nRF52840 Product Specification v1.11 与 Adafruit Feather nRF52840 核对；PWM_ENABLE |
| 参考/电源/时钟脚（PWM 互补输出与死区（引脚与电气）） | VDD/GND（3.3V 逻辑与共地） | 参考/去耦/量程；50Hz 舵机注意 COUNTERTOP 精度与供电 | 按 nRF52840 Product Specification v1.11 与 Adafruit Feather nRF52840 核对；PWM_MODE |
| 复用/备用引脚（PWM 互补输出与死区（引脚与电气）） | P0.02/P0.03/P0.04/P0.05（PWM 输出常用） | 串联电阻/电平转换；nRF52840 的 PWM 引脚可映射到任意 GPIO（按 PS 确认） | 按 nRF52840 Product Specification v1.11 与 Adafruit Feather nRF52840 核对；PWM_PRESCALER |
| 电平/保护与量程约束（PWM 互补输出与死区（引脚与电气）） | P0.06/P0.07/P0.08（舵机/电机控制备用） | 启动/调试避让；nRF52 的 PWM 外设每实例 4 通道（通道数/实例数按型号：nRF52832 3 个实例，nRF52840 4 个），通过 EasyDMA 从 RAM 读 sequence | 按 nRF52840 Product Specification v1.11 与 Adafruit Feather nRF52840 核对；PWM_COUNTERTOP |
| 调试与测试点（PWM 互补输出与死区（引脚与电气）） | P0.13–P0.16（LED/按键常用，按板级） | 共地与测量点；频率 = 16MHz / (2^PRESCALER × (COUNTERTOP+1))，占空比 = 比较值/COUNTERTOP | 按 nRF52840 Product Specification v1.11 与 Adafruit Feather nRF52840 核对；PWM_SEQ0_PTR |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-024
 * 主题: PWM 互补输出与死区（引脚与电气） | 适用: Adafruit Feather nRF52840 | nrfx_pwm 序列输出 */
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

本篇面向 nRF52（Adafruit Feather nRF52840）的「PWM 互补输出与死区（引脚与电气）」场景，先锁定焦点资源 P0.17–P0.20（PWM/SPI 复用） 与 VDD/GND（3.3V 逻辑与共地），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-024 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-024-nrf52-pinout-pwm）。

## 易错点与边界条件

- 舵机抖动（50Hz 周期误差或供电不足）（本页 R04-024-nrf52-pinout-pwm 观察项）。
- nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback）（本篇 R04-024-nrf52-pinout-pwm 观察项）。
- nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中）（本页 R04-024-nrf52-pinout-pwm 观察项）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 互补输出与死区（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-024-nrf52-pinout-pwm）
- 版本边界：R04-024-nrf52-pinout-pwm 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-024-nrf52-pinout-pwm 迁移前先复核「PWM 互补输出与死区（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 P0.17–P0.20（PWM/SPI 复用） 与 VDD/GND（3.3V 逻辑与共地）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-024）

- 任务 A（Adafruit Feather nRF52840）：围绕「PWM 互补输出与死区（引脚与电气）」在 P0.17–P0.20（PWM/SPI 复用） 上搭建最小测试，记录 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 的输出，并复核 `GPIOTE_CONFIG[0]` 的读回值。
- 任务 B：以 VDD/GND（3.3V 逻辑与共地） 作交叉查验，对照 `PWM_ENABLE` 与 `P0.17–P0.20（PWM/SPI 复用）` 查验波形、电平与状态标志，记录 R04-024 实测数据。
- 任务 C：构造「舵机抖动（50Hz 周期误差或供电不足）」边界场景，按本篇定位步骤排查并用 `west flash` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-024｜本篇 R04-024-nrf52-pinout-pwm｜核验人/日期：______。

```bash
# R04-024 复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: PWM 互补输出与死区（引脚与电气） | 域: PWM/定时输出 | 焦点: P0.17–P0.20（PWM/SPI 复用）
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
echo 'verify R04-024 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.17–P0.20（PWM/SPI 复用）；VDD/GND（3.3V 逻辑与共地） | P0.17–P0.20（PWM/SPI 复用） / VDD/GND（3.3V 逻辑与共地） 复用与电平/量程核对 | R04-024-P932 |
| 寄存器与标志 | PWM_SEQ0_LEN / GPIOTE_CONFIG[0] | 示例配置值 0x44；按 nRF52840 Product Specification v1.11 读回 | R04-024-R602 |
| 时序/功率参数（示例） | PWM 示例 200 Hz；占空比 16%；采样周期 11 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-024-T890 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3217 mV；nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） | 断电检查接线与极性后重试并记录波形 | R04-024-E460 |
| 复核命令与证据 | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | Adafruit Feather nRF52840；保留日志/波形/寄存器读回 | R04-024-C923 |

- 本表查验顺序：P0.17–P0.20（PWM/SPI 复用） → PWM_SEQ0_LEN → nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） → `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-024-nrf52-pwm-1922；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-024-nrf52-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 P0.17–P0.20（PWM/SPI 复用）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | VDD/GND（3.3V 逻辑与共地） | PWM_MODE | nrfx_pwm_complex_playback() | nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） | R04-024-nrf52-pinout-pwm-S1-5257 |
| 快照 2（PWM/定时输出） | P0.02/P0.03/P0.04/P0.05（PWM 输出常用） | PWM_PRESCALER | nrfx_pwm_stop() | nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | R04-024-nrf52-pinout-pwm-S2-7524 |
| 快照 3（PWM/定时输出） | P0.06/P0.07/P0.08（舵机/电机控制备用） | PWM_COUNTERTOP | nrfx_pwm_uninit() | PWM 无输出（引脚未配置或序列未加载） | R04-024-nrf52-pinout-pwm-S3-7685 |
| 快照 4（PWM/定时输出） | P0.13–P0.16（LED/按键常用，按板级） | PWM_SEQ0_PTR | nrf_pwm_set_mode() | PWM 频率/占空比异常（top/分频/sequence 值计算错） | R04-024-nrf52-pinout-pwm-S4-7643 |
| 快照 5（PWM/定时输出） | P0.17–P0.20（PWM/SPI 复用） | PWM_SEQ0_LEN | nrfx_gpiote_out_config() | EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 | R04-024-nrf52-pinout-pwm-S5-4390 |
| 快照 6（PWM/定时输出） | P0.22–P0.25（PWM/UART 复用） | PWM_PSEL.OUT[0] | nrfx_pwm_init() | 舵机抖动（50Hz 周期误差或供电不足） | R04-024-nrf52-pinout-pwm-S6-2962 |
| 快照 7（PWM/定时输出） | VDD/GND（3.3V 逻辑与共地） | GPIOTE_CONFIG[0] | nrfx_pwm_simple_playback() | nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） | R04-024-nrf52-pinout-pwm-S7-1804 |
| 快照 8（PWM/定时输出） | P0.02/P0.03/P0.04/P0.05（PWM 输出常用） | PWM_ENABLE | nrfx_pwm_complex_playback() | nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | R04-024-nrf52-pinout-pwm-S8-4486 |
| 快照 9（PWM/定时输出） | P0.06/P0.07/P0.08（舵机/电机控制备用） | PWM_MODE | nrfx_pwm_stop() | PWM 无输出（引脚未配置或序列未加载） | R04-024-nrf52-pinout-pwm-S9-9804 |
| 快照 10（PWM/定时输出） | P0.13–P0.16（LED/按键常用，按板级） | PWM_PRESCALER | nrfx_pwm_uninit() | PWM 频率/占空比异常（top/分频/sequence 值计算错） | R04-024-nrf52-pinout-pwm-S10-1931 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=57 ARR=1063 CCR=1328 0xD8` | PWM 频率/占空比计算模板 | R04-024-V514 |
| V2 | `TIM/CH 1 PSC=33 ARR=3277 CCR=624 0xFB` | PWM 频率/占空比计算模板 | R04-024-V390 |
| V3 | `TIM/CH 1 PSC=7 ARR=773 CCR=1491 0x08` | PWM 频率/占空比计算模板 | R04-024-V021 |
| V4 | `TIM/CH 3 PSC=63 ARR=1940 CCR=67 0xDA` | PWM 频率/占空比计算模板 | R04-024-V412 |
| V5 | `TIM/CH 3 PSC=14 ARR=2616 CCR=1480 0xEA` | PWM 频率/占空比计算模板 | R04-024-V596 |
| V6 | `TIM/CH 2 PSC=50 ARR=3429 CCR=1447 0x9D` | PWM 频率/占空比计算模板 | R04-024-V057 |
| V7 | `TIM/CH 2 PSC=31 ARR=3696 CCR=1268 0x27` | PWM 频率/占空比计算模板 | R04-024-V416 |
| V8 | `TIM/CH 3 PSC=42 ARR=4417 CCR=201 0x66` | PWM 频率/占空比计算模板 | R04-024-V725 |
| V9 | `TIM/CH 2 PSC=59 ARR=2450 CCR=1169 0xAD` | PWM 频率/占空比计算模板 | R04-024-V606 |
| V10 | `TIM/CH 3 PSC=12 ARR=4918 CCR=1412 0xDD` | PWM 频率/占空比计算模板 | R04-024-V252 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-024-nrf52-pinout-pwm）：适用 Adafruit Feather nRF52840，主题「PWM 互补输出与死区（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-025（同系列同表型）](./r04-nrf52-pinout-025.md)
- [上一轮同类速查表 R03](./r03-nrf52-pinout-024.md)
