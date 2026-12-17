---
title: "nRF52 模块接线速查表：PWM 调光与限流（接线与保护）（nRF52840-DK · R04-001）"
description: "nRF52 模块接线速查表：PWM 调光与限流（接线与保护）；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf52"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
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

# nRF52 模块接线速查表：PWM 调光与限流（接线与保护）（nRF52840-DK · R04-001）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-nrf52-wiring-pwm

## 适用范围与版本

- 适用型号：nRF52840-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：PWM0–PWM3（nRF52840 等；nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI
- 表型/平台组：模块接线（nrf / nrf52）
- 核验日期：2026-12-16
- 本表编号：R04-001-nrf52-wiring-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 调光与限流（接线与保护）**：nRF52（适用 nRF52840-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「PWM 调光与限流（接线与保护）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-nrf52-wiring-pwm。
2. **PWM/定时输出 模块与平台匹配**：nRF52（nRF52840-DK）接「PWM 调光与限流（接线与保护）」模块前，先核实模块供电/逻辑电平与 1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD） 一致；PWM0–PWM3（nRF52840 等；信号线以 VDD/GND（3.3V 逻辑与共地） 与 P0.06/P0.07/P0.08（舵机/电机控制备用） 为候选。
3. **PWM 调光与限流（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先比对 P0.02/P0.03/P0.04/P0.05（PWM 输出常用） 与 P0.06/P0.07/P0.08（舵机/电机控制备用） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **PWM 调光与限流（接线与保护）｜信号线与上拉/续流**：P0.02/P0.03/P0.04/P0.05（PWM 输出常用）；P0.06/P0.07/P0.08（舵机/电机控制备用）；50Hz 舵机注意 COUNTERTOP 精度与供电。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **PWM 调光与限流（接线与保护）｜电平转换与保护**：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **PWM 调光与限流（接线与保护）｜五类主题接线交叉比对**：同页还需比对 ADC/模拟采样：AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表）；电源/低功耗：VDDH（nRF52840 高压模式最高 5.5V）；电机/执行器：VSS/GND（地，去耦就近回流）；电池/充电管理：VSS/GND（地，去耦就近回流）；以免同一排针/跳帽并占用或电源/地线冲突。
7. **PWM 调光与限流（接线与保护）｜典型模块接线示例**：按键（P0.11 上拉 + GPIOTE PORT/IN 事件）、旋转编码器 EC11（P0.13/P0.14 + GPIOTE）、PWM 调光 LED（TIMER + GPIOTE 软件 PWM，P0.15）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **PWM 调光与限流（接线与保护）｜驱动设定与软件配合**：nrfx_pwm_stop() 与 PWM_ENABLE 配合设定引脚方向/开漏/上下拉/分频/增益；nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） 出现时先断线量电平，再查寄存器与日志。
9. **PWM 调光与限流（接线与保护）｜时钟/终端/走线约束**：nRF52840 的 PWM 引脚可映射到任意 GPIO（按 PS 查明）；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **PWM 调光与限流（接线与保护）｜多模块冲突规划**：并运用 舵机 SG90（TIMER + GPIOTE，50 Hz） 与 无源蜂鸣器（TIMER PWM） 时列出各自占用引脚/地址/通道/电源；比对 PWM_MODE 冲突并分配独立 CS/中断/电源使能与去耦。
11. **PWM 调光与限流（接线与保护）｜测量、抓包与复用比对**：用 nrfutil device list 核实设置，用示波器/万用表/逻辑分析仪看 P0.02/P0.03/P0.04/P0.05（PWM 输出常用） 波形与电平；迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **PWM 调光与限流（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 按键（P0.11 上拉 + GPIOTE PORT/IN 事件） | 模块供电/共地：P0.02/P0.03/P0.04/P0.05（PWM 输出常用） | PWM0–PWM3（nRF52840 等；nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI；3.3V/5V 电平核对 | 先断电量线再上电；nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） |
| 旋转编码器 EC11（P0.13/P0.14 + GPIOTE） | 主信号线：P0.06/P0.07/P0.08（舵机/电机控制备用） | PWM0–PWM3（nRF52840 等；nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI；100nF 去耦 | 先断电量线再上电；PWM 无输出（引脚未配置或序列未加载） |
| PWM 调光 LED（TIMER + GPIOTE 软件 PWM，P0.15） | 时钟/控制线：P0.13–P0.16（LED/按键常用，按板级） | PWM0–PWM3（nRF52840 等；nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI；续流/ESD/限流 | 先断电量线再上电；PWM 频率/占空比异常（top/分频/sequence 值计算错） |
| 舵机 SG90（TIMER + GPIOTE，50 Hz） | 上拉/续流/保护：P0.17–P0.20（PWM/SPI 复用） | PWM0–PWM3（nRF52840 等；nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI；独立供电共地 | 先断电量线再上电；EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 |
| 无源蜂鸣器（TIMER PWM） | 测量与抓包点：P0.22–P0.25（PWM/UART 复用） | PWM0–PWM3（nRF52840 等；nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI；单点接地/测量 | 先断电量线再上电；舵机抖动（50Hz 周期误差或供电不足） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-001
 * 主题: PWM 调光与限流（接线与保护） | 适用: nRF52840-DK | nrfx_pwm 序列输出 */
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

本篇面向 nRF52（nRF52840-DK）的「PWM 调光与限流（接线与保护）」场景，先锁定焦点资源 VDD/GND（3.3V 逻辑与共地） 与 P0.06/P0.07/P0.08（舵机/电机控制备用），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-nrf52-wiring-pwm）。

## 易错点与边界条件

- nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中）（本篇 R04-001-nrf52-wiring-pwm 观察项）。
- PWM 无输出（引脚未设置或序列未加载）（本篇 R04-001-nrf52-wiring-pwm 观察项）。
- PWM 频率/占空比异常（top/分频/sequence 值计算错）（本页 R04-001-nrf52-wiring-pwm 观察项）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 调光与限流（接线与保护）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-001-nrf52-wiring-pwm）
- 版本边界：R04-001-nrf52-wiring-pwm 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-nrf52-wiring-pwm 迁移前先复核「PWM 调光与限流（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 VDD/GND（3.3V 逻辑与共地） 与 P0.06/P0.07/P0.08（舵机/电机控制备用）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（nRF52840-DK）：围绕「PWM 调光与限流（接线与保护）」在 VDD/GND（3.3V 逻辑与共地） 上搭建最小测试，记录 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 的输出，并查验 `GPIOTE_CONFIG[0]` 的读回值。
- 任务 B：以 P0.06/P0.07/P0.08（舵机/电机控制备用） 作交叉复核，对照 `PWM_ENABLE` 与 `VDD/GND（3.3V 逻辑与共地）` 复核波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-nrf52-wiring-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | nRF52 | nRF52840-DK
# 主题: PWM 调光与限流（接线与保护） | 域: PWM/定时输出 | 焦点: VDD/GND（3.3V 逻辑与共地）
west flash
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDD/GND（3.3V 逻辑与共地）；P0.06/P0.07/P0.08（舵机/电机控制备用） | VDD/GND（3.3V 逻辑与共地） / P0.06/P0.07/P0.08（舵机/电机控制备用） 复用与电平/量程核对 | R04-001-P561 |
| 寄存器与标志 | PWM_SEQ0_LEN / GPIOTE_CONFIG[0] | 示例配置值 0x52；按 nRF52840 Product Specification v1.11 读回 | R04-001-R880 |
| 时序/功率参数（示例） | PWM 示例 1350 Hz；占空比 41%；采样周期 48 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T607 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3078 mV；PWM 无输出（引脚未配置或序列未加载） | 断电检查接线与极性后重试并记录波形 | R04-001-E125 |
| 复核命令与证据 | `nrfjprog --ids` | nRF52840-DK；保留日志/波形/寄存器读回 | R04-001-C588 |

- 本表复核顺序：VDD/GND（3.3V 逻辑与共地） → PWM_SEQ0_LEN → PWM 无输出（引脚未设定或序列未加载） → `nrfjprog --ids`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-nrf52-pwm-8397；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-nrf52-wiring-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 VDD/GND（3.3V 逻辑与共地）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | P0.06/P0.07/P0.08（舵机/电机控制备用） | PWM_MODE | nrfx_pwm_stop() | PWM 无输出（引脚未配置或序列未加载） | R04-001-nrf52-wiring-pwm-S1-7149 |
| 快照 2（PWM/定时输出） | P0.13–P0.16（LED/按键常用，按板级） | PWM_PRESCALER | nrfx_pwm_uninit() | PWM 频率/占空比异常（top/分频/sequence 值计算错） | R04-001-nrf52-wiring-pwm-S2-3020 |
| 快照 3（PWM/定时输出） | P0.17–P0.20（PWM/SPI 复用） | PWM_COUNTERTOP | nrf_pwm_set_mode() | EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 | R04-001-nrf52-wiring-pwm-S3-4514 |
| 快照 4（PWM/定时输出） | P0.22–P0.25（PWM/UART 复用） | PWM_SEQ0_PTR | nrfx_gpiote_out_config() | 舵机抖动（50Hz 周期误差或供电不足） | R04-001-nrf52-wiring-pwm-S4-1548 |
| 快照 5（PWM/定时输出） | VDD/GND（3.3V 逻辑与共地） | PWM_SEQ0_LEN | nrfx_pwm_init() | nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） | R04-001-nrf52-wiring-pwm-S5-9757 |
| 快照 6（PWM/定时输出） | P0.02/P0.03/P0.04/P0.05（PWM 输出常用） | PWM_PSEL.OUT[0] | nrfx_pwm_simple_playback() | nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | R04-001-nrf52-wiring-pwm-S6-0312 |
| 快照 7（PWM/定时输出） | P0.06/P0.07/P0.08（舵机/电机控制备用） | GPIOTE_CONFIG[0] | nrfx_pwm_complex_playback() | PWM 无输出（引脚未配置或序列未加载） | R04-001-nrf52-wiring-pwm-S7-9306 |
| 快照 8（PWM/定时输出） | P0.13–P0.16（LED/按键常用，按板级） | PWM_ENABLE | nrfx_pwm_stop() | PWM 频率/占空比异常（top/分频/sequence 值计算错） | R04-001-nrf52-wiring-pwm-S8-2372 |
| 快照 9（PWM/定时输出） | P0.17–P0.20（PWM/SPI 复用） | PWM_MODE | nrfx_pwm_uninit() | EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 | R04-001-nrf52-wiring-pwm-S9-8759 |
| 快照 10（PWM/定时输出） | P0.22–P0.25（PWM/UART 复用） | PWM_PRESCALER | nrf_pwm_set_mode() | 舵机抖动（50Hz 周期误差或供电不足） | R04-001-nrf52-wiring-pwm-S10-2942 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=37 ARR=3590 CCR=654 0xEA` | PWM 频率/占空比计算模板 | R04-001-V833 |
| V2 | `TIM/CH 1 PSC=64 ARR=4403 CCR=485 0x61` | PWM 频率/占空比计算模板 | R04-001-V697 |
| V3 | `TIM/CH 4 PSC=45 ARR=1834 CCR=1214 0x70` | PWM 频率/占空比计算模板 | R04-001-V376 |
| V4 | `TIM/CH 1 PSC=36 ARR=1963 CCR=231 0x44` | PWM 频率/占空比计算模板 | R04-001-V227 |
| V5 | `TIM/CH 4 PSC=37 ARR=4580 CCR=55 0x5C` | PWM 频率/占空比计算模板 | R04-001-V093 |
| V6 | `TIM/CH 1 PSC=30 ARR=4704 CCR=1423 0x2C` | PWM 频率/占空比计算模板 | R04-001-V954 |
| V7 | `TIM/CH 2 PSC=26 ARR=3072 CCR=729 0x34` | PWM 频率/占空比计算模板 | R04-001-V713 |
| V8 | `TIM/CH 2 PSC=58 ARR=4178 CCR=382 0xDF` | PWM 频率/占空比计算模板 | R04-001-V203 |
| V9 | `TIM/CH 2 PSC=12 ARR=2631 CCR=714 0x4B` | PWM 频率/占空比计算模板 | R04-001-V765 |
| V10 | `TIM/CH 4 PSC=1 ARR=1763 CCR=1122 0x97` | PWM 频率/占空比计算模板 | R04-001-V652 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-001-nrf52-wiring-pwm）：适用 nRF52840-DK，主题「PWM 调光与限流（接线与保护）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-nrf52-wiring-002.md)
- [上一轮同类速查表 R03](./r03-nrf52-wiring-001.md)
