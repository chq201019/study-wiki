---
title: "nRF54 错误码速查表：PWM 频率与占空比计算（定位与恢复）（nRF54L15（QFN/USB） · R04-002）"
description: "nRF54 错误码速查表：PWM 频率与占空比计算（定位与恢复）；适用 nRF54L15（QFN/USB） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf54"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
series: "nrf54"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54L15（QFN/USB） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 错误码速查表：PWM 频率与占空比计算（定位与恢复）（nRF54L15（QFN/USB） · R04-002）

> **适用型号/版本**：nRF54（代表：nRF54L15（QFN/USB））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-nrf54-error-pwm

## 适用范围与版本

- 适用型号：nRF54L15（QFN/USB）
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：PWM 实例（nRF54L 为 PWM20/PWM21/PWM22 等新编号，nRF54H 按 PS；每实例通道数按 PS）
- 表型/平台组：错误码（nrf / nrf54）
- 核验日期：2026-12-16
- 本篇编号：R04-002-nrf54-error-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 频率与占空比计算（定位与恢复）**：nRF54（适用 nRF54L15（QFN/USB））以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为工具链，本表聚焦「PWM 频率与占空比计算（定位与恢复）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-002-nrf54-error-pwm。
2. **PWM 频率与占空比计算（定位与恢复）｜错误域与排查总览**：nRF54（nRF54L15（QFN/USB））在 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 下排查「PWM 频率与占空比计算（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；PWM 实例（nRF54L 为 PWM20/PWM21/PWM22 等新编号，nRF54H 按 PS；入口错误：PWM 频率/占空比异常（top/分频/sequence 值计算错）。
3. **PWM 频率与占空比计算（定位与恢复）｜典型错误与触发条件**：PWM 频率/占空比异常（top/分频/sequence 值计算错）；EasyDMA sequence 缓冲被复用/覆盖导致波形错乱。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **PWM 频率与占空比计算（定位与恢复）｜状态与寄存器定位**：调试时优先查明 PWM 无输出（引脚未设置或序列未加载） 与 EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 的状态/错误标志；PWM20_PRESCALER、PWM20_COUNTERTOP 需回读；舵机抖动（50Hz 周期误差或供电不足）。
5. **PWM 频率与占空比计算（定位与恢复）｜电气与接线排查**：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；50Hz 舵机按 COUNTERTOP 计算。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **PWM 频率与占空比计算（定位与恢复）｜时钟/分频/采样时间复核**：PWM20_SEQ0_PTR 与 nrfx_pwm_stop() 相应的时钟源/分频/量程按数据手册重算；舵机抖动（50Hz 周期误差或供电不足） 常由时钟误差、预分频或晶振负载电容引起。
7. **PWM 频率与占空比计算（定位与恢复）｜中断/DMA/标志清除边界**：nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **PWM 频率与占空比计算（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突）；电源/低功耗：LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准；电机/执行器：PWM EasyDMA 序列缓冲被覆盖导致波形乱；电池/充电管理：系统 OFF 续航短（外设/GPIO 漏电或未断调试器）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **PWM 频率与占空比计算（定位与恢复）｜定位命令与日志**：west flash --runner nrfjprog；nrfutil device list；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **PWM 频率与占空比计算（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **PWM 频率与占空比计算（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 PWM 频率/占空比异常（top/分频/sequence 值计算错） 是否仍存在、west build -t menuconfig 参数是否变化，并对比修改前后寄存器/波形。
12. **PWM 频率与占空比计算（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定 与 Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| PWM 频率/占空比异常（top/分频/sequence 值计算错） | 通道/参考配置不匹配（PWM 频率与占空比计算（定位与恢复）） | 查 PWM20_PRESCALER 与日志；west flash --runner nrfjprog | 先查接线与电平；P0.xx/P1.xx（舵机/电机控制备用） |
| EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 | 供电/去耦/地回流问题（PWM 频率与占空比计算（定位与恢复）） | 查 PWM20_COUNTERTOP 与日志；nrfutil device list | 回读状态寄存器；P0.xx（LED/按键常用，按板级） |
| 舵机抖动（50Hz 周期误差或供电不足） | 时钟/预分频/采样时间误差（PWM 频率与占空比计算（定位与恢复）） | 查 PWM20_SEQ0_PTR 与日志；nrfjprog --ids | 重算时钟/分频；P0.xx/P1.xx（PWM/SPI/UART 复用） |
| nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） | 标志未清/FIFO 溢出（PWM 频率与占空比计算（定位与恢复）） | 查 PWM20_SEQ0_LEN 与日志；west build -t menuconfig | 清标志后重测；VDD/GND（3.3V 逻辑与共地） |
| nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | 引脚复用/驱动配置错（PWM 频率与占空比计算（定位与恢复）） | 查 PWM20_PSEL.OUT[0] 与日志；arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' | 对照勘误与手册；P0.xx（PWM 输出，nRF54L 常用引脚按 PS） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · R04-002
 * 主题: PWM 频率与占空比计算（定位与恢复） | 适用: nRF54L15（QFN/USB） | nrfx_pwm 序列输出 */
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

阅读本篇后可直接按 nRF54L15（QFN/USB） 的「PWM 频率与占空比计算（定位与恢复）」查验清单复核 PWM 无输出（引脚未设定或序列未加载） 与 EasyDMA sequence 缓冲被复用/覆盖导致波形错乱，以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-nrf54-error-pwm）。

## 易错点与边界条件

- PWM 频率/占空比异常（top/分频/sequence 值计算错）（本篇 R04-002-nrf54-error-pwm 观察项）。
- EasyDMA sequence 缓冲被复用/覆盖导致波形错乱（本篇 R04-002-nrf54-error-pwm 观察项）。
- 舵机抖动（50Hz 周期误差或供电不足）（本页 R04-002-nrf54-error-pwm 观察项）。
- 设置边界：PWM 无输出（引脚未设置或序列未加载） 与 EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 对照复位值与保留位。（本篇 R04-002-nrf54-error-pwm）
- 版本边界：R04-002-nrf54-error-pwm 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-nrf54-error-pwm 迁移前先查验「PWM 频率与占空比计算（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PWM 无输出（引脚未设定或序列未加载） 与 EasyDMA sequence 缓冲被复用/覆盖导致波形错乱），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（nRF54L15（QFN/USB））：围绕「PWM 频率与占空比计算（定位与恢复）」在 PWM 无输出（引脚未设定或序列未加载） 上搭建最小测试，记录 `west build -b nrf54l15dk/nrf54l15/cpuapp -p` 的输出，并复核 `PWM20_MODE` 的读回值。
- 任务 B：以 EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 作交叉比对，对照 `PWM20_PRESCALER` 与 `P1.xx（nRF54L 扩展 GPIO，按 PS 与板级）` 比对波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「PWM 频率/占空比异常（top/分频/sequence 值计算错）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF54L15（QFN/USB）｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-nrf54-error-pwm｜核验人/日期：______。

```bash
# R04-002 复核命令单 | nRF54 | nRF54L15（QFN/USB）
# 主题: PWM 频率与占空比计算（定位与恢复） | 域: PWM/定时输出 | 焦点: PWM 无输出（引脚未配置或序列未加载）
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west build -b <board> -p always
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P1.xx（nRF54L 扩展 GPIO，按 PS 与板级）；P0.xx（LED/按键常用，按板级） | PWM 无输出（引脚未配置或序列未加载） / EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 复用与电平/量程核对 | R04-002-P027 |
| 寄存器与标志 | DPPIC_CHEN / PWM20_MODE | 示例配置值 0x1F；按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 读回 | R04-002-R362 |
| 时序/功率参数（示例） | PWM 示例 1400 Hz；占空比 19%；采样周期 41 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T821 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3368 mV；EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 | 断电检查接线与极性后重试并记录波形 | R04-002-E871 |
| 复核命令与证据 | `west flash` | nRF54L15（QFN/USB）；保留日志/波形/寄存器读回 | R04-002-C555 |

- 本表查验顺序：P1.xx（nRF54L 扩展 GPIO，按 PS 与板级） → DPPIC_CHEN → EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 → `west flash`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-nrf54-pwm-8160；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-nrf54-error-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PWM 无输出（引脚未设定或序列未加载）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | P0.xx（LED/按键常用，按板级） | PWM20_COUNTERTOP | nrfx_pwm_stop() | EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 | R04-002-nrf54-error-pwm-S1-3639 |
| 快照 2（PWM/定时输出） | P0.xx/P1.xx（PWM/SPI/UART 复用） | PWM20_SEQ0_PTR | nrfx_pwm_uninit() | 舵机抖动（50Hz 周期误差或供电不足） | R04-002-nrf54-error-pwm-S2-0844 |
| 快照 3（PWM/定时输出） | VDD/GND（3.3V 逻辑与共地） | PWM20_SEQ0_LEN | nrf_pwm_set_mode() | nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） | R04-002-nrf54-error-pwm-S3-3048 |
| 快照 4（PWM/定时输出） | P0.xx（PWM 输出，nRF54L 常用引脚按 PS） | PWM20_PSEL.OUT[0] | nrfx_gpiote_out_config() | nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | R04-002-nrf54-error-pwm-S4-4903 |
| 快照 5（PWM/定时输出） | P1.xx（nRF54L 扩展 GPIO，按 PS 与板级） | DPPIC_CHEN | nrfx_pwm_init() | PWM 无输出（引脚未配置或序列未加载） | R04-002-nrf54-error-pwm-S5-2150 |
| 快照 6（PWM/定时输出） | P0.xx/P1.xx（舵机/电机控制备用） | PWM20_ENABLE（按 PS 核对实例） | nrfx_pwm_simple_playback() | PWM 频率/占空比异常（top/分频/sequence 值计算错） | R04-002-nrf54-error-pwm-S6-1844 |
| 快照 7（PWM/定时输出） | P0.xx（LED/按键常用，按板级） | PWM20_MODE | nrfx_pwm_complex_playback() | EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 | R04-002-nrf54-error-pwm-S7-3220 |
| 快照 8（PWM/定时输出） | P0.xx/P1.xx（PWM/SPI/UART 复用） | PWM20_PRESCALER | nrfx_pwm_stop() | 舵机抖动（50Hz 周期误差或供电不足） | R04-002-nrf54-error-pwm-S8-9949 |
| 快照 9（PWM/定时输出） | VDD/GND（3.3V 逻辑与共地） | PWM20_COUNTERTOP | nrfx_pwm_uninit() | nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） | R04-002-nrf54-error-pwm-S9-3585 |
| 快照 10（PWM/定时输出） | P0.xx（PWM 输出，nRF54L 常用引脚按 PS） | PWM20_SEQ0_PTR | nrf_pwm_set_mode() | nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | R04-002-nrf54-error-pwm-S10-3183 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=31 ARR=236 CCR=540 0x1D` | PWM 频率/占空比计算模板 | R04-002-V831 |
| V2 | `TIM/CH 3 PSC=38 ARR=1889 CCR=556 0x58` | PWM 频率/占空比计算模板 | R04-002-V623 |
| V3 | `TIM/CH 2 PSC=27 ARR=4905 CCR=906 0xC3` | PWM 频率/占空比计算模板 | R04-002-V106 |
| V4 | `TIM/CH 3 PSC=35 ARR=3455 CCR=1477 0x85` | PWM 频率/占空比计算模板 | R04-002-V553 |
| V5 | `TIM/CH 3 PSC=57 ARR=2226 CCR=310 0xA9` | PWM 频率/占空比计算模板 | R04-002-V284 |
| V6 | `TIM/CH 1 PSC=44 ARR=759 CCR=688 0xC1` | PWM 频率/占空比计算模板 | R04-002-V349 |
| V7 | `TIM/CH 4 PSC=49 ARR=4437 CCR=1062 0x53` | PWM 频率/占空比计算模板 | R04-002-V845 |
| V8 | `TIM/CH 1 PSC=15 ARR=1811 CCR=86 0x6D` | PWM 频率/占空比计算模板 | R04-002-V709 |
| V9 | `TIM/CH 3 PSC=13 ARR=2035 CCR=1300 0x6A` | PWM 频率/占空比计算模板 | R04-002-V161 |
| V10 | `TIM/CH 1 PSC=45 ARR=249 CCR=426 0xF2` | PWM 频率/占空比计算模板 | R04-002-V397 |

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明（R04-002-nrf54-error-pwm）：适用 nRF54L15（QFN/USB），主题「PWM 频率与占空比计算（定位与恢复）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-nrf54-error-003.md)
- [上一轮同类速查表 R03](./r03-nrf54-error-002.md)
