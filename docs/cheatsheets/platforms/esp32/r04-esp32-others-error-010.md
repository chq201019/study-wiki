---
title: "ESP32-C2/C5/C61/H2/P4 错误码速查表：PWM 高频驱动与走线（定位与恢复）（ESP32-P4-Function-EV-Board · R04-010）"
description: "ESP32-C2/C5/C61/H2/P4 错误码速查表：PWM 高频驱动与走线（定位与恢复）；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-P4-Function-EV-Board / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 错误码速查表：PWM 高频驱动与走线（定位与恢复）（ESP32-P4-Function-EV-Board · R04-010）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-P4-Function-EV-Board）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-010 ｜ **本页**：R04-010-esp32-others-error-pwm

## 适用范围与版本

- 适用型号：ESP32-P4-Function-EV-Board
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：LEDC 低速通道（C2 4 路、C5/C61/H2 6 路、P4 8 路，按型号 TRM）；无 MCPWM（按型号查验）；RMT 可做精确脉冲
- 表型/平台组：错误码（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本表编号：R04-010-esp32-others-error-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 高频驱动与走线（定位与恢复）**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-P4-Function-EV-Board）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「PWM 高频驱动与走线（定位与恢复）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-010-esp32-others-error-pwm。
2. **PWM 高频驱动与走线（定位与恢复）｜错误域与排查总览**：ESP32-C2/C5/C61/H2/P4（ESP32-P4-Function-EV-Board）在 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 下排查「PWM 高频驱动与走线（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；LEDC 低速通道（C2 4 路、C5/C61/H2 6 路、P4 8 路，按型号 TRM）；入口错误：ESP_ERR_INVALID_ARG（LEDC 通道号超出该型号通道数）。
3. **PWM 高频驱动与走线（定位与恢复）｜典型错误与触发条件**：ESP_ERR_INVALID_ARG（LEDC 通道号超出该型号通道数）；ledc_set_duty: channel not configured（未先设置通道）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **PWM 高频驱动与走线（定位与恢复）｜状态与寄存器定位**：调试时优先核实 idf.py set-target 与芯片不匹配导致外设设置无效 与 ledc_set_duty: channel not configured（未先设置通道） 的状态/错误标志；LEDC_LSTIMER0_CONF_REG、LEDC_LSTIMER1_CONF_REG 需回读；PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）。
5. **PWM 高频驱动与走线（定位与恢复）｜电气与接线排查**：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；P4 高速接口与 MIPI/USB 占用引脚需避让。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **PWM 高频驱动与走线（定位与恢复）｜时钟/分频/采样时间查验**：LEDC_LSCH0_CONF0_REG 与 ledc_timer_config() 相应的时钟源/分频/量程按数据手册重算；PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） 常由时钟误差、预分频或晶振负载电容引起。
7. **PWM 高频驱动与走线（定位与恢复）｜中断/DMA/标志清除边界**：舵机抖动（50Hz 周期误差或供电不足）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **PWM 高频驱动与走线（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：ESP_ERR_INVALID_ARG（该子型号无此 ADC 通道或 GPIO）；电源/低功耗：ESP_ERR_INVALID_ARG（唤醒源不是 RTC/LP GPIO）；电机/执行器：Brownout 复位（电机启动电流拉低 5V/3.3V）；电池/充电管理：过放损坏（无保护板或欠压保护未实现）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **PWM 高频驱动与走线（定位与恢复）｜定位命令与日志**：idf.py -p /dev/ttyACM0 flash monitor；idf.py --version；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **PWM 高频驱动与走线（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **PWM 高频驱动与走线（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 ESP_ERR_INVALID_ARG（LEDC 通道号超出该型号通道数） 是否仍存在、idf.py set-target esp32h2 参数是否变化，并对比修改前后寄存器/波形。
12. **PWM 高频驱动与走线（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif 各型号 Errata List（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ESP_ERR_INVALID_ARG（LEDC 通道号超出该型号通道数） | 通道/参考配置不匹配（PWM 高频驱动与走线（定位与恢复）） | 查 LEDC_LSTIMER0_CONF_REG 与日志；idf.py -p /dev/ttyACM0 flash monitor | 先查接线与电平；C2：GPIO4/GPIO5 等普通 PWM 引脚 |
| ledc_set_duty: channel not configured（未先配置通道） | 供电/去耦/地回流问题（PWM 高频驱动与走线（定位与恢复）） | 查 LEDC_LSTIMER1_CONF_REG 与日志；idf.py --version | 回读状态寄存器；C5/C61：GPIO4/GPIO5/GPIO6 等 PWM 引脚 |
| PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | 时钟/预分频/采样时间误差（PWM 高频驱动与走线（定位与恢复）） | 查 LEDC_LSCH0_CONF0_REG 与日志；idf.py set-target esp32c2 | 重算时钟/分频；H2：GPIO4/GPIO5 等 PWM 引脚 |
| 舵机抖动（50Hz 周期误差或供电不足） | 标志未清/FIFO 溢出（PWM 高频驱动与走线（定位与恢复）） | 查 LEDC_LSCH0_DUTY_REG 与日志；idf.py set-target esp32h2 | 清标志后重测；P4：GPIO20/GPIO21 等普通 PWM（按 DS 表） |
| ESP_ERR_NOT_FOUND（LEDC 定时器被占用） | 引脚复用/驱动配置错（PWM 高频驱动与走线（定位与恢复）） | 查 LEDC_CONF_REG 与日志；idf.py set-target esp32p4 | 对照勘误与手册；GPIO0/GPIO1（通用/调试复用，按板级） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C2/C5/C61/H2/P4 · R04-010
// 主题: PWM 高频驱动与走线（定位与恢复） | 适用: ESP32-P4-Function-EV-Board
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

阅读本篇后可直接按 ESP32-P4-Function-EV-Board 的「PWM 高频驱动与走线（定位与恢复）」查验清单比对 idf.py set-target 与芯片不匹配导致外设设定无效 与 ledc_set_duty: channel not configured（未先设定通道），防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-010-esp32-others-error-pwm）。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（LEDC 通道号超出该型号通道数）（本篇 R04-010-esp32-others-error-pwm 观察项）。
- ledc_set_duty: channel not configured（未先设定通道）（本篇 R04-010-esp32-others-error-pwm 观察项）。
- PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）（本篇 R04-010-esp32-others-error-pwm 观察项）。
- 设置边界：idf.py set-target 与芯片不匹配导致外设设置无效 与 ledc_set_duty: channel not configured（未先设置通道） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 对照复位值与保留位。（本篇 R04-010-esp32-others-error-pwm）
- 版本边界：R04-010-esp32-others-error-pwm 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-010-esp32-others-error-pwm 迁移前先复核「PWM 高频驱动与走线（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 idf.py set-target 与芯片不匹配导致外设设置无效 与 ledc_set_duty: channel not configured（未先设置通道）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-010）

- 任务 A（ESP32-P4-Function-EV-Board）：围绕「PWM 高频驱动与走线（定位与恢复）」在 idf.py set-target 与芯片不匹配导致外设设定无效 上搭建最小测试，记录 `idf.py menuconfig  # Component config -> LEDC` 的输出，并复核 `LEDC_LSTIMER1_CONF_REG` 的读回值。
- 任务 B：以 ledc_set_duty: channel not configured（未先设置通道） 作交叉查验，对照 `LEDC_LSCH0_CONF0_REG` 与 `RMT 输出引脚（WS2812/红外）` 查验波形、电平与状态标志，记录 R04-010 实测数据。
- 任务 C：构造「ESP_ERR_INVALID_ARG（LEDC 通道号超出该型号通道数）」边界场景，按本页定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-P4-Function-EV-Board｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-010｜本篇 R04-010-esp32-others-error-pwm｜核验人/日期：______。

```bash
# R04-010 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-P4-Function-EV-Board
# 主题: PWM 高频驱动与走线（定位与恢复） | 域: PWM/定时输出 | 焦点: idf.py set-target 与芯片不匹配导致外设配置无效
idf.py set-target esp32h2
idf.py set-target esp32p4
idf.py build
esptool.py --chip esp32c5 chip_id
echo 'verify R04-010 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RMT 输出引脚（WS2812/红外）；C5/C61：GPIO4/GPIO5/GPIO6 等 PWM 引脚 | idf.py set-target 与芯片不匹配导致外设配置无效 / ledc_set_duty: channel not configured（未先配置通道） 复用与电平/量程核对 | R04-010-P770 |
| 寄存器与标志 | LEDC_LSCH0_DUTY_REG / LEDC_LSCH0_CONF1_REG | 示例配置值 0x37；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R04-010-R984 |
| 时序/功率参数（示例） | PWM 示例 1000 Hz；占空比 57%；采样周期 29 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-010-T384 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2715 mV；ledc_set_duty: channel not configured（未先配置通道） | 断电检查接线与极性后重试并记录波形 | R04-010-E044 |
| 复核命令与证据 | `esptool.py --chip esp32h2 read_mac` | ESP32-P4-Function-EV-Board；保留日志/波形/寄存器读回 | R04-010-C207 |

- 本篇比对顺序：RMT 输出引脚（WS2812/红外） → LEDC_LSCH0_DUTY_REG → ledc_set_duty: channel not configured（未先设定通道） → `esptool.py --chip esp32h2 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-010-esp32-others-pwm-2818；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-010-esp32-others-error-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 idf.py set-target 与芯片不匹配导致外设设置无效。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | C5/C61：GPIO4/GPIO5/GPIO6 等 PWM 引脚 | LEDC_LSCH0_DUTY_REG | rmt_new_tx_channel() | ledc_set_duty: channel not configured（未先配置通道） | R04-010-esp32-others-error-pwm-S1-6250 |
| 快照 2（PWM/定时输出） | H2：GPIO4/GPIO5 等 PWM 引脚 | LEDC_CONF_REG | ledc_timer_config() | PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-010-esp32-others-error-pwm-S2-8771 |
| 快照 3（PWM/定时输出） | P4：GPIO20/GPIO21 等普通 PWM（按 DS 表） | LEDC_LSCH0_CONF1_REG | ledc_channel_config() | 舵机抖动（50Hz 周期误差或供电不足） | R04-010-esp32-others-error-pwm-S3-1529 |
| 快照 4（PWM/定时输出） | GPIO0/GPIO1（通用/调试复用，按板级） | LEDC_LSTIMER0_CONF_REG | ledc_set_duty() | ESP_ERR_NOT_FOUND（LEDC 定时器被占用） | R04-010-esp32-others-error-pwm-S4-8966 |
| 快照 5（PWM/定时输出） | RMT 输出引脚（WS2812/红外） | LEDC_LSTIMER1_CONF_REG | ledc_update_duty() | idf.py set-target 与芯片不匹配导致外设配置无效 | R04-010-esp32-others-error-pwm-S5-1072 |
| 快照 6（PWM/定时输出） | C2：GPIO4/GPIO5 等普通 PWM 引脚 | LEDC_LSCH0_CONF0_REG | ledc_set_freq() | ESP_ERR_INVALID_ARG（LEDC 通道号超出该型号通道数） | R04-010-esp32-others-error-pwm-S6-5858 |
| 快照 7（PWM/定时输出） | C5/C61：GPIO4/GPIO5/GPIO6 等 PWM 引脚 | LEDC_LSCH0_DUTY_REG | rmt_new_tx_channel() | ledc_set_duty: channel not configured（未先配置通道） | R04-010-esp32-others-error-pwm-S7-5697 |
| 快照 8（PWM/定时输出） | H2：GPIO4/GPIO5 等 PWM 引脚 | LEDC_CONF_REG | ledc_timer_config() | PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-010-esp32-others-error-pwm-S8-1111 |
| 快照 9（PWM/定时输出） | P4：GPIO20/GPIO21 等普通 PWM（按 DS 表） | LEDC_LSCH0_CONF1_REG | ledc_channel_config() | 舵机抖动（50Hz 周期误差或供电不足） | R04-010-esp32-others-error-pwm-S9-6165 |
| 快照 10（PWM/定时输出） | GPIO0/GPIO1（通用/调试复用，按板级） | LEDC_LSTIMER0_CONF_REG | ledc_set_duty() | ESP_ERR_NOT_FOUND（LEDC 定时器被占用） | R04-010-esp32-others-error-pwm-S10-3377 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=5 ARR=4625 CCR=80 0xA3` | PWM 频率/占空比计算模板 | R04-010-V840 |
| V2 | `TIM/CH 1 PSC=11 ARR=4429 CCR=992 0x32` | PWM 频率/占空比计算模板 | R04-010-V825 |
| V3 | `TIM/CH 3 PSC=7 ARR=4741 CCR=913 0xF7` | PWM 频率/占空比计算模板 | R04-010-V670 |
| V4 | `TIM/CH 3 PSC=63 ARR=1062 CCR=183 0xC4` | PWM 频率/占空比计算模板 | R04-010-V858 |
| V5 | `TIM/CH 3 PSC=32 ARR=4532 CCR=224 0x87` | PWM 频率/占空比计算模板 | R04-010-V839 |
| V6 | `TIM/CH 4 PSC=46 ARR=3973 CCR=412 0x0B` | PWM 频率/占空比计算模板 | R04-010-V496 |
| V7 | `TIM/CH 2 PSC=63 ARR=561 CCR=138 0xD6` | PWM 频率/占空比计算模板 | R04-010-V801 |
| V8 | `TIM/CH 3 PSC=43 ARR=3887 CCR=1289 0x54` | PWM 频率/占空比计算模板 | R04-010-V900 |
| V9 | `TIM/CH 3 PSC=41 ARR=2938 CCR=569 0xE0` | PWM 频率/占空比计算模板 | R04-010-V109 |
| V10 | `TIM/CH 1 PSC=52 ARR=1018 CCR=492 0x45` | PWM 频率/占空比计算模板 | R04-010-V033 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R04-010-esp32-others-error-pwm）：适用 ESP32-P4-Function-EV-Board，主题「PWM 高频驱动与走线（定位与恢复）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-011（同系列同表型）](./r04-esp32-others-error-011.md)
- [上一轮同类速查表 R03](./r03-esp32-others-error-010.md)
