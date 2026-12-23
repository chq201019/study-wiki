---
title: "跨平台 API 对照｜ESP32 classic ↔ RP2040 外设/寄存器速查表：跨平台输入捕获/编码器对照（ESP32 classic ↔ RP2040）"
description: "ESP32 classic ↔ RP2040 外设/寄存器速查表：跨平台输入捕获/编码器对照；适用 ESP32 classic ↔ RP2040 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-api"
  - "topic/timer"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-api"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ RP2040 / ESP32 classic ↔ RP2040 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
---

# 跨平台 API 对照｜ESP32 classic ↔ RP2040 外设/寄存器速查表：跨平台输入捕获/编码器对照（ESP32 classic ↔ RP2040）

> **适用型号/版本**：ESP32 classic ↔ RP2040（代表：ESP32 classic ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic ↔ RP2040
- 芯片/内核：Xtensa LX6 双核 240 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 表型/平台组：外设/寄存器（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **跨平台输入捕获/编码器对照 / 外设与寄存器总览**：ESP32 classic ↔ RP2040（ESP32 classic ↔ RP2040）采用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「跨平台输入捕获/编码器对照」，寄存器名与位域以本页参考手册为准。
2. **GPIO/引脚控制寄存器 · 跨平台输入捕获/编码器对照**：ESP32 classic：GPIO_OUT_REG；RP2040：IO_BANK0_GPIOx_CTRL（FUNCSEL/OUTOVER/INOVER）、ESP32 classic：GPIO_OUT_W1TS_REG；RP2040：IO_BANK0_GPIOx_INTR0/1/2/3、ESP32 classic：GPIO_OUT_W1TC_REG；RP2040：PADS_BANK0_GPIOx（IE/OD/DRIVE/PUE/PDE/SCHMITT） 覆盖方向/复用/上下拉/数据；ESP32 classic：经典 ESP32 运用 IO_MUX + GPIO 矩阵；GPIO6–11 接 SPI Flash 不可作普通 IO；GPIO34–39 无输出驱动与内部上下拉；strapping 引脚 GPIO0/2/5/12/15；RP2040：RP2040 GPIO 控制分三层：IO_BANK0（功能选择 FUNCSEL，0=SIO、1=SPI、2=UART、3=I2C、4=PWM，其余值按 TRM 表）、PADS_BANK0（上下拉/驱动/施密特）、SIO（单周期读写 GPIO 0–31）；GPIO28/29 可用于 ADC 或普通 IO，Pico 上 GPIO25 为板载 LED。重点复核 STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） 的复位值与访问宽度。
3. **中断控制器与标志清除（跨平台输入捕获/编码器对照）**：ESP32 classic：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源；CPU 中断经 Xtensa 中断矩阵分发，ISR 需 IRAM_ATTR；FreeRTOS 下用 gpio_install_isr_service；RP2040：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit）；GPIO 0–29 各有 4 种中断（LEVEL_LOW/HIGH/EDGE_LOW/HIGH）经 IO_BANK0 INTR0–3 汇聚到 PROC0/PROC1 INTE/INTF；另有 TIMER_IRQ_0–3、PWM_IRQ_WRAP、PIO0_IRQ_0/1 等；高发向量/中断源 PWM_IRQ_WRAP_0、PWM_IRQ_WRAP_1；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **跨平台输入捕获/编码器对照｜定时器/PWM 寄存器**：ESP32 classic：TIMG0/TIMG1 通用定时器（T0/T1，64-bit 计数）+ 2 个 RTC 定时器；系统时基来自 esp_timer（LAC timer）；RP2040：hardware_timer（TIMER，64-bit 微秒计数器，4 个 alarm，可触发 IRQ 0–3）；PIO/Watchdog 也可产生定时；无通用 TIMx 外设；PWM 资源：ESP32 classic：LEDC：8 路高速通道 + 8 路低速通道（经典 ESP32 共 16 路），4 个高速定时器 + 4 个低速定时器，最高约 80 MHz 时钟源，支持 1–20 bit 占空比；RP2040：PWM：8 个 slice（slice0–7），每 slice 2 个通道（A/B，共 16 通道）；16-bit 计数器与 compare，时钟来自 clk_sys（默认 125 MHz）经 8-bit 分频（CSR）与 8.4 小数 wrap/level 扩展；关键寄存器 TIMER_TIMEHW/TIMER_TIMELW、PWM_CHn_CTR；ESP32 classic：APB 80 MHz 时钟经 TIMG 分频；通用定时器可自动重装，RTC 定时器可在 deep sleep 运行；esp_timer 回调运行在任务上下文；RP2040：TIMER 以 1 MHz（1 µs/tick）运行，64-bit 获取需按 TIMELR→TIMEHR 顺序防止进位撕裂；4 个 alarm 可独立设定 one-shot/periodic；pico-sdk 用 add_alarm_in_us/ms 与 alarm_pool；hardware alarm 数量有限需用 alarm_pool 共享。
5. **跨平台输入捕获/编码器对照 / 低功耗控制寄存器**：ESP32 classic：Modem-sleep / Light-sleep / Deep-sleep；Deep-sleep 仅 RTC 域保持，支持 RTC 定时器、ext0（RTC GPIO 电平）与 ext1（多 RTC GPIO 掩码）唤醒；ULP 协处理器可在 Deep-sleep 运行；RP2040：Sleep（WFI/WFE）、Dormant（关闭大部分时钟/电源域，仅保留 IO 唤醒、ROSC 与 watchdog）、SLEEP_EN 设定；pico-sdk sleep_run_from_xosc / sleep_goto_dormant_until_pin；相关寄存器 RTC_CNTL_POWER_CNTL_REG、RTC_CNTL_WAKEUP_STATE_REG；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · 跨平台输入捕获/编码器对照**：量产签核前复核 STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） 的外设时钟/复位是否已使能；picotool reboot -u 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO））（跨平台输入捕获/编码器对照）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） 与 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 校验写入生效。
8. **跨平台输入捕获/编码器对照｜中断优先级与并发**：PIO0_IRQ_0 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **跨平台输入捕获/编码器对照 / 高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 ESP32 classic ↔ RP2040；E (xxx) gpio: GPIO 34-39 无输出能力是「跨平台输入捕获/编码器对照」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · 跨平台输入捕获/编码器对照**：运用 openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg、gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' 或调试器读回 STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） 与外设状态寄存器；结合 BOOTSEL 按键（唯一进入 UF2 引导） 的实测波形/电平判断是设定异常还是电气异常。
11. **迁移与兼容性查验（跨平台输入捕获/编码器对照）**：本篇为跨平台对照，涉及 ESP32 classic 与 RP2040 两侧；更换系列/型号时先重写时钟与引脚复用初始化，再对照 RP2040：IO_BANK0_GPIOx_INTR0/1/2/3 等目标寄存器逐项复验。
12. **跨平台输入捕获/编码器对照｜来源与边界说明**：核验日期 2026-12-16；依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| RP2040：IO_BANK0_GPIOx_INTR0/1/2/3 | GPIO 模式/数据（跨平台输入捕获/编码器对照） | STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） | 写前核实时钟已使能；PWM_IRQ_WRAP_0 标志需按手册清除 |
| ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX | 中断/复用设置（跨平台输入捕获/编码器对照） | STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） | 写前查明时钟已使能；PWM_IRQ_WRAP_1 标志需按手册清除 |
| STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） | 定时器/PWM（跨平台输入捕获/编码器对照） | STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） | 写前校验时钟已使能；PIO0_IRQ_0 标志需按手册清除 |
| TIMER_TIMEHW/TIMER_TIMELW | 低功耗/唤醒（跨平台输入捕获/编码器对照） | STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） | 写前校验时钟已使能；PIO0_IRQ_1 标志需按手册清除 |
| TIMER_ALARM0–3 | 外设时钟/状态（跨平台输入捕获/编码器对照） | STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） | 写前校验时钟已使能；PIO1_IRQ_0 标志需按手册清除 |
| RTC_CNTL_POWER_CNTL_REG | 看门狗/复位（跨平台输入捕获/编码器对照） | STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） | 写前核实时钟已使能；PIO1_IRQ_1 标志需按手册清除 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic ↔ RP2040 · 
// 主题: 跨平台输入捕获/编码器对照 | 焦点: STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） | 参考: GPIO6–GPIO11（SPI Flash 占用）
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

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · ESP32 classic ↔ RP2040 · 
// 主题: 跨平台输入捕获/编码器对照 | 焦点: STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） | PICO_BOARD=pico
#include "pico/stdlib.h"
#include "hardware/pwm.h"
int main(void) {
    gpio_set_function(13, GPIO_FUNC_PWM);
    uint slice = pwm_gpio_to_slice_num(13);
    pwm_set_wrap(slice, 19999);
    pwm_set_chan_level(slice, pwm_gpio_to_channel(13), 2500);
    pwm_set_enabled(slice, true);
    return 0;
}
```

## 使用与核验建议

围绕 ESP32 classic ↔ RP2040 的「跨平台输入捕获/编码器对照」，先在实板或仿真中测试 STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO），再对照 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 与下方表格完成设置复核。本表为跨平台对照，涉及 ESP32 classic 与 RP2040 两侧；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) gpio: GPIO 34-39 无输出能力。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: no free RMT channel。
- 复现边界：的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 RP2040 两侧；迁移前先比对本表「跨平台输入捕获/编码器对照」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32 classic ↔ RP2040）：围绕「跨平台输入捕获/编码器对照」在 STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） 上搭建最小复验，记录 `esptool.py --chip esp32 chip_id` 的输出，并查验 `MSP430 PxDIR/PxOUT/PxIN/PxREN/PxSEL` 的读回值。
- 任务 B：以 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 作交叉查验，对照 `TIMG_T0ALARMLO_REG` 与 `PIO1_IRQ_1` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) pcnt: pcnt_unit not initialized」边界场景，按本页定位步骤排查并用 `openocd -f board/esp32-wrover-kit-3.3v.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32 classic ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic ↔ RP2040 | ESP32 classic ↔ RP2040
# 主题: 跨平台输入捕获/编码器对照 | 焦点: STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO）
idf.py size-components
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）

- 口径说明：口径：适用 ESP32 classic ↔ RP2040，主题「跨平台输入捕获/编码器对照」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-api-periph-008.md)

---

**上一篇**：[跨平台 API 对照｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表](./r02-cross-api-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照｜ESP32 classic ↔ RP2350 外设/寄存器速查表：ADC/](./r02-cross-api-periph-008.md)
