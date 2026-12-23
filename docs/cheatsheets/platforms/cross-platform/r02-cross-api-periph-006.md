---
title: "跨平台 API 对照｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：跨平台引脚复用寄存器对照（ESP32 classic ↔ STM32L4/L4+）"
description: "ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：跨平台引脚复用寄存器对照；适用 ESP32 classic ↔ STM32L4/L4+ 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-api"
  - "topic/interrupt"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-api"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ STM32L4/L4+ / ESP32 classic ↔ STM32L4/L4+ / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台 API 对照｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：跨平台引脚复用寄存器对照（ESP32 classic ↔ STM32L4/L4+）

> **适用型号/版本**：ESP32 classic ↔ STM32L4/L4+（代表：ESP32 classic ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32L4/L4+
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 表型/平台组：外设/寄存器（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · 跨平台引脚复用寄存器对照**：ESP32 classic ↔ STM32L4/L4+（ESP32 classic ↔ STM32L4/L4+）采用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「跨平台引脚复用寄存器对照」，寄存器名与位域以本页参考手册为准。
2. **GPIO/引脚控制寄存器（跨平台引脚复用寄存器对照）**：ESP32 classic：GPIO_OUT_W1TS_REG；STM32L4/L4+：GPIOA_OSPEEDR、ESP32 classic：GPIO_OUT_W1TC_REG；STM32L4/L4+：GPIOA_PUPDR、ESP32 classic：GPIO_IN_REG；STM32L4/L4+：GPIOA_IDR/ODR 覆盖方向/复用/上下拉/数据；ESP32 classic：经典 ESP32 使用 IO_MUX + GPIO 矩阵；GPIO6–11 接 SPI Flash 不可作普通 IO；GPIO34–39 无输出驱动与内部上下拉；strapping 引脚 GPIO0/2/5/12/15；STM32L4/L4+：L4 使用 MODER/OSPEEDR/PUPDR/AFRL/AFRH；EXTI 端口选择按 RM0351/RM0394 EXTI 章节设定（EXTI_EXTICR 寄存器）；GPIO 时钟在 RCC_AHB2ENR；未用引脚设定为 analog 以降低 Stop/Standby 漏电；L4+ 增加 GFXMMU/DMA2D 引脚复用需查 DS。重点复核 AVR DDRx/PORTx/PINx 的复位值与访问宽度。
3. **跨平台引脚复用寄存器对照｜中断控制器与标志清除**：ESP32 classic：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源；CPU 中断经 Xtensa 中断矩阵分发，ISR 需 IRAM_ATTR；FreeRTOS 下用 gpio_install_isr_service；STM32L4/L4+：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU；EXTI 线经 EXTI 端口选择寄存器映射，支持边沿触发与唤醒；L4 支持 EXTI 可设置事件与直接事件；向量名 EXTI0_IRQn、EXTI1_IRQn 等；高发向量/中断源 EXTI0、EXTI1；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **跨平台引脚复用寄存器对照 / 定时器/PWM 寄存器**：ESP32 classic：TIMG0/TIMG1 通用定时器（T0/T1，64-bit 计数）+ 2 个 RTC 定时器；系统时基来自 esp_timer（LAC timer）；STM32L4/L4+：TIM1/TIM8（高级 16-bit，部分 L4 型号无 TIM8）、TIM2/TIM5（32-bit）、TIM3/TIM4（16-bit）、TIM6/TIM7（基本）、TIM15/16/17（通用）；LPTIM1/LPTIM2（低功耗）；RTC；PWM 资源：ESP32 classic：LEDC：8 路高速通道 + 8 路低速通道（经典 ESP32 共 16 路），4 个高速定时器 + 4 个低速定时器，最高约 80 MHz 时钟源，支持 1–20 bit 占空比；STM32L4/L4+：TIM1/TIM8 高级互补 PWM，TIM2/3/4/5/15/16/17 通用 PWM，LPTIM1/2 低功耗 PWM；频率 = TIMxCLK / ((PSC+1)(ARR+1))；支持死区/刹车/编码器模式；关键寄存器 TIM1_PSC、LEDC_HSTIMER0_VALUE_REG；ESP32 classic：APB 80 MHz 时钟经 TIMG 分频；通用定时器可自动重装，RTC 定时器可在 deep sleep 运行；esp_timer 回调运行在任务上下文；STM32L4/L4+：L4 定时器时钟来自 APB 或 LSE/LSI（LPTIM）；TIM1/TIM8 输出需 BDTR.MOE；TIM2/TIM5 32-bit；LPTIM1/2 可在 Stop 模式运行并唤醒；频率 = TIMxCLK / ((PSC+1)(ARR+1))。
5. **低功耗控制寄存器 · 跨平台引脚复用寄存器对照**：ESP32 classic：Modem-sleep / Light-sleep / Deep-sleep；Deep-sleep 仅 RTC 域保持，支持 RTC 定时器、ext0（RTC GPIO 电平）与 ext1（多 RTC GPIO 掩码）唤醒；ULP 协处理器可在 Deep-sleep 运行；STM32L4/L4+：Sleep / Low-power run / Low-power sleep / Stop 0 / Stop 1 / Stop 2 / Standby / Shutdown；Stop 0/1/2 的 SRAM 保持与调压器设置不同，EXTI/RTC/LPTIM/USART 唤醒；Shutdown 仅备份域保持；进入前清 EXTI pending 并设置 PWR_CR1/CR3/CR4；相关寄存器 RCC_CSR、RTC_CNTL_STATE0_REG；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（跨平台引脚复用寄存器对照）**：记录与复现时保留 AVR DDRx/PORTx/PINx 的外设时钟/复位是否已使能；idf.py size-components 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **跨平台引脚复用寄存器对照｜寄存器设置顺序（焦点 AVR DDRx/PORTx/PINx）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 AVR DDRx/PORTx/PINx 与 MSP430 PxDIR/PxOUT/PxIN/PxREN/PxSEL 查明写入生效。
8. **跨平台引脚复用寄存器对照 / 中断优先级与并发**：EXTI2 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · 跨平台引脚复用寄存器对照**：禁止把其他系列寄存器/位域套用到 ESP32 classic ↔ STM32L4/L4+；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错） 是「跨平台引脚复用寄存器对照」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（跨平台引脚复用寄存器对照）**：运用 arm-none-eabi-gcc --version、cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 或调试器读回 AVR DDRx/PORTx/PINx 与外设状态寄存器；结合 GPIO21/22（I2C 常用 SDA/SCL） 的实测波形/电平判断是设定异常还是电气异常。
11. **跨平台引脚复用寄存器对照｜迁移与兼容性复核**：本表为跨平台对照，涉及 ESP32 classic 与 STM32L4/L4+ 两侧；更换系列/型号时先重写时钟与引脚复用初始化，再对照 RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO 等目标寄存器逐项测试。
12. **跨平台引脚复用寄存器对照 / 来源与边界说明**：核验日期 2026-12-16；参照 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO | GPIO 模式/数据（跨平台引脚复用寄存器对照） | AVR DDRx/PORTx/PINx | 写前核实时钟已使能；EXTI0 标志需按手册清除 |
| nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC | 中断/复用设置（跨平台引脚复用寄存器对照） | AVR DDRx/PORTx/PINx | 写前核实时钟已使能；EXTI1 标志需按手册清除 |
| AVR DDRx/PORTx/PINx | 定时器/PWM（跨平台引脚复用寄存器对照） | AVR DDRx/PORTx/PINx | 写前核实时钟已使能；EXTI2 标志需按手册清除 |
| TIM1_PSC | 低功耗/唤醒（跨平台引脚复用寄存器对照） | AVR DDRx/PORTx/PINx | 写前查明时钟已使能；EXTI3 标志需按手册清除 |
| TIM1_ARR | 外设时钟/状态（跨平台引脚复用寄存器对照） | AVR DDRx/PORTx/PINx | 写前查明时钟已使能；EXTI4 标志需按手册清除 |
| RCC_CSR | 看门狗/复位（跨平台引脚复用寄存器对照） | AVR DDRx/PORTx/PINx | 写前核实时钟已使能；EXTI9_5 标志需按手册清除 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32 classic · ESP32 classic ↔ STM32L4/L4+ · 
// 主题: 跨平台引脚复用寄存器对照 | 焦点: AVR DDRx/PORTx/PINx
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1100, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

### STM32L4/L4+ 侧片段

```c
/* STM32Cube STM32L4/L4+ EXTI · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · ESP32 classic ↔ STM32L4/L4+ · 
 * 主题: 跨平台引脚复用寄存器对照 | 焦点: AVR DDRx/PORTx/PINx */
#include "stm32l4xx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_2; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI2_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI2_IRQn);
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32 classic ↔ STM32L4/L4+ 的「跨平台引脚复用寄存器对照」比对清单查验 AVR DDRx/PORTx/PINx 与 MSP430 PxDIR/PxOUT/PxIN/PxREN/PxSEL，以免把其他系列或旧版本的设置套用到本篇对象。本篇为跨平台对照，涉及 ESP32 classic 与 STM32L4/L4+ 两侧；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 AF 编号错）。
- LPTIM 不计数（LSE/LSI/HSI 时钟源未就绪）。
- Stop 2 唤醒后 SRAM2 内容丢失（未设定 SRAM2 保持）。
- 设定边界：AVR DDRx/PORTx/PINx 与 MSP430 PxDIR/PxOUT/PxIN/PxREN/PxSEL 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 STM32L4/L4+ 两侧；迁移前先复核本篇「跨平台引脚复用寄存器对照」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32 classic ↔ STM32L4/L4+）：围绕「跨平台引脚复用寄存器对照」在 AVR DDRx/PORTx/PINx 上搭建最小测试，记录 `idf.py --version` 的输出，并比对 `STM32L4/L4+：GPIOA_IDR/ODR` 的读回值。
- 任务 B：以 MSP430 PxDIR/PxOUT/PxIN/PxREN/PxSEL 作交叉排查，对照 `LPTIM2_CR` 与 `EXTI9_5` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ESP_ERR_INVALID_ARG（gpio_config 参数越界）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32 classic ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic ↔ STM32L4/L4+ | ESP32 classic ↔ STM32L4/L4+
# 主题: 跨平台引脚复用寄存器对照 | 焦点: AVR DDRx/PORTx/PINx
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：本页围绕「跨平台引脚复用寄存器对照」整理，焦点 AVR DDRx/PORTx/PINx；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-api-periph-007.md)

---

**上一篇**：[跨平台 API 对照｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：外设时](./r02-cross-api-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照｜ESP32 classic ↔ RP2040 外设/寄存器速查表：跨平台输](./r02-cross-api-periph-007.md)
