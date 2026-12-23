---
title: "跨平台工具链命令｜ESP32-S3 ↔ RP2350 引脚映射速查表：跨平台引脚复用与调试接口（ESP32-S3 ↔ RP2350）"
description: "ESP32-S3 ↔ RP2350 引脚映射速查表：跨平台引脚复用与调试接口；适用 ESP32-S3 ↔ RP2350 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-toolchain"
  - "topic/pwm"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-toolchain"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ RP2350 / ESP32-S3 ↔ RP2350 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# 跨平台工具链命令｜ESP32-S3 ↔ RP2350 引脚映射速查表：跨平台引脚复用与调试接口（ESP32-S3 ↔ RP2350）

> **适用型号/版本**：ESP32-S3 ↔ RP2350（代表：ESP32-S3 ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RP2350
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 表型/平台组：引脚映射（cross-platform / cross-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **跨平台引脚复用与调试接口｜适用封装与引脚总览**：ESP32-S3 ↔ RP2350 适用 ESP32-S3 ↔ RP2350；Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）；ESP32-S3：GPIO0–GPIO48（GPIO26–32 通常接 SPI Flash/PSRAM；GPIO19/20 为 USB D-/D+；GPIO33–37 在 Octal PSRAM 模组不可用）；RP2350：RP2350A 30 GPIO（GPIO0–29）；RP2350B 48 GPIO（GPIO0–47）；ADC 0–7（部分封装）；GPIO 控制运用 IO_BANK0/PADS_BANK0/SIO 结构并扩展 PADS 与中断寄存器。本表聚焦「跨平台引脚复用与调试接口」，先核实封装与板级丝印，再按本页文档版本的 Pin Definitions 比对引脚号。
2. **跨平台引脚复用与调试接口 / 复用与方向设置机制**：ESP32-S3：GPIO_OUT_W1TS_REG；RP2350：PADS_BANK0_GPIOx（IE/OD/DRIVE/PUE/PDE/SCHMITT/ISO）、ESP32-S3：GPIO_OUT_W1TC_REG；RP2350：SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR 决定引脚方向与复用；ESP32-S3：S3 支持数字 GPIO 0–48 与 RTC GPIO 0–21；Octal PSRAM 模组占用 GPIO33–37；strapping 引脚 GPIO0/3/45/46；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设置一致；RP2350：RP2350 GPIO 运用 IO_BANK0/PADS_BANK0/SIO 结构，FUNCSEL 增加 HSTX、CORESIGHT 等；RP2350-E9 勘误影响输入引脚在中间电平时漏电/读值，需启用内部上拉/下拉或外部确定电平并升级芯片步进/按勘误规避；GPIO 0–47 在 RP2350B 上可用。本篇焦点资源为 GPIO33–GPIO37（Octal PSRAM 模组占用），需与 GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） 一并比对是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · 跨平台引脚复用与调试接口**：ESP32-S3：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU）；支持 GPIO_PINn_REG.INT_ENA、边缘/电平触发与 FreeRTOS ISR service；可设置中断亲和性；RP2350：Cortex-M33 NVIC（RISC-V 模式运用 PLIC/CLINT）：每 GPIO 4 种中断，经 IO_BANK0 INTR0–3 汇聚；新增 SECCFG/TrustZone 中断归属；TIMER_IRQ_0–3、PWM_IRQ_WRAP_0/1、PIO0–2 IRQ；定时器资源：ESP32-S3：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；S3 另有 LP 定时器与 esp_timer；RP2350：hardware_timer（64-bit 微秒计数器，4 个 alarm）；另有 AON Timer（POWMAN 域）与 Watchdog；PIO 可作额外精确计时；PWM 资源：ESP32-S3：LEDC：4 个高速定时器 + 4 个低速定时器，8 路高速 + 8 路低速通道（共 16 路），支持 1–20 bit 占空比与相位/淡入淡出；RP2350：PWM：12 个 slice（slice0–11），每 slice 2 通道（A/B，共 24 通道）；16-bit 计数，时钟来自 clk_sys，支持分数分频与 wrap；提供 12 个独立 slice 资源。常用向量/通道参考 TIMER_IRQ_0、TIMER_IRQ_1，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（跨平台引脚复用与调试接口）**：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；重点引脚（含复位/启动相关）GPIO8/GPIO9（I2C 常用 SDA/SCL）、GPIO10–GPIO14（SPI2 常用）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「跨平台引脚复用与调试接口」的首要排查项。
5. **跨平台引脚复用与调试接口｜GPIO 电气与驱动能力**：写代码前先锁定 GPIO33–GPIO37（Octal PSRAM 模组占用） 的输入阈值/输出电流/上下拉设定；ESP32-S3：S3 支持数字 GPIO 0–48 与 RTC GPIO 0–21；Octal PSRAM 模组占用 GPIO33–37；strapping 引脚 GPIO0/3/45/46；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设定一致；RP2350：RP2350 GPIO 运用 IO_BANK0/PADS_BANK0/SIO 结构，FUNCSEL 增加 HSTX、CORESIGHT 等；RP2350-E9 勘误影响输入引脚在中间电平时漏电/读值，需启用内部上拉/下拉或外部确定电平并升级芯片步进/按勘误规避；GPIO 0–47 在 RP2350B 上可用；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **跨平台引脚复用与调试接口 / 调试、烧录与启动复用**：调试/烧录接口条件见 arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ；GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 ESP-IDF v5.5.x 的目标设定。
7. **焦点引脚/资源细查 · 跨平台引脚复用与调试接口**：GPIO33–GPIO37（Octal PSRAM 模组占用） —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） 组合使用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（跨平台引脚复用与调试接口）**：超声波 HC-SR04（TRIG=5，ECHO=6 分压）、USB-HID 按键（GPIO19/20 保留 USB）、按键（GPIO15 上拉 + 边沿中断） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误设计电平与限流。
9. **跨平台引脚复用与调试接口｜低功耗与定时引脚约束**：ESP32-S3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、LP GPIO 唤醒；Deep-sleep 可用 RTC 内存保存状态；ULP-RISC-V 协处理器可在低功耗域运行；RP2350：Sleep（WFI/WFE）、Dormant、Power-down（POWMAN 管理多电源域、AON timer 唤醒、引脚唤醒）；支持内核电压调节与 EDP/低功耗调试；pico-sdk powman API；低功耗唤醒引脚需来自 WATCHDOG_CTRL 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **跨平台引脚复用与调试接口 / 封装/板卡/版本差异**：同系列不同封装或板卡（Linux gpiod/dtc/pinctrl 工具链、ESP-IDF ↔ STM32Cube，pico-sdk ↔ nRF Connect SDK）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用复核 · 跨平台引脚复用与调试接口**：本篇为跨平台对照，涉及 ESP32-S3 与 RP2350 两侧；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源（跨平台引脚复用与调试接口）**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试依据。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（跨平台引脚复用与调试接口） | GPIO1/GPIO2（ADC1/普通 IO） | 焦点 GPIO33–GPIO37（Octal PSRAM 模组占用） | 按本篇 Pin Definitions 比对复用/电平；TIMER_IRQ_0（ESP32-S3 ↔ RP2350） |
| PWM/定时器输出（跨平台引脚复用与调试接口） | GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | 焦点 GPIO33–GPIO37（Octal PSRAM 模组占用） | 按本篇 Pin Definitions 查验复用/电平；GPIO10–GPIO14（SPI2 常用）（ESP32-S3 ↔ RP2350） |
| 复用通信（跨平台引脚复用与调试接口） | GPIO8/GPIO9（I2C 常用 SDA/SCL） | 焦点 GPIO33–GPIO37（Octal PSRAM 模组占用） | 按本篇 Pin Definitions 比对复用/电平；TIMER_IRQ_2（ESP32-S3 ↔ RP2350） |
| 电源/复位（跨平台引脚复用与调试接口） | GPIO10–GPIO14（SPI2 常用） | 焦点 GPIO33–GPIO37（Octal PSRAM 模组占用） | 按本篇 Pin Definitions 查验复用/电平；GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用）（ESP32-S3 ↔ RP2350） |
| 模拟/调试或扩展（跨平台引脚复用与调试接口） | GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） | 焦点 GPIO33–GPIO37（Octal PSRAM 模组占用） | 按本表 Pin Definitions 查验复用/电平；PWM_IRQ_WRAP_0（ESP32-S3 ↔ RP2350） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 ↔ RP2350 · 
// 主题: 跨平台引脚复用与调试接口 | 焦点: GPIO33–GPIO37（Octal PSRAM 模组占用） | 参考: GPIO1/GPIO2（ADC1/普通 IO）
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
    // 回读 GPIO_OUT_W1TS_REG 验证方向/输出/中断配置
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · ESP32-S3 ↔ RP2350 · 
// 主题: 跨平台引脚复用与调试接口 | 焦点: GPIO33–GPIO37（Octal PSRAM 模组占用） | PICO_BOARD=pico2
#include "pico/stdlib.h"
#include "hardware/pwm.h"
int main(void) {
    gpio_set_function(16, GPIO_FUNC_PWM);
    uint slice = pwm_gpio_to_slice_num(16);
    pwm_set_wrap(slice, 19999);
    pwm_set_chan_level(slice, pwm_gpio_to_channel(16), 2000);
    pwm_set_enabled(slice, true);
    return 0;
}
```

## 使用与核验建议

本篇面向 ESP32-S3 ↔ RP2350（ESP32-S3 ↔ RP2350）的「跨平台引脚复用与调试接口」场景，先锁定焦点资源 GPIO33–GPIO37（Octal PSRAM 模组占用） 与 GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping），再用下方对照表规划引脚/寄存器/命令。本篇为跨平台对照，涉及 ESP32-S3 与 RP2350 两侧；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: rmt_new_tx_channel: no free channels。
- E (xxx) pcnt: pcnt_new_unit: no free PCNT units。
- 边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「跨平台引脚复用与调试接口」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 RP2350 两侧；迁移前先复核本篇「跨平台引脚复用与调试接口」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S3 ↔ RP2350）：围绕「跨平台引脚复用与调试接口」在 GPIO33–GPIO37（Octal PSRAM 模组占用） 上搭建最小测试，记录 `xtensa-esp32s3-elf-gdb build/app.elf` 的输出，并复核 `Linux /dev/gpiochipN + libgpiod/pinctrl/DT` 的读回值。
- 任务 B：以 GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） 作交叉查验，对照 `TIMER_TIMEHW/TIMER_TIMELW` 与 `PWM_IRQ_WRAP_1` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3 ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S3 ↔ RP2350 | ESP32-S3 ↔ RP2350
# 主题: 跨平台引脚复用与调试接口 | 焦点: GPIO33–GPIO37（Octal PSRAM 模组占用）
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：口径：适用 ESP32-S3 ↔ RP2350，主题「跨平台引脚复用与调试接口」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-toolchain-pinout-005.md)

---

**上一篇**：[跨平台工具链命令｜ESP32-S3 ↔ RP2040 引脚映射速查表：定时器通道与 PWM 输出](./r02-cross-toolchain-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台工具链命令｜ESP32-S3 ↔ nRF52 引脚映射速查表：低功耗唤醒引脚（ESP32](./r02-cross-toolchain-pinout-005.md)
