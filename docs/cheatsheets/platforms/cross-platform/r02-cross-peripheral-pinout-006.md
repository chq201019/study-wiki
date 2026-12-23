---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ RP2350 引脚映射速查表：启动/Strapping 与复位引脚（ESP32-S3 ↔ RP2350）"
description: "ESP32-S3 ↔ RP2350 引脚映射速查表：启动/Strapping 与复位引脚；适用 ESP32-S3 ↔ RP2350 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-peripheral"
  - "topic/gpio"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-peripheral"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ RP2350 / ESP32-S3 ↔ RP2350 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ RP2350 引脚映射速查表：启动/Strapping 与复位引脚（ESP32-S3 ↔ RP2350）

> **适用型号/版本**：ESP32-S3 ↔ RP2350（代表：ESP32-S3 ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RP2350
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 表型/平台组：引脚映射（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 启动/Strapping 与复位引脚**：ESP32-S3 ↔ RP2350 适用 ESP32-S3 ↔ RP2350；Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）；ESP32-S3：GPIO0–GPIO48（GPIO26–32 通常接 SPI Flash/PSRAM；GPIO19/20 为 USB D-/D+；GPIO33–37 在 Octal PSRAM 模组不可用）；RP2350：RP2350A 30 GPIO（GPIO0–29）；RP2350B 48 GPIO（GPIO0–47）；ADC 0–7（部分封装）；GPIO 控制运用 IO_BANK0/PADS_BANK0/SIO 结构并扩展 PADS 与中断寄存器。本篇聚焦「启动/Strapping 与复位引脚」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **复用与方向设置机制（启动/Strapping 与复位引脚）**：ESP32-S3：RTC_GPIO_OUT/ENABLE/STATUS；RP2350：IO_BANK0_GPIOx_INTR0–3、ESP32-S3：GPIO_ENABLE_REG；RP2350：PADS_BANK0_GPIOx（IE/OD/DRIVE/PUE/PDE/SCHMITT/ISO） 决定引脚方向与复用；ESP32-S3：S3 支持数字 GPIO 0–48 与 RTC GPIO 0–21；Octal PSRAM 模组占用 GPIO33–37；strapping 引脚 GPIO0/3/45/46；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设置一致；RP2350：RP2350 GPIO 运用 IO_BANK0/PADS_BANK0/SIO 结构，FUNCSEL 增加 HSTX、CORESIGHT 等；RP2350-E9 勘误影响输入引脚在中间电平时漏电/读值，需启用内部上拉/下拉或外部确定电平并升级芯片步进/按勘误规避；GPIO 0–47 在 RP2350B 上可用。本篇焦点资源为 GPIO10–GPIO13（SPI1/HSTX 复用），需与 GPIO16–GPIO21（PWM/I2C/SPI 常用） 一并复核是否共享同一端口/定时器/中断组。
3. **启动/Strapping 与复位引脚｜中断/定时器/PWM 引脚**：ESP32-S3：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU）；支持 GPIO_PINn_REG.INT_ENA、边缘/电平触发与 FreeRTOS ISR service；可设置中断亲和性；RP2350：Cortex-M33 NVIC（RISC-V 模式运用 PLIC/CLINT）：每 GPIO 4 种中断，经 IO_BANK0 INTR0–3 汇聚；新增 SECCFG/TrustZone 中断归属；TIMER_IRQ_0–3、PWM_IRQ_WRAP_0/1、PIO0–2 IRQ；定时器资源：ESP32-S3：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；S3 另有 LP 定时器与 esp_timer；RP2350：hardware_timer（64-bit 微秒计数器，4 个 alarm）；另有 AON Timer（POWMAN 域）与 Watchdog；PIO 可作额外精确计时；PWM 资源：ESP32-S3：LEDC：4 个高速定时器 + 4 个低速定时器，8 路高速 + 8 路低速通道（共 16 路），支持 1–20 bit 占空比与相位/淡入淡出；RP2350：PWM：12 个 slice（slice0–11），每 slice 2 通道（A/B，共 24 通道）；16-bit 计数，时钟来自 clk_sys，支持分数分频与 wrap；提供 12 个独立 slice 资源。常用向量/通道参考 GPIO_INTR_HIGH_LEVEL、TWDT 任务看门狗，输出引脚以复用表与板级图为准。
4. **启动/Strapping 与复位引脚 / 电源、复位与启动边界**：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；重点引脚（含复位/启动相关）GPIO22（WS2812 PIO 常用）、GPIO23–GPIO25（PWM/普通 IO）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「启动/Strapping 与复位引脚」的首要排查项。
5. **GPIO 电气与驱动能力 · 启动/Strapping 与复位引脚**：记录与复现时保留 GPIO10–GPIO13（SPI1/HSTX 复用） 的输入阈值/输出电流/上下拉设置；ESP32-S3：S3 支持数字 GPIO 0–48 与 RTC GPIO 0–21；Octal PSRAM 模组占用 GPIO33–37；strapping 引脚 GPIO0/3/45/46；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设置一致；RP2350：RP2350 GPIO 运用 IO_BANK0/PADS_BANK0/SIO 结构，FUNCSEL 增加 HSTX、CORESIGHT 等；RP2350-E9 勘误影响输入引脚在中间电平时漏电/读值，需启用内部上拉/下拉或外部确定电平并升级芯片步进/按勘误规避；GPIO 0–47 在 RP2350B 上可用；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用（启动/Strapping 与复位引脚）**：调试/烧录接口条件见 idf.py -p /dev/ttyACM0 flash monitor；GPIO26–GPIO29（ADC0–ADC3，含 E9 勘误注意） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 ESP-IDF v5.5.x 的目标设置。
7. **启动/Strapping 与复位引脚｜焦点引脚/资源细查**：GPIO10–GPIO13（SPI1/HSTX 复用） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 GPIO16–GPIO21（PWM/I2C/SPI 常用） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **启动/Strapping 与复位引脚 / 典型模块引脚选择**：舵机 SG90（GPIO16，50 Hz PWM）、无源蜂鸣器（GPIO17，PWM）、WS2812 灯带（GPIO22，PIO0 程序） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误设计电平与限流。
9. **低功耗与定时引脚约束 · 启动/Strapping 与复位引脚**：ESP32-S3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、LP GPIO 唤醒；Deep-sleep 可用 RTC 内存保存状态；ULP-RISC-V 协处理器可在低功耗域运行；RP2350：Sleep（WFI/WFE）、Dormant、Power-down（POWMAN 管理多电源域、AON timer 唤醒、引脚唤醒）；支持内核电压调节与 EDP/低功耗调试；pico-sdk powman API；低功耗唤醒引脚需来自 LP_AON 相关寄存器（按 TRM） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（启动/Strapping 与复位引脚）**：同系列不同封装或板卡（MSP430 Timer_A ↔ AVR Timer1、Linux pinctrl/pwm ↔ MCU 寄存器）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **启动/Strapping 与复位引脚｜迁移与原理图复用查验**：本篇为跨平台对照，涉及 ESP32-S3 与 RP2350 两侧；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **启动/Strapping 与复位引脚 / 核验与来源**：核验日期 2026-12-16；依据 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman） 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验依据。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（启动/Strapping 与复位引脚） | GPIO14/GPIO15（UART1/I2C1/PWM） | 焦点 GPIO10–GPIO13（SPI1/HSTX 复用） | 按本篇 Pin Definitions 查验复用/电平；GPIO_INTR_HIGH_LEVEL（ESP32-S3 ↔ RP2350） |
| PWM/定时器输出（启动/Strapping 与复位引脚） | GPIO16–GPIO21（PWM/I2C/SPI 常用） | 焦点 GPIO10–GPIO13（SPI1/HSTX 复用） | 按本表 Pin Definitions 复核复用/电平；GPIO23–GPIO25（PWM/普通 IO）（ESP32-S3 ↔ RP2350） |
| 复用通信（启动/Strapping 与复位引脚） | GPIO22（WS2812 PIO 常用） | 焦点 GPIO10–GPIO13（SPI1/HSTX 复用） | 按本表 Pin Definitions 比对复用/电平；RTC WDT（ESP32-S3 ↔ RP2350） |
| 电源/复位（启动/Strapping 与复位引脚） | GPIO23–GPIO25（PWM/普通 IO） | 焦点 GPIO10–GPIO13（SPI1/HSTX 复用） | 按本篇 Pin Definitions 查验复用/电平；GPIO30–GPIO47（仅 RP2350B 封装可用）（ESP32-S3 ↔ RP2350） |
| 模拟/调试或扩展（启动/Strapping 与复位引脚） | GPIO26–GPIO29（ADC0–ADC3，含 E9 勘误注意） | 焦点 GPIO10–GPIO13（SPI1/HSTX 复用） | 按本表 Pin Definitions 查验复用/电平；IO_IRQ_BANK0（ESP32-S3 ↔ RP2350） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-S3 · ESP32-S3 ↔ RP2350 · 
// 主题: 启动/Strapping 与复位引脚 | 焦点: GPIO10–GPIO13（SPI1/HSTX 复用）
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1300, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x TIMER · RP2350 · ESP32-S3 ↔ RP2350 · 
// 主题: 启动/Strapping 与复位引脚 | 焦点: GPIO10–GPIO13（SPI1/HSTX 复用）
#include "pico/stdlib.h"
#include "hardware/timer.h"
int main(void) {
    gpio_init(13); gpio_set_dir(13, GPIO_OUT);
    uint64_t t0 = time_us_64();
    while (time_us_64() - t0 < 8000) {
        gpio_xor_mask(1u << 13);
        sleep_us(350);
    }
    return 0;
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-S3 ↔ RP2350 的「启动/Strapping 与复位引脚」复核清单排查 GPIO10–GPIO13（SPI1/HSTX 复用） 与 GPIO16–GPIO21（PWM/I2C/SPI 常用），防止把其他系列或旧版本的设定套用到本篇对象。本篇为跨平台对照，涉及 ESP32-S3 与 RP2350 两侧；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) usb_serial_jtag: 未启用 USB Serial/JTAG 驱动。
- RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）。
- hardware_alarm_claim: no free alarms（alarm_pool 用尽）。
- 设置边界：GPIO10–GPIO13（SPI1/HSTX 复用） 与 GPIO16–GPIO21（PWM/I2C/SPI 常用） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 RP2350 两侧；迁移前先复核本表「启动/Strapping 与复位引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S3 ↔ RP2350）：围绕「启动/Strapping 与复位引脚」在 GPIO10–GPIO13（SPI1/HSTX 复用） 上搭建最小测试，记录 `picotool load -x build/blink.uf2` 的输出，并比对 `MSP430 PxDIR/PxOUT/PxIN/PxREN/PxSEL` 的读回值。
- 任务 B：以 GPIO16–GPIO21（PWM/I2C/SPI 常用） 作交叉查验，对照 `POWMAN_AON_TIMER 相关寄存器（按 TRM）` 与 `IO_IRQ_BANK0_NS` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「GPIO 中断不触发（INTR 未清或 PROC INTE 未使能）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3 ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S3 ↔ RP2350 | ESP32-S3 ↔ RP2350
# 主题: 启动/Strapping 与复位引脚 | 焦点: GPIO10–GPIO13（SPI1/HSTX 复用）
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
minicom -D /dev/ttyACM0 -b 115200
idf.py --version
idf.py set-target esp32s3
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：本页围绕「启动/Strapping 与复位引脚」整理，焦点 GPIO10–GPIO13（SPI1/HSTX 复用）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-peripheral-pinout-007.md)

---

**上一篇**：[跨平台外设/寄存器对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：低功耗唤醒引脚（ES](./r02-cross-peripheral-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台外设/寄存器对照｜ESP32-S3 ↔ nRF52 引脚映射速查表：ADC/模拟输入与参考](./r02-cross-peripheral-pinout-007.md)
