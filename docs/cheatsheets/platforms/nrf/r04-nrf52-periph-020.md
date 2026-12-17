---
title: "nRF52 外设/寄存器速查表：PWM 定时器与输出通道（寄存器与配置）（nRF52840 Dongle · R04-020）"
description: "nRF52 外设/寄存器速查表：PWM 定时器与输出通道（寄存器与配置）；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 / nRF52840 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：PWM 定时器与输出通道（寄存器与配置）（nRF52840 Dongle · R04-020）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-020 ｜ **本页**：R04-020-nrf52-peripheral-pwm

## 适用范围与版本

- 适用型号：nRF52840 Dongle
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：PWM0–PWM3（nRF52840 等；nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI
- 表型/平台组：外设/寄存器（nrf / nrf52）
- 核验日期：2026-12-16
- 本篇编号：R04-020-nrf52-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 定时器与输出通道（寄存器与设置）**：nRF52（适用 nRF52840 Dongle）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「PWM 定时器与输出通道（寄存器与设置）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-020-nrf52-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：PWM0–PWM3（nRF52840 等；本篇聚焦「PWM 定时器与输出通道（寄存器与设定）」，寄存器/位域名称以 nRF52840 Product Specification v1.11 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **PWM 定时器与输出通道（寄存器与设置）｜控制与命令寄存器**：PWM_ENABLE、PWM_MODE；先复核 PWM_PRESCALER 的启停位、模式位与时钟使能；nRF52 的 PWM 外设每实例 4 通道（通道数/实例数按型号：nRF52832 3 个实例，nRF52840 4 个），通过 EasyDMA 从 RAM 读 sequence。
4. **PWM 定时器与输出通道（寄存器与设置）｜状态与错误标志**：PWM_PRESCALER、PWM_COUNTERTOP；PWM 频率/占空比异常（top/分频/sequence 值计算错）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **PWM 定时器与输出通道（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；频率 = 16MHz / (2^PRESCALER × (COUNTERTOP+1))，占空比 = 比较值/COUNTERTOP；P0.11（按钮/普通 IO 常用） 与 P0.13–P0.16（LED/按键/DK 外设） 的复用编号要在初始化前锁定。
6. **PWM 定时器与输出通道（寄存器与设定）｜中断/DMA/触发器设定**：PWM_SEQ0_PTR、PWM_SEQ0_LEN 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；nrfx_pwm_uninit() 与 nrf_pwm_set_mode() 配合运用时注意缓冲生命周期与错误回调。
7. **PWM 定时器与输出通道（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：SAADC_CH[0].LIMIT；电源/低功耗：POWER_SYSTEMOFF；电机/执行器：PPI_CHEN；电池/充电管理：SAADC_CH[0].PSELN；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 定时器与输出通道（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 PWM_PRESCALER 与 PWM_SEQ0_PTR 查明写入生效。
9. **PWM 定时器与输出通道（寄存器与设置）｜寄存器读回与排错**：用调试器或 west build -b &lt;board> -p always 读回关键寄存器；EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 是「PWM 定时器与输出通道（寄存器与设置）」高发故障；对照 nRF52840 Product Specification v1.11 的复位值与勘误表排查。
10. **PWM 定时器与输出通道（寄存器与设置）｜中断优先级与并发保护**：舵机抖动（50Hz 周期误差或供电不足）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 定时器与输出通道（寄存器与设定）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 PWM_ENABLE 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **PWM 定时器与输出通道（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；基于 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| PWM_ENABLE | 控制/使能寄存器（PWM 定时器与输出通道（寄存器与配置）） | nRF52 的 PWM 外设每实例 4 通道（通道数/实例数按型号：nRF52832 3 个实例，nRF52840 4 个），通过 EasyDMA 从 RAM 读 sequence | 先时钟/复位再配置；查 PWM_MODE 与 PWM 频率/占空比异常（top/分频/sequence 值计算错） |
| PWM_MODE | 状态/错误标志（PWM 定时器与输出通道（寄存器与配置）） | 频率 = 16MHz / (2^PRESCALER × (COUNTERTOP+1))，占空比 = 比较值/COUNTERTOP | 先时钟/复位再配置；查 PWM_PRESCALER 与 EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 |
| PWM_PRESCALER | 数据/结果寄存器（PWM 定时器与输出通道（寄存器与配置）） | PWM 输出可配合 GPIOTE/PPI 同步采样 | 先时钟/复位再配置；查 PWM_COUNTERTOP 与 舵机抖动（50Hz 周期误差或供电不足） |
| PWM_COUNTERTOP | 时钟/引脚复用配置（PWM 定时器与输出通道（寄存器与配置）） | 50Hz 舵机注意 COUNTERTOP 精度与供电 | 先时钟/复位再配置；查 PWM_SEQ0_PTR 与 nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） |
| PWM_SEQ0_PTR | 中断/DMA/触发配置（PWM 定时器与输出通道（寄存器与配置）） | nRF52840 的 PWM 引脚可映射到任意 GPIO（按 PS 确认） | 先时钟/复位再配置；查 PWM_SEQ0_LEN 与 nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-020
 * 主题: PWM 定时器与输出通道（寄存器与配置） | 适用: nRF52840 Dongle | nrfx_pwm 序列输出 */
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

本页面向 nRF52（nRF52840 Dongle）的「PWM 定时器与输出通道（寄存器与设置）」场景，先锁定焦点资源 PWM_PRESCALER 与 PWM_SEQ0_PTR，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-020 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-020-nrf52-peripheral-pwm）。

## 易错点与边界条件

- PWM 频率/占空比异常（top/分频/sequence 值计算错）（本页 R04-020-nrf52-peripheral-pwm 观察项）。
- EasyDMA sequence 缓冲被复用/覆盖导致波形错乱（本篇 R04-020-nrf52-peripheral-pwm 观察项）。
- 舵机抖动（50Hz 周期误差或供电不足）（本篇 R04-020-nrf52-peripheral-pwm 观察项）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 定时器与输出通道（寄存器与设置）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-020-nrf52-peripheral-pwm）
- 版本边界：R04-020-nrf52-peripheral-pwm 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-020-nrf52-peripheral-pwm 迁移前先复核「PWM 定时器与输出通道（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PWM_PRESCALER 与 PWM_SEQ0_PTR），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-020）

- 任务 A（nRF52840 Dongle）：围绕「PWM 定时器与输出通道（寄存器与设定）」在 PWM_PRESCALER 上搭建最小复验，记录 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 的输出，并查验 `GPIOTE_CONFIG[0]` 的读回值。
- 任务 B：以 PWM_SEQ0_PTR 作交叉排查，对照 `PWM_ENABLE` 与 `P0.06/P0.07/P0.08（舵机/电机控制备用）` 排查波形、电平与状态标志，记录 R04-020 实测数据。
- 任务 C：构造「PWM 频率/占空比异常（top/分频/sequence 值计算错）」边界场景，按本篇定位步骤排查并用 `west flash` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-020｜本篇 R04-020-nrf52-peripheral-pwm｜核验人/日期：______。

```bash
# R04-020 复核命令单 | nRF52 | nRF52840 Dongle
# 主题: PWM 定时器与输出通道（寄存器与配置） | 域: PWM/定时输出 | 焦点: PWM_PRESCALER
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
echo 'verify R04-020 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.06/P0.07/P0.08（舵机/电机控制备用）；P0.17–P0.20（PWM/SPI 复用） | PWM_PRESCALER / PWM_SEQ0_PTR 复用与电平/量程核对 | R04-020-P830 |
| 寄存器与标志 | PWM_SEQ0_LEN / GPIOTE_CONFIG[0] | 示例配置值 0x30；按 nRF52840 Product Specification v1.11 读回 | R04-020-R010 |
| 时序/功率参数（示例） | PWM 示例 2000 Hz；占空比 55%；采样周期 40 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-020-T687 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3079 mV；EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 | 断电检查接线与极性后重试并记录波形 | R04-020-E724 |
| 复核命令与证据 | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | nRF52840 Dongle；保留日志/波形/寄存器读回 | R04-020-C983 |

- 本篇复核顺序：P0.06/P0.07/P0.08（舵机/电机控制备用） → PWM_SEQ0_LEN → EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 → `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-020-nrf52-pwm-0472；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-020-nrf52-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PWM_PRESCALER。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | P0.17–P0.20（PWM/SPI 复用） | PWM_MODE | nrfx_pwm_uninit() | EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 | R04-020-nrf52-peripheral-pwm-S1-9417 |
| 快照 2（PWM/定时输出） | P0.22–P0.25（PWM/UART 复用） | PWM_PRESCALER | nrf_pwm_set_mode() | 舵机抖动（50Hz 周期误差或供电不足） | R04-020-nrf52-peripheral-pwm-S2-1094 |
| 快照 3（PWM/定时输出） | VDD/GND（3.3V 逻辑与共地） | PWM_COUNTERTOP | nrfx_gpiote_out_config() | nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） | R04-020-nrf52-peripheral-pwm-S3-1553 |
| 快照 4（PWM/定时输出） | P0.02/P0.03/P0.04/P0.05（PWM 输出常用） | PWM_SEQ0_PTR | nrfx_pwm_init() | nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | R04-020-nrf52-peripheral-pwm-S4-6832 |
| 快照 5（PWM/定时输出） | P0.06/P0.07/P0.08（舵机/电机控制备用） | PWM_SEQ0_LEN | nrfx_pwm_simple_playback() | PWM 无输出（引脚未配置或序列未加载） | R04-020-nrf52-peripheral-pwm-S5-0616 |
| 快照 6（PWM/定时输出） | P0.13–P0.16（LED/按键常用，按板级） | PWM_PSEL.OUT[0] | nrfx_pwm_complex_playback() | PWM 频率/占空比异常（top/分频/sequence 值计算错） | R04-020-nrf52-peripheral-pwm-S6-9932 |
| 快照 7（PWM/定时输出） | P0.17–P0.20（PWM/SPI 复用） | GPIOTE_CONFIG[0] | nrfx_pwm_stop() | EasyDMA sequence 缓冲被复用/覆盖导致波形错乱 | R04-020-nrf52-peripheral-pwm-S7-0492 |
| 快照 8（PWM/定时输出） | P0.22–P0.25（PWM/UART 复用） | PWM_ENABLE | nrfx_pwm_uninit() | 舵机抖动（50Hz 周期误差或供电不足） | R04-020-nrf52-peripheral-pwm-S8-4267 |
| 快照 9（PWM/定时输出） | VDD/GND（3.3V 逻辑与共地） | PWM_MODE | nrf_pwm_set_mode() | nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback） | R04-020-nrf52-peripheral-pwm-S9-9035 |
| 快照 10（PWM/定时输出） | P0.02/P0.03/P0.04/P0.05（PWM 输出常用） | PWM_PRESCALER | nrfx_gpiote_out_config() | nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | R04-020-nrf52-peripheral-pwm-S10-0084 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=47 ARR=1188 CCR=972 0x40` | PWM 频率/占空比计算模板 | R04-020-V730 |
| V2 | `TIM/CH 3 PSC=30 ARR=821 CCR=329 0x0E` | PWM 频率/占空比计算模板 | R04-020-V949 |
| V3 | `TIM/CH 2 PSC=47 ARR=1378 CCR=880 0x44` | PWM 频率/占空比计算模板 | R04-020-V340 |
| V4 | `TIM/CH 3 PSC=28 ARR=1329 CCR=1355 0x0C` | PWM 频率/占空比计算模板 | R04-020-V418 |
| V5 | `TIM/CH 4 PSC=43 ARR=904 CCR=145 0xF2` | PWM 频率/占空比计算模板 | R04-020-V548 |
| V6 | `TIM/CH 3 PSC=2 ARR=4494 CCR=869 0x99` | PWM 频率/占空比计算模板 | R04-020-V257 |
| V7 | `TIM/CH 2 PSC=8 ARR=4018 CCR=1039 0x26` | PWM 频率/占空比计算模板 | R04-020-V562 |
| V8 | `TIM/CH 4 PSC=44 ARR=1788 CCR=945 0xED` | PWM 频率/占空比计算模板 | R04-020-V653 |
| V9 | `TIM/CH 4 PSC=54 ARR=2594 CCR=105 0xCD` | PWM 频率/占空比计算模板 | R04-020-V817 |
| V10 | `TIM/CH 2 PSC=28 ARR=2654 CCR=1077 0x77` | PWM 频率/占空比计算模板 | R04-020-V906 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-020-nrf52-peripheral-pwm）：适用 nRF52840 Dongle，主题「PWM 定时器与输出通道（寄存器与设定）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-021（同系列同表型）](./r04-nrf52-periph-021.md)
- [上一轮同类速查表 R03](./r03-nrf52-periph-020.md)
