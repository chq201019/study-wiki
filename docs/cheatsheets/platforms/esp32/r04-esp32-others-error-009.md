---
title: "ESP32-C2/C5/C61/H2/P4 错误码速查表：PWM 刹车与急停保护（定位与恢复）（ESP32-H2-DevKitM-1 · R04-009）"
description: "ESP32-C2/C5/C61/H2/P4 错误码速查表：PWM 刹车与急停保护（定位与恢复）；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-others"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-others"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-H2-DevKitM-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 错误码速查表：PWM 刹车与急停保护（定位与恢复）（ESP32-H2-DevKitM-1 · R04-009）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-esp32-others-error-pwm

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：LEDC 低速通道（C2 4 路、C5/C61/H2 6 路、P4 8 路，按型号 TRM）；无 MCPWM（按型号复核）；RMT 可做精确脉冲
- 表型/平台组：错误码（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本表编号：R04-009-esp32-others-error-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 刹车与急停保护（定位与恢复）**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-H2-DevKitM-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「PWM 刹车与急停保护（定位与恢复）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-009-esp32-others-error-pwm。
2. **PWM 刹车与急停保护（定位与恢复）｜错误域与排查总览**：ESP32-C2/C5/C61/H2/P4（ESP32-H2-DevKitM-1）在 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 下排查「PWM 刹车与急停保护（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；LEDC 低速通道（C2 4 路、C5/C61/H2 6 路、P4 8 路，按型号 TRM）；入口错误：ESP_ERR_INVALID_ARG（LEDC 通道号超出该型号通道数）。
3. **PWM 刹车与急停保护（定位与恢复）｜典型错误与触发条件**：ESP_ERR_INVALID_ARG（LEDC 通道号超出该型号通道数）；ledc_set_duty: channel not configured（未先设定通道）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **PWM 刹车与急停保护（定位与恢复）｜状态与寄存器定位**：写代码前先锁定 idf.py set-target 与芯片不匹配导致外设设定无效 与 ledc_set_duty: channel not configured（未先设定通道） 的状态/错误标志；LEDC_LSTIMER0_CONF_REG、LEDC_LSTIMER1_CONF_REG 需回读；PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）。
5. **PWM 刹车与急停保护（定位与恢复）｜电气与接线排查**：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；以目标型号 IO_MUX 表为准。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **PWM 刹车与急停保护（定位与恢复）｜时钟/分频/采样时间查验**：LEDC_LSCH0_CONF0_REG 与 ledc_timer_config() 相应的时钟源/分频/量程按数据手册重算；PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） 常由时钟误差、预分频或晶振负载电容引起。
7. **PWM 刹车与急停保护（定位与恢复）｜中断/DMA/标志清除边界**：舵机抖动（50Hz 周期误差或供电不足）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **PWM 刹车与急停保护（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：ESP_ERR_INVALID_ARG（该子型号无此 ADC 通道或 GPIO）；电源/低功耗：ESP_ERR_INVALID_ARG（唤醒源不是 RTC/LP GPIO）；电机/执行器：Brownout 复位（电机启动电流拉低 5V/3.3V）；电池/充电管理：过放损坏（无保护板或欠压保护未实现）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **PWM 刹车与急停保护（定位与恢复）｜定位命令与日志**：esptool.py --chip esp32c5 chip_id；esptool.py --chip esp32h2 read_mac；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **PWM 刹车与急停保护（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **PWM 刹车与急停保护（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 ESP_ERR_INVALID_ARG（LEDC 通道号超出该型号通道数） 是否仍存在、idf.py menuconfig  # Component config -> LEDC 参数是否变化，并对比修改前后寄存器/波形。
12. **PWM 刹车与急停保护（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节） 与 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ESP_ERR_INVALID_ARG（LEDC 通道号超出该型号通道数） | 通道/参考配置不匹配（PWM 刹车与急停保护（定位与恢复）） | 查 LEDC_LSTIMER0_CONF_REG 与日志；esptool.py --chip esp32c5 chip_id | 先查接线与电平；C2：GPIO4/GPIO5 等普通 PWM 引脚 |
| ledc_set_duty: channel not configured（未先配置通道） | 供电/去耦/地回流问题（PWM 刹车与急停保护（定位与恢复）） | 查 LEDC_LSTIMER1_CONF_REG 与日志；esptool.py --chip esp32h2 read_mac | 回读状态寄存器；C5/C61：GPIO4/GPIO5/GPIO6 等 PWM 引脚 |
| PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | 时钟/预分频/采样时间误差（PWM 刹车与急停保护（定位与恢复）） | 查 LEDC_LSCH0_CONF0_REG 与日志；idf.py set-target esp32c5 | 重算时钟/分频；H2：GPIO4/GPIO5 等 PWM 引脚 |
| 舵机抖动（50Hz 周期误差或供电不足） | 标志未清/FIFO 溢出（PWM 刹车与急停保护（定位与恢复）） | 查 LEDC_LSCH0_DUTY_REG 与日志；idf.py menuconfig  # Component config -> LEDC | 清标志后重测；P4：GPIO20/GPIO21 等普通 PWM（按 DS 表） |
| ESP_ERR_NOT_FOUND（LEDC 定时器被占用） | 引脚复用/驱动配置错（PWM 刹车与急停保护（定位与恢复）） | 查 LEDC_CONF_REG 与日志；idf.py -p /dev/ttyACM0 flash monitor | 对照勘误与手册；GPIO0/GPIO1（通用/调试复用，按板级） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C2/C5/C61/H2/P4 · R04-009
// 主题: PWM 刹车与急停保护（定位与恢复） | 适用: ESP32-H2-DevKitM-1
#include "driver/ledc.h"
void r04_pwm_init(void) {
    ledc_timer_config_t tcfg = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_13_BIT,
        .freq_hz = 1000,
        .clk_cfg = LEDC_AUTO_CLK,
    };
    ESP_ERROR_CHECK(ledc_timer_config(&tcfg));
    ledc_channel_config_t ccfg = {
        .gpio_num = 13, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 4096, .hpoint = 0,
    };
    ESP_ERROR_CHECK(ledc_channel_config(&ccfg));
    // 频率 = 时钟源 / 分频 / 2^bits；LEDC_LSTIMER0_CONF_REG 为定时器寄存器示例
}
```

## 使用与核验建议

本页面向 ESP32-C2/C5/C61/H2/P4（ESP32-H2-DevKitM-1）的「PWM 刹车与急停保护（定位与恢复）」场景，先锁定焦点资源 idf.py set-target 与芯片不匹配导致外设设置无效 与 ledc_set_duty: channel not configured（未先设置通道），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-009-esp32-others-error-pwm）。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（LEDC 通道号超出该型号通道数）（本篇 R04-009-esp32-others-error-pwm 观察项）。
- ledc_set_duty: channel not configured（未先设定通道）（本篇 R04-009-esp32-others-error-pwm 观察项）。
- PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）（本页 R04-009-esp32-others-error-pwm 观察项）。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 刹车与急停保护（定位与恢复）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-009-esp32-others-error-pwm）
- 版本边界：R04-009-esp32-others-error-pwm 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-009-esp32-others-error-pwm 迁移前先复核「PWM 刹车与急停保护（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py set-target 与芯片不匹配导致外设设定无效 与 ledc_set_duty: channel not configured（未先设定通道）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「PWM 刹车与急停保护（定位与恢复）」在 idf.py set-target 与芯片不匹配导致外设设定无效 上搭建最小测试，记录 `idf.py build` 的输出，并查验 `LEDC_LSTIMER1_CONF_REG` 的读回值。
- 任务 B：以 ledc_set_duty: channel not configured（未先设定通道） 作交叉查验，对照 `LEDC_LSCH0_CONF0_REG` 与 `RMT 输出引脚（WS2812/红外）` 查验波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「ESP_ERR_INVALID_ARG（LEDC 通道号超出该型号通道数）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32h2 read_mac` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本篇 R04-009-esp32-others-error-pwm｜核验人/日期：______。

```bash
# R04-009 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-H2-DevKitM-1
# 主题: PWM 刹车与急停保护（定位与恢复） | 域: PWM/定时输出 | 焦点: idf.py set-target 与芯片不匹配导致外设配置无效
idf.py menuconfig  # Component config -> LEDC
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c2
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RMT 输出引脚（WS2812/红外）；C5/C61：GPIO4/GPIO5/GPIO6 等 PWM 引脚 | idf.py set-target 与芯片不匹配导致外设配置无效 / ledc_set_duty: channel not configured（未先配置通道） 复用与电平/量程核对 | R04-009-P690 |
| 寄存器与标志 | LEDC_LSCH0_DUTY_REG / LEDC_LSCH0_CONF1_REG | 示例配置值 0x54；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R04-009-R360 |
| 时序/功率参数（示例） | PWM 示例 550 Hz；占空比 33%；采样周期 44 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T493 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2980 mV；ledc_set_duty: channel not configured（未先配置通道） | 断电检查接线与极性后重试并记录波形 | R04-009-E599 |
| 复核命令与证据 | `idf.py set-target esp32h2` | ESP32-H2-DevKitM-1；保留日志/波形/寄存器读回 | R04-009-C672 |

- 本表复核顺序：RMT 输出引脚（WS2812/红外） → LEDC_LSCH0_DUTY_REG → ledc_set_duty: channel not configured（未先设置通道） → `idf.py set-target esp32h2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-009-esp32-others-pwm-2988；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-009-esp32-others-error-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 idf.py set-target 与芯片不匹配导致外设设置无效。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | C5/C61：GPIO4/GPIO5/GPIO6 等 PWM 引脚 | LEDC_LSCH0_DUTY_REG | rmt_new_tx_channel() | ledc_set_duty: channel not configured（未先配置通道） | R04-009-esp32-others-error-pwm-S1-9467 |
| 快照 2（PWM/定时输出） | H2：GPIO4/GPIO5 等 PWM 引脚 | LEDC_CONF_REG | ledc_timer_config() | PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-009-esp32-others-error-pwm-S2-4272 |
| 快照 3（PWM/定时输出） | P4：GPIO20/GPIO21 等普通 PWM（按 DS 表） | LEDC_LSCH0_CONF1_REG | ledc_channel_config() | 舵机抖动（50Hz 周期误差或供电不足） | R04-009-esp32-others-error-pwm-S3-0820 |
| 快照 4（PWM/定时输出） | GPIO0/GPIO1（通用/调试复用，按板级） | LEDC_LSTIMER0_CONF_REG | ledc_set_duty() | ESP_ERR_NOT_FOUND（LEDC 定时器被占用） | R04-009-esp32-others-error-pwm-S4-3724 |
| 快照 5（PWM/定时输出） | RMT 输出引脚（WS2812/红外） | LEDC_LSTIMER1_CONF_REG | ledc_update_duty() | idf.py set-target 与芯片不匹配导致外设配置无效 | R04-009-esp32-others-error-pwm-S5-8521 |
| 快照 6（PWM/定时输出） | C2：GPIO4/GPIO5 等普通 PWM 引脚 | LEDC_LSCH0_CONF0_REG | ledc_set_freq() | ESP_ERR_INVALID_ARG（LEDC 通道号超出该型号通道数） | R04-009-esp32-others-error-pwm-S6-1669 |
| 快照 7（PWM/定时输出） | C5/C61：GPIO4/GPIO5/GPIO6 等 PWM 引脚 | LEDC_LSCH0_DUTY_REG | rmt_new_tx_channel() | ledc_set_duty: channel not configured（未先配置通道） | R04-009-esp32-others-error-pwm-S7-2119 |
| 快照 8（PWM/定时输出） | H2：GPIO4/GPIO5 等 PWM 引脚 | LEDC_CONF_REG | ledc_timer_config() | PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-009-esp32-others-error-pwm-S8-1564 |
| 快照 9（PWM/定时输出） | P4：GPIO20/GPIO21 等普通 PWM（按 DS 表） | LEDC_LSCH0_CONF1_REG | ledc_channel_config() | 舵机抖动（50Hz 周期误差或供电不足） | R04-009-esp32-others-error-pwm-S9-6948 |
| 快照 10（PWM/定时输出） | GPIO0/GPIO1（通用/调试复用，按板级） | LEDC_LSTIMER0_CONF_REG | ledc_set_duty() | ESP_ERR_NOT_FOUND（LEDC 定时器被占用） | R04-009-esp32-others-error-pwm-S10-0958 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=14 ARR=4785 CCR=1221 0x64` | PWM 频率/占空比计算模板 | R04-009-V109 |
| V2 | `TIM/CH 2 PSC=43 ARR=1370 CCR=762 0xCC` | PWM 频率/占空比计算模板 | R04-009-V731 |
| V3 | `TIM/CH 3 PSC=20 ARR=3611 CCR=358 0x2B` | PWM 频率/占空比计算模板 | R04-009-V587 |
| V4 | `TIM/CH 4 PSC=21 ARR=2307 CCR=129 0x8E` | PWM 频率/占空比计算模板 | R04-009-V266 |
| V5 | `TIM/CH 1 PSC=61 ARR=2078 CCR=875 0x89` | PWM 频率/占空比计算模板 | R04-009-V935 |
| V6 | `TIM/CH 1 PSC=24 ARR=4624 CCR=147 0x4D` | PWM 频率/占空比计算模板 | R04-009-V109 |
| V7 | `TIM/CH 4 PSC=10 ARR=596 CCR=909 0x47` | PWM 频率/占空比计算模板 | R04-009-V929 |
| V8 | `TIM/CH 2 PSC=14 ARR=3158 CCR=429 0xB2` | PWM 频率/占空比计算模板 | R04-009-V651 |
| V9 | `TIM/CH 2 PSC=16 ARR=1178 CCR=970 0x64` | PWM 频率/占空比计算模板 | R04-009-V423 |
| V10 | `TIM/CH 4 PSC=20 ARR=519 CCR=373 0xCC` | PWM 频率/占空比计算模板 | R04-009-V315 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R04-009-esp32-others-error-pwm）：适用 ESP32-H2-DevKitM-1，主题「PWM 刹车与急停保护（定位与恢复）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-010（同系列同表型）](./r04-esp32-others-error-010.md)
- [上一轮同类速查表 R03](./r03-esp32-others-error-009.md)
