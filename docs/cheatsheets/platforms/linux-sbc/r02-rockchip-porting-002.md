---
title: "RK3568/RK3566/RK3588 移植/验证速查表：从 ESP32-S3 迁到 RK3568/RK3566/RK3588——RTOS/SDK 适配迁移（ESP32-S3 → RK3568/RK3566/RK3588）"
description: "RK3568/RK3566/RK3588 移植/验证速查表：RTOS/SDK 适配迁移；适用 ESP32-S3 → RK3568/RK3566/RK3588 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
  - "topic/timer"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rockchip"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / ESP32-S3 → RK3568/RK3566/RK3588 / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 移植/验证速查表：从 ESP32-S3 迁到 RK3568/RK3566/RK3588——RTOS/SDK 适配迁移（ESP32-S3 → RK3568/RK3566/RK3588）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：ESP32-S3 → RK3568/RK3566/RK3588）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 → RK3568/RK3566/RK3588
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：移植/复验（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台**：目标为 RK3568/RK3566/RK3588（ESP32-S3 → RK3568/RK3566/RK3588），目标 SDK 为 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；源平台为 ESP32-S3（ESP-IDF v5.5.x）。本篇围绕「RTOS/SDK 适配迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台）**：源 GPIO 模型 GPIO_OUT_W1TC_REG；目标 GPIO 模型 pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>）；源中断：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU）；目标中断：GIC 接收 GPIO 控制器汇聚中断。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台｜引脚/封装/电气复核**：源引脚条件 GPIO33–GPIO37（Octal PSRAM 模组占用），电平 3.3 V；GPIO 非 5 V 耐压；目标引脚条件板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图），电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台 / GPIO 初始化改写**：把源侧 ledc_set_duty 改写为目标侧设备树 rockchip,pins = &lt;&pcfg_pull_up>，并且按 pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） 设定方向/上下拉/复用；目标侧用户态经由 libgpiod 的 line 编号（不是 bank 表达式）访问，需先用 `gpioinfo` 看 line 名称/offset
5. **中断与回调改写 · 从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台**：源运用 GPIO_INTR_LOW_LEVEL，目标运用 pwm-rockchip 中断；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **定时器/PWM/时钟改写（从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台）**：源定时器 TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；目标定时器看门狗 `/dev/watchdog`（dw_wdt）；将源寄存器 TIMG_T0ALARMLO_REG 与目标设备树 pwm 节点（rockchip,rk3568-pwm / rk3588-pwm） 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台｜低功耗/看门狗改写**：源低功耗 Light-sleep / Deep-sleep；目标低功耗 PMIC（RK806/RK809）管理休眠与 RTC 唤醒；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台 / 工具链/构建改写**：目标构建命令 ls /sys/class/pwm/；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 idf.py set-target esp32s3）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版） · 从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **复验用例与回归（从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 echo 0 > /sys/class/pwm/pwmchip0/export 的构建与烧录记录。
11. **从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台 / 来源与核验**：核验日期 2026-12-16；源平台基于 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；目标平台基于 libgpiod 2.1.x / Linux gpio+pwm 子系统文档与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIO_OUT_W1TC_REG | pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） | 按 RTOS/SDK 适配迁移改写并回归复验；目标 RK3568/RK3566/RK3588 |
| 中断与回调 | GPIO_INTR_LOW_LEVEL | pwm-rockchip 中断 | 按 RTOS/SDK 适配迁移改写并回归测试；目标 RK3568/RK3566/RK3588 |
| 定时器/PWM | TIMG_T0ALARMLO_REG | 设备树 pwm 节点（rockchip,rk3568-pwm / rk3588-pwm） | 按 RTOS/SDK 适配迁移改写并回归测试；目标 RK3568/RK3566/RK3588 |
| 低功耗/唤醒 | LP_AON 相关寄存器（按 TRM） | /sys/class/thermal/ | 按 RTOS/SDK 适配迁移改写并回归测试；目标 RK3568/RK3566/RK3588 |
| 工具链/烧录 | idf.py set-target esp32s3 | ls /sys/class/pwm/ | 按 RTOS/SDK 适配迁移改写并回归复验；目标 RK3568/RK3566/RK3588 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · ESP32-S3 → RK3568/RK3566/RK3588 ·  | 主题: RTOS/SDK 适配迁移
# 焦点: UART 引脚（uartX_TX/RX 复用） | 工具版本: libgpiod 2.x / Linux 6.6+
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/gpio/gpiochip0/label
ls /sys/class/pwm/
```

## 使用与核验建议

阅读本页后可直接按 ESP32-S3 → RK3568/RK3566/RK3588 的「RTOS/SDK 适配迁移」比对清单复核 UART 引脚（uartX_TX/RX 复用） 与电源 3.3V/5V/GND 排针引脚，防止把其他系列或旧版本的设定套用到本页对象。宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）。
- pinctrl 设置冲突导致外设不工作（同一引脚被多节点复用）。
- sysfs gpio 编号换算错误（未按 bank×32+port×8+pin）。
- 设定边界：UART 引脚（uartX_TX/RX 复用） 与电源 3.3V/5V/GND 排针引脚不可直接照搬其他型号的复用/时钟/中断设置，需按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台（5 步）

- 步骤 1（引脚与电气）：复核 ESP32-S3 与 RK3568/RK3566/RK3588 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 UART 引脚（uartX_TX/RX 复用） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIO_OUT_W1TC_REG / ledc_set_duty 改为目标侧 pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） / 设备树 rockchip,pins = &lt;&pcfg_pull_up>，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 GPIO_INTR_LOW_LEVEL 到 pwm-rockchip 中断、TIMG_T0ALARMLO_REG 到设备树 pwm 节点（rockchip,rk3568-pwm / rk3588-pwm），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 /sys/class/thermal/ 设定低功耗与唤醒，按 ls /sys/class/pwm/ 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（ESP32-S3 → RK3568/RK3566/RK3588）：围绕「RTOS/SDK 适配迁移」在 UART 引脚（uartX_TX/RX 复用） 上搭建最小复验，记录 `gpiomon -c gpiochip0 42` 的输出，并比对 `pinctrl-rockchip 设备树节点（rockchip,pins = <bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>）` 的读回值。
- 任务 B：以电源 3.3V/5V/GND 排针引脚作交叉排查，对照 `/dev/watchdog（dw_wdt）` 与 `gpio-keys 中断（设备树）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「overlay 不生效（内核版本/DT 路径不对或 U-Boot 未加载）」边界场景，按本篇定位步骤排查并用 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3 → RK3568/RK3566/RK3588｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | ESP32-S3 → RK3568/RK3566/RK3588
# 主题: RTOS/SDK 适配迁移 | 焦点: UART 引脚（uartX_TX/RX 复用）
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

- 口径说明：核验口径：RK3568/RK3566/RK3588 的 UART 引脚（uartX_TX/RX 复用） 与电源 3.3V/5V/GND 排针引脚相关数据来自 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-porting-003.md)

---

**上一篇**：[RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F4 迁到 RK356](./r02-rockchip-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 移植/验证速查表：从 BeagleBone/Orang](./r02-rockchip-porting-003.md)
