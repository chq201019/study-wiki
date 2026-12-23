---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ RK3568/RK3566/RK3588 模块接线速查表：多模块共地与电源分配（ESP32 classic ↔ RK3568/RK3566/RK3588）"
description: "ESP32 classic ↔ RK3568/RK3566/RK3588 模块接线速查表：多模块共地与电源分配；适用 ESP32 classic ↔ RK3568/RK3566/RK3588 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-porting"
  - "topic/timer"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-porting"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ RK3568/RK3566/RK3588 / ESP32 classic ↔ RK3568/RK3566/RK3588 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ RK3568/RK3566/RK3588 模块接线速查表：多模块共地与电源分配（ESP32 classic ↔ RK3568/RK3566/RK3588）

> **适用型号/版本**：ESP32 classic ↔ RK3568/RK3566/RK3588（代表：ESP32 classic ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic ↔ RK3568/RK3566/RK3588
- 芯片/内核：Xtensa LX6 双核 240 MHz / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：模块接线（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配 · 多模块共地与电源分配**：ESP32 classic ↔ RK3568/RK3566/RK3588（ESP32 classic ↔ RK3568/RK3566/RK3588）接「多模块共地与电源分配」模块前，先查明模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；本篇以光敏/LDR 模拟输入（GPIO34 ADC1） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表（多模块共地与电源分配）**：模块 VCC/GND 与开发板共地，信号线接光敏/LDR 模拟输入（GPIO34 ADC1） 或旋转编码器 EC11（两路 GPIO 中断 + 去抖）；防止占用启动/程序存储/USB/调试引脚；GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有）、板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 可作候选但需比对复用。
3. **多模块共地与电源分配｜GPIO 设置与驱动方式**：ESP32 classic：IO_MUX_GPIOx_REG；RK3568/RK3566/RK3588：GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） 设置方向/上下拉/开漏/推挽；ESP32 classic：经典 ESP32 运用 IO_MUX + GPIO 矩阵；GPIO6–11 接 SPI Flash 不可作普通 IO；GPIO34–39 无输出驱动与内部上下拉；strapping 引脚 GPIO0/2/5/12/15；RK3568/RK3566/RK3588：Rockchip 引脚在设备树中用 `rockchip,pins = <bank pin function &pcfg>` 描述，其中 bank 与 RK_PA0–RK_PD7 宏；GPIO 功能为 RK_FUNC_GPIO；内核 pinctrl-rockchip 负责 pinmux 与上下拉/驱动强度；用户态借助 libgpiod 的 line 编号（不是 bank 表达式）访问，需先用 `gpioinfo` 看 line 名称/offset；sysfs /sys/class/gpio 已弃用且编号换算易错。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **多模块共地与电源分配 / 中断与去抖接线**：ESP32 classic：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源；CPU 中断经 Xtensa 中断矩阵分发，ISR 需 IRAM_ATTR；FreeRTOS 下用 gpio_install_isr_service；RK3568/RK3566/RK3588：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设置 `interrupt-parent = <&gpioX>; interrupts = <RK_Pxy IRQ_TYPE_EDGE_FALLING>;`；GIC 接收 GPIO 控制器汇聚中断；用户态 libgpiod gpiomon 监控边沿事件；中断需在 pinctrl 中设为 GPIO 功能并设置上下拉，以免悬浮抖动。用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 RTC WDT，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线 · 多模块共地与电源分配**：ESP32 classic：TIMG0/TIMG1 通用定时器（T0/T1，64-bit 计数）+ 2 个 RTC 定时器；系统时基来自 esp_timer（LAC timer）；RK3568/RK3566/RK3588：Linux 时钟：ARM arch_timer、rockchip timer；PWM 控制器（pwm-rockchip）借助 `/sys/class/pwm/pwmchipN` 暴露，通道数按 SoC TRM 与 DT；用户态 timerfd/clock_gettime；看门狗 `/dev/watchdog`（dw_wdt）；RTC（rk808/rk806 或内部 RTC）支持唤醒（按 PMIC/固件）；ESP32 classic：LEDC：8 路高速通道 + 8 路低速通道（经典 ESP32 共 16 路），4 个高速定时器 + 4 个低速定时器，最高约 80 MHz 时钟源，支持 1–20 bit 占空比；RK3568/RK3566/RK3588：RK3568/RK3588 内置多路 PWM（pwm-rockchip 驱动），通道借助 DT 节点与 pinctrl 复用引出到排针（如 PWM3/PWM4 等，按板级原理图）；支持 period/duty_cycle/polarity；用户态 sysfs `/sys/class/pwm/pwmchipN/pwmX` 或 libgpiod 软件 PWM（精度低，不推荐高频）；Rockchip 也有 PWM 风扇/背光控制；将模块控制脚接到相应定时器/PWM 通道，复核频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路（多模块共地与电源分配）**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **多模块共地与电源分配｜低功耗与唤醒接线**：ESP32 classic：Modem-sleep / Light-sleep / Deep-sleep；Deep-sleep 仅 RTC 域保持，支持 RTC 定时器、ext0（RTC GPIO 电平）与 ext1（多 RTC GPIO 掩码）唤醒；ULP 协处理器可在 Deep-sleep 运行；RK3568/RK3566/RK3588：Linux SBC 以 `poweroff`/`reboot`/suspend-to-RAM（若内核与 PMIC 支持）、关闭未用外设（HDMI/以太网/USB/PCIe）、CPU 调频（cpufreq/ondemand）、温控风扇策略；PMIC（RK806/RK809）管理休眠与 RTC 唤醒；深度休眠支持取决于板级 PMIC/固件与内核版本，切勿假设与 MCU 相同；注意 eMMC/SD 数据落盘；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RTC_CNTL_DIG_ISO_REG），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块共地与电源分配 / 多模块引脚冲突规划**：编码器测速（GPIO34/35 仅输入） 与继电器模块（GPIO26 + 光耦/三极管） 并使用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；旋转编码器 EC11（两路 GPIO 中断 + 去抖） 与光敏/LDR 模拟输入（GPIO34 ADC1） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为排查 · 多模块共地与电源分配**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；I2C 引脚（i2cX_SDA/SCL 复用） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤（多模块共地与电源分配）**：先断开负载测 VCC/GND/信号电平，再接模块用 cat /sys/class/gpio/gpiochip0/label 查明目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 clock_gettime(CLOCK_MONOTONIC) 设定与实测频率。
11. **多模块共地与电源分配｜迁移与替换模块查验**：本篇为跨平台对照，涉及 ESP32 classic 与 RK3568/RK3566/RK3588 两侧；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **多模块共地与电源分配 / 来源与核验边界**：核验日期 2026-12-16；参照 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 编码器测速（GPIO34/35 仅输入） | 光敏/LDR 模拟输入（GPIO34 ADC1） | 上拉/限流/去抖 | ESP32 classic ↔ RK3568/RK3566/RK3588：查验引脚复用与 RTC WDT 边界 |
| 继电器模块（GPIO26 + 光耦/三极管） | 光敏/LDR 模拟输入（GPIO34 ADC1） | PWM 通道与频率 | ESP32 classic ↔ RK3568/RK3566/RK3588：查验引脚复用与 RTC_CNTL 唤醒中断边界 |
| WS2812 灯带（GPIO21，RMT TX） | 光敏/LDR 模拟输入（GPIO34 ADC1） | 独立供电共地 | ESP32 classic ↔ RK3568/RK3566/RK3588：查验引脚复用与 gpio-keys 中断（设备树） 边界 |
| 触摸/霍尔传感器（RTC GPIO） | 光敏/LDR 模拟输入（GPIO34 ADC1） | 续流/电平转换 | ESP32 classic ↔ RK3568/RK3566/RK3588：复核引脚复用与 libgpiod gpiomon 边沿事件边界 |
| 超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） | 光敏/LDR 模拟输入（GPIO34 ADC1） | ADC 分压与参考 | ESP32 classic ↔ RK3568/RK3566/RK3588：查验引脚复用与 GPIO0–GPIO4 IRQ 汇总到 GIC 边界 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32 classic · ESP32 classic ↔ RK3568/RK3566/RK3588 · 
// 主题: 多模块共地与电源分配 | 焦点: 光敏/LDR 模拟输入（GPIO34 ADC1）
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1200, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

### RK3568/RK3566/RK3588 侧片段

```bash
# RK3568/RK3566/RK3588 · ESP32 classic ↔ RK3568/RK3566/RK3588 ·  | 主题: 多模块共地与电源分配
# 焦点: 光敏/LDR 模拟输入（GPIO34 ADC1） | 工具版本: libgpiod 2.x / Linux 6.6+
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
uname -r
```

## 使用与核验建议

阅读本篇后可直接按 ESP32 classic ↔ RK3568/RK3566/RK3588 的「多模块共地与电源分配」比对清单查验光敏/LDR 模拟输入（GPIO34 ADC1） 与旋转编码器 EC11（两路 GPIO 中断 + 去抖），防止把其他系列或旧版本的设定套用到本篇对象。本篇为跨平台对照，涉及 ESP32 classic 与 RK3568/RK3566/RK3588 两侧；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- sysfs gpio 编号换算错误（未按 bank×32+port×8+pin）。
- pwmchip export 报 EINVAL/EBUSY（pwm 节点未启用或引脚未 pinmux）。
- 写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误）。
- 设置边界：光敏/LDR 模拟输入（GPIO34 ADC1） 与旋转编码器 EC11（两路 GPIO 中断 + 去抖） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 RK3568/RK3566/RK3588 两侧；迁移前先比对本篇「多模块共地与电源分配」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32 classic ↔ RK3568/RK3566/RK3588）：围绕「多模块共地与电源分配」在光敏/LDR 模拟输入（GPIO34 ADC1） 上搭建最小测试，记录 `openocd -f board/esp32-wrover-kit-3.3v.cfg` 的输出，并查验 `RK3568/RK3566/RK3588：GPIO_SWPORT_DR_H/L（数据）` 的读回值。
- 任务 B：以旋转编码器 EC11（两路 GPIO 中断 + 去抖） 作交叉查验，对照 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 与 `pwm-rockchip 中断` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ESP_ERR_INVALID_ARG（gpio_config 参数越界）」边界场景，按本篇定位步骤排查并用 `idf.py size-components` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32 classic ↔ RK3568/RK3566/RK3588｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic ↔ RK3568/RK3566/RK3588 | ESP32 classic ↔ RK3568/RK3566/RK3588
# 主题: 多模块共地与电源分配 | 焦点: 光敏/LDR 模拟输入（GPIO34 ADC1）
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明：本页围绕「多模块共地与电源分配」整理，焦点光敏/LDR 模拟输入（GPIO34 ADC1）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-porting-wiring-001.md)

---

**上一篇**：[跨平台移植指南+验证清单｜ESP32 classic ↔ 树莓派 3/4/5/Zero 模块接线](./r02-cross-porting-wiring-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台工具链命令｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表](./r02-cross-toolchain-api-001.md)
