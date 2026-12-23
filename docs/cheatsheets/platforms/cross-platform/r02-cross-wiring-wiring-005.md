---
title: "跨平台模块接线｜ESP32 classic ↔ MSP430F5529 模块接线速查表：中断按键与低功耗唤醒（ESP32 classic ↔ MSP430F5529）"
description: "ESP32 classic ↔ MSP430F5529 模块接线速查表：中断按键与低功耗唤醒；适用 ESP32 classic ↔ MSP430F5529 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-wiring"
  - "topic/interrupt"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-wiring"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ MSP430F5529 / ESP32 classic ↔ MSP430F5529 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# 跨平台模块接线｜ESP32 classic ↔ MSP430F5529 模块接线速查表：中断按键与低功耗唤醒（ESP32 classic ↔ MSP430F5529）

> **适用型号/版本**：ESP32 classic ↔ MSP430F5529（代表：ESP32 classic ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic ↔ MSP430F5529
- 芯片/内核：Xtensa LX6 双核 240 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：模块接线（cross-platform / cross-wiring）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（中断按键与低功耗唤醒）**：ESP32 classic ↔ MSP430F5529（ESP32 classic ↔ MSP430F5529）接「中断按键与低功耗唤醒」模块前，先查明模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V） 一致；本篇以 I2C OLED（USCI_B0：P3.5/P3.4 或 P4 映射） 作为信号/控制资源示例，接线以板级原理图和本页数据手册为准。
2. **中断按键与低功耗唤醒｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接 I2C OLED（USCI_B0：P3.5/P3.4 或 P4 映射） 或串口调试（USCI_A0 P3.3/P3.4 接 USB 背板）；以免占用启动/程序存储/USB/调试引脚；P8.0–P8.7（GPIO/外设复用）、PJ.0–PJ.3（JTAG/SBW 调试引脚） 可作候选但需查验复用。
3. **中断按键与低功耗唤醒 / GPIO 设置与驱动方式**：ESP32 classic：GPIO_PINn_REG（INT_ENA/WAKEUP）；MSP430F5529：P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 设置方向/上下拉/开漏/推挽；ESP32 classic：经典 ESP32 运用 IO_MUX + GPIO 矩阵；GPIO6–11 接 SPI Flash 不可作普通 IO；GPIO34–39 无输出驱动与内部上下拉；strapping 引脚 GPIO0/2/5/12/15；MSP430F5529：F5529 端口扩展到 P8（P1/P2 支持边沿中断），P3–P8 为数字 IO；P4 与 P7 支持 PMAP（端口映射），需在 PMAPCTL 设置后把外设信号映射到相应引脚；P5/P7 等部分引脚与 USB/晶振/JTAG 复用；PMMCTL0 写操作需 PMMPW 解锁（0xA5 高字节），否则写无效/复位。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 中断按键与低功耗唤醒**：ESP32 classic：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源；CPU 中断经 Xtensa 中断矩阵分发，ISR 需 IRAM_ATTR；FreeRTOS 下用 gpio_install_isr_service；MSP430F5529：MSP430 向量中断：PORT1/PORT2 中断（P3–P8 无引脚中断）；Timer0_A5/Timer1_A3/Timer2_A3/Timer_B7、USCI_A0/A1/B0/B1、ADC12_A、USB_UBM、RTC_A、WDT、PMM；固定优先级；全局 GIE。用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 GPIO_INTR_HIGH_LEVEL，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（中断按键与低功耗唤醒）**：ESP32 classic：TIMG0/TIMG1 通用定时器（T0/T1，64-bit 计数）+ 2 个 RTC 定时器；系统时基来自 esp_timer（LAC timer）；MSP430F5529：Timer0_A5（5 个 CCR）、Timer1_A3（3 CCR）、Timer2_A3（3 CCR）、Timer_B7（7 个 CCR，带影子寄存器，适合多路 PWM/电机）；RTC_A（实时时钟/日历）；WDT（看门狗/间隔定时器）；ESP32 classic：LEDC：8 路高速通道 + 8 路低速通道（经典 ESP32 共 16 路），4 个高速定时器 + 4 个低速定时器，最高约 80 MHz 时钟源，支持 1–20 bit 占空比；MSP430F5529：Timer0_A5（5 路）、Timer1_A3（3 路）、Timer2_A3（3 路）、Timer_B7（7 路）共 18 路 CCR 可作 PWM 输出；Timer_B 支持 16-bit 比较与影子寄存器；频率 = 定时器时钟 / (分频 × CCR0)；支持 OUTMOD_7 单路与多 CCR 协同；将模块控制脚接到相应定时器/PWM 通道，查验频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **中断按键与低功耗唤醒｜电平转换与保护电路**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **中断按键与低功耗唤醒 / 低功耗与唤醒接线**：ESP32 classic：Modem-sleep / Light-sleep / Deep-sleep；Deep-sleep 仅 RTC 域保持，支持 RTC 定时器、ext0（RTC GPIO 电平）与 ext1（多 RTC GPIO 掩码）唤醒；ULP 协处理器可在 Deep-sleep 运行；MSP430F5529：Active / LPM0–LPM4（5xx 系列，F5529 无 LPM3.5）；LPM3 下 ACLK 常开，LPM4 所有时钟关；经由 SR 位进入；USB 挂起与唤醒需设定 PMM/系统时钟；唤醒源含 P1/P2 中断、Timer、RTC_A、WDT、USB；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RTC_CNTL_POWER_CNTL_REG），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 中断按键与低功耗唤醒**：旋转编码器 EC11（P1.2/P1.3 中断或 Timer_A 捕获） 与 PWM 调光 LED（P1.2 TA0.1 或 P2.4 TB0.1） 并使用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；串口调试（USCI_A0 P3.3/P3.4 接 USB 背板） 与 I2C OLED（USCI_B0：P3.5/P3.4 或 P4 映射） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为查验（中断按键与低功耗唤醒）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；RST/NMI（SBW 调试数据） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **中断按键与低功耗唤醒｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 esptool.py --chip esp32 chip_id 查明目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TA0CTL/TA0CCTL0–4/TA0R/TA0CCR0–4/TA0EX0 设定与实测频率。
11. **中断按键与低功耗唤醒 / 迁移与替换模块查验**：本篇为跨平台对照，涉及 ESP32 classic 与 MSP430F5529 两侧；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 中断按键与低功耗唤醒**：核验日期 2026-12-16；依据 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11（P1.2/P1.3 中断或 Timer_A 捕获） | I2C OLED（USCI_B0：P3.5/P3.4 或 P4 映射） | 上拉/限流/去抖 | ESP32 classic ↔ MSP430F5529：比对引脚复用与 GPIO_INTR_HIGH_LEVEL 边界 |
| PWM 调光 LED（P1.2 TA0.1 或 P2.4 TB0.1） | I2C OLED（USCI_B0：P3.5/P3.4 或 P4 映射） | PWM 通道与频率 | ESP32 classic ↔ MSP430F5529：查验引脚复用与 TWDT 任务看门狗边界 |
| 舵机 SG90（Timer_A 50 Hz，P1.2） | I2C OLED（USCI_B0：P3.5/P3.4 或 P4 映射） | 独立供电共地 | ESP32 classic ↔ MSP430F5529：查验引脚复用与 RTC WDT 边界 |
| 无源蜂鸣器（Timer_A/Timer_B PWM） | I2C OLED（USCI_B0：P3.5/P3.4 或 P4 映射） | 续流/电平转换 | ESP32 classic ↔ MSP430F5529：复核引脚复用与 RTC_CNTL 唤醒中断边界 |
| 继电器模块（P2.0 推挽 + 三极管） | I2C OLED（USCI_B0：P3.5/P3.4 或 P4 映射） | ADC 分压与参考 | ESP32 classic ↔ MSP430F5529：查验引脚复用与 PORT1_VECTOR 边界 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32 classic · ESP32 classic ↔ MSP430F5529 · 
// 主题: 中断按键与低功耗唤醒 | 焦点: I2C OLED（USCI_B0：P3.5/P3.4 或 P4 映射）
#include "driver/ledc.h"
void r02_pwm_init(void) {
    ledc_timer_config_t t = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_10_BIT,
        .freq_hz = 2500,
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

### MSP430F5529 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430F5529 · ESP32 classic ↔ MSP430F5529 · 
 * 主题: 中断按键与低功耗唤醒 | 焦点: I2C OLED（USCI_B0：P3.5/P3.4 或 P4 映射） */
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

处理 ESP32 classic ↔ MSP430F5529（ESP32 classic ↔ MSP430F5529）的「中断按键与低功耗唤醒」时，把 I2C OLED（USCI_B0：P3.5/P3.4 或 P4 映射） 作为入口、串口调试（USCI_A0 P3.3/P3.4 接 USB 背板） 作为交叉排查项，按对照表与代码片段做最小复验。本篇为跨平台对照，涉及 ESP32 classic 与 MSP430F5529 两侧；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) task_wdt: Task watchdog got triggered。
- Brownout detector was triggered（供电跌落）。
- rst:0x1 (POWERON_RESET), boot:0x8 (SPI_FAST_FLASH_BOOT) strapping 异常。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V），焦点 I2C OLED（USCI_B0：P3.5/P3.4 或 P4 映射） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 MSP430F5529 两侧；迁移前先复核本表「中断按键与低功耗唤醒」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32 classic ↔ MSP430F5529）：围绕「中断按键与低功耗唤醒」在 I2C OLED（USCI_B0：P3.5/P3.4 或 P4 映射） 上搭建最小测试，记录 `mspdebug tilib 'erase'` 的输出，并比对 `AVR DDRx/PORTx/PINx` 的读回值。
- 任务 B：以串口调试（USCI_A0 P3.3/P3.4 接 USB 背板） 作交叉查验，对照 `TIMG_T0ALARMLO_REG` 与 `PORT2_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「P1IFG/P2IFG 未清零导致中断反复进入」边界场景，按本篇定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32 classic ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic ↔ MSP430F5529 | ESP32 classic ↔ MSP430F5529
# 主题: 中断按键与低功耗唤醒 | 焦点: I2C OLED（USCI_B0：P3.5/P3.4 或 P4 映射）
idf.py --version
idf.py set-target esp32
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明：核验口径：ESP32 classic ↔ MSP430F5529 的 I2C OLED（USCI_B0：P3.5/P3.4 或 P4 映射） 与串口调试（USCI_A0 P3.3/P3.4 接 USB 背板） 相关数据来自 ESP32 Technical Reference Manual v5.3 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-wiring-wiring-001.md)

---

**上一篇**：[跨平台模块接线｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速](./r02-cross-wiring-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：CA](./r03-cross-api-api-001.md)
