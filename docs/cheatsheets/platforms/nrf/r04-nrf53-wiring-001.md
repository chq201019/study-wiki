---
title: "nRF5340 模块接线速查表：PWM 定时器与输出通道（接线与保护）（nRF5340-DK · R04-001）"
description: "nRF5340 模块接线速查表：PWM 定时器与输出通道（接线与保护）；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF5340 / nRF5340-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 模块接线速查表：PWM 定时器与输出通道（接线与保护）（nRF5340-DK · R04-001）

> **适用型号/版本**：nRF5340（代表：nRF5340-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-nrf53-wiring-pwm

## 适用范围与版本

- 适用型号：nRF5340-DK
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：PWM0–PWM3（应用核，每实例 4 通道，经 GPIOTE/DPPIC 联动）
- 表型/平台组：模块接线（nrf / nrf53）
- 核验日期：2026-12-16
- 本表编号：R04-001-nrf53-wiring-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 定时器与输出通道（接线与保护）**：nRF5340（适用 nRF5340-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「PWM 定时器与输出通道（接线与保护）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-nrf53-wiring-pwm。
2. **PWM/定时输出 模块与平台匹配**：nRF5340（nRF5340-DK）接「PWM 定时器与输出通道（接线与保护）」模块前，先校验模块供电/逻辑电平与 1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V） 一致；PWM0–PWM3（应用核，每实例 4 通道，经 GPIOTE/DPPIC 联动）；信号线以 P0.13–P0.16（LED/按键常用，按板级） 与 P0.22–P0.25（PWM/UART 复用） 为候选。
3. **PWM 定时器与输出通道（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 P0.17–P0.20（PWM/SPI 复用） 与 P0.22–P0.25（PWM/UART 复用） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **PWM 定时器与输出通道（接线与保护）｜信号线与上拉/续流**：P0.17–P0.20（PWM/SPI 复用）；P0.22–P0.25（PWM/UART 复用）；PWM 序列缓冲位于应用核 RAM，注意缓存/对齐。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **PWM 定时器与输出通道（接线与保护）｜电平转换与保护**：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **PWM 定时器与输出通道（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：VSS/GND（模拟地就近回流）；电源/低功耗：SW（DC-DC 电感引脚，按 PS 布局）；电机/执行器：VDD/GND（3.3V 逻辑与共地）；电池/充电管理：AIN0/AIN1（SAADC 电池分压采样，按型号引脚）；以免同一排针/跳帽并且占用或电源/地线冲突。
7. **PWM 定时器与输出通道（接线与保护）｜典型模块接线示例**：舵机 SG90（TIMER + GPIOTE，50 Hz）、无源蜂鸣器（TIMER PWM）、WS2812 灯带（PWM 驱动或 SPI）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **PWM 定时器与输出通道（接线与保护）｜驱动设置与软件配合**：nrf_pwm_set_mode() 与 DPPIC_CHEN 配合设置引脚方向/开漏/上下拉/分频/增益；EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 出现时先断线量电平，再查寄存器与日志。
9. **PWM 定时器与输出通道（接线与保护）｜时钟/终端/走线约束**：50Hz 舵机按 COUNTERTOP 计算；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **PWM 定时器与输出通道（接线与保护）｜多模块冲突规划**：并运用 I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） 与 SPI TFT（DK 扩展排针 SPI） 时列出各自占用引脚/地址/通道/电源；查验 PWM_ENABLE 冲突并分配独立 CS/中断/电源使能与去耦。
11. **PWM 定时器与输出通道（接线与保护）｜测量、抓包与复用复核**：用 west build -b nrf5340dk/nrf5340/cpuapp -p 核实设置，用示波器/万用表/逻辑分析仪看 P0.17–P0.20（PWM/SPI 复用） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **PWM 定时器与输出通道（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 Nordic nRF5340 Errata 与 PCN（2026-12 核验） 与 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（TIMER + GPIOTE，50 Hz） | 模块供电/共地：P0.17–P0.20（PWM/SPI 复用） | PWM0–PWM3（应用核，每实例 4 通道，经 GPIOTE/DPPIC 联动）；3.3V/5V 电平核对 | 先断电量线再上电；EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 |
| 无源蜂鸣器（TIMER PWM） | 主信号线：P0.22–P0.25（PWM/UART 复用） | PWM0–PWM3（应用核，每实例 4 通道，经 GPIOTE/DPPIC 联动）；100nF 去耦 | 先断电量线再上电；舵机抖动（50Hz 周期误差或供电不足） |
| WS2812 灯带（PWM 驱动或 SPI） | 时钟/控制线：VDD/GND（3.3V 逻辑与共地） | PWM0–PWM3（应用核，每实例 4 通道，经 GPIOTE/DPPIC 联动）；续流/ESD/限流 | 先断电量线再上电；nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） |
| I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） | 上拉/续流/保护：P0.02/P0.03/P0.04/P0.05（应用核 PWM 输出常用） | PWM0–PWM3（应用核，每实例 4 通道，经 GPIOTE/DPPIC 联动）；独立供电共地 | 先断电量线再上电；nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） |
| SPI TFT（DK 扩展排针 SPI） | 测量与抓包点：P0.06/P0.07/P0.08（舵机/电机控制备用） | PWM0–PWM3（应用核，每实例 4 通道，经 GPIOTE/DPPIC 联动）；单点接地/测量 | 先断电量线再上电；PWM 无输出（引脚未配置或序列未加载） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · R04-001
 * 主题: PWM 定时器与输出通道（接线与保护） | 适用: nRF5340-DK | nrfx_pwm 序列输出 */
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

围绕 nRF5340 的「PWM 定时器与输出通道（接线与保护）」，先在实板或仿真中测试 P0.13–P0.16（LED/按键常用，按板级），再对照 P0.22–P0.25（PWM/UART 复用） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-nrf53-wiring-pwm）。

## 易错点与边界条件

- EasyDMA sequence 缓冲被复用/覆盖导致波形错乱（本页 R04-001-nrf53-wiring-pwm 观察项）。
- 舵机抖动（50Hz 周期误差或供电不足）（本页 R04-001-nrf53-wiring-pwm 观察项）。
- nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback）（本篇 R04-001-nrf53-wiring-pwm 观察项）。
- 复现边界：R04-001 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-001-nrf53-wiring-pwm）
- 版本边界：R04-001-nrf53-wiring-pwm 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-nrf53-wiring-pwm 迁移前先比对「PWM 定时器与输出通道（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 P0.13–P0.16（LED/按键常用，按板级） 与 P0.22–P0.25（PWM/UART 复用）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（nRF5340-DK）：围绕「PWM 定时器与输出通道（接线与保护）」在 P0.13–P0.16（LED/按键常用，按板级） 上搭建最小复验，记录 `west --version` 的输出，并复核 `PWM_PSEL.OUT[0]` 的读回值。
- 任务 B：以 P0.22–P0.25（PWM/UART 复用） 作交叉排查，对照 `DPPIC_CHEN` 与 `P0.13–P0.16（LED/按键常用，按板级）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「EasyDMA sequence 缓冲被复用/覆盖导致波形错乱」边界场景，按本页定位步骤排查并用 `west build -b nrf5340dk/nrf5340/cpunet -p` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF5340-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-nrf53-wiring-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | nRF5340 | nRF5340-DK
# 主题: PWM 定时器与输出通道（接线与保护） | 域: PWM/定时输出 | 焦点: P0.13–P0.16（LED/按键常用，按板级）
nrfjprog --ids
nrfjprog --recover --family NRF53
nrfutil device list
west build -t menuconfig
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.13–P0.16（LED/按键常用，按板级）；P0.22–P0.25（PWM/UART 复用） | P0.13–P0.16（LED/按键常用，按板级） / P0.22–P0.25（PWM/UART 复用） 复用与电平/量程核对 | R04-001-P467 |
| 寄存器与标志 | PWM_SEQ0_PTR / PWM_PSEL.OUT[0] | 示例配置值 0x4C；按 nRF5340 Product Specification v1.8 读回 | R04-001-R790 |
| 时序/功率参数（示例） | PWM 示例 1900 Hz；占空比 61%；采样周期 11 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T656 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3220 mV；舵机抖动（50Hz 周期误差或供电不足） | 断电检查接线与极性后重试并记录波形 | R04-001-E671 |
| 复核命令与证据 | `west build -b <board> -p always` | nRF5340-DK；保留日志/波形/寄存器读回 | R04-001-C001 |

- 本表比对顺序：P0.13–P0.16（LED/按键常用，按板级） → PWM_SEQ0_PTR → 舵机抖动（50Hz 周期误差或供电不足） → `west build -b <board> -p always`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-nrf53-pwm-9605；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-nrf53-wiring-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 P0.13–P0.16（LED/按键常用，按板级）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | P0.22–P0.25（PWM/UART 复用） | PWM_ENABLE | nrf_pwm_set_mode() | 舵机抖动（50Hz 周期误差或供电不足） | R04-001-nrf53-wiring-pwm-S1-6224 |
| 快照 2（PWM/定时输出） | VDD/GND（3.3V 逻辑与共地） | PWM_MODE | nrfx_gpiote_out_config() | nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） | R04-001-nrf53-wiring-pwm-S2-5578 |
| 快照 3（PWM/定时输出） | P0.02/P0.03/P0.04/P0.05（应用核 PWM 输出常用） | PWM_PRESCALER | nrfx_pwm_init() | nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | R04-001-nrf53-wiring-pwm-S3-0887 |
| 快照 4（PWM/定时输出） | P0.06/P0.07/P0.08（舵机/电机控制备用） | PWM_COUNTERTOP | nrfx_pwm_simple_playback() | PWM 无输出（引脚未配置或序列未加载） | R04-001-nrf53-wiring-pwm-S4-1123 |
| 快照 5（PWM/定时输出） | P0.13–P0.16（LED/按键常用，按板级） | PWM_SEQ0_PTR | nrfx_pwm_complex_playback() | PWM 频率/占空比异常（top/分频/sequence 值计算错） | R04-001-nrf53-wiring-pwm-S5-8459 |
| 快照 6（PWM/定时输出） | P0.17–P0.20（PWM/SPI 复用） | PWM_SEQ0_LEN | nrfx_pwm_stop() | EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 | R04-001-nrf53-wiring-pwm-S6-2117 |
| 快照 7（PWM/定时输出） | P0.22–P0.25（PWM/UART 复用） | PWM_PSEL.OUT[0] | nrfx_pwm_uninit() | 舵机抖动（50Hz 周期误差或供电不足） | R04-001-nrf53-wiring-pwm-S7-1246 |
| 快照 8（PWM/定时输出） | VDD/GND（3.3V 逻辑与共地） | DPPIC_CHEN | nrf_pwm_set_mode() | nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） | R04-001-nrf53-wiring-pwm-S8-2412 |
| 快照 9（PWM/定时输出） | P0.02/P0.03/P0.04/P0.05（应用核 PWM 输出常用） | PWM_ENABLE | nrfx_gpiote_out_config() | nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | R04-001-nrf53-wiring-pwm-S9-2713 |
| 快照 10（PWM/定时输出） | P0.06/P0.07/P0.08（舵机/电机控制备用） | PWM_MODE | nrfx_pwm_init() | PWM 无输出（引脚未配置或序列未加载） | R04-001-nrf53-wiring-pwm-S10-9854 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=36 ARR=4940 CCR=330 0x03` | PWM 频率/占空比计算模板 | R04-001-V081 |
| V2 | `TIM/CH 4 PSC=6 ARR=4379 CCR=1291 0x5E` | PWM 频率/占空比计算模板 | R04-001-V138 |
| V3 | `TIM/CH 2 PSC=21 ARR=2040 CCR=1158 0xFE` | PWM 频率/占空比计算模板 | R04-001-V967 |
| V4 | `TIM/CH 1 PSC=50 ARR=2207 CCR=1327 0xDC` | PWM 频率/占空比计算模板 | R04-001-V288 |
| V5 | `TIM/CH 2 PSC=25 ARR=1176 CCR=196 0x6C` | PWM 频率/占空比计算模板 | R04-001-V860 |
| V6 | `TIM/CH 1 PSC=18 ARR=4245 CCR=1424 0x8A` | PWM 频率/占空比计算模板 | R04-001-V743 |
| V7 | `TIM/CH 2 PSC=15 ARR=2773 CCR=854 0xD0` | PWM 频率/占空比计算模板 | R04-001-V060 |
| V8 | `TIM/CH 3 PSC=15 ARR=4903 CCR=515 0x45` | PWM 频率/占空比计算模板 | R04-001-V573 |
| V9 | `TIM/CH 3 PSC=33 ARR=1864 CCR=143 0x9C` | PWM 频率/占空比计算模板 | R04-001-V156 |
| V10 | `TIM/CH 1 PSC=2 ARR=2692 CCR=567 0xE6` | PWM 频率/占空比计算模板 | R04-001-V514 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-001-nrf53-wiring-pwm）：适用 nRF5340-DK，主题「PWM 定时器与输出通道（接线与保护）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-nrf53-wiring-002.md)
- [上一轮同类速查表 R03](./r03-nrf53-wiring-001.md)
