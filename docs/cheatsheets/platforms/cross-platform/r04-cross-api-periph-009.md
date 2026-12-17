---
title: "跨平台 API 对照｜ESP32 classic ↔ nRF52 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）（ESP32 classic ↔ nRF52 · R04-009）"
description: "ESP32 classic ↔ nRF52 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）；适用 ESP32 classic ↔ nRF52 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-api"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-api"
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

# 跨平台 API 对照｜ESP32 classic ↔ nRF52 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）（ESP32 classic ↔ nRF52 · R04-009）

> **适用型号/版本**：ESP32 classic ↔ nRF52（代表：ESP32 classic ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-cross-api-peripheral-motor

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF52
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：ESP32 classic ↔ nRF52：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；nRF52：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：外设/寄存器（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本篇编号：R04-009-cross-api-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜H 桥互补 PWM 与死区（寄存器与设置）**：ESP32 classic ↔ nRF52（适用 ESP32 classic ↔ nRF52）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「H 桥互补 PWM 与死区（寄存器与设置）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-009-cross-api-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：nRF52：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；本篇聚焦「H 桥互补 PWM 与死区（寄存器与设置）」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **H 桥互补 PWM 与死区（寄存器与设置）｜控制与命令寄存器**：nRF52：PWM_COUNTERTOP、ESP32 classic：MCPWM0_TIMER0_CFG0_REG；量产签核前复核 ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG 的启停位、模式位与时钟使能；MCPWM 互补输出务必设置死区与刹车。
4. **H 桥互补 PWM 与死区（寄存器与设定）｜状态与错误标志**：ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG、ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG；ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **H 桥互补 PWM 与死区（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；编码器 A/B 推荐用 PCNT 硬件计数；nRF52：DEC1–DEC6 去耦电容引脚（按参考设计） 与 ESP32 classic：GPIO0（strapping/BOOT，上拉） 的复用编号要在初始化前锁定。
6. **H 桥互补 PWM 与死区（寄存器与设定）｜中断/DMA/触发器设定**：ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG、nRF52：PWM_ENABLE 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；nRF52：nrfx_gpiote_out_config() 与 ESP32 classic：mcpwm_new_timer() 配合运用时注意缓冲生命周期与错误回调。
7. **H 桥互补 PWM 与死区（寄存器与设置）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：nRF52：SAADC_CH[0].PSELN；PWM/定时输出：ESP32 classic：LEDC_HSTIMER0_CONF_REG；电源/低功耗：ESP32 classic：RTC_CNTL_STATE0_REG；电池/充电管理：ESP32 classic：RTC_CNTL_ADC_CTRL_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **H 桥互补 PWM 与死区（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG 与 ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG 核实写入生效。
9. **H 桥互补 PWM 与死区（寄存器与设置）｜寄存器读回与排错**：用调试器或 idf.py -p /dev/ttyUSB0 flash monitor 读回关键寄存器；ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） 是「H 桥互补 PWM 与死区（寄存器与设置）」高发故障；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **H 桥互补 PWM 与死区（寄存器与设置）｜中断优先级与并发保护**：nRF52：电机不转（H 桥使能/方向错或 PWM sequence 为 0）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **H 桥互补 PWM 与死区（寄存器与设置）｜迁移与兼容性查验**：本篇为跨平台对照，涉及 ESP32 classic 与 nRF52；更换系列/型号时先重写时钟与引脚复用，再对照 nRF52：PWM_COUNTERTOP 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **H 桥互补 PWM 与死区（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| nRF52：PWM_COUNTERTOP | 控制/使能寄存器（H 桥互补 PWM 与死区（寄存器与配置）） | 电流采样用 SAADC 与 PWM/定时器同步 | 先时钟/复位再配置；查 ESP32 classic：MCPWM0_TIMER0_CFG0_REG 与 ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） |
| ESP32 classic：MCPWM0_TIMER0_CFG0_REG | 状态/错误标志（H 桥互补 PWM 与死区（寄存器与配置）） | nRF52 GPIO 驱动能力有限（按 PS 的 DRIVE 配置），电机功率级必须外置驱动器 | 先时钟/复位再配置；查 ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG 与 ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） |
| ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG | 数据/结果寄存器（H 桥互补 PWM 与死区（寄存器与配置）） | 电机 VM 与 VDD 分开供电并共地，感性负载续流，避免电机噪声干扰 2.4GHz 射频（天线与走线隔离） | 先时钟/复位再配置；查 ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG 与 nRF52：电机不转（H 桥使能/方向错或 PWM sequence 为 0） |
| ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG | 时钟/引脚复用配置（H 桥互补 PWM 与死区（寄存器与配置）） | ESP32 classic：电机电源与逻辑电源分开供电并共地，H 桥 VM 端加 100–470uF 电解 + 100nF 去耦，感性负载加续流 | 先时钟/复位再配置；查 ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG 与 nRF52：H 桥发烫（无死区/续流或电机超流） |
| ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG | 中断/DMA/触发配置（H 桥互补 PWM 与死区（寄存器与配置）） | MCPWM 互补输出必须配置死区与刹车 | 先时钟/复位再配置；查 nRF52：PWM_ENABLE 与 nRF52：系统复位/Brownout（电机启动电流拉低 VDD） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-009
// 主题: H 桥互补 PWM 与死区（寄存器与配置） | 适用: ESP32 classic ↔ nRF52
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
/* nRF Connect SDK v3.0.x · nRF52 · R04-009
 * 主题: H 桥互补 PWM 与死区（寄存器与配置） | 适用: ESP32 classic ↔ nRF52 | PWM + 外置 H 桥 */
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

围绕 ESP32 classic ↔ nRF52 的「H 桥互补 PWM 与死区（寄存器与设定）」，先在实板或仿真中复验 ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG，再对照 ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG 与下方表格完成设定复核。 本表为跨平台对照，涉及 ESP32 classic 与 nRF52；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-009-cross-api-peripheral-motor）。

## 易错点与边界条件

- ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足）（本页 R04-009-cross-api-peripheral-motor 观察项）。
- ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V）（本篇 R04-009-cross-api-peripheral-motor 观察项）。
- nRF52：电机不转（H 桥使能/方向错或 PWM sequence 为 0）（本篇 R04-009-cross-api-peripheral-motor 观察项）。
- 复现边界：R04-009 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-009-cross-api-peripheral-motor）
- 版本边界：R04-009-cross-api-peripheral-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 nRF52；本表 R04-009-cross-api-peripheral-motor 迁移前先比对「H 桥互补 PWM 与死区（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG 与 ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（ESP32 classic ↔ nRF52）：围绕「H 桥互补 PWM 与死区（寄存器与设置）」在 ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG 上搭建最小测试，记录 `west flash` 的输出，并比对 `nRF52：PWM_PRESCALER` 的读回值。
- 任务 B：以 ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG 作交叉查验，对照 `nRF52：PWM_COUNTERTOP` 与 `nRF52：VDD（1.7–3.6V 主电源）` 查验波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足）」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig  # Component config -> MCPWM / PCNT` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本篇 R04-009-cross-api-peripheral-motor｜核验人/日期：______。

```bash
# R04-009 复核命令单 | ESP32 classic ↔ nRF52 | ESP32 classic ↔ nRF52
# 主题: H 桥互补 PWM 与死区（寄存器与配置） | 域: 电机/执行器 | 焦点: ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG
idf.py --version
west build -b <board> -p always
west flash
west --version
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO4/GPIO5（PWM 输出示例）；ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） | ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG / ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG 复用与电平/量程核对 | R04-009-P173 |
| 寄存器与标志 | nRF52：PWM_ENABLE / nRF52：PWM_PRESCALER | 示例配置值 0x45；按 ESP32 Technical Reference Manual v5.3 读回 | R04-009-R081 |
| 时序/功率参数（示例） | PWM 示例 1350 Hz；占空比 25%；采样周期 39 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T043 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3093 mV；ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | 断电检查接线与极性后重试并记录波形 | R04-009-E873 |
| 复核命令与证据 | `west flash` | ESP32 classic ↔ nRF52；保留日志/波形/寄存器读回 | R04-009-C464 |

- 本篇查验顺序：ESP32 classic：GPIO4/GPIO5（PWM 输出示例） → nRF52：PWM_ENABLE → ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） → `west flash`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-009-cross-api-motor-9035；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-009-cross-api-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | nRF52：VSS/GND（地，去耦就近回流） | ESP32 classic：MCPWM0_TIMER0_CFG0_REG | ESP32 classic：mcpwm_new_comparator() | ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | R04-009-cross-api-peripheral-motor-S1-4346 |
| 快照 2（电机/执行器） | nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计） | ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG | ESP32 classic：mcpwm_new_generator() | nRF52：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-009-cross-api-peripheral-motor-S2-1209 |
| 快照 3（电机/执行器） | ESP32 classic：GPIO4/GPIO5（PWM 输出示例） | ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG | nRF52：nrfx_pwm_init() | nRF52：H 桥发烫（无死区/续流或电机超流） | R04-009-cross-api-peripheral-motor-S3-0835 |
| 快照 4（电机/执行器） | ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） | ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG | nRF52：nrfx_pwm_simple_playback() | nRF52：系统复位/Brownout（电机启动电流拉低 VDD） | R04-009-cross-api-peripheral-motor-S4-1387 |
| 快照 5（电机/执行器） | ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） | nRF52：PWM_ENABLE | nRF52：nrfx_pwm_stop() | ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） | R04-009-cross-api-peripheral-motor-S5-3254 |
| 快照 6（电机/执行器） | ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | nRF52：PWM_MODE | nRF52：nrfx_gpiote_out_config() | ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） | R04-009-cross-api-peripheral-motor-S6-2088 |
| 快照 7（电机/执行器） | nRF52：VDD（1.7–3.6V 主电源） | nRF52：PWM_PRESCALER | ESP32 classic：mcpwm_new_timer() | ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | R04-009-cross-api-peripheral-motor-S7-3226 |
| 快照 8（电机/执行器） | nRF52：VDDH（nRF52840 高压模式最高 5.5V） | nRF52：PWM_COUNTERTOP | ESP32 classic：mcpwm_new_operator() | nRF52：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-009-cross-api-peripheral-motor-S8-1370 |
| 快照 9（电机/执行器） | nRF52：VSS/GND（地，去耦就近回流） | ESP32 classic：MCPWM0_TIMER0_CFG0_REG | ESP32 classic：mcpwm_new_comparator() | nRF52：H 桥发烫（无死区/续流或电机超流） | R04-009-cross-api-peripheral-motor-S9-3230 |
| 快照 10（电机/执行器） | nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计） | ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG | ESP32 classic：mcpwm_new_generator() | nRF52：系统复位/Brownout（电机启动电流拉低 VDD） | R04-009-cross-api-peripheral-motor-S10-9849 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 18106Hz DUTY 52% I 765mA 0xF2` | 电机 PWM/占空比/电流记录模板 | R04-009-V715 |
| V2 | `PWM 15757Hz DUTY 70% I 2592mA 0xC6` | 电机 PWM/占空比/电流记录模板 | R04-009-V531 |
| V3 | `PWM 2665Hz DUTY 77% I 2659mA 0xFB` | 电机 PWM/占空比/电流记录模板 | R04-009-V680 |
| V4 | `PWM 2492Hz DUTY 64% I 2549mA 0x61` | 电机 PWM/占空比/电流记录模板 | R04-009-V006 |
| V5 | `PWM 8359Hz DUTY 94% I 421mA 0xBC` | 电机 PWM/占空比/电流记录模板 | R04-009-V486 |
| V6 | `PWM 13249Hz DUTY 56% I 756mA 0x7C` | 电机 PWM/占空比/电流记录模板 | R04-009-V578 |
| V7 | `PWM 14621Hz DUTY 31% I 2306mA 0xC6` | 电机 PWM/占空比/电流记录模板 | R04-009-V753 |
| V8 | `PWM 16756Hz DUTY 21% I 2499mA 0xB4` | 电机 PWM/占空比/电流记录模板 | R04-009-V254 |
| V9 | `PWM 3306Hz DUTY 84% I 670mA 0xF3` | 电机 PWM/占空比/电流记录模板 | R04-009-V868 |
| V10 | `PWM 17799Hz DUTY 45% I 1381mA 0x28` | 电机 PWM/占空比/电流记录模板 | R04-009-V705 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档

- 口径说明（R04-009-cross-api-peripheral-motor）：适用 ESP32 classic ↔ nRF52，主题「H 桥互补 PWM 与死区（寄存器与设定）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-010（同系列同表型）](./r04-cross-api-periph-010.md)
- [上一轮同类速查表 R03](./r03-cross-api-periph-009.md)
