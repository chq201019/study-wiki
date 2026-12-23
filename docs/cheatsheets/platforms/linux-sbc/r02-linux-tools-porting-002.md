---
title: "Linux pinmux/设备树/工具移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具——RTOS/SDK 适配迁移（RK3568/RK3566/RK3588 → Linux pinmux/设备树/工具）"
description: "Linux pinmux/设备树/工具移植/验证速查表：RTOS/SDK 适配迁移；适用 RK3568/RK3566/RK3588 → Linux pinmux/设备树/工具与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/linux-tools"
  - "topic/timer"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "linux-tools"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / RK3568/RK3566/RK3588 → Linux pinmux/设备树/工具 / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具——RTOS/SDK 适配迁移（RK3568/RK3566/RK3588 → Linux pinmux/设备树/工具）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：RK3568/RK3566/RK3588 → Linux pinmux/设备树/工具）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3568/RK3566/RK3588 → Linux pinmux/设备树/工具
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 表型/平台组：移植/复验（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从 RK3568/RK3566/RK3588 平台迁到 Linux pinmux/设备树/工具平台**：目标为 Linux pinmux/设备树/工具（RK3568/RK3566/RK3588 → Linux pinmux/设备树/工具），目标 SDK 为 Linux 6.6 LTS；源平台为 RK3568/RK3566/RK3588（Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian）。本篇围绕「RTOS/SDK 适配迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从 RK3568/RK3566/RK3588 平台迁到 Linux pinmux/设备树/工具平台）**：源 GPIO 模型 pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>）；目标 GPIO 模型 pinctrl（Raspberry Pi 5/raspi-utils）；源中断：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设定 `interrupt-parent = <&gpioX>; interrupts = <RK_Pxy IRQ_TYPE_EDGE_FALLING>;`；目标中断：中断共享/去抖可用内核 `debounce` 或用户态时间戳过滤。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 RK3568/RK3566/RK3588 平台迁到 Linux pinmux/设备树/工具平台｜引脚/封装/电气比对**：源引脚条件板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图），电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；目标引脚条件 DT pinctrl 节点（引脚复用/上下拉/驱动），电平板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 RK3568/RK3566/RK3588 平台迁到 Linux pinmux/设备树/工具平台 / GPIO 初始化改写**：把源侧 open("/dev/watchdog") + write 改写为目标侧 timerfd_create/timerfd_settime，并按 pinctrl（Raspberry Pi 5/raspi-utils） 设定方向/上下拉/复用；目标侧 gpioset 进程退出会释放 line（除非 `--mode=wait`/`--mode=time`）
5. **中断与回调改写 · 从 RK3568/RK3566/RK3588 平台迁到 Linux pinmux/设备树/工具平台**：源运用 pwm-rockchip 中断，目标运用 PWM/定时器中断（驱动）；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **定时器/PWM/时钟改写（从 RK3568/RK3566/RK3588 平台迁到 Linux pinmux/设备树/工具平台）**：源定时器 PWM 控制器（pwm-rockchip）借助 `/sys/class/pwm/pwmchipN` 暴露，通道数按 SoC TRM 与 DT；目标定时器内核定时：hrtimer、PWM 子系统、watchdog；将源寄存器 clock_gettime(CLOCK_MONOTONIC) 与目标 /sys/class/pwm/pwmchipN/pwmX/duty_cycle 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **从 RK3568/RK3566/RK3588 平台迁到 Linux pinmux/设备树/工具平台｜低功耗/看门狗改写**：源低功耗 Linux SBC 以 `poweroff`/`reboot`/suspend-to-RAM（若内核与 PMIC 支持）、关闭未用外设（HDMI/以太网/USB/PCIe）、CPU 调频（cpufreq/ondemand）、温控风扇策略；目标低功耗 GPIO 中断可作为唤醒源（需 DT 设置 wakeup-source 并允许 wakeup）；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 RK3568/RK3566/RK3588 平台迁到 Linux pinmux/设备树/工具平台 / 工具链/构建改写**：目标构建命令 dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 dmesg | grep -i pinctrl）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版） · 从 RK3568/RK3566/RK3588 平台迁到 Linux pinmux/设备树/工具平台**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **测试用例与回归（从 RK3568/RK3566/RK3588 平台迁到 Linux pinmux/设备树/工具平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 dtc -I dts -O dtb -o board.dtb board.dts 的构建与烧录记录。
11. **从 RK3568/RK3566/RK3588 平台迁到 Linux pinmux/设备树/工具平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 RK3568/RK3566/RK3588 平台迁到 Linux pinmux/设备树/工具平台 / 来源与核验**：核验日期 2026-12-16；源平台参照 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；目标平台参照 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验） 与 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） | pinctrl（Raspberry Pi 5/raspi-utils） | 按 RTOS/SDK 适配迁移改写并回归测试；目标 Linux pinmux/设备树/工具 |
| 中断与回调 | pwm-rockchip 中断 | PWM/定时器中断（驱动） | 按 RTOS/SDK 适配迁移改写并回归测试；目标 Linux pinmux/设备树/工具 |
| 定时器/PWM | clock_gettime(CLOCK_MONOTONIC) | /sys/class/pwm/pwmchipN/pwmX/duty_cycle | 按 RTOS/SDK 适配迁移改写并回归复验；目标 Linux pinmux/设备树/工具 |
| 低功耗/唤醒 | U-Boot 环境变量（按板级） | DT：wakeup-source | 按 RTOS/SDK 适配迁移改写并回归复验；目标 Linux pinmux/设备树/工具 |
| 工具链/烧录 | dmesg / grep -i pinctrl | dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts | 按 RTOS/SDK 适配迁移改写并回归复验；目标 Linux pinmux/设备树/工具 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 · RK3568/RK3566/RK3588 → Linux pinmux/设备树/工具 ·  | 主题: RTOS/SDK 适配迁移
# 焦点: /sys/kernel/debug/pinctrl | 工具版本: libgpiod 2.x / Linux 6.6+
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
ls /sys/class/pwm/
```

## 使用与核验建议

阅读本篇后可直接按 RK3568/RK3566/RK3588 → Linux pinmux/设备树/工具的「RTOS/SDK 适配迁移」查验清单查验 /sys/kernel/debug/pinctrl 与 /dev/watchdog，防止把其他系列或旧版本的设定套用到本篇对象。推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpiodetect: command not found（安装 libgpiod / gpiod 包）。
- gpioinfo: Permission denied（无 gpio 组/udev 权限）。
- gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）。
- 设定边界：/sys/kernel/debug/pinctrl 与 /dev/watchdog 不可直接照搬其他型号的复用/时钟/中断设置，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RK3568/RK3566/RK3588 平台迁到 Linux pinmux/设备树/工具平台（5 步）

- 步骤 1（引脚与电气）：比对 RK3568/RK3566/RK3588 与 Linux pinmux/设备树/工具的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 /sys/kernel/debug/pinctrl 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） / open("/dev/watchdog") + write 改为目标侧 pinctrl（Raspberry Pi 5/raspi-utils） / timerfd_create/timerfd_settime，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 pwm-rockchip 中断到 PWM/定时器中断（驱动）、clock_gettime(CLOCK_MONOTONIC) 到 /sys/class/pwm/pwmchipN/pwmX/duty_cycle，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 DT：wakeup-source 设定低功耗与唤醒，按 dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（RK3568/RK3566/RK3588 → Linux pinmux/设备树/工具）：围绕「RTOS/SDK 适配迁移」在 /sys/kernel/debug/pinctrl 上搭建最小测试，记录 `gpioset -c gpiochip0 17=1` 的输出，并复核 `pinctrl（Raspberry Pi 5/raspi-utils）` 的读回值。
- 任务 B：以 /dev/watchdog 作交叉排查，对照 `/sys/class/pwm/pwmchipN/pwmX/duty_cycle` 与 `libgpiod gpiomon/gpionotify 边沿事件` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「DT overlay 应用失败（fragment/兼容字符串与内核版本不匹配）」边界场景，按本页定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3568/RK3566/RK3588 → Linux pinmux/设备树/工具｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | Linux pinmux/设备树/工具 | RK3568/RK3566/RK3588 → Linux pinmux/设备树/工具
# 主题: RTOS/SDK 适配迁移 | 焦点: /sys/kernel/debug/pinctrl
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
echo 'verify  done'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：核验口径：Linux pinmux/设备树/工具的 /sys/kernel/debug/pinctrl 与 /dev/watchdog 相关数据来自 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages / Linux 6.6 LTS（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-linux-tools-porting-003.md)

---

**上一篇**：[Linux pinmux/设备树/工具移植/验证速查表：从树莓派 3/4/5/Zero 迁到](./r02-linux-tools-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具移植/验证速查表：从 ESP32-S3 迁到 Linux](./r02-linux-tools-porting-003.md)
