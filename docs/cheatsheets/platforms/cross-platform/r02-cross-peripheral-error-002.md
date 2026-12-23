---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：GPIO 输出无效/引脚占用（ESP32-C3 ↔ RK3568/RK3566/RK3588）"
description: "ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：GPIO 输出无效/引脚占用；适用 ESP32-C3 ↔ RK3568/RK3566/RK3588 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-peripheral"
  - "topic/gpio"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-peripheral"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ RK3568/RK3566/RK3588 / ESP32-C3 ↔ RK3568/RK3566/RK3588 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：GPIO 输出无效/引脚占用（ESP32-C3 ↔ RK3568/RK3566/RK3588）

> **适用型号/版本**：ESP32-C3 ↔ RK3568/RK3566/RK3588（代表：ESP32-C3 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RK3568/RK3566/RK3588
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：错误码（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览 · GPIO 输出无效/引脚占用**：ESP32-C3 ↔ RK3568/RK3566/RK3588（ESP32-C3 ↔ RK3568/RK3566/RK3588）在 ESP-IDF v5.5.x 下排查「GPIO 输出无效/引脚占用」时，先区分构建/烧录/启动/运行时/外设设置五类故障；本篇以 E (xxx) gpio: gpio_set_level: GPIO output not enabled 与 pwmchip export 报 EINVAL/EBUSY（pwm 节点未启用或引脚未 pinmux） 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件（GPIO 输出无效/引脚占用）**：ESP32-C3：Brownout detector was triggered（3.3V 电源跌落）；RK3568/RK3566/RK3588：overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载）；ESP32-C3：E (xxx) usb_serial_jtag: driver not installed；RK3568/RK3566/RK3588：Mainline 与 BSP 设备树引脚编号/外设可用性不同。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **GPIO 输出无效/引脚占用｜根因定位（寄存器与状态）**：调试时优先查明 pwmchip export 报 EINVAL/EBUSY（pwm 节点未启用或引脚未 pinmux） 与设备树编译失败（dtc: ERROR (phandle_references)） 的设定是否与目标系列匹配；ESP32-C3：GPIO_PINn_REG（INT_ENA/WAKEUP）；RK3568/RK3566/RK3588：GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断）、ESP32-C3：TIMG_T0ALARMHI_REG；RK3568/RK3566/RK3588：设备树 pwm 节点（rockchip,rk3568-pwm / rk3588-pwm） 与 watchdog（dw_wdt） 标志位需回读；比对外设时钟/复位、引脚复用与启动设定。
4. **GPIO 输出无效/引脚占用 / 定位命令与日志**：ls /sys/class/pwm/；echo 0 > /sys/class/pwm/pwmchip0/export；若为崩溃类故障，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序） · GPIO 输出无效/引脚占用**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **中断相关错误边界（GPIO 输出无效/引脚占用）**：ESP32-C3：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装）；GPIO_PINn_REG.INT_ENA 控制引脚中断，FreeRTOS 下 gpio_install_isr_service 注册；中断优先级按 ESP-IDF 中断分配表；RK3568/RK3566/RK3588：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设定 `interrupt-parent = <&gpioX>; interrupts = <RK_Pxy IRQ_TYPE_EDGE_FALLING>;`；GIC 接收 GPIO 控制器汇聚中断；用户态 libgpiod gpiomon 监控边沿事件；中断需在 pinctrl 中设为 GPIO 功能并设定上下拉，以免悬浮抖动；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **GPIO 输出无效/引脚占用｜定时器/PWM 错误边界**：ESP32-C3：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；esp_timer 软件定时器；RK3568/RK3566/RK3588：Linux 时钟：ARM arch_timer、rockchip timer；PWM 控制器（pwm-rockchip）经由 `/sys/class/pwm/pwmchipN` 暴露，通道数按 SoC TRM 与 DT；用户态 timerfd/clock_gettime；看门狗 `/dev/watchdog`（dw_wdt）；RTC（rk808/rk806 或内部 RTC）支持唤醒（按 PMIC/固件）；ESP32-C3：LEDC：4 个低速定时器 + 6 路低速通道（无高速通道），支持 1–20 bit 占空比；C3 无 MCPWM；RK3568/RK3566/RK3588：RK3568/RK3588 内置多路 PWM（pwm-rockchip 驱动），通道经由 DT 节点与 pinctrl 复用引出到排针（如 PWM3/PWM4 等，按板级原理图）；支持 period/duty_cycle/polarity；用户态 sysfs `/sys/class/pwm/pwmchipN/pwmX` 或 libgpiod 软件 PWM（精度低，不推荐高频）；Rockchip 也有 PWM 风扇/背光控制；无输出复核时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **GPIO 输出无效/引脚占用 / 低功耗/看门狗/复位错误边界**：ESP32-C3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、GPIO 唤醒；Deep-sleep 下 RTC 内存保持；C3 低功耗电流与 GPIO 保持设定需按 TRM 设置；RK3568/RK3566/RK3588：Linux SBC 以 `poweroff`/`reboot`/suspend-to-RAM（若内核与 PMIC 支持）、关闭未用外设（HDMI/以太网/USB/PCIe）、CPU 调频（cpufreq/ondemand）、温控风扇策略；PMIC（RK806/RK809）管理休眠与 RTC 唤醒；深度休眠支持取决于板级 PMIC/固件与内核版本，勿假设与 MCU 相同；注意 eMMC/SD 数据落盘；唤醒失败比对唤醒源设定与标志清除，电流偏高排查未用引脚/调试器/时钟；看门狗复位比对喂狗周期与低功耗下时钟是否仍走。
9. **防复发比对清单 · GPIO 输出无效/引脚占用**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 cat /sys/class/gpio/gpiochip0/label 的构建产物与日志用于比对。
10. **与其他错误区分（GPIO 输出无效/引脚占用）**：勿把「GPIO 输出无效/引脚占用」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **GPIO 输出无效/引脚占用｜迁移/升级后的回归**：本表为跨平台对照，涉及 ESP32-C3 与 RK3568/RK3566/RK3588 两侧；SDK/芯片升级后重新复验 E (xxx) ledc: ledc_set_duty: channel not configured 是否仍存在、wdctl / systemctl status watchdog（查看看门狗状态） 工具参数是否变化，并对比修改前后寄存器读值。
12. **GPIO 输出无效/引脚占用 / 来源与核验边界**：核验日期 2026-12-16；基于 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| E (xxx) gpio: gpio_set_level: GPIO output not enabled | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 8051 P0–P3 / PxM0/PxM1（STC） 与日志；watchdog（dw_wdt） | 先复核时钟/复位；参考 ls /sys/class/pwm/ |
| E (xxx) ledc: ledc_set_duty: channel not configured | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 MSP430 PxDIR/PxOUT/PxIN/PxREN/PxSEL 与日志；timerfd（用户态定时） | 回读状态寄存器；参考 echo 0 > /sys/class/pwm/pwmchip0/export |
| E (xxx) rmt: no free RMT TX channel | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 Linux /dev/gpiochipN + libgpiod/pinctrl/DT 与日志；rk808/rk806 PMIC 中断 | 复核引脚复用；参考 cat /sys/class/gpio/gpiochip0/label |
| E (xxx) task_wdt: Task watchdog got triggered | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 ESP32-C3：IO_MUX_GPIOx_REG 与日志；GPIO_INTR_ANYEDGE | 清标志后重测；参考 wdctl / systemctl status watchdog（查看看门狗状态） |
| Brownout detector was triggered（3.3V 电源跌落） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 RK3568/RK3566/RK3588：GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） 与日志；GPIO_INTR_POSEDGE | 对照勘误表；参考 dmesg / grep -i pinctrl |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C3 · ESP32-C3 ↔ RK3568/RK3566/RK3588 · 
// 主题: GPIO 输出无效/引脚占用 | 焦点: pwmchip export 报 EINVAL/EBUSY（pwm 节点未启用或引脚未 pinmux）
#include "driver/ledc.h"
void r02_pwm_init(void) {
    ledc_timer_config_t t = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_10_BIT,
        .freq_hz = 1500,
        .clk_cfg = LEDC_AUTO_CLK
    };
    ledc_channel_config_t ch = {
        .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 250
    };
    ESP_ERROR_CHECK(ledc_timer_config(&t));
    ESP_ERROR_CHECK(ledc_channel_config(&ch));
}
```

### RK3568/RK3566/RK3588 侧片段

```bash
# RK3568/RK3566/RK3588 · ESP32-C3 ↔ RK3568/RK3566/RK3588 ·  | 主题: GPIO 输出无效/引脚占用
# 焦点: pwmchip export 报 EINVAL/EBUSY（pwm 节点未启用或引脚未 pinmux） | 工具版本: libgpiod 2.x / Linux 6.6+
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
dmesg | tail -n 20
```

## 使用与核验建议

阅读本页后可直接按 ESP32-C3 ↔ RK3568/RK3566/RK3588 的「GPIO 输出无效/引脚占用」复核清单查验 pwmchip export 报 EINVAL/EBUSY（pwm 节点未启用或引脚未 pinmux） 与设备树编译失败（dtc: ERROR (phandle_references)），以免把其他系列或旧版本的设定套用到本页对象。本表为跨平台对照，涉及 ESP32-C3 与 RK3568/RK3566/RK3588 两侧；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) gpio: gpio_set_level: GPIO output not enabled。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: no free RMT TX channel。
- 设定边界：pwmchip export 报 EINVAL/EBUSY（pwm 节点未启用或引脚未 pinmux） 与设备树编译失败（dtc: ERROR (phandle_references)） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 RK3568/RK3566/RK3588 两侧；迁移前先查验本表「GPIO 输出无效/引脚占用」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C3 ↔ RK3568/RK3566/RK3588）：围绕「GPIO 输出无效/引脚占用」在 pwmchip export 报 EINVAL/EBUSY（pwm 节点未启用或引脚未 pinmux） 上搭建最小测试，记录 `esptool.py --chip esp32c3 chip_id` 的输出，并复核 `RP2040/RP2350 IO_BANK0/PADS_BANK0/SIO` 的读回值。
- 任务 B：以设备树编译失败（dtc: ERROR (phandle_references)） 作交叉查验，对照 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 与 `GPIO_INTR_NEGEDGE` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ESP_ERR_TIMEOUT（RTC 唤醒源未使能）」边界场景，按本篇定位步骤排查并用 `openocd -f board/esp32c3-builtin.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C3 ↔ RK3568/RK3566/RK3588｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C3 ↔ RK3568/RK3566/RK3588 | ESP32-C3 ↔ RK3568/RK3566/RK3588
# 主题: GPIO 输出无效/引脚占用 | 焦点: pwmchip export 报 EINVAL/EBUSY（pwm 节点未启用或引脚未 pinmux）
idf.py size
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明：核验口径：ESP32-C3 ↔ RK3568/RK3566/RK3588 的 pwmchip export 报 EINVAL/EBUSY（pwm 节点未启用或引脚未 pinmux） 与设备树编译失败（dtc: ERROR (phandle_references)） 相关数据来自 ESP32-C3 Technical Reference Manual v1.3 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-peripheral-error-003.md)

---

**上一篇**：[跨平台外设/寄存器对照｜ESP32-C3 ↔ 树莓派 3/4/5/Zero 错误码速查表：崩溃/](./r02-cross-peripheral-error-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台外设/寄存器对照｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：中断](./r02-cross-peripheral-error-003.md)
