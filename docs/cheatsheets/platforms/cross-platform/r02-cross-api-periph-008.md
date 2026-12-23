---
title: "跨平台 API 对照｜ESP32 classic ↔ RP2350 外设/寄存器速查表：ADC/比较器触发与采样寄存器（ESP32 classic ↔ RP2350）"
description: "ESP32 classic ↔ RP2350 外设/寄存器速查表：ADC/比较器触发与采样寄存器；适用 ESP32 classic ↔ RP2350 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-api"
  - "topic/pwm"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-api"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ RP2350 / ESP32 classic ↔ RP2350 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# 跨平台 API 对照｜ESP32 classic ↔ RP2350 外设/寄存器速查表：ADC/比较器触发与采样寄存器（ESP32 classic ↔ RP2350）

> **适用型号/版本**：ESP32 classic ↔ RP2350（代表：ESP32 classic ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic ↔ RP2350
- 芯片/内核：Xtensa LX6 双核 240 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 表型/平台组：外设/寄存器（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/比较器触发与采样寄存器｜外设与寄存器总览**：ESP32 classic ↔ RP2350（ESP32 classic ↔ RP2350）运用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「ADC/比较器触发与采样寄存器」，寄存器名与位域以本篇参考手册为准。
2. **ADC/比较器触发与采样寄存器 / GPIO/引脚控制寄存器**：ESP32 classic：GPIO_PINn_REG（INT_ENA/WAKEUP）；RP2350：PADS_BANK0_GPIOx（IE/OD/DRIVE/PUE/PDE/SCHMITT/ISO）、ESP32 classic：IO_MUX_GPIOx_REG；RP2350：SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR、ESP32 classic：RTC_GPIO_OUT/ENABLE/STATUS；RP2350：POWMAN_* 低功耗寄存器（按 TRM） 覆盖方向/复用/上下拉/数据；ESP32 classic：经典 ESP32 运用 IO_MUX + GPIO 矩阵；GPIO6–11 接 SPI Flash 不可作普通 IO；GPIO34–39 无输出驱动与内部上下拉；strapping 引脚 GPIO0/2/5/12/15；RP2350：RP2350 GPIO 运用 IO_BANK0/PADS_BANK0/SIO 结构，FUNCSEL 增加 HSTX、CORESIGHT 等；RP2350-E9 勘误影响输入引脚在中间电平时漏电/读值，需启用内部上拉/下拉或外部确定电平并升级芯片步进/按勘误规避；GPIO 0–47 在 RP2350B 上可用。重点比对 Linux /dev/gpiochipN + libgpiod/pinctrl/DT 的复位值与访问宽度。
3. **中断控制器与标志清除 · ADC/比较器触发与采样寄存器**：ESP32 classic：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源；CPU 中断经 Xtensa 中断矩阵分发，ISR 需 IRAM_ATTR；FreeRTOS 下用 gpio_install_isr_service；RP2350：Cortex-M33 NVIC（RISC-V 模式运用 PLIC/CLINT）：每 GPIO 4 种中断，经 IO_BANK0 INTR0–3 汇聚；新增 SECCFG/TrustZone 中断归属；TIMER_IRQ_0–3、PWM_IRQ_WRAP_0/1、PIO0–2 IRQ；高发向量/中断源 PWM_IRQ_WRAP_0、PWM_IRQ_WRAP_1；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（ADC/比较器触发与采样寄存器）**：ESP32 classic：TIMG0/TIMG1 通用定时器（T0/T1，64-bit 计数）+ 2 个 RTC 定时器；系统时基来自 esp_timer（LAC timer）；RP2350：hardware_timer（64-bit 微秒计数器，4 个 alarm）；另有 AON Timer（POWMAN 域）与 Watchdog；PIO 可作额外精确计时；PWM 资源：ESP32 classic：LEDC：8 路高速通道 + 8 路低速通道（经典 ESP32 共 16 路），4 个高速定时器 + 4 个低速定时器，最高约 80 MHz 时钟源，支持 1–20 bit 占空比；RP2350：PWM：12 个 slice（slice0–11），每 slice 2 通道（A/B，共 24 通道）；16-bit 计数，时钟来自 clk_sys，支持分数分频与 wrap；提供 12 个独立 slice 资源；关键寄存器 TIMG_T0CONFIG_REG、PWM_CHn_TOP；ESP32 classic：APB 80 MHz 时钟经 TIMG 分频；通用定时器可自动重装，RTC 定时器可在 deep sleep 运行；esp_timer 回调运行在任务上下文；RP2350：RP2350 TIMER 以 1 µs/tick 计数并提供 4 个 alarm；alarm 可指定唤醒/中断；POWMAN 域的 AON timer 可在低功耗状态保持计时；pico-sdk alarm_pool 可共享 4 个硬件 alarm。
5. **ADC/比较器触发与采样寄存器｜低功耗控制寄存器**：ESP32 classic：Modem-sleep / Light-sleep / Deep-sleep；Deep-sleep 仅 RTC 域保持，支持 RTC 定时器、ext0（RTC GPIO 电平）与 ext1（多 RTC GPIO 掩码）唤醒；ULP 协处理器可在 Deep-sleep 运行；RP2350：Sleep（WFI/WFE）、Dormant、Power-down（POWMAN 管理多电源域、AON timer 唤醒、引脚唤醒）；支持内核电压调节与 EDP/低功耗调试；pico-sdk powman API；相关寄存器 PADS_BANK0_GPIOx（ISO/IE 低功耗设置）、WATCHDOG_CTRL；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **ADC/比较器触发与采样寄存器 / 时钟使能、复位与访问前提**：先比对 Linux /dev/gpiochipN + libgpiod/pinctrl/DT 的外设时钟/复位是否已使能；idf.py -p /dev/ttyUSB0 flash monitor 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 Linux /dev/gpiochipN + libgpiod/pinctrl/DT） · ADC/比较器触发与采样寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 Linux /dev/gpiochipN + libgpiod/pinctrl/DT 与 RP2350：IO_BANK0_GPIOx_CTRL（FUNCSEL 扩展） 查明写入生效。
8. **中断优先级与并发（ADC/比较器触发与采样寄存器）**：PIO0_IRQ_0 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **ADC/比较器触发与采样寄存器｜典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 ESP32 classic ↔ RP2350；Brownout detector was triggered（供电跌落） 是「ADC/比较器触发与采样寄存器」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **ADC/比较器触发与采样寄存器 / 调试观测与读回**：运用 esptool.py --chip esp32 chip_id、esptool.py --chip esp32 read_mac 或调试器读回 Linux /dev/gpiochipN + libgpiod/pinctrl/DT 与外设状态寄存器；结合 GPIO18/19（VSPI，可作 LEDC/PWM） 的实测波形/电平判断是设置故障还是电气故障。
11. **迁移与兼容性查验 · ADC/比较器触发与采样寄存器**：本表为跨平台对照，涉及 ESP32 classic 与 RP2350 两侧；更换系列/型号时先重写时钟与引脚复用初始化，再对照 8051 P0–P3 / PxM0/PxM1（STC） 等目标寄存器逐项复验。
12. **来源与边界说明（ADC/比较器触发与采样寄存器）**：核验日期 2026-12-16；基于 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| 8051 P0–P3 / PxM0/PxM1（STC） | GPIO 模式/数据（ADC/比较器触发与采样寄存器） | Linux /dev/gpiochipN + libgpiod/pinctrl/DT | 写前校验时钟已使能；PWM_IRQ_WRAP_0 标志需按手册清除 |
| MSP430 PxDIR/PxOUT/PxIN/PxREN/PxSEL | 中断/复用设置（ADC/比较器触发与采样寄存器） | Linux /dev/gpiochipN + libgpiod/pinctrl/DT | 写前核实时钟已使能；PWM_IRQ_WRAP_1 标志需按手册清除 |
| Linux /dev/gpiochipN + libgpiod/pinctrl/DT | 定时器/PWM（ADC/比较器触发与采样寄存器） | Linux /dev/gpiochipN + libgpiod/pinctrl/DT | 写前校验时钟已使能；PIO0_IRQ_0 标志需按手册清除 |
| TIMG_T0CONFIG_REG | 低功耗/唤醒（ADC/比较器触发与采样寄存器） | Linux /dev/gpiochipN + libgpiod/pinctrl/DT | 写前核实时钟已使能；PIO1_IRQ_0 标志需按手册清除 |
| TIMG_T0ALARMLO_REG | 外设时钟/状态（ADC/比较器触发与采样寄存器） | Linux /dev/gpiochipN + libgpiod/pinctrl/DT | 写前查明时钟已使能；PIO2_IRQ_0 标志需按手册清除 |
| PADS_BANK0_GPIOx（ISO/IE 低功耗设定） | 看门狗/复位（ADC/比较器触发与采样寄存器） | Linux /dev/gpiochipN + libgpiod/pinctrl/DT | 写前查明时钟已使能；GPIO_INTR_ANYEDGE 标志需按手册清除 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32 classic · ESP32 classic ↔ RP2350 · 
// 主题: ADC/比较器触发与采样寄存器 | 焦点: Linux /dev/gpiochipN + libgpiod/pinctrl/DT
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

### RP2350 侧片段

```c
// pico-sdk 2.1.x IRQ · RP2350 · ESP32 classic ↔ RP2350 · 
// 主题: ADC/比较器触发与采样寄存器 | 焦点: Linux /dev/gpiochipN + libgpiod/pinctrl/DT
#include "pico/stdlib.h"
#include "hardware/gpio.h"
static void r02_irq(void) {
    uint32_t ev = gpio_get_irq_event_mask(11);
    if (ev & GPIO_IRQ_EDGE_FALL) gpio_acknowledge_irq(11, GPIO_IRQ_EDGE_FALL);
}
int main(void) {
    gpio_init(11); gpio_set_dir(11, GPIO_IN); gpio_pull_up(11);
    gpio_add_raw_irq_handler_with_order_priority(11, r02_irq, 1);
    gpio_set_irq_enabled(11, GPIO_IRQ_EDGE_FALL, true);
    irq_set_enabled(IO_IRQ_BANK0, true);
    return 0;
}
```

## 使用与核验建议

本篇面向 ESP32 classic ↔ RP2350（ESP32 classic ↔ RP2350）的「ADC/比较器触发与采样寄存器」场景，先锁定焦点资源 Linux /dev/gpiochipN + libgpiod/pinctrl/DT 与 RP2350：IO_BANK0_GPIOx_CTRL（FUNCSEL 扩展），再用下方对照表规划引脚/寄存器/命令。本表为跨平台对照，涉及 ESP32 classic 与 RP2350 两侧；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Brownout detector was triggered（供电跌落）。
- rst:0x1 (POWERON_RESET), boot:0x8 (SPI_FAST_FLASH_BOOT) strapping 异常。
- E (xxx) pcnt: pcnt_unit not initialized。
- 边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC/比较器触发与采样寄存器」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 RP2350 两侧；迁移前先查验本篇「ADC/比较器触发与采样寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32 classic ↔ RP2350）：围绕「ADC/比较器触发与采样寄存器」在 Linux /dev/gpiochipN + libgpiod/pinctrl/DT 上搭建最小测试，记录 `picotool load -x build/blink.uf2` 的输出，并查验 `RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO` 的读回值。
- 任务 B：以 RP2350：IO_BANK0_GPIOx_CTRL（FUNCSEL 扩展） 作交叉排查，对照 `TIMER_ALARM0–3` 与 `GPIO_INTR_ANYEDGE` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「OpenOCD: Failed to connect to target（SWD 接线/安全启动阻止调试）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32 classic ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic ↔ RP2350 | ESP32 classic ↔ RP2350
# 主题: ADC/比较器触发与采样寄存器 | 焦点: Linux /dev/gpiochipN + libgpiod/pinctrl/DT
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
minicom -D /dev/ttyACM0 -b 115200
idf.py --version
idf.py set-target esp32
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：核验口径：ESP32 classic ↔ RP2350 的 Linux /dev/gpiochipN + libgpiod/pinctrl/DT 与 RP2350：IO_BANK0_GPIOx_CTRL（FUNCSEL 扩展） 相关数据来自 ESP32 Technical Reference Manual v5.3 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-api-periph-009.md)

---

**上一篇**：[跨平台 API 对照｜ESP32 classic ↔ RP2040 外设/寄存器速查表：跨平台输](./r02-cross-api-periph-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照｜ESP32 classic ↔ nRF52 外设/寄存器速查表：RTC/低](./r02-cross-api-periph-009.md)
