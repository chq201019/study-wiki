---
title: "RK3568/RK3566/RK3588 错误码速查表：编译/链接错误（RK3566（Orange Pi 3B / Zero 3））"
description: "RK3568/RK3566/RK3588 错误码速查表：编译/链接错误；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/rockchip"
  - "topic/gpio"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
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

# RK3568/RK3566/RK3588 错误码速查表：编译/链接错误（RK3566（Orange Pi 3B / Zero 3））

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：错误码（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **编译/链接错误｜错误域与排查总览**：RK3568/RK3566/RK3588（RK3566（Orange Pi 3B / Zero 3））在 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 下排查「编译/链接错误」时，先区分构建/烧录/启动/运行时/外设设定五类异常；本篇以 sysfs gpio 编号换算错误（未按 bank×32+port×8+pin） 与写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误） 为入口，结合本页版本手册定位。
2. **编译/链接错误 / 典型错误与触发条件**：sysfs gpio 编号换算错误（未按 bank×32+port×8+pin）；pwmchip export 报 EINVAL/EBUSY（pwm 节点未启用或引脚未 pinmux）。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **根因定位（寄存器与状态） · 编译/链接错误**：写代码前先锁定写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误） 与 overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载） 的设定是否与目标系列匹配；GPIO_SWPORT_DDR_H/L（方向）、/dev/watchdog（dw_wdt） 与 libgpiod gpiomon 边沿事件标志位需回读；查验外设时钟/复位、引脚复用与启动设定。
4. **定位命令与日志（编译/链接错误）**：cat /sys/class/gpio/gpiochip0/label；wdctl / systemctl status watchdog（查看看门狗状态）；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **编译/链接错误｜修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **编译/链接错误 / 中断相关错误边界**：GIC 接收 GPIO 控制器汇聚中断；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界 · 编译/链接错误**：RTC（rk808/rk806 或内部 RTC）支持唤醒（按 PMIC/固件）；支持 period/duty_cycle/polarity；无输出排查时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **低功耗/看门狗/复位错误边界（编译/链接错误）**：PMIC（RK806/RK809）管理休眠与 RTC 唤醒；唤醒失败查验唤醒源设置与标志清除，电流偏高比对未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **编译/链接错误｜防复发比对清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 dmesg | grep -i pinctrl 的构建产物与日志用于比对。
10. **编译/链接错误 / 与其他错误区分**：勿把「编译/链接错误」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归 · 编译/链接错误**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；SDK/芯片升级后重新复验 pwmchip export 报 EINVAL/EBUSY（pwm 节点未启用或引脚未 pinmux） 是否仍存在、gpiodetect 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界（编译/链接错误）**：核验日期 2026-12-16；依据 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| sysfs gpio 编号换算错误（未按 bank×32+port×8+pin） | 编译/链接错误相关现象/触发条件 | 查 GPIO_SWPORT_DDR_H/L（方向） 与日志；libgpiod gpiomon 边沿事件 | 先复核时钟/复位；参考 cat /sys/class/gpio/gpiochip0/label |
| pwmchip export 报 EINVAL/EBUSY（pwm 节点未启用或引脚未 pinmux） | 编译/链接错误相关现象/触发条件 | 查 GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断） 与日志；GPIO0–GPIO4 IRQ 汇总到 GIC | 回读状态寄存器；参考 wdctl / systemctl status watchdog（查看看门狗状态） |
| 写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误） | 编译/链接错误相关现象/触发条件 | 查 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） 与日志；pwm-rockchip 中断 | 复核引脚复用；参考 dmesg / grep -i pinctrl |
| 设备树编译失败（dtc: ERROR (phandle_references)） | 编译/链接错误相关现象/触发条件 | 查 GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） 与日志；I2C/SPI/UART DMA 中断 | 清标志后重测；参考 gpiodetect |
| overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载） | 编译/链接错误相关现象/触发条件 | 查 pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） 与日志；watchdog（dw_wdt） | 对照勘误表；参考 gpioinfo |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · RK3566（Orange Pi 3B / Zero 3） ·  | 主题: 编译/链接错误
# 焦点: 写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误） | 工具版本: libgpiod 2.x / Linux 6.6+
cat /sys/class/gpio/gpiochip0/label
wdctl / systemctl status watchdog（查看看门狗状态）
dmesg | grep -i pinctrl
dmesg | tail -n 20
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（RK3566（Orange Pi 3B / Zero 3））的「编译/链接错误」场景，先锁定焦点资源写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误） 与 overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- sysfs gpio 编号换算错误（未按 bank×32+port×8+pin）。
- pwmchip export 报 EINVAL/EBUSY（pwm 节点未启用或引脚未 pinmux）。
- 写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误）。
- 边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「编译/链接错误」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「编译/链接错误」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「编译/链接错误」在写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误） 上搭建最小测试，记录 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 的输出，并复核 `GPIO_SWPORT_DDR_H/L（方向）` 的读回值。
- 任务 B：以 overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载） 作交叉查验，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `timerfd（用户态定时）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设定或 line 名称缺失）」边界场景，按本篇定位步骤排查并用 `echo 0 > /sys/class/pwm/pwmchip0/export` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | RK3566（Orange Pi 3B / Zero 3）
# 主题: 编译/链接错误 | 焦点: 写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误）
wdctl / systemctl status watchdog（查看看门狗状态）
dmesg | grep -i pinctrl
gpiodetect
gpioinfo
echo 'verify  done'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：本页围绕「编译/链接错误」整理，焦点写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-error-013.md)

---

**上一篇**：[RK3568/RK3566/RK3588 错误码速查表：ADC/模拟采样异常（RK3568（Ro](./r02-rockchip-error-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 错误码速查表：版本/芯片/板级不匹配（RK3588（R](./r02-rockchip-error-013.md)
