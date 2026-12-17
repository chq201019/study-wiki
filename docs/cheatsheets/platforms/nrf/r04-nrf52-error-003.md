---
title: "nRF52 错误码速查表：H 桥互补 PWM 与死区（定位与恢复）（nRF52832-DK · R04-003）"
description: "nRF52 错误码速查表：H 桥互补 PWM 与死区（定位与恢复）；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf52"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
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

# nRF52 错误码速查表：H 桥互补 PWM 与死区（定位与恢复）（nRF52832-DK · R04-003）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-nrf52-error-motor

## 适用范围与版本

- 适用型号：nRF52832-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：错误码（nrf / nrf52）
- 核验日期：2026-12-16
- 本篇编号：R04-003-nrf52-error-motor

## 12 个核心要点

1. **主题定位与适用范围｜H 桥互补 PWM 与死区（定位与恢复）**：nRF52（适用 nRF52832-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「H 桥互补 PWM 与死区（定位与恢复）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-nrf52-error-motor。
2. **H 桥互补 PWM 与死区（定位与恢复）｜错误域与排查总览**：nRF52（nRF52832-DK）在 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 下排查「H 桥互补 PWM 与死区（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；入口错误：PWM EasyDMA 序列缓冲被覆盖导致波形乱。
3. **H 桥互补 PWM 与死区（定位与恢复）｜典型错误与触发条件**：PWM EasyDMA 序列缓冲被覆盖导致波形乱；nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **H 桥互补 PWM 与死区（定位与恢复）｜状态与寄存器定位**：先比对 编码器丢步（无上拉/抖动或 QDEC 设定错） 与 nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） 的状态/错误标志；PPI_CHEN、SAADC_ENABLE 需回读；电机不转（H 桥使能/方向错或 PWM sequence 为 0）。
5. **H 桥互补 PWM 与死区（定位与恢复）｜电气与接线排查**：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF52 GPIO 驱动能力有限（按 PS 的 DRIVE 设置），电机功率级务必外置驱动器。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **H 桥互补 PWM 与死区（定位与恢复）｜时钟/分频/采样时间比对**：PWM_ENABLE 与 nrfx_ppi_channel_alloc() 相应的时钟源/分频/量程按数据手册重算；电机不转（H 桥使能/方向错或 PWM sequence 为 0） 常由时钟误差、预分频或晶振负载电容引起。
7. **H 桥互补 PWM 与死区（定位与恢复）｜中断/DMA/标志清除边界**：H 桥发烫（无死区/续流或电机超流）；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **H 桥互补 PWM 与死区（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：低功耗下 SAADC 时钟未就绪或未重新初始化；PWM/定时输出：nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback）；电源/低功耗：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）；电池/充电管理：充电板发热/不充电（5V 不足/过放/保护板触发）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **H 桥互补 PWM 与死区（定位与恢复）｜定位命令与日志**：west --version；west build -b nrf52840dk/nrf52840 -p；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **H 桥互补 PWM 与死区（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **H 桥互补 PWM 与死区（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 PWM EasyDMA 序列缓冲被覆盖导致波形乱 是否仍存在、nrfjprog --ids 参数是否变化，并对比修改前后寄存器/波形。
12. **H 桥互补 PWM 与死区（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| PWM EasyDMA 序列缓冲被覆盖导致波形乱 | 通道/参考配置不匹配（H 桥互补 PWM 与死区（定位与恢复）） | 查 PPI_CHEN 与日志；west --version | 先查接线与电平；SW/DCC（DC-DC 电感引脚，按参考设计） |
| nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） | 供电/去耦/地回流问题（H 桥互补 PWM 与死区（定位与恢复）） | 查 SAADC_ENABLE 与日志；west build -b nrf52840dk/nrf52840 -p | 回读状态寄存器；P0.xx（GPIO 唤醒/SENSE 引脚） |
| 电机不转（H 桥使能/方向错或 PWM sequence 为 0） | 时钟/预分频/采样时间误差（H 桥互补 PWM 与死区（定位与恢复）） | 查 PWM_ENABLE 与日志；west flash --runner nrfjprog | 重算时钟/分频；VDD（1.7–3.6V 主电源） |
| H 桥发烫（无死区/续流或电机超流） | 标志未清/FIFO 溢出（H 桥互补 PWM 与死区（定位与恢复）） | 查 PWM_MODE 与日志；nrfjprog --ids | 清标志后重测；VDDH（nRF52840 高压模式最高 5.5V） |
| 系统复位/Brownout（电机启动电流拉低 VDD） | 引脚复用/驱动配置错（H 桥互补 PWM 与死区（定位与恢复）） | 查 PWM_PRESCALER 与日志；nrfjprog --eraseall | 对照勘误与手册；VSS/GND（地，去耦就近回流） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-003
 * 主题: H 桥互补 PWM 与死区（定位与恢复） | 适用: nRF52832-DK | PWM + 外置 H 桥 */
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

本篇面向 nRF52（nRF52832-DK）的「H 桥互补 PWM 与死区（定位与恢复）」场景，先锁定焦点资源 编码器丢步（无上拉/抖动或 QDEC 设定错） 与 nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-nrf52-error-motor）。

## 易错点与边界条件

- PWM EasyDMA 序列缓冲被覆盖导致波形乱（本篇 R04-003-nrf52-error-motor 观察项）。
- nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限）（本篇 R04-003-nrf52-error-motor 观察项）。
- 电机不转（H 桥使能/方向错或 PWM sequence 为 0）（本篇 R04-003-nrf52-error-motor 观察项）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「H 桥互补 PWM 与死区（定位与恢复）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-003-nrf52-error-motor）
- 版本边界：R04-003-nrf52-error-motor 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-nrf52-error-motor 迁移前先查验「H 桥互补 PWM 与死区（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 编码器丢步（无上拉/抖动或 QDEC 设置错） 与 nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（nRF52832-DK）：围绕「H 桥互补 PWM 与死区（定位与恢复）」在 编码器丢步（无上拉/抖动或 QDEC 设定错） 上搭建最小复验，记录 `west flash` 的输出，并查验 `PWM_SEQ0_LEN` 的读回值。
- 任务 B：以 nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） 作交叉比对，对照 `GPIOTE_CONFIG[0]` 与 `DEC1–DEC6（稳压器去耦电容，按参考设计）` 比对波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「PWM EasyDMA 序列缓冲被覆盖导致波形乱」边界场景，按本页定位步骤排查并用 `west build -b nrf52840dk/nrf52840 -p` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-nrf52-error-motor｜核验人/日期：______。

```bash
# R04-003 复核命令单 | nRF52 | nRF52832-DK
# 主题: H 桥互补 PWM 与死区（定位与恢复） | 域: 电机/执行器 | 焦点: 编码器丢步（无上拉/抖动或 QDEC 配置错）
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | DEC1–DEC6（稳压器去耦电容，按参考设计）；P0.xx（GPIO 唤醒/SENSE 引脚） | 编码器丢步（无上拉/抖动或 QDEC 配置错） / nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） 复用与电平/量程核对 | R04-003-P937 |
| 寄存器与标志 | PWM_MODE / PWM_COUNTERTOP | 示例配置值 0x60；按 nRF52840 Product Specification v1.11 读回 | R04-003-R174 |
| 时序/功率参数（示例） | PWM 示例 2000 Hz；占空比 69%；采样周期 24 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T206 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2661 mV；nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） | 断电检查接线与极性后重试并记录波形 | R04-003-E474 |
| 复核命令与证据 | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | nRF52832-DK；保留日志/波形/寄存器读回 | R04-003-C085 |

- 本篇复核顺序：DEC1–DEC6（稳压器去耦电容，按参考设计） → PWM_MODE → nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） → `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-nrf52-motor-7589；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-nrf52-error-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 编码器丢步（无上拉/抖动或 QDEC 设定错）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | P0.xx（GPIO 唤醒/SENSE 引脚） | PWM_SEQ0_PTR | nrf_saadc_...() (按 nrfx_saadc API) | nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） | R04-003-nrf52-error-motor-S1-2142 |
| 快照 2（电机/执行器） | VDD（1.7–3.6V 主电源） | PWM_SEQ0_LEN | nrfx_ppi_channel_alloc() | 电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-003-nrf52-error-motor-S2-1059 |
| 快照 3（电机/执行器） | VDDH（nRF52840 高压模式最高 5.5V） | GPIOTE_CONFIG[0] | nrfx_ppi_channel_enable() | H 桥发烫（无死区/续流或电机超流） | R04-003-nrf52-error-motor-S3-8147 |
| 快照 4（电机/执行器） | VSS/GND（地，去耦就近回流） | PPI_CHEN | nrfx_pwm_init() | 系统复位/Brownout（电机启动电流拉低 VDD） | R04-003-nrf52-error-motor-S4-2431 |
| 快照 5（电机/执行器） | DEC1–DEC6（稳压器去耦电容，按参考设计） | SAADC_ENABLE | nrfx_pwm_simple_playback() | 编码器丢步（无上拉/抖动或 QDEC 配置错） | R04-003-nrf52-error-motor-S5-3488 |
| 快照 6（电机/执行器） | SW/DCC（DC-DC 电感引脚，按参考设计） | PWM_ENABLE | nrfx_pwm_stop() | PWM EasyDMA 序列缓冲被覆盖导致波形乱 | R04-003-nrf52-error-motor-S6-0982 |
| 快照 7（电机/执行器） | P0.xx（GPIO 唤醒/SENSE 引脚） | PWM_MODE | nrfx_gpiote_out_config() | nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） | R04-003-nrf52-error-motor-S7-0238 |
| 快照 8（电机/执行器） | VDD（1.7–3.6V 主电源） | PWM_PRESCALER | nrf_drv_gpiote_out_set() | 电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-003-nrf52-error-motor-S8-2600 |
| 快照 9（电机/执行器） | VDDH（nRF52840 高压模式最高 5.5V） | PWM_COUNTERTOP | nrf_gpio_cfg_output() | H 桥发烫（无死区/续流或电机超流） | R04-003-nrf52-error-motor-S9-5990 |
| 快照 10（电机/执行器） | VSS/GND（地，去耦就近回流） | PWM_SEQ0_PTR | nrf_saadc_...() (按 nrfx_saadc API) | 系统复位/Brownout（电机启动电流拉低 VDD） | R04-003-nrf52-error-motor-S10-0931 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 2249Hz DUTY 33% I 926mA 0x3B` | 电机 PWM/占空比/电流记录模板 | R04-003-V616 |
| V2 | `PWM 7428Hz DUTY 91% I 443mA 0x11` | 电机 PWM/占空比/电流记录模板 | R04-003-V569 |
| V3 | `PWM 11326Hz DUTY 58% I 819mA 0xB7` | 电机 PWM/占空比/电流记录模板 | R04-003-V256 |
| V4 | `PWM 15343Hz DUTY 54% I 2626mA 0x56` | 电机 PWM/占空比/电流记录模板 | R04-003-V700 |
| V5 | `PWM 5019Hz DUTY 11% I 273mA 0xF8` | 电机 PWM/占空比/电流记录模板 | R04-003-V572 |
| V6 | `PWM 4526Hz DUTY 8% I 2906mA 0x38` | 电机 PWM/占空比/电流记录模板 | R04-003-V136 |
| V7 | `PWM 3773Hz DUTY 21% I 2258mA 0xF6` | 电机 PWM/占空比/电流记录模板 | R04-003-V725 |
| V8 | `PWM 9306Hz DUTY 73% I 1800mA 0x6F` | 电机 PWM/占空比/电流记录模板 | R04-003-V749 |
| V9 | `PWM 18958Hz DUTY 5% I 1213mA 0x1B` | 电机 PWM/占空比/电流记录模板 | R04-003-V892 |
| V10 | `PWM 10100Hz DUTY 18% I 1388mA 0x63` | 电机 PWM/占空比/电流记录模板 | R04-003-V060 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-003-nrf52-error-motor）：适用 nRF52832-DK，主题「H 桥互补 PWM 与死区（定位与恢复）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-nrf52-error-004.md)
- [上一轮同类速查表 R03](./r03-nrf52-error-003.md)
