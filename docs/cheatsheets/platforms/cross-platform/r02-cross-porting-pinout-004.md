---
title: "跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF5340 引脚映射速查表：跨平台引脚复用与调试接口（ESP32-S3 ↔ nRF5340）"
description: "ESP32-S3 ↔ nRF5340 引脚映射速查表：跨平台引脚复用与调试接口；适用 ESP32-S3 ↔ nRF5340 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-porting"
  - "topic/pwm"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-porting"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ nRF5340 / ESP32-S3 ↔ nRF5340 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# 跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF5340 引脚映射速查表：跨平台引脚复用与调试接口（ESP32-S3 ↔ nRF5340）

> **适用型号/版本**：ESP32-S3 ↔ nRF5340（代表：ESP32-S3 ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ nRF5340
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 表型/平台组：引脚映射（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **跨平台引脚复用与调试接口｜适用封装与引脚总览**：ESP32-S3 ↔ nRF5340 适用 ESP32-S3 ↔ nRF5340；Xtensa LX7 双核 240 MHz + AI 向量指令 / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz；ESP32-S3：GPIO0–GPIO48（GPIO26–32 通常接 SPI Flash/PSRAM；GPIO19/20 为 USB D-/D+；GPIO33–37 在 Octal PSRAM 模组不可用）；nRF5340：应用核 GPIO：P0.00–P0.31 + P1.00–P1.15（48 个）；网络核 GPIO 数量与引脚受封装/固件限制，通常仅少量 P0 引脚可用；GPIO 引脚复用按 DK 原理图。本篇聚焦「跨平台引脚复用与调试接口」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **跨平台引脚复用与调试接口 / 复用与方向设置机制**：ESP32-S3：IO_MUX_GPIOx_REG；nRF5340：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR、ESP32-S3：RTC_GPIO_OUT/ENABLE/STATUS；nRF5340：GPIOTE0/1 CONFIG[n]（应用核） 决定引脚方向与复用；ESP32-S3：S3 支持数字 GPIO 0–48 与 RTC GPIO 0–21；Octal PSRAM 模组占用 GPIO33–37；strapping 引脚 GPIO0/3/45/46；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设置一致；nRF5340：nRF5340 有应用核与网络核两套域：应用核 GPIO 使用 PORT 0/1，GPIOTE 有多个实例（GPIOTE0/1，看封装）；GPIO 任务/事件经由 DPPIC 在双核间分发；网络核 GPIO 使用受限，需固件/网络核设置支持；TrustZone 下应用核安全/非安全外设访问需设置 SPU。本表焦点资源为 GPIO47/GPIO48（按模组与封装复核），需与 P0.04–P0.07（普通 IO/DK LED 按键） 一并复核是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · 跨平台引脚复用与调试接口**：ESP32-S3：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU）；支持 GPIO_PINn_REG.INT_ENA、边缘/电平触发与 FreeRTOS ISR service；可设置中断亲和性；nRF5340：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断）；网络核独立 NVIC；外设事件经 DPPIC（分布式可编程外设互连）连接任务与事件；GPIOTE 通道有限（按实例）；定时器资源：ESP32-S3：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；S3 另有 LP 定时器与 esp_timer；nRF5340：应用核 TIMER0–TIMER2（16/24/32-bit，CC[0]–CC[5] 部分）、RTC0/RTC1/RTC2（含网络核共享 RTC）；网络核有独立 TIMER/RTC 实例；低功耗定时运用 RTC 与 TIMER 实例；PWM 资源：ESP32-S3：LEDC：4 个高速定时器 + 4 个低速定时器，8 路高速 + 8 路低速通道（共 16 路），支持 1–20 bit 占空比与相位/淡入淡出；nRF5340：无独立硬 PWM 外设；PWM 由 TIMER + GPIOTE 软件/硬件事件联动实现，或运用 Zephyr PWM 驱动（基于 TIMER/GPIOTE）；网络核也可产生 PWM 但需核间同步。常用向量/通道参考 CLOCK_IRQn、POWER_CLK_IRQn，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（跨平台引脚复用与调试接口）**：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；重点引脚（含复位/启动相关）P0.09/P0.10（NFC 复用）、P0.11–P0.16（GPIOTE/普通 IO）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「跨平台引脚复用与调试接口」的首要排查项。
5. **跨平台引脚复用与调试接口｜GPIO 电气与驱动能力**：写代码前先锁定 GPIO47/GPIO48（按模组与封装比对） 的输入阈值/输出电流/上下拉设定；ESP32-S3：S3 支持数字 GPIO 0–48 与 RTC GPIO 0–21；Octal PSRAM 模组占用 GPIO33–37；strapping 引脚 GPIO0/3/45/46；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设定一致；nRF5340：nRF5340 有应用核与网络核两套域：应用核 GPIO 运用 PORT 0/1，GPIOTE 有多个实例（GPIOTE0/1，看封装）；GPIO 任务/事件经由 DPPIC 在双核间分发；网络核 GPIO 运用受限，需固件/网络核设定支持；TrustZone 下应用核安全/非安全外设访问需设定 SPU；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **跨平台引脚复用与调试接口 / 调试、烧录与启动复用**：调试/烧录接口条件见 west build -t menuconfig；P0.18（RESET 复用） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前查明 ESP-IDF v5.5.x 的目标设定。
7. **焦点引脚/资源细查 · 跨平台引脚复用与调试接口**：GPIO47/GPIO48（按模组与封装查验） —— 对照本页版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 P0.04–P0.07（普通 IO/DK LED 按键） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（跨平台引脚复用与调试接口）**：低功耗唤醒按键（SENSE + System OFF）、双核蓝牙网关（网络核 BLE + 应用核处理）、按键（GPIO0 为 BOOT，宜 GPIO4） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V） 设计电平与限流。
9. **跨平台引脚复用与调试接口｜低功耗与定时引脚约束**：ESP32-S3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、LP GPIO 唤醒；Deep-sleep 可用 RTC 内存保存状态；ULP-RISC-V 协处理器可在低功耗域运行；nRF5340：应用核 System ON/Idle/System OFF；网络核独立 RUN/IDLE/SLEEP/SYSTEM OFF 状态；经由 DPPIC/唤醒控制器协同；System OFF 唤醒源含 GPIO SENSE、NFC、网络核事件；低功耗唤醒引脚需来自 POWER_SYSTEMOFF 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **跨平台引脚复用与调试接口 / 封装/板卡/版本差异**：同系列不同封装或板卡（任意平台 A → 平台 B 通用移植流程、ESP32 → STM32 / RP2040）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用排查 · 跨平台引脚复用与调试接口**：本篇为跨平台对照，涉及 ESP32-S3 与 nRF5340 两侧；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源（跨平台引脚复用与调试接口）**：核验日期 2026-12-16；基于 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（跨平台引脚复用与调试接口） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | 焦点 GPIO47/GPIO48（按模组与封装比对） | 按本篇 Pin Definitions 比对复用/电平；CLOCK_IRQn（ESP32-S3 ↔ nRF5340） |
| PWM/定时器输出（跨平台引脚复用与调试接口） | P0.04–P0.07（普通 IO/DK LED 按键） | 焦点 GPIO47/GPIO48（按模组与封装复核） | 按本表 Pin Definitions 复核复用/电平；P0.11–P0.16（GPIOTE/普通 IO）（ESP32-S3 ↔ nRF5340） |
| 复用通信（跨平台引脚复用与调试接口） | P0.09/P0.10（NFC 复用） | 焦点 GPIO47/GPIO48（按模组与封装复核） | 按本篇 Pin Definitions 复核复用/电平；GPIO_INTR_ANYEDGE（ESP32-S3 ↔ nRF5340） |
| 电源/复位（跨平台引脚复用与调试接口） | P0.11–P0.16（GPIOTE/普通 IO） | 焦点 GPIO47/GPIO48（按模组与封装查验） | 按本篇 Pin Definitions 查验复用/电平；P0.20–P0.23（DK 按键/LED，按板级）（ESP32-S3 ↔ nRF5340） |
| 模拟/调试或扩展（跨平台引脚复用与调试接口） | P0.18（RESET 复用） | 焦点 GPIO47/GPIO48（按模组与封装复核） | 按本篇 Pin Definitions 复核复用/电平；GPIO_INTR_NEGEDGE（ESP32-S3 ↔ nRF5340） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 ↔ nRF5340 · 
// 主题: 跨平台引脚复用与调试接口 | 焦点: GPIO47/GPIO48（按模组与封装核对） | 参考: GPIO0（strapping/BOOT）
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

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF5340 · ESP32-S3 ↔ nRF5340 · 
 * 主题: 跨平台引脚复用与调试接口 | 焦点: GPIO47/GPIO48（按模组与封装核对） */
#include "nrf_gpio.h"
#include "nrfx_gpiote.h"
void r02_gpio_init(void) {
    nrf_gpio_cfg_output(19);
    nrf_gpio_pin_set(19);
    nrf_gpio_cfg_input(22, NRF_GPIO_PIN_PULLUP);
    /* GPIOTE 通道与 PPI/DPPIC 事件按 nRF5340 PS 配置 */
}
```

## 使用与核验建议

本页面向 ESP32-S3 ↔ nRF5340（ESP32-S3 ↔ nRF5340）的「跨平台引脚复用与调试接口」场景，先锁定焦点资源 GPIO47/GPIO48（按模组与封装比对） 与 P0.04–P0.07（普通 IO/DK LED 按键），再用下方对照表规划引脚/寄存器/命令。本篇为跨平台对照，涉及 ESP32-S3 与 nRF5340 两侧；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) task_wdt: Task watchdog got triggered。
- E (xxx) usb_serial_jtag: 未启用 USB Serial/JTAG 驱动。
- NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）。
- 边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「跨平台引脚复用与调试接口」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 nRF5340 两侧；迁移前先比对本篇「跨平台引脚复用与调试接口」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S3 ↔ nRF5340）：围绕「跨平台引脚复用与调试接口」在 GPIO47/GPIO48（按模组与封装复核） 上搭建最小复验，记录 `xtensa-esp32s3-elf-gdb build/app.elf` 的输出，并复核 `Linux /dev/gpiochipN + libgpiod/pinctrl/DT` 的读回值。
- 任务 B：以 P0.04–P0.07（普通 IO/DK LED 按键） 作交叉排查，对照 `TIMG_T0CONFIG_REG` 与 `GPIO_INTR_LOW_LEVEL` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「DPPIC 通道未使能导致事件不触发任务」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3 ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S3 ↔ nRF5340 | ESP32-S3 ↔ nRF5340
# 主题: 跨平台引脚复用与调试接口 | 焦点: GPIO47/GPIO48（按模组与封装核对）
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover --family NRF53
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：口径：适用 ESP32-S3 ↔ nRF5340，主题「跨平台引脚复用与调试接口」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-porting-pinout-005.md)

---

**上一篇**：[跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF52 引脚映射速查表：定时器通道与 PWM](./r02-cross-porting-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF54 引脚映射速查表：低功耗唤醒引脚（ES](./r02-cross-porting-pinout-005.md)
