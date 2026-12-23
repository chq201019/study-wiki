---
title: "跨平台引脚复用与电气｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：GPIO 输出无效/引脚占用（ESP32-C3 ↔ 全志 H3/H6/A64/D1）"
description: "ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：GPIO 输出无效/引脚占用；适用 ESP32-C3 ↔ 全志 H3/H6/A64/D1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-pin"
  - "topic/gpio"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-pin"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ 全志 H3/H6/A64/D1 / ESP32-C3 ↔ 全志 H3/H6/A64/D1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
---

# 跨平台引脚复用与电气｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：GPIO 输出无效/引脚占用（ESP32-C3 ↔ 全志 H3/H6/A64/D1）

> **适用型号/版本**：ESP32-C3 ↔ 全志 H3/H6/A64/D1（代表：ESP32-C3 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：错误码（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览 · GPIO 输出无效/引脚占用**：ESP32-C3 ↔ 全志 H3/H6/A64/D1（ESP32-C3 ↔ 全志 H3/H6/A64/D1）在 ESP-IDF v5.5.x 下排查「GPIO 输出无效/引脚占用」时，先区分构建/烧录/启动/运行时/外设设定五类故障；本表以 E (xxx) gpio: gpio_set_level: GPIO output not enabled 与 D1 运用 H3/H6 的设备树/引脚功能错误（SoC 差异） 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件（GPIO 输出无效/引脚占用）**：ESP32-C3：E (xxx) rmt: no free RMT TX channel；全志 H3/H6/A64/D1：dtc 编译 overlays 报错（phandle/属性名错误）；ESP32-C3：E (xxx) task_wdt: Task watchdog got triggered；全志 H3/H6/A64/D1：主线内核与厂商 BSP DT 不一致导致外设缺失。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **GPIO 输出无效/引脚占用｜根因定位（寄存器与状态）**：调试时优先核实 D1 运用 H3/H6 的设备树/引脚功能错误（SoC 差异） 与 dtc 编译 overlays 报错（phandle/属性名错误） 的设置是否与目标系列匹配；ESP32-C3：GPIO_OUT_W1TC_REG；全志 H3/H6/A64/D1：Pn_DAT（数据）、ESP32-C3：TIMG_T0CONFIG_REG；全志 H3/H6/A64/D1：/dev/watchdog（sunxi-wdt） 与 GPIO_INTR_LOW_LEVEL 标志位需回读；排查外设时钟/复位、引脚复用与启动设置。
4. **GPIO 输出无效/引脚占用 / 定位命令与日志**：cat /sys/kernel/debug/pinctrl/*/pinmux-pins；ls /sys/class/pwm/；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序） · GPIO 输出无效/引脚占用**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **中断相关错误边界（GPIO 输出无效/引脚占用）**：ESP32-C3：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装）；GPIO_PINn_REG.INT_ENA 控制引脚中断，FreeRTOS 下 gpio_install_isr_service 注册；中断优先级按 ESP-IDF 中断分配表；全志 H3/H6/A64/D1：Linux GPIO 中断：设备树 `interrupt-parent = <&pio>; interrupts = <PA 6 IRQ_TYPE_EDGE_FALLING>;`；pinctrl-sunxi 设置中断触发与去抖寄存器；GIC（ARM）或 PLIC（D1 RISC-V）接收 PIO 中断；用户态用 gpiomon/gpionotify 或驱动 input 子系统（gpio-keys）；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **GPIO 输出无效/引脚占用｜定时器/PWM 错误边界**：ESP32-C3：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；esp_timer 软件定时器；全志 H3/H6/A64/D1：Linux 时钟：ARM arch_timer（H3/H6/A64/H616）或 RISC-V timer（D1）；pwm-sunxi 驱动借助 `/sys/class/pwm/pwmchipN` 暴露通道，通道数按 SoC/DT；看门狗 sunxi-wdt `/dev/watchdog`；AXP PMIC RTC/唤醒；用户态 timerfd/clock_gettime；ESP32-C3：LEDC：4 个低速定时器 + 6 路低速通道（无高速通道），支持 1–20 bit 占空比；C3 无 MCPWM；全志 H3/H6/A64/D1：H3/H6/A64/H616：pwm-sunxi 提供多路 PWM（H3 常用 PWM0 映射到 PA5 等引脚，具体按板级 DT/原理图；Orange Pi 常用 PWM0 控制 LED/红外）；D1：PWM 控制器与 H3 不同（PA/PB/PC/PD/PE/PG 复用）；Linux sysfs `/sys/class/pwm/pwmchipN`；软件 PWM 精度低；无输出比对时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器校验。
8. **GPIO 输出无效/引脚占用 / 低功耗/看门狗/复位错误边界**：ESP32-C3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、GPIO 唤醒；Deep-sleep 下 RTC 内存保持；C3 低功耗电流与 GPIO 保持设定需按 TRM 设置；全志 H3/H6/A64/D1：Linux SBC：`poweroff`/`reboot`、关闭外设（HDMI/USB/以太网/Wi-Fi）、CPU 调频、温控；AXP PMIC 管理电源与 RTC 唤醒（H3/H6/A64 板）；D1 板（Lichee RV）低功耗支持取决于 Tina/mainline 与 PMIC；深度 suspend 支持因板/内核而异，先 `cat /sys/power/state` 查明；注意 SD/eMMC 落盘；唤醒失败复核唤醒源设定与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位复核喂狗周期与低功耗下时钟是否仍走。
9. **防复发查验清单 · GPIO 输出无效/引脚占用**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 echo 0 > /sys/class/pwm/pwmchip0/export 的构建产物与日志用于比对。
10. **与其他错误区分（GPIO 输出无效/引脚占用）**：勿把「GPIO 输出无效/引脚占用」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **GPIO 输出无效/引脚占用｜迁移/升级后的回归**：本篇为跨平台对照，涉及 ESP32-C3 与全志 H3/H6/A64/D1 两侧；SDK/芯片升级后重新复验 E (xxx) ledc: ledc_set_duty: channel not configured 是否仍存在、cat /sys/class/thermal/thermal_zone0/temp 工具参数是否变化，并对比修改前后寄存器读值。
12. **GPIO 输出无效/引脚占用 / 来源与核验边界**：核验日期 2026-12-16；基于 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| E (xxx) gpio: gpio_set_level: GPIO output not enabled | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC 与日志；GPIO_INTR_LOW_LEVEL | 先复核时钟/复位；参考 cat /sys/kernel/debug/pinctrl/*/pinmux-pins |
| E (xxx) ledc: ledc_set_duty: channel not configured | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 AVR DDRx/PORTx/PINx 与日志；GPIO_INTR_HIGH_LEVEL | 回读状态寄存器；参考 ls /sys/class/pwm/ |
| E (xxx) rmt: no free RMT TX channel | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 8051 P0–P3 / PxM0/PxM1（STC） 与日志；TWDT 任务看门狗 | 查验引脚复用；参考 echo 0 > /sys/class/pwm/pwmchip0/export |
| E (xxx) task_wdt: Task watchdog got triggered | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 MSP430 PxDIR/PxOUT/PxIN/PxREN/PxSEL 与日志；RTC WDT | 清标志后重测；参考 cat /sys/class/thermal/thermal_zone0/temp |
| Brownout detector was triggered（3.3V 电源跌落） | GPIO 输出无效/引脚占用相关现象/触发条件 | 查 Linux /dev/gpiochipN + libgpiod/pinctrl/DT 与日志；RTC_CNTL 唤醒中断 | 对照勘误表；参考 dmesg / grep -i sunxi |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C3 · ESP32-C3 ↔ 全志 H3/H6/A64/D1 · 
// 主题: GPIO 输出无效/引脚占用 | 焦点: D1 使用 H3/H6 的设备树/引脚功能错误（SoC 差异）
#include "driver/ledc.h"
void r02_pwm_init(void) {
    ledc_timer_config_t t = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_10_BIT,
        .freq_hz = 2500,
        .clk_cfg = LEDC_AUTO_CLK
    };
    ledc_channel_config_t ch = {
        .gpio_num = 7, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 400
    };
    ESP_ERROR_CHECK(ledc_timer_config(&t));
    ESP_ERROR_CHECK(ledc_channel_config(&ch));
}
```

### 全志 H3/H6/A64/D1 侧片段

```bash
# 全志 H3/H6/A64/D1 · ESP32-C3 ↔ 全志 H3/H6/A64/D1 ·  | 主题: GPIO 输出无效/引脚占用
# 焦点: D1 使用 H3/H6 的设备树/引脚功能错误（SoC 差异） | 工具版本: libgpiod 2.x / Linux 6.6+
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
ls /sys/class/pwm/
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C3 ↔ 全志 H3/H6/A64/D1 的「GPIO 输出无效/引脚占用」比对清单排查 D1 使用 H3/H6 的设备树/引脚功能错误（SoC 差异） 与 dtc 编译 overlays 报错（phandle/属性名错误），以免把其他系列或旧版本的设定套用到本篇对象。本篇为跨平台对照，涉及 ESP32-C3 与全志 H3/H6/A64/D1 两侧；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) gpio: gpio_set_level: GPIO output not enabled。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: no free RMT TX channel。
- 设置边界：D1 运用 H3/H6 的设备树/引脚功能错误（SoC 差异） 与 dtc 编译 overlays 报错（phandle/属性名错误） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与全志 H3/H6/A64/D1 两侧；迁移前先复核本表「GPIO 输出无效/引脚占用」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C3 ↔ 全志 H3/H6/A64/D1）：围绕「GPIO 输出无效/引脚占用」在 D1 使用 H3/H6 的设备树/引脚功能错误（SoC 差异） 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并查验 `ESP32 GPIO_ENABLE/OUT/IN/PINn/IO_MUX` 的读回值。
- 任务 B：以 dtc 编译 overlays 报错（phandle/属性名错误） 作交叉查验，对照 `设备树 pwm 节点（allwinner,sunxi-pwm / allwinner,sun50i-pwm）` 与 `gpio-keys 中断（DT）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ESP_ERR_TIMEOUT（RTC 唤醒源未使能）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c3 read_mac` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C3 ↔ 全志 H3/H6/A64/D1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C3 ↔ 全志 H3/H6/A64/D1 | ESP32-C3 ↔ 全志 H3/H6/A64/D1
# 主题: GPIO 输出无效/引脚占用 | 焦点: D1 使用 H3/H6 的设备树/引脚功能错误（SoC 差异）
riscv32-esp-elf-gdb build/app.elf
idf.py size
gpiodetect
gpioinfo
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree

- 口径说明：核验口径：ESP32-C3 ↔ 全志 H3/H6/A64/D1 的 D1 采用 H3/H6 的设备树/引脚功能错误（SoC 差异） 与 dtc 编译 overlays 报错（phandle/属性名错误） 相关数据来自 ESP32-C3 Technical Reference Manual v1.3 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-pin-error-003.md)

---

**上一篇**：[跨平台引脚复用与电气｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查](./r02-cross-pin-error-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气｜STM32F4 ↔ STM32F1 错误码速查表：中断不进与中断风暴（ST](./r02-cross-pin-error-003.md)
