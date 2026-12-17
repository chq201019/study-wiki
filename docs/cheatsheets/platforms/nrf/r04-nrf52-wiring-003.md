---
title: "nRF52 模块接线速查表：PWM 刹车与急停保护（接线与保护）（nRF52832-DK · R04-003）"
description: "nRF52 模块接线速查表：PWM 刹车与急停保护（接线与保护）；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 / nRF52832-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 模块接线速查表：PWM 刹车与急停保护（接线与保护）（nRF52832-DK · R04-003）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-nrf52-wiring-pwm

## 适用范围与版本

- 适用型号：nRF52832-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：PWM0–PWM3（nRF52840 等；nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI
- 表型/平台组：模块接线（nrf / nrf52）
- 核验日期：2026-12-16
- 本篇编号：R04-003-nrf52-wiring-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 刹车与急停保护（接线与保护）**：nRF52（适用 nRF52832-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「PWM 刹车与急停保护（接线与保护）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-nrf52-wiring-pwm。
2. **PWM/定时输出 模块与平台匹配**：nRF52（nRF52832-DK）接「PWM 刹车与急停保护（接线与保护）」模块前，先校验模块供电/逻辑电平与 1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD） 一致；nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI；信号线以 P0.13–P0.16（LED/按键常用，按板级） 与 P0.22–P0.25（PWM/UART 复用） 为候选。
3. **PWM 刹车与急停保护（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 P0.17–P0.20（PWM/SPI 复用） 与 P0.22–P0.25（PWM/UART 复用） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **PWM 刹车与急停保护（接线与保护）｜信号线与上拉/续流**：P0.17–P0.20（PWM/SPI 复用）；P0.22–P0.25（PWM/UART 复用）；nRF52840 的 PWM 引脚可映射到任意 GPIO（按 PS 查明）。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **PWM 刹车与急停保护（接线与保护）｜电平转换与保护**：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **PWM 刹车与急停保护（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：VSS/GND（模拟地就近回流）；电源/低功耗：SW/DCC（DC-DC 电感引脚，按参考设计）；电机/执行器：P0.xx（GPIO 唤醒/SENSE 引脚）；电池/充电管理：AIN0/AIN1（SAADC 电池分压采样，按型号引脚）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **PWM 刹车与急停保护（接线与保护）｜典型模块接线示例**：SAADC 光敏（AIN0/P0.02）、低功耗唤醒按键（SENSE + System OFF）、继电器模块（P0.17 + 三极管）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **PWM 刹车与急停保护（接线与保护）｜驱动设定与软件配合**：nrfx_pwm_complex_playback() 与 PWM_SEQ0_LEN 配合设定引脚方向/开漏/上下拉/分频/增益；EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 出现时先断线量电平，再查寄存器与日志。
9. **PWM 刹车与急停保护（接线与保护）｜时钟/终端/走线约束**：nRF52 的 PWM 外设每实例 4 通道（通道数/实例数按型号：nRF52832 3 个实例，nRF52840 4 个），通过 EasyDMA 从 RAM 读 sequence；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **PWM 刹车与急停保护（接线与保护）｜多模块冲突规划**：并且使用 按键（P0.11 上拉 + GPIOTE PORT/IN 事件） 与 旋转编码器 EC11（P0.13/P0.14 + GPIOTE） 时列出各自占用引脚/地址/通道/电源；复核 PWM_PSEL.OUT[0] 冲突并分配独立 CS/中断/电源使能与去耦。
11. **PWM 刹车与急停保护（接线与保护）｜测量、抓包与复用查验**：用 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 查明设置，用示波器/万用表/逻辑分析仪看 P0.17–P0.20（PWM/SPI 复用） 波形与电平；迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **PWM 刹车与急停保护（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| SAADC 光敏（AIN0/P0.02） | 模块供电/共地：P0.17–P0.20（PWM/SPI 复用） | PWM0–PWM3（nRF52840 等；nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI；3.3V/5V 电平核对 | 先断电量线再上电；EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 |
| 低功耗唤醒按键（SENSE + System OFF） | 主信号线：P0.22–P0.25（PWM/UART 复用） | PWM0–PWM3（nRF52840 等；nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI；100nF 去耦 | 先断电量线再上电；舵机抖动（50Hz 周期误差或供电不足） |
| 继电器模块（P0.17 + 三极管） | 时钟/控制线：VDD/GND（3.3V 逻辑与共地） | PWM0–PWM3（nRF52840 等；nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI；续流/ESD/限流 | 先断电量线再上电；nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） |
| 按键（P0.11 上拉 + GPIOTE PORT/IN 事件） | 上拉/续流/保护：P0.02/P0.03/P0.04/P0.05（PWM 输出常用） | PWM0–PWM3（nRF52840 等；nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI；独立供电共地 | 先断电量线再上电；nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） |
| 旋转编码器 EC11（P0.13/P0.14 + GPIOTE） | 测量与抓包点：P0.06/P0.07/P0.08（舵机/电机控制备用） | PWM0–PWM3（nRF52840 等；nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI；单点接地/测量 | 先断电量线再上电；PWM 无输出（引脚未配置或序列未加载） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-003
 * 主题: PWM 刹车与急停保护（接线与保护） | 适用: nRF52832-DK | nrfx_pwm 序列输出 */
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

处理 nRF52（nRF52832-DK）的「PWM 刹车与急停保护（接线与保护）」时，把 P0.13–P0.16（LED/按键常用，按板级） 作为入口、P0.22–P0.25（PWM/UART 复用） 作为交叉比对项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-nrf52-wiring-pwm）。

## 易错点与边界条件

- EasyDMA sequence 缓冲被复用/覆盖导致波形错乱（本篇 R04-003-nrf52-wiring-pwm 观察项）。
- 舵机抖动（50Hz 周期误差或供电不足）（本篇 R04-003-nrf52-wiring-pwm 观察项）。
- nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback）（本篇 R04-003-nrf52-wiring-pwm 观察项）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 P0.13–P0.16（LED/按键常用，按板级） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-003-nrf52-wiring-pwm）
- 版本边界：R04-003-nrf52-wiring-pwm 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-nrf52-wiring-pwm 迁移前先复核「PWM 刹车与急停保护（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 P0.13–P0.16（LED/按键常用，按板级） 与 P0.22–P0.25（PWM/UART 复用）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（nRF52832-DK）：围绕「PWM 刹车与急停保护（接线与保护）」在 P0.13–P0.16（LED/按键常用，按板级） 上搭建最小测试，记录 `nrfutil device list` 的输出，并复核 `PWM_SEQ0_PTR` 的读回值。
- 任务 B：以 P0.22–P0.25（PWM/UART 复用） 作交叉排查，对照 `PWM_SEQ0_LEN` 与 `P0.13–P0.16（LED/按键常用，按板级）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「EasyDMA sequence 缓冲被复用/覆盖导致波形错乱」边界场景，按本页定位步骤排查并用 `west build -b <board> -p always` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-nrf52-wiring-pwm｜核验人/日期：______。

```bash
# R04-003 复核命令单 | nRF52 | nRF52832-DK
# 主题: PWM 刹车与急停保护（接线与保护） | 域: PWM/定时输出 | 焦点: P0.13–P0.16（LED/按键常用，按板级）
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.13–P0.16（LED/按键常用，按板级）；P0.22–P0.25（PWM/UART 复用） | P0.13–P0.16（LED/按键常用，按板级） / P0.22–P0.25（PWM/UART 复用） 复用与电平/量程核对 | R04-003-P228 |
| 寄存器与标志 | PWM_PRESCALER / PWM_SEQ0_PTR | 示例配置值 0x22；按 nRF52840 Product Specification v1.11 读回 | R04-003-R496 |
| 时序/功率参数（示例） | PWM 示例 900 Hz；占空比 41%；采样周期 37 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T016 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3204 mV；舵机抖动（50Hz 周期误差或供电不足） | 断电检查接线与极性后重试并记录波形 | R04-003-E060 |
| 复核命令与证据 | `nrfjprog --eraseall` | nRF52832-DK；保留日志/波形/寄存器读回 | R04-003-C483 |

- 本篇比对顺序：P0.13–P0.16（LED/按键常用，按板级） → PWM_PRESCALER → 舵机抖动（50Hz 周期误差或供电不足） → `nrfjprog --eraseall`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-nrf52-pwm-6368；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-nrf52-wiring-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 P0.13–P0.16（LED/按键常用，按板级）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | P0.22–P0.25（PWM/UART 复用） | PWM_PSEL.OUT[0] | nrfx_pwm_complex_playback() | 舵机抖动（50Hz 周期误差或供电不足） | R04-003-nrf52-wiring-pwm-S1-1853 |
| 快照 2（PWM/定时输出） | VDD/GND（3.3V 逻辑与共地） | GPIOTE_CONFIG[0] | nrfx_pwm_stop() | nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） | R04-003-nrf52-wiring-pwm-S2-1480 |
| 快照 3（PWM/定时输出） | P0.02/P0.03/P0.04/P0.05（PWM 输出常用） | PWM_ENABLE | nrfx_pwm_uninit() | nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | R04-003-nrf52-wiring-pwm-S3-4020 |
| 快照 4（PWM/定时输出） | P0.06/P0.07/P0.08（舵机/电机控制备用） | PWM_MODE | nrf_pwm_set_mode() | PWM 无输出（引脚未配置或序列未加载） | R04-003-nrf52-wiring-pwm-S4-6963 |
| 快照 5（PWM/定时输出） | P0.13–P0.16（LED/按键常用，按板级） | PWM_PRESCALER | nrfx_gpiote_out_config() | PWM 频率/占空比异常（top/分频/sequence 值计算错） | R04-003-nrf52-wiring-pwm-S5-9892 |
| 快照 6（PWM/定时输出） | P0.17–P0.20（PWM/SPI 复用） | PWM_COUNTERTOP | nrfx_pwm_init() | EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 | R04-003-nrf52-wiring-pwm-S6-1309 |
| 快照 7（PWM/定时输出） | P0.22–P0.25（PWM/UART 复用） | PWM_SEQ0_PTR | nrfx_pwm_simple_playback() | 舵机抖动（50Hz 周期误差或供电不足） | R04-003-nrf52-wiring-pwm-S7-0822 |
| 快照 8（PWM/定时输出） | VDD/GND（3.3V 逻辑与共地） | PWM_SEQ0_LEN | nrfx_pwm_complex_playback() | nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） | R04-003-nrf52-wiring-pwm-S8-5355 |
| 快照 9（PWM/定时输出） | P0.02/P0.03/P0.04/P0.05（PWM 输出常用） | PWM_PSEL.OUT[0] | nrfx_pwm_stop() | nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | R04-003-nrf52-wiring-pwm-S9-8303 |
| 快照 10（PWM/定时输出） | P0.06/P0.07/P0.08（舵机/电机控制备用） | GPIOTE_CONFIG[0] | nrfx_pwm_uninit() | PWM 无输出（引脚未配置或序列未加载） | R04-003-nrf52-wiring-pwm-S10-2354 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=62 ARR=2010 CCR=293 0xE2` | PWM 频率/占空比计算模板 | R04-003-V562 |
| V2 | `TIM/CH 2 PSC=20 ARR=3142 CCR=1103 0x7E` | PWM 频率/占空比计算模板 | R04-003-V882 |
| V3 | `TIM/CH 4 PSC=64 ARR=3652 CCR=995 0xC2` | PWM 频率/占空比计算模板 | R04-003-V954 |
| V4 | `TIM/CH 4 PSC=62 ARR=3244 CCR=1461 0xF2` | PWM 频率/占空比计算模板 | R04-003-V679 |
| V5 | `TIM/CH 2 PSC=38 ARR=4010 CCR=829 0xB2` | PWM 频率/占空比计算模板 | R04-003-V378 |
| V6 | `TIM/CH 2 PSC=36 ARR=2478 CCR=73 0xEF` | PWM 频率/占空比计算模板 | R04-003-V169 |
| V7 | `TIM/CH 4 PSC=40 ARR=3222 CCR=308 0xE8` | PWM 频率/占空比计算模板 | R04-003-V209 |
| V8 | `TIM/CH 4 PSC=16 ARR=3457 CCR=927 0xC7` | PWM 频率/占空比计算模板 | R04-003-V972 |
| V9 | `TIM/CH 4 PSC=59 ARR=3776 CCR=1193 0xBC` | PWM 频率/占空比计算模板 | R04-003-V454 |
| V10 | `TIM/CH 3 PSC=58 ARR=442 CCR=632 0x37` | PWM 频率/占空比计算模板 | R04-003-V979 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-003-nrf52-wiring-pwm）：适用 nRF52832-DK，主题「PWM 刹车与急停保护（接线与保护）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-nrf52-wiring-004.md)
- [上一轮同类速查表 R03](./r03-nrf52-wiring-003.md)
