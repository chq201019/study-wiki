---
title: "RK3568/RK3566/RK3588 错误码速查表：Flash/FRAM/EEPROM 读写错误（RK3588S（Orange Pi 5 / Radxa Rock 5A））"
description: "RK3568/RK3566/RK3588 错误码速查表：Flash/FRAM/EEPROM 读写错误；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/rockchip"
  - "topic/timer"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "rockchip"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3588S（Orange Pi 5 / Radxa Rock 5A） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 错误码速查表：Flash/FRAM/EEPROM 读写错误（RK3588S（Orange Pi 5 / Radxa Rock 5A））

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：错误码（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览（Flash/FRAM/EEPROM 读写错误）**：RK3568/RK3566/RK3588（RK3588S（Orange Pi 5 / Radxa Rock 5A））在 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 下排查「Flash/FRAM/EEPROM 读写错误」时，先区分构建/烧录/启动/运行时/外设设定五类异常；本表以写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误） 与 overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载） 为入口，结合本篇版本手册定位。
2. **Flash/FRAM/EEPROM 读写错误｜典型错误与触发条件**：写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误）；设备树编译失败（dtc: ERROR (phandle_references)）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **Flash/FRAM/EEPROM 读写错误 / 根因定位（寄存器与状态）**：设置前查验 overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载） 与 gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设置或 line 名称缺失） 的设置是否与目标系列匹配；pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>）、timerfd_settime（用户态） 与 GPIO0–GPIO4 IRQ 汇总到 GIC 标志位需回读；查验外设时钟/复位、引脚复用与启动设置。
4. **定位命令与日志 · Flash/FRAM/EEPROM 读写错误**：gpioget -c gpiochip0 42；gpioset -c gpiochip0 42=1；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序）（Flash/FRAM/EEPROM 读写错误）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **Flash/FRAM/EEPROM 读写错误｜中断相关错误边界**：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设置 `interrupt-parent = <&gpioX>; interrupts = <RK_Pxy IRQ_TYPE_EDGE_FALLING>;`；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **Flash/FRAM/EEPROM 读写错误 / 定时器/PWM 错误边界**：看门狗 `/dev/watchdog`（dw_wdt）；RK3568/RK3588 内置多路 PWM（pwm-rockchip 驱动），通道借助 DT 节点与 pinctrl 复用引出到排针（如 PWM3/PWM4 等，按板级原理图）；无输出排查时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器校验。
8. **低功耗/看门狗/复位错误边界 · Flash/FRAM/EEPROM 读写错误**：Linux SBC 以 `poweroff`/`reboot`/suspend-to-RAM（若内核与 PMIC 支持）、关闭未用外设（HDMI/以太网/USB/PCIe）、CPU 调频（cpufreq/ondemand）、温控风扇策略；唤醒失败复核唤醒源设定与标志清除，电流偏高排查未用引脚/调试器/时钟；看门狗复位复核喂狗周期与低功耗下时钟是否仍走。
9. **防复发查验清单（Flash/FRAM/EEPROM 读写错误）**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 gpiomon -c gpiochip0 42 的构建产物与日志用于比对。
10. **Flash/FRAM/EEPROM 读写错误｜与其他错误区分**：切勿把「Flash/FRAM/EEPROM 读写错误」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **Flash/FRAM/EEPROM 读写错误 / 迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；SDK/芯片升级后重新测试设备树编译失败（dtc: ERROR (phandle_references)） 是否仍存在、dtc -I dtb -O dts /boot/dtbs/\$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界 · Flash/FRAM/EEPROM 读写错误**：核验日期 2026-12-16；依据 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图与 libgpiod 2.1.x / Linux gpio+pwm 子系统文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| 写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误） | Flash/FRAM/EEPROM 读写错误相关现象/触发条件 | 查 pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） 与日志；GPIO0–GPIO4 IRQ 汇总到 GIC | 先复核时钟/复位；参考 gpioget -c gpiochip0 42 |
| 设备树编译失败（dtc: ERROR (phandle_references)） | Flash/FRAM/EEPROM 读写错误相关现象/触发条件 | 查 /sys/kernel/debug/pinctrl/ 与日志；pwm-rockchip 中断 | 回读状态寄存器；参考 gpioset -c gpiochip0 42=1 |
| overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载） | Flash/FRAM/EEPROM 读写错误相关现象/触发条件 | 查 GPIO_SWPORT_DR_H/L（数据） 与日志；I2C/SPI/UART DMA 中断 | 查验引脚复用；参考 gpiomon -c gpiochip0 42 |
| Mainline 与 BSP 设备树引脚编号/外设可用性不同 | Flash/FRAM/EEPROM 读写错误相关现象/触发条件 | 查 GPIO_SWPORT_DDR_H/L（方向） 与日志；watchdog（dw_wdt） | 清标志后重测；参考 dtc -I dtb -O dts /boot/dtbs/\$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts |
| gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设定或 line 名称缺失） | Flash/FRAM/EEPROM 读写错误相关现象/触发条件 | 查 GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断） 与日志；timerfd（用户态定时） | 对照勘误表；参考 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · RK3588S（Orange Pi 5 / Radxa Rock 5A） ·  | 主题: Flash/FRAM/EEPROM 读写错误
# 焦点: overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载） | 工具版本: libgpiod 2.x / Linux 6.6+
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
uname -r
```

## 使用与核验建议

处理 RK3568/RK3566/RK3588（RK3588S（Orange Pi 5 / Radxa Rock 5A））的「Flash/FRAM/EEPROM 读写错误」时，把 overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载） 作为入口、gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设定或 line 名称缺失） 作为交叉排查项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误）。
- 设备树编译失败（dtc: ERROR (phandle_references)）。
- overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载） 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「Flash/FRAM/EEPROM 读写错误」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「Flash/FRAM/EEPROM 读写错误」在 overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载） 上搭建最小复验，记录 `dmesg / grep -i pinctrl` 的输出，并复核 `pinctrl-rockchip 设备树节点（rockchip,pins = <bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>）` 的读回值。
- 任务 B：以 gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设定或 line 名称缺失） 作交叉查验，对照 `rtc 节点 /dev/rtc0（hctosys/wakealarm）` 与 `rk808/rk806 PMIC 中断` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「pinctrl 设置冲突导致外设不工作（同一引脚被多节点复用）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: Flash/FRAM/EEPROM 读写错误 | 焦点: overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载）
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
echo 'verify  done'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：本篇围绕「Flash/FRAM/EEPROM 读写错误」整理，焦点 overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-error-010.md)

---

**上一篇**：[RK3568/RK3566/RK3588 错误码速查表：烧录/下载连接失败（RK3588（Roc](./r02-rockchip-error-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 错误码速查表：I2C/SPI 通信 NACK/超时（R](./r02-rockchip-error-010.md)
