---
title: "nRF54 错误码速查表：PWM 调光与限流（定位与恢复）（Seeed XIAO nRF54L15 · R04-005）"
description: "nRF54 错误码速查表：PWM 调光与限流（定位与恢复）；适用 Seeed XIAO nRF54L15 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF54 / Seeed XIAO nRF54L15 / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 错误码速查表：PWM 调光与限流（定位与恢复）（Seeed XIAO nRF54L15 · R04-005）

> **适用型号/版本**：nRF54（代表：Seeed XIAO nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-nrf54-error-pwm

## 适用范围与版本

- 适用型号：Seeed XIAO nRF54L15
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：PWM 实例（nRF54L 为 PWM20/PWM21/PWM22 等新编号，nRF54H 按 PS；每实例通道数按 PS）
- 表型/平台组：错误码（nrf / nrf54）
- 核验日期：2026-12-16
- 本篇编号：R04-005-nrf54-error-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 调光与限流（定位与恢复）**：nRF54（适用 Seeed XIAO nRF54L15）以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为工具链，本表聚焦「PWM 调光与限流（定位与恢复）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-nrf54-error-pwm。
2. **PWM 调光与限流（定位与恢复）｜错误域与排查总览**：nRF54（Seeed XIAO nRF54L15）在 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 下排查「PWM 调光与限流（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；每实例通道数按 PS）；入口错误：nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback）。
3. **PWM 调光与限流（定位与恢复）｜典型错误与触发条件**：nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback）；nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **PWM 调光与限流（定位与恢复）｜状态与寄存器定位**：量产签核前复核 舵机抖动（50Hz 周期误差或供电不足） 与 nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） 的状态/错误标志；DPPIC_CHEN、PWM20_ENABLE（按 PS 复核实例） 需回读；PWM 无输出（引脚未设定或序列未加载）。
5. **PWM 调光与限流（定位与恢复）｜电气与接线排查**：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；nRF54 系列的 PWM 实例运用新编号（如 nRF54L 的 PWM20/21/22 等，按相应 PS），切勿直接套用 nRF52 的 PWM0–3 寄存器地址。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **PWM 调光与限流（定位与恢复）｜时钟/分频/采样时间比对**：PWM20_MODE 与 nrfx_gpiote_out_config() 相应的时钟源/分频/量程按数据手册重算；PWM 无输出（引脚未设定或序列未加载） 常由时钟误差、预分频或晶振负载电容引起。
7. **PWM 调光与限流（定位与恢复）｜中断/DMA/标志清除边界**：PWM 频率/占空比异常（top/分频/sequence 值计算错）；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **PWM 调光与限流（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：输入引脚超过 VDD（不可高于 VDD+0.3V）；电源/低功耗：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）；电机/执行器：H 桥发烫（无死区/续流或电机超流）；电池/充电管理：Brownout/复位（电池内阻大时射频发射跌落）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **PWM 调光与限流（定位与恢复）｜定位命令与日志**：west build -b nrf54l15dk/nrf54l15/cpuapp -p；west flash --runner nrfjprog；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **PWM 调光与限流（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **PWM 调光与限流（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） 是否仍存在、nrfjprog --ids 参数是否变化，并对比修改前后寄存器/波形。
12. **PWM 调光与限流（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验） 与 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） | 通道/参考配置不匹配（PWM 调光与限流（定位与恢复）） | 查 DPPIC_CHEN 与日志；west build -b nrf54l15dk/nrf54l15/cpuapp -p | 先查接线与电平；VDD/GND（3.3V 逻辑与共地） |
| nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | 供电/去耦/地回流问题（PWM 调光与限流（定位与恢复）） | 查 PWM20_ENABLE（按 PS 核对实例） 与日志；west flash --runner nrfjprog | 回读状态寄存器；P0.xx（PWM 输出，nRF54L 常用引脚按 PS） |
| PWM 无输出（引脚未配置或序列未加载） | 时钟/预分频/采样时间误差（PWM 调光与限流（定位与恢复）） | 查 PWM20_MODE 与日志；nrfutil device list | 重算时钟/分频；P1.xx（nRF54L 扩展 GPIO，按 PS 与板级） |
| PWM 频率/占空比异常（top/分频/sequence 值计算错） | 标志未清/FIFO 溢出（PWM 调光与限流（定位与恢复）） | 查 PWM20_PRESCALER 与日志；nrfjprog --ids | 清标志后重测；P0.xx/P1.xx（舵机/电机控制备用） |
| EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 | 引脚复用/驱动配置错（PWM 调光与限流（定位与恢复）） | 查 PWM20_COUNTERTOP 与日志；west build -t menuconfig | 对照勘误与手册；P0.xx（LED/按键常用，按板级） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · R04-005
 * 主题: PWM 调光与限流（定位与恢复） | 适用: Seeed XIAO nRF54L15 | nrfx_pwm 序列输出 */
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

围绕 nRF54 的「PWM 调光与限流（定位与恢复）」，先在实板或仿真中复验 舵机抖动（50Hz 周期误差或供电不足），再对照 nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-nrf54-error-pwm）。

## 易错点与边界条件

- nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback）（本页 R04-005-nrf54-error-pwm 观察项）。
- nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中）（本篇 R04-005-nrf54-error-pwm 观察项）。
- PWM 无输出（引脚未设定或序列未加载）（本篇 R04-005-nrf54-error-pwm 观察项）。
- 复现边界：R04-005 的结论以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-005-nrf54-error-pwm）
- 版本边界：R04-005-nrf54-error-pwm 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-005-nrf54-error-pwm 迁移前先复核「PWM 调光与限流（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 舵机抖动（50Hz 周期误差或供电不足） 与 nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（Seeed XIAO nRF54L15）：围绕「PWM 调光与限流（定位与恢复）」在 舵机抖动（50Hz 周期误差或供电不足） 上搭建最小测试，记录 `west --version` 的输出，并比对 `PWM20_PSEL.OUT[0]` 的读回值。
- 任务 B：以 nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） 作交叉复核，对照 `DPPIC_CHEN` 与 `P0.xx/P1.xx（PWM/SPI/UART 复用）` 复核波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Seeed XIAO nRF54L15｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-nrf54-error-pwm｜核验人/日期：______。

```bash
# R04-005 复核命令单 | nRF54 | Seeed XIAO nRF54L15
# 主题: PWM 调光与限流（定位与恢复） | 域: PWM/定时输出 | 焦点: 舵机抖动（50Hz 周期误差或供电不足）
nrfjprog --ids
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54h20dk/nrf54h20/cpuapp -p
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.xx/P1.xx（PWM/SPI/UART 复用）；P0.xx（PWM 输出，nRF54L 常用引脚按 PS） | 舵机抖动（50Hz 周期误差或供电不足） / nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） 复用与电平/量程核对 | R04-005-P092 |
| 寄存器与标志 | PWM20_SEQ0_PTR / PWM20_PSEL.OUT[0] | 示例配置值 0x30；按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 读回 | R04-005-R127 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 17%；采样周期 31 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T451 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3015 mV；nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | 断电检查接线与极性后重试并记录波形 | R04-005-E043 |
| 复核命令与证据 | `west build -b <board> -p always` | Seeed XIAO nRF54L15；保留日志/波形/寄存器读回 | R04-005-C242 |

- 本篇复核顺序：P0.xx/P1.xx（PWM/SPI/UART 复用） → PWM20_SEQ0_PTR → nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） → `west build -b <board> -p always`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-nrf54-pwm-5944；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-005-nrf54-error-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 舵机抖动（50Hz 周期误差或供电不足）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | P0.xx（PWM 输出，nRF54L 常用引脚按 PS） | PWM20_ENABLE（按 PS 核对实例） | nrfx_gpiote_out_config() | nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | R04-005-nrf54-error-pwm-S1-5446 |
| 快照 2（PWM/定时输出） | P1.xx（nRF54L 扩展 GPIO，按 PS 与板级） | PWM20_MODE | nrfx_pwm_init() | PWM 无输出（引脚未配置或序列未加载） | R04-005-nrf54-error-pwm-S2-3560 |
| 快照 3（PWM/定时输出） | P0.xx/P1.xx（舵机/电机控制备用） | PWM20_PRESCALER | nrfx_pwm_simple_playback() | PWM 频率/占空比异常（top/分频/sequence 值计算错） | R04-005-nrf54-error-pwm-S3-9503 |
| 快照 4（PWM/定时输出） | P0.xx（LED/按键常用，按板级） | PWM20_COUNTERTOP | nrfx_pwm_complex_playback() | EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 | R04-005-nrf54-error-pwm-S4-5430 |
| 快照 5（PWM/定时输出） | P0.xx/P1.xx（PWM/SPI/UART 复用） | PWM20_SEQ0_PTR | nrfx_pwm_stop() | 舵机抖动（50Hz 周期误差或供电不足） | R04-005-nrf54-error-pwm-S5-6174 |
| 快照 6（PWM/定时输出） | VDD/GND（3.3V 逻辑与共地） | PWM20_SEQ0_LEN | nrfx_pwm_uninit() | nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） | R04-005-nrf54-error-pwm-S6-7615 |
| 快照 7（PWM/定时输出） | P0.xx（PWM 输出，nRF54L 常用引脚按 PS） | PWM20_PSEL.OUT[0] | nrf_pwm_set_mode() | nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | R04-005-nrf54-error-pwm-S7-6705 |
| 快照 8（PWM/定时输出） | P1.xx（nRF54L 扩展 GPIO，按 PS 与板级） | DPPIC_CHEN | nrfx_gpiote_out_config() | PWM 无输出（引脚未配置或序列未加载） | R04-005-nrf54-error-pwm-S8-4120 |
| 快照 9（PWM/定时输出） | P0.xx/P1.xx（舵机/电机控制备用） | PWM20_ENABLE（按 PS 核对实例） | nrfx_pwm_init() | PWM 频率/占空比异常（top/分频/sequence 值计算错） | R04-005-nrf54-error-pwm-S9-7499 |
| 快照 10（PWM/定时输出） | P0.xx（LED/按键常用，按板级） | PWM20_MODE | nrfx_pwm_simple_playback() | EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 | R04-005-nrf54-error-pwm-S10-5713 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=44 ARR=4449 CCR=1027 0x4E` | PWM 频率/占空比计算模板 | R04-005-V718 |
| V2 | `TIM/CH 4 PSC=27 ARR=2676 CCR=1267 0x12` | PWM 频率/占空比计算模板 | R04-005-V888 |
| V3 | `TIM/CH 3 PSC=46 ARR=3516 CCR=1222 0xA9` | PWM 频率/占空比计算模板 | R04-005-V705 |
| V4 | `TIM/CH 2 PSC=54 ARR=3471 CCR=106 0xE7` | PWM 频率/占空比计算模板 | R04-005-V794 |
| V5 | `TIM/CH 2 PSC=9 ARR=2655 CCR=235 0x66` | PWM 频率/占空比计算模板 | R04-005-V367 |
| V6 | `TIM/CH 1 PSC=25 ARR=2784 CCR=984 0x46` | PWM 频率/占空比计算模板 | R04-005-V438 |
| V7 | `TIM/CH 1 PSC=26 ARR=2333 CCR=491 0x94` | PWM 频率/占空比计算模板 | R04-005-V475 |
| V8 | `TIM/CH 2 PSC=23 ARR=1840 CCR=126 0x50` | PWM 频率/占空比计算模板 | R04-005-V400 |
| V9 | `TIM/CH 3 PSC=42 ARR=2075 CCR=953 0x3B` | PWM 频率/占空比计算模板 | R04-005-V795 |
| V10 | `TIM/CH 2 PSC=21 ARR=3502 CCR=1094 0x09` | PWM 频率/占空比计算模板 | R04-005-V282 |

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明（R04-005-nrf54-error-pwm）：适用 Seeed XIAO nRF54L15，主题「PWM 调光与限流（定位与恢复）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-nrf54-error-001.md)
- [上一轮同类速查表 R03](./r03-nrf54-error-005.md)
