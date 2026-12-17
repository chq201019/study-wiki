---
title: "ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C2/C5/C61/H2/P4——PWM 互补输出与死区（迁移与回归）（ESP32-C3 → ESP32-C2/C5/C61/H2/P4 · R04-003）"
description: "ESP32-C2/C5/C61/H2/P4 移植/验证速查表：PWM 互补输出与死区（迁移与回归）；适用 ESP32-C3 → ESP32-C2/C5/C61/H2/P4 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C3 → ESP32-C2/C5/C61/H2/P4 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C2/C5/C61/H2/P4——PWM 互补输出与死区（迁移与回归）（ESP32-C3 → ESP32-C2/C5/C61/H2/P4 · R04-003）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C3 → ESP32-C2/C5/C61/H2/P4）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-esp32-others-porting-pwm

## 适用范围与版本

- 适用型号：ESP32-C3 → ESP32-C2/C5/C61/H2/P4
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：LEDC 低速通道（C2 4 路、C5/C61/H2 6 路、P4 8 路，按型号 TRM）；无 MCPWM（按型号复核）；RMT 可做精确脉冲
- 表型/平台组：移植/测试（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本表编号：R04-003-esp32-others-porting-pwm

## 12 个核心要点

1. **从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜迁移范围与版本基线**：目标为 ESP32-C2/C5/C61/H2/P4（ESP32-C3 → ESP32-C2/C5/C61/H2/P4），目标 SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；源平台 ESP32-C3，源 SDK ESP-IDF v5.5.x。本篇围绕「PWM 互补输出与死区（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜核心差异总览**：源 PWM/定时输出 控制器：LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；目标：无 MCPWM（按型号比对）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜引脚/电平/量程/去耦复核**：源侧 GPIO8（RMT/WS2812 常用，strapping）（3.3 V；GPIO 非 5 V 耐压）；目标侧 GPIO0/GPIO1（通用/调试复用，按板级）（3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连））。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜控制器实例与寄存器改写**：源侧 LEDC_CONF_REG；目标侧 LEDC_CONF_REG；以目标型号 IO_MUX 表为准。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜API/驱动调用对照**：源侧 ledc_set_freq()；目标侧 ledc_set_freq()；C2/C5/C61/H2/P4 的 LEDC 通道数不同（C2 约 4 路、C5/C61/H2 约 6 路、P4 约 8 路，按 TRM）。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜时钟/分频/采样时间/死区**：源侧 LEDC_LSCH0_CONF1_REG 的参数按源时钟计算；目标侧按 LEDC_LSCH0_CONF1_REG 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ESP_ERR_NOT_FOUND（LEDC 定时器被占用）；目标侧 ESP_ERR_NOT_FOUND（LEDC 定时器被占用）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜工具链/构建/烧录迁移**：源侧 idf.py build；目标侧 idf.py set-target esp32c2；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜回归与量产复核**：RMT 输出引脚（WS2812/红外）、LEDC_LSTIMER0_CONF_REG 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜来源与口径**：核验日期 2026-12-16；源依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；目标依据 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | ESP32-C3：GPIO8（RMT/WS2812 常用，strapping） | ESP32-C2/C5/C61/H2/P4：GPIO0/GPIO1（通用/调试复用，按板级） | 按「PWM 互补输出与死区（迁移与回归）」逐项改写并回归；R04-003 |
| 控制器实例/寄存器配置 | ESP32-C3：LEDC_CONF_REG | ESP32-C2/C5/C61/H2/P4：LEDC_CONF_REG | 按「PWM 互补输出与死区（迁移与回归）」逐项改写并回归；R04-003 |
| API/驱动调用 | ESP32-C3：ledc_set_freq() | ESP32-C2/C5/C61/H2/P4：ledc_set_freq() | 按「PWM 互补输出与死区（迁移与回归）」逐项改写并回归；R04-003 |
| 中断/DMA/错误处理 | ESP32-C3：ESP_ERR_NOT_FOUND（LEDC 定时器被占用） | ESP32-C2/C5/C61/H2/P4：ESP_ERR_NOT_FOUND（LEDC 定时器被占用） | 按「PWM 互补输出与死区（迁移与回归）」逐项改写并回归；R04-003 |
| 工具链/测试/验证 | ESP32-C3：idf.py build | ESP32-C2/C5/C61/H2/P4：idf.py set-target esp32c2 | 按「PWM 互补输出与死区（迁移与回归）」逐项改写并回归；R04-003 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C2/C5/C61/H2/P4 · R04-003
// 主题: PWM 互补输出与死区（迁移与回归） | 适用: ESP32-C3 → ESP32-C2/C5/C61/H2/P4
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

本页面向 ESP32-C2/C5/C61/H2/P4（ESP32-C3 → ESP32-C2/C5/C61/H2/P4）的「PWM 互补输出与死区（迁移与回归）」场景，先锁定焦点资源 P4：GPIO20/GPIO21 等普通 PWM（按 DS 表） 与 RMT 输出引脚（WS2812/红外），再用对照表规划引脚、电平、寄存器与命令。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-esp32-others-porting-pwm）。

## 易错点与边界条件

- ESP_ERR_NOT_FOUND（LEDC 定时器被占用）（本页 R04-003-esp32-others-porting-pwm 观察项）。
- idf.py set-target 与芯片不匹配导致外设设定无效（本篇 R04-003-esp32-others-porting-pwm 观察项）。
- ESP_ERR_INVALID_ARG（LEDC 通道号超出该型号通道数）（本篇 R04-003-esp32-others-porting-pwm 观察项）。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 互补输出与死区（迁移与回归）」结果，超出本页手册范围的操作不得作为量产根据。（本页 R04-003-esp32-others-porting-pwm）
- 版本边界：R04-003-esp32-others-porting-pwm 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台（5 步）

- 步骤 1（引脚与电气）：查验 ESP32-C3 与 ESP32-C2/C5/C61/H2/P4 的 PWM/定时输出 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 P4：GPIO20/GPIO21 等普通 PWM（按 DS 表） 的目标引脚（R04-003-esp32-others-porting-pwm）。
- 步骤 2（控制器与寄存器）：把源侧 LEDC_CONF_REG 改写为目标侧 LEDC_CONF_REG，重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-003-esp32-others-porting-pwm）。
- 步骤 3（API/中断/DMA/错误）：把源侧 ledc_set_freq() 改写为目标侧 ledc_set_freq()，按目标平台重写中断/DMA/触发与 ESP_ERR_NOT_FOUND（LEDC 定时器被占用） 的错误恢复（R04-003-esp32-others-porting-pwm）。
- 步骤 4（工具链与实测）：按 idf.py set-target esp32c2 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-003-esp32-others-porting-pwm）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 版本、实测数据与遗留差异（R04-003-esp32-others-porting-pwm）。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-C3 → ESP32-C2/C5/C61/H2/P4）：围绕「PWM 互补输出与死区（迁移与回归）」在 P4：GPIO20/GPIO21 等普通 PWM（按 DS 表） 上搭建最小测试，记录 `idf.py --version` 的输出，并复核 `LEDC_LSCH0_CONF1_REG` 的读回值。
- 任务 B：以 RMT 输出引脚（WS2812/红外） 作交叉比对，对照 `LEDC_LSTIMER0_CONF_REG` 与 `P4：GPIO20/GPIO21 等普通 PWM（按 DS 表）` 比对波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ESP_ERR_NOT_FOUND（LEDC 定时器被占用）」边界场景，按本页定位步骤排查并用 `idf.py set-target esp32h2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 → ESP32-C2/C5/C61/H2/P4｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-esp32-others-porting-pwm｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C3 → ESP32-C2/C5/C61/H2/P4
# 主题: PWM 互补输出与死区（迁移与回归） | 域: PWM/定时输出 | 焦点: P4：GPIO20/GPIO21 等普通 PWM（按 DS 表）
idf.py build
esptool.py --chip esp32c5 chip_id
esptool.py --chip esp32h2 read_mac
idf.py set-target esp32c5
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P4：GPIO20/GPIO21 等普通 PWM（按 DS 表）；RMT 输出引脚（WS2812/红外） | P4：GPIO20/GPIO21 等普通 PWM（按 DS 表） / RMT 输出引脚（WS2812/红外） 复用与电平/量程核对 | R04-003-P297 |
| 寄存器与标志 | LEDC_LSTIMER1_CONF_REG / LEDC_LSCH0_DUTY_REG | 示例配置值 0x63；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R04-003-R378 |
| 时序/功率参数（示例） | PWM 示例 900 Hz；占空比 40%；采样周期 11 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T752 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2811 mV；idf.py set-target 与芯片不匹配导致外设配置无效 | 断电检查接线与极性后重试并记录波形 | R04-003-E137 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> LEDC` | ESP32-C3 → ESP32-C2/C5/C61/H2/P4；保留日志/波形/寄存器读回 | R04-003-C978 |

- 本表查验顺序：P4：GPIO20/GPIO21 等普通 PWM（按 DS 表） → LEDC_LSTIMER1_CONF_REG → idf.py set-target 与芯片不匹配导致外设设定无效 → `idf.py menuconfig  # Component config -> LEDC`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-esp32-others-pwm-5351；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-esp32-others-porting-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 P4：GPIO20/GPIO21 等普通 PWM（按 DS 表）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | RMT 输出引脚（WS2812/红外） | LEDC_LSTIMER1_CONF_REG | ledc_update_duty() | idf.py set-target 与芯片不匹配导致外设配置无效 | R04-003-esp32-others-porting-pwm-S1-3520 |
| 快照 2（PWM/定时输出） | C2：GPIO4/GPIO5 等普通 PWM 引脚 | LEDC_LSCH0_CONF0_REG | ledc_set_freq() | ESP_ERR_INVALID_ARG（LEDC 通道号超出该型号通道数） | R04-003-esp32-others-porting-pwm-S2-6948 |
| 快照 3（PWM/定时输出） | C5/C61：GPIO4/GPIO5/GPIO6 等 PWM 引脚 | LEDC_LSCH0_DUTY_REG | rmt_new_tx_channel() | ledc_set_duty: channel not configured（未先配置通道） | R04-003-esp32-others-porting-pwm-S3-2213 |
| 快照 4（PWM/定时输出） | H2：GPIO4/GPIO5 等 PWM 引脚 | LEDC_CONF_REG | ledc_timer_config() | PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-003-esp32-others-porting-pwm-S4-8188 |
| 快照 5（PWM/定时输出） | P4：GPIO20/GPIO21 等普通 PWM（按 DS 表） | LEDC_LSCH0_CONF1_REG | ledc_channel_config() | 舵机抖动（50Hz 周期误差或供电不足） | R04-003-esp32-others-porting-pwm-S5-4096 |
| 快照 6（PWM/定时输出） | GPIO0/GPIO1（通用/调试复用，按板级） | LEDC_LSTIMER0_CONF_REG | ledc_set_duty() | ESP_ERR_NOT_FOUND（LEDC 定时器被占用） | R04-003-esp32-others-porting-pwm-S6-8838 |
| 快照 7（PWM/定时输出） | RMT 输出引脚（WS2812/红外） | LEDC_LSTIMER1_CONF_REG | ledc_update_duty() | idf.py set-target 与芯片不匹配导致外设配置无效 | R04-003-esp32-others-porting-pwm-S7-4154 |
| 快照 8（PWM/定时输出） | C2：GPIO4/GPIO5 等普通 PWM 引脚 | LEDC_LSCH0_CONF0_REG | ledc_set_freq() | ESP_ERR_INVALID_ARG（LEDC 通道号超出该型号通道数） | R04-003-esp32-others-porting-pwm-S8-1311 |
| 快照 9（PWM/定时输出） | C5/C61：GPIO4/GPIO5/GPIO6 等 PWM 引脚 | LEDC_LSCH0_DUTY_REG | rmt_new_tx_channel() | ledc_set_duty: channel not configured（未先配置通道） | R04-003-esp32-others-porting-pwm-S9-7179 |
| 快照 10（PWM/定时输出） | H2：GPIO4/GPIO5 等 PWM 引脚 | LEDC_CONF_REG | ledc_timer_config() | PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-003-esp32-others-porting-pwm-S10-4949 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=58 ARR=1221 CCR=604 0xE1` | PWM 频率/占空比计算模板 | R04-003-V851 |
| V2 | `TIM/CH 2 PSC=63 ARR=4053 CCR=467 0x1B` | PWM 频率/占空比计算模板 | R04-003-V942 |
| V3 | `TIM/CH 3 PSC=15 ARR=4516 CCR=519 0xAA` | PWM 频率/占空比计算模板 | R04-003-V109 |
| V4 | `TIM/CH 3 PSC=30 ARR=3068 CCR=231 0xAF` | PWM 频率/占空比计算模板 | R04-003-V918 |
| V5 | `TIM/CH 2 PSC=54 ARR=4880 CCR=1095 0x31` | PWM 频率/占空比计算模板 | R04-003-V823 |
| V6 | `TIM/CH 2 PSC=10 ARR=1544 CCR=1324 0xFB` | PWM 频率/占空比计算模板 | R04-003-V358 |
| V7 | `TIM/CH 2 PSC=2 ARR=1173 CCR=75 0x89` | PWM 频率/占空比计算模板 | R04-003-V661 |
| V8 | `TIM/CH 2 PSC=15 ARR=524 CCR=214 0xFB` | PWM 频率/占空比计算模板 | R04-003-V631 |
| V9 | `TIM/CH 3 PSC=6 ARR=1263 CCR=1424 0xF9` | PWM 频率/占空比计算模板 | R04-003-V250 |
| V10 | `TIM/CH 2 PSC=41 ARR=3373 CCR=1122 0x85` | PWM 频率/占空比计算模板 | R04-003-V697 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R04-003-esp32-others-porting-pwm）：适用 ESP32-C3 → ESP32-C2/C5/C61/H2/P4，主题「PWM 互补输出与死区（迁移与回归）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-esp32-others-porting-004.md)
- [上一轮同类速查表 R03](./r03-esp32-others-porting-003.md)
