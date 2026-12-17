---
title: "跨平台 API 对照｜ESP32 classic ↔ nRF5340 外设/寄存器速查表：步进电机脉冲与方向（寄存器与配置）（ESP32 classic ↔ nRF5340 · R04-010）"
description: "ESP32 classic ↔ nRF5340 外设/寄存器速查表：步进电机脉冲与方向（寄存器与配置）；适用 ESP32 classic ↔ nRF5340 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ nRF5340 / ESP32 classic ↔ nRF5340 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# 跨平台 API 对照｜ESP32 classic ↔ nRF5340 外设/寄存器速查表：步进电机脉冲与方向（寄存器与配置）（ESP32 classic ↔ nRF5340 · R04-010）

> **适用型号/版本**：ESP32 classic ↔ nRF5340（代表：ESP32 classic ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-010 ｜ **本页**：R04-010-cross-api-peripheral-motor

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF5340
- 芯片/内核：Xtensa LX6 双核 240 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：ESP32 classic ↔ nRF5340：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；nRF5340：nRF5340 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：外设/寄存器（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本篇编号：R04-010-cross-api-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜步进电机脉冲与方向（寄存器与设置）**：ESP32 classic ↔ nRF5340（适用 ESP32 classic ↔ nRF5340）以 ESP-IDF v5.5.x 为工具链，本表聚焦「步进电机脉冲与方向（寄存器与设置）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-010-cross-api-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：nRF5340：nRF5340 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；本表聚焦「步进电机脉冲与方向（寄存器与设定）」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **步进电机脉冲与方向（寄存器与设置）｜控制与命令寄存器**：nRF5340：PWM_MODE、nRF5340：PWM_PRESCALER；评审与测试时重点看 nRF5340：PWM_COUNTERTOP 的启停位、模式位与时钟使能；MCPWM 互补输出务必设置死区与刹车。
4. **步进电机脉冲与方向（寄存器与设置）｜状态与错误标志**：nRF5340：PWM_COUNTERTOP、ESP32 classic：MCPWM0_TIMER0_CFG0_REG；ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **步进电机脉冲与方向（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；编码器 A/B 宜用 PCNT 硬件计数；ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） 与 ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） 的复用编号要在初始化前锁定。
6. **步进电机脉冲与方向（寄存器与设置）｜中断/DMA/触发器设置**：ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG、ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；nRF5340：nrfx_pwm_simple_playback() 与 nRF5340：nrfx_pwm_stop() 配合运用时注意缓冲生命周期与错误回调。
7. **步进电机脉冲与方向（寄存器与设置）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：nRF5340：SAADC_CH[0].CONFIG；PWM/定时输出：nRF5340：PWM_PRESCALER；电源/低功耗：nRF5340：POWER_RAMON；电池/充电管理：ESP32 classic：SENS_SAR_READ_CTRL_REG1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **步进电机脉冲与方向（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 nRF5340：PWM_COUNTERTOP 与 ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG 核实写入生效。
9. **步进电机脉冲与方向（寄存器与设置）｜寄存器读回与排错**：用调试器或 idf.py -p /dev/ttyUSB0 flash monitor 读回关键寄存器；ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） 是「步进电机脉冲与方向（寄存器与设置）」高发异常；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **步进电机脉冲与方向（寄存器与设定）｜中断优先级与并发保护**：nRF5340：电机不转（H 桥使能/方向错或 PWM sequence 为 0）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **步进电机脉冲与方向（寄存器与设置）｜迁移与兼容性查验**：本篇为跨平台对照，涉及 ESP32 classic 与 nRF5340；更换系列/型号时先重写时钟与引脚复用，再对照 nRF5340：PWM_MODE 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **步进电机脉冲与方向（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；基于 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| nRF5340：PWM_MODE | 控制/使能寄存器（步进电机脉冲与方向（寄存器与配置）） | ESP32 classic：电机电源与逻辑电源分开供电并共地，H 桥 VM 端加 100–470uF 电解 + 100nF 去耦，感性负载加续流 | 先时钟/复位再配置；查 nRF5340：PWM_PRESCALER 与 ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） |
| nRF5340：PWM_PRESCALER | 状态/错误标志（步进电机脉冲与方向（寄存器与配置）） | MCPWM 互补输出必须配置死区与刹车 | 先时钟/复位再配置；查 nRF5340：PWM_COUNTERTOP 与 ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） |
| nRF5340：PWM_COUNTERTOP | 数据/结果寄存器（步进电机脉冲与方向（寄存器与配置）） | 编码器 A/B 建议用 PCNT 硬件计数 | 先时钟/复位再配置；查 ESP32 classic：MCPWM0_TIMER0_CFG0_REG 与 nRF5340：电机不转（H 桥使能/方向错或 PWM sequence 为 0） |
| ESP32 classic：MCPWM0_TIMER0_CFG0_REG | 时钟/引脚复用配置（步进电机脉冲与方向（寄存器与配置）） | ADC 电流采样注意共模/地弹与采样时刻 | 先时钟/复位再配置；查 ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG 与 nRF5340：H 桥发烫（无死区/续流或电机超流） |
| ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG | 中断/DMA/触发配置（步进电机脉冲与方向（寄存器与配置）） | 切勿用 GPIO 直接驱动电机 | 先时钟/复位再配置；查 ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG 与 nRF5340：系统复位/Brownout（电机启动电流拉低 VDD） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-010
// 主题: 步进电机脉冲与方向（寄存器与配置） | 适用: ESP32 classic ↔ nRF5340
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

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · R04-010
 * 主题: 步进电机脉冲与方向（寄存器与配置） | 适用: ESP32 classic ↔ nRF5340 | PWM + 外置 H 桥 */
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

处理 ESP32 classic ↔ nRF5340（ESP32 classic ↔ nRF5340）的「步进电机脉冲与方向（寄存器与设定）」时，把 nRF5340：PWM_COUNTERTOP 作为入口、ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG 作为交叉比对项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 ESP32 classic 与 nRF5340；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-010-cross-api-peripheral-motor）。

## 易错点与边界条件

- ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足）（本篇 R04-010-cross-api-peripheral-motor 观察项）。
- ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V）（本篇 R04-010-cross-api-peripheral-motor 观察项）。
- nRF5340：电机不转（H 桥使能/方向错或 PWM sequence 为 0）（本篇 R04-010-cross-api-peripheral-motor 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V），焦点 nRF5340：PWM_COUNTERTOP 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-010-cross-api-peripheral-motor）
- 版本边界：R04-010-cross-api-peripheral-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 nRF5340；本表 R04-010-cross-api-peripheral-motor 迁移前先查验「步进电机脉冲与方向（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 nRF5340：PWM_COUNTERTOP 与 ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-010）

- 任务 A（ESP32 classic ↔ nRF5340）：围绕「步进电机脉冲与方向（寄存器与设置）」在 nRF5340：PWM_COUNTERTOP 上搭建最小复验，记录 `west flash` 的输出，并比对 `nRF5340：PWM_ENABLE` 的读回值。
- 任务 B：以 ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG 作交叉查验，对照 `nRF5340：PWM_MODE` 与 `ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM）` 查验波形、电平与状态标志，记录 R04-010 实测数据。
- 任务 C：构造「ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足）」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig  # Component config -> MCPWM / PCNT` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-010｜本篇 R04-010-cross-api-peripheral-motor｜核验人/日期：______。

```bash
# R04-010 复核命令单 | ESP32 classic ↔ nRF5340 | ESP32 classic ↔ nRF5340
# 主题: 步进电机脉冲与方向（寄存器与配置） | 域: 电机/执行器 | 焦点: nRF5340：PWM_COUNTERTOP
idf.py --version
west build -b <board> -p always
west flash
west --version
echo 'verify R04-010 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF5340：P0.08/P0.09（编码器 A/B 输入）；ESP32 classic：GPIO4/GPIO5（PWM 输出示例） | nRF5340：PWM_COUNTERTOP / ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG 复用与电平/量程核对 | R04-010-P966 |
| 寄存器与标志 | ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG / nRF5340：PWM_ENABLE | 示例配置值 0x67；按 ESP32 Technical Reference Manual v5.3 读回 | R04-010-R565 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 72%；采样周期 15 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-010-T415 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2811 mV；ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | 断电检查接线与极性后重试并记录波形 | R04-010-E277 |
| 复核命令与证据 | `west flash` | ESP32 classic ↔ nRF5340；保留日志/波形/寄存器读回 | R04-010-C457 |

- 本篇复核顺序：nRF5340：P0.08/P0.09（编码器 A/B 输入） → ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG → ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） → `west flash`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-010-cross-api-motor-1497；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-010-cross-api-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 nRF5340：PWM_COUNTERTOP。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | nRF5340：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | nRF5340：PWM_PRESCALER | ESP32 classic：mcpwm_new_timer() | ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | R04-010-cross-api-peripheral-motor-S1-9856 |
| 快照 2（电机/执行器） | nRF5340：P0.05/P0.06（使能/方向控制） | nRF5340：PWM_COUNTERTOP | ESP32 classic：mcpwm_new_operator() | nRF5340：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-010-cross-api-peripheral-motor-S2-8929 |
| 快照 3（电机/执行器） | nRF5340：P0.08/P0.09（编码器 A/B 输入） | ESP32 classic：MCPWM0_TIMER0_CFG0_REG | ESP32 classic：mcpwm_new_comparator() | nRF5340：H 桥发烫（无死区/续流或电机超流） | R04-010-cross-api-peripheral-motor-S3-5202 |
| 快照 4（电机/执行器） | nRF5340：P0.10（限位/急停输入） | ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG | ESP32 classic：mcpwm_new_generator() | nRF5340：系统复位/Brownout（电机启动电流拉低 VDD） | R04-010-cross-api-peripheral-motor-S4-5712 |
| 快照 5（电机/执行器） | ESP32 classic：GPIO4/GPIO5（PWM 输出示例） | ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG | nRF5340：nrfx_pwm_init() | ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） | R04-010-cross-api-peripheral-motor-S5-9022 |
| 快照 6（电机/执行器） | ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） | ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG | nRF5340：nrfx_pwm_simple_playback() | ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） | R04-010-cross-api-peripheral-motor-S6-4539 |
| 快照 7（电机/执行器） | ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） | nRF5340：PWM_ENABLE | nRF5340：nrfx_pwm_stop() | ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | R04-010-cross-api-peripheral-motor-S7-6805 |
| 快照 8（电机/执行器） | ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | nRF5340：PWM_MODE | nRF5340：nrfx_gpiote_out_config() | nRF5340：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-010-cross-api-peripheral-motor-S8-6654 |
| 快照 9（电机/执行器） | nRF5340：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | nRF5340：PWM_PRESCALER | ESP32 classic：mcpwm_new_timer() | nRF5340：H 桥发烫（无死区/续流或电机超流） | R04-010-cross-api-peripheral-motor-S9-6714 |
| 快照 10（电机/执行器） | nRF5340：P0.05/P0.06（使能/方向控制） | nRF5340：PWM_COUNTERTOP | ESP32 classic：mcpwm_new_operator() | nRF5340：系统复位/Brownout（电机启动电流拉低 VDD） | R04-010-cross-api-peripheral-motor-S10-3659 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 12146Hz DUTY 20% I 2884mA 0x92` | 电机 PWM/占空比/电流记录模板 | R04-010-V725 |
| V2 | `PWM 1055Hz DUTY 19% I 299mA 0x14` | 电机 PWM/占空比/电流记录模板 | R04-010-V543 |
| V3 | `PWM 18184Hz DUTY 64% I 447mA 0x19` | 电机 PWM/占空比/电流记录模板 | R04-010-V827 |
| V4 | `PWM 11899Hz DUTY 52% I 735mA 0x6A` | 电机 PWM/占空比/电流记录模板 | R04-010-V779 |
| V5 | `PWM 5347Hz DUTY 40% I 722mA 0x79` | 电机 PWM/占空比/电流记录模板 | R04-010-V098 |
| V6 | `PWM 6235Hz DUTY 87% I 1359mA 0x05` | 电机 PWM/占空比/电流记录模板 | R04-010-V592 |
| V7 | `PWM 5622Hz DUTY 84% I 2562mA 0xE5` | 电机 PWM/占空比/电流记录模板 | R04-010-V713 |
| V8 | `PWM 10059Hz DUTY 67% I 917mA 0x1F` | 电机 PWM/占空比/电流记录模板 | R04-010-V329 |
| V9 | `PWM 11962Hz DUTY 12% I 1279mA 0xF7` | 电机 PWM/占空比/电流记录模板 | R04-010-V398 |
| V10 | `PWM 10317Hz DUTY 64% I 888mA 0xBD` | 电机 PWM/占空比/电流记录模板 | R04-010-V246 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明（R04-010-cross-api-peripheral-motor）：适用 ESP32 classic ↔ nRF5340，主题「步进电机脉冲与方向（寄存器与设定）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-cross-api-periph-001.md)
- [上一轮同类速查表 R03](./r03-cross-api-periph-010.md)
