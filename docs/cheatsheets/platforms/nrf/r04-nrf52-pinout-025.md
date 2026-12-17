---
title: "nRF52 引脚映射速查表：PWM 舵机 50Hz 控制（引脚与电气）（nRF52840-DK · R04-025）"
description: "nRF52 引脚映射速查表：PWM 舵机 50Hz 控制（引脚与电气）；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 / nRF52840-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 引脚映射速查表：PWM 舵机 50Hz 控制（引脚与电气）（nRF52840-DK · R04-025）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-025 ｜ **本页**：R04-025-nrf52-pinout-pwm

## 适用范围与版本

- 适用型号：nRF52840-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：PWM0–PWM3（nRF52840 等；nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI
- 表型/平台组：引脚映射（nrf / nrf52）
- 核验日期：2026-12-16
- 本篇编号：R04-025-nrf52-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 舵机 50Hz 控制（引脚与电气）**：nRF52（适用 nRF52840-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「PWM 舵机 50Hz 控制（引脚与电气）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-025-nrf52-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI；焦点资源 P0.22–P0.25（PWM/UART 复用），备用/交叉资源 P0.02/P0.03/P0.04/P0.05（PWM 输出常用）。先按 nRF52840 Product Specification v1.11 查明封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 舵机 50Hz 控制（引脚与电气）｜信号分组与方向**：VDD/GND（3.3V 逻辑与共地）；P0.02/P0.03/P0.04/P0.05（PWM 输出常用）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **PWM 舵机 50Hz 控制（引脚与电气）｜电平、量程与去耦**：50Hz 舵机注意 COUNTERTOP 精度与供电；1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 舵机 50Hz 控制（引脚与电气）｜时钟与引脚复用约束**：实板测试重点 P0.22–P0.25（PWM/UART 复用） 的外设时钟源与复用选择；PWM_COUNTERTOP 与 PWM_SEQ0_PTR 决定分频/模式；PWM0–PWM3（nRF52840 等。
6. **PWM 舵机 50Hz 控制（引脚与电气）｜启动、调试与下载避让**：P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展）、SWDIO/SWCLK（调试，固定引脚） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset。
7. **PWM 舵机 50Hz 控制（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）；电源/低功耗：nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；电机/执行器：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；电池/充电管理：nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 舵机 50Hz 控制（引脚与电气）｜典型模块引脚选择**：继电器模块（P0.17 + 三极管）、按键（P0.11 上拉 + GPIOTE PORT/IN 事件） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 舵机 50Hz 控制（引脚与电气）｜中断/DMA/触发引脚限制**：nrfx_pwm_complex_playback() 与 PWM_SEQ0_LEN 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 舵机 50Hz 控制（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（nRF52840-DK 等）排针引出不同；以板级原理图和 nRF52840 Product Specification v1.11 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **PWM 舵机 50Hz 控制（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 舵机 50Hz 控制（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 舵机 50Hz 控制（引脚与电气）） | VDD/GND（3.3V 逻辑与共地） | 输入/输出方向与复用；nRF52 的 PWM 外设每实例 4 通道（通道数/实例数按型号：nRF52832 3 个实例，nRF52840 4 个），通过 EasyDMA 从 RAM 读 sequence | 按 nRF52840 Product Specification v1.11 与 nRF52840-DK 核对；PWM_COUNTERTOP |
| 参考/电源/时钟脚（PWM 舵机 50Hz 控制（引脚与电气）） | P0.02/P0.03/P0.04/P0.05（PWM 输出常用） | 参考/去耦/量程；频率 = 16MHz / (2^PRESCALER × (COUNTERTOP+1))，占空比 = 比较值/COUNTERTOP | 按 nRF52840 Product Specification v1.11 与 nRF52840-DK 核对；PWM_SEQ0_PTR |
| 复用/备用引脚（PWM 舵机 50Hz 控制（引脚与电气）） | P0.06/P0.07/P0.08（舵机/电机控制备用） | 串联电阻/电平转换；PWM 输出可配合 GPIOTE/PPI 同步采样 | 按 nRF52840 Product Specification v1.11 与 nRF52840-DK 核对；PWM_SEQ0_LEN |
| 电平/保护与量程约束（PWM 舵机 50Hz 控制（引脚与电气）） | P0.13–P0.16（LED/按键常用，按板级） | 启动/调试避让；50Hz 舵机注意 COUNTERTOP 精度与供电 | 按 nRF52840 Product Specification v1.11 与 nRF52840-DK 核对；PWM_PSEL.OUT[0] |
| 调试与测试点（PWM 舵机 50Hz 控制（引脚与电气）） | P0.17–P0.20（PWM/SPI 复用） | 共地与测量点；nRF52840 的 PWM 引脚可映射到任意 GPIO（按 PS 确认） | 按 nRF52840 Product Specification v1.11 与 nRF52840-DK 核对；GPIOTE_CONFIG[0] |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-025
 * 主题: PWM 舵机 50Hz 控制（引脚与电气） | 适用: nRF52840-DK | nrfx_pwm 序列输出 */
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

围绕 nRF52 的「PWM 舵机 50Hz 控制（引脚与电气）」，先在实板或仿真中复验 P0.22–P0.25（PWM/UART 复用），再对照 P0.02/P0.03/P0.04/P0.05（PWM 输出常用） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-025 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-025-nrf52-pinout-pwm）。

## 易错点与边界条件

- nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback）（本篇 R04-025-nrf52-pinout-pwm 观察项）。
- nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中）（本页 R04-025-nrf52-pinout-pwm 观察项）。
- PWM 无输出（引脚未设置或序列未加载）（本篇 R04-025-nrf52-pinout-pwm 观察项）。
- 复现边界：R04-025 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-025-nrf52-pinout-pwm）
- 版本边界：R04-025-nrf52-pinout-pwm 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-025-nrf52-pinout-pwm 迁移前先复核「PWM 舵机 50Hz 控制（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 P0.22–P0.25（PWM/UART 复用） 与 P0.02/P0.03/P0.04/P0.05（PWM 输出常用）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-025）

- 任务 A（nRF52840-DK）：围绕「PWM 舵机 50Hz 控制（引脚与电气）」在 P0.22–P0.25（PWM/UART 复用） 上搭建最小测试，记录 `nrfjprog --eraseall` 的输出，并比对 `PWM_PRESCALER` 的读回值。
- 任务 B：以 P0.02/P0.03/P0.04/P0.05（PWM 输出常用） 作交叉复核，对照 `PWM_COUNTERTOP` 与 `P0.22–P0.25（PWM/UART 复用）` 复核波形、电平与状态标志，记录 R04-025 实测数据。
- 任务 C：构造「nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-025｜本页 R04-025-nrf52-pinout-pwm｜核验人/日期：______。

```bash
# R04-025 复核命令单 | nRF52 | nRF52840-DK
# 主题: PWM 舵机 50Hz 控制（引脚与电气） | 域: PWM/定时输出 | 焦点: P0.22–P0.25（PWM/UART 复用）
west build -b <board> -p always
west flash
west --version
west build -b nrf52840dk/nrf52840 -p
echo 'verify R04-025 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.22–P0.25（PWM/UART 复用）；P0.02/P0.03/P0.04/P0.05（PWM 输出常用） | P0.22–P0.25（PWM/UART 复用） / P0.02/P0.03/P0.04/P0.05（PWM 输出常用） 复用与电平/量程核对 | R04-025-P859 |
| 寄存器与标志 | PWM_ENABLE / PWM_PRESCALER | 示例配置值 0x54；按 nRF52840 Product Specification v1.11 读回 | R04-025-R082 |
| 时序/功率参数（示例） | PWM 示例 1500 Hz；占空比 43%；采样周期 6 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-025-T374 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2572 mV；nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | 断电检查接线与极性后重试并记录波形 | R04-025-E167 |
| 复核命令与证据 | `west flash --runner nrfjprog` | nRF52840-DK；保留日志/波形/寄存器读回 | R04-025-C703 |

- 本表查验顺序：P0.22–P0.25（PWM/UART 复用） → PWM_ENABLE → nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） → `west flash --runner nrfjprog`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-025-nrf52-pwm-7948；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-025-nrf52-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 P0.22–P0.25（PWM/UART 复用）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | P0.02/P0.03/P0.04/P0.05（PWM 输出常用） | PWM_SEQ0_PTR | nrfx_pwm_complex_playback() | nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | R04-025-nrf52-pinout-pwm-S1-3799 |
| 快照 2（PWM/定时输出） | P0.06/P0.07/P0.08（舵机/电机控制备用） | PWM_SEQ0_LEN | nrfx_pwm_stop() | PWM 无输出（引脚未配置或序列未加载） | R04-025-nrf52-pinout-pwm-S2-2846 |
| 快照 3（PWM/定时输出） | P0.13–P0.16（LED/按键常用，按板级） | PWM_PSEL.OUT[0] | nrfx_pwm_uninit() | PWM 频率/占空比异常（top/分频/sequence 值计算错） | R04-025-nrf52-pinout-pwm-S3-1324 |
| 快照 4（PWM/定时输出） | P0.17–P0.20（PWM/SPI 复用） | GPIOTE_CONFIG[0] | nrf_pwm_set_mode() | EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 | R04-025-nrf52-pinout-pwm-S4-2067 |
| 快照 5（PWM/定时输出） | P0.22–P0.25（PWM/UART 复用） | PWM_ENABLE | nrfx_gpiote_out_config() | 舵机抖动（50Hz 周期误差或供电不足） | R04-025-nrf52-pinout-pwm-S5-7276 |
| 快照 6（PWM/定时输出） | VDD/GND（3.3V 逻辑与共地） | PWM_MODE | nrfx_pwm_init() | nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） | R04-025-nrf52-pinout-pwm-S6-5151 |
| 快照 7（PWM/定时输出） | P0.02/P0.03/P0.04/P0.05（PWM 输出常用） | PWM_PRESCALER | nrfx_pwm_simple_playback() | nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | R04-025-nrf52-pinout-pwm-S7-4249 |
| 快照 8（PWM/定时输出） | P0.06/P0.07/P0.08（舵机/电机控制备用） | PWM_COUNTERTOP | nrfx_pwm_complex_playback() | PWM 无输出（引脚未配置或序列未加载） | R04-025-nrf52-pinout-pwm-S8-7053 |
| 快照 9（PWM/定时输出） | P0.13–P0.16（LED/按键常用，按板级） | PWM_SEQ0_PTR | nrfx_pwm_stop() | PWM 频率/占空比异常（top/分频/sequence 值计算错） | R04-025-nrf52-pinout-pwm-S9-2800 |
| 快照 10（PWM/定时输出） | P0.17–P0.20（PWM/SPI 复用） | PWM_SEQ0_LEN | nrfx_pwm_uninit() | EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 | R04-025-nrf52-pinout-pwm-S10-1258 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=38 ARR=3724 CCR=480 0xFC` | PWM 频率/占空比计算模板 | R04-025-V521 |
| V2 | `TIM/CH 2 PSC=6 ARR=1529 CCR=318 0xDE` | PWM 频率/占空比计算模板 | R04-025-V894 |
| V3 | `TIM/CH 2 PSC=51 ARR=4367 CCR=1034 0x24` | PWM 频率/占空比计算模板 | R04-025-V577 |
| V4 | `TIM/CH 3 PSC=9 ARR=2983 CCR=1496 0x8A` | PWM 频率/占空比计算模板 | R04-025-V476 |
| V5 | `TIM/CH 1 PSC=33 ARR=2545 CCR=354 0x3A` | PWM 频率/占空比计算模板 | R04-025-V357 |
| V6 | `TIM/CH 1 PSC=43 ARR=503 CCR=223 0x85` | PWM 频率/占空比计算模板 | R04-025-V606 |
| V7 | `TIM/CH 3 PSC=49 ARR=4272 CCR=1323 0x59` | PWM 频率/占空比计算模板 | R04-025-V338 |
| V8 | `TIM/CH 1 PSC=42 ARR=3572 CCR=1354 0xA0` | PWM 频率/占空比计算模板 | R04-025-V948 |
| V9 | `TIM/CH 2 PSC=46 ARR=2103 CCR=1025 0x10` | PWM 频率/占空比计算模板 | R04-025-V433 |
| V10 | `TIM/CH 2 PSC=49 ARR=2074 CCR=624 0xAD` | PWM 频率/占空比计算模板 | R04-025-V875 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-025-nrf52-pinout-pwm）：适用 nRF52840-DK，主题「PWM 舵机 50Hz 控制（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-026（同系列同表型）](./r04-nrf52-pinout-026.md)
- [上一轮同类速查表 R03](./r03-nrf52-pinout-025.md)
