---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：低功耗模式与唤醒寄存器（ESP32-S3 ↔ 树莓派 3/4/5/Zero）"
description: "ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：低功耗模式与唤醒寄存器；适用 ESP32-S3 ↔ 树莓派 3/4/5/Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-peripheral"
  - "topic/pwm"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-peripheral"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ 树莓派 3/4/5/Zero / ESP32-S3 ↔ 树莓派 3/4/5/Zero / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
---

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：低功耗模式与唤醒寄存器（ESP32-S3 ↔ 树莓派 3/4/5/Zero）

> **适用型号/版本**：ESP32-S3 ↔ 树莓派 3/4/5/Zero（代表：ESP32-S3 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：外设/寄存器（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗模式与唤醒寄存器 / 外设与寄存器总览**：ESP32-S3 ↔ 树莓派 3/4/5/Zero（ESP32-S3 ↔ 树莓派 3/4/5/Zero）采用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「低功耗模式与唤醒寄存器」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器 · 低功耗模式与唤醒寄存器**：ESP32-S3：RTC_GPIO_OUT/ENABLE/STATUS；树莓派 3/4/5/Zero：sysfs /sys/class/gpio（已弃用）、ESP32-S3：GPIO_ENABLE_REG；树莓派 3/4/5/Zero：BCM2711 GPIO 寄存器（GPFSEL/ GPSET/ GPCLR/ GPLEV/ GPEDS/ GPREN/ GPFEN/ GPHEN/ GPLEN）、ESP32-S3：GPIO_OUT_REG；树莓派 3/4/5/Zero：Pi 5 RP1 pinctrl 驱动（设备树 /sys/kernel/debug/pinctrl） 覆盖方向/复用/上下拉/数据；ESP32-S3：S3 支持数字 GPIO 0–48 与 RTC GPIO 0–21；Octal PSRAM 模组占用 GPIO33–37；strapping 引脚 GPIO0/3/45/46；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设定一致；树莓派 3/4/5/Zero：树莓派 40-pin 均非 5V 耐压（3.3V 逻辑，直接接 5V 会损坏 SoC）；I2C 引脚 GPIO2/3 板载 1.8k 上拉；UART0（GPIO14/15）默认用于串口控制台需用 raspi-config 关闭；Pi 5 使用 RP1 I/O 控制器，`pinctrl` 命令替代 `raspi-gpio`（raspi-gpio 在 Bookworm 旧 Pi 仍可用，Pi 5 用 pinctrl），设备树路径 `/boot/firmware/config.txt`（Pi 5/Bookworm）而非 `/boot/config.txt`；GPIO 编号为 BCM 编号而非物理引脚号。重点比对 8051 P0–P3 / PxM0/PxM1（STC） 的复位值与访问宽度。
3. **中断控制器与标志清除（低功耗模式与唤醒寄存器）**：ESP32-S3：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU）；支持 GPIO_PINn_REG.INT_ENA、边缘/电平触发与 FreeRTOS ISR service；可设定中断亲和性；树莓派 3/4/5/Zero：Linux GPIO 中断经 pinctrl-bcm2835/RP1 控制器汇聚到 GIC；用户态用 libgpiod 边沿事件（gpiomon/gpionotify）或 sysfs（已弃用）；设备树中运用 `interrupt-parent = <&gpio>; interrupts = <17 IRQ_TYPE_EDGE_FALLING>;`；软中断/线程化 IRQ 在驱动中处理；用户态轮询/事件需处理去抖；高发向量/中断源 LP_GPIO 唤醒中断、gpio-keys 中断（设备树）；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **低功耗模式与唤醒寄存器｜定时器/PWM 寄存器**：ESP32-S3：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；S3 另有 LP 定时器与 esp_timer；树莓派 3/4/5/Zero：Linux 内核时钟：ARM 架构 timer / arch_timer、bcm2835 系统定时器、RP1 定时器；用户态用 clock_gettime(CLOCK_MONOTONIC)、timerfd_create/ timerfd_settime、nanosleep；硬件 PWM 由 pwm-bcm2835（旧 Pi）或 RP1 PWM（Pi 5）驱动，设备树 overlay 启用；watchdog 设备 /dev/watchdog；PWM 资源：ESP32-S3：LEDC：4 个高速定时器 + 4 个低速定时器，8 路高速 + 8 路低速通道（共 16 路），支持 1–20 bit 占空比与相位/淡入淡出；树莓派 3/4/5/Zero：硬件 PWM：旧 Pi（3/4/Zero）2 通道 PWM0/PWM1，可映射到 GPIO12/13（默认）或 GPIO18/19（ALT5）；需 config.txt 启用 dtoverlay=pwm-2chan 或 pwm；Pi 5 由 RP1 提供多路 PWM（具体通道/引脚见 RP1 文档与 dtoverlay）；软件 PWM 可用 gpiozero/ pigpio（注意 Pi 5 对 pigpio 兼容性受限）/libgpiod 定时；关键寄存器 clock_gettime(CLOCK_MONOTONIC)、config.txt：dtoverlay=pwm-2chan,pin=12,func=4,pin2=13,func2=4；ESP32-S3：TIMG 挂在 APB 80 MHz；GPTimer 报警可触发中断；LP 定时器可在低功耗域计数；esp_timer 用于软件定时与延时；树莓派 3/4/5/Zero：树莓派硬件 PWM 通道有限且引脚复用需借助 dtoverlay 启用（如 `dtoverlay=pwm-2chan,pin=12,func=4,pin2=13,func2=4`）；启用后 `/sys/class/pwm/pwmchip0` 出现，写 period/duty_cycle 前先设 period 且 duty ≤ period；Pi 5 的 PWM 由 RP1 提供，overlay/通道编号按 RP1 文档；软件定时优先 timerfd + epoll，防止 busy-wait 占用 CPU。
5. **低功耗模式与唤醒寄存器 / 低功耗控制寄存器**：ESP32-S3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、LP GPIO 唤醒；Deep-sleep 可用 RTC 内存保存状态；ULP-RISC-V 协处理器可在低功耗域运行；树莓派 3/4/5/Zero：树莓派无深度睡眠（Linux SBC 常开）；可 `shutdown`/`halt`、关闭 HDMI/以太网/Wi-Fi/蓝牙、降频、`/sys/class/thermal` 温控、`vcgencmd` 电压/频率；Pi 5 支持 `poweroff` 与 RTC 唤醒（按固件）；低功耗外设可用 GPIO 中断唤醒进程；Zero 2 W 支持 dtoverlay=disable-bt 等减功耗；注意 SD 卡写入与突然断电保护；相关寄存器 /sys/class/thermal/thermal_zone0/、vcgencmd measure_temp/measure_volts/clock；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · 低功耗模式与唤醒寄存器**：实板测试重点 8051 P0–P3 / PxM0/PxM1（STC） 的外设时钟/复位是否已使能；gpiodetect 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 8051 P0–P3 / PxM0/PxM1（STC））（低功耗模式与唤醒寄存器）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 8051 P0–P3 / PxM0/PxM1（STC） 与 Linux /dev/gpiochipN + libgpiod/pinctrl/DT 查明写入生效。
8. **低功耗模式与唤醒寄存器｜中断优先级与并发**：libgpiod gpiomon 边沿事件等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **低功耗模式与唤醒寄存器 / 典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 ESP32-S3 ↔ 树莓派 3/4/5/Zero；写 duty_cycle 报 EINVAL（period 未设或 duty > period） 是「低功耗模式与唤醒寄存器」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · 低功耗模式与唤醒寄存器**：使用 gpioinfo、gpioget -c gpiochip0 17 或调试器读回 8051 P0–P3 / PxM0/PxM1（STC） 与外设状态寄存器；结合 GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） 的实测波形/电平判断是设置异常还是电气异常。
11. **迁移与兼容性比对（低功耗模式与唤醒寄存器）**：本篇为跨平台对照，涉及 ESP32-S3 与树莓派 3/4/5/Zero 两侧；更换系列/型号时先重写时钟与引脚复用初始化，再对照 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 等目标寄存器逐项测试。
12. **低功耗模式与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC | GPIO 模式/数据（低功耗模式与唤醒寄存器） | 8051 P0–P3 / PxM0/PxM1（STC） | 写前查明时钟已使能；LP_GPIO 唤醒中断标志需按手册清除 |
| AVR DDRx/PORTx/PINx | 中断/复用设置（低功耗模式与唤醒寄存器） | 8051 P0–P3 / PxM0/PxM1（STC） | 写前查明时钟已使能；gpio-keys 中断（设备树） 标志需按手册清除 |
| 8051 P0–P3 / PxM0/PxM1（STC） | 定时器/PWM（低功耗模式与唤醒寄存器） | 8051 P0–P3 / PxM0/PxM1（STC） | 写前查明时钟已使能；libgpiod gpiomon 边沿事件标志需按手册清除 |
| clock_gettime(CLOCK_MONOTONIC) | 低功耗/唤醒（低功耗模式与唤醒寄存器） | 8051 P0–P3 / PxM0/PxM1（STC） | 写前校验时钟已使能；pwm 中断（PWM0/PWM1） 标志需按手册清除 |
| TIMG_T0CONFIG_REG | 外设时钟/状态（低功耗模式与唤醒寄存器） | 8051 P0–P3 / PxM0/PxM1（STC） | 写前核实时钟已使能；I2C/SPI/UART 中断（Linux 驱动） 标志需按手册清除 |
| /sys/class/thermal/thermal_zone0/ | 看门狗/复位（低功耗模式与唤醒寄存器） | 8051 P0–P3 / PxM0/PxM1（STC） | 写前校验时钟已使能；watchdog（bcm2835_wdt） 标志需按手册清除 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-S3 · ESP32-S3 ↔ 树莓派 3/4/5/Zero · 
// 主题: 低功耗模式与唤醒寄存器 | 焦点: 8051 P0–P3 / PxM0/PxM1（STC）
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1600, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

### 树莓派 3/4/5/Zero 侧片段

```bash
# 树莓派 3/4/5/Zero · ESP32-S3 ↔ 树莓派 3/4/5/Zero ·  | 主题: 低功耗模式与唤醒寄存器
# 焦点: 8051 P0–P3 / PxM0/PxM1（STC） | 工具版本: libgpiod 2.x / Linux 6.6+
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
ls /sys/class/pwm/
```

## 使用与核验建议

围绕 ESP32-S3 ↔ 树莓派 3/4/5/Zero 的「低功耗模式与唤醒寄存器」，先在实板或仿真中复验 8051 P0–P3 / PxM0/PxM1（STC），再对照 Linux /dev/gpiochipN + libgpiod/pinctrl/DT 与下方表格完成设定复核。本篇为跨平台对照，涉及 ESP32-S3 与树莓派 3/4/5/Zero 两侧；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 写 duty_cycle 报 EINVAL（period 未设或 duty > period）。
- config.txt 修改不生效（Pi 5/Bookworm 路径应为 /boot/firmware/config.txt）。
- GPIO 接 5V 信号导致 SoC 损坏/引脚钳位（3.3V 不耐压）。
- 复现边界：的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与树莓派 3/4/5/Zero 两侧；迁移前先复核本表「低功耗模式与唤醒寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S3 ↔ 树莓派 3/4/5/Zero）：围绕「低功耗模式与唤醒寄存器」在 8051 P0–P3 / PxM0/PxM1（STC） 上搭建最小测试，记录 `cat /sys/kernel/debug/gpio` 的输出，并复核 `ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX` 的读回值。
- 任务 B：以 Linux /dev/gpiochipN + libgpiod/pinctrl/DT 作交叉查验，对照 `config.txt dtoverlay=pwm-2chan（旧 Pi：GPIO12/13 或 GPIO18/19）` 与 `watchdog（bcm2835_wdt）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) ledc: ledc_set_duty: channel not configured」边界场景，按本篇定位步骤排查并用 `dtoverlay -l` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3 ↔ 树莓派 3/4/5/Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S3 ↔ 树莓派 3/4/5/Zero | ESP32-S3 ↔ 树莓派 3/4/5/Zero
# 主题: 低功耗模式与唤醒寄存器 | 焦点: 8051 P0–P3 / PxM0/PxM1（STC）
idf.py --version
idf.py set-target esp32s3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明：本篇围绕「低功耗模式与唤醒寄存器」整理，焦点 8051 P0–P3 / PxM0/PxM1（STC）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-peripheral-periph-004.md)

---

**上一篇**：[跨平台外设/寄存器对照｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：跨平台](./r02-cross-peripheral-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台外设/寄存器对照｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄](./r02-cross-peripheral-periph-004.md)
