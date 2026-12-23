---
title: "RP2350 移植/验证速查表：从 ESP32-S3 迁到 RP2350——引脚复用与启动约束迁移（ESP32-S3 → RP2350）"
description: "RP2350 移植/验证速查表：引脚复用与启动约束迁移；适用 ESP32-S3 → RP2350 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2350"
  - "topic/interrupt"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2350"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2350 / ESP32-S3 → RP2350 / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
  - "RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）"
---

# RP2350 移植/验证速查表：从 ESP32-S3 迁到 RP2350——引脚复用与启动约束迁移（ESP32-S3 → RP2350）

> **适用型号/版本**：RP2350（代表：ESP32-S3 → RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 → RP2350
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 表型/平台组：移植/复验（rp2040-rp2350 / rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 ESP32-S3 平台迁到 RP2350 平台）**：目标为 RP2350（ESP32-S3 → RP2350），目标 SDK 为 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；源平台为 ESP32-S3（ESP-IDF v5.5.x）。本表围绕「引脚复用与启动约束迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-S3 平台迁到 RP2350 平台｜核心差异总览**：源 GPIO 模型 IO_MUX_GPIOx_REG；目标 GPIO 模型 POWMAN_* 低功耗寄存器（按 TRM）；源中断：可设置中断亲和性；目标中断：Cortex-M33 NVIC（RISC-V 模式使用 PLIC/CLINT）：每 GPIO 4 种中断，经 IO_BANK0 INTR0–3 汇聚。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 ESP32-S3 平台迁到 RP2350 平台 / 引脚/封装/电气复核**：源引脚条件 GPIO26–GPIO32（SPI Flash/PSRAM 占用），电平 3.3 V；GPIO 非 5 V 耐压；目标引脚条件 GPIO10–GPIO13（SPI1/HSTX 复用），电平 3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 ESP32-S3 平台迁到 RP2350 平台**：把源侧 esp_deep_sleep_start 改写为目标侧 gpio_set_irq_enabled_with_callback，并且按 POWMAN_* 低功耗寄存器（按 TRM） 设定方向/上下拉/复用；目标侧 RP2350 GPIO 运用 IO_BANK0/PADS_BANK0/SIO 结构，FUNCSEL 增加 HSTX、CORESIGHT 等
5. **中断与回调改写（从 ESP32-S3 平台迁到 RP2350 平台）**：源运用 RTC WDT，目标运用 TIMER_IRQ_2；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **从 ESP32-S3 平台迁到 RP2350 平台｜定时器/PWM/时钟改写**：源定时器 S3 另有 LP 定时器与 esp_timer；目标定时器 hardware_timer（64-bit 微秒计数器，4 个 alarm）；将源寄存器 TIMG_T0ALARMHI_REG 与目标 TIMER_ARMED 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **从 ESP32-S3 平台迁到 RP2350 平台 / 低功耗/看门狗改写**：源低功耗支持 RTC 定时器、ext0/ext1、LP GPIO 唤醒；目标低功耗 Sleep（WFI/WFE）、Dormant、Power-down（POWMAN 管理多电源域、AON timer 唤醒、引脚唤醒）；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 ESP32-S3 平台迁到 RP2350 平台**：目标构建命令 picotool info -a build/blink.uf2；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 idf.py build）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版）（从 ESP32-S3 平台迁到 RP2350 平台）**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 ESP32-S3 平台迁到 RP2350 平台｜复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 picotool load -x build/blink.uf2 的构建与烧录记录。
11. **从 ESP32-S3 平台迁到 RP2350 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 ESP32-S3 平台迁到 RP2350 平台**：核验日期 2026-12-16；源平台基于 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；目标平台基于 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman） 与 RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | IO_MUX_GPIOx_REG | POWMAN_* 低功耗寄存器（按 TRM） | 按引脚复用与启动约束迁移改写并回归复验；目标 RP2350 |
| 中断与回调 | RTC WDT | TIMER_IRQ_2 | 按引脚复用与启动约束迁移改写并回归复验；目标 RP2350 |
| 定时器/PWM | TIMG_T0ALARMHI_REG | TIMER_ARMED | 按引脚复用与启动约束迁移改写并回归测试；目标 RP2350 |
| 低功耗/唤醒 | RTC_GPIO_ENABLE_W1TS_REG | RESETS_RESET | 按引脚复用与启动约束迁移改写并回归复验；目标 RP2350 |
| 工具链/烧录 | idf.py build | picotool info -a build/blink.uf2 | 按引脚复用与启动约束迁移改写并回归复验；目标 RP2350 |

## 命令 / 代码片段

```c
// pico-sdk 2.1.x · RP2350 · ESP32-S3 → RP2350 · 
// 主题: 引脚复用与启动约束迁移 | 焦点: GPIO22（WS2812 PIO 常用） | PICO_BOARD=pico2
#include "pico/stdlib.h"
#include "hardware/pwm.h"
int main(void) {
    gpio_set_function(14, GPIO_FUNC_PWM);
    uint slice = pwm_gpio_to_slice_num(14);
    pwm_set_wrap(slice, 24999);
    pwm_set_chan_level(slice, pwm_gpio_to_channel(14), 1000);
    pwm_set_enabled(slice, true);
    return 0;
}
```

## 使用与核验建议

处理 RP2350（ESP32-S3 → RP2350）的「引脚复用与启动约束迁移」时，把 GPIO22（WS2812 PIO 常用） 作为入口、GPIO26–GPIO29（ADC0–ADC3，含 E9 勘误注意） 作为交叉比对项，按对照表与代码片段做最小测试。宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- PWM 无输出（slice 未使能或 TOP=0）。
- XOSC_STARTUP_TIMEOUT（12 MHz 晶振未起振）。
- RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 GPIO22（WS2812 PIO 常用） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚与电气）：比对 ESP32-S3 与 RP2350 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 GPIO22（WS2812 PIO 常用） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 IO_MUX_GPIOx_REG / esp_deep_sleep_start 改为目标侧 POWMAN_* 低功耗寄存器（按 TRM） / gpio_set_irq_enabled_with_callback，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 RTC WDT 到 TIMER_IRQ_2、TIMG_T0ALARMHI_REG 到 TIMER_ARMED，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 RESETS_RESET 设置低功耗与唤醒，按 picotool info -a build/blink.uf2 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（ESP32-S3 → RP2350）：围绕「引脚复用与启动约束迁移」在 GPIO22（WS2812 PIO 常用） 上搭建最小复验，记录 `picotool info -a build/blink.uf2` 的输出，并比对 `IO_BANK0_GPIOx_INTR0–3` 的读回值。
- 任务 B：以 GPIO26–GPIO29（ADC0–ADC3，含 E9 勘误注意） 作交叉复核，对照 `WATCHDOG_CTRL/TICK/LOAD` 与 `PIO1_IRQ_0` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「OTP 写保护/安全启动设置错误导致无法启动或无法调试」边界场景，按本篇定位步骤排查并用 `picotool reboot -u` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3 → RP2350｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RP2350 | ESP32-S3 → RP2350
# 主题: 引脚复用与启动约束迁移 | 焦点: GPIO22（WS2812 PIO 常用）
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
minicom -D /dev/ttyACM0 -b 115200
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）
- RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）

- 口径说明：口径：适用 ESP32-S3 → RP2350，主题「引脚复用与启动约束迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rp2350-porting-002.md)

---

**上一篇**：[RP2350 引脚映射速查表：Flash/PSRAM 占用引脚（RP2350-Zero · R0](./r02-rp2350-pinout-013.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——RTOS/SDK 适配迁](./r02-rp2350-porting-002.md)
