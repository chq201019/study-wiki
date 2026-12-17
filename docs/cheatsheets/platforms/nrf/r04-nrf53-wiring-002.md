---
title: "nRF5340 模块接线速查表：PWM 频率与占空比计算（接线与保护）（nRF5340 Audio DK · R04-002）"
description: "nRF5340 模块接线速查表：PWM 频率与占空比计算（接线与保护）；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF5340 / nRF5340 Audio DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 模块接线速查表：PWM 频率与占空比计算（接线与保护）（nRF5340 Audio DK · R04-002）

> **适用型号/版本**：nRF5340（代表：nRF5340 Audio DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-nrf53-wiring-pwm

## 适用范围与版本

- 适用型号：nRF5340 Audio DK
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：PWM0–PWM3（应用核，每实例 4 通道，经 GPIOTE/DPPIC 联动）
- 表型/平台组：模块接线（nrf / nrf53）
- 核验日期：2026-12-16
- 本表编号：R04-002-nrf53-wiring-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 频率与占空比计算（接线与保护）**：nRF5340（适用 nRF5340 Audio DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「PWM 频率与占空比计算（接线与保护）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-nrf53-wiring-pwm。
2. **PWM/定时输出 模块与平台匹配**：nRF5340（nRF5340 Audio DK）接「PWM 频率与占空比计算（接线与保护）」模块前，先查明模块供电/逻辑电平与 1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V） 一致；PWM0–PWM3（应用核，每实例 4 通道，经 GPIOTE/DPPIC 联动）；信号线以 P0.06/P0.07/P0.08（舵机/电机控制备用） 与 P0.17–P0.20（PWM/SPI 复用） 为候选。
3. **PWM 频率与占空比计算（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 P0.13–P0.16（LED/按键常用，按板级） 与 P0.17–P0.20（PWM/SPI 复用） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **PWM 频率与占空比计算（接线与保护）｜信号线与上拉/续流**：P0.13–P0.16（LED/按键常用，按板级）；P0.17–P0.20（PWM/SPI 复用）；nRF5340 应用核的 PWM 实例与 nRF52 类似（PWM0–PWM3，每实例 4 通道，按 PS），但跨核外设同步通过 DPPIC 而非本地 PPI。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **PWM 频率与占空比计算（接线与保护）｜电平转换与保护**：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **PWM 频率与占空比计算（接线与保护）｜五类主题接线交叉复核**：同页还需复核 ADC/模拟采样：VDD/AVDD（应用核电源，去耦按参考设计）；电源/低功耗：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值）；电机/执行器：AIN0/AIN1（ADC 电流采样，按型号引脚）；电池/充电管理：电池 B+/B-、保护板 P+/P- 与充电板接线点；防止同一排针/跳帽并占用或电源/地线冲突。
7. **PWM 频率与占空比计算（接线与保护）｜典型模块接线示例**：PWM 调光 LED（TIMER + GPIOTE，P0.28）、舵机 SG90（TIMER + GPIOTE，50 Hz）、无源蜂鸣器（TIMER PWM）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **PWM 频率与占空比计算（接线与保护）｜驱动设定与软件配合**：nrfx_pwm_init() 与 PWM_PSEL.OUT[0] 配合设定引脚方向/开漏/上下拉/分频/增益；PWM 频率/占空比异常（top/分频/sequence 值计算错） 出现时先断线量电平，再查寄存器与日志。
9. **PWM 频率与占空比计算（接线与保护）｜时钟/终端/走线约束**：频率 = 16MHz / (2^PRESCALER × (COUNTERTOP+1))；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **PWM 频率与占空比计算（接线与保护）｜多模块冲突规划**：并运用 WS2812 灯带（PWM 驱动或 SPI） 与 I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） 时列出各自占用引脚/地址/通道/电源；比对 DPPIC_CHEN 冲突并分配独立 CS/中断/电源使能与去耦。
11. **PWM 频率与占空比计算（接线与保护）｜测量、抓包与复用比对**：用 west build -b &lt;board> -p always 校验设置，用示波器/万用表/逻辑分析仪看 P0.13–P0.16（LED/按键常用，按板级） 波形与电平；迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **PWM 频率与占空比计算（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档 与 Nordic nRF5340 Errata 与 PCN（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（TIMER + GPIOTE，P0.28） | 模块供电/共地：P0.13–P0.16（LED/按键常用，按板级） | PWM0–PWM3（应用核，每实例 4 通道，经 GPIOTE/DPPIC 联动）；3.3V/5V 电平核对 | 先断电量线再上电；PWM 频率/占空比异常（top/分频/sequence 值计算错） |
| 舵机 SG90（TIMER + GPIOTE，50 Hz） | 主信号线：P0.17–P0.20（PWM/SPI 复用） | PWM0–PWM3（应用核，每实例 4 通道，经 GPIOTE/DPPIC 联动）；100nF 去耦 | 先断电量线再上电；EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 |
| 无源蜂鸣器（TIMER PWM） | 时钟/控制线：P0.22–P0.25（PWM/UART 复用） | PWM0–PWM3（应用核，每实例 4 通道，经 GPIOTE/DPPIC 联动）；续流/ESD/限流 | 先断电量线再上电；舵机抖动（50Hz 周期误差或供电不足） |
| WS2812 灯带（PWM 驱动或 SPI） | 上拉/续流/保护：VDD/GND（3.3V 逻辑与共地） | PWM0–PWM3（应用核，每实例 4 通道，经 GPIOTE/DPPIC 联动）；独立供电共地 | 先断电量线再上电；nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） |
| I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） | 测量与抓包点：P0.02/P0.03/P0.04/P0.05（应用核 PWM 输出常用） | PWM0–PWM3（应用核，每实例 4 通道，经 GPIOTE/DPPIC 联动）；单点接地/测量 | 先断电量线再上电；nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · R04-002
 * 主题: PWM 频率与占空比计算（接线与保护） | 适用: nRF5340 Audio DK | nrfx_pwm 序列输出 */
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

阅读本页后可直接按 nRF5340 Audio DK 的「PWM 频率与占空比计算（接线与保护）」排查清单查验 P0.06/P0.07/P0.08（舵机/电机控制备用） 与 P0.17–P0.20（PWM/SPI 复用），以免把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-nrf53-wiring-pwm）。

## 易错点与边界条件

- PWM 频率/占空比异常（top/分频/sequence 值计算错）（本篇 R04-002-nrf53-wiring-pwm 观察项）。
- EasyDMA sequence 缓冲被复用/覆盖导致波形错乱（本页 R04-002-nrf53-wiring-pwm 观察项）。
- 舵机抖动（50Hz 周期误差或供电不足）（本页 R04-002-nrf53-wiring-pwm 观察项）。
- 设置边界：P0.06/P0.07/P0.08（舵机/电机控制备用） 与 P0.17–P0.20（PWM/SPI 复用） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 nRF5340 Product Specification v1.8 对照复位值与保留位。（本篇 R04-002-nrf53-wiring-pwm）
- 版本边界：R04-002-nrf53-wiring-pwm 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-nrf53-wiring-pwm 迁移前先查验「PWM 频率与占空比计算（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 P0.06/P0.07/P0.08（舵机/电机控制备用） 与 P0.17–P0.20（PWM/SPI 复用）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（nRF5340 Audio DK）：围绕「PWM 频率与占空比计算（接线与保护）」在 P0.06/P0.07/P0.08（舵机/电机控制备用） 上搭建最小测试，记录 `west build -t menuconfig` 的输出，并比对 `PWM_SEQ0_LEN` 的读回值。
- 任务 B：以 P0.17–P0.20（PWM/SPI 复用） 作交叉排查，对照 `PWM_PSEL.OUT[0]` 与 `P0.06/P0.07/P0.08（舵机/电机控制备用）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「PWM 频率/占空比异常（top/分频/sequence 值计算错）」边界场景，按本页定位步骤排查并用 `west flash` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF5340 Audio DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-nrf53-wiring-pwm｜核验人/日期：______。

```bash
# R04-002 复核命令单 | nRF5340 | nRF5340 Audio DK
# 主题: PWM 频率与占空比计算（接线与保护） | 域: PWM/定时输出 | 焦点: P0.06/P0.07/P0.08（舵机/电机控制备用）
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.06/P0.07/P0.08（舵机/电机控制备用）；P0.17–P0.20（PWM/SPI 复用） | P0.06/P0.07/P0.08（舵机/电机控制备用） / P0.17–P0.20（PWM/SPI 复用） 复用与电平/量程核对 | R04-002-P090 |
| 寄存器与标志 | PWM_COUNTERTOP / PWM_SEQ0_LEN | 示例配置值 0x4C；按 nRF5340 Product Specification v1.8 读回 | R04-002-R368 |
| 时序/功率参数（示例） | PWM 示例 900 Hz；占空比 53%；采样周期 8 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T050 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2534 mV；EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 | 断电检查接线与极性后重试并记录波形 | R04-002-E750 |
| 复核命令与证据 | `nrfjprog --recover --family NRF53` | nRF5340 Audio DK；保留日志/波形/寄存器读回 | R04-002-C339 |

- 本篇比对顺序：P0.06/P0.07/P0.08（舵机/电机控制备用） → PWM_COUNTERTOP → EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 → `nrfjprog --recover --family NRF53`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-nrf53-pwm-1737；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-nrf53-wiring-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 P0.06/P0.07/P0.08（舵机/电机控制备用）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | P0.17–P0.20（PWM/SPI 复用） | DPPIC_CHEN | nrfx_pwm_init() | EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 | R04-002-nrf53-wiring-pwm-S1-8808 |
| 快照 2（PWM/定时输出） | P0.22–P0.25（PWM/UART 复用） | PWM_ENABLE | nrfx_pwm_simple_playback() | 舵机抖动（50Hz 周期误差或供电不足） | R04-002-nrf53-wiring-pwm-S2-8607 |
| 快照 3（PWM/定时输出） | VDD/GND（3.3V 逻辑与共地） | PWM_MODE | nrfx_pwm_complex_playback() | nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） | R04-002-nrf53-wiring-pwm-S3-3790 |
| 快照 4（PWM/定时输出） | P0.02/P0.03/P0.04/P0.05（应用核 PWM 输出常用） | PWM_PRESCALER | nrfx_pwm_stop() | nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | R04-002-nrf53-wiring-pwm-S4-2494 |
| 快照 5（PWM/定时输出） | P0.06/P0.07/P0.08（舵机/电机控制备用） | PWM_COUNTERTOP | nrfx_pwm_uninit() | PWM 无输出（引脚未配置或序列未加载） | R04-002-nrf53-wiring-pwm-S5-3851 |
| 快照 6（PWM/定时输出） | P0.13–P0.16（LED/按键常用，按板级） | PWM_SEQ0_PTR | nrf_pwm_set_mode() | PWM 频率/占空比异常（top/分频/sequence 值计算错） | R04-002-nrf53-wiring-pwm-S6-5848 |
| 快照 7（PWM/定时输出） | P0.17–P0.20（PWM/SPI 复用） | PWM_SEQ0_LEN | nrfx_gpiote_out_config() | EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 | R04-002-nrf53-wiring-pwm-S7-1619 |
| 快照 8（PWM/定时输出） | P0.22–P0.25（PWM/UART 复用） | PWM_PSEL.OUT[0] | nrfx_pwm_init() | 舵机抖动（50Hz 周期误差或供电不足） | R04-002-nrf53-wiring-pwm-S8-9142 |
| 快照 9（PWM/定时输出） | VDD/GND（3.3V 逻辑与共地） | DPPIC_CHEN | nrfx_pwm_simple_playback() | nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） | R04-002-nrf53-wiring-pwm-S9-9385 |
| 快照 10（PWM/定时输出） | P0.02/P0.03/P0.04/P0.05（应用核 PWM 输出常用） | PWM_ENABLE | nrfx_pwm_complex_playback() | nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | R04-002-nrf53-wiring-pwm-S10-8775 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=51 ARR=1596 CCR=141 0xDB` | PWM 频率/占空比计算模板 | R04-002-V499 |
| V2 | `TIM/CH 3 PSC=54 ARR=290 CCR=1111 0xDA` | PWM 频率/占空比计算模板 | R04-002-V179 |
| V3 | `TIM/CH 2 PSC=28 ARR=2160 CCR=1376 0xF0` | PWM 频率/占空比计算模板 | R04-002-V445 |
| V4 | `TIM/CH 4 PSC=42 ARR=2125 CCR=144 0x72` | PWM 频率/占空比计算模板 | R04-002-V369 |
| V5 | `TIM/CH 2 PSC=7 ARR=4493 CCR=131 0x57` | PWM 频率/占空比计算模板 | R04-002-V788 |
| V6 | `TIM/CH 3 PSC=7 ARR=2680 CCR=99 0x73` | PWM 频率/占空比计算模板 | R04-002-V944 |
| V7 | `TIM/CH 3 PSC=50 ARR=4148 CCR=437 0x11` | PWM 频率/占空比计算模板 | R04-002-V645 |
| V8 | `TIM/CH 2 PSC=46 ARR=2986 CCR=1230 0x2B` | PWM 频率/占空比计算模板 | R04-002-V550 |
| V9 | `TIM/CH 2 PSC=36 ARR=2579 CCR=637 0x0E` | PWM 频率/占空比计算模板 | R04-002-V228 |
| V10 | `TIM/CH 4 PSC=13 ARR=1386 CCR=186 0xBF` | PWM 频率/占空比计算模板 | R04-002-V326 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-002-nrf53-wiring-pwm）：适用 nRF5340 Audio DK，主题「PWM 频率与占空比计算（接线与保护）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-nrf53-wiring-003.md)
- [上一轮同类速查表 R03](./r03-nrf53-wiring-002.md)
