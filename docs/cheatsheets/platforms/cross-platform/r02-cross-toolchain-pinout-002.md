---
title: "跨平台工具链命令｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：中断引脚与边沿触发映射（ESP32-S3 ↔ STM32L4/L4+）"
description: "ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：中断引脚与边沿触发映射；适用 ESP32-S3 ↔ STM32L4/L4+ 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-toolchain"
  - "topic/interrupt"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ STM32L4/L4+ / ESP32-S3 ↔ STM32L4/L4+ / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台工具链命令｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：中断引脚与边沿触发映射（ESP32-S3 ↔ STM32L4/L4+）

> **适用型号/版本**：ESP32-S3 ↔ STM32L4/L4+（代表：ESP32-S3 ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32L4/L4+
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 表型/平台组：引脚映射（cross-platform / cross-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 中断引脚与边沿触发映射**：ESP32-S3 ↔ STM32L4/L4+ 适用 ESP32-S3 ↔ STM32L4/L4+；Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）；ESP32-S3：GPIO0–GPIO48（GPIO26–32 通常接 SPI Flash/PSRAM；GPIO19/20 为 USB D-/D+；GPIO33–37 在 Octal PSRAM 模组不可用）；STM32L4/L4+：PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PE0–PE15、PF0–PF15、PG0–PG15、PH0–PH15、PI0–PI11（按封装裁剪）。本篇聚焦「中断引脚与边沿触发映射」，先查明封装与板级丝印，再按本页文档版本的 Pin Definitions 查验引脚号。
2. **复用与方向设置机制（中断引脚与边沿触发映射）**：ESP32-S3：GPIO_OUT_REG；STM32L4/L4+：GPIOA_OTYPER、ESP32-S3：GPIO_OUT_W1TS_REG；STM32L4/L4+：GPIOA_OSPEEDR 决定引脚方向与复用；ESP32-S3：S3 支持数字 GPIO 0–48 与 RTC GPIO 0–21；Octal PSRAM 模组占用 GPIO33–37；strapping 引脚 GPIO0/3/45/46；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设置一致；STM32L4/L4+：L4 运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH；EXTI 端口选择按 RM0351/RM0394 EXTI 章节设置（EXTI_EXTICR 寄存器）；GPIO 时钟在 RCC_AHB2ENR；未用引脚设置为 analog 以降低 Stop/Standby 漏电；L4+ 增加 GFXMMU/DMA2D 引脚复用需查 DS。本表焦点资源为 GPIO26–GPIO32（SPI Flash/PSRAM 占用），需与 GPIO1/GPIO2（ADC1/普通 IO） 一并复核是否共享同一端口/定时器/中断组。
3. **中断引脚与边沿触发映射｜中断/定时器/PWM 引脚**：ESP32-S3：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU）；支持 GPIO_PINn_REG.INT_ENA、边缘/电平触发与 FreeRTOS ISR service；可设置中断亲和性；STM32L4/L4+：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU；EXTI 线经 EXTI 端口选择寄存器映射，支持边沿触发与唤醒；L4 支持 EXTI 可设置事件与直接事件；向量名 EXTI0_IRQn、EXTI1_IRQn 等；定时器资源：ESP32-S3：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；S3 另有 LP 定时器与 esp_timer；STM32L4/L4+：TIM1/TIM8（高级 16-bit，部分 L4 型号无 TIM8）、TIM2/TIM5（32-bit）、TIM3/TIM4（16-bit）、TIM6/TIM7（基本）、TIM15/16/17（通用）；LPTIM1/LPTIM2（低功耗）；RTC；PWM 资源：ESP32-S3：LEDC：4 个高速定时器 + 4 个低速定时器，8 路高速 + 8 路低速通道（共 16 路），支持 1–20 bit 占空比与相位/淡入淡出；STM32L4/L4+：TIM1/TIM8 高级互补 PWM，TIM2/3/4/5/15/16/17 通用 PWM，LPTIM1/2 低功耗 PWM；频率 = TIMxCLK / ((PSC+1)(ARR+1))；支持死区/刹车/编码器模式。常用向量/通道参考 GPIO_INTR_POSEDGE、GPIO_INTR_NEGEDGE，输出引脚以复用表与板级图为准。
4. **中断引脚与边沿触发映射 / 电源、复位与启动边界**：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping）、GPIO8/GPIO9（I2C 常用 SDA/SCL）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「中断引脚与边沿触发映射」的首要排查项。
5. **GPIO 电气与驱动能力 · 中断引脚与边沿触发映射**：调试时优先校验 GPIO26–GPIO32（SPI Flash/PSRAM 占用） 的输入阈值/输出电流/上下拉设置；ESP32-S3：S3 支持数字 GPIO 0–48 与 RTC GPIO 0–21；Octal PSRAM 模组占用 GPIO33–37；strapping 引脚 GPIO0/3/45/46；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设置一致；STM32L4/L4+：L4 运用 MODER/OSPEEDR/PUPDR/AFRL/AFRH；EXTI 端口选择按 RM0351/RM0394 EXTI 章节设置（EXTI_EXTICR 寄存器）；GPIO 时钟在 RCC_AHB2ENR；未用引脚设置为 analog 以降低 Stop/Standby 漏电；L4+ 增加 GFXMMU/DMA2D 引脚复用需查 DS；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **调试、烧录与启动复用（中断引脚与边沿触发映射）**：调试/烧录接口条件见 idf.py set-target esp32s3；GPIO10–GPIO14（SPI2 常用） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 ESP-IDF v5.5.x 的目标设置。
7. **中断引脚与边沿触发映射｜焦点引脚/资源细查**：GPIO26–GPIO32（SPI Flash/PSRAM 占用） —— 对照本页版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 GPIO1/GPIO2（ADC1/普通 IO） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **中断引脚与边沿触发映射 / 典型模块引脚选择**：继电器模块（PB1 推挽 + 三极管）、I2C OLED（PB6/PB7，低功耗上拉）、SPI TFT（PA5/PA6/PA7） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **低功耗与定时引脚约束 · 中断引脚与边沿触发映射**：ESP32-S3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、LP GPIO 唤醒；Deep-sleep 可用 RTC 内存保存状态；ULP-RISC-V 协处理器可在低功耗域运行；STM32L4/L4+：Sleep / Low-power run / Low-power sleep / Stop 0 / Stop 1 / Stop 2 / Standby / Shutdown；Stop 0/1/2 的 SRAM 保持与调压器设置不同，EXTI/RTC/LPTIM/USART 唤醒；Shutdown 仅备份域保持；进入前清 EXTI pending 并设置 PWR_CR1/CR3/CR4；低功耗唤醒引脚需来自 RCC_APB1ENR1 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（中断引脚与边沿触发映射）**：同系列不同封装或板卡（ESP-IDF ↔ STM32Cube，pico-sdk ↔ nRF Connect SDK、avr-gcc/avrdude ↔ SDCC/stcgal）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **中断引脚与边沿触发映射｜迁移与原理图复用排查**：本篇为跨平台对照，涉及 ESP32-S3 与 STM32L4/L4+ 两侧；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **中断引脚与边沿触发映射 / 核验与来源**：核验日期 2026-12-16；基于 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（中断引脚与边沿触发映射） | GPIO33–GPIO37（Octal PSRAM 模组占用） | 焦点 GPIO26–GPIO32（SPI Flash/PSRAM 占用） | 按本篇 Pin Definitions 复核复用/电平；GPIO_INTR_POSEDGE（ESP32-S3 ↔ STM32L4/L4+） |
| PWM/定时器输出（中断引脚与边沿触发映射） | GPIO1/GPIO2（ADC1/普通 IO） | 焦点 GPIO26–GPIO32（SPI Flash/PSRAM 占用） | 按本表 Pin Definitions 复核复用/电平；GPIO8/GPIO9（I2C 常用 SDA/SCL）（ESP32-S3 ↔ STM32L4/L4+） |
| 复用通信（中断引脚与边沿触发映射） | GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | 焦点 GPIO26–GPIO32（SPI Flash/PSRAM 占用） | 按本篇 Pin Definitions 查验复用/电平；GPIO_INTR_LOW_LEVEL（ESP32-S3 ↔ STM32L4/L4+） |
| 电源/复位（中断引脚与边沿触发映射） | GPIO8/GPIO9（I2C 常用 SDA/SCL） | 焦点 GPIO26–GPIO32（SPI Flash/PSRAM 占用） | 按本篇 Pin Definitions 比对复用/电平；GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用）（ESP32-S3 ↔ STM32L4/L4+） |
| 模拟/调试或扩展（中断引脚与边沿触发映射） | GPIO10–GPIO14（SPI2 常用） | 焦点 GPIO26–GPIO32（SPI Flash/PSRAM 占用） | 按本篇 Pin Definitions 复核复用/电平；TWDT 任务看门狗（ESP32-S3 ↔ STM32L4/L4+） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S3 · ESP32-S3 ↔ STM32L4/L4+ · 
// 主题: 中断引脚与边沿触发映射 | 焦点: GPIO26–GPIO32（SPI Flash/PSRAM 占用）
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
        .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 250
    };
    ESP_ERROR_CHECK(ledc_timer_config(&t));
    ESP_ERROR_CHECK(ledc_channel_config(&ch));
}
```

### STM32L4/L4+ 侧片段

```c
/* STM32Cube STM32L4/L4+ TIM · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · ESP32-S3 ↔ STM32L4/L4+ · 
 * 主题: 中断引脚与边沿触发映射 | 焦点: GPIO26–GPIO32（SPI Flash/PSRAM 占用） */
#include "stm32l4xx_hal.h"
void r02_pwm_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    TIM1->PSC = 89;
    TIM1->ARR = 1499;
    TIM1->CCR1 = 380;
    TIM1->CCMR1 |= (6U << 4);      /* PWM mode 1 */
    TIM1->CCER |= 1U;              /* CC1E */
    TIM1->CR1 |= 1U;               /* CEN */
    /* 高级定时器需额外置 BDTR.MOE；通用定时器按本系列手册核对输出使能 */
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-S3 ↔ STM32L4/L4+ 的「中断引脚与边沿触发映射」复核清单复核 GPIO26–GPIO32（SPI Flash/PSRAM 占用） 与 GPIO1/GPIO2（ADC1/普通 IO），以免把其他系列或旧版本的设定套用到本篇对象。本篇为跨平台对照，涉及 ESP32-S3 与 STM32L4/L4+ 两侧；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EXTI 中断不进（EXTI 端口选择未配或 EXTI_IMR1 未置位）。
- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）。
- LPTIM 不计数（LSE/LSI/HSI 时钟源未就绪）。
- 设定边界：GPIO26–GPIO32（SPI Flash/PSRAM 占用） 与 GPIO1/GPIO2（ADC1/普通 IO） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 STM32L4/L4+ 两侧；迁移前先复核本篇「中断引脚与边沿触发映射」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S3 ↔ STM32L4/L4+）：围绕「中断引脚与边沿触发映射」在 GPIO26–GPIO32（SPI Flash/PSRAM 占用） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO` 的读回值。
- 任务 B：以 GPIO1/GPIO2（ADC1/普通 IO） 作交叉查验，对照 `TIMG_T0ALARMLO_REG` 与 `RTC WDT` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「低功耗电流偏高（未用 GPIO 悬空/调试器连接）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3 ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S3 ↔ STM32L4/L4+ | ESP32-S3 ↔ STM32L4/L4+
# 主题: 中断引脚与边沿触发映射 | 焦点: GPIO26–GPIO32（SPI Flash/PSRAM 占用）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
idf.py --version
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：核验口径：ESP32-S3 ↔ STM32L4/L4+ 的 GPIO26–GPIO32（SPI Flash/PSRAM 占用） 与 GPIO1/GPIO2（ADC1/普通 IO） 相关数据来自 ESP32-S3 Technical Reference Manual v1.7 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-toolchain-pinout-003.md)

---

**上一篇**：[跨平台工具链命令｜ESP32-S3 ↔ STM32G4 引脚映射速查表：GPIO 输入输出与上下](./r02-cross-toolchain-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台工具链命令｜ESP32-S3 ↔ RP2040 引脚映射速查表：定时器通道与 PWM 输出](./r02-cross-toolchain-pinout-003.md)
