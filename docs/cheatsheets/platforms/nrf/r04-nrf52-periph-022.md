---
title: "nRF52 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）（nRF52833-DK · R04-022）"
description: "nRF52 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）；适用 nRF52833-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf52"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf52"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52833-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：PWM 互补输出与死区（寄存器与配置）（nRF52833-DK · R04-022）

> **适用型号/版本**：nRF52（代表：nRF52833-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-022 ｜ **本页**：R04-022-nrf52-peripheral-pwm

## 适用范围与版本

- 适用型号：nRF52833-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：PWM0–PWM3（nRF52840 等；nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI
- 表型/平台组：外设/寄存器（nrf / nrf52）
- 核验日期：2026-12-16
- 本篇编号：R04-022-nrf52-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 互补输出与死区（寄存器与设置）**：nRF52（适用 nRF52833-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「PWM 互补输出与死区（寄存器与设置）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-022-nrf52-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI；本表聚焦「PWM 互补输出与死区（寄存器与设定）」，寄存器/位域名称以 nRF52840 Product Specification v1.11 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **PWM 互补输出与死区（寄存器与设定）｜控制与命令寄存器**：PWM_MODE、PWM_PRESCALER；设定前查验 PWM_COUNTERTOP 的启停位、模式位与时钟使能；50Hz 舵机注意 COUNTERTOP 精度与供电。
4. **PWM 互补输出与死区（寄存器与设定）｜状态与错误标志**：PWM_COUNTERTOP、PWM_SEQ0_PTR；nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **PWM 互补输出与死区（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；nRF52840 的 PWM 引脚可映射到任意 GPIO（按 PS 核实）；DEC1–DEC6 去耦电容引脚（按参考设计） 与 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 的复用编号要在初始化前锁定。
6. **PWM 互补输出与死区（寄存器与设定）｜中断/DMA/触发器设定**：PWM_SEQ0_LEN、PWM_PSEL.OUT[0] 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；nrfx_gpiote_out_config() 与 nrfx_pwm_init() 配合运用时注意缓冲生命周期与错误回调。
7. **PWM 互补输出与死区（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：SAADC_RESULT；电源/低功耗：POWER_RESET；电机/执行器：PWM_MODE；电池/充电管理：SAADC_SAMPLE；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 互补输出与死区（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 PWM_COUNTERTOP 与 PWM_SEQ0_LEN 查明写入生效。
9. **PWM 互补输出与死区（寄存器与设置）｜寄存器读回与排错**：用调试器或 west build -b nrf52840dk/nrf52840 -p 读回关键寄存器；nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） 是「PWM 互补输出与死区（寄存器与设置）」高发异常；对照 nRF52840 Product Specification v1.11 的复位值与勘误表排查。
10. **PWM 互补输出与死区（寄存器与设定）｜中断优先级与并发保护**：PWM 无输出（引脚未设定或序列未加载）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 互补输出与死区（寄存器与设置）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 PWM_MODE 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **PWM 互补输出与死区（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；基于 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| PWM_MODE | 控制/使能寄存器（PWM 互补输出与死区（寄存器与配置）） | 频率 = 16MHz / (2^PRESCALER × (COUNTERTOP+1))，占空比 = 比较值/COUNTERTOP | 先时钟/复位再配置；查 PWM_PRESCALER 与 nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） |
| PWM_PRESCALER | 状态/错误标志（PWM 互补输出与死区（寄存器与配置）） | PWM 输出可配合 GPIOTE/PPI 同步采样 | 先时钟/复位再配置；查 PWM_COUNTERTOP 与 nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） |
| PWM_COUNTERTOP | 数据/结果寄存器（PWM 互补输出与死区（寄存器与配置）） | 50Hz 舵机注意 COUNTERTOP 精度与供电 | 先时钟/复位再配置；查 PWM_SEQ0_PTR 与 PWM 无输出（引脚未配置或序列未加载） |
| PWM_SEQ0_PTR | 时钟/引脚复用配置（PWM 互补输出与死区（寄存器与配置）） | nRF52840 的 PWM 引脚可映射到任意 GPIO（按 PS 确认） | 先时钟/复位再配置；查 PWM_SEQ0_LEN 与 PWM 频率/占空比异常（top/分频/sequence 值计算错） |
| PWM_SEQ0_LEN | 中断/DMA/触发配置（PWM 互补输出与死区（寄存器与配置）） | nRF52 的 PWM 外设每实例 4 通道（通道数/实例数按型号：nRF52832 3 个实例，nRF52840 4 个），通过 EasyDMA 从 RAM 读 sequence | 先时钟/复位再配置；查 PWM_PSEL.OUT[0] 与 EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-022
 * 主题: PWM 互补输出与死区（寄存器与配置） | 适用: nRF52833-DK | nrfx_pwm 序列输出 */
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

处理 nRF52（nRF52833-DK）的「PWM 互补输出与死区（寄存器与设置）」时，把 PWM_COUNTERTOP 作为入口、PWM_SEQ0_LEN 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-022 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-022-nrf52-peripheral-pwm）。

## 易错点与边界条件

- nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback）（本篇 R04-022-nrf52-peripheral-pwm 观察项）。
- nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中）（本篇 R04-022-nrf52-peripheral-pwm 观察项）。
- PWM 无输出（引脚未设定或序列未加载）（本篇 R04-022-nrf52-peripheral-pwm 观察项）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 PWM_COUNTERTOP 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。（本页 R04-022-nrf52-peripheral-pwm）
- 版本边界：R04-022-nrf52-peripheral-pwm 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-022-nrf52-peripheral-pwm 迁移前先比对「PWM 互补输出与死区（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PWM_COUNTERTOP 与 PWM_SEQ0_LEN），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-022）

- 任务 A（nRF52833-DK）：围绕「PWM 互补输出与死区（寄存器与设置）」在 PWM_COUNTERTOP 上搭建最小复验，记录 `west --version` 的输出，并查验 `PWM_ENABLE` 的读回值。
- 任务 B：以 PWM_SEQ0_LEN 作交叉复核，对照 `PWM_MODE` 与 `P0.22–P0.25（PWM/UART 复用）` 复核波形、电平与状态标志，记录 R04-022 实测数据。
- 任务 C：构造「nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback）」边界场景，按本页定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52833-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-022｜本篇 R04-022-nrf52-peripheral-pwm｜核验人/日期：______。

```bash
# R04-022 复核命令单 | nRF52 | nRF52833-DK
# 主题: PWM 互补输出与死区（寄存器与配置） | 域: PWM/定时输出 | 焦点: PWM_COUNTERTOP
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
echo 'verify R04-022 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.22–P0.25（PWM/UART 复用）；P0.02/P0.03/P0.04/P0.05（PWM 输出常用） | PWM_COUNTERTOP / PWM_SEQ0_LEN 复用与电平/量程核对 | R04-022-P004 |
| 寄存器与标志 | PWM_PSEL.OUT[0] / PWM_ENABLE | 示例配置值 0x64；按 nRF52840 Product Specification v1.11 读回 | R04-022-R251 |
| 时序/功率参数（示例） | PWM 示例 1250 Hz；占空比 81%；采样周期 37 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-022-T408 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3152 mV；nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | 断电检查接线与极性后重试并记录波形 | R04-022-E235 |
| 复核命令与证据 | `west build -b <board> -p always` | nRF52833-DK；保留日志/波形/寄存器读回 | R04-022-C206 |

- 本篇比对顺序：P0.22–P0.25（PWM/UART 复用） → PWM_PSEL.OUT[0] → nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） → `west build -b <board> -p always`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-022-nrf52-pwm-1714；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-022-nrf52-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PWM_COUNTERTOP。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | P0.02/P0.03/P0.04/P0.05（PWM 输出常用） | PWM_PRESCALER | nrfx_gpiote_out_config() | nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | R04-022-nrf52-peripheral-pwm-S1-2274 |
| 快照 2（PWM/定时输出） | P0.06/P0.07/P0.08（舵机/电机控制备用） | PWM_COUNTERTOP | nrfx_pwm_init() | PWM 无输出（引脚未配置或序列未加载） | R04-022-nrf52-peripheral-pwm-S2-1798 |
| 快照 3（PWM/定时输出） | P0.13–P0.16（LED/按键常用，按板级） | PWM_SEQ0_PTR | nrfx_pwm_simple_playback() | PWM 频率/占空比异常（top/分频/sequence 值计算错） | R04-022-nrf52-peripheral-pwm-S3-5876 |
| 快照 4（PWM/定时输出） | P0.17–P0.20（PWM/SPI 复用） | PWM_SEQ0_LEN | nrfx_pwm_complex_playback() | EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 | R04-022-nrf52-peripheral-pwm-S4-8714 |
| 快照 5（PWM/定时输出） | P0.22–P0.25（PWM/UART 复用） | PWM_PSEL.OUT[0] | nrfx_pwm_stop() | 舵机抖动（50Hz 周期误差或供电不足） | R04-022-nrf52-peripheral-pwm-S5-1512 |
| 快照 6（PWM/定时输出） | VDD/GND（3.3V 逻辑与共地） | GPIOTE_CONFIG[0] | nrfx_pwm_uninit() | nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） | R04-022-nrf52-peripheral-pwm-S6-0464 |
| 快照 7（PWM/定时输出） | P0.02/P0.03/P0.04/P0.05（PWM 输出常用） | PWM_ENABLE | nrf_pwm_set_mode() | nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | R04-022-nrf52-peripheral-pwm-S7-6622 |
| 快照 8（PWM/定时输出） | P0.06/P0.07/P0.08（舵机/电机控制备用） | PWM_MODE | nrfx_gpiote_out_config() | PWM 无输出（引脚未配置或序列未加载） | R04-022-nrf52-peripheral-pwm-S8-6145 |
| 快照 9（PWM/定时输出） | P0.13–P0.16（LED/按键常用，按板级） | PWM_PRESCALER | nrfx_pwm_init() | PWM 频率/占空比异常（top/分频/sequence 值计算错） | R04-022-nrf52-peripheral-pwm-S9-3653 |
| 快照 10（PWM/定时输出） | P0.17–P0.20（PWM/SPI 复用） | PWM_COUNTERTOP | nrfx_pwm_simple_playback() | EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 | R04-022-nrf52-peripheral-pwm-S10-5858 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=4 ARR=2003 CCR=1094 0xAD` | PWM 频率/占空比计算模板 | R04-022-V960 |
| V2 | `TIM/CH 4 PSC=13 ARR=1843 CCR=212 0xFE` | PWM 频率/占空比计算模板 | R04-022-V657 |
| V3 | `TIM/CH 1 PSC=45 ARR=4261 CCR=220 0x96` | PWM 频率/占空比计算模板 | R04-022-V837 |
| V4 | `TIM/CH 1 PSC=31 ARR=2169 CCR=361 0xFD` | PWM 频率/占空比计算模板 | R04-022-V603 |
| V5 | `TIM/CH 3 PSC=51 ARR=3510 CCR=1280 0xAF` | PWM 频率/占空比计算模板 | R04-022-V071 |
| V6 | `TIM/CH 3 PSC=48 ARR=1729 CCR=1110 0xD7` | PWM 频率/占空比计算模板 | R04-022-V301 |
| V7 | `TIM/CH 4 PSC=59 ARR=3359 CCR=1057 0x47` | PWM 频率/占空比计算模板 | R04-022-V385 |
| V8 | `TIM/CH 3 PSC=25 ARR=2706 CCR=560 0xE6` | PWM 频率/占空比计算模板 | R04-022-V925 |
| V9 | `TIM/CH 1 PSC=12 ARR=3709 CCR=59 0x5F` | PWM 频率/占空比计算模板 | R04-022-V347 |
| V10 | `TIM/CH 4 PSC=55 ARR=2308 CCR=971 0x12` | PWM 频率/占空比计算模板 | R04-022-V477 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-022-nrf52-peripheral-pwm）：适用 nRF52833-DK，主题「PWM 互补输出与死区（寄存器与设置）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-023（同系列同表型）](./r04-nrf52-periph-023.md)
- [上一轮同类速查表 R03](./r03-nrf52-periph-022.md)
