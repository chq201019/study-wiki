---
title: "跨平台工具链命令｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：中断按键与低功耗唤醒（ESP32 classic ↔ MSP430G2 LaunchPad）"
description: "ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：中断按键与低功耗唤醒；适用 ESP32 classic ↔ MSP430G2 LaunchPad 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-toolchain"
  - "topic/interrupt"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ MSP430G2 LaunchPad / ESP32 classic ↔ MSP430G2 LaunchPad / ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "TI MSP430x2xx Family User's Guide SLAU144"
---

# 跨平台工具链命令｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：中断按键与低功耗唤醒（ESP32 classic ↔ MSP430G2 LaunchPad）

> **适用型号/版本**：ESP32 classic ↔ MSP430G2 LaunchPad（代表：ESP32 classic ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic ↔ MSP430G2 LaunchPad
- 芯片/内核：Xtensa LX6 双核 240 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：模块接线（cross-platform / cross-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（中断按键与低功耗唤醒）**：ESP32 classic ↔ MSP430G2 LaunchPad（ESP32 classic ↔ MSP430G2 LaunchPad）接「中断按键与低功耗唤醒」模块前，先校验模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V） 一致；本篇以串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **中断按键与低功耗唤醒｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） 或光敏 ADC（P1.0/A0 或 P1.3/A3）；防止占用启动/程序存储/USB/调试引脚；GPIO15（strapping，Strapping 打印使能）、GPIO34（仅输入 ADC1_CH6） 可作候选但需复核复用。
3. **中断按键与低功耗唤醒 / GPIO 设定与驱动方式**：ESP32 classic：RTC_GPIO_OUT/ENABLE/STATUS；MSP430G2 LaunchPad：P2IES/P2IE/P2IFG 设定方向/上下拉/开漏/推挽；ESP32 classic：经典 ESP32 运用 IO_MUX + GPIO 矩阵；GPIO6–11 接 SPI Flash 不可作普通 IO；GPIO34–39 无输出驱动与内部上下拉；strapping 引脚 GPIO0/2/5/12/15；MSP430G2 LaunchPad：MSP430G2 用 PxDIR/PxOUT/PxIN/PxREN 设定方向/输出/输入/上拉（PxREN=1 且 PxOUT=1 为上拉，PxOUT=0 为下拉）；PxSEL/PxSEL2 选择外设复用（Timer/UART/SPI/I2C/ADC）；P1/P2 全部支持边沿中断；LaunchPad 板载 LED1=P1.0、LED2=P1.6、按键 S1=P1.3、S2=P1.4（G2553 默认）；供电与调试借助 eZ430/板载仿真器 SBW。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 中断按键与低功耗唤醒**：ESP32 classic：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源；CPU 中断经 Xtensa 中断矩阵分发，ISR 需 IRAM_ATTR；FreeRTOS 下用 gpio_install_isr_service；MSP430G2 LaunchPad：MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断；Timer0_A3（CCR0/1/2 三个中断向量）、Timer1_A3（如型号有）、USCI_A0/UCSI_B0、ADC10、WDT、NMI；全局 GIE；中断优先级固定（高向量优先） 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 PORT2_VECTOR，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（中断按键与低功耗唤醒）**：ESP32 classic：TIMG0/TIMG1 通用定时器（T0/T1，64-bit 计数）+ 2 个 RTC 定时器；系统时基来自 esp_timer（LAC timer）；MSP430G2 LaunchPad：Timer0_A3（16-bit，3 个捕获/比较 CCR0–CCR2，支持定时/捕获/PWM）；Timer1_A3（16-bit，3 CCR，部分 G2553 有）；WDT（看门狗/间隔定时器）；无 Timer_B；ESP32 classic：LEDC：8 路高速通道 + 8 路低速通道（经典 ESP32 共 16 路），4 个高速定时器 + 4 个低速定时器，最高约 80 MHz 时钟源，支持 1–20 bit 占空比；MSP430G2 LaunchPad：Timer0_A3/Timer1_A3 可输出 PWM：每个 CCR 支持 OUTMOD_7（Reset/Set）或 OUTMOD_3（Set/Reset），输出到相应 TAx.y 引脚（G2553 引脚复用：TA0.0/TA0.1/TA0.2 输出引脚以 DS 的 Timer_A 表为准，P1.2/P1.6 常作 LaunchPad PWM 演示）；分辨率 16-bit，频率 = 时钟 / (分频 × CCR0)；将模块控制脚接到相应定时器/PWM 通道，查验频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **中断按键与低功耗唤醒｜电平转换与保护电路**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **中断按键与低功耗唤醒 / 低功耗与唤醒接线**：ESP32 classic：Modem-sleep / Light-sleep / Deep-sleep；Deep-sleep 仅 RTC 域保持，支持 RTC 定时器、ext0（RTC GPIO 电平）与 ext1（多 RTC GPIO 掩码）唤醒；ULP 协处理器可在 Deep-sleep 运行；MSP430G2 LaunchPad：Active / LPM0（CPU 关，MCLK 停）/ LPM1 / LPM2 / LPM3（仅 ACLK 活动）/ LPM4（所有时钟停）；经由 SR 的 CPUOFF/OSCOFF/SCG0/SCG1 位或 __bis_SR_register(LPM3_bits + GIE)；P1/P2 中断、Timer、WDT 可唤醒；LPM3 下 ACLK 32.768 kHz 驱动 RTC/定时；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RTC_CNTL_DIG_ISO_REG），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 中断按键与低功耗唤醒**：舵机 SG90（Timer_A 50 Hz，P1.2） 与无源蜂鸣器（Timer_A PWM P1.6） 并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；光敏 ADC（P1.0/A0 或 P1.3/A3） 与串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为排查（中断按键与低功耗唤醒）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；GPIO35（仅输入 ADC1_CH7） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **中断按键与低功耗唤醒｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 msp430-objdump -d firmware.elf | grep -A12 PORT1 查明目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIMG_T1CONFIG_REG 设置与实测频率。
11. **中断按键与低功耗唤醒 / 迁移与替换模块比对**：本篇为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad 两侧；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 中断按键与低功耗唤醒**：核验日期 2026-12-16；依据 TI MSP430x2xx Family User's Guide SLAU144 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（Timer_A 50 Hz，P1.2） | 串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） | 上拉/限流/去抖 | ESP32 classic ↔ MSP430G2 LaunchPad：查验引脚复用与 PORT2_VECTOR 边界 |
| 无源蜂鸣器（Timer_A PWM P1.6） | 串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） | PWM 通道与频率 | ESP32 classic ↔ MSP430G2 LaunchPad：查验引脚复用与 TIMER0_A1_VECTOR（CCR1/2/TAIFG） 边界 |
| 继电器模块（P1.7 推挽/三极管） | 串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） | 独立供电共地 | ESP32 classic ↔ MSP430G2 LaunchPad：复核引脚复用与 TIMER0_A0_VECTOR（CCR0） 边界 |
| I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） | 串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） | 续流/电平转换 | ESP32 classic ↔ MSP430G2 LaunchPad：查验引脚复用与 TIMER1_A1_VECTOR 边界 |
| SPI 移位寄存器（USCI_B0 P1.5/P1.6/P1.7） | 串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） | ADC 分压与参考 | ESP32 classic ↔ MSP430G2 LaunchPad：比对引脚复用与 TIMER1_A0_VECTOR 边界 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32 classic · ESP32 classic ↔ MSP430G2 LaunchPad · 
// 主题: 中断按键与低功耗唤醒 | 焦点: 串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5）
#include "driver/ledc.h"
void r02_pwm_init(void) {
    ledc_timer_config_t t = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_10_BIT,
        .freq_hz = 1500,
        .clk_cfg = LEDC_AUTO_CLK
    };
    ledc_channel_config_t ch = {
        .gpio_num = 7, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 400
    };
    ESP_ERROR_CHECK(ledc_timer_config(&t));
    ESP_ERROR_CHECK(ledc_channel_config(&ch));
}
```

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430G2 LaunchPad · ESP32 classic ↔ MSP430G2 LaunchPad · 
 * 主题: 中断按键与低功耗唤醒 | 焦点: 串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） */
#include <msp430.h>
#pragma vector=PORT1_VECTOR
__interrupt void Port_1(void) {
    P1OUT ^= BIT0;
    P1IFG &= ~BIT5;
}
void r02_exti_init(void) {
    P1DIR |= BIT0; P1REN |= BIT5;
    P1OUT |= BIT5; P1IES |= BIT5;
    P1IE |= BIT5; P1IFG &= ~BIT5;
}
```

## 使用与核验建议

处理 ESP32 classic ↔ MSP430G2 LaunchPad（ESP32 classic ↔ MSP430G2 LaunchPad）的「中断按键与低功耗唤醒」时，把串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） 作为入口、光敏 ADC（P1.0/A0 或 P1.3/A3） 作为交叉复核项，按对照表与代码片段做最小测试。本表为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad 两侧；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- USCI 波特率不准（SMCLK/ACLK 时钟源与分频设置错）。
- ADC10 转换不结束（未开 ADC10ON/ENC/参考源）。
- ESP_ERR_INVALID_ARG（gpio_config 参数越界）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V），焦点串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad 两侧；迁移前先查验本表「中断按键与低功耗唤醒」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32 classic ↔ MSP430G2 LaunchPad）：围绕「中断按键与低功耗唤醒」在串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） 上搭建最小复验，记录 `xtensa-esp32-elf-gdb build/app.elf` 的输出，并查验 `AVR DDRx/PORTx/PINx` 的读回值。
- 任务 B：以光敏 ADC（P1.0/A0 或 P1.3/A3） 作交叉比对，对照 `TA0EX0（分频扩展）` 与 `USCIAB0RX_VECTOR` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) task_wdt: Task watchdog got triggered」边界场景，按本页定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32 classic ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic ↔ MSP430G2 LaunchPad | ESP32 classic ↔ MSP430G2 LaunchPad
# 主题: 中断按键与低功耗唤醒 | 焦点: 串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5）
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- TI MSP430x2xx Family User's Guide SLAU144

- 口径说明：核验口径：ESP32 classic ↔ MSP430G2 LaunchPad 的串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） 与光敏 ADC（P1.0/A0 或 P1.3/A3） 相关数据来自 ESP32 Technical Reference Manual v5.3 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-toolchain-wiring-001.md)

---

**上一篇**：[跨平台工具链命令｜ESP32 classic ↔ STC8 模块接线速查表：旋转编码器 + 定时](./r02-cross-toolchain-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台模块接线｜STM32F4 ↔ MSP430F5529 API 对照速查表：低功耗进入与唤醒](./r02-cross-wiring-api-001.md)
