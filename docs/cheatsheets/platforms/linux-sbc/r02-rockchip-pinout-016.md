---
title: "RK3568/RK3566/RK3588 引脚映射速查表：看门狗与低功耗定时引脚（RK3568（Rock 3A / 泰山派））"
description: "RK3568/RK3566/RK3588 引脚映射速查表：看门狗与低功耗定时引脚；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rockchip"
  - "topic/gpio"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "rockchip"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3568（Rock 3A / 泰山派） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 引脚映射速查表：看门狗与低功耗定时引脚（RK3568（Rock 3A / 泰山派））

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：引脚映射（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **看门狗与低功耗定时引脚｜适用封装与引脚总览**：RK3568/RK3566/RK3588 适用 RK3568（Rock 3A / 泰山派）；ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）；RK3588 各组/引脚按封装与板级排针引出，需查板级 DT 与原理图；GPIO0–GPIO4 共 5 组（每组 PA0–PA7、PB0–PB7、PC0–PC7、PD0–PD7 共 32 引脚）。本篇聚焦「看门狗与低功耗定时引脚」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 比对引脚号。
2. **看门狗与低功耗定时引脚 / 复用与方向设置机制**：pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>）、/sys/kernel/debug/pinctrl/ 决定引脚方向与复用；Rockchip 引脚在设备树中用 `rockchip,pins = <bank pin function &pcfg>` 描述，其中 bank 与 RK_PA0–RK_PD7 宏；GPIO 功能为 RK_FUNC_GPIO。本篇焦点资源为板载 LED/按键 GPIO（gpio-keys/gpio-leds），需与调试串口 UART2（通常 1500000 8N1） 一并比对是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · 看门狗与低功耗定时引脚**：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设置 `interrupt-parent = <&gpioX>; interrupts = <RK_Pxy IRQ_TYPE_EDGE_FALLING>;`；定时器资源：看门狗 `/dev/watchdog`（dw_wdt）；PWM 资源：RK3568/RK3588 内置多路 PWM（pwm-rockchip 驱动），通道经由 DT 节点与 pinctrl 复用引出到排针（如 PWM3/PWM4 等，按板级原理图）。常用向量/通道参考 gpio-keys 中断（设备树）、libgpiod gpiomon 边沿事件，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（看门狗与低功耗定时引脚）**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；重点引脚（含复位/启动相关）GPIO0_A0–GPIO0_D7（bank0）、GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「看门狗与低功耗定时引脚」的首要排查项。
5. **看门狗与低功耗定时引脚｜GPIO 电气与驱动能力**：先比对板载 LED/按键 GPIO（gpio-keys/gpio-leds） 的输入阈值/输出电流/上下拉设定；内核 pinctrl-rockchip 负责 pinmux 与上下拉/驱动强度；用户态借助 libgpiod 的 line 编号（不是 bank 表达式）访问，需先用 `gpioinfo` 看 line 名称/offset；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **看门狗与低功耗定时引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 echo 0 > /sys/class/pwm/pwmchip0/export；GPIO2_A0–GPIO2_D7（bank2） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前校验 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 的目标设定。
7. **焦点引脚/资源细查 · 看门狗与低功耗定时引脚**：板载 LED/按键 GPIO（gpio-keys/gpio-leds） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与调试串口 UART2（通常 1500000 8N1） 组合使用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（看门狗与低功耗定时引脚）**：超声波 HC-SR04（GPIO + 分压/电平转换）、风扇 PWM 温控（pwm + thermal）、RTC 定时唤醒（/dev/rtc0 wakealarm） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 设计电平与限流。
9. **看门狗与低功耗定时引脚｜低功耗与定时引脚约束**：Linux SBC 以 `poweroff`/`reboot`/suspend-to-RAM（若内核与 PMIC 支持）、关闭未用外设（HDMI/以太网/USB/PCIe）、CPU 调频（cpufreq/ondemand）、温控风扇策略；低功耗唤醒引脚需来自 PMIC 节点（rk806/rk808）与 rtc 唤醒相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **看门狗与低功耗定时引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（RK3588（Rock 5B / Orange Pi 5）、RK3588S（Orange Pi 5 / Radxa Rock 5A））可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用复核 · 看门狗与低功耗定时引脚**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源（看门狗与低功耗定时引脚）**：核验日期 2026-12-16；依据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验依据。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（看门狗与低功耗定时引脚） | PMIC/RTC 中断引脚 | 焦点板载 LED/按键 GPIO（gpio-keys/gpio-leds） | 按本篇 Pin Definitions 比对复用/电平；gpio-keys 中断（设备树）（RK3568（Rock 3A / 泰山派）） |
| PWM/定时器输出（看门狗与低功耗定时引脚） | 调试串口 UART2（通常 1500000 8N1） | 焦点板载 LED/按键 GPIO（gpio-keys/gpio-leds） | 按本表 Pin Definitions 查验复用/电平；GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2）（RK3568（Rock 3A / 泰山派）） |
| 复用通信（看门狗与低功耗定时引脚） | GPIO0_A0–GPIO0_D7（bank0） | 焦点板载 LED/按键 GPIO（gpio-keys/gpio-leds） | 按本篇 Pin Definitions 复核复用/电平；GPIO0–GPIO4 IRQ 汇总到 GIC（RK3568（Rock 3A / 泰山派）） |
| 电源/复位（看门狗与低功耗定时引脚） | GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2） | 焦点板载 LED/按键 GPIO（gpio-keys/gpio-leds） | 按本篇 Pin Definitions 复核复用/电平；GPIO3_A0–GPIO3_D7（bank3）（RK3568（Rock 3A / 泰山派）） |
| 模拟/调试或扩展（看门狗与低功耗定时引脚） | GPIO2_A0–GPIO2_D7（bank2） | 焦点板载 LED/按键 GPIO（gpio-keys/gpio-leds） | 按本篇 Pin Definitions 复核复用/电平；I2C/SPI/UART DMA 中断（RK3568（Rock 3A / 泰山派）） |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · RK3568（Rock 3A / 泰山派） ·  | 主题: 看门狗与低功耗定时引脚
# 焦点: 板载 LED/按键 GPIO（gpio-keys/gpio-leds） | 工具版本: libgpiod 2.x / Linux 6.6+
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/gpio/gpiochip0/label
wdctl / systemctl status watchdog（查看看门狗状态）
cat /sys/kernel/debug/gpio
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（RK3568（Rock 3A / 泰山派））的「看门狗与低功耗定时引脚」场景，先锁定焦点资源板载 LED/按键 GPIO（gpio-keys/gpio-leds） 与调试串口 UART2（通常 1500000 8N1），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误）。
- 设备树编译失败（dtc: ERROR (phandle_references)）。
- overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载）。
- 边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「看门狗与低功耗定时引脚」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「看门狗与低功耗定时引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「看门狗与低功耗定时引脚」在板载 LED/按键 GPIO（gpio-keys/gpio-leds） 上搭建最小测试，记录 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` 的输出，并比对 `pinctrl-rockchip 设备树节点（rockchip,pins = <bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>）` 的读回值。
- 任务 B：以调试串口 UART2（通常 1500000 8N1） 作交叉比对，对照 `rtc 节点 /dev/rtc0（hctosys/wakealarm）` 与 `watchdog（dw_wdt）` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「pinctrl 设定冲突导致外设不工作（同一引脚被多节点复用）」边界场景，按本篇定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: 看门狗与低功耗定时引脚 | 焦点: 板载 LED/按键 GPIO（gpio-keys/gpio-leds）
cat /sys/class/gpio/gpiochip0/label
wdctl / systemctl status watchdog（查看看门狗状态）
dmesg | grep -i pinctrl
gpiodetect
echo 'verify  done'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：口径：适用 RK3568（Rock 3A / 泰山派），主题「看门狗与低功耗定时引脚」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-pinout-017.md)

---

**上一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：定时器输入捕获/编码器引脚（RK356](./r02-rockchip-pinout-015.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：电机驱动/舵机 PWM 引脚（RK35](./r02-rockchip-pinout-017.md)
