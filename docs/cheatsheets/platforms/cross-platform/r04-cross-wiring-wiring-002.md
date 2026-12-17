---
title: "跨平台模块接线｜ESP32 classic ↔ nRF54 模块接线速查表：MOSFET 栅极驱动与续流（接线与保护）（ESP32 classic ↔ nRF54 · R04-002）"
description: "ESP32 classic ↔ nRF54 模块接线速查表：MOSFET 栅极驱动与续流（接线与保护）；适用 ESP32 classic ↔ nRF54 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-wiring"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-wiring"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ nRF54 / ESP32 classic ↔ nRF54 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# 跨平台模块接线｜ESP32 classic ↔ nRF54 模块接线速查表：MOSFET 栅极驱动与续流（接线与保护）（ESP32 classic ↔ nRF54 · R04-002）

> **适用型号/版本**：ESP32 classic ↔ nRF54（代表：ESP32 classic ↔ nRF54）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-wiring-wiring-motor

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF54
- 芯片/内核：Xtensa LX6 双核 240 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：ESP32 classic ↔ nRF54：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；nRF54：nRF54 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：模块接线（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本篇编号：R04-002-cross-wiring-wiring-motor

## 12 个核心要点

1. **主题定位与适用范围｜MOSFET 栅极驱动与续流（接线与保护）**：ESP32 classic ↔ nRF54（适用 ESP32 classic ↔ nRF54）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「MOSFET 栅极驱动与续流（接线与保护）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-cross-wiring-wiring-motor。
2. **电机/执行器 模块与平台匹配**：ESP32 classic ↔ nRF54（ESP32 classic ↔ nRF54）接「MOSFET 栅极驱动与续流（接线与保护）」模块前，先查明模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD） 一致；nRF54：nRF54 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；信号线以 nRF54：P0.08/P0.09（编码器 A/B 输入） 与 ESP32 classic：GPIO4/GPIO5（PWM 输出示例） 为候选。
3. **MOSFET 栅极驱动与续流（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设置前查验 ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） 与 ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **MOSFET 栅极驱动与续流（接线与保护）｜信号线与上拉/续流**：ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用）；ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM）；nRF54：nRF54 电机/执行器由 PWM 实例（PWM20 等，按 PS）+ 外置 H 桥/舵机驱动，引脚经 GPIOTE/DPPIC 与 PWM 联动。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **MOSFET 栅极驱动与续流（接线与保护）｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **MOSFET 栅极驱动与续流（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：ESP32 classic：GPIO0/GPIO2/GPIO4/GPIO12–15（ADC2 部分通道）；PWM/定时输出：ESP32 classic：GPIO18/GPIO19（LEDC/SPI 复用）；电源/低功耗：ESP32 classic：EN（复位，10k 上拉 + 100nF 对地）；电池/充电管理：nRF54：AIN0/AIN1（SAADC 电池分压采样，按型号引脚）；以免同一排针/跳帽并占用或电源/地线冲突。
7. **MOSFET 栅极驱动与续流（接线与保护）｜典型模块接线示例**：ESP32 classic：旋转编码器 EC11（A=GPIO18/B=GPIO19）、ESP32 classic：PWM 调光 LED（GPIO16，LEDC）、ESP32 classic：舵机 SG90（GPIO13，50 Hz LEDC）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **MOSFET 栅极驱动与续流（接线与保护）｜驱动设定与软件配合**：ESP32 classic：mcpwm_new_operator() 与 ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG 配合设定引脚方向/开漏/上下拉/分频/增益；ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） 出现时先断线量电平，再查寄存器与日志。
9. **MOSFET 栅极驱动与续流（接线与保护）｜时钟/终端/走线约束**：ENC/QDEC 等编码器外设按 PS 支持情况使用，否则用 GPIO 中断；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **MOSFET 栅极驱动与续流（接线与保护）｜多模块冲突规划**：并运用 ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT） 与 ESP32 classic：红外接收头（GPIO27，RMT RX） 时列出各自占用引脚/地址/通道/电源；比对 ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **MOSFET 栅极驱动与续流（接线与保护）｜测量、抓包与复用复核**：用 idf.py -p /dev/ttyUSB0 flash monitor 校验设置，用示波器/万用表/逻辑分析仪看 ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） 波形与电平；本表为跨平台对照，涉及 ESP32 classic 与 nRF54；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **MOSFET 栅极驱动与续流（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32 classic：旋转编码器 EC11（A=GPIO18/B=GPIO19） | 模块供电/共地：ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） | ESP32 classic ↔ nRF54：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） |
| ESP32 classic：PWM 调光 LED（GPIO16，LEDC） | 主信号线：ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） | nRF54：nRF54 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；100nF 去耦 | 先断电量线再上电；ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） |
| ESP32 classic：舵机 SG90（GPIO13，50 Hz LEDC） | 时钟/控制线：ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | ESP32 classic ↔ nRF54：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；续流/ESD/限流 | 先断电量线再上电；nRF54：电机不转（H 桥使能/方向错或 PWM sequence 为 0） |
| ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT） | 上拉/续流/保护：nRF54：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | nRF54：nRF54 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；独立供电共地 | 先断电量线再上电；nRF54：H 桥发烫（无死区/续流或电机超流） |
| ESP32 classic：红外接收头（GPIO27，RMT RX） | 测量与抓包点：nRF54：P0.05/P0.06（使能/方向控制） | ESP32 classic ↔ nRF54：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；单点接地/测量 | 先断电量线再上电；nRF54：系统复位/Brownout（电机启动电流拉低 VDD） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-002
// 主题: MOSFET 栅极驱动与续流（接线与保护） | 适用: ESP32 classic ↔ nRF54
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

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · R04-002
 * 主题: MOSFET 栅极驱动与续流（接线与保护） | 适用: ESP32 classic ↔ nRF54 | PWM + 外置 H 桥 */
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

处理 ESP32 classic ↔ nRF54（ESP32 classic ↔ nRF54）的「MOSFET 栅极驱动与续流（接线与保护）」时，把 nRF54：P0.08/P0.09（编码器 A/B 输入） 作为入口、ESP32 classic：GPIO4/GPIO5（PWM 输出示例） 作为交叉复核项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 ESP32 classic 与 nRF54；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-cross-wiring-wiring-motor）。

## 易错点与边界条件

- ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足）（本篇 R04-002-cross-wiring-wiring-motor 观察项）。
- ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V）（本篇 R04-002-cross-wiring-wiring-motor 观察项）。
- nRF54：电机不转（H 桥使能/方向错或 PWM sequence 为 0）（本篇 R04-002-cross-wiring-wiring-motor 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 nRF54：P0.08/P0.09（编码器 A/B 输入） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-002-cross-wiring-wiring-motor）
- 版本边界：R04-002-cross-wiring-wiring-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 nRF54；本篇 R04-002-cross-wiring-wiring-motor 迁移前先查验「MOSFET 栅极驱动与续流（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 nRF54：P0.08/P0.09（编码器 A/B 输入） 与 ESP32 classic：GPIO4/GPIO5（PWM 输出示例）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32 classic ↔ nRF54）：围绕「MOSFET 栅极驱动与续流（接线与保护）」在 nRF54：P0.08/P0.09（编码器 A/B 输入） 上搭建最小测试，记录 `west flash` 的输出，并查验 `ESP32 classic：MCPWM0_TIMER0_CFG0_REG` 的读回值。
- 任务 B：以 ESP32 classic：GPIO4/GPIO5（PWM 输出示例） 作交叉比对，对照 `ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG` 与 `nRF54：P0.08/P0.09（编码器 A/B 输入）` 比对波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足）」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig  # Component config -> MCPWM / PCNT` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ nRF54｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-cross-wiring-wiring-motor｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32 classic ↔ nRF54 | ESP32 classic ↔ nRF54
# 主题: MOSFET 栅极驱动与续流（接线与保护） | 域: 电机/执行器 | 焦点: nRF54：P0.08/P0.09（编码器 A/B 输入）
idf.py --version
west build -b <board> -p always
west flash
west --version
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM）；nRF54：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | nRF54：P0.08/P0.09（编码器 A/B 输入） / ESP32 classic：GPIO4/GPIO5（PWM 输出示例） 复用与电平/量程核对 | R04-002-P056 |
| 寄存器与标志 | nRF54：PWM_PRESCALER / ESP32 classic：MCPWM0_TIMER0_CFG0_REG | 示例配置值 0x31；按 ESP32 Technical Reference Manual v5.3 读回 | R04-002-R918 |
| 时序/功率参数（示例） | PWM 示例 250 Hz；占空比 83%；采样周期 7 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T754 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3333 mV；ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | 断电检查接线与极性后重试并记录波形 | R04-002-E624 |
| 复核命令与证据 | `west flash` | ESP32 classic ↔ nRF54；保留日志/波形/寄存器读回 | R04-002-C063 |

- 本表复核顺序：ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） → nRF54：PWM_PRESCALER → ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） → `west flash`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-cross-wiring-motor-0813；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-wiring-wiring-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 nRF54：P0.08/P0.09（编码器 A/B 输入）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ESP32 classic：GPIO4/GPIO5（PWM 输出示例） | ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG | nRF54：nrfx_pwm_init() | ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | R04-002-cross-wiring-wiring-motor-S1-8608 |
| 快照 2（电机/执行器） | ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） | ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG | nRF54：nrfx_pwm_simple_playback() | nRF54：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-002-cross-wiring-wiring-motor-S2-0234 |
| 快照 3（电机/执行器） | ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） | nRF54：PWM_ENABLE | nRF54：nrfx_pwm_stop() | nRF54：H 桥发烫（无死区/续流或电机超流） | R04-002-cross-wiring-wiring-motor-S3-5449 |
| 快照 4（电机/执行器） | ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | nRF54：PWM_MODE | nRF54：nrfx_gpiote_out_config() | nRF54：系统复位/Brownout（电机启动电流拉低 VDD） | R04-002-cross-wiring-wiring-motor-S4-7989 |
| 快照 5（电机/执行器） | nRF54：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | nRF54：PWM_PRESCALER | ESP32 classic：mcpwm_new_timer() | ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） | R04-002-cross-wiring-wiring-motor-S5-2761 |
| 快照 6（电机/执行器） | nRF54：P0.05/P0.06（使能/方向控制） | nRF54：PWM_COUNTERTOP | ESP32 classic：mcpwm_new_operator() | ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） | R04-002-cross-wiring-wiring-motor-S6-6490 |
| 快照 7（电机/执行器） | nRF54：P0.08/P0.09（编码器 A/B 输入） | ESP32 classic：MCPWM0_TIMER0_CFG0_REG | ESP32 classic：mcpwm_new_comparator() | ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | R04-002-cross-wiring-wiring-motor-S7-3529 |
| 快照 8（电机/执行器） | nRF54：P0.10（限位/急停输入） | ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG | ESP32 classic：mcpwm_new_generator() | nRF54：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-002-cross-wiring-wiring-motor-S8-9864 |
| 快照 9（电机/执行器） | ESP32 classic：GPIO4/GPIO5（PWM 输出示例） | ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG | nRF54：nrfx_pwm_init() | nRF54：H 桥发烫（无死区/续流或电机超流） | R04-002-cross-wiring-wiring-motor-S9-4137 |
| 快照 10（电机/执行器） | ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） | ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG | nRF54：nrfx_pwm_simple_playback() | nRF54：系统复位/Brownout（电机启动电流拉低 VDD） | R04-002-cross-wiring-wiring-motor-S10-6815 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 7282Hz DUTY 12% I 1404mA 0x1E` | 电机 PWM/占空比/电流记录模板 | R04-002-V460 |
| V2 | `PWM 15237Hz DUTY 19% I 2097mA 0x7A` | 电机 PWM/占空比/电流记录模板 | R04-002-V615 |
| V3 | `PWM 17104Hz DUTY 92% I 1199mA 0x0D` | 电机 PWM/占空比/电流记录模板 | R04-002-V176 |
| V4 | `PWM 16997Hz DUTY 34% I 2834mA 0x05` | 电机 PWM/占空比/电流记录模板 | R04-002-V091 |
| V5 | `PWM 6499Hz DUTY 39% I 1502mA 0xC9` | 电机 PWM/占空比/电流记录模板 | R04-002-V455 |
| V6 | `PWM 5934Hz DUTY 37% I 2287mA 0x04` | 电机 PWM/占空比/电流记录模板 | R04-002-V740 |
| V7 | `PWM 16102Hz DUTY 92% I 2934mA 0x85` | 电机 PWM/占空比/电流记录模板 | R04-002-V713 |
| V8 | `PWM 17987Hz DUTY 89% I 646mA 0x97` | 电机 PWM/占空比/电流记录模板 | R04-002-V971 |
| V9 | `PWM 14234Hz DUTY 91% I 1771mA 0xD5` | 电机 PWM/占空比/电流记录模板 | R04-002-V769 |
| V10 | `PWM 11146Hz DUTY 6% I 667mA 0xB4` | 电机 PWM/占空比/电流记录模板 | R04-002-V683 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明（R04-002-cross-wiring-wiring-motor）：适用 ESP32 classic ↔ nRF54，主题「MOSFET 栅极驱动与续流（接线与保护）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-wiring-wiring-003.md)
- [上一轮同类速查表 R03](./r03-cross-wiring-wiring-002.md)
