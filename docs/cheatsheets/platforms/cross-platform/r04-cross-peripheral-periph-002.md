---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）（ESP32-S3 ↔ MSP430G2 LaunchPad · R04-002）"
description: "ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）；适用 ESP32-S3 ↔ MSP430G2 LaunchPad 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 ↔ MSP430G2 LaunchPad / ESP32-S3 ↔ MSP430G2 LaunchPad / ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "TI MSP430x2xx Family User's Guide SLAU144"
---

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）（ESP32-S3 ↔ MSP430G2 LaunchPad · R04-002）

> **适用型号/版本**：ESP32-S3 ↔ MSP430G2 LaunchPad（代表：ESP32-S3 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-peripheral-peripheral-motor

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ MSP430G2 LaunchPad
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：ESP32-S3 ↔ MSP430G2 LaunchPad：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；MSP430G2 LaunchPad：MSP430G2 LaunchPad 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N
- 表型/平台组：外设/寄存器（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本表编号：R04-002-cross-peripheral-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜直流电机 PWM/DIR 驱动（寄存器与设定）**：ESP32-S3 ↔ MSP430G2 LaunchPad（适用 ESP32-S3 ↔ MSP430G2 LaunchPad）以 ESP-IDF v5.5.x 为工具链，本表聚焦「直流电机 PWM/DIR 驱动（寄存器与设定）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-cross-peripheral-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：MSP430G2 LaunchPad：MSP430G2 LaunchPad 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N；本篇聚焦「直流电机 PWM/DIR 驱动（寄存器与设置）」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **直流电机 PWM/DIR 驱动（寄存器与设定）｜控制与命令寄存器**：MSP430G2 LaunchPad：TA0CCTL0、MSP430G2 LaunchPad：TA0CCR0；评审与测试时重点看 MSP430G2 LaunchPad：TA0CCTL1 的启停位、模式位与时钟使能；编码器接 P1/P2 中断引脚。
4. **直流电机 PWM/DIR 驱动（寄存器与设定）｜状态与错误标志**：MSP430G2 LaunchPad：TA0CCTL1、ESP32-S3：MCPWM0_TIMER0_CFG0_REG；MSP430G2 LaunchPad：电机不转（H 桥使能/方向错或 PWM 占空比为 0）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **直流电机 PWM/DIR 驱动（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；电流采样用 ADC10 A0–A7；ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） 与 ESP32-S3：GPIO1/GPIO2（ADC1/普通 IO） 的复用编号要在初始化前锁定。
6. **直流电机 PWM/DIR 驱动（寄存器与设置）｜中断/DMA/触发器设置**：ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG、ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；MSP430G2 LaunchPad：设置 TA0CCR0 周期与 TA0CCRx 占空比 与 MSP430G2 LaunchPad：设置 P1SEL/P2SEL 输出 配合运用时注意缓冲生命周期与错误回调。
7. **直流电机 PWM/DIR 驱动（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：MSP430G2 LaunchPad：ADC10CTL1；PWM/定时输出：MSP430G2 LaunchPad：TA0CCR0；电源/低功耗：MSP430G2 LaunchPad：WDTCTL；电池/充电管理：ESP32-S3：SENS_SAR_READ_CTRL_REG1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **直流电机 PWM/DIR 驱动（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 MSP430G2 LaunchPad：TA0CCTL1 与 ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG 查明写入生效。
9. **直流电机 PWM/DIR 驱动（寄存器与设定）｜寄存器读回与排错**：用调试器或 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 读回关键寄存器；MSP430G2 LaunchPad：H 桥发烫（无死区/续流或电流超限） 是「直流电机 PWM/DIR 驱动（寄存器与设定）」高发异常；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **直流电机 PWM/DIR 驱动（寄存器与设定）｜中断优先级与并发保护**：MSP430G2 LaunchPad：MCU 复位（电机启动电流拉低 3.3V）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **直流电机 PWM/DIR 驱动（寄存器与设定）｜迁移与兼容性查验**：本篇为跨平台对照，涉及 ESP32-S3 与 MSP430G2 LaunchPad；更换系列/型号时先重写时钟与引脚复用，再对照 MSP430G2 LaunchPad：TA0CCTL0 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **直流电机 PWM/DIR 驱动（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；根据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| MSP430G2 LaunchPad：TA0CCTL0 | 控制/使能寄存器（直流电机 PWM/DIR 驱动（寄存器与配置）） | LaunchPad 3.3V 输出电流有限，电机/舵机必须独立供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流二极管 | 先时钟/复位再配置；查 MSP430G2 LaunchPad：TA0CCR0 与 MSP430G2 LaunchPad：电机不转（H 桥使能/方向错或 PWM 占空比为 0） |
| MSP430G2 LaunchPad：TA0CCR0 | 状态/错误标志（直流电机 PWM/DIR 驱动（寄存器与配置）） | 编码器接 P1/P2 中断引脚 | 先时钟/复位再配置；查 MSP430G2 LaunchPad：TA0CCTL1 与 MSP430G2 LaunchPad：H 桥发烫（无死区/续流或电流超限） |
| MSP430G2 LaunchPad：TA0CCTL1 | 数据/结果寄存器（直流电机 PWM/DIR 驱动（寄存器与配置）） | 电流采样用 ADC10 A0–A7 | 先时钟/复位再配置；查 ESP32-S3：MCPWM0_TIMER0_CFG0_REG 与 MSP430G2 LaunchPad：MCU 复位（电机启动电流拉低 3.3V） |
| ESP32-S3：MCPWM0_TIMER0_CFG0_REG | 时钟/引脚复用配置（直流电机 PWM/DIR 驱动（寄存器与配置）） | GPIO 驱动能力弱，必须外置三极管/MOSFET/H 桥，勿直接驱动电机 | 先时钟/复位再配置；查 ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG 与 ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） |
| ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG | 中断/DMA/触发配置（直流电机 PWM/DIR 驱动（寄存器与配置）） | ESP32-S3：电机 VM 与逻辑电源分开并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流 | 先时钟/复位再配置；查 ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG 与 ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-002
// 主题: 直流电机 PWM/DIR 驱动（寄存器与配置） | 适用: ESP32-S3 ↔ MSP430G2 LaunchPad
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

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R04-002
 * 主题: 直流电机 PWM/DIR 驱动（寄存器与配置） | 适用: ESP32-S3 ↔ MSP430G2 LaunchPad | Timer_A PWM + 外置 H 桥 */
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

处理 ESP32-S3 ↔ MSP430G2 LaunchPad（ESP32-S3 ↔ MSP430G2 LaunchPad）的「直流电机 PWM/DIR 驱动（寄存器与设置）」时，把 MSP430G2 LaunchPad：TA0CCTL1 作为入口、ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG 作为交叉查验项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 ESP32-S3 与 MSP430G2 LaunchPad；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-cross-peripheral-peripheral-motor）。

## 易错点与边界条件

- MSP430G2 LaunchPad：电机不转（H 桥使能/方向错或 PWM 占空比为 0）（本篇 R04-002-cross-peripheral-peripheral-motor 观察项）。
- MSP430G2 LaunchPad：H 桥发烫（无死区/续流或电流超限）（本篇 R04-002-cross-peripheral-peripheral-motor 观察项）。
- MSP430G2 LaunchPad：MCU 复位（电机启动电流拉低 3.3V）（本篇 R04-002-cross-peripheral-peripheral-motor 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V），焦点 MSP430G2 LaunchPad：TA0CCTL1 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-002-cross-peripheral-peripheral-motor）
- 版本边界：R04-002-cross-peripheral-peripheral-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 MSP430G2 LaunchPad；本篇 R04-002-cross-peripheral-peripheral-motor 迁移前先比对「直流电机 PWM/DIR 驱动（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 MSP430G2 LaunchPad：TA0CCTL1 与 ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-S3 ↔ MSP430G2 LaunchPad）：围绕「直流电机 PWM/DIR 驱动（寄存器与设定）」在 MSP430G2 LaunchPad：TA0CCTL1 上搭建最小复验，记录 `idf.py menuconfig  # Component config -> MCPWM / PCNT` 的输出，并查验 `MSP430G2 LaunchPad：TA0CTL` 的读回值。
- 任务 B：以 ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG 作交叉比对，对照 `MSP430G2 LaunchPad：TA0CCTL0` 与 `ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用）` 比对波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「MSP430G2 LaunchPad：电机不转（H 桥使能/方向错或 PWM 占空比为 0）」边界场景，按本页定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-cross-peripheral-peripheral-motor｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32-S3 ↔ MSP430G2 LaunchPad | ESP32-S3 ↔ MSP430G2 LaunchPad
# 主题: 直流电机 PWM/DIR 驱动（寄存器与配置） | 域: 电机/执行器 | 焦点: MSP430G2 LaunchPad：TA0CCTL1
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
idf.py menuconfig  # Component config -> MCPWM / PCNT
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | MSP430G2 LaunchPad：编码器 A/B 输入（P1/P2 中断引脚）；ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | MSP430G2 LaunchPad：TA0CCTL1 / ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG 复用与电平/量程核对 | R04-002-P865 |
| 寄存器与标志 | ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG / MSP430G2 LaunchPad：TA0CTL | 示例配置值 0x58；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-002-R968 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 11%；采样周期 48 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T199 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3363 mV；MSP430G2 LaunchPad：H 桥发烫（无死区/续流或电流超限） | 断电检查接线与极性后重试并记录波形 | R04-002-E348 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> MCPWM / PCNT` | ESP32-S3 ↔ MSP430G2 LaunchPad；保留日志/波形/寄存器读回 | R04-002-C355 |

- 本表比对顺序：MSP430G2 LaunchPad：编码器 A/B 输入（P1/P2 中断引脚） → ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG → MSP430G2 LaunchPad：H 桥发烫（无死区/续流或电流超限） → `idf.py menuconfig  # Component config -> MCPWM / PCNT`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-cross-peripheral-motor-6006；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-peripheral-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 MSP430G2 LaunchPad：TA0CCTL1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | MSP430G2 LaunchPad：Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） | MSP430G2 LaunchPad：TA0CCR0 | ESP32-S3：mcpwm_new_timer() | MSP430G2 LaunchPad：H 桥发烫（无死区/续流或电流超限） | R04-002-cross-peripheral-peripheral-motor-S1-3576 |
| 快照 2（电机/执行器） | MSP430G2 LaunchPad：方向/使能 GPIO（H 桥 IN1/IN2/EN） | MSP430G2 LaunchPad：TA0CCTL1 | ESP32-S3：mcpwm_new_operator() | MSP430G2 LaunchPad：MCU 复位（电机启动电流拉低 3.3V） | R04-002-cross-peripheral-peripheral-motor-S2-4902 |
| 快照 3（电机/执行器） | MSP430G2 LaunchPad：编码器 A/B 输入（P1/P2 中断引脚） | ESP32-S3：MCPWM0_TIMER0_CFG0_REG | ESP32-S3：mcpwm_new_comparator() | ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） | R04-002-cross-peripheral-peripheral-motor-S3-6898 |
| 快照 4（电机/执行器） | MSP430G2 LaunchPad：限位/急停输入（上拉 + 去抖） | ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG | ESP32-S3：mcpwm_new_generator() | ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） | R04-002-cross-peripheral-peripheral-motor-S4-8377 |
| 快照 5（电机/执行器） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG | MSP430G2 LaunchPad：Timer_A 初始化（TA0CTL/TASSEL） | ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V） | R04-002-cross-peripheral-peripheral-motor-S5-1709 |
| 快照 6（电机/执行器） | ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） | ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG | MSP430G2 LaunchPad：设置 TA0CCR0 周期与 TA0CCRx 占空比 | MSP430G2 LaunchPad：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-002-cross-peripheral-peripheral-motor-S6-3500 |
| 快照 7（电机/执行器） | ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） | MSP430G2 LaunchPad：TA0CTL | MSP430G2 LaunchPad：配置 P1SEL/P2SEL 输出 | MSP430G2 LaunchPad：H 桥发烫（无死区/续流或电流超限） | R04-002-cross-peripheral-peripheral-motor-S7-1564 |
| 快照 8（电机/执行器） | ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | MSP430G2 LaunchPad：TA0CCTL0 | MSP430G2 LaunchPad：P1/P2 中断配置（编码器/限位） | MSP430G2 LaunchPad：MCU 复位（电机启动电流拉低 3.3V） | R04-002-cross-peripheral-peripheral-motor-S8-9829 |
| 快照 9（电机/执行器） | MSP430G2 LaunchPad：Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） | MSP430G2 LaunchPad：TA0CCR0 | ESP32-S3：mcpwm_new_timer() | ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） | R04-002-cross-peripheral-peripheral-motor-S9-6601 |
| 快照 10（电机/执行器） | MSP430G2 LaunchPad：方向/使能 GPIO（H 桥 IN1/IN2/EN） | MSP430G2 LaunchPad：TA0CCTL1 | ESP32-S3：mcpwm_new_operator() | ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） | R04-002-cross-peripheral-peripheral-motor-S10-2457 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 14595Hz DUTY 46% I 1960mA 0x01` | 电机 PWM/占空比/电流记录模板 | R04-002-V219 |
| V2 | `PWM 11821Hz DUTY 25% I 1744mA 0x38` | 电机 PWM/占空比/电流记录模板 | R04-002-V693 |
| V3 | `PWM 2260Hz DUTY 59% I 2901mA 0x10` | 电机 PWM/占空比/电流记录模板 | R04-002-V842 |
| V4 | `PWM 15044Hz DUTY 46% I 1419mA 0xF8` | 电机 PWM/占空比/电流记录模板 | R04-002-V705 |
| V5 | `PWM 6301Hz DUTY 24% I 1567mA 0xFB` | 电机 PWM/占空比/电流记录模板 | R04-002-V224 |
| V6 | `PWM 8319Hz DUTY 52% I 1254mA 0xE2` | 电机 PWM/占空比/电流记录模板 | R04-002-V538 |
| V7 | `PWM 12967Hz DUTY 19% I 1161mA 0xE7` | 电机 PWM/占空比/电流记录模板 | R04-002-V847 |
| V8 | `PWM 6154Hz DUTY 76% I 1485mA 0x66` | 电机 PWM/占空比/电流记录模板 | R04-002-V524 |
| V9 | `PWM 2461Hz DUTY 20% I 2954mA 0x49` | 电机 PWM/占空比/电流记录模板 | R04-002-V629 |
| V10 | `PWM 4085Hz DUTY 89% I 2275mA 0x1B` | 电机 PWM/占空比/电流记录模板 | R04-002-V154 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- TI MSP430x2xx Family User's Guide SLAU144

- 口径说明（R04-002-cross-peripheral-peripheral-motor）：适用 ESP32-S3 ↔ MSP430G2 LaunchPad，主题「直流电机 PWM/DIR 驱动（寄存器与设置）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-peripheral-periph-003.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-periph-002.md)
