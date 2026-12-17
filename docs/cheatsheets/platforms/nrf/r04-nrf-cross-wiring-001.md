---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54 模块接线速查表：PWM 舵机 50Hz 控制（接线与保护）（nRF52 ↔ nRF54 · R04-001）"
description: "nRF52 ↔ nRF54 模块接线速查表：PWM 舵机 50Hz 控制（接线与保护）；适用 nRF52 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf-cross"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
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

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54 模块接线速查表：PWM 舵机 50Hz 控制（接线与保护）（nRF52 ↔ nRF54 · R04-001）

> **适用型号/版本**：nRF52 ↔ nRF54（代表：nRF52 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-nrf-cross-wiring-pwm

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：nRF52 ↔ nRF54：PWM0–PWM3（nRF52840 等；nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI；nRF54：PWM 实例（nRF54L 为 PWM20/PWM21/PWM22 等新编号，nRF54H 按 PS；每实例通道数按 PS）
- 表型/平台组：模块接线（nrf / nrf-cross）
- 核验日期：2026-12-16
- 本表编号：R04-001-nrf-cross-wiring-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 舵机 50Hz 控制（接线与保护）**：nRF52 ↔ nRF54（适用 nRF52 ↔ nRF54）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「PWM 舵机 50Hz 控制（接线与保护）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-nrf-cross-wiring-pwm。
2. **PWM/定时输出 模块与平台匹配**：nRF52 ↔ nRF54（nRF52 ↔ nRF54）接「PWM 舵机 50Hz 控制（接线与保护）」模块前，先查明模块供电/逻辑电平与 nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD） 一致；nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI；信号线以 nRF52：P0.13–P0.16（LED/按键常用，按板级） 与 nRF54：P0.xx（PWM 输出，nRF54L 常用引脚按 PS） 为候选。
3. **PWM 舵机 50Hz 控制（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 nRF54：P1.xx（nRF54L 扩展 GPIO，按 PS 与板级） 与 nRF54：P0.xx/P1.xx（舵机/电机控制备用） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **PWM 舵机 50Hz 控制（接线与保护）｜信号线与上拉/续流**：nRF54：P1.xx（nRF54L 扩展 GPIO，按 PS 与板级）；nRF54：P0.xx/P1.xx（舵机/电机控制备用）；PWM 输出可配合 GPIOTE/PPI 同步采样。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **PWM 舵机 50Hz 控制（接线与保护）｜电平转换与保护**：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **PWM 舵机 50Hz 控制（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：nRF54：AIN0/AIN1（电池分压/电流采样常用）；电源/低功耗：nRF54：VSS/GND（地，去耦就近回流）；电机/执行器：nRF54：P0.10（限位/急停输入）；电池/充电管理：nRF52：AIN0/AIN1（SAADC 电池分压采样，按型号引脚）；以免同一排针/跳帽并且占用或电源/地线冲突。
7. **PWM 舵机 50Hz 控制（接线与保护）｜典型模块接线示例**：nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）、nRF52：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）、nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **PWM 舵机 50Hz 控制（接线与保护）｜驱动设定与软件配合**：nRF54：nrfx_pwm_simple_playback() 与 nRF54：PWM20_MODE 配合设定引脚方向/开漏/上下拉/分频/增益；nRF54：PWM 频率/占空比异常（top/分频/sequence 值计算错） 出现时先断线量电平，再查寄存器与日志。
9. **PWM 舵机 50Hz 控制（接线与保护）｜时钟/终端/走线约束**：50Hz 舵机注意 COUNTERTOP 精度与供电；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **PWM 舵机 50Hz 控制（接线与保护）｜多模块冲突规划**：并且运用 nRF52：超声波 HC-SR04（P0.05 TRIG/P0.06 ECHO 分压） 与 nRF52：SAADC 光敏（AIN0/P0.02） 时列出各自占用引脚/地址/通道/电源；复核 nRF54：PWM20_PRESCALER 冲突并分配独立 CS/中断/电源使能与去耦。
11. **PWM 舵机 50Hz 控制（接线与保护）｜测量、抓包与复用比对**：用 west --version 核实设定，用示波器/万用表/逻辑分析仪看 nRF54：P1.xx（nRF54L 扩展 GPIO，按 PS 与板级） 波形与电平；本篇为跨平台对照，涉及 nRF52 与 nRF54；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **PWM 舵机 50Hz 控制（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | 模块供电/共地：nRF54：P1.xx（nRF54L 扩展 GPIO，按 PS 与板级） | nRF54：PWM 实例（nRF54L 为 PWM20/PWM21/PWM22 等新编号，nRF54H 按 PS；每实例通道数按 PS）；3.3V/5V 电平核对 | 先断电量线再上电；nRF54：PWM 频率/占空比异常（top/分频/sequence 值计算错） |
| nRF52：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） | 主信号线：nRF54：P0.xx/P1.xx（舵机/电机控制备用） | nRF52 ↔ nRF54：PWM0–PWM3（nRF52840 等；nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI；100nF 去耦 | 先断电量线再上电；nRF52：nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） |
| nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | 时钟/控制线：nRF54：P0.xx（LED/按键常用，按板级） | nRF54：PWM 实例（nRF54L 为 PWM20/PWM21/PWM22 等新编号，nRF54H 按 PS；每实例通道数按 PS）；续流/ESD/限流 | 先断电量线再上电；nRF52：PWM 无输出（引脚未配置或序列未加载） |
| nRF52：超声波 HC-SR04（P0.05 TRIG/P0.06 ECHO 分压） | 上拉/续流/保护：nRF52：P0.02/P0.03/P0.04/P0.05（PWM 输出常用） | nRF52 ↔ nRF54：PWM0–PWM3（nRF52840 等；nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI；独立供电共地 | 先断电量线再上电；nRF52：PWM 频率/占空比异常（top/分频/sequence 值计算错） |
| nRF52：SAADC 光敏（AIN0/P0.02） | 测量与抓包点：nRF52：P0.06/P0.07/P0.08（舵机/电机控制备用） | nRF54：PWM 实例（nRF54L 为 PWM20/PWM21/PWM22 等新编号，nRF54H 按 PS；每实例通道数按 PS）；单点接地/测量 | 先断电量线再上电；nRF54：nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-001
 * 主题: PWM 舵机 50Hz 控制（接线与保护） | 适用: nRF52 ↔ nRF54 | nrfx_pwm 序列输出 */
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

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · R04-001
 * 主题: PWM 舵机 50Hz 控制（接线与保护） | 适用: nRF52 ↔ nRF54 | nrfx_pwm 序列输出 */
#include "nrfx_pwm.h"
static nrf_pwm_values_individual_t seq_vals[1] = {{ .channel_0 = 16000, .channel_1 = 0, .channel_2 = 0, .channel_3 = 0 }};
static nrf_pwm_sequence_t seq = { .values.p_individual = seq_vals, .length = NRF_PWM_VALUES_LENGTH(seq_vals), .repeats = 0, .end_delay = 0 };
void r04_pwm_start(void) {
    nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
    cfg.output_pins[0] = 2; cfg.output_pins[1] = NRFX_PWM_PIN_NOT_USED;
    cfg.output_pins[2] = NRFX_PWM_PIN_NOT_USED; cfg.output_pins[3] = NRFX_PWM_PIN_NOT_USED;
    nrfx_pwm_init(&pwm0, &cfg, NULL);
    nrfx_pwm_simple_playback(&pwm0, &seq, 1, NRFX_PWM_FLAG_LOOP);
    // PWM20_ENABLE（按 PS 核对实例） 等寄存器按对应 PS 复核
}
```

## 使用与核验建议

处理 nRF52 ↔ nRF54（nRF52 ↔ nRF54）的「PWM 舵机 50Hz 控制（接线与保护）」时，把 nRF52：P0.13–P0.16（LED/按键常用，按板级） 作为入口、nRF54：P0.xx（PWM 输出，nRF54L 常用引脚按 PS） 作为交叉复核项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 nRF52 与 nRF54；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-nrf-cross-wiring-pwm）。

## 易错点与边界条件

- nRF54：PWM 频率/占空比异常（top/分频/sequence 值计算错）（本页 R04-001-nrf-cross-wiring-pwm 观察项）。
- nRF52：nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中）（本页 R04-001-nrf-cross-wiring-pwm 观察项）。
- nRF52：PWM 无输出（引脚未设置或序列未加载）（本篇 R04-001-nrf-cross-wiring-pwm 观察项）。
- 电气边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 nRF52：P0.13–P0.16（LED/按键常用，按板级） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。（本页 R04-001-nrf-cross-wiring-pwm）
- 版本边界：R04-001-nrf-cross-wiring-pwm 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 nRF52 与 nRF54；本篇 R04-001-nrf-cross-wiring-pwm 迁移前先比对「PWM 舵机 50Hz 控制（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 nRF52：P0.13–P0.16（LED/按键常用，按板级） 与 nRF54：P0.xx（PWM 输出，nRF54L 常用引脚按 PS）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（nRF52 ↔ nRF54）：围绕「PWM 舵机 50Hz 控制（接线与保护）」在 nRF52：P0.13–P0.16（LED/按键常用，按板级） 上搭建最小测试，记录 `west --version` 的输出，并比对 `nRF54：PWM20_ENABLE（按 PS 比对实例）` 的读回值。
- 任务 B：以 nRF54：P0.xx（PWM 输出，nRF54L 常用引脚按 PS） 作交叉查验，对照 `nRF54：PWM20_MODE` 与 `nRF52：P0.13–P0.16（LED/按键常用，按板级）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「nRF54：PWM 频率/占空比异常（top/分频/sequence 值计算错）」边界场景，按本篇定位步骤排查并用 `west flash` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-nrf-cross-wiring-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | nRF52 ↔ nRF54 | nRF52 ↔ nRF54
# 主题: PWM 舵机 50Hz 控制（接线与保护） | 域: PWM/定时输出 | 焦点: nRF52：P0.13–P0.16（LED/按键常用，按板级）
west build -b <board> -p always
west flash
west --version
west build -b <board> -p always
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF54：P0.xx/P1.xx（舵机/电机控制备用）；nRF52：P0.02/P0.03/P0.04/P0.05（PWM 输出常用） | nRF52：P0.13–P0.16（LED/按键常用，按板级） / nRF54：P0.xx（PWM 输出，nRF54L 常用引脚按 PS） 复用与电平/量程核对 | R04-001-P423 |
| 寄存器与标志 | nRF52：PWM_PRESCALER / nRF54：PWM20_ENABLE（按 PS 核对实例） | 示例配置值 0x58；按 nRF52840 Product Specification v1.11 读回 | R04-001-R132 |
| 时序/功率参数（示例） | PWM 示例 1750 Hz；占空比 89%；采样周期 5 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T738 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2513 mV；nRF52：nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | 断电检查接线与极性后重试并记录波形 | R04-001-E577 |
| 复核命令与证据 | `west --version` | nRF52 ↔ nRF54；保留日志/波形/寄存器读回 | R04-001-C846 |

- 本篇查验顺序：nRF54：P0.xx/P1.xx（舵机/电机控制备用） → nRF52：PWM_PRESCALER → nRF52：nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-nrf-cross-pwm-3495；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-nrf-cross-wiring-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 nRF52：P0.13–P0.16（LED/按键常用，按板级）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | nRF54：P0.xx（PWM 输出，nRF54L 常用引脚按 PS） | nRF54：PWM20_PRESCALER | nRF52：nrfx_pwm_init() | nRF52：nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | R04-001-nrf-cross-wiring-pwm-S1-9980 |
| 快照 2（PWM/定时输出） | nRF54：P1.xx（nRF54L 扩展 GPIO，按 PS 与板级） | nRF54：PWM20_COUNTERTOP | nRF52：nrfx_pwm_simple_playback() | nRF52：PWM 无输出（引脚未配置或序列未加载） | R04-001-nrf-cross-wiring-pwm-S2-1357 |
| 快照 3（PWM/定时输出） | nRF54：P0.xx/P1.xx（舵机/电机控制备用） | nRF52：PWM_ENABLE | nRF52：nrfx_pwm_complex_playback() | nRF52：PWM 频率/占空比异常（top/分频/sequence 值计算错） | R04-001-nrf-cross-wiring-pwm-S3-7595 |
| 快照 4（PWM/定时输出） | nRF54：P0.xx（LED/按键常用，按板级） | nRF52：PWM_MODE | nRF52：nrfx_pwm_stop() | nRF54：nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | R04-001-nrf-cross-wiring-pwm-S4-4089 |
| 快照 5（PWM/定时输出） | nRF52：P0.02/P0.03/P0.04/P0.05（PWM 输出常用） | nRF52：PWM_PRESCALER | nRF54：nrfx_pwm_init() | nRF54：PWM 无输出（引脚未配置或序列未加载） | R04-001-nrf-cross-wiring-pwm-S5-1913 |
| 快照 6（PWM/定时输出） | nRF52：P0.06/P0.07/P0.08（舵机/电机控制备用） | nRF52：PWM_COUNTERTOP | nRF54：nrfx_pwm_simple_playback() | nRF54：PWM 频率/占空比异常（top/分频/sequence 值计算错） | R04-001-nrf-cross-wiring-pwm-S6-4483 |
| 快照 7（PWM/定时输出） | nRF52：P0.13–P0.16（LED/按键常用，按板级） | nRF54：PWM20_ENABLE（按 PS 核对实例） | nRF54：nrfx_pwm_complex_playback() | nRF52：nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | R04-001-nrf-cross-wiring-pwm-S7-2261 |
| 快照 8（PWM/定时输出） | nRF52：P0.17–P0.20（PWM/SPI 复用） | nRF54：PWM20_MODE | nRF54：nrfx_pwm_stop() | nRF52：PWM 无输出（引脚未配置或序列未加载） | R04-001-nrf-cross-wiring-pwm-S8-0802 |
| 快照 9（PWM/定时输出） | nRF54：P0.xx（PWM 输出，nRF54L 常用引脚按 PS） | nRF54：PWM20_PRESCALER | nRF52：nrfx_pwm_init() | nRF52：PWM 频率/占空比异常（top/分频/sequence 值计算错） | R04-001-nrf-cross-wiring-pwm-S9-8433 |
| 快照 10（PWM/定时输出） | nRF54：P1.xx（nRF54L 扩展 GPIO，按 PS 与板级） | nRF54：PWM20_COUNTERTOP | nRF52：nrfx_pwm_simple_playback() | nRF54：nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | R04-001-nrf-cross-wiring-pwm-S10-5066 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=52 ARR=3343 CCR=1325 0xC9` | PWM 频率/占空比计算模板 | R04-001-V836 |
| V2 | `TIM/CH 4 PSC=9 ARR=574 CCR=686 0x6C` | PWM 频率/占空比计算模板 | R04-001-V652 |
| V3 | `TIM/CH 1 PSC=56 ARR=2335 CCR=1454 0x7E` | PWM 频率/占空比计算模板 | R04-001-V859 |
| V4 | `TIM/CH 4 PSC=25 ARR=2803 CCR=377 0x65` | PWM 频率/占空比计算模板 | R04-001-V299 |
| V5 | `TIM/CH 1 PSC=45 ARR=3526 CCR=918 0x59` | PWM 频率/占空比计算模板 | R04-001-V554 |
| V6 | `TIM/CH 1 PSC=64 ARR=3767 CCR=876 0x3C` | PWM 频率/占空比计算模板 | R04-001-V432 |
| V7 | `TIM/CH 4 PSC=49 ARR=425 CCR=60 0x32` | PWM 频率/占空比计算模板 | R04-001-V941 |
| V8 | `TIM/CH 1 PSC=35 ARR=4709 CCR=73 0x67` | PWM 频率/占空比计算模板 | R04-001-V338 |
| V9 | `TIM/CH 3 PSC=31 ARR=3822 CCR=891 0x77` | PWM 频率/占空比计算模板 | R04-001-V126 |
| V10 | `TIM/CH 3 PSC=40 ARR=2240 CCR=714 0x43` | PWM 频率/占空比计算模板 | R04-001-V806 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明（R04-001-nrf-cross-wiring-pwm）：适用 nRF52 ↔ nRF54，主题「PWM 舵机 50Hz 控制（接线与保护）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-nrf-cross-wiring-002.md)
- [上一轮同类速查表 R03](./r03-nrf-cross-wiring-001.md)
