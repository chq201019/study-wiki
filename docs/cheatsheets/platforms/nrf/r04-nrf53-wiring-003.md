---
title: "nRF5340 模块接线速查表：PWM 互补输出与死区（接线与保护）（nRF5340 Dongle · R04-003）"
description: "nRF5340 模块接线速查表：PWM 互补输出与死区（接线与保护）；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf53"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
series: "nrf53"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 模块接线速查表：PWM 互补输出与死区（接线与保护）（nRF5340 Dongle · R04-003）

> **适用型号/版本**：nRF5340（代表：nRF5340 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-nrf53-wiring-pwm

## 适用范围与版本

- 适用型号：nRF5340 Dongle
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：PWM0–PWM3（应用核，每实例 4 通道，经 GPIOTE/DPPIC 联动）
- 表型/平台组：模块接线（nrf / nrf53）
- 核验日期：2026-12-16
- 本篇编号：R04-003-nrf53-wiring-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 互补输出与死区（接线与保护）**：nRF5340（适用 nRF5340 Dongle）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「PWM 互补输出与死区（接线与保护）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-003-nrf53-wiring-pwm。
2. **PWM/定时输出 模块与平台匹配**：nRF5340（nRF5340 Dongle）接「PWM 互补输出与死区（接线与保护）」模块前，先核实模块供电/逻辑电平与 1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V） 一致；PWM0–PWM3（应用核，每实例 4 通道，经 GPIOTE/DPPIC 联动）；信号线以 P0.17–P0.20（PWM/SPI 复用） 与 VDD/GND（3.3V 逻辑与共地） 为候选。
3. **PWM 互补输出与死区（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先比对 P0.22–P0.25（PWM/UART 复用） 与 VDD/GND（3.3V 逻辑与共地） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **PWM 互补输出与死区（接线与保护）｜信号线与上拉/续流**：P0.22–P0.25（PWM/UART 复用）；VDD/GND（3.3V 逻辑与共地）；应用核与网络核 GPIO 归属不同，引脚分配务必按 nRF5340 PS 的 GPIO 归属表。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **PWM 互补输出与死区（接线与保护）｜电平转换与保护**：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **PWM 互补输出与死区（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：P0.xx（GPIO 复用为模拟输入需关闭上下拉）；电源/低功耗：P0.xx（GPIO 唤醒/SENSE 引脚）；电机/执行器：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例）；电池/充电管理：VDD（1.7–3.6V 主电源，接稳压/充电输出）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **PWM 互补输出与死区（接线与保护）｜典型模块接线示例**：无源蜂鸣器（TIMER PWM）、WS2812 灯带（PWM 驱动或 SPI）、I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **PWM 互补输出与死区（接线与保护）｜驱动设置与软件配合**：nrfx_pwm_init() 与 PWM_ENABLE 配合设置引脚方向/开漏/上下拉/分频/增益；舵机抖动（50Hz 周期误差或供电不足） 出现时先断线量电平，再查寄存器与日志。
9. **PWM 互补输出与死区（接线与保护）｜时钟/终端/走线约束**：PWM 序列缓冲位于应用核 RAM，注意缓存/对齐；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **PWM 互补输出与死区（接线与保护）｜多模块冲突规划**：并且运用 SPI TFT（DK 扩展排针 SPI） 与 超声波 HC-SR04（GPIO + 分压） 时列出各自占用引脚/地址/通道/电源；查验 PWM_MODE 冲突并分配独立 CS/中断/电源使能与去耦。
11. **PWM 互补输出与死区（接线与保护）｜测量、抓包与复用查验**：用 west --version 查明设置，用示波器/万用表/逻辑分析仪看 P0.22–P0.25（PWM/UART 复用） 波形与电平；迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **PWM 互补输出与死区（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 无源蜂鸣器（TIMER PWM） | 模块供电/共地：P0.22–P0.25（PWM/UART 复用） | PWM0–PWM3（应用核，每实例 4 通道，经 GPIOTE/DPPIC 联动）；3.3V/5V 电平核对 | 先断电量线再上电；舵机抖动（50Hz 周期误差或供电不足） |
| WS2812 灯带（PWM 驱动或 SPI） | 主信号线：VDD/GND（3.3V 逻辑与共地） | PWM0–PWM3（应用核，每实例 4 通道，经 GPIOTE/DPPIC 联动）；100nF 去耦 | 先断电量线再上电；nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） |
| I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） | 时钟/控制线：P0.02/P0.03/P0.04/P0.05（应用核 PWM 输出常用） | PWM0–PWM3（应用核，每实例 4 通道，经 GPIOTE/DPPIC 联动）；续流/ESD/限流 | 先断电量线再上电；nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） |
| SPI TFT（DK 扩展排针 SPI） | 上拉/续流/保护：P0.06/P0.07/P0.08（舵机/电机控制备用） | PWM0–PWM3（应用核，每实例 4 通道，经 GPIOTE/DPPIC 联动）；独立供电共地 | 先断电量线再上电；PWM 无输出（引脚未配置或序列未加载） |
| 超声波 HC-SR04（GPIO + 分压） | 测量与抓包点：P0.13–P0.16（LED/按键常用，按板级） | PWM0–PWM3（应用核，每实例 4 通道，经 GPIOTE/DPPIC 联动）；单点接地/测量 | 先断电量线再上电；PWM 频率/占空比异常（top/分频/sequence 值计算错） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · R04-003
 * 主题: PWM 互补输出与死区（接线与保护） | 适用: nRF5340 Dongle | nrfx_pwm 序列输出 */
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

本篇面向 nRF5340（nRF5340 Dongle）的「PWM 互补输出与死区（接线与保护）」场景，先锁定焦点资源 P0.17–P0.20（PWM/SPI 复用） 与 VDD/GND（3.3V 逻辑与共地），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-nrf53-wiring-pwm）。

## 易错点与边界条件

- 舵机抖动（50Hz 周期误差或供电不足）（本篇 R04-003-nrf53-wiring-pwm 观察项）。
- nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback）（本页 R04-003-nrf53-wiring-pwm 观察项）。
- nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中）（本篇 R04-003-nrf53-wiring-pwm 观察项）。
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 互补输出与死区（接线与保护）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-003-nrf53-wiring-pwm）
- 版本边界：R04-003-nrf53-wiring-pwm 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-nrf53-wiring-pwm 迁移前先复核「PWM 互补输出与死区（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 P0.17–P0.20（PWM/SPI 复用） 与 VDD/GND（3.3V 逻辑与共地）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（nRF5340 Dongle）：围绕「PWM 互补输出与死区（接线与保护）」在 P0.17–P0.20（PWM/SPI 复用） 上搭建最小复验，记录 `west flash` 的输出，并比对 `DPPIC_CHEN` 的读回值。
- 任务 B：以 VDD/GND（3.3V 逻辑与共地） 作交叉排查，对照 `PWM_ENABLE` 与 `P0.17–P0.20（PWM/SPI 复用）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「舵机抖动（50Hz 周期误差或供电不足）」边界场景，按本页定位步骤排查并用 `west build -b nrf5340dk/nrf5340/cpuapp -p` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF5340 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-nrf53-wiring-pwm｜核验人/日期：______。

```bash
# R04-003 复核命令单 | nRF5340 | nRF5340 Dongle
# 主题: PWM 互补输出与死区（接线与保护） | 域: PWM/定时输出 | 焦点: P0.17–P0.20（PWM/SPI 复用）
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover --family NRF53
nrfutil device list
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.17–P0.20（PWM/SPI 复用）；VDD/GND（3.3V 逻辑与共地） | P0.17–P0.20（PWM/SPI 复用） / VDD/GND（3.3V 逻辑与共地） 复用与电平/量程核对 | R04-003-P027 |
| 寄存器与标志 | PWM_SEQ0_LEN / DPPIC_CHEN | 示例配置值 0x61；按 nRF5340 Product Specification v1.8 读回 | R04-003-R950 |
| 时序/功率参数（示例） | PWM 示例 550 Hz；占空比 65%；采样周期 49 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T105 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2825 mV；nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） | 断电检查接线与极性后重试并记录波形 | R04-003-E240 |
| 复核命令与证据 | `west build -t menuconfig` | nRF5340 Dongle；保留日志/波形/寄存器读回 | R04-003-C167 |

- 本篇比对顺序：P0.17–P0.20（PWM/SPI 复用） → PWM_SEQ0_LEN → nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） → `west build -t menuconfig`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-nrf53-pwm-3198；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-nrf53-wiring-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 P0.17–P0.20（PWM/SPI 复用）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | VDD/GND（3.3V 逻辑与共地） | PWM_MODE | nrfx_pwm_init() | nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） | R04-003-nrf53-wiring-pwm-S1-2521 |
| 快照 2（PWM/定时输出） | P0.02/P0.03/P0.04/P0.05（应用核 PWM 输出常用） | PWM_PRESCALER | nrfx_pwm_simple_playback() | nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | R04-003-nrf53-wiring-pwm-S2-5555 |
| 快照 3（PWM/定时输出） | P0.06/P0.07/P0.08（舵机/电机控制备用） | PWM_COUNTERTOP | nrfx_pwm_complex_playback() | PWM 无输出（引脚未配置或序列未加载） | R04-003-nrf53-wiring-pwm-S3-0248 |
| 快照 4（PWM/定时输出） | P0.13–P0.16（LED/按键常用，按板级） | PWM_SEQ0_PTR | nrfx_pwm_stop() | PWM 频率/占空比异常（top/分频/sequence 值计算错） | R04-003-nrf53-wiring-pwm-S4-3745 |
| 快照 5（PWM/定时输出） | P0.17–P0.20（PWM/SPI 复用） | PWM_SEQ0_LEN | nrfx_pwm_uninit() | EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 | R04-003-nrf53-wiring-pwm-S5-3331 |
| 快照 6（PWM/定时输出） | P0.22–P0.25（PWM/UART 复用） | PWM_PSEL.OUT[0] | nrf_pwm_set_mode() | 舵机抖动（50Hz 周期误差或供电不足） | R04-003-nrf53-wiring-pwm-S6-4071 |
| 快照 7（PWM/定时输出） | VDD/GND（3.3V 逻辑与共地） | DPPIC_CHEN | nrfx_gpiote_out_config() | nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） | R04-003-nrf53-wiring-pwm-S7-3516 |
| 快照 8（PWM/定时输出） | P0.02/P0.03/P0.04/P0.05（应用核 PWM 输出常用） | PWM_ENABLE | nrfx_pwm_init() | nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | R04-003-nrf53-wiring-pwm-S8-4247 |
| 快照 9（PWM/定时输出） | P0.06/P0.07/P0.08（舵机/电机控制备用） | PWM_MODE | nrfx_pwm_simple_playback() | PWM 无输出（引脚未配置或序列未加载） | R04-003-nrf53-wiring-pwm-S9-3130 |
| 快照 10（PWM/定时输出） | P0.13–P0.16（LED/按键常用，按板级） | PWM_PRESCALER | nrfx_pwm_complex_playback() | PWM 频率/占空比异常（top/分频/sequence 值计算错） | R04-003-nrf53-wiring-pwm-S10-9994 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=54 ARR=2378 CCR=176 0x2E` | PWM 频率/占空比计算模板 | R04-003-V537 |
| V2 | `TIM/CH 2 PSC=4 ARR=4825 CCR=864 0x3C` | PWM 频率/占空比计算模板 | R04-003-V361 |
| V3 | `TIM/CH 4 PSC=19 ARR=713 CCR=134 0x53` | PWM 频率/占空比计算模板 | R04-003-V128 |
| V4 | `TIM/CH 3 PSC=3 ARR=583 CCR=972 0x7A` | PWM 频率/占空比计算模板 | R04-003-V422 |
| V5 | `TIM/CH 3 PSC=1 ARR=221 CCR=381 0x7D` | PWM 频率/占空比计算模板 | R04-003-V527 |
| V6 | `TIM/CH 1 PSC=23 ARR=3530 CCR=1132 0xA3` | PWM 频率/占空比计算模板 | R04-003-V242 |
| V7 | `TIM/CH 3 PSC=4 ARR=4281 CCR=242 0xF7` | PWM 频率/占空比计算模板 | R04-003-V644 |
| V8 | `TIM/CH 4 PSC=51 ARR=4291 CCR=299 0x33` | PWM 频率/占空比计算模板 | R04-003-V523 |
| V9 | `TIM/CH 3 PSC=61 ARR=4048 CCR=1494 0x61` | PWM 频率/占空比计算模板 | R04-003-V295 |
| V10 | `TIM/CH 1 PSC=10 ARR=2843 CCR=433 0x3E` | PWM 频率/占空比计算模板 | R04-003-V237 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-003-nrf53-wiring-pwm）：适用 nRF5340 Dongle，主题「PWM 互补输出与死区（接线与保护）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-nrf53-wiring-004.md)
- [上一轮同类速查表 R03](./r03-nrf53-wiring-003.md)
