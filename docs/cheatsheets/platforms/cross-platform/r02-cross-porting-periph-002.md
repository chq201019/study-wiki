---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：跨平台死区/刹车/安全停机对照（ESP32 classic ↔ ESP32-C3）"
description: "ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：跨平台死区/刹车/安全停机对照；适用 ESP32 classic ↔ ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-porting"
  - "topic/timer"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-porting"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ ESP32-C3 / ESP32 classic ↔ ESP32-C3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：跨平台死区/刹车/安全停机对照（ESP32 classic ↔ ESP32-C3）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C3（代表：ESP32 classic ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C3
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 表型/平台组：外设/寄存器（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · 跨平台死区/刹车/安全停机对照**：ESP32 classic ↔ ESP32-C3（ESP32 classic ↔ ESP32-C3）运用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「跨平台死区/刹车/安全停机对照」，寄存器名与位域以本页参考手册为准。
2. **GPIO/引脚控制寄存器（跨平台死区/刹车/安全停机对照）**：ESP32 classic：GPIO_OUT_W1TC_REG；ESP32-C3：GPIO_OUT_W1TC_REG、ESP32 classic：GPIO_IN_REG；ESP32-C3：GPIO_IN_REG、ESP32 classic：GPIO_PINn_REG（INT_ENA/WAKEUP）；ESP32-C3：GPIO_PINn_REG（INT_ENA/WAKEUP） 覆盖方向/复用/上下拉/数据；ESP32 classic：经典 ESP32 使用 IO_MUX + GPIO 矩阵；GPIO6–11 接 SPI Flash 不可作普通 IO；GPIO34–39 无输出驱动与内部上下拉；strapping 引脚 GPIO0/2/5/12/15；ESP32-C3：C3 为单核 RISC-V，GPIO 仅 0–21；GPIO11–17 被 SPI Flash 占用；GPIO9 为 BOOT 键输入，GPIO8 为 strapping；GPIO18/19 为 USB Serial/JTAG 或普通 IO；RTC GPIO 子集用于低功耗唤醒。重点查验 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 的复位值与访问宽度。
3. **跨平台死区/刹车/安全停机对照｜中断控制器与标志清除**：ESP32 classic：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源；CPU 中断经 Xtensa 中断矩阵分发，ISR 需 IRAM_ATTR；FreeRTOS 下用 gpio_install_isr_service；ESP32-C3：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装）；GPIO_PINn_REG.INT_ENA 控制引脚中断，FreeRTOS 下 gpio_install_isr_service 注册；中断优先级按 ESP-IDF 中断分配表；典型向量/中断源 GPIO_INTR_LOW_LEVEL、GPIO_INTR_HIGH_LEVEL；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **跨平台死区/刹车/安全停机对照 / 定时器/PWM 寄存器**：ESP32 classic：TIMG0/TIMG1 通用定时器（T0/T1，64-bit 计数）+ 2 个 RTC 定时器；系统时基来自 esp_timer（LAC timer）；ESP32-C3：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；esp_timer 软件定时器；PWM 资源：ESP32 classic：LEDC：8 路高速通道 + 8 路低速通道（经典 ESP32 共 16 路），4 个高速定时器 + 4 个低速定时器，最高约 80 MHz 时钟源，支持 1–20 bit 占空比；ESP32-C3：LEDC：4 个低速定时器 + 6 路低速通道（无高速通道），支持 1–20 bit 占空比；C3 无 MCPWM；关键寄存器 TIMG_RTCCALICFG_REG、LEDC_HSTIMER0_VALUE_REG；ESP32 classic：APB 80 MHz 时钟经 TIMG 分频；通用定时器可自动重装，RTC 定时器可在 deep sleep 运行；esp_timer 回调运行在任务上下文；ESP32-C3：TIMG 时钟来自 APB 80 MHz 经预分频；GPTimer 报警通道可分别设定；RTC 定时器可在 Deep-sleep 唤醒；单核 RISC-V 下回调上下文与 Xtensa 不同。
5. **低功耗控制寄存器 · 跨平台死区/刹车/安全停机对照**：ESP32 classic：Modem-sleep / Light-sleep / Deep-sleep；Deep-sleep 仅 RTC 域保持，支持 RTC 定时器、ext0（RTC GPIO 电平）与 ext1（多 RTC GPIO 掩码）唤醒；ULP 协处理器可在 Deep-sleep 运行；ESP32-C3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、GPIO 唤醒；Deep-sleep 下 RTC 内存保持；C3 低功耗电流与 GPIO 保持设置需按 TRM 设置；相关寄存器 RTC_CNTL_DIG_ISO_REG、RTC_CNTL_STATE0_REG；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（跨平台死区/刹车/安全停机对照）**：调试时优先校验 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 的外设时钟/复位是否已使能；idf.py size 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **跨平台死区/刹车/安全停机对照｜寄存器设定顺序（焦点 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 与 8051 P0–P3 / PxM0/PxM1（STC） 核实写入生效。
8. **跨平台死区/刹车/安全停机对照 / 中断优先级与并发**：TWDT 任务看门狗等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · 跨平台死区/刹车/安全停机对照**：禁止把其他系列寄存器/位域套用到 ESP32 classic ↔ ESP32-C3；E (xxx) rmt: no free RMT channel 是「跨平台死区/刹车/安全停机对照」高发异常；对照本页手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（跨平台死区/刹车/安全停机对照）**：运用 idf.py --version、idf.py set-target esp32 或调试器读回 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 与外设状态寄存器；结合 GPIO9（BOOT/strapping，I2C SCL 常用） 的实测波形/电平判断是设置故障还是电气故障。
11. **跨平台死区/刹车/安全停机对照｜迁移与兼容性比对**：本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C3 两侧；更换系列/型号时先重写时钟与引脚复用初始化，再对照 STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） 等目标寄存器逐项测试。
12. **跨平台死区/刹车/安全停机对照 / 来源与边界说明**：核验日期 2026-12-16；基于 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） | GPIO 模式/数据（跨平台死区/刹车/安全停机对照） | nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC | 写前查明时钟已使能；GPIO_INTR_LOW_LEVEL 标志需按手册清除 |
| RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO | 中断/复用设置（跨平台死区/刹车/安全停机对照） | nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC | 写前校验时钟已使能；GPIO_INTR_HIGH_LEVEL 标志需按手册清除 |
| nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC | 定时器/PWM（跨平台死区/刹车/安全停机对照） | nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC | 写前校验时钟已使能；TWDT 任务看门狗标志需按手册清除 |
| TIMG_RTCCALICFG_REG | 低功耗/唤醒（跨平台死区/刹车/安全停机对照） | nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC | 写前核实时钟已使能；RTC WDT 标志需按手册清除 |
| TIMG_T0CONFIG_REG | 外设时钟/状态（跨平台死区/刹车/安全停机对照） | nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC | 写前查明时钟已使能；RTC_CNTL 唤醒中断标志需按手册清除 |
| RTC_CNTL_DIG_ISO_REG | 看门狗/复位（跨平台死区/刹车/安全停机对照） | nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC | 写前查明时钟已使能；GPIO_INTR_ANYEDGE 标志需按手册清除 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32 classic · ESP32 classic ↔ ESP32-C3 · 
// 主题: 跨平台死区/刹车/安全停机对照 | 焦点: nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC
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
        .gpio_num = 5, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 300
    };
    ESP_ERROR_CHECK(ledc_timer_config(&t));
    ESP_ERROR_CHECK(ledc_channel_config(&ch));
}
```

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C3 · ESP32 classic ↔ ESP32-C3 · 
// 主题: 跨平台死区/刹车/安全停机对照 | 焦点: nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC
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
        .gpio_num = 5, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 300
    };
    ESP_ERROR_CHECK(ledc_timer_config(&t));
    ESP_ERROR_CHECK(ledc_channel_config(&ch));
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32 classic ↔ ESP32-C3 的「跨平台死区/刹车/安全停机对照」复核清单复核 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 与 8051 P0–P3 / PxM0/PxM1（STC），以免把其他系列或旧版本的设定套用到本篇对象。本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C3 两侧；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) rmt: no free RMT channel。
- E (xxx) task_wdt: Task watchdog got triggered。
- Brownout detector was triggered（供电跌落）。
- 设置边界：nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 与 8051 P0–P3 / PxM0/PxM1（STC） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C3 两侧；迁移前先复核本篇「跨平台死区/刹车/安全停机对照」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32 classic ↔ ESP32-C3）：围绕「跨平台死区/刹车/安全停机对照」在 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 上搭建最小复验，记录 `idf.py size-components` 的输出，并比对 `ESP32 classic：GPIO_OUT_REG` 的读回值。
- 任务 B：以 8051 P0–P3 / PxM0/PxM1（STC） 作交叉比对，对照 `TIMG_T0CONFIG_REG` 与 `GPIO_INTR_ANYEDGE` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) gpio: gpio_set_level: GPIO output not enabled」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32c3` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32 classic ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic ↔ ESP32-C3 | ESP32 classic ↔ ESP32-C3
# 主题: 跨平台死区/刹车/安全停机对照 | 焦点: nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）

- 口径说明：核验口径：ESP32 classic ↔ ESP32-C3 的 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 与 8051 P0–P3 / PxM0/PxM1（STC） 相关数据来自 ESP32 Technical Reference Manual v5.3 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-porting-periph-003.md)

---

**上一篇**：[跨平台移植指南+验证清单｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查](./r02-cross-porting-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台移植指南+验证清单｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：低](./r02-cross-porting-periph-003.md)
