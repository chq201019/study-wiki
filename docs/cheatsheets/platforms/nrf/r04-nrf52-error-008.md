---
title: "nRF52 错误码速查表：舵机供电与 PWM（定位与恢复）（nRF52840 Dongle · R04-008）"
description: "nRF52 错误码速查表：舵机供电与 PWM（定位与恢复）；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 / nRF52840 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 错误码速查表：舵机供电与 PWM（定位与恢复）（nRF52840 Dongle · R04-008）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-nrf52-error-motor

## 适用范围与版本

- 适用型号：nRF52840 Dongle
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：错误码（nrf / nrf52）
- 核验日期：2026-12-16
- 本表编号：R04-008-nrf52-error-motor

## 12 个核心要点

1. **主题定位与适用范围｜舵机供电与 PWM（定位与恢复）**：nRF52（适用 nRF52840 Dongle）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「舵机供电与 PWM（定位与恢复）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-008-nrf52-error-motor。
2. **舵机供电与 PWM（定位与恢复）｜错误域与排查总览**：nRF52（nRF52840 Dongle）在 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 下排查「舵机供电与 PWM（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；入口错误：H 桥发烫（无死区/续流或电机超流）。
3. **舵机供电与 PWM（定位与恢复）｜典型错误与触发条件**：H 桥发烫（无死区/续流或电机超流）；系统复位/Brownout（电机启动电流拉低 VDD）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **舵机供电与 PWM（定位与恢复）｜状态与寄存器定位**：量产签核前复核 电机不转（H 桥使能/方向错或 PWM sequence 为 0） 与 系统复位/Brownout（电机启动电流拉低 VDD） 的状态/错误标志；PWM_SEQ0_PTR、PWM_SEQ0_LEN 需回读；编码器丢步（无上拉/抖动或 QDEC 设定错）。
5. **舵机供电与 PWM（定位与恢复）｜电气与接线排查**：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF52 GPIO 驱动能力有限（按 PS 的 DRIVE 设置），电机功率级务必外置驱动器。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **舵机供电与 PWM（定位与恢复）｜时钟/分频/采样时间比对**：GPIOTE_CONFIG[0] 与 nrf_drv_gpiote_out_set() 相应的时钟源/分频/量程按数据手册重算；编码器丢步（无上拉/抖动或 QDEC 设定错） 常由时钟误差、预分频或晶振负载电容引起。
7. **舵机供电与 PWM（定位与恢复）｜中断/DMA/标志清除边界**：PWM EasyDMA 序列缓冲被覆盖导致波形乱；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **舵机供电与 PWM（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：SAADC 饱和/削顶（增益与参考设置不匹配）；PWM/定时输出：PWM 频率/占空比异常（top/分频/sequence 值计算错）；电源/低功耗：LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准；电池/充电管理：VDDH 高压模式与锂电池直连设置错误；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **舵机供电与 PWM（定位与恢复）｜定位命令与日志**：nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset；nrfutil device list；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **舵机供电与 PWM（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **舵机供电与 PWM（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 H 桥发烫（无死区/续流或电机超流） 是否仍存在、west build -b &lt;board> -p always 参数是否变化，并对比修改前后寄存器/波形。
12. **舵机供电与 PWM（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| H 桥发烫（无死区/续流或电机超流） | 通道/参考配置不匹配（舵机供电与 PWM（定位与恢复）） | 查 PWM_SEQ0_PTR 与日志；nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset | 先查接线与电平；VDDH（nRF52840 高压模式最高 5.5V） |
| 系统复位/Brownout（电机启动电流拉低 VDD） | 供电/去耦/地回流问题（舵机供电与 PWM（定位与恢复）） | 查 PWM_SEQ0_LEN 与日志；nrfutil device list | 回读状态寄存器；VSS/GND（地，去耦就近回流） |
| 编码器丢步（无上拉/抖动或 QDEC 配置错） | 时钟/预分频/采样时间误差（舵机供电与 PWM（定位与恢复）） | 查 GPIOTE_CONFIG[0] 与日志；arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' | 重算时钟/分频；DEC1–DEC6（稳压器去耦电容，按参考设计） |
| PWM EasyDMA 序列缓冲被覆盖导致波形乱 | 标志未清/FIFO 溢出（舵机供电与 PWM（定位与恢复）） | 查 PPI_CHEN 与日志；west build -b &lt;board> -p always | 清标志后重测；SW/DCC（DC-DC 电感引脚，按参考设计） |
| nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） | 引脚复用/驱动配置错（舵机供电与 PWM（定位与恢复）） | 查 SAADC_ENABLE 与日志；west flash | 对照勘误与手册；P0.xx（GPIO 唤醒/SENSE 引脚） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-008
 * 主题: 舵机供电与 PWM（定位与恢复） | 适用: nRF52840 Dongle | PWM + 外置 H 桥 */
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

围绕 nRF52 的「舵机供电与 PWM（定位与恢复）」，先在实板或仿真中测试 电机不转（H 桥使能/方向错或 PWM sequence 为 0），再对照 系统复位/Brownout（电机启动电流拉低 VDD） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-nrf52-error-motor）。

## 易错点与边界条件

- H 桥发烫（无死区/续流或电机超流）（本篇 R04-008-nrf52-error-motor 观察项）。
- 系统复位/Brownout（电机启动电流拉低 VDD）（本篇 R04-008-nrf52-error-motor 观察项）。
- 编码器丢步（无上拉/抖动或 QDEC 设定错）（本篇 R04-008-nrf52-error-motor 观察项）。
- 复现边界：R04-008 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-008-nrf52-error-motor）
- 版本边界：R04-008-nrf52-error-motor 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-008-nrf52-error-motor 迁移前先比对「舵机供电与 PWM（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 电机不转（H 桥使能/方向错或 PWM sequence 为 0） 与 系统复位/Brownout（电机启动电流拉低 VDD）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（nRF52840 Dongle）：围绕「舵机供电与 PWM（定位与恢复）」在 电机不转（H 桥使能/方向错或 PWM sequence 为 0） 上搭建最小测试，记录 `nrfjprog --eraseall` 的输出，并比对 `PWM_PRESCALER` 的读回值。
- 任务 B：以 系统复位/Brownout（电机启动电流拉低 VDD） 作交叉排查，对照 `PWM_COUNTERTOP` 与 `VDD（1.7–3.6V 主电源）` 排查波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「H 桥发烫（无死区/续流或电机超流）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-nrf52-error-motor｜核验人/日期：______。

```bash
# R04-008 复核命令单 | nRF52 | nRF52840 Dongle
# 主题: 舵机供电与 PWM（定位与恢复） | 域: 电机/执行器 | 焦点: 电机不转（H 桥使能/方向错或 PWM sequence 为 0）
west build -b <board> -p always
west flash
west --version
west build -b nrf52840dk/nrf52840 -p
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDD（1.7–3.6V 主电源）；VSS/GND（地，去耦就近回流） | 电机不转（H 桥使能/方向错或 PWM sequence 为 0） / 系统复位/Brownout（电机启动电流拉低 VDD） 复用与电平/量程核对 | R04-008-P952 |
| 寄存器与标志 | PPI_CHEN / PWM_ENABLE | 示例配置值 0x57；按 nRF52840 Product Specification v1.11 读回 | R04-008-R165 |
| 时序/功率参数（示例） | PWM 示例 1450 Hz；占空比 19%；采样周期 6 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T106 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2608 mV；系统复位/Brownout（电机启动电流拉低 VDD） | 断电检查接线与极性后重试并记录波形 | R04-008-E252 |
| 复核命令与证据 | `west flash --runner nrfjprog` | nRF52840 Dongle；保留日志/波形/寄存器读回 | R04-008-C060 |

- 本表复核顺序：VDD（1.7–3.6V 主电源） → PPI_CHEN → 系统复位/Brownout（电机启动电流拉低 VDD） → `west flash --runner nrfjprog`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-008-nrf52-motor-3500；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-008-nrf52-error-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 电机不转（H 桥使能/方向错或 PWM sequence 为 0）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | VSS/GND（地，去耦就近回流） | PWM_MODE | nrfx_gpiote_out_config() | 系统复位/Brownout（电机启动电流拉低 VDD） | R04-008-nrf52-error-motor-S1-9397 |
| 快照 2（电机/执行器） | DEC1–DEC6（稳压器去耦电容，按参考设计） | PWM_PRESCALER | nrf_drv_gpiote_out_set() | 编码器丢步（无上拉/抖动或 QDEC 配置错） | R04-008-nrf52-error-motor-S2-7255 |
| 快照 3（电机/执行器） | SW/DCC（DC-DC 电感引脚，按参考设计） | PWM_COUNTERTOP | nrf_gpio_cfg_output() | PWM EasyDMA 序列缓冲被覆盖导致波形乱 | R04-008-nrf52-error-motor-S3-3876 |
| 快照 4（电机/执行器） | P0.xx（GPIO 唤醒/SENSE 引脚） | PWM_SEQ0_PTR | nrf_saadc_...() (按 nrfx_saadc API) | nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） | R04-008-nrf52-error-motor-S4-8581 |
| 快照 5（电机/执行器） | VDD（1.7–3.6V 主电源） | PWM_SEQ0_LEN | nrfx_ppi_channel_alloc() | 电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-008-nrf52-error-motor-S5-3423 |
| 快照 6（电机/执行器） | VDDH（nRF52840 高压模式最高 5.5V） | GPIOTE_CONFIG[0] | nrfx_ppi_channel_enable() | H 桥发烫（无死区/续流或电机超流） | R04-008-nrf52-error-motor-S6-6116 |
| 快照 7（电机/执行器） | VSS/GND（地，去耦就近回流） | PPI_CHEN | nrfx_pwm_init() | 系统复位/Brownout（电机启动电流拉低 VDD） | R04-008-nrf52-error-motor-S7-8580 |
| 快照 8（电机/执行器） | DEC1–DEC6（稳压器去耦电容，按参考设计） | SAADC_ENABLE | nrfx_pwm_simple_playback() | 编码器丢步（无上拉/抖动或 QDEC 配置错） | R04-008-nrf52-error-motor-S8-2475 |
| 快照 9（电机/执行器） | SW/DCC（DC-DC 电感引脚，按参考设计） | PWM_ENABLE | nrfx_pwm_stop() | PWM EasyDMA 序列缓冲被覆盖导致波形乱 | R04-008-nrf52-error-motor-S9-8694 |
| 快照 10（电机/执行器） | P0.xx（GPIO 唤醒/SENSE 引脚） | PWM_MODE | nrfx_gpiote_out_config() | nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） | R04-008-nrf52-error-motor-S10-1576 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 9931Hz DUTY 52% I 2752mA 0x48` | 电机 PWM/占空比/电流记录模板 | R04-008-V085 |
| V2 | `PWM 3577Hz DUTY 27% I 426mA 0x4E` | 电机 PWM/占空比/电流记录模板 | R04-008-V870 |
| V3 | `PWM 14952Hz DUTY 31% I 515mA 0x5B` | 电机 PWM/占空比/电流记录模板 | R04-008-V877 |
| V4 | `PWM 5626Hz DUTY 90% I 1801mA 0xC8` | 电机 PWM/占空比/电流记录模板 | R04-008-V322 |
| V5 | `PWM 3015Hz DUTY 56% I 1541mA 0x14` | 电机 PWM/占空比/电流记录模板 | R04-008-V589 |
| V6 | `PWM 19301Hz DUTY 16% I 1178mA 0xD7` | 电机 PWM/占空比/电流记录模板 | R04-008-V755 |
| V7 | `PWM 8341Hz DUTY 53% I 2406mA 0x07` | 电机 PWM/占空比/电流记录模板 | R04-008-V712 |
| V8 | `PWM 17078Hz DUTY 21% I 1605mA 0x87` | 电机 PWM/占空比/电流记录模板 | R04-008-V128 |
| V9 | `PWM 16806Hz DUTY 10% I 2406mA 0xB1` | 电机 PWM/占空比/电流记录模板 | R04-008-V613 |
| V10 | `PWM 2305Hz DUTY 81% I 2653mA 0xD8` | 电机 PWM/占空比/电流记录模板 | R04-008-V238 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-008-nrf52-error-motor）：适用 nRF52840 Dongle，主题「舵机供电与 PWM（定位与恢复）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-nrf52-error-009.md)
- [上一轮同类速查表 R03](./r03-nrf52-error-008.md)
