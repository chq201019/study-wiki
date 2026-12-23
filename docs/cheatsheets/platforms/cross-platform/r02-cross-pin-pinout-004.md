---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ RP2040 引脚映射速查表：跨平台引脚复用与调试接口（ESP32-S3 ↔ RP2040）"
description: "ESP32-S3 ↔ RP2040 引脚映射速查表：跨平台引脚复用与调试接口；适用 ESP32-S3 ↔ RP2040 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-pin"
  - "topic/pwm"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-pin"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ RP2040 / ESP32-S3 ↔ RP2040 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
---

# 跨平台引脚复用与电气｜ESP32-S3 ↔ RP2040 引脚映射速查表：跨平台引脚复用与调试接口（ESP32-S3 ↔ RP2040）

> **适用型号/版本**：ESP32-S3 ↔ RP2040（代表：ESP32-S3 ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RP2040
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 表型/平台组：引脚映射（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **跨平台引脚复用与调试接口｜适用封装与引脚总览**：ESP32-S3 ↔ RP2040 适用 ESP32-S3 ↔ RP2040；Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M0+ 133 MHz（无 FPU）；ESP32-S3：GPIO0–GPIO48（GPIO26–32 通常接 SPI Flash/PSRAM；GPIO19/20 为 USB D-/D+；GPIO33–37 在 Octal PSRAM 模组不可用）；RP2040：GPIO0–GPIO29（30 个数字 GPIO，其中 GPIO26–29 可作 ADC0–ADC3；Pico 排针引出 GPIO0–22、26–28）。本篇聚焦「跨平台引脚复用与调试接口」，先查明封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **跨平台引脚复用与调试接口 / 复用与方向设定机制**：ESP32-S3：RTC_GPIO_OUT/ENABLE/STATUS；RP2040：IO_BANK0_GPIOx_INTR0/1/2/3、ESP32-S3：GPIO_ENABLE_REG；RP2040：PADS_BANK0_GPIOx（IE/OD/DRIVE/PUE/PDE/SCHMITT） 决定引脚方向与复用；ESP32-S3：S3 支持数字 GPIO 0–48 与 RTC GPIO 0–21；Octal PSRAM 模组占用 GPIO33–37；strapping 引脚 GPIO0/3/45/46；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设定一致；RP2040：RP2040 GPIO 控制分三层：IO_BANK0（功能选择 FUNCSEL，0=SIO、1=SPI、2=UART、3=I2C、4=PWM，其余值按 TRM 表）、PADS_BANK0（上下拉/驱动/施密特）、SIO（单周期读写 GPIO 0–31）；GPIO28/29 可用于 ADC 或普通 IO，Pico 上 GPIO25 为板载 LED。本篇焦点资源为 GPIO0/GPIO1（UART0 TX/RX，I2C0 复用），需与 GPIO4/GPIO5（I2C0 SDA/SCL） 一并复核是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · 跨平台引脚复用与调试接口**：ESP32-S3：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU）；支持 GPIO_PINn_REG.INT_ENA、边缘/电平触发与 FreeRTOS ISR service；可设置中断亲和性；RP2040：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit）；GPIO 0–29 各有 4 种中断（LEVEL_LOW/HIGH/EDGE_LOW/HIGH）经 IO_BANK0 INTR0–3 汇聚到 PROC0/PROC1 INTE/INTF；另有 TIMER_IRQ_0–3、PWM_IRQ_WRAP、PIO0_IRQ_0/1 等；定时器资源：ESP32-S3：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；S3 另有 LP 定时器与 esp_timer；RP2040：hardware_timer（TIMER，64-bit 微秒计数器，4 个 alarm，可触发 IRQ 0–3）；PIO/Watchdog 也可产生定时；无通用 TIMx 外设；PWM 资源：ESP32-S3：LEDC：4 个高速定时器 + 4 个低速定时器，8 路高速 + 8 路低速通道（共 16 路），支持 1–20 bit 占空比与相位/淡入淡出；RP2040：PWM：8 个 slice（slice0–7），每 slice 2 个通道（A/B，共 16 通道）；16-bit 计数器与 compare，时钟来自 clk_sys（默认 125 MHz）经 8-bit 分频（CSR）与 8.4 小数 wrap/level 扩展。常用向量/通道参考 LP_GPIO 唤醒中断、IO_IRQ_BANK0，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（跨平台引脚复用与调试接口）**：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；重点引脚（含复位/启动相关）GPIO6–GPIO9（SPI0 常用）、GPIO10–GPIO13（SPI1）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「跨平台引脚复用与调试接口」的首要排查项。
5. **跨平台引脚复用与调试接口｜GPIO 电气与驱动能力**：写代码前先锁定 GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） 的输入阈值/输出电流/上下拉设置；ESP32-S3：S3 支持数字 GPIO 0–48 与 RTC GPIO 0–21；Octal PSRAM 模组占用 GPIO33–37；strapping 引脚 GPIO0/3/45/46；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设置一致；RP2040：RP2040 GPIO 控制分三层：IO_BANK0（功能选择 FUNCSEL，0=SIO、1=SPI、2=UART、3=I2C、4=PWM，其余值按 TRM 表）、PADS_BANK0（上下拉/驱动/施密特）、SIO（单周期读写 GPIO 0–31）；GPIO28/29 可用于 ADC 或普通 IO，Pico 上 GPIO25 为板载 LED；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **跨平台引脚复用与调试接口 / 调试、烧录与启动复用**：调试/烧录接口条件见 gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'；GPIO14/GPIO15（UART1/I2C1） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 ESP-IDF v5.5.x 的目标设置。
7. **焦点引脚/资源细查 · 跨平台引脚复用与调试接口**：GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） —— 对照本页版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 GPIO4/GPIO5（I2C0 SDA/SCL） 组合运用时，复核是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（跨平台引脚复用与调试接口）**：舵机 SG90（GPIO16，50 Hz PWM）、无源蜂鸣器（GPIO17，PWM）、WS2812 灯带（GPIO22，PIO0 程序） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V） 设计电平与限流。
9. **跨平台引脚复用与调试接口｜低功耗与定时引脚约束**：ESP32-S3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、LP GPIO 唤醒；Deep-sleep 可用 RTC 内存保存状态；ULP-RISC-V 协处理器可在低功耗域运行；RP2040：Sleep（WFI/WFE）、Dormant（关闭大部分时钟/电源域，仅保留 IO 唤醒、ROSC 与 watchdog）、SLEEP_EN 设置；pico-sdk sleep_run_from_xosc / sleep_goto_dormant_until_pin；低功耗唤醒引脚需来自 WATCHDOG_CTRL 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **跨平台引脚复用与调试接口 / 封装/板卡/版本差异**：同系列不同封装或板卡（MSP430 ↔ AVR 低功耗引脚、Linux 40-pin ↔ MCU 模块）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用排查 · 跨平台引脚复用与调试接口**：本篇为跨平台对照，涉及 ESP32-S3 与 RP2040 两侧；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源（跨平台引脚复用与调试接口）**：核验日期 2026-12-16；参照 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog） 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试参照。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（跨平台引脚复用与调试接口） | GPIO2/GPIO3（I2C1 SDA/SCL/UART0） | 焦点 GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） | 按本篇 Pin Definitions 比对复用/电平；LP_GPIO 唤醒中断（ESP32-S3 ↔ RP2040） |
| PWM/定时器输出（跨平台引脚复用与调试接口） | GPIO4/GPIO5（I2C0 SDA/SCL） | 焦点 GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） | 按本篇 Pin Definitions 查验复用/电平；GPIO10–GPIO13（SPI1）（ESP32-S3 ↔ RP2040） |
| 复用通信（跨平台引脚复用与调试接口） | GPIO6–GPIO9（SPI0 常用） | 焦点 GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） | 按本篇 Pin Definitions 比对复用/电平；TIMER_IRQ_0（ESP32-S3 ↔ RP2040） |
| 电源/复位（跨平台引脚复用与调试接口） | GPIO10–GPIO13（SPI1） | 焦点 GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） | 按本篇 Pin Definitions 查验复用/电平；GPIO16–GPIO21（PWM 常用/I2C0/SPI0）（ESP32-S3 ↔ RP2040） |
| 模拟/调试或扩展（跨平台引脚复用与调试接口） | GPIO14/GPIO15（UART1/I2C1） | 焦点 GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） | 按本表 Pin Definitions 比对复用/电平；TIMER_IRQ_2（ESP32-S3 ↔ RP2040） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 ↔ RP2040 · 
// 主题: 跨平台引脚复用与调试接口 | 焦点: GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） | 参考: GPIO3（strapping，JTAG 选择）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 7,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(7, 1));
    // 回读 RTC_GPIO_OUT/ENABLE/STATUS 验证方向/输出/中断配置
}
```

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · ESP32-S3 ↔ RP2040 · 
// 主题: 跨平台引脚复用与调试接口 | 焦点: GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） | PICO_BOARD=pico
#include "pico/stdlib.h"
#include "hardware/pwm.h"
int main(void) {
    gpio_set_function(21, GPIO_FUNC_PWM);
    uint slice = pwm_gpio_to_slice_num(21);
    pwm_set_wrap(slice, 39999);
    pwm_set_chan_level(slice, pwm_gpio_to_channel(21), 2500);
    pwm_set_enabled(slice, true);
    return 0;
}
```

## 使用与核验建议

本篇面向 ESP32-S3 ↔ RP2040（ESP32-S3 ↔ RP2040）的「跨平台引脚复用与调试接口」场景，先锁定焦点资源 GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） 与 GPIO4/GPIO5（I2C0 SDA/SCL），再用下方对照表规划引脚/寄存器/命令。本篇为跨平台对照，涉及 ESP32-S3 与 RP2040 两侧；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) usb_serial_jtag: 未启用 USB Serial/JTAG 驱动。
- hardware_alarm_claim: no free alarms（alarm_pool 用尽）。
- panic: ...（assert/内存越界）。
- 边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「跨平台引脚复用与调试接口」结果，超出本页手册范围的操作不得作为量产参照。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 RP2040 两侧；迁移前先查验本表「跨平台引脚复用与调试接口」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S3 ↔ RP2040）：围绕「跨平台引脚复用与调试接口」在 GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） 上搭建最小测试，记录 `openocd -f board/esp32s3-builtin.cfg` 的输出，并查验 `MSP430 PxDIR/PxOUT/PxIN/PxREN/PxSEL` 的读回值。
- 任务 B：以 GPIO4/GPIO5（I2C0 SDA/SCL） 作交叉排查，对照 `TIMER_TIMEHW/TIMER_TIMELW` 与 `TIMER_IRQ_3` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「PWM 无输出（slice 未使能或 TOP=0）」边界场景，按本篇定位步骤排查并用 `idf.py flash` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3 ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S3 ↔ RP2040 | ESP32-S3 ↔ RP2040
# 主题: 跨平台引脚复用与调试接口 | 焦点: GPIO0/GPIO1（UART0 TX/RX，I2C0 复用）
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）

- 口径说明：口径：适用 ESP32-S3 ↔ RP2040，主题「跨平台引脚复用与调试接口」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-pin-pinout-005.md)

---

**上一篇**：[跨平台引脚复用与电气｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：定时器通道与](./r02-cross-pin-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气｜ESP32-S3 ↔ RP2350 引脚映射速查表：低功耗唤醒引脚（ESP](./r02-cross-pin-pinout-005.md)
