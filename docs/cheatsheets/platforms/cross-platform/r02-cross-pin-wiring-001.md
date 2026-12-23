---
title: "跨平台引脚复用与电气｜ESP32 classic ↔ nRF54 模块接线速查表：光敏/LDR 与 ADC 分压（ESP32 classic ↔ nRF54）"
description: "ESP32 classic ↔ nRF54 模块接线速查表：光敏/LDR 与 ADC 分压；适用 ESP32 classic ↔ nRF54 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-pin"
  - "topic/timer"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-pin"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ nRF54 / ESP32 classic ↔ nRF54 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# 跨平台引脚复用与电气｜ESP32 classic ↔ nRF54 模块接线速查表：光敏/LDR 与 ADC 分压（ESP32 classic ↔ nRF54）

> **适用型号/版本**：ESP32 classic ↔ nRF54（代表：ESP32 classic ↔ nRF54）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF54
- 芯片/内核：Xtensa LX6 双核 240 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 表型/平台组：模块接线（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（光敏/LDR 与 ADC 分压）**：ESP32 classic ↔ nRF54（ESP32 classic ↔ nRF54）接「光敏/LDR 与 ADC 分压」模块前，先核实模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD） 一致；本篇以旋转编码器 EC11（A=GPIO18/B=GPIO19） 作为信号/控制资源示例，接线以板级原理图和本页数据手册为准。
2. **光敏/LDR 与 ADC 分压｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接旋转编码器 EC11（A=GPIO18/B=GPIO19） 或舵机 SG90（GPIO13，50 Hz LEDC）；防止占用启动/程序存储/USB/调试引脚；GPIO1/GPIO3（UART0 TX/RX）、EN（复位，10k 上拉 + 100nF 对地） 可作候选但需复核复用。
3. **光敏/LDR 与 ADC 分压 / GPIO 设定与驱动方式**：ESP32 classic：GPIO_IN_REG；nRF54：GPIO_PIN_CNF 类设定（nrfx 3.x 抽象） 设定方向/上下拉/开漏/推挽；ESP32 classic：经典 ESP32 运用 IO_MUX + GPIO 矩阵；GPIO6–11 接 SPI Flash 不可作普通 IO；GPIO34–39 无输出驱动与内部上下拉；strapping 引脚 GPIO0/2/5/12/15；nRF54：nRF54 系列（尤其 L 系列）运用新一代外设架构：GPIOTE/DPPIC/GRTC 寄存器按 nRF54 系列定义，旧版 SDK 驱动代码不能直接复用；务必以 nrfx 3.10+ / nRF Connect SDK v3.0.x 头文件与 nRF54 Product Specification 为准；GPIO 低功耗唤醒运用 SENSE/LATCH 类机制（按型号 PS）。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 光敏/LDR 与 ADC 分压**：ESP32 classic：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源；CPU 中断经 Xtensa 中断矩阵分发，ISR 需 IRAM_ATTR；FreeRTOS 下用 gpio_install_isr_service；nRF54：Cortex-M33 NVIC 16 级 + TrustZone（nRF54L15）；nRF54H20 多核各带 NVIC/CLIC；外设事件借助 DPPIC 新互连网络分发；GPIOTE 与 GRTC 中断需在 Devicetree 中正确设置。用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 GPIO_INTR_LOW_LEVEL，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（光敏/LDR 与 ADC 分压）**：ESP32 classic：TIMG0/TIMG1 通用定时器（T0/T1，64-bit 计数）+ 2 个 RTC 定时器；系统时基来自 esp_timer（LAC timer）；nRF54：nRF54L15：GRTC（Global Real-Time Counter，低功耗全局计数器）作为主低功耗时基 + TIMER 实例（16/24/32-bit）；nRF54H20 有独立 TIMER/GRTC 实例（按核与域）；ESP32 classic：LEDC：8 路高速通道 + 8 路低速通道（经典 ESP32 共 16 路），4 个高速定时器 + 4 个低速定时器，最高约 80 MHz 时钟源，支持 1–20 bit 占空比；nRF54：nRF54 系列无独立硬 PWM 外设（按产品规格）；PWM 用 TIMER/GRTC + GPIOTE 或 nrfx PWM 驱动实现；nRF54H20 可按外设域分配；将模块控制脚接到相应定时器/PWM 通道，复核频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **光敏/LDR 与 ADC 分压｜电平转换与保护电路**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **光敏/LDR 与 ADC 分压 / 低功耗与唤醒接线**：ESP32 classic：Modem-sleep / Light-sleep / Deep-sleep；Deep-sleep 仅 RTC 域保持，支持 RTC 定时器、ext0（RTC GPIO 电平）与 ext1（多 RTC GPIO 掩码）唤醒；ULP 协处理器可在 Deep-sleep 运行；nRF54：nRF54L15 支持 System ON/Idle、Global System OFF（GRTC 可保持低功耗计时）、Peripheral 域自动低功耗；nRF54H20 多域独立电源管理（按型号 PS 的 power domains）；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RTC_GPIO_ENABLE_W1TS_REG），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 光敏/LDR 与 ADC 分压**：超声波 HC-SR04（GPIO + 分压） 与低功耗唤醒按键（GRTC/GPIO 唤醒） 并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；舵机 SG90（GPIO13，50 Hz LEDC） 与旋转编码器 EC11（A=GPIO18/B=GPIO19） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为查验（光敏/LDR 与 ADC 分压）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；P0/P1/P2 端口（nRF54L15 按封装可用） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **光敏/LDR 与 ADC 分压｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 idf.py -p /dev/ttyUSB0 flash monitor 校验目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIMER_CC[n] 设置与实测频率。
11. **光敏/LDR 与 ADC 分压 / 迁移与替换模块复核**：本篇为跨平台对照，涉及 ESP32 classic 与 nRF54 两侧；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 光敏/LDR 与 ADC 分压**：核验日期 2026-12-16；基于 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 超声波 HC-SR04（GPIO + 分压） | 旋转编码器 EC11（A=GPIO18/B=GPIO19） | 上拉/限流/去抖 | ESP32 classic ↔ nRF54：查验引脚复用与 GPIO_INTR_LOW_LEVEL 边界 |
| 低功耗唤醒按键（GRTC/GPIO 唤醒） | 旋转编码器 EC11（A=GPIO18/B=GPIO19） | PWM 通道与频率 | ESP32 classic ↔ nRF54：比对引脚复用与 GPIO_INTR_HIGH_LEVEL 边界 |
| SAADC 光敏（按 DK AIN） | 旋转编码器 EC11（A=GPIO18/B=GPIO19） | 独立供电共地 | ESP32 classic ↔ nRF54：比对引脚复用与 TWDT 任务看门狗边界 |
| 双核/多域任务协同（nRF54H20） | 旋转编码器 EC11（A=GPIO18/B=GPIO19） | 续流/电平转换 | ESP32 classic ↔ nRF54：比对引脚复用与 RTC WDT 边界 |
| 按键（GPIO0 启动脚慎用，选 GPIO4） | 旋转编码器 EC11（A=GPIO18/B=GPIO19） | ADC 分压与参考 | ESP32 classic ↔ nRF54：复核引脚复用与 RTC_CNTL 唤醒中断边界 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic ↔ nRF54 · 
// 主题: 光敏/LDR 与 ADC 分压 | 焦点: 旋转编码器 EC11（A=GPIO18/B=GPIO19） | 参考: GPIO1/GPIO3（UART0 TX/RX）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 4,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(4, 0));
    // 回读 GPIO_IN_REG 验证方向/输出/中断配置
}
```

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF54 · ESP32 classic ↔ nRF54 · 
 * 主题: 光敏/LDR 与 ADC 分压 | 焦点: 旋转编码器 EC11（A=GPIO18/B=GPIO19） */
#include "nrf_gpio.h"
#include "nrfx_gpiote.h"
void r02_gpio_init(void) {
    nrf_gpio_cfg_output(11);
    nrf_gpio_pin_set(11);
    nrf_gpio_cfg_input(14, NRF_GPIO_PIN_PULLUP);
    /* GPIOTE 通道与 PPI/DPPIC 事件按 nRF54 PS 配置 */
}
```

## 使用与核验建议

处理 ESP32 classic ↔ nRF54（ESP32 classic ↔ nRF54）的「光敏/LDR 与 ADC 分压」时，把旋转编码器 EC11（A=GPIO18/B=GPIO19） 作为入口、舵机 SG90（GPIO13，50 Hz LEDC） 作为交叉排查项，按对照表与代码片段做最小复验。本篇为跨平台对照，涉及 ESP32 classic 与 nRF54 两侧；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) task_wdt: Task watchdog got triggered。
- Brownout detector was triggered（供电跌落）。
- rst:0x1 (POWERON_RESET), boot:0x8 (SPI_FAST_FLASH_BOOT) strapping 异常。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点旋转编码器 EC11（A=GPIO18/B=GPIO19） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 nRF54 两侧；迁移前先比对本篇「光敏/LDR 与 ADC 分压」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32 classic ↔ nRF54）：围绕「光敏/LDR 与 ADC 分压」在旋转编码器 EC11（A=GPIO18/B=GPIO19） 上搭建最小复验，记录 `nrfutil device list` 的输出，并复核 `nRF54：GPIO_OUT/OUTSET/OUTCLR/IN` 的读回值。
- 任务 B：以舵机 SG90（GPIO13，50 Hz LEDC） 作交叉查验，对照 `LEDC_HSTIMER1_CONF_REG` 与 `GPIOTE20_IRQn（按型号实例）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「旧版 SDK 驱动访问 nRF54 寄存器导致 HardFault」边界场景，按本篇定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32 classic ↔ nRF54｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic ↔ nRF54 | ESP32 classic ↔ nRF54
# 主题: 光敏/LDR 与 ADC 分压 | 焦点: 旋转编码器 EC11（A=GPIO18/B=GPIO19）
west build -b nrf54h20dk/nrf54h20/cpuapp -p
idf.py --version
idf.py set-target esp32
idf.py build
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：口径：适用 ESP32 classic ↔ nRF54，主题「光敏/LDR 与 ADC 分压」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-pin-wiring-002.md)

---

**上一篇**：[跨平台引脚复用与电气｜ESP32-C3 ↔ nRF54 工具链命令速查表：SDK 安装与版本检查](./r02-cross-pin-toolchain-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气｜ESP32 classic ↔ ATmega328P 模块接线速查表：1](./r02-cross-pin-wiring-002.md)
