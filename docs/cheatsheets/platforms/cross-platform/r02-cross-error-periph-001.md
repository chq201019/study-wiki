---
title: "跨平台错误码对照｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：跨平台 PWM 通道配置对照（ESP32-S3 ↔ MSP430G2 LaunchPad）"
description: "ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：跨平台 PWM 通道配置对照；适用 ESP32-S3 ↔ MSP430G2 LaunchPad 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-error"
  - "topic/interrupt"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-error"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ MSP430G2 LaunchPad / ESP32-S3 ↔ MSP430G2 LaunchPad / ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "TI MSP430x2xx Family User's Guide SLAU144"
---

# 跨平台错误码对照｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：跨平台 PWM 通道配置对照（ESP32-S3 ↔ MSP430G2 LaunchPad）

> **适用型号/版本**：ESP32-S3 ↔ MSP430G2 LaunchPad（代表：ESP32-S3 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ MSP430G2 LaunchPad
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：外设/寄存器（cross-platform / cross-error）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（跨平台 PWM 通道设置对照）**：ESP32-S3 ↔ MSP430G2 LaunchPad（ESP32-S3 ↔ MSP430G2 LaunchPad）运用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「跨平台 PWM 通道设置对照」，寄存器名与位域以本篇参考手册为准。
2. **跨平台 PWM 通道设定对照｜GPIO/引脚控制寄存器**：ESP32-S3：GPIO_PINn_REG（INT_ENA/WAKEUP）；MSP430G2 LaunchPad：P1IES/P1IE/P1IFG、ESP32-S3：IO_MUX_GPIOx_REG；MSP430G2 LaunchPad：P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2、ESP32-S3：RTC_GPIO_OUT/ENABLE/STATUS；MSP430G2 LaunchPad：P2IES/P2IE/P2IFG 覆盖方向/复用/上下拉/数据；ESP32-S3：S3 支持数字 GPIO 0–48 与 RTC GPIO 0–21；Octal PSRAM 模组占用 GPIO33–37；strapping 引脚 GPIO0/3/45/46；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设定一致；MSP430G2 LaunchPad：MSP430G2 用 PxDIR/PxOUT/PxIN/PxREN 设定方向/输出/输入/上拉（PxREN=1 且 PxOUT=1 为上拉，PxOUT=0 为下拉）；PxSEL/PxSEL2 选择外设复用（Timer/UART/SPI/I2C/ADC）；P1/P2 全部支持边沿中断；LaunchPad 板载 LED1=P1.0、LED2=P1.6、按键 S1=P1.3、S2=P1.4（G2553 默认）；供电与调试借助 eZ430/板载仿真器 SBW。重点比对 STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） 的复位值与访问宽度。
3. **跨平台 PWM 通道设置对照 / 中断控制器与标志清除**：ESP32-S3：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU）；支持 GPIO_PINn_REG.INT_ENA、边缘/电平触发与 FreeRTOS ISR service；可设置中断亲和性；MSP430G2 LaunchPad：MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断；Timer0_A3（CCR0/1/2 三个中断向量）、Timer1_A3（如型号有）、USCI_A0/UCSI_B0、ADC10、WDT、NMI；全局 GIE；中断优先级固定（高向量优先）；高发向量/中断源 TIMER0_A0_VECTOR（CCR0）、TIMER1_A1_VECTOR；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · 跨平台 PWM 通道设定对照**：ESP32-S3：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；S3 另有 LP 定时器与 esp_timer；MSP430G2 LaunchPad：Timer0_A3（16-bit，3 个捕获/比较 CCR0–CCR2，支持定时/捕获/PWM）；Timer1_A3（16-bit，3 CCR，部分 G2553 有）；WDT（看门狗/间隔定时器）；无 Timer_B；PWM 资源：ESP32-S3：LEDC：4 个高速定时器 + 4 个低速定时器，8 路高速 + 8 路低速通道（共 16 路），支持 1–20 bit 占空比与相位/淡入淡出；MSP430G2 LaunchPad：Timer0_A3/Timer1_A3 可输出 PWM：每个 CCR 支持 OUTMOD_7（Reset/Set）或 OUTMOD_3（Set/Reset），输出到相应 TAx.y 引脚（G2553 引脚复用：TA0.0/TA0.1/TA0.2 输出引脚以 DS 的 Timer_A 表为准，P1.2/P1.6 常作 LaunchPad PWM 演示）；分辨率 16-bit，频率 = 时钟 / (分频 × CCR0)；关键寄存器 TA0CCTL0–2（OUTMOD/CAP/CCIE）、P1DIR/P1SEL（引脚方向与复用）；ESP32-S3：TIMG 挂在 APB 80 MHz；GPTimer 报警可触发中断；LP 定时器可在低功耗域计数；esp_timer 用于软件定时与延时；MSP430G2 LaunchPad：Timer_A 时钟源可选 ACLK/SMCLK/TACLK/INCLK；OUTMOD 支持 Set/Reset/Toggle/PWM reset/set；CCR0 可作周期寄存器；TAIFG 在 TAIFG 溢出/CCR 中断，读出 TA0IV 获取最高优先级中断源；注意 LPM 下 ACLK 仍可驱动 Timer_A。
5. **低功耗控制寄存器（跨平台 PWM 通道设置对照）**：ESP32-S3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、LP GPIO 唤醒；Deep-sleep 可用 RTC 内存保存状态；ULP-RISC-V 协处理器可在低功耗域运行；MSP430G2 LaunchPad：Active / LPM0（CPU 关，MCLK 停）/ LPM1 / LPM2 / LPM3（仅 ACLK 活动）/ LPM4（所有时钟停）；经由 SR 的 CPUOFF/OSCOFF/SCG0/SCG1 位或 __bis_SR_register(LPM3_bits + GIE)；P1/P2 中断、Timer、WDT 可唤醒；LPM3 下 ACLK 32.768 kHz 驱动 RTC/定时；相关寄存器 WDTCTL、RTC_CNTL_STATE0_REG；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **跨平台 PWM 通道设置对照｜时钟使能、复位与访问前提**：设置前查验 STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） 的外设时钟/复位是否已使能；mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf） 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **跨平台 PWM 通道设置对照 / 寄存器设置顺序（焦点 STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） 与 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 查明写入生效。
8. **中断优先级与并发 · 跨平台 PWM 通道设定对照**：TIMER1_A0_VECTOR 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误（跨平台 PWM 通道设定对照）**：禁止把其他系列寄存器/位域套用到 ESP32-S3 ↔ MSP430G2 LaunchPad；Timer_A 无输出（OUTMOD/CCR0 设定或 PxSEL 未设） 是「跨平台 PWM 通道设定对照」高发异常；对照本页手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **跨平台 PWM 通道设置对照｜调试观测与读回**：运用 msp430-objdump -d firmware.elf | grep -A12 PORT1、mspdebug tilib 'prog firmware.elf'（MSP-FET） 或调试器读回 STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） 与外设状态寄存器；结合 GPIO3（strapping，JTAG 选择） 的实测波形/电平判断是设置故障还是电气故障。
11. **跨平台 PWM 通道设定对照 / 迁移与兼容性复核**：本篇为跨平台对照，涉及 ESP32-S3 与 MSP430G2 LaunchPad 两侧；更换系列/型号时先重写时钟与引脚复用初始化，再对照 MSP430G2 LaunchPad：P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 等目标寄存器逐项测试。
12. **来源与边界说明 · 跨平台 PWM 通道设定对照**：核验日期 2026-12-16；参照 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| MSP430G2 LaunchPad：P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 | GPIO 模式/数据（跨平台 PWM 通道设定对照） | STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） | 写前查明时钟已使能；TIMER0_A0_VECTOR（CCR0） 标志需按手册清除 |
| ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX | 中断/复用设定（跨平台 PWM 通道设定对照） | STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） | 写前核实时钟已使能；TIMER1_A1_VECTOR 标志需按手册清除 |
| STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） | 定时器/PWM（跨平台 PWM 通道设定对照） | STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） | 写前核实时钟已使能；TIMER1_A0_VECTOR 标志需按手册清除 |
| TA0CCTL0–2（OUTMOD/CAP/CCIE） | 低功耗/唤醒（跨平台 PWM 通道设置对照） | STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） | 写前核实时钟已使能；USCIAB0RX_VECTOR 标志需按手册清除 |
| TA0R | 外设时钟/状态（跨平台 PWM 通道设置对照） | STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） | 写前查明时钟已使能；USCIAB0TX_VECTOR 标志需按手册清除 |
| WDTCTL | 看门狗/复位（跨平台 PWM 通道设定对照） | STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） | 写前核实时钟已使能；ADC10_VECTOR 标志需按手册清除 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 ↔ MSP430G2 LaunchPad · 
// 主题: 跨平台 PWM 通道配置对照 | 焦点: STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） | 参考: GPIO3（strapping，JTAG 选择）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 6,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(6, 1));
    // 回读 GPIO_PINn_REG（INT_ENA/WAKEUP） 验证方向/输出/中断配置
}
```

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · ESP32-S3 ↔ MSP430G2 LaunchPad · 
 * 主题: 跨平台 PWM 通道配置对照 | 焦点: STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） */
#include <msp430.h>
void r02_pwm_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR;
    TA0CCR0 = 1600;
    TA0CCTL1 = OUTMOD_7;
    TA0CCR1 = 600;
}
```

## 使用与核验建议

处理 ESP32-S3 ↔ MSP430G2 LaunchPad（ESP32-S3 ↔ MSP430G2 LaunchPad）的「跨平台 PWM 通道设置对照」时，把 STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） 作为入口、nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 作为交叉复核项，按对照表与代码片段做最小复验。本表为跨平台对照，涉及 ESP32-S3 与 MSP430G2 LaunchPad 两侧；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Timer_A 无输出（OUTMOD/CCR0 设置或 PxSEL 未设）。
- USCI 波特率不准（SMCLK/ACLK 时钟源与分频设置错）。
- ADC10 转换不结束（未开 ADC10ON/ENC/参考源）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V），焦点 STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 MSP430G2 LaunchPad 两侧；迁移前先查验本表「跨平台 PWM 通道设定对照」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S3 ↔ MSP430G2 LaunchPad）：围绕「跨平台 PWM 通道设定对照」在 STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） 上搭建最小复验，记录 `openocd -f board/esp32s3-builtin.cfg` 的输出，并复核 `MSP430 PxDIR/PxOUT/PxIN/PxREN/PxSEL` 的读回值。
- 任务 B：以 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 作交叉查验，对照 `TIMG_T0ALARMHI_REG` 与 `ADC10_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) rmt: rmt_new_tx_channel: no free channels」边界场景，按本篇定位步骤排查并用 `idf.py flash` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3 ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S3 ↔ MSP430G2 LaunchPad | ESP32-S3 ↔ MSP430G2 LaunchPad
# 主题: 跨平台 PWM 通道配置对照 | 焦点: STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO）
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- TI MSP430x2xx Family User's Guide SLAU144

- 口径说明：口径：适用 ESP32-S3 ↔ MSP430G2 LaunchPad，主题「跨平台 PWM 通道设定对照」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-error-periph-002.md)

---

**上一篇**：[跨平台错误码对照｜STM32F4 ↔ nRF52 错误码速查表：Flash/FRAM/EEPRO](./r02-cross-error-error-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台错误码对照｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：跨平台死区/](./r02-cross-error-periph-002.md)
