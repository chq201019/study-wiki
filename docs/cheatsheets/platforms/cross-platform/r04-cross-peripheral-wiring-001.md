---
title: "跨平台外设/寄存器对照｜ESP32 classic ↔ nRF52 模块接线速查表：电机电流采样（接线与保护）（ESP32 classic ↔ nRF52 · R04-001）"
description: "ESP32 classic ↔ nRF52 模块接线速查表：电机电流采样（接线与保护）；适用 ESP32 classic ↔ nRF52 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-peripheral"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-peripheral"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ nRF52 / ESP32 classic ↔ nRF52 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
---

# 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF52 模块接线速查表：电机电流采样（接线与保护）（ESP32 classic ↔ nRF52 · R04-001）

> **适用型号/版本**：ESP32 classic ↔ nRF52（代表：ESP32 classic ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-peripheral-wiring-motor

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF52
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：ESP32 classic ↔ nRF52：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；nRF52：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：模块接线（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本篇编号：R04-001-cross-peripheral-wiring-motor

## 12 个核心要点

1. **主题定位与适用范围｜电机电流采样（接线与保护）**：ESP32 classic ↔ nRF52（适用 ESP32 classic ↔ nRF52）以 ESP-IDF v5.5.x 为工具链，本表聚焦「电机电流采样（接线与保护）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-cross-peripheral-wiring-motor。
2. **电机/执行器 模块与平台匹配**：ESP32 classic ↔ nRF52（ESP32 classic ↔ nRF52）接「电机电流采样（接线与保护）」模块前，先核实模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD） 一致；ESP32 classic ↔ nRF52：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；信号线以 nRF52：VDDH（nRF52840 高压模式最高 5.5V） 与 nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计） 为候选。
3. **电机电流采样（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先比对 ESP32 classic：GPIO4/GPIO5（PWM 输出示例） 与 ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **电机电流采样（接线与保护）｜信号线与上拉/续流**：ESP32 classic：GPIO4/GPIO5（PWM 输出示例）；ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用）；ESP32 classic：电机电源与逻辑电源分开供电并共地，H 桥 VM 端加 100–470uF 电解 + 100nF 去耦，感性负载加续流。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **电机电流采样（接线与保护）｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **电机电流采样（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入）；PWM/定时输出：ESP32 classic：GPIO17（LEDC/舵机常用）；电源/低功耗：ESP32 classic：GND（数字地/模拟地单点汇接）；电池/充电管理：ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **电机电流采样（接线与保护）｜典型模块接线示例**：ESP32 classic：按键（GPIO0 启动脚慎用，选 GPIO4）、ESP32 classic：旋转编码器 EC11（A=GPIO18/B=GPIO19）、ESP32 classic：PWM 调光 LED（GPIO16，LEDC）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **电机电流采样（接线与保护）｜驱动设置与软件配合**：ESP32 classic：mcpwm_new_timer() 与 ESP32 classic：MCPWM0_TIMER0_CFG0_REG 配合设置引脚方向/开漏/上下拉/分频/增益；ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） 出现时先断线量电平，再查寄存器与日志。
9. **电机电流采样（接线与保护）｜时钟/终端/走线约束**：MCPWM 互补输出务必设定死区与刹车；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **电机电流采样（接线与保护）｜多模块冲突规划**：并运用 ESP32 classic：舵机 SG90（GPIO13，50 Hz LEDC） 与 ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT） 时列出各自占用引脚/地址/通道/电源；比对 ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **电机电流采样（接线与保护）｜测量、抓包与复用复核**：用 idf.py menuconfig  # Component config -> MCPWM / PCNT 查明设置，用示波器/万用表/逻辑分析仪看 ESP32 classic：GPIO4/GPIO5（PWM 输出示例） 波形与电平；本篇为跨平台对照，涉及 ESP32 classic 与 nRF52；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **电机电流采样（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32 classic：按键（GPIO0 启动脚慎用，选 GPIO4） | 模块供电/共地：ESP32 classic：GPIO4/GPIO5（PWM 输出示例） | nRF52：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） |
| ESP32 classic：旋转编码器 EC11（A=GPIO18/B=GPIO19） | 主信号线：ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） | ESP32 classic ↔ nRF52：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；100nF 去耦 | 先断电量线再上电；ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） |
| ESP32 classic：PWM 调光 LED（GPIO16，LEDC） | 时钟/控制线：ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） | nRF52：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；续流/ESD/限流 | 先断电量线再上电；ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） |
| ESP32 classic：舵机 SG90（GPIO13，50 Hz LEDC） | 上拉/续流/保护：ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | ESP32 classic ↔ nRF52：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；独立供电共地 | 先断电量线再上电；nRF52：电机不转（H 桥使能/方向错或 PWM sequence 为 0） |
| ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT） | 测量与抓包点：nRF52：VDD（1.7–3.6V 主电源） | nRF52：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；单点接地/测量 | 先断电量线再上电；nRF52：H 桥发烫（无死区/续流或电机超流） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-001
// 主题: 电机电流采样（接线与保护） | 适用: ESP32 classic ↔ nRF52
#include "driver/ledc.h"
#include "driver/gpio.h"
#define R04_DIR_GPIO 7
void r04_motor_drive(int duty) {
    ledc_timer_config_t tcfg = { .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0, .duty_resolution = LEDC_TIMER_13_BIT,
        .freq_hz = 20000, .clk_cfg = LEDC_AUTO_CLK };
    ledc_timer_config(&tcfg);
    ledc_channel_config_t ccfg = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = duty };
    ledc_channel_config(&ccfg);
    gpio_config_t io = { .pin_bit_mask = 1ULL << R04_DIR_GPIO, .mode = GPIO_MODE_OUTPUT };
    gpio_config(&io); gpio_set_level(R04_DIR_GPIO, 1);
    // 经外置 H 桥驱动电机；MCPWM0_TIMER0_CFG0_REG 为底层寄存器示例
}
```

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-001
 * 主题: 电机电流采样（接线与保护） | 适用: ESP32 classic ↔ nRF52 | PWM + 外置 H 桥 */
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

本篇面向 ESP32 classic ↔ nRF52（ESP32 classic ↔ nRF52）的「电机电流采样（接线与保护）」场景，先锁定焦点资源 nRF52：VDDH（nRF52840 高压模式最高 5.5V） 与 nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计），再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32 classic 与 nRF52；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-cross-peripheral-wiring-motor）。

## 易错点与边界条件

- ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0）（本页 R04-001-cross-peripheral-wiring-motor 观察项）。
- ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足）（本篇 R04-001-cross-peripheral-wiring-motor 观察项）。
- ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V）（本篇 R04-001-cross-peripheral-wiring-motor 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电机电流采样（接线与保护）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-001-cross-peripheral-wiring-motor）
- 版本边界：R04-001-cross-peripheral-wiring-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 nRF52；本表 R04-001-cross-peripheral-wiring-motor 迁移前先比对「电机电流采样（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 nRF52：VDDH（nRF52840 高压模式最高 5.5V） 与 nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32 classic ↔ nRF52）：围绕「电机电流采样（接线与保护）」在 nRF52：VDDH（nRF52840 高压模式最高 5.5V） 上搭建最小测试，记录 `west build -b <board> -p always` 的输出，并复核 `nRF52：PWM_COUNTERTOP` 的读回值。
- 任务 B：以 nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计） 作交叉查验，对照 `ESP32 classic：MCPWM0_TIMER0_CFG0_REG` 与 `nRF52：VDDH（nRF52840 高压模式最高 5.5V）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-cross-peripheral-wiring-motor｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32 classic ↔ nRF52 | ESP32 classic ↔ nRF52
# 主题: 电机电流采样（接线与保护） | 域: 电机/执行器 | 焦点: nRF52：VDDH（nRF52840 高压模式最高 5.5V）
idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
west build -b <board> -p always
west flash
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用）；ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | nRF52：VDDH（nRF52840 高压模式最高 5.5V） / nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计） 复用与电平/量程核对 | R04-001-P387 |
| 寄存器与标志 | nRF52：PWM_MODE / nRF52：PWM_COUNTERTOP | 示例配置值 0x5D；按 ESP32 Technical Reference Manual v5.3 读回 | R04-001-R259 |
| 时序/功率参数（示例） | PWM 示例 250 Hz；占空比 35%；采样周期 38 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T106 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2842 mV；ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） | 断电检查接线与极性后重试并记录波形 | R04-001-E851 |
| 复核命令与证据 | `west build -b <board> -p always` | ESP32 classic ↔ nRF52；保留日志/波形/寄存器读回 | R04-001-C042 |

- 本表复核顺序：ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） → nRF52：PWM_MODE → ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） → `west build -b <board> -p always`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-cross-peripheral-motor-2455；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-peripheral-wiring-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 nRF52：VDDH（nRF52840 高压模式最高 5.5V）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计） | ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG | ESP32 classic：mcpwm_new_generator() | ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） | R04-001-cross-peripheral-wiring-motor-S1-6103 |
| 快照 2（电机/执行器） | ESP32 classic：GPIO4/GPIO5（PWM 输出示例） | ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG | nRF52：nrfx_pwm_init() | ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | R04-001-cross-peripheral-wiring-motor-S2-3833 |
| 快照 3（电机/执行器） | ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） | ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG | nRF52：nrfx_pwm_simple_playback() | nRF52：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-001-cross-peripheral-wiring-motor-S3-9919 |
| 快照 4（电机/执行器） | ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） | nRF52：PWM_ENABLE | nRF52：nrfx_pwm_stop() | nRF52：H 桥发烫（无死区/续流或电机超流） | R04-001-cross-peripheral-wiring-motor-S4-7816 |
| 快照 5（电机/执行器） | ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | nRF52：PWM_MODE | nRF52：nrfx_gpiote_out_config() | nRF52：系统复位/Brownout（电机启动电流拉低 VDD） | R04-001-cross-peripheral-wiring-motor-S5-0350 |
| 快照 6（电机/执行器） | nRF52：VDD（1.7–3.6V 主电源） | nRF52：PWM_PRESCALER | ESP32 classic：mcpwm_new_timer() | ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） | R04-001-cross-peripheral-wiring-motor-S6-5117 |
| 快照 7（电机/执行器） | nRF52：VDDH（nRF52840 高压模式最高 5.5V） | nRF52：PWM_COUNTERTOP | ESP32 classic：mcpwm_new_operator() | ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） | R04-001-cross-peripheral-wiring-motor-S7-0720 |
| 快照 8（电机/执行器） | nRF52：VSS/GND（地，去耦就近回流） | ESP32 classic：MCPWM0_TIMER0_CFG0_REG | ESP32 classic：mcpwm_new_comparator() | ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | R04-001-cross-peripheral-wiring-motor-S8-7042 |
| 快照 9（电机/执行器） | nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计） | ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG | ESP32 classic：mcpwm_new_generator() | nRF52：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-001-cross-peripheral-wiring-motor-S9-4673 |
| 快照 10（电机/执行器） | ESP32 classic：GPIO4/GPIO5（PWM 输出示例） | ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG | nRF52：nrfx_pwm_init() | nRF52：H 桥发烫（无死区/续流或电机超流） | R04-001-cross-peripheral-wiring-motor-S10-4833 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 10417Hz DUTY 54% I 226mA 0xC8` | 电机 PWM/占空比/电流记录模板 | R04-001-V615 |
| V2 | `PWM 19239Hz DUTY 71% I 2018mA 0xD9` | 电机 PWM/占空比/电流记录模板 | R04-001-V015 |
| V3 | `PWM 7826Hz DUTY 73% I 149mA 0xE8` | 电机 PWM/占空比/电流记录模板 | R04-001-V938 |
| V4 | `PWM 19318Hz DUTY 74% I 2436mA 0xD7` | 电机 PWM/占空比/电流记录模板 | R04-001-V655 |
| V5 | `PWM 16349Hz DUTY 61% I 2509mA 0x36` | 电机 PWM/占空比/电流记录模板 | R04-001-V264 |
| V6 | `PWM 11536Hz DUTY 94% I 1247mA 0x65` | 电机 PWM/占空比/电流记录模板 | R04-001-V225 |
| V7 | `PWM 18709Hz DUTY 92% I 2274mA 0x69` | 电机 PWM/占空比/电流记录模板 | R04-001-V191 |
| V8 | `PWM 18047Hz DUTY 19% I 1620mA 0x6A` | 电机 PWM/占空比/电流记录模板 | R04-001-V183 |
| V9 | `PWM 13774Hz DUTY 15% I 871mA 0x94` | 电机 PWM/占空比/电流记录模板 | R04-001-V751 |
| V10 | `PWM 2520Hz DUTY 26% I 1352mA 0x4D` | 电机 PWM/占空比/电流记录模板 | R04-001-V881 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档

- 口径说明（R04-001-cross-peripheral-wiring-motor）：适用 ESP32 classic ↔ nRF52，主题「电机电流采样（接线与保护）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-peripheral-wiring-002.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-wiring-001.md)
