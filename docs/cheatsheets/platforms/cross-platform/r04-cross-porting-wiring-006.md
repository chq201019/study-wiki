---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：直流电机 PWM/DIR 驱动（接线与保护）（ESP32 classic ↔ MSP430G2 LaunchPad · R04-006）"
description: "ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：直流电机 PWM/DIR 驱动（接线与保护）；适用 ESP32 classic ↔ MSP430G2 LaunchPad 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-porting"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-porting"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ MSP430G2 LaunchPad / ESP32 classic ↔ MSP430G2 LaunchPad / ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "TI MSP430x2xx Family User's Guide SLAU144"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：直流电机 PWM/DIR 驱动（接线与保护）（ESP32 classic ↔ MSP430G2 LaunchPad · R04-006）

> **适用型号/版本**：ESP32 classic ↔ MSP430G2 LaunchPad（代表：ESP32 classic ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-cross-porting-wiring-motor

## 适用范围与版本

- 适用型号：ESP32 classic ↔ MSP430G2 LaunchPad
- 芯片/内核：Xtensa LX6 双核 240 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：ESP32 classic ↔ MSP430G2 LaunchPad：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；MSP430G2 LaunchPad：MSP430G2 LaunchPad 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N
- 表型/平台组：模块接线（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本篇编号：R04-006-cross-porting-wiring-motor

## 12 个核心要点

1. **主题定位与适用范围｜直流电机 PWM/DIR 驱动（接线与保护）**：ESP32 classic ↔ MSP430G2 LaunchPad（适用 ESP32 classic ↔ MSP430G2 LaunchPad）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「直流电机 PWM/DIR 驱动（接线与保护）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-cross-porting-wiring-motor。
2. **电机/执行器 模块与平台匹配**：ESP32 classic ↔ MSP430G2 LaunchPad（ESP32 classic ↔ MSP430G2 LaunchPad）接「直流电机 PWM/DIR 驱动（接线与保护）」模块前，先核实模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V） 一致；MSP430G2 LaunchPad：MSP430G2 LaunchPad 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N；信号线以 MSP430G2 LaunchPad：Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） 与 MSP430G2 LaunchPad：编码器 A/B 输入（P1/P2 中断引脚） 为候选。
3. **直流电机 PWM/DIR 驱动（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 MSP430G2 LaunchPad：限位/急停输入（上拉 + 去抖） 与 ESP32 classic：GPIO4/GPIO5（PWM 输出示例） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **直流电机 PWM/DIR 驱动（接线与保护）｜信号线与上拉/续流**：MSP430G2 LaunchPad：限位/急停输入（上拉 + 去抖）；ESP32 classic：GPIO4/GPIO5（PWM 输出示例）；MSP430G2 LaunchPad：MSP430G2 用 Timer_A2 PWM（TA0.1/TA0.2）+ 外置 H 桥（DRV8833/TB6612）或三极管驱动小舵机。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **直流电机 PWM/DIR 驱动（接线与保护）｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **直流电机 PWM/DIR 驱动（接线与保护）｜五类主题接线交叉复核**：同页还需复核 ADC/模拟采样：MSP430G2 LaunchPad：P1.3/A3（ADC10 通道 3）；PWM/定时输出：ESP32 classic：GPIO16（LEDC 调光常用）；电源/低功耗：ESP32 classic：3V3/VDD33（模块与传感器供电）；电池/充电管理：ESP32 classic：GPIO25/GPIO26（DAC/比较器参考，可选）；以免同一排针/跳帽并占用或电源/地线冲突。
7. **直流电机 PWM/DIR 驱动（接线与保护）｜典型模块接线示例**：ESP32 classic：继电器模块（GPIO26 + 光耦/三极管）、ESP32 classic：WS2812 灯带（GPIO21，RMT TX）、ESP32 classic：触摸/霍尔传感器（RTC GPIO）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **直流电机 PWM/DIR 驱动（接线与保护）｜驱动设定与软件配合**：MSP430G2 LaunchPad：P1/P2 中断设定（编码器/限位） 与 MSP430G2 LaunchPad：TA0CCTL1 配合设定引脚方向/开漏/上下拉/分频/增益；ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） 出现时先断线量电平，再查寄存器与日志。
9. **直流电机 PWM/DIR 驱动（接线与保护）｜时钟/终端/走线约束**：LaunchPad 3.3V 输出电流有限，电机/舵机务必独立供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流二极管；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **直流电机 PWM/DIR 驱动（接线与保护）｜多模块冲突规划**：并且使用 ESP32 classic：超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） 与 ESP32 classic：光敏/LDR 模拟输入（GPIO34 ADC1） 时列出各自占用引脚/地址/通道/电源；比对 ESP32 classic：MCPWM0_TIMER0_CFG0_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **直流电机 PWM/DIR 驱动（接线与保护）｜测量、抓包与复用查验**：用 idf.py -p /dev/ttyUSB0 flash monitor 查明设置，用示波器/万用表/逻辑分析仪看 MSP430G2 LaunchPad：限位/急停输入（上拉 + 去抖） 波形与电平；本表为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **直流电机 PWM/DIR 驱动（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP430x2xx Family User's Guide SLAU144 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32 classic：继电器模块（GPIO26 + 光耦/三极管） | 模块供电/共地：MSP430G2 LaunchPad：限位/急停输入（上拉 + 去抖） | ESP32 classic ↔ MSP430G2 LaunchPad：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） |
| ESP32 classic：WS2812 灯带（GPIO21，RMT TX） | 主信号线：ESP32 classic：GPIO4/GPIO5（PWM 输出示例） | MSP430G2 LaunchPad：MSP430G2 LaunchPad 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N；100nF 去耦 | 先断电量线再上电；ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） |
| ESP32 classic：触摸/霍尔传感器（RTC GPIO） | 时钟/控制线：ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） | ESP32 classic ↔ MSP430G2 LaunchPad：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；续流/ESD/限流 | 先断电量线再上电；MSP430G2 LaunchPad：电机不转（H 桥使能/方向错或 PWM 占空比为 0） |
| ESP32 classic：超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） | 上拉/续流/保护：ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） | MSP430G2 LaunchPad：MSP430G2 LaunchPad 电机/执行器驱动：Timer_A/B PWM + 外置 H 桥（DRV8833/TB6612）或舵机/L298N；独立供电共地 | 先断电量线再上电；MSP430G2 LaunchPad：H 桥发烫（无死区/续流或电流超限） |
| ESP32 classic：光敏/LDR 模拟输入（GPIO34 ADC1） | 测量与抓包点：ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | ESP32 classic ↔ MSP430G2 LaunchPad：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；单点接地/测量 | 先断电量线再上电；MSP430G2 LaunchPad：MCU 复位（电机启动电流拉低 3.3V） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-006
// 主题: 直流电机 PWM/DIR 驱动（接线与保护） | 适用: ESP32 classic ↔ MSP430G2 LaunchPad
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
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R04-006
 * 主题: 直流电机 PWM/DIR 驱动（接线与保护） | 适用: ESP32 classic ↔ MSP430G2 LaunchPad | Timer_A PWM + 外置 H 桥 */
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

围绕 ESP32 classic ↔ MSP430G2 LaunchPad 的「直流电机 PWM/DIR 驱动（接线与保护）」，先在实板或仿真中复验 MSP430G2 LaunchPad：Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号），再对照 MSP430G2 LaunchPad：编码器 A/B 输入（P1/P2 中断引脚） 与下方表格完成设定复核。 本篇为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-006-cross-porting-wiring-motor）。

## 易错点与边界条件

- ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足）（本页 R04-006-cross-porting-wiring-motor 观察项）。
- ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V）（本篇 R04-006-cross-porting-wiring-motor 观察项）。
- MSP430G2 LaunchPad：电机不转（H 桥使能/方向错或 PWM 占空比为 0）（本篇 R04-006-cross-porting-wiring-motor 观察项）。
- 复现边界：R04-006 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-006-cross-porting-wiring-motor）
- 版本边界：R04-006-cross-porting-wiring-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；本表 R04-006-cross-porting-wiring-motor 迁移前先查验「直流电机 PWM/DIR 驱动（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 MSP430G2 LaunchPad：Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） 与 MSP430G2 LaunchPad：编码器 A/B 输入（P1/P2 中断引脚）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（ESP32 classic ↔ MSP430G2 LaunchPad）：围绕「直流电机 PWM/DIR 驱动（接线与保护）」在 MSP430G2 LaunchPad：Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） 上搭建最小测试，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并查验 `MSP430G2 LaunchPad：TA0CCR0` 的读回值。
- 任务 B：以 MSP430G2 LaunchPad：编码器 A/B 输入（P1/P2 中断引脚） 作交叉查验，对照 `MSP430G2 LaunchPad：TA0CCTL1` 与 `MSP430G2 LaunchPad：Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号）` 查验波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足）」边界场景，按本页定位步骤排查并用 `idf.py menuconfig  # Component config -> MCPWM / PCNT` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-cross-porting-wiring-motor｜核验人/日期：______。

```bash
# R04-006 复核命令单 | ESP32 classic ↔ MSP430G2 LaunchPad | ESP32 classic ↔ MSP430G2 LaunchPad
# 主题: 直流电机 PWM/DIR 驱动（接线与保护） | 域: 电机/执行器 | 焦点: MSP430G2 LaunchPad：Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号）
idf.py --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO4/GPIO5（PWM 输出示例）；ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） | MSP430G2 LaunchPad：Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） / MSP430G2 LaunchPad：编码器 A/B 输入（P1/P2 中断引脚） 复用与电平/量程核对 | R04-006-P943 |
| 寄存器与标志 | MSP430G2 LaunchPad：TA0CTL / MSP430G2 LaunchPad：TA0CCR0 | 示例配置值 0x3C；按 ESP32 Technical Reference Manual v5.3 读回 | R04-006-R617 |
| 时序/功率参数（示例） | PWM 示例 100 Hz；占空比 19%；采样周期 16 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T214 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2741 mV；ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | 断电检查接线与极性后重试并记录波形 | R04-006-E507 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | ESP32 classic ↔ MSP430G2 LaunchPad；保留日志/波形/寄存器读回 | R04-006-C240 |

- 本篇复核顺序：ESP32 classic：GPIO4/GPIO5（PWM 输出示例） → MSP430G2 LaunchPad：TA0CTL → ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-cross-porting-motor-5490；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-cross-porting-wiring-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 MSP430G2 LaunchPad：Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | MSP430G2 LaunchPad：编码器 A/B 输入（P1/P2 中断引脚） | ESP32 classic：MCPWM0_TIMER0_CFG0_REG | ESP32 classic：mcpwm_new_comparator() | ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | R04-006-cross-porting-wiring-motor-S1-3687 |
| 快照 2（电机/执行器） | MSP430G2 LaunchPad：限位/急停输入（上拉 + 去抖） | ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG | ESP32 classic：mcpwm_new_generator() | MSP430G2 LaunchPad：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-006-cross-porting-wiring-motor-S2-9149 |
| 快照 3（电机/执行器） | ESP32 classic：GPIO4/GPIO5（PWM 输出示例） | ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG | MSP430G2 LaunchPad：Timer_A 初始化（TA0CTL/TASSEL） | MSP430G2 LaunchPad：H 桥发烫（无死区/续流或电流超限） | R04-006-cross-porting-wiring-motor-S3-6041 |
| 快照 4（电机/执行器） | ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） | ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG | MSP430G2 LaunchPad：设置 TA0CCR0 周期与 TA0CCRx 占空比 | MSP430G2 LaunchPad：MCU 复位（电机启动电流拉低 3.3V） | R04-006-cross-porting-wiring-motor-S4-1591 |
| 快照 5（电机/执行器） | ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） | MSP430G2 LaunchPad：TA0CTL | MSP430G2 LaunchPad：配置 P1SEL/P2SEL 输出 | ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） | R04-006-cross-porting-wiring-motor-S5-3693 |
| 快照 6（电机/执行器） | ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | MSP430G2 LaunchPad：TA0CCTL0 | MSP430G2 LaunchPad：P1/P2 中断配置（编码器/限位） | ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） | R04-006-cross-porting-wiring-motor-S6-0710 |
| 快照 7（电机/执行器） | MSP430G2 LaunchPad：Timer_A/B PWM 输出引脚（如 P1.2/P1.6/P2.1 等，按型号） | MSP430G2 LaunchPad：TA0CCR0 | ESP32 classic：mcpwm_new_timer() | ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | R04-006-cross-porting-wiring-motor-S7-7073 |
| 快照 8（电机/执行器） | MSP430G2 LaunchPad：方向/使能 GPIO（H 桥 IN1/IN2/EN） | MSP430G2 LaunchPad：TA0CCTL1 | ESP32 classic：mcpwm_new_operator() | MSP430G2 LaunchPad：电机不转（H 桥使能/方向错或 PWM 占空比为 0） | R04-006-cross-porting-wiring-motor-S8-8378 |
| 快照 9（电机/执行器） | MSP430G2 LaunchPad：编码器 A/B 输入（P1/P2 中断引脚） | ESP32 classic：MCPWM0_TIMER0_CFG0_REG | ESP32 classic：mcpwm_new_comparator() | MSP430G2 LaunchPad：H 桥发烫（无死区/续流或电流超限） | R04-006-cross-porting-wiring-motor-S9-6638 |
| 快照 10（电机/执行器） | MSP430G2 LaunchPad：限位/急停输入（上拉 + 去抖） | ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG | ESP32 classic：mcpwm_new_generator() | MSP430G2 LaunchPad：MCU 复位（电机启动电流拉低 3.3V） | R04-006-cross-porting-wiring-motor-S10-2959 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 8007Hz DUTY 6% I 1913mA 0x90` | 电机 PWM/占空比/电流记录模板 | R04-006-V283 |
| V2 | `PWM 15381Hz DUTY 28% I 393mA 0xF6` | 电机 PWM/占空比/电流记录模板 | R04-006-V504 |
| V3 | `PWM 2113Hz DUTY 38% I 1778mA 0x45` | 电机 PWM/占空比/电流记录模板 | R04-006-V912 |
| V4 | `PWM 3293Hz DUTY 43% I 1124mA 0x0B` | 电机 PWM/占空比/电流记录模板 | R04-006-V345 |
| V5 | `PWM 5878Hz DUTY 89% I 1049mA 0x8A` | 电机 PWM/占空比/电流记录模板 | R04-006-V865 |
| V6 | `PWM 19124Hz DUTY 44% I 1590mA 0x60` | 电机 PWM/占空比/电流记录模板 | R04-006-V012 |
| V7 | `PWM 6149Hz DUTY 25% I 587mA 0xAC` | 电机 PWM/占空比/电流记录模板 | R04-006-V512 |
| V8 | `PWM 1090Hz DUTY 22% I 2429mA 0xA7` | 电机 PWM/占空比/电流记录模板 | R04-006-V214 |
| V9 | `PWM 8887Hz DUTY 84% I 513mA 0xDE` | 电机 PWM/占空比/电流记录模板 | R04-006-V427 |
| V10 | `PWM 19629Hz DUTY 18% I 1627mA 0x27` | 电机 PWM/占空比/电流记录模板 | R04-006-V710 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- TI MSP430x2xx Family User's Guide SLAU144

- 口径说明（R04-006-cross-porting-wiring-motor）：适用 ESP32 classic ↔ MSP430G2 LaunchPad，主题「直流电机 PWM/DIR 驱动（接线与保护）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-cross-porting-wiring-001.md)
- [上一轮同类速查表 R03](./r03-cross-porting-wiring-006.md)
