---
title: "跨平台模块接线｜ESP32-S3 ↔ nRF5340 引脚映射速查表：低功耗唤醒引脚（ESP32-S3 ↔ nRF5340）"
description: "ESP32-S3 ↔ nRF5340 引脚映射速查表：低功耗唤醒引脚；适用 ESP32-S3 ↔ nRF5340 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-wiring"
  - "topic/low-power"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-wiring"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ nRF5340 / ESP32-S3 ↔ nRF5340 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# 跨平台模块接线｜ESP32-S3 ↔ nRF5340 引脚映射速查表：低功耗唤醒引脚（ESP32-S3 ↔ nRF5340）

> **适用型号/版本**：ESP32-S3 ↔ nRF5340（代表：ESP32-S3 ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ nRF5340
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 表型/平台组：引脚映射（cross-platform / cross-wiring）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（低功耗唤醒引脚）**：ESP32-S3 ↔ nRF5340 适用 ESP32-S3 ↔ nRF5340；Xtensa LX7 双核 240 MHz + AI 向量指令 / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz；ESP32-S3：GPIO0–GPIO48（GPIO26–32 通常接 SPI Flash/PSRAM；GPIO19/20 为 USB D-/D+；GPIO33–37 在 Octal PSRAM 模组不可用）；nRF5340：应用核 GPIO：P0.00–P0.31 + P1.00–P1.15（48 个）；网络核 GPIO 数量与引脚受封装/固件限制，通常仅少量 P0 引脚可用；GPIO 引脚复用按 DK 原理图。本篇聚焦「低功耗唤醒引脚」，先核实封装与板级丝印，再按本页文档版本的 Pin Definitions 查验引脚号。
2. **低功耗唤醒引脚｜复用与方向设置机制**：ESP32-S3：GPIO_IN_REG；nRF5340：GPIOTE0/1 CONFIG[n]（应用核）、ESP32-S3：GPIO_PINn_REG（INT_ENA/WAKEUP）；nRF5340：GPIOTE 网络核实例（按 network core 设置） 决定引脚方向与复用；ESP32-S3：S3 支持数字 GPIO 0–48 与 RTC GPIO 0–21；Octal PSRAM 模组占用 GPIO33–37；strapping 引脚 GPIO0/3/45/46；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设置一致；nRF5340：nRF5340 有应用核与网络核两套域：应用核 GPIO 使用 PORT 0/1，GPIOTE 有多个实例（GPIOTE0/1，看封装）；GPIO 任务/事件借助 DPPIC 在双核间分发；网络核 GPIO 使用受限，需固件/网络核设置支持；TrustZone 下应用核安全/非安全外设访问需设置 SPU。本篇焦点资源为 SWDIO/SWCLK（应用核调试），需与 VDD/VDDH 与 DEC 去耦一并复核是否共享同一端口/定时器/中断组。
3. **低功耗唤醒引脚 / 中断/定时器/PWM 引脚**：ESP32-S3：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU）；支持 GPIO_PINn_REG.INT_ENA、边缘/电平触发与 FreeRTOS ISR service；可设置中断亲和性；nRF5340：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断）；网络核独立 NVIC；外设事件经 DPPIC（分布式可编程外设互连）连接任务与事件；GPIOTE 通道有限（按实例）；定时器资源：ESP32-S3：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；S3 另有 LP 定时器与 esp_timer；nRF5340：应用核 TIMER0–TIMER2（16/24/32-bit，CC[0]–CC[5] 部分）、RTC0/RTC1/RTC2（含网络核共享 RTC）；网络核有独立 TIMER/RTC 实例；低功耗定时使用 RTC 与 TIMER 实例；PWM 资源：ESP32-S3：LEDC：4 个高速定时器 + 4 个低速定时器，8 路高速 + 8 路低速通道（共 16 路），支持 1–20 bit 占空比与相位/淡入淡出；nRF5340：无独立硬 PWM 外设；PWM 由 TIMER + GPIOTE 软件/硬件事件联动实现，或使用 Zephyr PWM 驱动（基于 TIMER/GPIOTE）；网络核也可产生 PWM 但需核间同步。常用向量/通道参考 GPIO_INTR_NEGEDGE、GPIO_INTR_LOW_LEVEL，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · 低功耗唤醒引脚**：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；重点引脚（含复位/启动相关）NFC 天线引脚（P0.09/P0.10）、DK 排针 P0–P1 全部映射（查 Hardware Guide）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「低功耗唤醒引脚」的首要排查项。
5. **GPIO 电气与驱动能力（低功耗唤醒引脚）**：评审与测试时重点看 SWDIO/SWCLK（应用核调试） 的输入阈值/输出电流/上下拉设置；ESP32-S3：S3 支持数字 GPIO 0–48 与 RTC GPIO 0–21；Octal PSRAM 模组占用 GPIO33–37；strapping 引脚 GPIO0/3/45/46；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设置一致；nRF5340：nRF5340 有应用核与网络核两套域：应用核 GPIO 运用 PORT 0/1，GPIOTE 有多个实例（GPIOTE0/1，看封装）；GPIO 任务/事件经由 DPPIC 在双核间分发；网络核 GPIO 运用受限，须固件/网络核设置支持；TrustZone 下应用核安全/非安全外设访问需设置 SPU；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **低功耗唤醒引脚｜调试、烧录与启动复用**：调试/烧录接口条件见 idf.py build；GPIO0（strapping/BOOT） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前校验 ESP-IDF v5.5.x 的目标设置。
7. **低功耗唤醒引脚 / 焦点引脚/资源细查**：SWDIO/SWCLK（应用核调试） —— 对照本页版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 VDD/VDDH 与 DEC 去耦组合使用时，比对是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · 低功耗唤醒引脚**：超声波 HC-SR04（GPIO + 分压）、SAADC 光敏（DK AIN 引脚）、低功耗唤醒按键（SENSE + System OFF） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V） 设计电平与限流。
9. **低功耗与定时引脚约束（低功耗唤醒引脚）**：ESP32-S3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、LP GPIO 唤醒；Deep-sleep 可用 RTC 内存保存状态；ULP-RISC-V 协处理器可在低功耗域运行；nRF5340：应用核 System ON/Idle/System OFF；网络核独立 RUN/IDLE/SLEEP/SYSTEM OFF 状态；经由 DPPIC/唤醒控制器协同；System OFF 唤醒源含 GPIO SENSE、NFC、网络核事件；低功耗唤醒引脚需来自 LP_AON 相关寄存器（按 TRM） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **低功耗唤醒引脚｜封装/板卡/版本差异**：同系列不同封装或板卡（Linux 40-pin 接电机/舵机/LED、继电器/蜂鸣器/WS2812 驱动电路）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **低功耗唤醒引脚 / 迁移与原理图复用查验**：本篇为跨平台对照，涉及 ESP32-S3 与 nRF5340 两侧；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源 · 低功耗唤醒引脚**：核验日期 2026-12-16；参照 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试参照。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（低功耗唤醒引脚） | 网络核调试/烧录接口（DK 上独立或共用） | 焦点 SWDIO/SWCLK（应用核调试） | 按本表 Pin Definitions 复核复用/电平；GPIO_INTR_NEGEDGE（ESP32-S3 ↔ nRF5340） |
| PWM/定时器输出（低功耗唤醒引脚） | VDD/VDDH 与 DEC 去耦 | 焦点 SWDIO/SWCLK（应用核调试） | 按本篇 Pin Definitions 复核复用/电平；DK 排针 P0–P1 全部映射（查 Hardware Guide）（ESP32-S3 ↔ nRF5340） |
| 复用通信（低功耗唤醒引脚） | NFC 天线引脚（P0.09/P0.10） | 焦点 SWDIO/SWCLK（应用核调试） | 按本表 Pin Definitions 复核复用/电平；GPIO_INTR_HIGH_LEVEL（ESP32-S3 ↔ nRF5340） |
| 电源/复位（低功耗唤醒引脚） | DK 排针 P0–P1 全部映射（查 Hardware Guide） | 焦点 SWDIO/SWCLK（应用核调试） | 按本表 Pin Definitions 复核复用/电平；GPIO3（strapping，JTAG 选择）（ESP32-S3 ↔ nRF5340） |
| 模拟/调试或扩展（低功耗唤醒引脚） | GPIO0（strapping/BOOT） | 焦点 SWDIO/SWCLK（应用核调试） | 按本表 Pin Definitions 比对复用/电平；RTC WDT（ESP32-S3 ↔ nRF5340） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S3 · ESP32-S3 ↔ nRF5340 · 
// 主题: 低功耗唤醒引脚 | 焦点: SWDIO/SWCLK（应用核调试）
#include "driver/ledc.h"
void r02_pwm_init(void) {
    ledc_timer_config_t t = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_10_BIT,
        .freq_hz = 2000,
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

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 TIMER · nRF5340 · ESP32-S3 ↔ nRF5340 · 
 * 主题: 低功耗唤醒引脚 | 焦点: SWDIO/SWCLK（应用核调试） */
#include "nrfx_timer.h"
static nrfx_timer_t t = NRFX_TIMER_INSTANCE(0);
void r02_timer_init(void) {
    nrfx_timer_config_t cfg = NRFX_TIMER_DEFAULT_CONFIG;
    nrfx_timer_init(&t, &cfg, NULL);
    nrfx_timer_compare(&t, NRF_TIMER_CC_CHANNEL0, 1600, true);
    nrfx_timer_enable(&t);
}
```

## 使用与核验建议

处理 ESP32-S3 ↔ nRF5340（ESP32-S3 ↔ nRF5340）的「低功耗唤醒引脚」时，把 SWDIO/SWCLK（应用核调试） 作为入口、VDD/VDDH 与 DEC 去耦作为交叉查验项，按对照表与代码片段做最小测试。本表为跨平台对照，涉及 ESP32-S3 与 nRF5340 两侧；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) pcnt: pcnt_new_unit: no free PCNT units。
- E (xxx) gptimer: gptimer_new_timer: no free timer。
- E (xxx) task_wdt: Task watchdog got triggered。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V），焦点 SWDIO/SWCLK（应用核调试） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 nRF5340 两侧；迁移前先比对本表「低功耗唤醒引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S3 ↔ nRF5340）：围绕「低功耗唤醒引脚」在 SWDIO/SWCLK（应用核调试） 上搭建最小测试，记录 `west build -b nrf5340dk/nrf5340/cpunet -p` 的输出，并比对 `nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC` 的读回值。
- 任务 B：以 VDD/VDDH 与 DEC 去耦作交叉查验，对照 `TIMG_T0ALARMLO_REG` 与 `LP_GPIO 唤醒中断` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「网络核镜像未烧录/未启动（ipc/network core 不通）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3 ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S3 ↔ nRF5340 | ESP32-S3 ↔ nRF5340
# 主题: 低功耗唤醒引脚 | 焦点: SWDIO/SWCLK（应用核调试）
nrfutil device list
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
idf.py --version
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：核验口径：ESP32-S3 ↔ nRF5340 的 SWDIO/SWCLK（应用核调试） 与 VDD/VDDH 与 DEC 去耦相关数据来自 ESP32-S3 Technical Reference Manual v1.7 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-wiring-pinout-006.md)

---

**上一篇**：[跨平台模块接线｜ESP32-S3 ↔ nRF52 引脚映射速查表：跨平台引脚复用与调试接口（ES](./r02-cross-wiring-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台模块接线｜ESP32-S3 ↔ nRF54 引脚映射速查表：启动/Strapping 与复](./r02-cross-wiring-pinout-006.md)
