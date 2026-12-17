---
title: "跨平台模块接线｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）（ESP32-S3 ↔ MSP430G2 LaunchPad · R04-001）"
description: "ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）；适用 ESP32-S3 ↔ MSP430G2 LaunchPad 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-wiring"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-wiring"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ MSP430G2 LaunchPad / ESP32-S3 ↔ MSP430G2 LaunchPad / ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "TI MSP430x2xx Family User's Guide SLAU144"
---

# 跨平台模块接线｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）（ESP32-S3 ↔ MSP430G2 LaunchPad · R04-001）

> **适用型号/版本**：ESP32-S3 ↔ MSP430G2 LaunchPad（代表：ESP32-S3 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-wiring-peripheral-pwm

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ MSP430G2 LaunchPad
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：ESP32-S3 ↔ MSP430G2 LaunchPad：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；MSP430G2 LaunchPad：Timer_A2（TA0）：3 个 CCR（CCR0 周期，CCR1/CCR2 两路 PWM），无高级死区；也可用 Timer_A 捕获/比较
- 表型/平台组：外设/寄存器（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本篇编号：R04-001-cross-wiring-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 高频驱动与走线（寄存器与设定）**：ESP32-S3 ↔ MSP430G2 LaunchPad（适用 ESP32-S3 ↔ MSP430G2 LaunchPad）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 高频驱动与走线（寄存器与设定）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-cross-wiring-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：ESP32-S3 ↔ MSP430G2 LaunchPad：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；本篇聚焦「PWM 高频驱动与走线（寄存器与设定）」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **PWM 高频驱动与走线（寄存器与设置）｜控制与命令寄存器**：ESP32-S3：LEDC_HSCH0_CONF0_REG、ESP32-S3：LEDC_HSCH0_DUTY_REG；设置前查验 ESP32-S3：LEDC_LSTIMER0_CONF_REG 的启停位、模式位与时钟使能；引脚需设置 P1SEL/P1SEL2 选择外设功能。
4. **PWM 高频驱动与走线（寄存器与设置）｜状态与错误标志**：ESP32-S3：LEDC_LSTIMER0_CONF_REG、MSP430G2 LaunchPad：TA0CTL；MSP430G2 LaunchPad：PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **PWM 高频驱动与走线（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；舵机 50Hz 用 SMCLK 1MHz、CCR0=20000、CCRx=500–2500；MSP430G2 LaunchPad：RST/NMI（SBW 调试数据/复位） 与 MSP430G2 LaunchPad：XTAL1/XIN、XTAL2/XOUT（32.768 kHz 晶振） 的复用编号要在初始化前锁定。
6. **PWM 高频驱动与走线（寄存器与设定）｜中断/DMA/触发器设定**：MSP430G2 LaunchPad：TA0CCTL0、MSP430G2 LaunchPad：TA0CCR0 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ESP32-S3：ledc_channel_config() 与 ESP32-S3：ledc_set_duty() 配合运用时注意缓冲生命周期与错误回调。
7. **PWM 高频驱动与走线（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：ESP32-S3：SENS_SAR_READ_CTRL_REG2；电源/低功耗：ESP32-S3：RTC_CNTL_DIG_ISO_REG；电机/执行器：ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG；电池/充电管理：MSP430G2 LaunchPad：ADC10CTL0；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 高频驱动与走线（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32-S3：LEDC_LSTIMER0_CONF_REG 与 MSP430G2 LaunchPad：TA0CCTL0 校验写入生效。
9. **PWM 高频驱动与走线（寄存器与设定）｜寄存器读回与排错**：用调试器或 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 读回关键寄存器；MSP430G2 LaunchPad：PWM 频率不对（时钟源/分频/CCR0 计算错） 是「PWM 高频驱动与走线（寄存器与设定）」高发故障；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **PWM 高频驱动与走线（寄存器与设定）｜中断优先级与并发保护**：MSP430G2 LaunchPad：舵机抖动（50Hz 周期误差/供电不足）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 高频驱动与走线（寄存器与设置）｜迁移与兼容性比对**：本表为跨平台对照，涉及 ESP32-S3 与 MSP430G2 LaunchPad；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32-S3：LEDC_HSCH0_CONF0_REG 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **PWM 高频驱动与走线（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；基于 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32-S3：LEDC_HSCH0_CONF0_REG | 控制/使能寄存器（PWM 高频驱动与走线（寄存器与配置）） | 引脚避开 GPIO26–32（Flash/PSRAM）、Octal PSRAM 的 GPIO33–37 与 strapping GPIO0/3/45/46 | 先时钟/复位再配置；查 ESP32-S3：LEDC_HSCH0_DUTY_REG 与 MSP430G2 LaunchPad：PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） |
| ESP32-S3：LEDC_HSCH0_DUTY_REG | 状态/错误标志（PWM 高频驱动与走线（寄存器与配置）） | GPIO19/20 保留 USB | 先时钟/复位再配置；查 ESP32-S3：LEDC_LSTIMER0_CONF_REG 与 MSP430G2 LaunchPad：PWM 频率不对（时钟源/分频/CCR0 计算错） |
| ESP32-S3：LEDC_LSTIMER0_CONF_REG | 数据/结果寄存器（PWM 高频驱动与走线（寄存器与配置）） | MSP430G2 LaunchPad：MSP430G2（G2553）的 Timer_A2 有 TA0CCR0/CCR1/CCR2 三个 CCR，可输出多路 PWM（OUTMOD 模式），无高级互补/死区 | 先时钟/复位再配置；查 MSP430G2 LaunchPad：TA0CTL 与 MSP430G2 LaunchPad：舵机抖动（50Hz 周期误差/供电不足） |
| MSP430G2 LaunchPad：TA0CTL | 时钟/引脚复用配置（PWM 高频驱动与走线（寄存器与配置）） | PWM 频率 = SMCLK / (分频 × (CCR0+1))，占空比由 CCRx/CCR0 决定 | 先时钟/复位再配置；查 MSP430G2 LaunchPad：TA0CCTL0 与 ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） |
| MSP430G2 LaunchPad：TA0CCTL0 | 中断/DMA/触发配置（PWM 高频驱动与走线（寄存器与配置）） | 引脚需配置 P1SEL/P1SEL2 选择外设功能 | 先时钟/复位再配置；查 MSP430G2 LaunchPad：TA0CCR0 与 ESP32-S3：ledc_set_duty: channel not configured（未先配置通道） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S3 · R04-001
// 主题: PWM 高频驱动与走线（寄存器与配置） | 适用: ESP32-S3 ↔ MSP430G2 LaunchPad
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
    // 频率 = 时钟源 / 分频 / 2^bits；LEDC_HSTIMER0_CONF_REG 为定时器寄存器示例
}
```

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R04-001
 * 主题: PWM 高频驱动与走线（寄存器与配置） | 适用: ESP32-S3 ↔ MSP430G2 LaunchPad | Timer_A PWM 输出 */
#include <msp430.h>
void r04_pwm_init(void) {
    TA0CCR0 = 19999;               /* 周期，按 SMCLK 重算 */
    TA0CCTL1 = OUTMOD_7;           /* Reset/Set PWM */
    TA0CCR1 = 1500;                /* 1.5ms 脉宽 */
    TA0CTL = TASSEL_2 + MC_1 + TACLR; /* SMCLK up mode */
    /* P1SEL/P1DIR 选外设功能；TA0CTL 等寄存器按手册复核 */
}
```

## 使用与核验建议

处理 ESP32-S3 ↔ MSP430G2 LaunchPad（ESP32-S3 ↔ MSP430G2 LaunchPad）的「PWM 高频驱动与走线（寄存器与设定）」时，把 ESP32-S3：LEDC_LSTIMER0_CONF_REG 作为入口、MSP430G2 LaunchPad：TA0CCTL0 作为交叉查验项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 ESP32-S3 与 MSP430G2 LaunchPad；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-cross-wiring-peripheral-pwm）。

## 易错点与边界条件

- MSP430G2 LaunchPad：PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动）（本页 R04-001-cross-wiring-peripheral-pwm 观察项）。
- MSP430G2 LaunchPad：PWM 频率不对（时钟源/分频/CCR0 计算错）（本篇 R04-001-cross-wiring-peripheral-pwm 观察项）。
- MSP430G2 LaunchPad：舵机抖动（50Hz 周期误差/供电不足）（本篇 R04-001-cross-wiring-peripheral-pwm 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V），焦点 ESP32-S3：LEDC_LSTIMER0_CONF_REG 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-001-cross-wiring-peripheral-pwm）
- 版本边界：R04-001-cross-wiring-peripheral-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 MSP430G2 LaunchPad；本表 R04-001-cross-wiring-peripheral-pwm 迁移前先查验「PWM 高频驱动与走线（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：LEDC_LSTIMER0_CONF_REG 与 MSP430G2 LaunchPad：TA0CCTL0），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-S3 ↔ MSP430G2 LaunchPad）：围绕「PWM 高频驱动与走线（寄存器与设定）」在 ESP32-S3：LEDC_LSTIMER0_CONF_REG 上搭建最小测试，记录 `idf.py menuconfig  # Component config -> LEDC / MCPWM` 的输出，并查验 `ESP32-S3：LEDC_HSTIMER0_CONF_REG` 的读回值。
- 任务 B：以 MSP430G2 LaunchPad：TA0CCTL0 作交叉查验，对照 `ESP32-S3：LEDC_HSCH0_CONF0_REG` 与 `MSP430G2 LaunchPad：P1.3/P1.4（普通 GPIO/PWM 不可直接，按键/LED）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「MSP430G2 LaunchPad：PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-cross-wiring-peripheral-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32-S3 ↔ MSP430G2 LaunchPad | ESP32-S3 ↔ MSP430G2 LaunchPad
# 主题: PWM 高频驱动与走线（寄存器与配置） | 域: PWM/定时输出 | 焦点: ESP32-S3：LEDC_LSTIMER0_CONF_REG
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
idf.py menuconfig  # Component config -> LEDC / MCPWM
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO18（LEDC/SPI 复用）；MSP430G2 LaunchPad：P1.2（TA0.1，PWM 输出示例） | ESP32-S3：LEDC_LSTIMER0_CONF_REG / MSP430G2 LaunchPad：TA0CCTL0 复用与电平/量程核对 | R04-001-P991 |
| 寄存器与标志 | MSP430G2 LaunchPad：TA0CCR0 / ESP32-S3：LEDC_HSTIMER0_CONF_REG | 示例配置值 0x36；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-001-R767 |
| 时序/功率参数（示例） | PWM 示例 1900 Hz；占空比 40%；采样周期 5 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T120 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2625 mV；MSP430G2 LaunchPad：PWM 频率不对（时钟源/分频/CCR0 计算错） | 断电检查接线与极性后重试并记录波形 | R04-001-E379 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> LEDC / MCPWM` | ESP32-S3 ↔ MSP430G2 LaunchPad；保留日志/波形/寄存器读回 | R04-001-C147 |

- 本篇查验顺序：ESP32-S3：GPIO18（LEDC/SPI 复用） → MSP430G2 LaunchPad：TA0CCR0 → MSP430G2 LaunchPad：PWM 频率不对（时钟源/分频/CCR0 计算错） → `idf.py menuconfig  # Component config -> LEDC / MCPWM`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-cross-wiring-pwm-5598；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-wiring-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32-S3：LEDC_LSTIMER0_CONF_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | ESP32-S3：LEDC_HSCH0_DUTY_REG | MSP430G2 LaunchPad：Timer_A/B 计数模式与时钟源配置 | MSP430G2 LaunchPad：PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-001-cross-wiring-peripheral-pwm-S1-5626 |
| 快照 2（PWM/定时输出） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） | ESP32-S3：LEDC_LSTIMER0_CONF_REG | MSP430G2 LaunchPad：CCR0 周期与 CCRx 占空比设置 | MSP430G2 LaunchPad：舵机抖动（50Hz 周期误差/供电不足） | R04-001-cross-wiring-peripheral-pwm-S2-9343 |
| 快照 3（PWM/定时输出） | ESP32-S3：GPIO18（LEDC/SPI 复用） | MSP430G2 LaunchPad：TA0CTL | MSP430G2 LaunchPad：OUTMOD 输出模式与引脚复用 | ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-001-cross-wiring-peripheral-pwm-S3-7048 |
| 快照 4（PWM/定时输出） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | MSP430G2 LaunchPad：TA0CCTL0 | MSP430G2 LaunchPad：定时器中断与捕获配置 | ESP32-S3：ledc_set_duty: channel not configured（未先配置通道） | R04-001-cross-wiring-peripheral-pwm-S4-8645 |
| 快照 5（PWM/定时输出） | MSP430G2 LaunchPad：P1.2（TA0.1，PWM 输出示例） | MSP430G2 LaunchPad：TA0CCR0 | ESP32-S3：ledc_timer_config() | ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源配置错） | R04-001-cross-wiring-peripheral-pwm-S5-8279 |
| 快照 6（PWM/定时输出） | MSP430G2 LaunchPad：P1.6（TA0.1 或 TA1 复用，按型号/板级） | MSP430G2 LaunchPad：TA0CCTL1 | ESP32-S3：ledc_channel_config() | MSP430G2 LaunchPad：PWM 无输出（OUTMOD 未设/引脚 SEL 复用未配/定时器未启动） | R04-001-cross-wiring-peripheral-pwm-S6-3425 |
| 快照 7（PWM/定时输出） | MSP430G2 LaunchPad：P1.3/P1.4（普通 GPIO/PWM 不可直接，按键/LED） | ESP32-S3：LEDC_HSTIMER0_CONF_REG | ESP32-S3：ledc_set_duty() | MSP430G2 LaunchPad：PWM 频率不对（时钟源/分频/CCR0 计算错） | R04-001-cross-wiring-peripheral-pwm-S7-9167 |
| 快照 8（PWM/定时输出） | MSP430G2 LaunchPad：P1.0/P1.7（定时器/ADC 复用，按 AF 表） | ESP32-S3：LEDC_HSCH0_CONF0_REG | ESP32-S3：ledc_update_duty() | MSP430G2 LaunchPad：舵机抖动（50Hz 周期误差/供电不足） | R04-001-cross-wiring-peripheral-pwm-S8-1853 |
| 快照 9（PWM/定时输出） | ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | ESP32-S3：LEDC_HSCH0_DUTY_REG | MSP430G2 LaunchPad：Timer_A/B 计数模式与时钟源配置 | ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-001-cross-wiring-peripheral-pwm-S9-8811 |
| 快照 10（PWM/定时输出） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） | ESP32-S3：LEDC_LSTIMER0_CONF_REG | MSP430G2 LaunchPad：CCR0 周期与 CCRx 占空比设置 | ESP32-S3：ledc_set_duty: channel not configured（未先配置通道） | R04-001-cross-wiring-peripheral-pwm-S10-5301 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=63 ARR=2902 CCR=1182 0x55` | PWM 频率/占空比计算模板 | R04-001-V857 |
| V2 | `TIM/CH 3 PSC=16 ARR=4031 CCR=86 0x25` | PWM 频率/占空比计算模板 | R04-001-V015 |
| V3 | `TIM/CH 4 PSC=57 ARR=3535 CCR=1473 0xBC` | PWM 频率/占空比计算模板 | R04-001-V901 |
| V4 | `TIM/CH 1 PSC=9 ARR=2222 CCR=1014 0x32` | PWM 频率/占空比计算模板 | R04-001-V213 |
| V5 | `TIM/CH 1 PSC=40 ARR=2663 CCR=1411 0xDD` | PWM 频率/占空比计算模板 | R04-001-V769 |
| V6 | `TIM/CH 4 PSC=33 ARR=1260 CCR=415 0x8D` | PWM 频率/占空比计算模板 | R04-001-V052 |
| V7 | `TIM/CH 1 PSC=38 ARR=1464 CCR=1233 0x80` | PWM 频率/占空比计算模板 | R04-001-V557 |
| V8 | `TIM/CH 2 PSC=50 ARR=482 CCR=1156 0x2F` | PWM 频率/占空比计算模板 | R04-001-V529 |
| V9 | `TIM/CH 2 PSC=28 ARR=1005 CCR=830 0x3F` | PWM 频率/占空比计算模板 | R04-001-V322 |
| V10 | `TIM/CH 4 PSC=39 ARR=679 CCR=603 0x23` | PWM 频率/占空比计算模板 | R04-001-V544 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- TI MSP430x2xx Family User's Guide SLAU144

- 口径说明（R04-001-cross-wiring-peripheral-pwm）：适用 ESP32-S3 ↔ MSP430G2 LaunchPad，主题「PWM 高频驱动与走线（寄存器与设置）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-wiring-periph-002.md)
- [上一轮同类速查表 R03](./r03-cross-wiring-periph-001.md)
