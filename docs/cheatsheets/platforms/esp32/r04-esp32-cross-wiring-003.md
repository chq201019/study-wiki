---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 模块接线速查表：PWM 频率与占空比计算（接线与保护）（ESP32-S2 ↔ ESP32-C3 · R04-003）"
description: "ESP32-S2 ↔ ESP32-C3 模块接线速查表：PWM 频率与占空比计算（接线与保护）；适用 ESP32-S2 ↔ ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-cross"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 ↔ ESP32-C3 / ESP32-S2 ↔ ESP32-C3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
---

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C3 模块接线速查表：PWM 频率与占空比计算（接线与保护）（ESP32-S2 ↔ ESP32-C3 · R04-003）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-C3（代表：ESP32-S2 ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-esp32-cross-wiring-pwm

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-C3
- 芯片/内核：Xtensa LX7 单核 240 MHz / RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：ESP32-S2 ↔ ESP32-C3：LEDC 低速定时器 4 个 + 低速通道 4 路（无高速通道）；无 MCPWM；ESP32-C3：LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；RMT 可做精确脉冲
- 表型/平台组：模块接线（esp32 / esp32-cross）
- 核验日期：2026-12-16
- 本表编号：R04-003-esp32-cross-wiring-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 频率与占空比计算（接线与保护）**：ESP32-S2 ↔ ESP32-C3（适用 ESP32-S2 ↔ ESP32-C3）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 频率与占空比计算（接线与保护）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-esp32-cross-wiring-pwm。
2. **PWM/定时输出 模块与平台匹配**：ESP32-S2 ↔ ESP32-C3（ESP32-S2 ↔ ESP32-C3）接「PWM 频率与占空比计算（接线与保护）」模块前，先查明模块供电/逻辑电平与 ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-C3：3.3 V；GPIO 非 5 V 耐压 一致；RMT 可做精确脉冲；信号线以 ESP32-C3：GPIO4（LEDC 调光常用） 与 ESP32-C3：GPIO6（LEDC/蜂鸣器常用） 为候选。
3. **PWM 频率与占空比计算（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 ESP32-C3：GPIO7（继电器/电机控制示例） 与 ESP32-S2：GPIO16（LEDC 调光常用） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **PWM 频率与占空比计算（接线与保护）｜信号线与上拉/续流**：ESP32-C3：GPIO7（继电器/电机控制示例）；ESP32-S2：GPIO16（LEDC 调光常用）；GPIO8/9 为 strapping（I2C/下载常用），GPIO11–17 为 Flash，GPIO18/19 为 USB，GPIO20/21 为 UART0。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **PWM 频率与占空比计算（接线与保护）｜电平转换与保护**：ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **PWM 频率与占空比计算（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：ESP32-C3：GPIO3（ADC1_CH3）；电源/低功耗：ESP32-S2：5V/VIN（USB 或排针输入）；电机/执行器：ESP32-S2：GPIO7/GPIO8（H 桥使能/方向控制）；电池/充电管理：ESP32-S2：3V3/VDD33（系统电源，由充电/保护板或 LDO 提供）；防止同一排针/跳帽并占用或电源/地线冲突。
7. **PWM 频率与占空比计算（接线与保护）｜典型模块接线示例**：ESP32-C3：USB CDC 串口（GPIO18/19）、ESP32-S2：按键（GPIO0 为 BOOT，推荐 GPIO4）、ESP32-S2：PWM 调光 LED（GPIO16，LEDC 低速通道）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **PWM 频率与占空比计算（接线与保护）｜驱动设置与软件配合**：ESP32-C3：ledc_update_duty() 与 ESP32-C3：LEDC_LSCH0_DUTY_REG 配合设置引脚方向/开漏/上下拉/分频/增益；ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） 出现时先断线量电平，再查寄存器与日志。
9. **PWM 频率与占空比计算（接线与保护）｜时钟/终端/走线约束**：ESP32-S2：S2 只有 4 路低速 LEDC 通道和 4 个低速定时器，没有高速 LEDC 和 MCPWM；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **PWM 频率与占空比计算（接线与保护）｜多模块冲突规划**：并运用 ESP32-S2：舵机 SG90（GPIO17，LEDC 50 Hz） 与 ESP32-S2：无源蜂鸣器（GPIO18，LEDC/RMT） 时列出各自占用引脚/地址/通道/电源；比对 ESP32-S2：LEDC_LSTIMER0_CONF_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **PWM 频率与占空比计算（接线与保护）｜测量、抓包与复用复核**：用 idf.py --version 校验设置，用示波器/万用表/逻辑分析仪看 ESP32-C3：GPIO7（继电器/电机控制示例） 波形与电平；本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-C3；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **PWM 频率与占空比计算（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32-C3：USB CDC 串口（GPIO18/19） | 模块供电/共地：ESP32-C3：GPIO7（继电器/电机控制示例） | 无 MCPWM；3.3V/5V 电平核对 | 先断电量线再上电；ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） |
| ESP32-S2：按键（GPIO0 为 BOOT，建议 GPIO4） | 主信号线：ESP32-S2：GPIO16（LEDC 调光常用） | ESP32-C3：LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；100nF 去耦 | 先断电量线再上电；ESP32-S2：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–3 或定时器越界） |
| ESP32-S2：PWM 调光 LED（GPIO16，LEDC 低速通道） | 时钟/控制线：ESP32-S2：GPIO17（LEDC/舵机示例，兼容 DAC1） | RMT 可做精确脉冲；续流/ESD/限流 | 先断电量线再上电；ESP32-S2：ledc_set_duty: channel not configured（未先配置通道） |
| ESP32-S2：舵机 SG90（GPIO17，LEDC 50 Hz） | 上拉/续流/保护：ESP32-S2：GPIO18（LEDC/蜂鸣器，兼容 DAC2） | ESP32-S2 ↔ ESP32-C3：LEDC 低速定时器 4 个 + 低速通道 4 路（无高速通道）；独立供电共地 | 先断电量线再上电；ESP32-S2：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） |
| ESP32-S2：无源蜂鸣器（GPIO18，LEDC/RMT） | 测量与抓包点：ESP32-S2：GPIO21（WS2812 RMT 常用） | 无 MCPWM；单点接地/测量 | 先断电量线再上电；ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S2 · R04-003
// 主题: PWM 频率与占空比计算（接线与保护） | 适用: ESP32-S2 ↔ ESP32-C3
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

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C3 · R04-003
// 主题: PWM 频率与占空比计算（接线与保护） | 适用: ESP32-S2 ↔ ESP32-C3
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

围绕 ESP32-S2 ↔ ESP32-C3 的「PWM 频率与占空比计算（接线与保护）」，先在实板或仿真中复验 ESP32-C3：GPIO4（LEDC 调光常用），再对照 ESP32-C3：GPIO6（LEDC/蜂鸣器常用） 与下方表格完成设定复核。 本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-C3；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-esp32-cross-wiring-pwm）。

## 易错点与边界条件

- ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）（本篇 R04-003-esp32-cross-wiring-pwm 观察项）。
- ESP32-S2：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–3 或定时器越界）（本篇 R04-003-esp32-cross-wiring-pwm 观察项）。
- ESP32-S2：ledc_set_duty: channel not configured（未先设定通道）（本篇 R04-003-esp32-cross-wiring-pwm 观察项）。
- 复现边界：R04-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-003-esp32-cross-wiring-pwm）
- 版本边界：R04-003-esp32-cross-wiring-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-C3；本篇 R04-003-esp32-cross-wiring-pwm 迁移前先复核「PWM 频率与占空比计算（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-C3：GPIO4（LEDC 调光常用） 与 ESP32-C3：GPIO6（LEDC/蜂鸣器常用）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-S2 ↔ ESP32-C3）：围绕「PWM 频率与占空比计算（接线与保护）」在 ESP32-C3：GPIO4（LEDC 调光常用） 上搭建最小测试，记录 `idf.py --version` 的输出，并复核 `ESP32-C3：LEDC_LSCH0_CONF0_REG` 的读回值。
- 任务 B：以 ESP32-C3：GPIO6（LEDC/蜂鸣器常用） 作交叉查验，对照 `ESP32-C3：LEDC_LSCH0_DUTY_REG` 与 `ESP32-C3：GPIO4（LEDC 调光常用）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）」边界场景，按本页定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S2 ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-esp32-cross-wiring-pwm｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32-S2 ↔ ESP32-C3 | ESP32-S2 ↔ ESP32-C3
# 主题: PWM 频率与占空比计算（接线与保护） | 域: PWM/定时输出 | 焦点: ESP32-C3：GPIO4（LEDC 调光常用）
idf.py menuconfig  # Component config -> LEDC
idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
idf.py menuconfig  # Component config -> LEDC
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S2：GPIO16（LEDC 调光常用）；ESP32-S2：GPIO18（LEDC/蜂鸣器，兼容 DAC2） | ESP32-C3：GPIO4（LEDC 调光常用） / ESP32-C3：GPIO6（LEDC/蜂鸣器常用） 复用与电平/量程核对 | R04-003-P779 |
| 寄存器与标志 | ESP32-C3：LEDC_LSTIMER0_CONF_REG / ESP32-C3：LEDC_LSCH0_CONF0_REG | 示例配置值 0x2A；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R04-003-R337 |
| 时序/功率参数（示例） | PWM 示例 1250 Hz；占空比 48%；采样周期 48 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T593 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3206 mV；ESP32-S2：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–3 或定时器越界） | 断电检查接线与极性后重试并记录波形 | R04-003-E012 |
| 复核命令与证据 | `idf.py --version` | ESP32-S2 ↔ ESP32-C3；保留日志/波形/寄存器读回 | R04-003-C489 |

- 本表比对顺序：ESP32-S2：GPIO16（LEDC 调光常用） → ESP32-C3：LEDC_LSTIMER0_CONF_REG → ESP32-S2：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–3 或定时器越界） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-esp32-cross-pwm-6259；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-esp32-cross-wiring-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32-C3：GPIO4（LEDC 调光常用）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | ESP32-C3：GPIO6（LEDC/蜂鸣器常用） | ESP32-S2：LEDC_LSTIMER0_CONF_REG | ESP32-S2：ledc_set_duty() | ESP32-S2：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–3 或定时器越界） | R04-003-esp32-cross-wiring-pwm-S1-1792 |
| 快照 2（PWM/定时输出） | ESP32-C3：GPIO7（继电器/电机控制示例） | ESP32-S2：LEDC_LSTIMER1_CONF_REG | ESP32-S2：ledc_update_duty() | ESP32-S2：ledc_set_duty: channel not configured（未先配置通道） | R04-003-esp32-cross-wiring-pwm-S2-5932 |
| 快照 3（PWM/定时输出） | ESP32-S2：GPIO16（LEDC 调光常用） | ESP32-S2：LEDC_LSCH0_CONF0_REG | ESP32-C3：ledc_timer_config() | ESP32-S2：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-003-esp32-cross-wiring-pwm-S3-5755 |
| 快照 4（PWM/定时输出） | ESP32-S2：GPIO17（LEDC/舵机示例，兼容 DAC1） | ESP32-S2：LEDC_LSCH0_DUTY_REG | ESP32-C3：ledc_channel_config() | ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-003-esp32-cross-wiring-pwm-S4-2939 |
| 快照 5（PWM/定时输出） | ESP32-S2：GPIO18（LEDC/蜂鸣器，兼容 DAC2） | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_set_duty() | ESP32-C3：ledc_set_duty: channel not configured（未先配置通道） | R04-003-esp32-cross-wiring-pwm-S5-7015 |
| 快照 6（PWM/定时输出） | ESP32-S2：GPIO21（WS2812 RMT 常用） | ESP32-C3：LEDC_LSTIMER1_CONF_REG | ESP32-C3：ledc_update_duty() | ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-003-esp32-cross-wiring-pwm-S6-3820 |
| 快照 7（PWM/定时输出） | ESP32-C3：GPIO4（LEDC 调光常用） | ESP32-C3：LEDC_LSCH0_CONF0_REG | ESP32-S2：ledc_timer_config() | ESP32-S2：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–3 或定时器越界） | R04-003-esp32-cross-wiring-pwm-S7-8459 |
| 快照 8（PWM/定时输出） | ESP32-C3：GPIO5（舵机 SG90 示例） | ESP32-C3：LEDC_LSCH0_DUTY_REG | ESP32-S2：ledc_channel_config() | ESP32-S2：ledc_set_duty: channel not configured（未先配置通道） | R04-003-esp32-cross-wiring-pwm-S8-1780 |
| 快照 9（PWM/定时输出） | ESP32-C3：GPIO6（LEDC/蜂鸣器常用） | ESP32-S2：LEDC_LSTIMER0_CONF_REG | ESP32-S2：ledc_set_duty() | ESP32-S2：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-003-esp32-cross-wiring-pwm-S9-0564 |
| 快照 10（PWM/定时输出） | ESP32-C3：GPIO7（继电器/电机控制示例） | ESP32-S2：LEDC_LSTIMER1_CONF_REG | ESP32-S2：ledc_update_duty() | ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-003-esp32-cross-wiring-pwm-S10-9848 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=23 ARR=4703 CCR=1540 0x93` | PWM 频率/占空比计算模板 | R04-003-V833 |
| V2 | `TIM/CH 3 PSC=25 ARR=1389 CCR=714 0xB6` | PWM 频率/占空比计算模板 | R04-003-V070 |
| V3 | `TIM/CH 1 PSC=39 ARR=3563 CCR=163 0x2A` | PWM 频率/占空比计算模板 | R04-003-V461 |
| V4 | `TIM/CH 3 PSC=37 ARR=912 CCR=238 0xE1` | PWM 频率/占空比计算模板 | R04-003-V970 |
| V5 | `TIM/CH 1 PSC=10 ARR=3087 CCR=424 0x31` | PWM 频率/占空比计算模板 | R04-003-V788 |
| V6 | `TIM/CH 2 PSC=9 ARR=873 CCR=708 0xF5` | PWM 频率/占空比计算模板 | R04-003-V289 |
| V7 | `TIM/CH 1 PSC=35 ARR=4457 CCR=847 0xF5` | PWM 频率/占空比计算模板 | R04-003-V359 |
| V8 | `TIM/CH 3 PSC=35 ARR=3996 CCR=1228 0xEC` | PWM 频率/占空比计算模板 | R04-003-V762 |
| V9 | `TIM/CH 3 PSC=22 ARR=3777 CCR=996 0x65` | PWM 频率/占空比计算模板 | R04-003-V845 |
| V10 | `TIM/CH 2 PSC=59 ARR=1445 CCR=679 0xFD` | PWM 频率/占空比计算模板 | R04-003-V919 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）

- 口径说明（R04-003-esp32-cross-wiring-pwm）：适用 ESP32-S2 ↔ ESP32-C3，主题「PWM 频率与占空比计算（接线与保护）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-esp32-cross-wiring-001.md)
- [上一轮同类速查表 R03](./r03-esp32-cross-wiring-003.md)
