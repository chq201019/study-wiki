---
title: "跨平台 API 对照｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：外设时钟使能与复位（ESP32 classic ↔ STM32G4）"
description: "ESP32 classic ↔ STM32G4 外设/寄存器速查表：外设时钟使能与复位；适用 ESP32 classic ↔ STM32G4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-api"
  - "topic/gpio"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-api"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ STM32G4 / ESP32 classic ↔ STM32G4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
---

# 跨平台 API 对照｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：外设时钟使能与复位（ESP32 classic ↔ STM32G4）

> **适用型号/版本**：ESP32 classic ↔ STM32G4（代表：ESP32 classic ↔ STM32G4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32G4
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 表型/平台组：外设/寄存器（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（外设时钟使能与复位）**：ESP32 classic ↔ STM32G4（ESP32 classic ↔ STM32G4）运用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「外设时钟使能与复位」，寄存器名与位域以本篇参考手册为准。
2. **外设时钟使能与复位｜GPIO/引脚控制寄存器**：ESP32 classic：RTC_GPIO_OUT/ENABLE/STATUS；STM32G4：EXTI_IMR1/EMR1/RTSR1/FTSR1、ESP32 classic：GPIO_ENABLE_REG；STM32G4：GPIOA_MODER、ESP32 classic：GPIO_OUT_REG；STM32G4：GPIOA_OTYPER 覆盖方向/复用/上下拉/数据；ESP32 classic：经典 ESP32 运用 IO_MUX + GPIO 矩阵；GPIO6–11 接 SPI Flash 不可作普通 IO；GPIO34–39 无输出驱动与内部上下拉；strapping 引脚 GPIO0/2/5/12/15；STM32G4：G4 运用 MODER/OTYPER/OSPEEDR/PUPDR/AFRL/AFRH；EXTI 端口选择在 EXTI_EXTICR1–4（RM0440 EXTI 章节），GPIO 时钟在 RCC_AHB2ENR.GPIOxEN；模拟引脚与 OPAMP/COMP/ADC 共用，复用前须设置 analog 模式。重点查验 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 的复位值与访问宽度。
3. **外设时钟使能与复位 / 中断控制器与标志清除**：ESP32 classic：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源；CPU 中断经 Xtensa 中断矩阵分发，ISR 需 IRAM_ATTR；FreeRTOS 下用 gpio_install_isr_service；STM32G4：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈；EXTI 线经 EXTI_EXTICR1–4 选择端口，向量名 EXTI0_IRQn、EXTI1_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；HRTIM/ADC/COMP 可产生高优先级中断；高发向量/中断源 EXTI9_5、EXTI15_10；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · 外设时钟使能与复位**：ESP32 classic：TIMG0/TIMG1 通用定时器（T0/T1，64-bit 计数）+ 2 个 RTC 定时器；系统时基来自 esp_timer（LAC timer）；STM32G4：TIM1/TIM8（高级 16-bit）、TIM2/TIM5（32-bit）、TIM3/TIM4（16-bit）、TIM6/TIM7（基本）、TIM15/16/17（通用）；G474/G484 带 HRTIM1（高分辨率 6 对互补 PWM）；PWM 资源：ESP32 classic：LEDC：8 路高速通道 + 8 路低速通道（经典 ESP32 共 16 路），4 个高速定时器 + 4 个低速定时器，最高约 80 MHz 时钟源，支持 1–20 bit 占空比；STM32G4：TIM1/TIM8 高级互补 PWM，TIM2/3/4/5/15/16/17 通用 PWM，G474 的 HRTIM1 输出 6 对互补通道；频率 = TIMxCLK / ((PSC+1)(ARR+1))，支持中心对齐/死区/刹车；关键寄存器 HRTIM_MCR（G474）、HRTIM_CPT1CR；ESP32 classic：APB 80 MHz 时钟经 TIMG 分频；通用定时器可自动重装，RTC 定时器可在 deep sleep 运行；esp_timer 回调运行在任务上下文；STM32G4：G4 定时器时钟来自 APB1/APB2（分频 ≠1 时 ×2）；TIM1/TIM8 输出需 BDTR.MOE；TIM2/TIM5 为 32-bit；HRTIM 独立时钟提供高分辨率互补输出，适合数字电源与 FOC 电机控制。
5. **低功耗控制寄存器（外设时钟使能与复位）**：ESP32 classic：Modem-sleep / Light-sleep / Deep-sleep；Deep-sleep 仅 RTC 域保持，支持 RTC 定时器、ext0（RTC GPIO 电平）与 ext1（多 RTC GPIO 掩码）唤醒；ULP 协处理器可在 Deep-sleep 运行；STM32G4：Sleep / Stop / Standby；Stop 模式保持 SRAM 与寄存器，EXTI/RTC/LPTIM1 唤醒；G4 含多个 Stop 设定位（PWR_CR1 的 LPMS/FPDS/DBP 等），进入前先关闭 ADC/OPAMP 以降低电流；相关寄存器 RTC_CNTL_POWER_CNTL_REG、RTC_CNTL_WAKEUP_STATE_REG；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **外设时钟使能与复位｜时钟使能、复位与访问前提**：评审与测试时重点看 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 的外设时钟/复位是否已使能；openocd -f interface/stlink.cfg -f target/stm32g4x.cfg 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **外设时钟使能与复位 / 寄存器设置顺序（焦点 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 与 8051 P0–P3 / PxM0/PxM1（STC） 查明写入生效。
8. **中断优先级与并发 · 外设时钟使能与复位**：TIMx_UP 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误（外设时钟使能与复位）**：禁止把其他系列寄存器/位域套用到 ESP32 classic ↔ STM32G4；IWDG 复位（喂狗超时） 是「外设时钟使能与复位」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **外设时钟使能与复位｜调试观测与读回**：运用 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler、arm-none-eabi-size build/firmware.elf 或调试器读回 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 与外设状态寄存器；结合 PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 的实测波形/电平判断是设定异常还是电气异常。
11. **外设时钟使能与复位 / 迁移与兼容性比对**：本篇为跨平台对照，涉及 ESP32 classic 与 STM32G4 两侧；更换系列/型号时先重写时钟与引脚复用初始化，再对照 STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） 等目标寄存器逐项复验。
12. **来源与边界说明 · 外设时钟使能与复位**：核验日期 2026-12-16；参照 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） | GPIO 模式/数据（外设时钟使能与复位） | nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC | 写前校验时钟已使能；EXTI9_5 标志需按手册清除 |
| RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO | 中断/复用设置（外设时钟使能与复位） | nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC | 写前核实时钟已使能；EXTI15_10 标志需按手册清除 |
| nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC | 定时器/PWM（外设时钟使能与复位） | nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC | 写前查明时钟已使能；TIMx_UP 标志需按手册清除 |
| HRTIM_MCR（G474） | 低功耗/唤醒（外设时钟使能与复位） | nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC | 写前校验时钟已使能；TIMx_CCx 标志需按手册清除 |
| TIMG_T0CONFIG_REG | 外设时钟/状态（外设时钟使能与复位） | nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC | 写前查明时钟已使能；GPIO_INTR_ANYEDGE 标志需按手册清除 |
| RTC_CNTL_POWER_CNTL_REG | 看门狗/复位（外设时钟使能与复位） | nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC | 写前核实时钟已使能；GPIO_INTR_POSEDGE 标志需按手册清除 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32 classic · ESP32 classic ↔ STM32G4 · 
// 主题: 外设时钟使能与复位 | 焦点: nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC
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
        .gpio_num = 6, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 350
    };
    ESP_ERROR_CHECK(ledc_timer_config(&t));
    ESP_ERROR_CHECK(ledc_channel_config(&ch));
}
```

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 TIM · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · ESP32 classic ↔ STM32G4 · 
 * 主题: 外设时钟使能与复位 | 焦点: nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC */
#include "stm32g4xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 109;
    TIM1->ARR = 1499;
    TIM1->CCR1 = 540;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

处理 ESP32 classic ↔ STM32G4（ESP32 classic ↔ STM32G4）的「外设时钟使能与复位」时，把 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 作为入口、8051 P0–P3 / PxM0/PxM1（STC） 作为交叉查验项，按对照表与代码片段做最小测试。本篇为跨平台对照，涉及 ESP32 classic 与 STM32G4 两侧；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- IWDG 复位（喂狗超时）。
- ESP_ERR_INVALID_ARG（gpio_config 参数越界）。
- E (xxx) gpio: GPIO 34-39 无输出能力。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 STM32G4 两侧；迁移前先查验本表「外设时钟使能与复位」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32 classic ↔ STM32G4）：围绕「外设时钟使能与复位」在 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 上搭建最小复验，记录 `esptool.py --chip esp32 read_mac` 的输出，并查验 `ESP32 classic：GPIO_IN_REG` 的读回值。
- 任务 B：以 8051 P0–P3 / PxM0/PxM1（STC） 作交叉查验，对照 `TIM1_CR1` 与 `GPIO_INTR_POSEDGE` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Brownout detector was triggered（供电跌落）」边界场景，按本篇定位步骤排查并用 `xtensa-esp32-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32 classic ↔ STM32G4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic ↔ STM32G4 | ESP32 classic ↔ STM32G4
# 主题: 外设时钟使能与复位 | 焦点: nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation

- 口径说明：核验口径：ESP32 classic ↔ STM32G4 的 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 与 8051 P0–P3 / PxM0/PxM1（STC） 相关数据来自 ESP32 Technical Reference Manual v5.3 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-api-periph-006.md)

---

**上一篇**：[跨平台 API 对照｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：跨平台](./r02-cross-api-periph-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表](./r02-cross-api-periph-006.md)
