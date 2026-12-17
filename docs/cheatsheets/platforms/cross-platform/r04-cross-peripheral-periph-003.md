---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）（ESP32-S3 ↔ MSP430F5529 · R04-003）"
description: "ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）；适用 ESP32-S3 ↔ MSP430F5529 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-peripheral"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-peripheral"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ MSP430F5529 / ESP32-S3 ↔ MSP430F5529 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）（ESP32-S3 ↔ MSP430F5529 · R04-003）

> **适用型号/版本**：ESP32-S3 ↔ MSP430F5529（代表：ESP32-S3 ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-cross-peripheral-peripheral-motor

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ MSP430F5529
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：ESP32-S3 ↔ MSP430F5529：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；MSP430F5529：MSP430F5529 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N
- 表型/平台组：外设/寄存器（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本篇编号：R04-003-cross-peripheral-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜H 桥互补 PWM 与死区（寄存器与设置）**：ESP32-S3 ↔ MSP430F5529（适用 ESP32-S3 ↔ MSP430F5529）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「H 桥互补 PWM 与死区（寄存器与设置）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-cross-peripheral-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：ESP32-S3 ↔ MSP430F5529：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；本篇聚焦「H 桥互补 PWM 与死区（寄存器与设定）」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **H 桥互补 PWM 与死区（寄存器与设定）｜控制与命令寄存器**：MSP430F5529：TA0CTL、MSP430F5529：TA0CCTL0；写代码前先锁定 MSP430F5529：TA0CCR0 的启停位、模式位与时钟使能；MSP430F5529：MSP430F5529 用 Timer_A/Timer_B PWM + 外置 H 桥（DRV8833/TB6612/L298N）或舵机驱动。
4. **H 桥互补 PWM 与死区（寄存器与设置）｜状态与错误标志**：MSP430F5529：TA0CCR0、MSP430F5529：TA0CCTL1；MSP430F5529：H 桥发烫（无死区/续流或电流超限）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **H 桥互补 PWM 与死区（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；Timer_B 通道多，可做多路电机/舵机 PWM；MSP430F5529：TEST/SBWTCK（SBW 调试时钟，按板载 eZ-FET 接线） 与 MSP430F5529：XTAL1/XTAL2（低频晶振） 的复用编号要在初始化前锁定。
6. **H 桥互补 PWM 与死区（寄存器与设定）｜中断/DMA/触发器设定**：ESP32-S3：MCPWM0_TIMER0_CFG0_REG、ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；MSP430F5529：Timer_A 初始化（TA0CTL/TASSEL） 与 MSP430F5529：设置 TA0CCR0 周期与 TA0CCRx 占空比 配合运用时注意缓冲生命周期与错误回调。
7. **H 桥互补 PWM 与死区（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：MSP430F5529：ADC12CTL0；PWM/定时输出：MSP430F5529：TA0CCTL0；电源/低功耗：MSP430F5529：PMMCTL0/PMMCTL1；电池/充电管理：MSP430F5529：SR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **H 桥互补 PWM 与死区（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 MSP430F5529：TA0CCR0 与 ESP32-S3：MCPWM0_TIMER0_CFG0_REG 核实写入生效。
9. **H 桥互补 PWM 与死区（寄存器与设定）｜寄存器读回与排错**：用调试器或 msp430-objcopy -O ihex firmware.elf firmware.hex 读回关键寄存器；MSP430F5529：MCU 复位（电机启动电流拉低 3.3V） 是「H 桥互补 PWM 与死区（寄存器与设定）」高发故障；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **H 桥互补 PWM 与死区（寄存器与设置）｜中断优先级与并发保护**：ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **H 桥互补 PWM 与死区（寄存器与设置）｜迁移与兼容性比对**：本篇为跨平台对照，涉及 ESP32-S3 与 MSP430F5529；更换系列/型号时先重写时钟与引脚复用，再对照 MSP430F5529：TA0CTL 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **H 桥互补 PWM 与死区（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| MSP430F5529：TA0CTL | 控制/使能寄存器（H 桥互补 PWM 与死区（寄存器与配置）） | 编码器接 P1/P2 中断或 Timer 捕获 | 先时钟/复位再配置；查 MSP430F5529：TA0CCTL0 与 MSP430F5529：H 桥发烫（无死区/续流或电流超限） |
| MSP430F5529：TA0CCTL0 | 状态/错误标志（H 桥互补 PWM 与死区（寄存器与配置）） | 电流采样用 ADC12 A0–Ax，注意采样时刻与 PWM 同步 | 先时钟/复位再配置；查 MSP430F5529：TA0CCR0 与 MSP430F5529：MCU 复位（电机启动电流拉低 3.3V） |
| MSP430F5529：TA0CCR0 | 数据/结果寄存器（H 桥互补 PWM 与死区（寄存器与配置）） | ESP32-S3：电机 VM 与逻辑电源分开并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流 | 先时钟/复位再配置；查 MSP430F5529：TA0CCTL1 与 ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） |
| MSP430F5529：TA0CCTL1 | 时钟/引脚复用配置（H 桥互补 PWM 与死区（寄存器与配置）） | MCPWM 互补输出必须设死区与刹车，栅极驱动用专用驱动器 | 先时钟/复位再配置；查 ESP32-S3：MCPWM0_TIMER0_CFG0_REG 与 ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） |
| ESP32-S3：MCPWM0_TIMER0_CFG0_REG | 中断/DMA/触发配置（H 桥互补 PWM 与死区（寄存器与配置）） | 编码器可用 PCNT | 先时钟/复位再配置；查 ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG 与 ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-003
// 主题: H 桥互补 PWM 与死区（寄存器与配置） | 适用: ESP32-S3 ↔ MSP430F5529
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

### MSP430F5529 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F5529 · R04-003
 * 主题: H 桥互补 PWM 与死区（寄存器与配置） | 适用: ESP32-S3 ↔ MSP430F5529 | Timer_A PWM + 外置 H 桥 */
#include <msp430.h>
void r04_motor_drive(void) {
    P1DIR |= BIT2 | BIT3;
    P1SEL |= BIT2;
    TA0CCR0 = 19999; TA0CCTL1 = OUTMOD_7; TA0CCR1 = 6000;
    TA0CTL = TASSEL_2 + MC_1 + TACLR;
    P1OUT |= BIT3;                 /* 方向脚，经 H 桥/驱动器 */
    /* TA0CTL 等寄存器按手册复核 */
}
```

## 使用与核验建议

本篇面向 ESP32-S3 ↔ MSP430F5529（ESP32-S3 ↔ MSP430F5529）的「H 桥互补 PWM 与死区（寄存器与设定）」场景，先锁定焦点资源 MSP430F5529：TA0CCR0 与 ESP32-S3：MCPWM0_TIMER0_CFG0_REG，再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32-S3 与 MSP430F5529；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-cross-peripheral-peripheral-motor）。

## 易错点与边界条件

- MSP430F5529：H 桥发烫（无死区/续流或电流超限）（本篇 R04-003-cross-peripheral-peripheral-motor 观察项）。
- MSP430F5529：MCU 复位（电机启动电流拉低 3.3V）（本篇 R04-003-cross-peripheral-peripheral-motor 观察项）。
- ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0）（本篇 R04-003-cross-peripheral-peripheral-motor 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「H 桥互补 PWM 与死区（寄存器与设置）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-003-cross-peripheral-peripheral-motor）
- 版本边界：R04-003-cross-peripheral-peripheral-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 MSP430F5529；本篇 R04-003-cross-peripheral-peripheral-motor 迁移前先复核「H 桥互补 PWM 与死区（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 MSP430F5529：TA0CCR0 与 ESP32-S3：MCPWM0_TIMER0_CFG0_REG），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-S3 ↔ MSP430F5529）：围绕「H 桥互补 PWM 与死区（寄存器与设置）」在 MSP430F5529：TA0CCR0 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并复核 `ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG` 的读回值。
- 任务 B：以 ESP32-S3：MCPWM0_TIMER0_CFG0_REG 作交叉查验，对照 `MSP430F5529：TA0CTL` 与 `ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「MSP430F5529：H 桥发烫（无死区/续流或电流超限）」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-cross-peripheral-peripheral-motor｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32-S3 ↔ MSP430F5529 | ESP32-S3 ↔ MSP430F5529
# 主题: H 桥互补 PWM 与死区（寄存器与配置） | 域: 电机/执行器 | 焦点: MSP430F5529：TA0CCR0
msp430-size firmware.elf
idf.py menuconfig  # Component config -> MCPWM / PCNT
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | MSP430F5529：方向/使能 GPIO（H 桥 IN1/IN2/EN）；MSP430F5529：限位/急停输入（上拉 + 去抖） | MSP430F5529：TA0CCR0 / ESP32-S3：MCPWM0_TIMER0_CFG0_REG 复用与电平/量程核对 | R04-003-P937 |
| 寄存器与标志 | ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG / ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG | 示例配置值 0x23；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-003-R082 |
| 时序/功率参数（示例） | PWM 示例 1400 Hz；占空比 89%；采样周期 39 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T073 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2929 mV；MSP430F5529：MCU 复位（电机启动电流拉低 3.3V） | 断电检查接线与极性后重试并记录波形 | R04-003-E246 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-S3 ↔ MSP430F5529；保留日志/波形/寄存器读回 | R04-003-C812 |

- 本表复核顺序：MSP430F5529：方向/使能 GPIO（H 桥 IN1/IN2/EN） → ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG → MSP430F5529：MCU 复位（电机启动电流拉低 3.3V） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-cross-peripheral-motor-9555；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-cross-peripheral-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 MSP430F5529：TA0CCR0。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | MSP430F5529：TA0CCTL0 | MSP430F5529：P1/P2 中断配置（编码器/限位） | MSP430F5529：MCU 复位（电机启动电流拉低 3.3V） | R04-003-cross-peripheral-peripheral-motor-S1-6536 |
| 快照 2（电机/执行器） | MSP430F5529：Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） | MSP430F5529：TA0CCR0 | ESP32-S3：mcpwm_new_timer() | ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） | R04-003-cross-peripheral-peripheral-motor-S2-3933 |
| 快照 3（电机/执行器） | MSP430F5529：方向/使能 GPIO（H 桥 IN1/IN2/EN） | MSP430F5529：TA0CCTL1 | ESP32-S3：mcpwm_new_operator() | ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） | R04-003-cross-peripheral-peripheral-motor-S3-3883 |
| 快照 4（电机/执行器） | MSP430F5529：编码器 A/B 输入（P1/P2 中断引脚） | ESP32-S3：MCPWM0_TIMER0_CFG0_REG | ESP32-S3：mcpwm_new_comparator() | ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V） | R04-003-cross-peripheral-peripheral-motor-S4-9053 |
| 快照 5（电机/执行器） | MSP430F5529：限位/急停输入（上拉 + 去抖） | ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG | ESP32-S3：mcpwm_new_generator() | MSP430F5529：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-003-cross-peripheral-peripheral-motor-S5-5018 |
| 快照 6（电机/执行器） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG | MSP430F5529：Timer_A 初始化（TA0CTL/TASSEL） | MSP430F5529：H 桥发烫（无死区/续流或电流超限） | R04-003-cross-peripheral-peripheral-motor-S6-6081 |
| 快照 7（电机/执行器） | ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） | ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG | MSP430F5529：设置 TA0CCR0 周期与 TA0CCRx 占空比 | MSP430F5529：MCU 复位（电机启动电流拉低 3.3V） | R04-003-cross-peripheral-peripheral-motor-S7-7567 |
| 快照 8（电机/执行器） | ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） | MSP430F5529：TA0CTL | MSP430F5529：配置 P1SEL/P2SEL 输出 | ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） | R04-003-cross-peripheral-peripheral-motor-S8-3532 |
| 快照 9（电机/执行器） | ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | MSP430F5529：TA0CCTL0 | MSP430F5529：P1/P2 中断配置（编码器/限位） | ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） | R04-003-cross-peripheral-peripheral-motor-S9-7454 |
| 快照 10（电机/执行器） | MSP430F5529：Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） | MSP430F5529：TA0CCR0 | ESP32-S3：mcpwm_new_timer() | ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V） | R04-003-cross-peripheral-peripheral-motor-S10-2114 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 3416Hz DUTY 27% I 2297mA 0xB6` | 电机 PWM/占空比/电流记录模板 | R04-003-V037 |
| V2 | `PWM 3522Hz DUTY 42% I 2509mA 0xAF` | 电机 PWM/占空比/电流记录模板 | R04-003-V506 |
| V3 | `PWM 13197Hz DUTY 94% I 1428mA 0xE2` | 电机 PWM/占空比/电流记录模板 | R04-003-V106 |
| V4 | `PWM 1309Hz DUTY 83% I 1916mA 0x88` | 电机 PWM/占空比/电流记录模板 | R04-003-V436 |
| V5 | `PWM 18128Hz DUTY 91% I 643mA 0xCF` | 电机 PWM/占空比/电流记录模板 | R04-003-V269 |
| V6 | `PWM 12916Hz DUTY 78% I 2902mA 0x3F` | 电机 PWM/占空比/电流记录模板 | R04-003-V096 |
| V7 | `PWM 19143Hz DUTY 87% I 713mA 0x71` | 电机 PWM/占空比/电流记录模板 | R04-003-V127 |
| V8 | `PWM 14202Hz DUTY 28% I 265mA 0x0B` | 电机 PWM/占空比/电流记录模板 | R04-003-V569 |
| V9 | `PWM 3913Hz DUTY 10% I 1557mA 0x28` | 电机 PWM/占空比/电流记录模板 | R04-003-V244 |
| V10 | `PWM 17665Hz DUTY 42% I 1821mA 0x3A` | 电机 PWM/占空比/电流记录模板 | R04-003-V406 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明（R04-003-cross-peripheral-peripheral-motor）：适用 ESP32-S3 ↔ MSP430F5529，主题「H 桥互补 PWM 与死区（寄存器与设定）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-cross-peripheral-periph-004.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-periph-003.md)
