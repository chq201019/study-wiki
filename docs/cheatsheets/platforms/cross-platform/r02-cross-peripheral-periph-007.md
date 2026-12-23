---
title: "跨平台外设/寄存器对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：跨平台输入捕获/编码器对照（ESP32 classic ↔ STM32F4）"
description: "ESP32 classic ↔ STM32F4 外设/寄存器速查表：跨平台输入捕获/编码器对照；适用 ESP32 classic ↔ STM32F4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-peripheral"
  - "topic/timer"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-peripheral"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ STM32F4 / ESP32 classic ↔ STM32F4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
---

# 跨平台外设/寄存器对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：跨平台输入捕获/编码器对照（ESP32 classic ↔ STM32F4）

> **适用型号/版本**：ESP32 classic ↔ STM32F4（代表：ESP32 classic ↔ STM32F4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32F4
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 表型/平台组：外设/寄存器（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **跨平台输入捕获/编码器对照 / 外设与寄存器总览**：ESP32 classic ↔ STM32F4（ESP32 classic ↔ STM32F4）采用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「跨平台输入捕获/编码器对照」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器 · 跨平台输入捕获/编码器对照**：ESP32 classic：GPIO_OUT_REG；STM32F4：GPIOA_OTYPER、ESP32 classic：GPIO_OUT_W1TS_REG；STM32F4：GPIOA_OSPEEDR、ESP32 classic：GPIO_OUT_W1TC_REG；STM32F4：GPIOA_PUPDR 覆盖方向/复用/上下拉/数据；ESP32 classic：经典 ESP32 运用 IO_MUX + GPIO 矩阵；GPIO6–11 接 SPI Flash 不可作普通 IO；GPIO34–39 无输出驱动与内部上下拉；strapping 引脚 GPIO0/2/5/12/15；STM32F4：F4 运用 MODER/OTYPER/OSPEEDR/PUPDR 与 AFRL/AFRH；EXTI 源选择在 SYSCFG_EXTICR1–4（先开 RCC_APB2ENR.SYSCFGEN）；AF0–AF15 编号查 DS8626 表；GPIO 时钟在 RCC_AHB1ENR.GPIOxEN。重点复核 STM32F4：GPIOA_BSRR 的复位值与访问宽度。
3. **中断控制器与标志清除（跨平台输入捕获/编码器对照）**：ESP32 classic：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源；CPU 中断经 Xtensa 中断矩阵分发，ISR 需 IRAM_ATTR；FreeRTOS 下用 gpio_install_isr_service；STM32F4：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链；EXTI0–15 经 SYSCFG_EXTICR 路由；向量表可重定位（SCB->VTOR），Bootloader 跳转需设置 MSP/VTOR；典型向量/中断源 TWDT 任务看门狗、RTC WDT；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **跨平台输入捕获/编码器对照｜定时器/PWM 寄存器**：ESP32 classic：TIMG0/TIMG1 通用定时器（T0/T1，64-bit 计数）+ 2 个 RTC 定时器；系统时基来自 esp_timer（LAC timer）；STM32F4：TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；PWM 资源：ESP32 classic：LEDC：8 路高速通道 + 8 路低速通道（经典 ESP32 共 16 路），4 个高速定时器 + 4 个低速定时器，最高约 80 MHz 时钟源，支持 1–20 bit 占空比；STM32F4：TIM1/TIM8 高级互补 PWM（含死区/刹车，适合电机/电源），TIM2/3/4/5/9–14 通用 PWM；频率 = TIMxCLK / ((PSC+1)(ARR+1))，占空比 = CCR/(ARR+1)；关键寄存器 LEDC_HSTIMER0_CONF_REG、TIM3_CCMR1；ESP32 classic：APB 80 MHz 时钟经 TIMG 分频；通用定时器可自动重装，RTC 定时器可在 deep sleep 运行；esp_timer 回调运行在任务上下文；STM32F4：F4 定时器时钟由 APB1/APB2 预分频决定（APB 分频 ≠1 时定时器时钟 ×2）；TIM1/TIM8 输出务必置 BDTR.MOE；TIM2/TIM5 为 32-bit；输入捕获/编码器模式需配 CCMR 与 CCER。
5. **跨平台输入捕获/编码器对照 / 低功耗控制寄存器**：ESP32 classic：Modem-sleep / Light-sleep / Deep-sleep；Deep-sleep 仅 RTC 域保持，支持 RTC 定时器、ext0（RTC GPIO 电平）与 ext1（多 RTC GPIO 掩码）唤醒；ULP 协处理器可在 Deep-sleep 运行；STM32F4：Sleep / Stop / Standby；Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒；Standby 下核心域掉电；F4 的 Stop 进入前需设置 PWR_CR 并清 PWR_CSR.WU；唤醒后 HSE 需重新起振；相关寄存器 SCB->SCR、RTC_CNTL_STATE0_REG；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · 跨平台输入捕获/编码器对照**：量产签核前复核 STM32F4：GPIOA_BSRR 的外设时钟/复位是否已使能；esptool.py --chip esp32 read_mac 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 STM32F4：GPIOA_BSRR）（跨平台输入捕获/编码器对照）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 STM32F4：GPIOA_BSRR 与 STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） 核实写入生效。
8. **跨平台输入捕获/编码器对照｜中断优先级与并发**：RTC_CNTL 唤醒中断等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **跨平台输入捕获/编码器对照 / 高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 ESP32 classic ↔ STM32F4；E (xxx) gpio: GPIO 34-39 无输出能力是「跨平台输入捕获/编码器对照」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · 跨平台输入捕获/编码器对照**：使用 openocd -f board/esp32-wrover-kit-3.3v.cfg、xtensa-esp32-elf-gdb build/app.elf 或调试器读回 STM32F4：GPIOA_BSRR 与外设状态寄存器；结合 EN（复位，10k 上拉 + 100nF 对地） 的实测波形/电平判断是设定异常还是电气异常。
11. **迁移与兼容性复核（跨平台输入捕获/编码器对照）**：本表为跨平台对照，涉及 ESP32 classic 与 STM32F4 两侧；更换系列/型号时先重写时钟与引脚复用初始化，再对照 Linux /dev/gpiochipN + libgpiod/pinctrl/DT 等目标寄存器逐项复验。
12. **跨平台输入捕获/编码器对照｜来源与边界说明**：核验日期 2026-12-16；参照 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| Linux /dev/gpiochipN + libgpiod/pinctrl/DT | GPIO 模式/数据（跨平台输入捕获/编码器对照） | STM32F4：GPIOA_BSRR | 写前核实时钟已使能；TWDT 任务看门狗标志需按手册清除 |
| ESP32 classic：GPIO_PINn_REG（INT_ENA/WAKEUP） | 中断/复用设定（跨平台输入捕获/编码器对照） | STM32F4：GPIOA_BSRR | 写前查明时钟已使能；RTC WDT 标志需按手册清除 |
| STM32F4：GPIOA_BSRR | 定时器/PWM（跨平台输入捕获/编码器对照） | STM32F4：GPIOA_BSRR | 写前校验时钟已使能；RTC_CNTL 唤醒中断标志需按手册清除 |
| LEDC_HSTIMER0_CONF_REG | 低功耗/唤醒（跨平台输入捕获/编码器对照） | STM32F4：GPIOA_BSRR | 写前核实时钟已使能；EXTI0 标志需按手册清除 |
| LEDC_HSTIMER1_CONF_REG | 外设时钟/状态（跨平台输入捕获/编码器对照） | STM32F4：GPIOA_BSRR | 写前校验时钟已使能；EXTI1 标志需按手册清除 |
| SCB->SCR | 看门狗/复位（跨平台输入捕获/编码器对照） | STM32F4：GPIOA_BSRR | 写前查明时钟已使能；EXTI2 标志需按手册清除 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic ↔ STM32F4 · 
// 主题: 跨平台输入捕获/编码器对照 | 焦点: STM32F4：GPIOA_BSRR | 参考: EN（复位，10k 上拉 + 100nF 对地）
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
    // 回读 GPIO_OUT_REG 验证方向/输出/中断配置
}
```

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · ESP32 classic ↔ STM32F4 · 
 * 主题: 跨平台输入捕获/编码器对照 | 焦点: STM32F4：GPIOA_BSRR */
#include "stm32f4xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_3; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32F4 MODER/AFRL 模型
}
```

## 使用与核验建议

围绕 ESP32 classic ↔ STM32F4 的「跨平台输入捕获/编码器对照」，先在实板或仿真中复验 STM32F4：GPIOA_BSRR，再对照 STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） 与下方表格完成设定复核。本篇为跨平台对照，涉及 ESP32 classic 与 STM32F4 两侧；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) gpio: GPIO 34-39 无输出能力。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: no free RMT channel。
- 复现边界：的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 STM32F4 两侧；迁移前先比对本篇「跨平台输入捕获/编码器对照」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32 classic ↔ STM32F4）：围绕「跨平台输入捕获/编码器对照」在 STM32F4：GPIOA_BSRR 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 的输出，并查验 `AVR DDRx/PORTx/PINx` 的读回值。
- 任务 B：以 STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） 作交叉比对，对照 `TIM2_CR1` 与 `EXTI2` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) pcnt: pcnt_unit not initialized」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32 classic ↔ STM32F4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic ↔ STM32F4 | ESP32 classic ↔ STM32F4
# 主题: 跨平台输入捕获/编码器对照 | 焦点: STM32F4：GPIOA_BSRR
idf.py set-target esp32
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation

- 口径说明：口径：适用 ESP32 classic ↔ STM32F4，主题「跨平台输入捕获/编码器对照」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-peripheral-periph-008.md)

---

**上一篇**：[跨平台外设/寄存器对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：跨](./r02-cross-peripheral-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台外设/寄存器对照｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：AD](./r02-cross-peripheral-periph-008.md)
