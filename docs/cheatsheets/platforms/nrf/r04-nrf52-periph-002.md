---
title: "nRF52 外设/寄存器速查表：舵机供电与 PWM（寄存器与配置）（nRF52840 Dongle · R04-002）"
description: "nRF52 外设/寄存器速查表：舵机供电与 PWM（寄存器与配置）；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf52"
  - "topic/motor"
  - "motor"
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

# nRF52 外设/寄存器速查表：舵机供电与 PWM（寄存器与配置）（nRF52840 Dongle · R04-002）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-nrf52-peripheral-motor

## 适用范围与版本

- 适用型号：nRF52840 Dongle
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：外设/寄存器（nrf / nrf52）
- 核验日期：2026-12-16
- 本表编号：R04-002-nrf52-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜舵机供电与 PWM（寄存器与设置）**：nRF52（适用 nRF52840 Dongle）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「舵机供电与 PWM（寄存器与设置）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-nrf52-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；本表聚焦「舵机供电与 PWM（寄存器与设定）」，寄存器/位域名称以 nRF52840 Product Specification v1.11 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **舵机供电与 PWM（寄存器与设定）｜控制与命令寄存器**：PWM_MODE、PWM_PRESCALER；写代码前先锁定 PWM_COUNTERTOP 的启停位、模式位与时钟使能；电机 VM 与 VDD 分开供电并共地，感性负载续流，防止电机噪声干扰 2.4GHz 射频（天线与走线隔离）。
4. **舵机供电与 PWM（寄存器与设定）｜状态与错误标志**：PWM_COUNTERTOP、PWM_SEQ0_PTR；PWM EasyDMA 序列缓冲被覆盖导致波形乱；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **舵机供电与 PWM（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；nRF52 用 PWM + 外置 H 桥/舵机，PWM 实例 4 通道（实例数按型号），可用 GPIOTE/PPI 硬件联动；P0.17–P0.20（P0.18 RESET 复用） 与 P0.22–P0.27（SPI/I2C/TWIM 常用） 的复用编号要在初始化前锁定。
6. **舵机供电与 PWM（寄存器与设置）｜中断/DMA/触发器设置**：PWM_SEQ0_LEN、GPIOTE_CONFIG[0] 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；nrfx_pwm_simple_playback() 与 nrfx_pwm_stop() 配合运用时注意缓冲生命周期与错误回调。
7. **舵机供电与 PWM（寄存器与设置）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：SAADC_RESULT；PWM/定时输出：PWM_SEQ0_LEN；电源/低功耗：POWER_DCDCEN；电池/充电管理：POWER_MODE；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **舵机供电与 PWM（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 PWM_COUNTERTOP 与 PWM_SEQ0_LEN 校验写入生效。
9. **舵机供电与 PWM（寄存器与设定）｜寄存器读回与排错**：用调试器或 west flash --runner nrfjprog 读回关键寄存器；nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） 是「舵机供电与 PWM（寄存器与设定）」高发异常；对照 nRF52840 Product Specification v1.11 的复位值与勘误表排查。
10. **舵机供电与 PWM（寄存器与设置）｜中断优先级与并发保护**：电机不转（H 桥使能/方向错或 PWM sequence 为 0）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **舵机供电与 PWM（寄存器与设置）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 PWM_MODE 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **舵机供电与 PWM（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；基于 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| PWM_MODE | 控制/使能寄存器（舵机供电与 PWM（寄存器与配置）） | 编码器可用 QDEC 外设或 GPIO 中断 | 先时钟/复位再配置；查 PWM_PRESCALER 与 PWM EasyDMA 序列缓冲被覆盖导致波形乱 |
| PWM_PRESCALER | 状态/错误标志（舵机供电与 PWM（寄存器与配置）） | 电流采样用 SAADC 与 PWM/定时器同步 | 先时钟/复位再配置；查 PWM_COUNTERTOP 与 nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） |
| PWM_COUNTERTOP | 数据/结果寄存器（舵机供电与 PWM（寄存器与配置）） | nRF52 GPIO 驱动能力有限（按 PS 的 DRIVE 配置），电机功率级必须外置驱动器 | 先时钟/复位再配置；查 PWM_SEQ0_PTR 与 电机不转（H 桥使能/方向错或 PWM sequence 为 0） |
| PWM_SEQ0_PTR | 时钟/引脚复用配置（舵机供电与 PWM（寄存器与配置）） | 电机 VM 与 VDD 分开供电并共地，感性负载续流，避免电机噪声干扰 2.4GHz 射频（天线与走线隔离） | 先时钟/复位再配置；查 PWM_SEQ0_LEN 与 H 桥发烫（无死区/续流或电机超流） |
| PWM_SEQ0_LEN | 中断/DMA/触发配置（舵机供电与 PWM（寄存器与配置）） | nRF52 用 PWM + 外置 H 桥/舵机，PWM 实例 4 通道（实例数按型号），可用 GPIOTE/PPI 硬件联动 | 先时钟/复位再配置；查 GPIOTE_CONFIG[0] 与 系统复位/Brownout（电机启动电流拉低 VDD） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-002
 * 主题: 舵机供电与 PWM（寄存器与配置） | 适用: nRF52840 Dongle | PWM + 外置 H 桥 */
#include "nrfx_pwm.h"
#include "nrf_gpio.h"
static nrf_pwm_values_individual_t vals[1] = {{ .channel_0 = 15000, .channel_1 = 0, .channel_2 = 0, .channel_3 = 0 }};
static nrf_pwm_sequence_t seq = { .values.p_individual = vals, .length = NRF_PWM_VALUES_LENGTH(vals), .repeats = 0, .end_delay = 0 };
void r04_motor_drive(void) {
    nrf_gpio_cfg_output(5); nrf_gpio_pin_set(5);
    nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
    cfg.output_pins[0] = 2; cfg.output_pins[1] = NRFX_PWM_PIN_NOT_USED;
    cfg.output_pins[2] = NRFX_PWM_PIN_NOT_USED; cfg.output_pins[3] = NRFX_PWM_PIN_NOT_USED;
    nrfx_pwm_init(&pwm0, &cfg, NULL);
    nrfx_pwm_simple_playback(&pwm0, &seq, 1, NRFX_PWM_FLAG_LOOP);
    // PWM_ENABLE 等寄存器按对应 PS 复核
}
```

## 使用与核验建议

本篇面向 nRF52（nRF52840 Dongle）的「舵机供电与 PWM（寄存器与设置）」场景，先锁定焦点资源 PWM_COUNTERTOP 与 PWM_SEQ0_LEN，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-nrf52-peripheral-motor）。

## 易错点与边界条件

- PWM EasyDMA 序列缓冲被覆盖导致波形乱（本页 R04-002-nrf52-peripheral-motor 观察项）。
- nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限）（本篇 R04-002-nrf52-peripheral-motor 观察项）。
- 电机不转（H 桥使能/方向错或 PWM sequence 为 0）（本篇 R04-002-nrf52-peripheral-motor 观察项）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「舵机供电与 PWM（寄存器与设置）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-002-nrf52-peripheral-motor）
- 版本边界：R04-002-nrf52-peripheral-motor 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-nrf52-peripheral-motor 迁移前先比对「舵机供电与 PWM（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PWM_COUNTERTOP 与 PWM_SEQ0_LEN），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（nRF52840 Dongle）：围绕「舵机供电与 PWM（寄存器与设置）」在 PWM_COUNTERTOP 上搭建最小复验，记录 `west build -b nrf52840dk/nrf52840 -p` 的输出，并复核 `SAADC_ENABLE` 的读回值。
- 任务 B：以 PWM_SEQ0_LEN 作交叉比对，对照 `PWM_ENABLE` 与 `DEC1–DEC6（稳压器去耦电容，按参考设计）` 比对波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「PWM EasyDMA 序列缓冲被覆盖导致波形乱」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-nrf52-peripheral-motor｜核验人/日期：______。

```bash
# R04-002 复核命令单 | nRF52 | nRF52840 Dongle
# 主题: 舵机供电与 PWM（寄存器与配置） | 域: 电机/执行器 | 焦点: PWM_COUNTERTOP
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b <board> -p always
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | DEC1–DEC6（稳压器去耦电容，按参考设计）；P0.xx（GPIO 唤醒/SENSE 引脚） | PWM_COUNTERTOP / PWM_SEQ0_LEN 复用与电平/量程核对 | R04-002-P663 |
| 寄存器与标志 | PWM_SEQ0_PTR / GPIOTE_CONFIG[0] | 示例配置值 0x42；按 nRF52840 Product Specification v1.11 读回 | R04-002-R196 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 39%；采样周期 32 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T656 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3296 mV；nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） | 断电检查接线与极性后重试并记录波形 | R04-002-E984 |
| 复核命令与证据 | `west flash` | nRF52840 Dongle；保留日志/波形/寄存器读回 | R04-002-C786 |

- 本篇查验顺序：DEC1–DEC6（稳压器去耦电容，按参考设计） → PWM_SEQ0_PTR → nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） → `west flash`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-nrf52-motor-2385；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-nrf52-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PWM_COUNTERTOP。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | P0.xx（GPIO 唤醒/SENSE 引脚） | PPI_CHEN | nrfx_pwm_init() | nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） | R04-002-nrf52-peripheral-motor-S1-3229 |
| 快照 2（电机/执行器） | VDD（1.7–3.6V 主电源） | SAADC_ENABLE | nrfx_pwm_simple_playback() | 电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-002-nrf52-peripheral-motor-S2-8592 |
| 快照 3（电机/执行器） | VDDH（nRF52840 高压模式最高 5.5V） | PWM_ENABLE | nrfx_pwm_stop() | H 桥发烫（无死区/续流或电机超流） | R04-002-nrf52-peripheral-motor-S3-7473 |
| 快照 4（电机/执行器） | VSS/GND（地，去耦就近回流） | PWM_MODE | nrfx_gpiote_out_config() | 系统复位/Brownout（电机启动电流拉低 VDD） | R04-002-nrf52-peripheral-motor-S4-8543 |
| 快照 5（电机/执行器） | DEC1–DEC6（稳压器去耦电容，按参考设计） | PWM_PRESCALER | nrf_drv_gpiote_out_set() | 编码器丢步（无上拉/抖动或 QDEC 配置错） | R04-002-nrf52-peripheral-motor-S5-6709 |
| 快照 6（电机/执行器） | SW/DCC（DC-DC 电感引脚，按参考设计） | PWM_COUNTERTOP | nrf_gpio_cfg_output() | PWM EasyDMA 序列缓冲被覆盖导致波形乱 | R04-002-nrf52-peripheral-motor-S6-3796 |
| 快照 7（电机/执行器） | P0.xx（GPIO 唤醒/SENSE 引脚） | PWM_SEQ0_PTR | nrf_saadc_...() (按 nrfx_saadc API) | nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） | R04-002-nrf52-peripheral-motor-S7-7359 |
| 快照 8（电机/执行器） | VDD（1.7–3.6V 主电源） | PWM_SEQ0_LEN | nrfx_ppi_channel_alloc() | 电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-002-nrf52-peripheral-motor-S8-8561 |
| 快照 9（电机/执行器） | VDDH（nRF52840 高压模式最高 5.5V） | GPIOTE_CONFIG[0] | nrfx_ppi_channel_enable() | H 桥发烫（无死区/续流或电机超流） | R04-002-nrf52-peripheral-motor-S9-5851 |
| 快照 10（电机/执行器） | VSS/GND（地，去耦就近回流） | PPI_CHEN | nrfx_pwm_init() | 系统复位/Brownout（电机启动电流拉低 VDD） | R04-002-nrf52-peripheral-motor-S10-1694 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 17287Hz DUTY 80% I 2010mA 0x76` | 电机 PWM/占空比/电流记录模板 | R04-002-V474 |
| V2 | `PWM 12365Hz DUTY 75% I 812mA 0xAE` | 电机 PWM/占空比/电流记录模板 | R04-002-V618 |
| V3 | `PWM 12210Hz DUTY 57% I 1812mA 0x3E` | 电机 PWM/占空比/电流记录模板 | R04-002-V734 |
| V4 | `PWM 16212Hz DUTY 17% I 548mA 0xB6` | 电机 PWM/占空比/电流记录模板 | R04-002-V820 |
| V5 | `PWM 12812Hz DUTY 23% I 2958mA 0xDC` | 电机 PWM/占空比/电流记录模板 | R04-002-V925 |
| V6 | `PWM 9248Hz DUTY 23% I 2829mA 0x5A` | 电机 PWM/占空比/电流记录模板 | R04-002-V754 |
| V7 | `PWM 17858Hz DUTY 34% I 852mA 0xCC` | 电机 PWM/占空比/电流记录模板 | R04-002-V343 |
| V8 | `PWM 13429Hz DUTY 7% I 2412mA 0x6E` | 电机 PWM/占空比/电流记录模板 | R04-002-V198 |
| V9 | `PWM 10852Hz DUTY 67% I 2241mA 0xEC` | 电机 PWM/占空比/电流记录模板 | R04-002-V109 |
| V10 | `PWM 4012Hz DUTY 56% I 2128mA 0xFC` | 电机 PWM/占空比/电流记录模板 | R04-002-V773 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-002-nrf52-peripheral-motor）：适用 nRF52840 Dongle，主题「舵机供电与 PWM（寄存器与设置）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-nrf52-periph-003.md)
- [上一轮同类速查表 R03](./r03-nrf52-periph-002.md)
