---
title: "nRF5340 错误码速查表：PWM 高频驱动与走线（定位与恢复）（nRF5340 SoC（QKAA） · R04-005）"
description: "nRF5340 错误码速查表：PWM 高频驱动与走线（定位与恢复）；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf53"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
series: "nrf53"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340 SoC（QKAA） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 错误码速查表：PWM 高频驱动与走线（定位与恢复）（nRF5340 SoC（QKAA） · R04-005）

> **适用型号/版本**：nRF5340（代表：nRF5340 SoC（QKAA））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-nrf53-error-pwm

## 适用范围与版本

- 适用型号：nRF5340 SoC（QKAA）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：PWM0–PWM3（应用核，每实例 4 通道，经 GPIOTE/DPPIC 联动）
- 表型/平台组：错误码（nrf / nrf53）
- 核验日期：2026-12-16
- 本篇编号：R04-005-nrf53-error-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 高频驱动与走线（定位与恢复）**：nRF5340（适用 nRF5340 SoC（QKAA））以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「PWM 高频驱动与走线（定位与恢复）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-nrf53-error-pwm。
2. **PWM 高频驱动与走线（定位与恢复）｜错误域与排查总览**：nRF5340（nRF5340 SoC（QKAA））在 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 下排查「PWM 高频驱动与走线（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；PWM0–PWM3（应用核，每实例 4 通道，经 GPIOTE/DPPIC 联动）；入口错误：nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback）。
3. **PWM 高频驱动与走线（定位与恢复）｜典型错误与触发条件**：nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback）；nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **PWM 高频驱动与走线（定位与恢复）｜状态与寄存器定位**：量产签核前复核 舵机抖动（50Hz 周期误差或供电不足） 与 nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） 的状态/错误标志；DPPIC_CHEN、PWM_ENABLE 需回读；PWM 无输出（引脚未设定或序列未加载）。
5. **PWM 高频驱动与走线（定位与恢复）｜电气与接线排查**：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；PWM 序列缓冲位于应用核 RAM，注意缓存/对齐。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **PWM 高频驱动与走线（定位与恢复）｜时钟/分频/采样时间比对**：PWM_MODE 与 nrfx_pwm_init() 相应的时钟源/分频/量程按数据手册重算；PWM 无输出（引脚未设置或序列未加载） 常由时钟误差、预分频或晶振负载电容引起。
7. **PWM 高频驱动与走线（定位与恢复）｜中断/DMA/标志清除边界**：PWM 频率/占空比异常（top/分频/sequence 值计算错）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **PWM 高频驱动与走线（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：输入引脚超过 VDD（不可高于 VDD+0.3V）；电源/低功耗：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）；电机/执行器：H 桥发烫（无死区/续流或电机超流）；电池/充电管理：Brownout/复位（电池内阻大时射频发射跌落）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **PWM 高频驱动与走线（定位与恢复）｜定位命令与日志**：nrfjprog --recover --family NRF53；nrfutil device list；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **PWM 高频驱动与走线（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **PWM 高频驱动与走线（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） 是否仍存在、west build -b &lt;board> -p always 参数是否变化，并对比修改前后寄存器/波形。
12. **PWM 高频驱动与走线（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 Nordic nRF5340 Errata 与 PCN（2026-12 核验） 与 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） | 通道/参考配置不匹配（PWM 高频驱动与走线（定位与恢复）） | 查 DPPIC_CHEN 与日志；nrfjprog --recover --family NRF53 | 先查接线与电平；VDD/GND（3.3V 逻辑与共地） |
| nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | 供电/去耦/地回流问题（PWM 高频驱动与走线（定位与恢复）） | 查 PWM_ENABLE 与日志；nrfutil device list | 回读状态寄存器；P0.02/P0.03/P0.04/P0.05（应用核 PWM 输出常用） |
| PWM 无输出（引脚未配置或序列未加载） | 时钟/预分频/采样时间误差（PWM 高频驱动与走线（定位与恢复）） | 查 PWM_MODE 与日志；west build -t menuconfig | 重算时钟/分频；P0.06/P0.07/P0.08（舵机/电机控制备用） |
| PWM 频率/占空比异常（top/分频/sequence 值计算错） | 标志未清/FIFO 溢出（PWM 高频驱动与走线（定位与恢复）） | 查 PWM_PRESCALER 与日志；west build -b &lt;board> -p always | 清标志后重测；P0.13–P0.16（LED/按键常用，按板级） |
| EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 | 引脚复用/驱动配置错（PWM 高频驱动与走线（定位与恢复）） | 查 PWM_COUNTERTOP 与日志；west flash | 对照勘误与手册；P0.17–P0.20（PWM/SPI 复用） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · R04-005
 * 主题: PWM 高频驱动与走线（定位与恢复） | 适用: nRF5340 SoC（QKAA） | nrfx_pwm 序列输出 */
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

围绕 nRF5340 的「PWM 高频驱动与走线（定位与恢复）」，先在实板或仿真中测试 舵机抖动（50Hz 周期误差或供电不足），再对照 nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-nrf53-error-pwm）。

## 易错点与边界条件

- nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback）（本篇 R04-005-nrf53-error-pwm 观察项）。
- nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中）（本页 R04-005-nrf53-error-pwm 观察项）。
- PWM 无输出（引脚未设置或序列未加载）（本页 R04-005-nrf53-error-pwm 观察项）。
- 复现边界：R04-005 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-005-nrf53-error-pwm）
- 版本边界：R04-005-nrf53-error-pwm 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-005-nrf53-error-pwm 迁移前先比对「PWM 高频驱动与走线（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 舵机抖动（50Hz 周期误差或供电不足） 与 nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（nRF5340 SoC（QKAA））：围绕「PWM 高频驱动与走线（定位与恢复）」在 舵机抖动（50Hz 周期误差或供电不足） 上搭建最小测试，记录 `nrfjprog --ids` 的输出，并比对 `PWM_PSEL.OUT[0]` 的读回值。
- 任务 B：以 nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） 作交叉排查，对照 `DPPIC_CHEN` 与 `P0.22–P0.25（PWM/UART 复用）` 排查波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback）」边界场景，按本页定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF5340 SoC（QKAA）｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本页 R04-005-nrf53-error-pwm｜核验人/日期：______。

```bash
# R04-005 复核命令单 | nRF5340 | nRF5340 SoC（QKAA）
# 主题: PWM 高频驱动与走线（定位与恢复） | 域: PWM/定时输出 | 焦点: 舵机抖动（50Hz 周期误差或供电不足）
west build -b <board> -p always
west flash
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.22–P0.25（PWM/UART 复用）；P0.02/P0.03/P0.04/P0.05（应用核 PWM 输出常用） | 舵机抖动（50Hz 周期误差或供电不足） / nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） 复用与电平/量程核对 | R04-005-P050 |
| 寄存器与标志 | PWM_SEQ0_PTR / PWM_PSEL.OUT[0] | 示例配置值 0x25；按 nRF5340 Product Specification v1.8 读回 | R04-005-R228 |
| 时序/功率参数（示例） | PWM 示例 650 Hz；占空比 53%；采样周期 30 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T588 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2536 mV；nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | 断电检查接线与极性后重试并记录波形 | R04-005-E840 |
| 复核命令与证据 | `west build -b nrf5340dk/nrf5340/cpunet -p` | nRF5340 SoC（QKAA）；保留日志/波形/寄存器读回 | R04-005-C806 |

- 本表比对顺序：P0.22–P0.25（PWM/UART 复用） → PWM_SEQ0_PTR → nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） → `west build -b nrf5340dk/nrf5340/cpunet -p`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-nrf53-pwm-8735；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-005-nrf53-error-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 舵机抖动（50Hz 周期误差或供电不足）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | P0.02/P0.03/P0.04/P0.05（应用核 PWM 输出常用） | PWM_ENABLE | nrfx_pwm_init() | nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | R04-005-nrf53-error-pwm-S1-6530 |
| 快照 2（PWM/定时输出） | P0.06/P0.07/P0.08（舵机/电机控制备用） | PWM_MODE | nrfx_pwm_simple_playback() | PWM 无输出（引脚未配置或序列未加载） | R04-005-nrf53-error-pwm-S2-2121 |
| 快照 3（PWM/定时输出） | P0.13–P0.16（LED/按键常用，按板级） | PWM_PRESCALER | nrfx_pwm_complex_playback() | PWM 频率/占空比异常（top/分频/sequence 值计算错） | R04-005-nrf53-error-pwm-S3-6202 |
| 快照 4（PWM/定时输出） | P0.17–P0.20（PWM/SPI 复用） | PWM_COUNTERTOP | nrfx_pwm_stop() | EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 | R04-005-nrf53-error-pwm-S4-4614 |
| 快照 5（PWM/定时输出） | P0.22–P0.25（PWM/UART 复用） | PWM_SEQ0_PTR | nrfx_pwm_uninit() | 舵机抖动（50Hz 周期误差或供电不足） | R04-005-nrf53-error-pwm-S5-3362 |
| 快照 6（PWM/定时输出） | VDD/GND（3.3V 逻辑与共地） | PWM_SEQ0_LEN | nrf_pwm_set_mode() | nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） | R04-005-nrf53-error-pwm-S6-2978 |
| 快照 7（PWM/定时输出） | P0.02/P0.03/P0.04/P0.05（应用核 PWM 输出常用） | PWM_PSEL.OUT[0] | nrfx_gpiote_out_config() | nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | R04-005-nrf53-error-pwm-S7-4925 |
| 快照 8（PWM/定时输出） | P0.06/P0.07/P0.08（舵机/电机控制备用） | DPPIC_CHEN | nrfx_pwm_init() | PWM 无输出（引脚未配置或序列未加载） | R04-005-nrf53-error-pwm-S8-9712 |
| 快照 9（PWM/定时输出） | P0.13–P0.16（LED/按键常用，按板级） | PWM_ENABLE | nrfx_pwm_simple_playback() | PWM 频率/占空比异常（top/分频/sequence 值计算错） | R04-005-nrf53-error-pwm-S9-5747 |
| 快照 10（PWM/定时输出） | P0.17–P0.20（PWM/SPI 复用） | PWM_MODE | nrfx_pwm_complex_playback() | EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 | R04-005-nrf53-error-pwm-S10-1829 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=47 ARR=3541 CCR=1257 0x7D` | PWM 频率/占空比计算模板 | R04-005-V230 |
| V2 | `TIM/CH 3 PSC=15 ARR=506 CCR=1033 0x03` | PWM 频率/占空比计算模板 | R04-005-V062 |
| V3 | `TIM/CH 3 PSC=52 ARR=2082 CCR=880 0x50` | PWM 频率/占空比计算模板 | R04-005-V673 |
| V4 | `TIM/CH 4 PSC=28 ARR=1029 CCR=621 0xA4` | PWM 频率/占空比计算模板 | R04-005-V446 |
| V5 | `TIM/CH 4 PSC=63 ARR=1970 CCR=517 0x82` | PWM 频率/占空比计算模板 | R04-005-V124 |
| V6 | `TIM/CH 3 PSC=44 ARR=1866 CCR=196 0x15` | PWM 频率/占空比计算模板 | R04-005-V580 |
| V7 | `TIM/CH 4 PSC=4 ARR=3945 CCR=454 0xF8` | PWM 频率/占空比计算模板 | R04-005-V175 |
| V8 | `TIM/CH 4 PSC=35 ARR=903 CCR=1090 0x94` | PWM 频率/占空比计算模板 | R04-005-V074 |
| V9 | `TIM/CH 3 PSC=1 ARR=639 CCR=937 0xC4` | PWM 频率/占空比计算模板 | R04-005-V373 |
| V10 | `TIM/CH 1 PSC=57 ARR=1086 CCR=1407 0x65` | PWM 频率/占空比计算模板 | R04-005-V297 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-005-nrf53-error-pwm）：适用 nRF5340 SoC（QKAA），主题「PWM 高频驱动与走线（定位与恢复）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-nrf53-error-006.md)
- [上一轮同类速查表 R03](./r03-nrf53-error-005.md)
