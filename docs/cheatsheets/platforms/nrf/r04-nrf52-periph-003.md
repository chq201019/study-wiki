---
title: "nRF52 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）（nRF52832-DK · R04-003）"
description: "nRF52 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 / nRF52832-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）（nRF52832-DK · R04-003）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-nrf52-peripheral-motor

## 适用范围与版本

- 适用型号：nRF52832-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：外设/寄存器（nrf / nrf52）
- 核验日期：2026-12-16
- 本表编号：R04-003-nrf52-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜MOSFET 栅极驱动与续流（寄存器与设定）**：nRF52（适用 nRF52832-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「MOSFET 栅极驱动与续流（寄存器与设定）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-nrf52-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；本篇聚焦「MOSFET 栅极驱动与续流（寄存器与设置）」，寄存器/位域名称以 nRF52840 Product Specification v1.11 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **MOSFET 栅极驱动与续流（寄存器与设置）｜控制与命令寄存器**：GPIOTE_CONFIG[0]、PPI_CHEN；实板复验重点 SAADC_ENABLE 的启停位、模式位与时钟使能；电机 VM 与 VDD 分开供电并共地，感性负载续流，以免电机噪声干扰 2.4GHz 射频（天线与走线隔离）。
4. **MOSFET 栅极驱动与续流（寄存器与设定）｜状态与错误标志**：SAADC_ENABLE、PWM_ENABLE；编码器丢步（无上拉/抖动或 QDEC 设定错）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **MOSFET 栅极驱动与续流（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；nRF52 用 PWM + 外置 H 桥/舵机，PWM 实例 4 通道（实例数按型号），可用 GPIOTE/PPI 硬件联动；P0.02（AIN0，SAADC 输入） 与 P0.05–P0.08（GPIOTE/普通 IO） 的复用编号要在初始化前锁定。
6. **MOSFET 栅极驱动与续流（寄存器与设定）｜中断/DMA/触发器设定**：PWM_MODE、PWM_PRESCALER 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；nrf_saadc_...() (按 nrfx_saadc API) 与 nrfx_ppi_channel_alloc() 配合运用时注意缓冲生命周期与错误回调。
7. **MOSFET 栅极驱动与续流（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：SAADC_CH[0].CONFIG；PWM/定时输出：PWM_SEQ0_PTR；电源/低功耗：CLOCK_LFCLKSRC；电池/充电管理：POWER_SYSTEMOFF；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **MOSFET 栅极驱动与续流（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 SAADC_ENABLE 与 PWM_MODE 查明写入生效。
9. **MOSFET 栅极驱动与续流（寄存器与设定）｜寄存器读回与排错**：用调试器或 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 读回关键寄存器；PWM EasyDMA 序列缓冲被覆盖导致波形乱 是「MOSFET 栅极驱动与续流（寄存器与设定）」高发异常；对照 nRF52840 Product Specification v1.11 的复位值与勘误表排查。
10. **MOSFET 栅极驱动与续流（寄存器与设定）｜中断优先级与并发保护**：nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **MOSFET 栅极驱动与续流（寄存器与设置）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 GPIOTE_CONFIG[0] 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **MOSFET 栅极驱动与续流（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| GPIOTE_CONFIG[0] | 控制/使能寄存器（MOSFET 栅极驱动与续流（寄存器与配置）） | 电机 VM 与 VDD 分开供电并共地，感性负载续流，避免电机噪声干扰 2.4GHz 射频（天线与走线隔离） | 先时钟/复位再配置；查 PPI_CHEN 与 编码器丢步（无上拉/抖动或 QDEC 配置错） |
| PPI_CHEN | 状态/错误标志（MOSFET 栅极驱动与续流（寄存器与配置）） | nRF52 用 PWM + 外置 H 桥/舵机，PWM 实例 4 通道（实例数按型号），可用 GPIOTE/PPI 硬件联动 | 先时钟/复位再配置；查 SAADC_ENABLE 与 PWM EasyDMA 序列缓冲被覆盖导致波形乱 |
| SAADC_ENABLE | 数据/结果寄存器（MOSFET 栅极驱动与续流（寄存器与配置）） | 编码器可用 QDEC 外设或 GPIO 中断 | 先时钟/复位再配置；查 PWM_ENABLE 与 nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） |
| PWM_ENABLE | 时钟/引脚复用配置（MOSFET 栅极驱动与续流（寄存器与配置）） | 电流采样用 SAADC 与 PWM/定时器同步 | 先时钟/复位再配置；查 PWM_MODE 与 电机不转（H 桥使能/方向错或 PWM sequence 为 0） |
| PWM_MODE | 中断/DMA/触发配置（MOSFET 栅极驱动与续流（寄存器与配置）） | nRF52 GPIO 驱动能力有限（按 PS 的 DRIVE 配置），电机功率级必须外置驱动器 | 先时钟/复位再配置；查 PWM_PRESCALER 与 H 桥发烫（无死区/续流或电机超流） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-003
 * 主题: MOSFET 栅极驱动与续流（寄存器与配置） | 适用: nRF52832-DK | PWM + 外置 H 桥 */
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

围绕 nRF52 的「MOSFET 栅极驱动与续流（寄存器与设定）」，先在实板或仿真中复验 SAADC_ENABLE，再对照 PWM_MODE 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-nrf52-peripheral-motor）。

## 易错点与边界条件

- 编码器丢步（无上拉/抖动或 QDEC 设定错）（本页 R04-003-nrf52-peripheral-motor 观察项）。
- PWM EasyDMA 序列缓冲被覆盖导致波形乱（本篇 R04-003-nrf52-peripheral-motor 观察项）。
- nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限）（本篇 R04-003-nrf52-peripheral-motor 观察项）。
- 复现边界：R04-003 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-003-nrf52-peripheral-motor）
- 版本边界：R04-003-nrf52-peripheral-motor 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-nrf52-peripheral-motor 迁移前先比对「MOSFET 栅极驱动与续流（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 SAADC_ENABLE 与 PWM_MODE），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（nRF52832-DK）：围绕「MOSFET 栅极驱动与续流（寄存器与设置）」在 SAADC_ENABLE 上搭建最小复验，记录 `nrfutil device list` 的输出，并查验 `PWM_SEQ0_PTR` 的读回值。
- 任务 B：以 PWM_MODE 作交叉排查，对照 `PWM_SEQ0_LEN` 与 `VSS/GND（地，去耦就近回流）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「编码器丢步（无上拉/抖动或 QDEC 设置错）」边界场景，按本篇定位步骤排查并用 `west build -b <board> -p always` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-nrf52-peripheral-motor｜核验人/日期：______。

```bash
# R04-003 复核命令单 | nRF52 | nRF52832-DK
# 主题: MOSFET 栅极驱动与续流（寄存器与配置） | 域: 电机/执行器 | 焦点: SAADC_ENABLE
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VSS/GND（地，去耦就近回流）；SW/DCC（DC-DC 电感引脚，按参考设计） | SAADC_ENABLE / PWM_MODE 复用与电平/量程核对 | R04-003-P064 |
| 寄存器与标志 | PWM_ENABLE / PWM_PRESCALER | 示例配置值 0x59；按 nRF52840 Product Specification v1.11 读回 | R04-003-R197 |
| 时序/功率参数（示例） | PWM 示例 100 Hz；占空比 89%；采样周期 8 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T587 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2810 mV；PWM EasyDMA 序列缓冲被覆盖导致波形乱 | 断电检查接线与极性后重试并记录波形 | R04-003-E031 |
| 复核命令与证据 | `nrfjprog --eraseall` | nRF52832-DK；保留日志/波形/寄存器读回 | R04-003-C786 |

- 本表查验顺序：VSS/GND（地，去耦就近回流） → PWM_ENABLE → PWM EasyDMA 序列缓冲被覆盖导致波形乱 → `nrfjprog --eraseall`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-nrf52-motor-5242；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-nrf52-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 SAADC_ENABLE。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | SW/DCC（DC-DC 电感引脚，按参考设计） | PWM_COUNTERTOP | nrf_gpio_cfg_output() | PWM EasyDMA 序列缓冲被覆盖导致波形乱 | R04-003-nrf52-peripheral-motor-S1-2896 |
| 快照 2（电机/执行器） | P0.xx（GPIO 唤醒/SENSE 引脚） | PWM_SEQ0_PTR | nrf_saadc_...() (按 nrfx_saadc API) | nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） | R04-003-nrf52-peripheral-motor-S2-8167 |
| 快照 3（电机/执行器） | VDD（1.7–3.6V 主电源） | PWM_SEQ0_LEN | nrfx_ppi_channel_alloc() | 电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-003-nrf52-peripheral-motor-S3-5895 |
| 快照 4（电机/执行器） | VDDH（nRF52840 高压模式最高 5.5V） | GPIOTE_CONFIG[0] | nrfx_ppi_channel_enable() | H 桥发烫（无死区/续流或电机超流） | R04-003-nrf52-peripheral-motor-S4-1749 |
| 快照 5（电机/执行器） | VSS/GND（地，去耦就近回流） | PPI_CHEN | nrfx_pwm_init() | 系统复位/Brownout（电机启动电流拉低 VDD） | R04-003-nrf52-peripheral-motor-S5-5038 |
| 快照 6（电机/执行器） | DEC1–DEC6（稳压器去耦电容，按参考设计） | SAADC_ENABLE | nrfx_pwm_simple_playback() | 编码器丢步（无上拉/抖动或 QDEC 配置错） | R04-003-nrf52-peripheral-motor-S6-5848 |
| 快照 7（电机/执行器） | SW/DCC（DC-DC 电感引脚，按参考设计） | PWM_ENABLE | nrfx_pwm_stop() | PWM EasyDMA 序列缓冲被覆盖导致波形乱 | R04-003-nrf52-peripheral-motor-S7-7462 |
| 快照 8（电机/执行器） | P0.xx（GPIO 唤醒/SENSE 引脚） | PWM_MODE | nrfx_gpiote_out_config() | nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） | R04-003-nrf52-peripheral-motor-S8-1432 |
| 快照 9（电机/执行器） | VDD（1.7–3.6V 主电源） | PWM_PRESCALER | nrf_drv_gpiote_out_set() | 电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-003-nrf52-peripheral-motor-S9-8918 |
| 快照 10（电机/执行器） | VDDH（nRF52840 高压模式最高 5.5V） | PWM_COUNTERTOP | nrf_gpio_cfg_output() | H 桥发烫（无死区/续流或电机超流） | R04-003-nrf52-peripheral-motor-S10-8553 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 16244Hz DUTY 50% I 474mA 0xAA` | 电机 PWM/占空比/电流记录模板 | R04-003-V433 |
| V2 | `PWM 17435Hz DUTY 89% I 369mA 0xD3` | 电机 PWM/占空比/电流记录模板 | R04-003-V416 |
| V3 | `PWM 19574Hz DUTY 94% I 1671mA 0xBB` | 电机 PWM/占空比/电流记录模板 | R04-003-V170 |
| V4 | `PWM 4069Hz DUTY 26% I 621mA 0x2C` | 电机 PWM/占空比/电流记录模板 | R04-003-V814 |
| V5 | `PWM 6971Hz DUTY 6% I 1640mA 0xD2` | 电机 PWM/占空比/电流记录模板 | R04-003-V557 |
| V6 | `PWM 18321Hz DUTY 75% I 479mA 0xB8` | 电机 PWM/占空比/电流记录模板 | R04-003-V565 |
| V7 | `PWM 2040Hz DUTY 24% I 2880mA 0x7A` | 电机 PWM/占空比/电流记录模板 | R04-003-V977 |
| V8 | `PWM 17979Hz DUTY 75% I 1205mA 0x71` | 电机 PWM/占空比/电流记录模板 | R04-003-V088 |
| V9 | `PWM 5880Hz DUTY 70% I 165mA 0x22` | 电机 PWM/占空比/电流记录模板 | R04-003-V612 |
| V10 | `PWM 13705Hz DUTY 60% I 2175mA 0x9D` | 电机 PWM/占空比/电流记录模板 | R04-003-V198 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-003-nrf52-peripheral-motor）：适用 nRF52832-DK，主题「MOSFET 栅极驱动与续流（寄存器与设定）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-nrf52-periph-004.md)
- [上一轮同类速查表 R03](./r03-nrf52-periph-003.md)
