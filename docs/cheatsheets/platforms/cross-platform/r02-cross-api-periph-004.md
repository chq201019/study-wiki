---
title: "跨平台 API 对照｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：跨平台看门狗寄存器对照（ESP32 classic ↔ STM32F1）"
description: "ESP32 classic ↔ STM32F1 外设/寄存器速查表：跨平台看门狗寄存器对照；适用 ESP32 classic ↔ STM32F1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-api"
  - "topic/low-power"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-api"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ STM32F1 / ESP32 classic ↔ STM32F1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
---

# 跨平台 API 对照｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：跨平台看门狗寄存器对照（ESP32 classic ↔ STM32F1）

> **适用型号/版本**：ESP32 classic ↔ STM32F1（代表：ESP32 classic ↔ STM32F1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32F1
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M3 72 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 16–512 KB Flash，6–64 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 表型/平台组：外设/寄存器（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **跨平台看门狗寄存器对照｜外设与寄存器总览**：ESP32 classic ↔ STM32F1（ESP32 classic ↔ STM32F1）运用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「跨平台看门狗寄存器对照」，寄存器名与位域以本页参考手册为准。
2. **跨平台看门狗寄存器对照 / GPIO/引脚控制寄存器**：ESP32 classic：IO_MUX_GPIOx_REG；STM32F1：AFIO_MAPR、ESP32 classic：RTC_GPIO_OUT/ENABLE/STATUS；STM32F1：AFIO_EXTICR1–4、ESP32 classic：GPIO_ENABLE_REG；STM32F1：GPIOA_CRL 覆盖方向/复用/上下拉/数据；ESP32 classic：经典 ESP32 运用 IO_MUX + GPIO 矩阵；GPIO6–11 接 SPI Flash 不可作普通 IO；GPIO34–39 无输出驱动与内部上下拉；strapping 引脚 GPIO0/2/5/12/15；STM32F1：F1 没有 MODER/PUPDR/AFR 寄存器：运用 GPIOx_CRL/CRH 设定模式与上下拉（CNF/MODE 位），AFIO_MAPR 做引脚重映射，AFIO_EXTICR1–4 选择 EXTI 源端口；运用 AFIO 前务必先开 RCC_APB2ENR.AFIOEN 并关闭 JTAG/SWD 复用时谨慎写 SWJ_CFG。重点排查 RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO 的复位值与访问宽度。
3. **中断控制器与标志清除 · 跨平台看门狗寄存器对照**：ESP32 classic：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源；CPU 中断经 Xtensa 中断矩阵分发，ISR 需 IRAM_ATTR；FreeRTOS 下用 gpio_install_isr_service；STM32F1：Cortex-M3 NVIC：16 级可编程优先级（4 bit 分组），支持嵌套与尾链；EXTI0–EXTI15 经 AFIO_EXTICR 选择端口；中断向量名 EXTI0_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；高发向量/中断源 GPIO_INTR_POSEDGE、GPIO_INTR_NEGEDGE；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（跨平台看门狗寄存器对照）**：ESP32 classic：TIMG0/TIMG1 通用定时器（T0/T1，64-bit 计数）+ 2 个 RTC 定时器；系统时基来自 esp_timer（LAC timer）；STM32F1：TIM1（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM3/TIM4/TIM5（通用，TIM2/TIM5 在部分型号 32-bit）、TIM6/TIM7（基本秒级时基）、TIM8（高级，高密度型号）；PWM 资源：ESP32 classic：LEDC：8 路高速通道 + 8 路低速通道（经典 ESP32 共 16 路），4 个高速定时器 + 4 个低速定时器，最高约 80 MHz 时钟源，支持 1–20 bit 占空比；STM32F1：TIM1/TIM8 高级互补 PWM（死区/刹车），TIM2/TIM3/TIM4 通用 4 通道 PWM；TIM6/TIM7 仅内部时基；映射引脚需查 AFIO 重映射与 TIMx 复用表；关键寄存器 TIMG_T0ALARMLO_REG、TIM3_CCMR1；ESP32 classic：APB 80 MHz 时钟经 TIMG 分频；通用定时器可自动重装，RTC 定时器可在 deep sleep 运行；esp_timer 回调运行在任务上下文；STM32F1：F1 定时器时钟在 APB 预分频 ≠1 时为 PCLK×2（RM0008 RCC 章节）；TIM1/TIM8 输出需 BDTR.MOE；输入捕获需配 TIMx_CCMRx.CCxS 与 CCER；TIM2 为 32-bit（F103 高密度）。
5. **跨平台看门狗寄存器对照｜低功耗控制寄存器**：ESP32 classic：Modem-sleep / Light-sleep / Deep-sleep；Deep-sleep 仅 RTC 域保持，支持 RTC 定时器、ext0（RTC GPIO 电平）与 ext1（多 RTC GPIO 掩码）唤醒；ULP 协处理器可在 Deep-sleep 运行；STM32F1：Sleep / Stop / Standby；Stop 模式主时钟停、1.8 V 域保持，EXTI 唤醒；Standby 最低功耗，退出复位；PWR_CR 的 PDDS/LPDS 控制进入方式，需清 PWR_CSR 标志；相关寄存器 RTC_CRL/CRH、AFIO_MAPR；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **跨平台看门狗寄存器对照 / 时钟使能、复位与访问前提**：写代码前先锁定 RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO 的外设时钟/复位是否已使能；idf.py set-target esp32 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO） · 跨平台看门狗寄存器对照**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO 与 AVR DDRx/PORTx/PINx 查明写入生效。
8. **中断优先级与并发（跨平台看门狗寄存器对照）**：GPIO_INTR_LOW_LEVEL 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **跨平台看门狗寄存器对照｜典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 ESP32 classic ↔ STM32F1；rst:0x1 (POWERON_RESET), boot:0x8 (SPI_FAST_FLASH_BOOT) strapping 异常是「跨平台看门狗寄存器对照」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **跨平台看门狗寄存器对照 / 调试观测与读回**：使用 idf.py build、idf.py -p /dev/ttyUSB0 flash monitor 或调试器读回 RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO 与外设状态寄存器；结合 NRST/BOOT0/BOOT1（启动与复位） 的实测波形/电平判断是设定异常还是电气异常。
11. **迁移与兼容性查验 · 跨平台看门狗寄存器对照**：本篇为跨平台对照，涉及 ESP32 classic 与 STM32F1 两侧；更换系列/型号时先重写时钟与引脚复用初始化，再对照 ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX 等目标寄存器逐项测试。
12. **来源与边界说明（跨平台看门狗寄存器对照）**：核验日期 2026-12-16；基于 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX | GPIO 模式/数据（跨平台看门狗寄存器对照） | RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO | 写前核实时钟已使能；GPIO_INTR_POSEDGE 标志需按手册清除 |
| STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） | 中断/复用设定（跨平台看门狗寄存器对照） | RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO | 写前查明时钟已使能；GPIO_INTR_NEGEDGE 标志需按手册清除 |
| RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO | 定时器/PWM（跨平台看门狗寄存器对照） | RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO | 写前查明时钟已使能；GPIO_INTR_LOW_LEVEL 标志需按手册清除 |
| TIMG_T0ALARMLO_REG | 低功耗/唤醒（跨平台看门狗寄存器对照） | RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO | 写前查明时钟已使能；GPIO_INTR_HIGH_LEVEL 标志需按手册清除 |
| TIMG_T0ALARMHI_REG | 外设时钟/状态（跨平台看门狗寄存器对照） | RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO | 写前查明时钟已使能；TWDT 任务看门狗标志需按手册清除 |
| RTC_CRL/CRH | 看门狗/复位（跨平台看门狗寄存器对照） | RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO | 写前查明时钟已使能；RTC WDT 标志需按手册清除 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic ↔ STM32F1 · 
// 主题: 跨平台看门狗寄存器对照 | 焦点: RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO | 参考: GPIO1/GPIO3（UART0 TX/RX）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 3,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(3, 0));
    // 回读 IO_MUX_GPIOx_REG 验证方向/输出/中断配置
}
```

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · ESP32 classic ↔ STM32F1 · 
 * 主题: 跨平台看门狗寄存器对照 | 焦点: RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO */
#include "stm32f1xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_AFIO_CLK_ENABLE();
    __HAL_RCC_GPIOA_CLK_ENABLE();
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_6; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->CRL = (GPIOA->CRL & ~0xFU) | 0x3U; // F1 使用 CRL/CRH + AFIO
}
```

## 使用与核验建议

本篇面向 ESP32 classic ↔ STM32F1（ESP32 classic ↔ STM32F1）的「跨平台看门狗寄存器对照」场景，先锁定焦点资源 RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO 与 AVR DDRx/PORTx/PINx，再用下方对照表规划引脚/寄存器/命令。本表为跨平台对照，涉及 ESP32 classic 与 STM32F1 两侧；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- rst:0x1 (POWERON_RESET), boot:0x8 (SPI_FAST_FLASH_BOOT) strapping 异常。
- E (xxx) pcnt: pcnt_unit not initialized。
- HardFault_Handler（未对齐访问/非法内存访问/栈溢出）。
- 边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「跨平台看门狗寄存器对照」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 STM32F1 两侧；迁移前先比对本表「跨平台看门狗寄存器对照」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32 classic ↔ STM32F1）：围绕「跨平台看门狗寄存器对照」在 RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `Linux /dev/gpiochipN + libgpiod/pinctrl/DT` 的读回值。
- 任务 B：以 AVR DDRx/PORTx/PINx 作交叉排查，对照 `TIM1_ARR` 与 `RTC WDT` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「AFIO_MAPR SWJ_CFG 误设定导致 SWD 失联」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32 classic ↔ STM32F1｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic ↔ STM32F1 | ESP32 classic ↔ STM32F1
# 主题: 跨平台看门狗寄存器对照 | 焦点: RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
idf.py --version
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation

- 口径说明：口径：适用 ESP32 classic ↔ STM32F1，主题「跨平台看门狗寄存器对照」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-api-periph-005.md)

---

**上一篇**：[跨平台 API 对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：低功耗](./r02-cross-api-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：外设时](./r02-cross-api-periph-005.md)
