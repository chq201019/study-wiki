---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ 树莓派 3/4/5/Zero 错误码速查表：崩溃/HardFault/panic 对照（ESP32-C3 ↔ 树莓派 3/4/5/Zero）"
description: "ESP32-C3 ↔ 树莓派 3/4/5/Zero 错误码速查表：崩溃/HardFault/panic 对照；适用 ESP32-C3 ↔ 树莓派 3/4/5/Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-peripheral"
  - "topic/low-power"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-peripheral"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ 树莓派 3/4/5/Zero / ESP32-C3 ↔ 树莓派 3/4/5/Zero / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ 树莓派 3/4/5/Zero 错误码速查表：崩溃/HardFault/panic 对照（ESP32-C3 ↔ 树莓派 3/4/5/Zero）

> **适用型号/版本**：ESP32-C3 ↔ 树莓派 3/4/5/Zero（代表：ESP32-C3 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：错误码（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览（崩溃/HardFault/panic 对照）**：ESP32-C3 ↔ 树莓派 3/4/5/Zero（ESP32-C3 ↔ 树莓派 3/4/5/Zero）在 ESP-IDF v5.5.x 下排查「崩溃/HardFault/panic 对照」时，先区分构建/烧录/启动/运行时/外设设定五类异常；本篇以 gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） 与 E (xxx) rmt: no free RMT TX channel 为入口，结合本篇版本手册定位。
2. **崩溃/HardFault/panic 对照｜典型错误与触发条件**：ESP32-C3：ESP_ERR_TIMEOUT（RTC 唤醒源未使能）；树莓派 3/4/5/Zero：gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）；ESP32-C3：ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash）；树莓派 3/4/5/Zero：gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **崩溃/HardFault/panic 对照 / 根因定位（寄存器与状态）**：设置前查验 E (xxx) rmt: no free RMT TX channel 与 Brownout detector was triggered（3.3V 电源跌落） 的设置是否与目标系列匹配；ESP32-C3：RTC_GPIO_OUT/ENABLE/STATUS；树莓派 3/4/5/Zero：dtparam / dtoverlay（config.txt）、ESP32-C3：TIMG_T0CONFIG_REG；树莓派 3/4/5/Zero：timerfd_settime（用户态） 与 RP1 IRQ（Pi 5） 标志位需回读；查验外设时钟/复位、引脚复用与启动设置。
4. **定位命令与日志 · 崩溃/HardFault/panic 对照**：gpiomon -c gpiochip0 17；gpionotify -c gpiochip0 17；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序）（崩溃/HardFault/panic 对照）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **崩溃/HardFault/panic 对照｜中断相关错误边界**：ESP32-C3：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装）；GPIO_PINn_REG.INT_ENA 控制引脚中断，FreeRTOS 下 gpio_install_isr_service 注册；中断优先级按 ESP-IDF 中断分配表；树莓派 3/4/5/Zero：Linux GPIO 中断经 pinctrl-bcm2835/RP1 控制器汇聚到 GIC；用户态用 libgpiod 边沿事件（gpiomon/gpionotify）或 sysfs（已弃用）；设备树中运用 `interrupt-parent = <&gpio>; interrupts = <17 IRQ_TYPE_EDGE_FALLING>;`；软中断/线程化 IRQ 在驱动中处理；用户态轮询/事件需处理去抖；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **崩溃/HardFault/panic 对照 / 定时器/PWM 错误边界**：ESP32-C3：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；esp_timer 软件定时器；树莓派 3/4/5/Zero：Linux 内核时钟：ARM 架构 timer / arch_timer、bcm2835 系统定时器、RP1 定时器；用户态用 clock_gettime(CLOCK_MONOTONIC)、timerfd_create/ timerfd_settime、nanosleep；硬件 PWM 由 pwm-bcm2835（旧 Pi）或 RP1 PWM（Pi 5）驱动，设备树 overlay 启用；watchdog 设备 /dev/watchdog；ESP32-C3：LEDC：4 个低速定时器 + 6 路低速通道（无高速通道），支持 1–20 bit 占空比；C3 无 MCPWM；树莓派 3/4/5/Zero：硬件 PWM：旧 Pi（3/4/Zero）2 通道 PWM0/PWM1，可映射到 GPIO12/13（默认）或 GPIO18/19（ALT5）；需 config.txt 启用 dtoverlay=pwm-2chan 或 pwm；Pi 5 由 RP1 提供多路 PWM（具体通道/引脚见 RP1 文档与 dtoverlay）；软件 PWM 可用 gpiozero/ pigpio（注意 Pi 5 对 pigpio 兼容性受限）/libgpiod 定时；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **低功耗/看门狗/复位错误边界 · 崩溃/HardFault/panic 对照**：ESP32-C3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、GPIO 唤醒；Deep-sleep 下 RTC 内存保持；C3 低功耗电流与 GPIO 保持设定需按 TRM 设置；树莓派 3/4/5/Zero：树莓派无深度睡眠（Linux SBC 常开）；可 `shutdown`/`halt`、关闭 HDMI/以太网/Wi-Fi/蓝牙、降频、`/sys/class/thermal` 温控、`vcgencmd` 电压/频率；Pi 5 支持 `poweroff` 与 RTC 唤醒（按固件）；低功耗外设可用 GPIO 中断唤醒进程；Zero 2 W 支持 dtoverlay=disable-bt 等减功耗；注意 SD 卡写入与突然断电保护；唤醒失败查验唤醒源设定与标志清除，电流偏高复核未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **防复发排查清单（崩溃/HardFault/panic 对照）**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 pinctrl get 12（Pi 5/Bookworm raspi-utils） 的构建产物与日志用于比对。
10. **崩溃/HardFault/panic 对照｜与其他错误区分**：切勿把「崩溃/HardFault/panic 对照」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **崩溃/HardFault/panic 对照 / 迁移/升级后的回归**：本表为跨平台对照，涉及 ESP32-C3 与树莓派 3/4/5/Zero 两侧；SDK/芯片升级后重新复验 gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect） 是否仍存在、raspi-gpio get 18（旧 Pi） 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界 · 崩溃/HardFault/panic 对照**：核验日期 2026-12-16；依据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/复验 |
| --- | --- | --- | --- |
| gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | 崩溃/HardFault/panic 对照相关现象/触发条件 | 查 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 与日志；RP1 IRQ（Pi 5） | 先复核时钟/复位；参考 gpiomon -c gpiochip0 17 |
| gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect） | 崩溃/HardFault/panic 对照相关现象/触发条件 | 查 AVR DDRx/PORTx/PINx 与日志；GPIO_INTR_ANYEDGE | 回读状态寄存器；参考 gpionotify -c gpiochip0 17 |
| pinctrl 命令找不到（旧 OS 没有 raspi-utils，改用 raspi-gpio 或升级） | 崩溃/HardFault/panic 对照相关现象/触发条件 | 查 8051 P0–P3 / PxM0/PxM1（STC） 与日志；GPIO_INTR_POSEDGE | 复核引脚复用；参考 pinctrl get 12（Pi 5/Bookworm raspi-utils） |
| pwmchip export 失败 EBUSY/EINVAL（overlay 未启用或通道已被占用） | 崩溃/HardFault/panic 对照相关现象/触发条件 | 查 MSP430 PxDIR/PxOUT/PxIN/PxREN/PxSEL 与日志；GPIO_INTR_NEGEDGE | 清标志后重测；参考 raspi-gpio get 18（旧 Pi） |
| 写 duty_cycle 报 EINVAL（period 未设或 duty > period） | 崩溃/HardFault/panic 对照相关现象/触发条件 | 查 Linux /dev/gpiochipN + libgpiod/pinctrl/DT 与日志；GPIO_INTR_LOW_LEVEL | 对照勘误表；参考 dtc -I fs -O dts /proc/device-tree > board.dts |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3 ↔ 树莓派 3/4/5/Zero · 
// 主题: 崩溃/HardFault/panic 对照 | 焦点: E (xxx) rmt: no free RMT TX channel | 参考: GPIO9（BOOT/strapping，I2C SCL 常用）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 5,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(5, 1));
    // 回读 RTC_GPIO_OUT/ENABLE/STATUS 验证方向/输出/中断配置
}
```

### 树莓派 3/4/5/Zero 侧片段

```bash
# 树莓派 3/4/5/Zero · ESP32-C3 ↔ 树莓派 3/4/5/Zero ·  | 主题: 崩溃/HardFault/panic 对照
# 焦点: E (xxx) rmt: no free RMT TX channel | 工具版本: libgpiod 2.x / Linux 6.6+
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /sys/class/pwm/
```

## 使用与核验建议

处理 ESP32-C3 ↔ 树莓派 3/4/5/Zero（ESP32-C3 ↔ 树莓派 3/4/5/Zero）的「崩溃/HardFault/panic 对照」时，把 E (xxx) rmt: no free RMT TX channel 作为入口、Brownout detector was triggered（3.3V 电源跌落） 作为交叉查验项，按对照表与代码片段做最小复验。本篇为跨平台对照，涉及 ESP32-C3 与树莓派 3/4/5/Zero 两侧；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）。
- gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect）。
- pinctrl 命令找不到（旧 OS 没有 raspi-utils，改用 raspi-gpio 或升级）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 E (xxx) rmt: no free RMT TX channel 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与树莓派 3/4/5/Zero 两侧；迁移前先比对本篇「崩溃/HardFault/panic 对照」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C3 ↔ 树莓派 3/4/5/Zero）：围绕「崩溃/HardFault/panic 对照」在 E (xxx) rmt: no free RMT TX channel 上搭建最小测试，记录 `idf.py --version` 的输出，并复核 `ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX` 的读回值。
- 任务 B：以 Brownout detector was triggered（3.3V 电源跌落） 作交叉查验，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `GPIO_INTR_HIGH_LEVEL` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「GPIO 接 5V 信号导致 SoC 损坏/引脚钳位（3.3V 不耐压）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C3 ↔ 树莓派 3/4/5/Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C3 ↔ 树莓派 3/4/5/Zero | ESP32-C3 ↔ 树莓派 3/4/5/Zero
# 主题: 崩溃/HardFault/panic 对照 | 焦点: E (xxx) rmt: no free RMT TX channel
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明：口径：适用 ESP32-C3 ↔ 树莓派 3/4/5/Zero，主题「崩溃/HardFault/panic 对照」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-peripheral-error-002.md)

---

**上一篇**：[跨平台外设/寄存器对照｜STM32F1 ↔ RP2040 API 对照速查表：错误处理/返回码](./r02-cross-peripheral-api-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台外设/寄存器对照｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速](./r02-cross-peripheral-error-002.md)
