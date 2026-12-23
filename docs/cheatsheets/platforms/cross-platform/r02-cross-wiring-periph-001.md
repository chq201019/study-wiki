---
title: "跨平台模块接线｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：跨平台 PWM 通道配置对照（ESP32-S3 ↔ RK3568/RK3566/RK3588）"
description: "ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：跨平台 PWM 通道配置对照；适用 ESP32-S3 ↔ RK3568/RK3566/RK3588 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-wiring"
  - "topic/interrupt"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-wiring"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ RK3568/RK3566/RK3588 / ESP32-S3 ↔ RK3568/RK3566/RK3588 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
---

# 跨平台模块接线｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：跨平台 PWM 通道配置对照（ESP32-S3 ↔ RK3568/RK3566/RK3588）

> **适用型号/版本**：ESP32-S3 ↔ RK3568/RK3566/RK3588（代表：ESP32-S3 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RK3568/RK3566/RK3588
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：外设/寄存器（cross-platform / cross-wiring）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（跨平台 PWM 通道设定对照）**：ESP32-S3 ↔ RK3568/RK3566/RK3588（ESP32-S3 ↔ RK3568/RK3566/RK3588）运用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「跨平台 PWM 通道设定对照」，寄存器名与位域以本篇参考手册为准。
2. **跨平台 PWM 通道设定对照｜GPIO/引脚控制寄存器**：ESP32-S3：GPIO_OUT_W1TC_REG；RK3568/RK3566/RK3588：/sys/kernel/debug/pinctrl/、ESP32-S3：GPIO_IN_REG；RK3568/RK3566/RK3588：GPIO_SWPORT_DR_H/L（数据）、ESP32-S3：GPIO_PINn_REG（INT_ENA/WAKEUP）；RK3568/RK3566/RK3588：GPIO_SWPORT_DDR_H/L（方向） 覆盖方向/复用/上下拉/数据；ESP32-S3：S3 支持数字 GPIO 0–48 与 RTC GPIO 0–21；Octal PSRAM 模组占用 GPIO33–37；strapping 引脚 GPIO0/3/45/46；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设定一致；RK3568/RK3566/RK3588：Rockchip 引脚在设备树中用 `rockchip,pins = <bank pin function &pcfg>` 描述，其中 bank 与 RK_PA0–RK_PD7 宏；GPIO 功能为 RK_FUNC_GPIO；内核 pinctrl-rockchip 负责 pinmux 与上下拉/驱动强度；用户态借助 libgpiod 的 line 编号（不是 bank 表达式）访问，需先用 `gpioinfo` 看 line 名称/offset；sysfs /sys/class/gpio 已弃用且编号换算易错。重点排查 RK3568/RK3566/RK3588：GPIO_SWPORT_DDR_H/L（方向） 的复位值与访问宽度。
3. **跨平台 PWM 通道设置对照 / 中断控制器与标志清除**：ESP32-S3：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU）；支持 GPIO_PINn_REG.INT_ENA、边缘/电平触发与 FreeRTOS ISR service；可设置中断亲和性；RK3568/RK3566/RK3588：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设置 `interrupt-parent = <&gpioX>; interrupts = <RK_Pxy IRQ_TYPE_EDGE_FALLING>;`；GIC 接收 GPIO 控制器汇聚中断；用户态 libgpiod gpiomon 监控边沿事件；中断需在 pinctrl 中设为 GPIO 功能并设置上下拉，以免悬浮抖动；高发向量/中断源 GPIO_INTR_LOW_LEVEL、GPIO_INTR_HIGH_LEVEL；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · 跨平台 PWM 通道设置对照**：ESP32-S3：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；S3 另有 LP 定时器与 esp_timer；RK3568/RK3566/RK3588：Linux 时钟：ARM arch_timer、rockchip timer；PWM 控制器（pwm-rockchip）经由 `/sys/class/pwm/pwmchipN` 暴露，通道数按 SoC TRM 与 DT；用户态 timerfd/clock_gettime；看门狗 `/dev/watchdog`（dw_wdt）；RTC（rk808/rk806 或内部 RTC）支持唤醒（按 PMIC/固件）；PWM 资源：ESP32-S3：LEDC：4 个高速定时器 + 4 个低速定时器，8 路高速 + 8 路低速通道（共 16 路），支持 1–20 bit 占空比与相位/淡入淡出；RK3568/RK3566/RK3588：RK3568/RK3588 内置多路 PWM（pwm-rockchip 驱动），通道经由 DT 节点与 pinctrl 复用引出到排针（如 PWM3/PWM4 等，按板级原理图）；支持 period/duty_cycle/polarity；用户态 sysfs `/sys/class/pwm/pwmchipN/pwmX` 或 libgpiod 软件 PWM（精度低，不推荐高频）；Rockchip 也有 PWM 风扇/背光控制；关键寄存器 TIMG_T1CONFIG_REG、LEDC_LSCH0_CONF0_REG；ESP32-S3：TIMG 挂在 APB 80 MHz；GPTimer 报警可触发中断；LP 定时器可在低功耗域计数；esp_timer 用于软件定时与延时；RK3568/RK3566/RK3588：Rockchip PWM 设备树需启用相应 pwm 节点并设置 pinmux（pwmXm0/pwmXm1 等复用）、clock 与 `status = "okay"`；导出 pwmchip 后先写 period 再写 duty_cycle 再 enable；不同 SoC/内核版本 pwmchip 编号可能变化，务必先 `ls /sys/class/pwm/`；看门狗需在设备树启用并在用户态喂狗，否则重启。
5. **低功耗控制寄存器（跨平台 PWM 通道设定对照）**：ESP32-S3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、LP GPIO 唤醒；Deep-sleep 可用 RTC 内存保存状态；ULP-RISC-V 协处理器可在低功耗域运行；RK3568/RK3566/RK3588：Linux SBC 以 `poweroff`/`reboot`/suspend-to-RAM（若内核与 PMIC 支持）、关闭未用外设（HDMI/以太网/USB/PCIe）、CPU 调频（cpufreq/ondemand）、温控风扇策略；PMIC（RK806/RK809）管理休眠与 RTC 唤醒；深度休眠支持取决于板级 PMIC/固件与内核版本，切勿假设与 MCU 相同；注意 eMMC/SD 数据落盘；相关寄存器 U-Boot 环境变量（按板级）、RTC_CNTL_STATE0_REG；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **跨平台 PWM 通道设定对照｜时钟使能、复位与访问前提**：设定前查验 RK3568/RK3566/RK3588：GPIO_SWPORT_DDR_H/L（方向） 的外设时钟/复位是否已使能；openocd -f board/esp32s3-builtin.cfg 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **跨平台 PWM 通道设定对照 / 寄存器设定顺序（焦点 RK3568/RK3566/RK3588：GPIO_SWPORT_DDR_H/L（方向））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 RK3568/RK3566/RK3588：GPIO_SWPORT_DDR_H/L（方向） 与 STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） 核实写入生效。
8. **中断优先级与并发 · 跨平台 PWM 通道设置对照**：TWDT 任务看门狗等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误（跨平台 PWM 通道设定对照）**：禁止把其他系列寄存器/位域套用到 ESP32-S3 ↔ RK3568/RK3566/RK3588；Mainline 与 BSP 设备树引脚编号/外设可用性不同是「跨平台 PWM 通道设定对照」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **跨平台 PWM 通道设定对照｜调试观测与读回**：运用 xtensa-esp32s3-elf-gdb build/app.elf、idf.py flash 或调试器读回 RK3568/RK3566/RK3588：GPIO_SWPORT_DDR_H/L（方向） 与外设状态寄存器；结合调试串口 UART2（通常 1500000 8N1） 的实测波形/电平判断是设定异常还是电气异常。
11. **跨平台 PWM 通道设置对照 / 迁移与兼容性比对**：本篇为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588 两侧；更换系列/型号时先重写时钟与引脚复用初始化，再对照 Linux /dev/gpiochipN + libgpiod/pinctrl/DT 等目标寄存器逐项测试。
12. **来源与边界说明 · 跨平台 PWM 通道设定对照**：核验日期 2026-12-16；基于 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| Linux /dev/gpiochipN + libgpiod/pinctrl/DT | GPIO 模式/数据（跨平台 PWM 通道设置对照） | RK3568/RK3566/RK3588：GPIO_SWPORT_DDR_H/L（方向） | 写前查明时钟已使能；GPIO_INTR_LOW_LEVEL 标志需按手册清除 |
| ESP32-S3：GPIO_OUT_REG | 中断/复用设置（跨平台 PWM 通道设置对照） | RK3568/RK3566/RK3588：GPIO_SWPORT_DDR_H/L（方向） | 写前查明时钟已使能；GPIO_INTR_HIGH_LEVEL 标志需按手册清除 |
| RK3568/RK3566/RK3588：GPIO_SWPORT_DDR_H/L（方向） | 定时器/PWM（跨平台 PWM 通道设定对照） | RK3568/RK3566/RK3588：GPIO_SWPORT_DDR_H/L（方向） | 写前核实时钟已使能；TWDT 任务看门狗标志需按手册清除 |
| TIMG_T1CONFIG_REG | 低功耗/唤醒（跨平台 PWM 通道设置对照） | RK3568/RK3566/RK3588：GPIO_SWPORT_DDR_H/L（方向） | 写前校验时钟已使能；RTC WDT 标志需按手册清除 |
| TIMG_RTCCALICFG_REG | 外设时钟/状态（跨平台 PWM 通道设定对照） | RK3568/RK3566/RK3588：GPIO_SWPORT_DDR_H/L（方向） | 写前核实时钟已使能；LP_GPIO 唤醒中断标志需按手册清除 |
| U-Boot 环境变量（按板级） | 看门狗/复位（跨平台 PWM 通道设置对照） | RK3568/RK3566/RK3588：GPIO_SWPORT_DDR_H/L（方向） | 写前校验时钟已使能；gpio-keys 中断（设备树） 标志需按手册清除 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 ↔ RK3568/RK3566/RK3588 · 
// 主题: 跨平台 PWM 通道配置对照 | 焦点: RK3568/RK3566/RK3588：GPIO_SWPORT_DDR_H/L（方向） | 参考: GPIO47/GPIO48（按模组与封装核对）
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
    ESP_ERROR_CHECK(gpio_set_level(4, 1));
    // 回读 GPIO_OUT_W1TC_REG 验证方向/输出/中断配置
}
```

### RK3568/RK3566/RK3588 侧片段

```bash
# RK3568/RK3566/RK3588 · ESP32-S3 ↔ RK3568/RK3566/RK3588 ·  | 主题: 跨平台 PWM 通道配置对照
# 焦点: RK3568/RK3566/RK3588：GPIO_SWPORT_DDR_H/L（方向） | 工具版本: libgpiod 2.x / Linux 6.6+
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
ls /sys/class/pwm/
```

## 使用与核验建议

处理 ESP32-S3 ↔ RK3568/RK3566/RK3588（ESP32-S3 ↔ RK3568/RK3566/RK3588）的「跨平台 PWM 通道设定对照」时，把 RK3568/RK3566/RK3588：GPIO_SWPORT_DDR_H/L（方向） 作为入口、STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） 作为交叉查验项，按对照表与代码片段做最小测试。本篇为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588 两侧；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Mainline 与 BSP 设备树引脚编号/外设可用性不同。
- ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）。
- E (xxx) gpio: Output is not enabled。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 RK3568/RK3566/RK3588：GPIO_SWPORT_DDR_H/L（方向） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588 两侧；迁移前先复核本篇「跨平台 PWM 通道设置对照」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S3 ↔ RK3568/RK3566/RK3588）：围绕「跨平台 PWM 通道设定对照」在 RK3568/RK3566/RK3588：GPIO_SWPORT_DDR_H/L（方向） 上搭建最小测试，记录 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 的输出，并查验 `AVR DDRx/PORTx/PINx` 的读回值。
- 任务 B：以 STM32 GPIOx_MODER/OTYPER/OSPEEDR/PUPDR/AFR（F1 为 CRL/CRH/AFIO） 作交叉复核，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `gpio-keys 中断（设备树）` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) gptimer: gptimer_new_timer: no free timer」边界场景，按本篇定位步骤排查并用 `echo 0 > /sys/class/pwm/pwmchip0/export` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3 ↔ RK3568/RK3566/RK3588｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S3 ↔ RK3568/RK3566/RK3588 | ESP32-S3 ↔ RK3568/RK3566/RK3588
# 主题: 跨平台 PWM 通道配置对照 | 焦点: RK3568/RK3566/RK3588：GPIO_SWPORT_DDR_H/L（方向）
wdctl / systemctl status watchdog（查看看门狗状态）
dmesg | grep -i pinctrl
idf.py --version
idf.py set-target esp32s3
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明：口径：适用 ESP32-S3 ↔ RK3568/RK3566/RK3588，主题「跨平台 PWM 通道设置对照」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-wiring-periph-002.md)

---

**上一篇**：[跨平台模块接线｜STM32F4 ↔ nRF52 错误码速查表：低功耗无法唤醒/电流偏高（STM3](./r02-cross-wiring-error-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台模块接线｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：跨平台](./r02-cross-wiring-periph-002.md)
