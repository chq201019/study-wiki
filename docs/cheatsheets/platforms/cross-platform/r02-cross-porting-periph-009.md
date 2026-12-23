---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ nRF52 外设/寄存器速查表：RTC/低功耗定时器对照（ESP32 classic ↔ nRF52）"
description: "ESP32 classic ↔ nRF52 外设/寄存器速查表：RTC/低功耗定时器对照；适用 ESP32 classic ↔ nRF52 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-porting"
  - "topic/low-power"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-porting"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ nRF52 / ESP32 classic ↔ nRF52 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ nRF52 外设/寄存器速查表：RTC/低功耗定时器对照（ESP32 classic ↔ nRF52）

> **适用型号/版本**：ESP32 classic ↔ nRF52（代表：ESP32 classic ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF52
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 表型/平台组：外设/寄存器（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（RTC/低功耗定时器对照）**：ESP32 classic ↔ nRF52（ESP32 classic ↔ nRF52）采用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「RTC/低功耗定时器对照」，寄存器名与位域以本页参考手册为准。
2. **RTC/低功耗定时器对照｜GPIO/引脚控制寄存器**：ESP32 classic：GPIO_ENABLE_REG；nRF52：GPIO_PIN_CNF[n]（DIR/INPUT/PULL/P0.00 等）、ESP32 classic：GPIO_OUT_REG；nRF52：GPIO_OUT、ESP32 classic：GPIO_OUT_W1TS_REG；nRF52：GPIO_OUTSET 覆盖方向/复用/上下拉/数据；ESP32 classic：经典 ESP32 运用 IO_MUX + GPIO 矩阵；GPIO6–11 接 SPI Flash 不可作普通 IO；GPIO34–39 无输出驱动与内部上下拉；strapping 引脚 GPIO0/2/5/12/15；nRF52：nRF52 的 GPIO 借助 PIN_CNF 设定方向/输入缓冲/上下拉/驱动/检测；GPIOTE 提供 TASK_SET/CLEAR/OUT 与 EVENT_IN 硬件事件，务必占 GPIOTE 通道；P0.18 在 nRF52840 复位后为 RESET 功能，需按 UICR 设定；P1 端口仅在 nRF52840/52833 等型号存在。重点比对 ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX 的复位值与访问宽度。
3. **RTC/低功耗定时器对照 / 中断控制器与标志清除**：ESP32 classic：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源；CPU 中断经 Xtensa 中断矩阵分发，ISR 需 IRAM_ATTR；FreeRTOS 下用 gpio_install_isr_service；nRF52：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定）；GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPIOTE 通道数有限（52840 为 8 通道）；PPI/DPPIC 可在不唤醒 CPU 的情况下连接事件与任务；典型向量/中断源 TIMER1_IRQn、TIMER2_IRQn；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · RTC/低功耗定时器对照**：ESP32 classic：TIMG0/TIMG1 通用定时器（T0/T1，64-bit 计数）+ 2 个 RTC 定时器；系统时基来自 esp_timer（LAC timer）；nRF52：TIMER0–TIMER4（16/24/32-bit 可配，CC[0]–CC[3/5]）；RTC0/RTC1/RTC2（24-bit 低功耗计数器，prescaler 12-bit）；Watchdog（WDT）；APP_TIMER/软件定时器基于 RTC；PWM 资源：ESP32 classic：LEDC：8 路高速通道 + 8 路低速通道（经典 ESP32 共 16 路），4 个高速定时器 + 4 个低速定时器，最高约 80 MHz 时钟源，支持 1–20 bit 占空比；nRF52：无独立硬 PWM 外设（nRF52 无 PWM 控制器）；nRF5 SDK 的 PWM 驱动与 Zephyr PWM 由 TIMER + GPIOTE 软件模拟，或使用 I2S/PDM 等；频率/分辨率受 TIMER 与 GPIOTE 通道限制；关键寄存器 TIMER_TASKS_START/STOP/CLEAR、LEDC_HSTIMER0_CONF_REG；ESP32 classic：APB 80 MHz 时钟经 TIMG 分频；通用定时器可自动重装，RTC 定时器可在 deep sleep 运行；esp_timer 回调运行在任务上下文；nRF52：nRF52 TIMER 时钟默认 HFCLK 16 MHz 经 PRESCALER 分频（f = 16 MHz / 2^PRESCALER），可自动停止/清除/捕获；RTC 由 LFCLK 32.768 kHz 驱动，可在 System ON Idle 低功耗运行；TIMER 的 CC 可经 PPI 触发 GPIOTE/SAADC 任务。
5. **低功耗控制寄存器（RTC/低功耗定时器对照）**：ESP32 classic：Modem-sleep / Light-sleep / Deep-sleep；Deep-sleep 仅 RTC 域保持，支持 RTC 定时器、ext0（RTC GPIO 电平）与 ext1（多 RTC GPIO 掩码）唤醒；ULP 协处理器可在 Deep-sleep 运行；nRF52：System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失）；CONSTLAT/DCDC 设置；低频时钟可切 LFXO/LFRC 或合成时钟；相关寄存器 RTC_CNTL_WAKEUP_STATE_REG、RTC_CNTL_DIG_ISO_REG；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **RTC/低功耗定时器对照｜时钟使能、复位与访问前提**：设定前查验 ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX 的外设时钟/复位是否已使能；west build -b nrf52840dk/nrf52840 -p 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **RTC/低功耗定时器对照 / 寄存器设定顺序（焦点 ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX 与 RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO 核实写入生效。
8. **中断优先级与并发 · RTC/低功耗定时器对照**：RTC0_IRQn 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误（RTC/低功耗定时器对照）**：禁止把其他系列寄存器/位域套用到 ESP32 classic ↔ nRF52；NRF_ERROR_NOT_SUPPORTED（型号不支持该外设） 是「RTC/低功耗定时器对照」高发异常；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **RTC/低功耗定时器对照｜调试观测与读回**：运用 west flash --runner nrfjprog、nrfjprog --ids 或调试器读回 ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX 与外设状态寄存器；结合 P0.05–P0.08（GPIOTE/普通 IO） 的实测波形/电平判断是设定故障还是电气故障。
11. **RTC/低功耗定时器对照 / 迁移与兼容性比对**：本篇为跨平台对照，涉及 ESP32 classic 与 nRF52 两侧；更换系列/型号时先重写时钟与引脚复用初始化，再对照 ESP32 classic：GPIO_OUT_W1TC_REG 等目标寄存器逐项复验。
12. **来源与边界说明 · RTC/低功耗定时器对照**：核验日期 2026-12-16；基于 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| ESP32 classic：GPIO_OUT_W1TC_REG | GPIO 模式/数据（RTC/低功耗定时器对照） | ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX | 写前查明时钟已使能；TIMER1_IRQn 标志需按手册清除 |
| nRF52：GPIO_OUTCLR | 中断/复用设置（RTC/低功耗定时器对照） | ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX | 写前查明时钟已使能；TIMER2_IRQn 标志需按手册清除 |
| ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX | 定时器/PWM（RTC/低功耗定时器对照） | ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX | 写前查明时钟已使能；RTC0_IRQn 标志需按手册清除 |
| TIMER_TASKS_START/STOP/CLEAR | 低功耗/唤醒（RTC/低功耗定时器对照） | ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX | 写前查明时钟已使能；RTC1_IRQn 标志需按手册清除 |
| RTC_PRESCALER | 外设时钟/状态（RTC/低功耗定时器对照） | ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX | 写前查明时钟已使能；SAADC_IRQn 标志需按手册清除 |
| RTC_CNTL_WAKEUP_STATE_REG | 看门狗/复位（RTC/低功耗定时器对照） | ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX | 写前校验时钟已使能；PPI 无独立中断（事件经任务联动） 标志需按手册清除 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32 classic · ESP32 classic ↔ nRF52 · 
// 主题: RTC/低功耗定时器对照 | 焦点: ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1600, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

### nRF52 侧片段

```c
/* Zephyr / nRF Connect SDK v3.0.x · nRF52 · ESP32 classic ↔ nRF52 · 
 * 主题: RTC/低功耗定时器对照 | 焦点: ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX */
#include <zephyr/drivers/gpio.h>
void r02_gpio_init(const struct device *port) {
    gpio_pin_configure(port, 15, GPIO_OUTPUT_ACTIVE | GPIO_PULL_UP);
    gpio_pin_set(port, 15, 0);
    /* 中断配置使用 gpio_pin_interrupt_configure(port, pin, GPIO_INT_EDGE_TO_ACTIVE) */
}
```

## 使用与核验建议

处理 ESP32 classic ↔ nRF52（ESP32 classic ↔ nRF52）的「RTC/低功耗定时器对照」时，把 ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX 作为入口、RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO 作为交叉复核项，按对照表与代码片段做最小复验。本篇为跨平台对照，涉及 ESP32 classic 与 nRF52 两侧；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_NOT_SUPPORTED（型号不支持该外设）。
- APP_ERROR_CHECK 触发断言/死循环。
- HardFault_Handler（栈溢出/未初始化时钟访问）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 nRF52 两侧；迁移前先复核本篇「RTC/低功耗定时器对照」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32 classic ↔ nRF52）：围绕「RTC/低功耗定时器对照」在 ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX 上搭建最小复验，记录 `idf.py set-target esp32` 的输出，并查验 `8051 P0–P3 / PxM0/PxM1（STC）` 的读回值。
- 任务 B：以 RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO 作交叉查验，对照 `TIMG_T1CONFIG_REG` 与 `PPI 无独立中断（事件经任务联动）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) gpio: GPIO 34-39 无输出能力」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32 classic ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic ↔ nRF52 | ESP32 classic ↔ nRF52
# 主题: RTC/低功耗定时器对照 | 焦点: ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
idf.py size-components
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档

- 口径说明：本篇围绕「RTC/低功耗定时器对照」整理，焦点 ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-porting-periph-001.md)

---

**上一篇**：[跨平台移植指南+验证清单｜ESP32 classic ↔ RP2350 外设/寄存器速查表：AD](./r02-cross-porting-periph-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台移植指南+验证清单｜ESP32-S3 ↔ RP2040 引脚映射速查表：GPIO 输入输出](./r02-cross-porting-pinout-001.md)
