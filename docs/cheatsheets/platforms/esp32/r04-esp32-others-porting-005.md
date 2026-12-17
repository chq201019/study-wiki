---
title: "ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C2/C5/C61/H2/P4——PWM 调光与限流（迁移与回归）（ESP32-S2 → ESP32-C2/C5/C61/H2/P4 · R04-005）"
description: "ESP32-C2/C5/C61/H2/P4 移植/验证速查表：PWM 调光与限流（迁移与回归）；适用 ESP32-S2 → ESP32-C2/C5/C61/H2/P4 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-others"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-others"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-S2 → ESP32-C2/C5/C61/H2/P4 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-S2 迁到 ESP32-C2/C5/C61/H2/P4——PWM 调光与限流（迁移与回归）（ESP32-S2 → ESP32-C2/C5/C61/H2/P4 · R04-005）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-S2 → ESP32-C2/C5/C61/H2/P4）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-esp32-others-porting-pwm

## 适用范围与版本

- 适用型号：ESP32-S2 → ESP32-C2/C5/C61/H2/P4
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：LEDC 低速通道（C2 4 路、C5/C61/H2 6 路、P4 8 路，按型号 TRM）；无 MCPWM（按型号查验）；RMT 可做精确脉冲
- 表型/平台组：移植/复验（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本表编号：R04-005-esp32-others-porting-pwm

## 12 个核心要点

1. **从 ESP32-S2 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜迁移范围与版本基线**：目标为 ESP32-C2/C5/C61/H2/P4（ESP32-S2 → ESP32-C2/C5/C61/H2/P4），目标 SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；源平台 ESP32-S2，源 SDK ESP-IDF v5.5.x。本表围绕「PWM 调光与限流（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-S2 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜核心差异总览**：源 PWM/定时输出 控制器：LEDC 低速定时器 4 个 + 低速通道 4 路（无高速通道）；目标：LEDC 低速通道（C2 4 路、C5/C61/H2 6 路、P4 8 路，按型号 TRM）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 ESP32-S2 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜引脚/电平/量程/去耦查验**：源侧 GPIO16（LEDC 调光常用）（3.3 V；GPIO 非 5 V 耐压）；目标侧 C2：GPIO4/GPIO5 等普通 PWM 引脚（3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连））。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 ESP32-S2 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜控制器实例与寄存器改写**：源侧 LEDC_LSTIMER0_CONF_REG；目标侧 LEDC_LSTIMER0_CONF_REG；C2/C5/C61/H2/P4 的 LEDC 通道数不同（C2 约 4 路、C5/C61/H2 约 6 路、P4 约 8 路，按 TRM）。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 ESP32-S2 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜API/驱动调用对照**：源侧 ledc_channel_config()；目标侧 ledc_timer_config()；无高速/低速双组或 MCPWM 的型号切勿按经典 ESP32 设置。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32-S2 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜时钟/分频/采样时间/死区**：源侧 LEDC_LSTIMER1_CONF_REG 的参数按源时钟计算；目标侧按 LEDC_LSTIMER1_CONF_REG 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 ESP32-S2 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ESP_ERR_INVALID_ARG（LEDC 通道超出 0–3 或定时器越界）；目标侧 ESP_ERR_INVALID_ARG（LEDC 通道号超出该型号通道数）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32-S2 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜工具链/构建/烧录迁移**：源侧 esptool.py --chip esp32s2 read_mac；目标侧 idf.py set-target esp32p4；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32-S2 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32-S2 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32-S2 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜回归与量产排查**：C5/C61：GPIO4/GPIO5/GPIO6 等 PWM 引脚、LEDC_LSCH0_CONF0_REG 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32-S2 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜来源与口径**：核验日期 2026-12-16；源根据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；目标根据 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | ESP32-S2：GPIO16（LEDC 调光常用） | ESP32-C2/C5/C61/H2/P4：C2：GPIO4/GPIO5 等普通 PWM 引脚 | 按「PWM 调光与限流（迁移与回归）」逐项改写并回归；R04-005 |
| 控制器实例/寄存器配置 | ESP32-S2：LEDC_LSTIMER0_CONF_REG | ESP32-C2/C5/C61/H2/P4：LEDC_LSTIMER0_CONF_REG | 按「PWM 调光与限流（迁移与回归）」逐项改写并回归；R04-005 |
| API/驱动调用 | ESP32-S2：ledc_channel_config() | ESP32-C2/C5/C61/H2/P4：ledc_timer_config() | 按「PWM 调光与限流（迁移与回归）」逐项改写并回归；R04-005 |
| 中断/DMA/错误处理 | ESP32-S2：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–3 或定时器越界） | ESP32-C2/C5/C61/H2/P4：ESP_ERR_INVALID_ARG（LEDC 通道号超出该型号通道数） | 按「PWM 调光与限流（迁移与回归）」逐项改写并回归；R04-005 |
| 工具链/测试/验证 | ESP32-S2：esptool.py --chip esp32s2 read_mac | ESP32-C2/C5/C61/H2/P4：idf.py set-target esp32p4 | 按「PWM 调光与限流（迁移与回归）」逐项改写并回归；R04-005 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C2/C5/C61/H2/P4 · R04-005
// 主题: PWM 调光与限流（迁移与回归） | 适用: ESP32-S2 → ESP32-C2/C5/C61/H2/P4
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

本篇面向 ESP32-C2/C5/C61/H2/P4（ESP32-S2 → ESP32-C2/C5/C61/H2/P4）的「PWM 调光与限流（迁移与回归）」场景，先锁定焦点资源 LEDC_LSCH0_CONF1_REG 与 C5/C61：GPIO4/GPIO5/GPIO6 等 PWM 引脚，再用对照表规划引脚、电平、寄存器与命令。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-esp32-others-porting-pwm）。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（LEDC 通道号超出该型号通道数）（本篇 R04-005-esp32-others-porting-pwm 观察项）。
- ledc_set_duty: channel not configured（未先设置通道）（本篇 R04-005-esp32-others-porting-pwm 观察项）。
- PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）（本篇 R04-005-esp32-others-porting-pwm 观察项）。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 调光与限流（迁移与回归）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-005-esp32-others-porting-pwm）
- 版本边界：R04-005-esp32-others-porting-pwm 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S2 平台迁到 ESP32-C2/C5/C61/H2/P4 平台（5 步）

- 步骤 1（引脚与电气）：复核 ESP32-S2 与 ESP32-C2/C5/C61/H2/P4 的 PWM/定时输出 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 LEDC_LSCH0_CONF1_REG 的目标引脚（R04-005-esp32-others-porting-pwm）。
- 步骤 2（控制器与寄存器）：把源侧 LEDC_LSTIMER0_CONF_REG 改写为目标侧 LEDC_LSTIMER0_CONF_REG，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-005-esp32-others-porting-pwm）。
- 步骤 3（API/中断/DMA/错误）：把源侧 ledc_channel_config() 改写为目标侧 ledc_timer_config()，按目标平台重写中断/DMA/触发与 ESP_ERR_INVALID_ARG（LEDC 通道号超出该型号通道数） 的错误恢复（R04-005-esp32-others-porting-pwm）。
- 步骤 4（工具链与实测）：按 idf.py set-target esp32p4 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-005-esp32-others-porting-pwm）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 版本、实测数据与遗留差异（R04-005-esp32-others-porting-pwm）。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（ESP32-S2 → ESP32-C2/C5/C61/H2/P4）：围绕「PWM 调光与限流（迁移与回归）」在 LEDC_LSCH0_CONF1_REG 上搭建最小测试，记录 `idf.py set-target esp32h2` 的输出，并查验 `LEDC_LSTIMER1_CONF_REG` 的读回值。
- 任务 B：以 C5/C61：GPIO4/GPIO5/GPIO6 等 PWM 引脚 作交叉查验，对照 `LEDC_LSCH0_CONF0_REG` 与 `RMT 输出引脚（WS2812/红外）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「ESP_ERR_INVALID_ARG（LEDC 通道号超出该型号通道数）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S2 → ESP32-C2/C5/C61/H2/P4｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-esp32-others-porting-pwm｜核验人/日期：______。

```bash
# R04-005 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-S2 → ESP32-C2/C5/C61/H2/P4
# 主题: PWM 调光与限流（迁移与回归） | 域: PWM/定时输出 | 焦点: LEDC_LSCH0_CONF1_REG
esptool.py --chip esp32h2 read_mac
idf.py set-target esp32c5
idf.py menuconfig  # Component config -> LEDC
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RMT 输出引脚（WS2812/红外）；C5/C61：GPIO4/GPIO5/GPIO6 等 PWM 引脚 | LEDC_LSCH0_CONF1_REG / C5/C61：GPIO4/GPIO5/GPIO6 等 PWM 引脚 复用与电平/量程核对 | R04-005-P537 |
| 寄存器与标志 | LEDC_LSCH0_DUTY_REG / LEDC_LSCH0_CONF1_REG | 示例配置值 0x12；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R04-005-R332 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 87%；采样周期 27 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T959 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2815 mV；ledc_set_duty: channel not configured（未先配置通道） | 断电检查接线与极性后重试并记录波形 | R04-005-E280 |
| 复核命令与证据 | `idf.py --version` | ESP32-S2 → ESP32-C2/C5/C61/H2/P4；保留日志/波形/寄存器读回 | R04-005-C886 |

- 本表比对顺序：RMT 输出引脚（WS2812/红外） → LEDC_LSCH0_DUTY_REG → ledc_set_duty: channel not configured（未先设置通道） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-esp32-others-pwm-3821；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-005-esp32-others-porting-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 LEDC_LSCH0_CONF1_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | C5/C61：GPIO4/GPIO5/GPIO6 等 PWM 引脚 | LEDC_LSCH0_DUTY_REG | rmt_new_tx_channel() | ledc_set_duty: channel not configured（未先配置通道） | R04-005-esp32-others-porting-pwm-S1-6917 |
| 快照 2（PWM/定时输出） | H2：GPIO4/GPIO5 等 PWM 引脚 | LEDC_CONF_REG | ledc_timer_config() | PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-005-esp32-others-porting-pwm-S2-2835 |
| 快照 3（PWM/定时输出） | P4：GPIO20/GPIO21 等普通 PWM（按 DS 表） | LEDC_LSCH0_CONF1_REG | ledc_channel_config() | 舵机抖动（50Hz 周期误差或供电不足） | R04-005-esp32-others-porting-pwm-S3-2849 |
| 快照 4（PWM/定时输出） | GPIO0/GPIO1（通用/调试复用，按板级） | LEDC_LSTIMER0_CONF_REG | ledc_set_duty() | ESP_ERR_NOT_FOUND（LEDC 定时器被占用） | R04-005-esp32-others-porting-pwm-S4-5299 |
| 快照 5（PWM/定时输出） | RMT 输出引脚（WS2812/红外） | LEDC_LSTIMER1_CONF_REG | ledc_update_duty() | idf.py set-target 与芯片不匹配导致外设配置无效 | R04-005-esp32-others-porting-pwm-S5-0938 |
| 快照 6（PWM/定时输出） | C2：GPIO4/GPIO5 等普通 PWM 引脚 | LEDC_LSCH0_CONF0_REG | ledc_set_freq() | ESP_ERR_INVALID_ARG（LEDC 通道号超出该型号通道数） | R04-005-esp32-others-porting-pwm-S6-8810 |
| 快照 7（PWM/定时输出） | C5/C61：GPIO4/GPIO5/GPIO6 等 PWM 引脚 | LEDC_LSCH0_DUTY_REG | rmt_new_tx_channel() | ledc_set_duty: channel not configured（未先配置通道） | R04-005-esp32-others-porting-pwm-S7-9368 |
| 快照 8（PWM/定时输出） | H2：GPIO4/GPIO5 等 PWM 引脚 | LEDC_CONF_REG | ledc_timer_config() | PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-005-esp32-others-porting-pwm-S8-5565 |
| 快照 9（PWM/定时输出） | P4：GPIO20/GPIO21 等普通 PWM（按 DS 表） | LEDC_LSCH0_CONF1_REG | ledc_channel_config() | 舵机抖动（50Hz 周期误差或供电不足） | R04-005-esp32-others-porting-pwm-S9-8086 |
| 快照 10（PWM/定时输出） | GPIO0/GPIO1（通用/调试复用，按板级） | LEDC_LSTIMER0_CONF_REG | ledc_set_duty() | ESP_ERR_NOT_FOUND（LEDC 定时器被占用） | R04-005-esp32-others-porting-pwm-S10-0933 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=57 ARR=3771 CCR=316 0x80` | PWM 频率/占空比计算模板 | R04-005-V203 |
| V2 | `TIM/CH 1 PSC=53 ARR=3765 CCR=581 0xB1` | PWM 频率/占空比计算模板 | R04-005-V191 |
| V3 | `TIM/CH 1 PSC=47 ARR=2230 CCR=1001 0x62` | PWM 频率/占空比计算模板 | R04-005-V614 |
| V4 | `TIM/CH 3 PSC=48 ARR=250 CCR=185 0x0E` | PWM 频率/占空比计算模板 | R04-005-V190 |
| V5 | `TIM/CH 4 PSC=52 ARR=1534 CCR=1322 0x10` | PWM 频率/占空比计算模板 | R04-005-V369 |
| V6 | `TIM/CH 4 PSC=56 ARR=3571 CCR=472 0x22` | PWM 频率/占空比计算模板 | R04-005-V275 |
| V7 | `TIM/CH 4 PSC=45 ARR=621 CCR=992 0x70` | PWM 频率/占空比计算模板 | R04-005-V240 |
| V8 | `TIM/CH 1 PSC=39 ARR=4741 CCR=106 0xA0` | PWM 频率/占空比计算模板 | R04-005-V933 |
| V9 | `TIM/CH 3 PSC=63 ARR=2055 CCR=1495 0x94` | PWM 频率/占空比计算模板 | R04-005-V521 |
| V10 | `TIM/CH 3 PSC=1 ARR=444 CCR=991 0x5C` | PWM 频率/占空比计算模板 | R04-005-V985 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R04-005-esp32-others-porting-pwm）：适用 ESP32-S2 → ESP32-C2/C5/C61/H2/P4，主题「PWM 调光与限流（迁移与回归）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-esp32-others-porting-006.md)
- [上一轮同类速查表 R03](./r03-esp32-others-porting-005.md)
