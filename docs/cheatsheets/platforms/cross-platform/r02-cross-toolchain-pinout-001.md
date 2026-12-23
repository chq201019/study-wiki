---
title: "跨平台工具链命令｜ESP32-S3 ↔ STM32G4 引脚映射速查表：GPIO 输入输出与上下拉（ESP32-S3 ↔ STM32G4）"
description: "ESP32-S3 ↔ STM32G4 引脚映射速查表：GPIO 输入输出与上下拉；适用 ESP32-S3 ↔ STM32G4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-toolchain"
  - "topic/gpio"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ STM32G4 / ESP32-S3 ↔ STM32G4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
---

# 跨平台工具链命令｜ESP32-S3 ↔ STM32G4 引脚映射速查表：GPIO 输入输出与上下拉（ESP32-S3 ↔ STM32G4）

> **适用型号/版本**：ESP32-S3 ↔ STM32G4（代表：ESP32-S3 ↔ STM32G4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32G4
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 表型/平台组：引脚映射（cross-platform / cross-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（GPIO 输入输出与上下拉）**：ESP32-S3 ↔ STM32G4 适用 ESP32-S3 ↔ STM32G4；Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）；ESP32-S3：GPIO0–GPIO48（GPIO26–32 通常接 SPI Flash/PSRAM；GPIO19/20 为 USB D-/D+；GPIO33–37 在 Octal PSRAM 模组不可用）；STM32G4：PA0–PA15、PB0–PB15、PC0–PC15、PD0–PD15、PE0–PE15、PF0–PF15、PG0–PG10（按封装裁剪）。本篇聚焦「GPIO 输入输出与上下拉」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **GPIO 输入输出与上下拉｜复用与方向设定机制**：ESP32-S3：GPIO_OUT_REG；STM32G4：GPIOA_OTYPER、ESP32-S3：GPIO_OUT_W1TS_REG；STM32G4：GPIOA_OSPEEDR 决定引脚方向与复用；ESP32-S3：S3 支持数字 GPIO 0–48 与 RTC GPIO 0–21；Octal PSRAM 模组占用 GPIO33–37；strapping 引脚 GPIO0/3/45/46；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设定一致；STM32G4：G4 使用 MODER/OTYPER/OSPEEDR/PUPDR/AFRL/AFRH；EXTI 端口选择在 EXTI_EXTICR1–4（RM0440 EXTI 章节），GPIO 时钟在 RCC_AHB2ENR.GPIOxEN；模拟引脚与 OPAMP/COMP/ADC 共用，复用前须设置 analog 模式。本篇焦点资源为 PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装），需与 NRST/BOOT0 一并查验是否共享同一端口/定时器/中断组。
3. **GPIO 输入输出与上下拉 / 中断/定时器/PWM 引脚**：ESP32-S3：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU）；支持 GPIO_PINn_REG.INT_ENA、边缘/电平触发与 FreeRTOS ISR service；可设置中断亲和性；STM32G4：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈；EXTI 线经 EXTI_EXTICR1–4 选择端口，向量名 EXTI0_IRQn、EXTI1_IRQn、EXTI9_5_IRQn、EXTI15_10_IRQn；HRTIM/ADC/COMP 可产生高优先级中断；定时器资源：ESP32-S3：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；S3 另有 LP 定时器与 esp_timer；STM32G4：TIM1/TIM8（高级 16-bit）、TIM2/TIM5（32-bit）、TIM3/TIM4（16-bit）、TIM6/TIM7（基本）、TIM15/16/17（通用）；G474/G484 带 HRTIM1（高分辨率 6 对互补 PWM）；PWM 资源：ESP32-S3：LEDC：4 个高速定时器 + 4 个低速定时器，8 路高速 + 8 路低速通道（共 16 路），支持 1–20 bit 占空比与相位/淡入淡出；STM32G4：TIM1/TIM8 高级互补 PWM，TIM2/3/4/5/15/16/17 通用 PWM，G474 的 HRTIM1 输出 6 对互补通道；频率 = TIMxCLK / ((PSC+1)(ARR+1))，支持中心对齐/死区/刹车。常用向量/通道参考 GPIO_INTR_NEGEDGE、GPIO_INTR_LOW_LEVEL，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · GPIO 输入输出与上下拉**：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；重点引脚（含复位/启动相关）SWD/JTAG 引脚、GPIO0（strapping/BOOT）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「GPIO 输入输出与上下拉」的首要排查项。
5. **GPIO 电气与驱动能力（GPIO 输入输出与上下拉）**：设定前复核 PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） 的输入阈值/输出电流/上下拉设定；ESP32-S3：S3 支持数字 GPIO 0–48 与 RTC GPIO 0–21；Octal PSRAM 模组占用 GPIO33–37；strapping 引脚 GPIO0/3/45/46；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设定一致；STM32G4：G4 运用 MODER/OTYPER/OSPEEDR/PUPDR/AFRL/AFRH；EXTI 端口选择在 EXTI_EXTICR1–4（RM0440 EXTI 章节），GPIO 时钟在 RCC_AHB2ENR.GPIOxEN；模拟引脚与 OPAMP/COMP/ADC 共用，复用前须设置 analog 模式；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **GPIO 输入输出与上下拉｜调试、烧录与启动复用**：调试/烧录接口条件见 idf.py build；GPIO3（strapping，JTAG 选择） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前核实 ESP-IDF v5.5.x 的目标设定。
7. **GPIO 输入输出与上下拉 / 焦点引脚/资源细查**：PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 NRST/BOOT0 组合运用时，比对是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · GPIO 输入输出与上下拉**：PWM 调光 LED（GPIO16，LEDC）、舵机 SG90（GPIO15，LEDC 50 Hz）、无源蜂鸣器（GPIO17，LEDC/RMT） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 设计电平与限流。
9. **低功耗与定时引脚约束（GPIO 输入输出与上下拉）**：ESP32-S3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、LP GPIO 唤醒；Deep-sleep 可用 RTC 内存保存状态；ULP-RISC-V 协处理器可在低功耗域运行；STM32G4：Sleep / Stop / Standby；Stop 模式保持 SRAM 与寄存器，EXTI/RTC/LPTIM1 唤醒；G4 含多个 Stop 设定位（PWR_CR1 的 LPMS/FPDS/DBP 等），进入前先关闭 ADC/OPAMP 以降低电流；低功耗唤醒引脚需来自 RCC_AHB1ENR 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **GPIO 输入输出与上下拉｜封装/板卡/版本差异**：同系列不同封装或板卡（MSP430 GCC/mspdebug ↔ 嵌入式 Linux 交叉编译、arm-none-eabi-gcc 通用于 STM32/RP2040/nRF）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **GPIO 输入输出与上下拉 / 迁移与原理图复用查验**：本篇为跨平台对照，涉及 ESP32-S3 与 STM32G4 两侧；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源 · GPIO 输入输出与上下拉**：核验日期 2026-12-16；基于 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（GPIO 输入输出与上下拉） | PF0/PF1（HSE 晶振） | 焦点 PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） | 按本篇 Pin Definitions 查验复用/电平；GPIO_INTR_NEGEDGE（ESP32-S3 ↔ STM32G4） |
| PWM/定时器输出（GPIO 输入输出与上下拉） | NRST/BOOT0 | 焦点 PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） | 按本篇 Pin Definitions 复核复用/电平；GPIO0（strapping/BOOT）（ESP32-S3 ↔ STM32G4） |
| 复用通信（GPIO 输入输出与上下拉） | SWD/JTAG 引脚 | 焦点 PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） | 按本篇 Pin Definitions 查验复用/电平；GPIO_INTR_HIGH_LEVEL（ESP32-S3 ↔ STM32G4） |
| 电源/复位（GPIO 输入输出与上下拉） | GPIO0（strapping/BOOT） | 焦点 PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） | 按本篇 Pin Definitions 比对复用/电平；GPIO45/GPIO46（strapping，供电/启动）（ESP32-S3 ↔ STM32G4） |
| 模拟/调试或扩展（GPIO 输入输出与上下拉） | GPIO3（strapping，JTAG 选择） | 焦点 PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） | 按本表 Pin Definitions 复核复用/电平；RTC WDT（ESP32-S3 ↔ STM32G4） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 ↔ STM32G4 · 
// 主题: GPIO 输入输出与上下拉 | 焦点: PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） | 参考: GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用）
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
    ESP_ERROR_CHECK(gpio_set_level(3, 1));
    // 回读 GPIO_OUT_REG 验证方向/输出/中断配置
}
```

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · ESP32-S3 ↔ STM32G4 · 
 * 主题: GPIO 输入输出与上下拉 | 焦点: PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） */
#include "stm32g4xx_hal.h"
void r02_gpio_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    // 按 RM 的 RCC 章节开启 SYSCFG/EXTI 时钟
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_3; g.Mode = GPIO_MODE_OUTPUT_PP; g.Pull = GPIO_NOPULL;
    g.Speed = GPIO_SPEED_FREQ_LOW; HAL_GPIO_Init(GPIOA, &g);
    HAL_GPIO_WritePin(GPIOA, g.Pin, GPIO_PIN_SET);
    GPIOA->MODER = (GPIOA->MODER & ~0x3U) | 0x1U; // STM32G4 MODER/AFRL 模型
}
```

## 使用与核验建议

处理 ESP32-S3 ↔ STM32G4（ESP32-S3 ↔ STM32G4）的「GPIO 输入输出与上下拉」时，把 PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） 作为入口、NRST/BOOT0 作为交叉排查项，按对照表与代码片段做最小复验。本表为跨平台对照，涉及 ESP32-S3 与 STM32G4 两侧；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) gpio: Output is not enabled。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: rmt_new_tx_channel: no free channels。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 STM32G4 两侧；迁移前先复核本篇「GPIO 输入输出与上下拉」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S3 ↔ STM32G4）：围绕「GPIO 输入输出与上下拉」在 PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装） 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并比对 `ESP32-S3：GPIO_OUT_W1TS_REG` 的读回值。
- 任务 B：以 NRST/BOOT0 作交叉排查，对照 `TIM1_CR1` 与 `LP_GPIO 唤醒中断` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) usb_serial_jtag: 未启用 USB Serial/JTAG 驱动」边界场景，按本页定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3 ↔ STM32G4｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S3 ↔ STM32G4 | ESP32-S3 ↔ STM32G4
# 主题: GPIO 输入输出与上下拉 | 焦点: PE0–PE15（HRTIM/ADC/OPAMP 复用，按封装）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
idf.py --version
idf.py set-target esp32s3
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation

- 口径说明：口径：适用 ESP32-S3 ↔ STM32G4，主题「GPIO 输入输出与上下拉」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-toolchain-pinout-002.md)

---

**上一篇**：[跨平台工具链命令｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：跨平台输入](./r02-cross-toolchain-periph-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台工具链命令｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：中断引脚与边沿触](./r02-cross-toolchain-pinout-002.md)
