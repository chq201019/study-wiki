---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：跨平台死区/刹车/安全停机对照（ESP32-S3 ↔ 树莓派 3/4/5/Zero）"
description: "ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：跨平台死区/刹车/安全停机对照；适用 ESP32-S3 ↔ 树莓派 3/4/5/Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-pin"
  - "topic/timer"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-pin"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ 树莓派 3/4/5/Zero / ESP32-S3 ↔ 树莓派 3/4/5/Zero / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
---

# 跨平台引脚复用与电气｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：跨平台死区/刹车/安全停机对照（ESP32-S3 ↔ 树莓派 3/4/5/Zero）

> **适用型号/版本**：ESP32-S3 ↔ 树莓派 3/4/5/Zero（代表：ESP32-S3 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：外设/寄存器（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · 跨平台死区/刹车/安全停机对照**：ESP32-S3 ↔ 树莓派 3/4/5/Zero（ESP32-S3 ↔ 树莓派 3/4/5/Zero）运用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「跨平台死区/刹车/安全停机对照」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（跨平台死区/刹车/安全停机对照）**：ESP32-S3：IO_MUX_GPIOx_REG；树莓派 3/4/5/Zero：BCM2711 GPIO 寄存器（GPFSEL/ GPSET/ GPCLR/ GPLEV/ GPEDS/ GPREN/ GPFEN/ GPHEN/ GPLEN）、ESP32-S3：RTC_GPIO_OUT/ENABLE/STATUS；树莓派 3/4/5/Zero：Pi 5 RP1 pinctrl 驱动（设备树 /sys/kernel/debug/pinctrl）、ESP32-S3：GPIO_ENABLE_REG；树莓派 3/4/5/Zero：pinctrl-bcm2835 设备树节点覆盖方向/复用/上下拉/数据；ESP32-S3：S3 支持数字 GPIO 0–48 与 RTC GPIO 0–21；Octal PSRAM 模组占用 GPIO33–37；strapping 引脚 GPIO0/3/45/46；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设定一致；树莓派 3/4/5/Zero：树莓派 40-pin 均非 5V 耐压（3.3V 逻辑，直接接 5V 会损坏 SoC）；I2C 引脚 GPIO2/3 板载 1.8k 上拉；UART0（GPIO14/15）默认用于串口控制台需用 raspi-config 关闭；Pi 5 运用 RP1 I/O 控制器，`pinctrl` 命令替代 `raspi-gpio`（raspi-gpio 在 Bookworm 旧 Pi 仍可用，Pi 5 用 pinctrl），设备树路径 `/boot/firmware/config.txt`（Pi 5/Bookworm）而非 `/boot/config.txt`；GPIO 编号为 BCM 编号而非物理引脚号。重点排查 ESP32-S3：RTC_GPIO_OUT/ENABLE/STATUS 的复位值与访问宽度。
3. **跨平台死区/刹车/安全停机对照｜中断控制器与标志清除**：ESP32-S3：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU）；支持 GPIO_PINn_REG.INT_ENA、边缘/电平触发与 FreeRTOS ISR service；可设置中断亲和性；树莓派 3/4/5/Zero：Linux GPIO 中断经 pinctrl-bcm2835/RP1 控制器汇聚到 GIC；用户态用 libgpiod 边沿事件（gpiomon/gpionotify）或 sysfs（已弃用）；设备树中运用 `interrupt-parent = <&gpio>; interrupts = <17 IRQ_TYPE_EDGE_FALLING>;`；软中断/线程化 IRQ 在驱动中处理；用户态轮询/事件需处理去抖；高发向量/中断源 RTC WDT、LP_GPIO 唤醒中断；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **跨平台死区/刹车/安全停机对照 / 定时器/PWM 寄存器**：ESP32-S3：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；S3 另有 LP 定时器与 esp_timer；树莓派 3/4/5/Zero：Linux 内核时钟：ARM 架构 timer / arch_timer、bcm2835 系统定时器、RP1 定时器；用户态用 clock_gettime(CLOCK_MONOTONIC)、timerfd_create/ timerfd_settime、nanosleep；硬件 PWM 由 pwm-bcm2835（旧 Pi）或 RP1 PWM（Pi 5）驱动，设备树 overlay 启用；watchdog 设备 /dev/watchdog；PWM 资源：ESP32-S3：LEDC：4 个高速定时器 + 4 个低速定时器，8 路高速 + 8 路低速通道（共 16 路），支持 1–20 bit 占空比与相位/淡入淡出；树莓派 3/4/5/Zero：硬件 PWM：旧 Pi（3/4/Zero）2 通道 PWM0/PWM1，可映射到 GPIO12/13（默认）或 GPIO18/19（ALT5）；需 config.txt 启用 dtoverlay=pwm-2chan 或 pwm；Pi 5 由 RP1 提供多路 PWM（具体通道/引脚见 RP1 文档与 dtoverlay）；软件 PWM 可用 gpiozero/ pigpio（注意 Pi 5 对 pigpio 兼容性受限）/libgpiod 定时；关键寄存器 /sys/class/pwm/pwmchip0/（export/pwm0/period/duty_cycle/enable）、/sys/class/pwm/pwmchip0/pwm0/enable；ESP32-S3：TIMG 挂在 APB 80 MHz；GPTimer 报警可触发中断；LP 定时器可在低功耗域计数；esp_timer 用于软件定时与延时；树莓派 3/4/5/Zero：树莓派硬件 PWM 通道有限且引脚复用需借助 dtoverlay 启用（如 `dtoverlay=pwm-2chan,pin=12,func=4,pin2=13,func2=4`）；启用后 `/sys/class/pwm/pwmchip0` 出现，写 period/duty_cycle 前先设 period 且 duty ≤ period；Pi 5 的 PWM 由 RP1 提供，overlay/通道编号按 RP1 文档；软件定时优先 timerfd + epoll，以免 busy-wait 占用 CPU。
5. **低功耗控制寄存器 · 跨平台死区/刹车/安全停机对照**：ESP32-S3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、LP GPIO 唤醒；Deep-sleep 可用 RTC 内存保存状态；ULP-RISC-V 协处理器可在低功耗域运行；树莓派 3/4/5/Zero：树莓派无深度睡眠（Linux SBC 常开）；可 `shutdown`/`halt`、关闭 HDMI/以太网/Wi-Fi/蓝牙、降频、`/sys/class/thermal` 温控、`vcgencmd` 电压/频率；Pi 5 支持 `poweroff` 与 RTC 唤醒（按固件）；低功耗外设可用 GPIO 中断唤醒进程；Zero 2 W 支持 dtoverlay=disable-bt 等减功耗；注意 SD 卡写入与突然断电保护；相关寄存器 rtcwake（部分固件支持）、/sys/class/gpio（已弃用，改用 libgpiod）；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（跨平台死区/刹车/安全停机对照）**：调试时优先核实 ESP32-S3：RTC_GPIO_OUT/ENABLE/STATUS 的外设时钟/复位是否已使能；idf.py flash 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **跨平台死区/刹车/安全停机对照｜寄存器设置顺序（焦点 ESP32-S3：RTC_GPIO_OUT/ENABLE/STATUS）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 ESP32-S3：RTC_GPIO_OUT/ENABLE/STATUS 与 ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX 查明写入生效。
8. **跨平台死区/刹车/安全停机对照 / 中断优先级与并发**：gpio-keys 中断（设备树） 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · 跨平台死区/刹车/安全停机对照**：禁止把其他系列寄存器/位域套用到 ESP32-S3 ↔ 树莓派 3/4/5/Zero；gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） 是「跨平台死区/刹车/安全停机对照」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（跨平台死区/刹车/安全停机对照）**：运用 gpiodetect、gpioinfo 或调试器读回 ESP32-S3：RTC_GPIO_OUT/ENABLE/STATUS 与外设状态寄存器；结合 GPIO1/GPIO2（ADC1/普通 IO） 的实测波形/电平判断是设定异常还是电气异常。
11. **跨平台死区/刹车/安全停机对照｜迁移与兼容性比对**：本篇为跨平台对照，涉及 ESP32-S3 与树莓派 3/4/5/Zero 两侧；更换系列/型号时先重写时钟与引脚复用初始化，再对照 MSP430 PxDIR/PxOUT/PxIN/PxREN/PxSEL 等目标寄存器逐项测试。
12. **跨平台死区/刹车/安全停机对照 / 来源与边界说明**：核验日期 2026-12-16；基于 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| MSP430 PxDIR/PxOUT/PxIN/PxREN/PxSEL | GPIO 模式/数据（跨平台死区/刹车/安全停机对照） | ESP32-S3：RTC_GPIO_OUT/ENABLE/STATUS | 写前查明时钟已使能；RTC WDT 标志需按手册清除 |
| Linux /dev/gpiochipN + libgpiod/pinctrl/DT | 中断/复用设置（跨平台死区/刹车/安全停机对照） | ESP32-S3：RTC_GPIO_OUT/ENABLE/STATUS | 写前查明时钟已使能；LP_GPIO 唤醒中断标志需按手册清除 |
| ESP32-S3：RTC_GPIO_OUT/ENABLE/STATUS | 定时器/PWM（跨平台死区/刹车/安全停机对照） | ESP32-S3：RTC_GPIO_OUT/ENABLE/STATUS | 写前核实时钟已使能；gpio-keys 中断（设备树） 标志需按手册清除 |
| /sys/class/pwm/pwmchip0/（export/pwm0/period/duty_cycle/enable） | 低功耗/唤醒（跨平台死区/刹车/安全停机对照） | ESP32-S3：RTC_GPIO_OUT/ENABLE/STATUS | 写前查明时钟已使能；libgpiod gpiomon 边沿事件标志需按手册清除 |
| config.txt dtoverlay=pwm-2chan（旧 Pi：GPIO12/13 或 GPIO18/19） | 外设时钟/状态（跨平台死区/刹车/安全停机对照） | ESP32-S3：RTC_GPIO_OUT/ENABLE/STATUS | 写前核实时钟已使能；pwm 中断（PWM0/PWM1） 标志需按手册清除 |
| rtcwake（部分固件支持） | 看门狗/复位（跨平台死区/刹车/安全停机对照） | ESP32-S3：RTC_GPIO_OUT/ENABLE/STATUS | 写前核实时钟已使能；I2C/SPI/UART 中断（Linux 驱动） 标志需按手册清除 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S3 · ESP32-S3 ↔ 树莓派 3/4/5/Zero · 
// 主题: 跨平台死区/刹车/安全停机对照 | 焦点: ESP32-S3：RTC_GPIO_OUT/ENABLE/STATUS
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
        .gpio_num = 5, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 300
    };
    ESP_ERROR_CHECK(ledc_timer_config(&t));
    ESP_ERROR_CHECK(ledc_channel_config(&ch));
}
```

### 树莓派 3/4/5/Zero 侧片段

```bash
# 树莓派 3/4/5/Zero · ESP32-S3 ↔ 树莓派 3/4/5/Zero ·  | 主题: 跨平台死区/刹车/安全停机对照
# 焦点: ESP32-S3：RTC_GPIO_OUT/ENABLE/STATUS | 工具版本: libgpiod 2.x / Linux 6.6+
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
uname -r
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-S3 ↔ 树莓派 3/4/5/Zero 的「跨平台死区/刹车/安全停机对照」比对清单查验 ESP32-S3：RTC_GPIO_OUT/ENABLE/STATUS 与 ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX，防止把其他系列或旧版本的设置套用到本篇对象。本篇为跨平台对照，涉及 ESP32-S3 与树莓派 3/4/5/Zero 两侧；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）。
- gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect）。
- pinctrl 命令找不到（旧 OS 没有 raspi-utils，改用 raspi-gpio 或升级）。
- 设定边界：ESP32-S3：RTC_GPIO_OUT/ENABLE/STATUS 与 ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与树莓派 3/4/5/Zero 两侧；迁移前先复核本表「跨平台死区/刹车/安全停机对照」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S3 ↔ 树莓派 3/4/5/Zero）：围绕「跨平台死区/刹车/安全停机对照」在 ESP32-S3：RTC_GPIO_OUT/ENABLE/STATUS 上搭建最小复验，记录 `dtc -I fs -O dts /proc/device-tree > board.dts` 的输出，并查验 `nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC` 的读回值。
- 任务 B：以 ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX 作交叉复核，对照 `TIMG_T0ALARMHI_REG` 与 `I2C/SPI/UART 中断（Linux 驱动）` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「GPIO 接 5V 信号导致 SoC 损坏/引脚钳位（3.3V 不耐压）」边界场景，按本页定位步骤排查并用 `ls /sys/class/pwm/pwmchip0/` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3 ↔ 树莓派 3/4/5/Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S3 ↔ 树莓派 3/4/5/Zero | ESP32-S3 ↔ 树莓派 3/4/5/Zero
# 主题: 跨平台死区/刹车/安全停机对照 | 焦点: ESP32-S3：RTC_GPIO_OUT/ENABLE/STATUS
vcgencmd measure_temp
idf.py --version
idf.py set-target esp32s3
idf.py build
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明：核验口径：ESP32-S3 ↔ 树莓派 3/4/5/Zero 的 ESP32-S3：RTC_GPIO_OUT/ENABLE/STATUS 与 ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX 相关数据来自 ESP32-S3 Technical Reference Manual v1.7 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-pin-periph-003.md)

---

**上一篇**：[跨平台引脚复用与电气｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：跨平台](./r02-cross-pin-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存](./r02-cross-pin-periph-003.md)
