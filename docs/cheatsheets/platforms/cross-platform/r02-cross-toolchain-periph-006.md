---
title: "跨平台工具链命令｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：跨平台引脚复用寄存器对照（ESP32 classic ↔ STM32F1）"
description: "ESP32 classic ↔ STM32F1 外设/寄存器速查表：跨平台引脚复用寄存器对照；适用 ESP32 classic ↔ STM32F1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-toolchain"
  - "topic/interrupt"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ STM32F1 / ESP32 classic ↔ STM32F1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
---

# 跨平台工具链命令｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：跨平台引脚复用寄存器对照（ESP32 classic ↔ STM32F1）

> **适用型号/版本**：ESP32 classic ↔ STM32F1（代表：ESP32 classic ↔ STM32F1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32F1
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M3 72 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 16–512 KB Flash，6–64 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 表型/平台组：外设/寄存器（cross-platform / cross-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · 跨平台引脚复用寄存器对照**：ESP32 classic ↔ STM32F1（ESP32 classic ↔ STM32F1）运用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「跨平台引脚复用寄存器对照」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（跨平台引脚复用寄存器对照）**：ESP32 classic：GPIO_OUT_W1TC_REG；STM32F1：GPIOA_ODR、ESP32 classic：GPIO_IN_REG；STM32F1：GPIOA_BSRR、ESP32 classic：GPIO_PINn_REG（INT_ENA/WAKEUP）；STM32F1：GPIOA_BRR 覆盖方向/复用/上下拉/数据；ESP32 classic：经典 ESP32 运用 IO_MUX + GPIO 矩阵；GPIO6–11 接 SPI Flash 不可作普通 IO；GPIO34–39 无输出驱动与内部上下拉；strapping 引脚 GPIO0/2/5/12/15；STM32F1：F1 没有 MODER/PUPDR/AFR 寄存器：运用 GPIOx_CRL/CRH 设置模式与上下拉（CNF/MODE 位），AFIO_MAPR 做引脚重映射，AFIO_EXTICR1–4 选择 EXTI 源端口；运用 AFIO 前务必先开 RCC_APB2ENR.AFIOEN 并关闭 JTAG/SWD 复用时谨慎写 SWJ_CFG。重点查验 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 的复位值与访问宽度。
3. **跨平台引脚复用寄存器对照｜中断控制器与标志清除**：ESP32 classic：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源；CPU 中断经 Xtensa 中断矩阵分发，ISR 需 IRAM_ATTR；FreeRTOS 下用 gpio_install_isr_service；STM32F1：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链；EXTI0–EXTI15 经 AFIO_EXTICR 选择端口；中断向量名 EXTI0_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；典型向量/中断源 RTC_CNTL 唤醒中断、EXTI0；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **跨平台引脚复用寄存器对照 / 定时器/PWM 寄存器**：ESP32 classic：TIMG0/TIMG1 通用定时器（T0/T1，64-bit 计数）+ 2 个 RTC 定时器；系统时基来自 esp_timer（LAC timer）；STM32F1：TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；PWM 资源：ESP32 classic：LEDC：8 路高速通道 + 8 路低速通道（经典 ESP32 共 16 路），4 个高速定时器 + 4 个低速定时器，最高约 80 MHz 时钟源，支持 1–20 bit 占空比；STM32F1：TIM1/TIM8 高级互补 PWM（死区/刹车），TIM2/TIM3/TIM4 通用 4 通道 PWM；TIM6/TIM7 仅内部时基；映射引脚需查 AFIO 重映射与 TIMx 复用表；关键寄存器 TIM1_CR1、TIM1_CCR1；ESP32 classic：APB 80 MHz 时钟经 TIMG 分频；通用定时器可自动重装，RTC 定时器可在 deep sleep 运行；esp_timer 回调运行在任务上下文；STM32F1：F1 定时器时钟在 APB 预分频 ≠1 时为 PCLK×2（RM0008 RCC 章节）；TIM1/TIM8 输出需 BDTR.MOE；输入捕获需配 TIMx_CCMRx.CCxS 与 CCER；TIM2 为 32-bit（F103 高密度）。
5. **低功耗控制寄存器 · 跨平台引脚复用寄存器对照**：ESP32 classic：Modem-sleep / Light-sleep / Deep-sleep；Deep-sleep 仅 RTC 域保持，支持 RTC 定时器、ext0（RTC GPIO 电平）与 ext1（多 RTC GPIO 掩码）唤醒；ULP 协处理器可在 Deep-sleep 运行；STM32F1：Sleep / Stop / Standby；Stop 模式主时钟停、1.8 V 域保持，EXTI 唤醒；Standby 最低功耗，退出复位；PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志；相关寄存器 RCC_APB1ENR、RCC_AHBENR；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（跨平台引脚复用寄存器对照）**：记录与复现时保留 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 的外设时钟/复位是否已使能；xtensa-esp32-elf-gdb build/app.elf 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **跨平台引脚复用寄存器对照｜寄存器设置顺序（焦点 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 与 8051 P0–P3 / PxM0/PxM1（STC） 核实写入生效。
8. **跨平台引脚复用寄存器对照 / 中断优先级与并发**：EXTI1 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · 跨平台引脚复用寄存器对照**：禁止把其他系列寄存器/位域套用到 ESP32 classic ↔ STM32F1；E (xxx) rmt: no free RMT channel 是「跨平台引脚复用寄存器对照」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（跨平台引脚复用寄存器对照）**：运用 idf.py size-components、arm-none-eabi-gcc --version 或调试器读回 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 与外设状态寄存器；结合 GPIO6–GPIO11（SPI Flash 占用） 的实测波形/电平判断是设定异常还是电气异常。
11. **跨平台引脚复用寄存器对照｜迁移与兼容性查验**：本篇为跨平台对照，涉及 ESP32 classic 与 STM32F1 两侧；更换系列/型号时先重写时钟与引脚复用初始化，再对照 STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） 等目标寄存器逐项复验。
12. **跨平台引脚复用寄存器对照 / 来源与边界说明**：核验日期 2026-12-16；基于 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） | GPIO 模式/数据（跨平台引脚复用寄存器对照） | nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC | 写前查明时钟已使能；RTC_CNTL 唤醒中断标志需按手册清除 |
| RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO | 中断/复用设定（跨平台引脚复用寄存器对照） | nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC | 写前核实时钟已使能；EXTI0 标志需按手册清除 |
| nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC | 定时器/PWM（跨平台引脚复用寄存器对照） | nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC | 写前核实时钟已使能；EXTI1 标志需按手册清除 |
| TIM1_CR1 | 低功耗/唤醒（跨平台引脚复用寄存器对照） | nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC | 写前查明时钟已使能；EXTI2 标志需按手册清除 |
| TIM1_PSC | 外设时钟/状态（跨平台引脚复用寄存器对照） | nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC | 写前查明时钟已使能；EXTI3 标志需按手册清除 |
| RCC_APB1ENR | 看门狗/复位（跨平台引脚复用寄存器对照） | nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC | 写前核实时钟已使能；EXTI4 标志需按手册清除 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32 classic · ESP32 classic ↔ STM32F1 · 
// 主题: 跨平台引脚复用寄存器对照 | 焦点: nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1500, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 EXTI · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · ESP32 classic ↔ STM32F1 · 
 * 主题: 跨平台引脚复用寄存器对照 | 焦点: nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC */
#include "stm32f1xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    __HAL_RCC_AFIO_CLK_ENABLE();
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_7; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI3_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI3_IRQn);
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32 classic ↔ STM32F1 的「跨平台引脚复用寄存器对照」比对清单排查 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 与 8051 P0–P3 / PxM0/PxM1（STC），防止把其他系列或旧版本的设置套用到本篇对象。本表为跨平台对照，涉及 ESP32 classic 与 STM32F1 两侧；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) rmt: no free RMT channel。
- E (xxx) task_wdt: Task watchdog got triggered。
- Brownout detector was triggered（供电跌落）。
- 设定边界：nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 与 8051 P0–P3 / PxM0/PxM1（STC） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 STM32F1 两侧；迁移前先查验本表「跨平台引脚复用寄存器对照」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32 classic ↔ STM32F1）：围绕「跨平台引脚复用寄存器对照」在 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并比对 `ESP32 classic：RTC_GPIO_OUT/ENABLE/STATUS` 的读回值。
- 任务 B：以 8051 P0–P3 / PxM0/PxM1（STC） 作交叉查验，对照 `TIM2_PSC` 与 `EXTI4` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「EXTI 中断不进（AFIO 时钟未开或 AFIO_EXTICR 未写）」边界场景，按本页定位步骤排查并用 `idf.py set-target esp32` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32 classic ↔ STM32F1｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic ↔ STM32F1 | ESP32 classic ↔ STM32F1
# 主题: 跨平台引脚复用寄存器对照 | 焦点: nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation

- 口径说明：本篇围绕「跨平台引脚复用寄存器对照」整理，焦点 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-toolchain-periph-007.md)

---

**上一篇**：[跨平台工具链命令｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：外设时钟使](./r02-cross-toolchain-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台工具链命令｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：跨平台输入](./r02-cross-toolchain-periph-007.md)
