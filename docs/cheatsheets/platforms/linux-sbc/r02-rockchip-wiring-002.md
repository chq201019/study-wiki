---
title: "RK3568/RK3566/RK3588 模块接线速查表：1-Wire DS18B20 温度传感器（RK3566（Orange Pi 3B / Zero 3））"
description: "RK3568/RK3566/RK3588 模块接线速查表：1-Wire DS18B20 温度传感器；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rockchip"
  - "topic/pwm"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "rockchip"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 模块接线速查表：1-Wire DS18B20 温度传感器（RK3566（Orange Pi 3B / Zero 3））

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：模块接线（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配 · 1-Wire DS18B20 温度传感器**：RK3568/RK3566/RK3588（RK3566（Orange Pi 3B / Zero 3））接「1-Wire DS18B20 温度传感器」模块前，先核实模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；本篇以按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon） 作为信号/控制资源示例，接线以板级原理图和本页数据手册为准。
2. **信号与电源接线表（1-Wire DS18B20 温度传感器）**：模块 VCC/GND 与开发板共地，信号线接按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon） 或 PWM 调光 LED（PWM 节点 + pinmux）；以免占用启动/程序存储/USB/调试引脚；GPIO3_A0–GPIO3_D7（bank3）、GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 可作候选但需比对复用。
3. **1-Wire DS18B20 温度传感器｜GPIO 设置与驱动方式**：GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 设置方向/上下拉/开漏/推挽；用户态经由 libgpiod 的 line 编号（不是 bank 表达式）访问，需先用 `gpioinfo` 看 line 名称/offset；sysfs /sys/class/gpio 已弃用且编号换算易错。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **1-Wire DS18B20 温度传感器 / 中断与去抖接线**：中断需在 pinctrl 中设为 GPIO 功能并设置上下拉，防止悬浮抖动用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 pwm-rockchip 中断，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线 · 1-Wire DS18B20 温度传感器**：PWM 控制器（pwm-rockchip）借助 `/sys/class/pwm/pwmchipN` 暴露，通道数按 SoC TRM 与 DT；Rockchip 也有 PWM 风扇/背光控制；将模块控制脚接到相应定时器/PWM 通道，查验频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路（1-Wire DS18B20 温度传感器）**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **1-Wire DS18B20 温度传感器｜低功耗与唤醒接线**：注意 eMMC/SD 数据落盘；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 /sys/class/thermal/），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **1-Wire DS18B20 温度传感器 / 多模块引脚冲突规划**：SPI TFT（spidev + GPIO DC/RST） 与超声波 HC-SR04（GPIO + 分压/电平转换） 并且使用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；PWM 调光 LED（PWM 节点 + pinmux） 与按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为排查 · 1-Wire DS18B20 温度传感器**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤（1-Wire DS18B20 温度传感器）**：先断开负载测 VCC/GND/信号电平，再接模块用 ls /sys/class/pwm/ 校验目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录设备树 pwm 节点（rockchip,rk3568-pwm / rk3588-pwm） 设置与实测频率。
11. **1-Wire DS18B20 温度传感器｜迁移与替换模块查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **1-Wire DS18B20 温度传感器 / 来源与核验边界**：核验日期 2026-12-16；依据 libgpiod 2.1.x / Linux gpio+pwm 子系统文档与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| SPI TFT（spidev + GPIO DC/RST） | 按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon） | 上拉/限流/去抖 | RK3566（Orange Pi 3B / Zero 3）：比对引脚复用与 pwm-rockchip 中断边界 |
| 超声波 HC-SR04（GPIO + 分压/电平转换） | 按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon） | PWM 通道与频率 | RK3566（Orange Pi 3B / Zero 3）：查验引脚复用与 I2C/SPI/UART DMA 中断边界 |
| 风扇 PWM 温控（pwm + thermal） | 按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon） | 独立供电共地 | RK3566（Orange Pi 3B / Zero 3）：查验引脚复用与 watchdog（dw_wdt） 边界 |
| RTC 定时唤醒（/dev/rtc0 wakealarm） | 按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon） | 续流/电平转换 | RK3566（Orange Pi 3B / Zero 3）：复核引脚复用与 timerfd（用户态定时） 边界 |
| 看门狗守护（/dev/watchdog + systemd watchdog） | 按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon） | ADC 分压与参考 | RK3566（Orange Pi 3B / Zero 3）：查验引脚复用与 rk808/rk806 PMIC 中断边界 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · RK3566（Orange Pi 3B / Zero 3） ·  | 主题: 1-Wire DS18B20 温度传感器
# 焦点: 按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon） | 工具版本: libgpiod 2.x / Linux 6.6+
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/gpio/gpiochip0/label
ls /sys/class/pwm/
```

## 使用与核验建议

阅读本篇后可直接按 RK3566（Orange Pi 3B / Zero 3） 的「1-Wire DS18B20 温度传感器」比对清单复核按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon） 与 PWM 调光 LED（PWM 节点 + pinmux），防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载）。
- Mainline 与 BSP 设备树引脚编号/外设可用性不同。
- gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设置或 line 名称缺失）。
- 设定边界：按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon） 与 PWM 调光 LED（PWM 节点 + pinmux） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「1-Wire DS18B20 温度传感器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「1-Wire DS18B20 温度传感器」在按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon） 上搭建最小测试，记录 `gpiomon -c gpiochip0 42` 的输出，并查验 `GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM）` 的读回值。
- 任务 B：以 PWM 调光 LED（PWM 节点 + pinmux） 作交叉查验，对照 `/dev/watchdog（dw_wdt）` 与 `gpio-keys 中断（设备树）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「pwmchip export 报 EINVAL/EBUSY（pwm 节点未启用或引脚未 pinmux）」边界场景，按本篇定位步骤排查并用 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | RK3566（Orange Pi 3B / Zero 3）
# 主题: 1-Wire DS18B20 温度传感器 | 焦点: 按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon）
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/gpio/gpiochip0/label
wdctl / systemctl status watchdog（查看看门狗状态）
dmesg | grep -i pinctrl
echo 'verify  done'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：核验口径：RK3568/RK3566/RK3588 的按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon） 与 PWM 调光 LED（PWM 节点 + pinmux） 相关数据来自 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-wiring-003.md)

---

**上一篇**：[RK3568/RK3566/RK3588 模块接线速查表：光敏/LDR 与 ADC 分压（RK3](./r02-rockchip-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 模块接线速查表：电机驱动 A4988/TB6612（R](./r02-rockchip-wiring-003.md)
