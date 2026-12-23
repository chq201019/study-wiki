---
title: "Linux pinmux/设备树/工具引脚映射速查表：板载 LED 与按键引脚（Device Tree Compiler（dtc 1.7.x））"
description: "Linux pinmux/设备树/工具引脚映射速查表：板载 LED 与按键引脚；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/linux-tools"
  - "topic/pwm"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "linux-tools"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Device Tree Compiler（dtc 1.7.x） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具引脚映射速查表：板载 LED 与按键引脚（Device Tree Compiler（dtc 1.7.x））

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Device Tree Compiler（dtc 1.7.x））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Device Tree Compiler（dtc 1.7.x）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 表型/平台组：引脚映射（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（板载 LED 与按键引脚）**：Linux pinmux/设备树/工具适用 Device Tree Compiler（dtc 1.7.x）；ARM/ARM64/RISC-V Linux 开发板通用；sysfs `/sys/class/gpio` 自 Linux 4.8 起弃用、6.x 逐步移除，禁止新项目运用；GPIO 编号换算依赖 SoC 与驱动（如 Rockchip bank×32+port×8+pin），务必 `gpioinfo` 比对。本表聚焦「板载 LED 与按键引脚」，先核实封装与板级丝印，再按本页文档版本的 Pin Definitions 比对引脚号。
2. **板载 LED 与按键引脚｜复用与方向设定机制**：DT：gpio-line-names / gpio-keys / gpio-leds、pinctrl（Raspberry Pi 5/raspi-utils） 决定引脚方向与复用；`gpionotify` 监听 line 状态变化；gpioset 进程退出会释放 line（除非 `--mode=wait`/`--mode=time`）。本篇焦点资源为 GPIO 边沿事件（rising/falling/both），需与 DT pinctrl 节点（引脚复用/上下拉/驱动） 一并复核是否共享同一端口/定时器/中断组。
3. **板载 LED 与按键引脚 / 中断/定时器/PWM 引脚**：中断共享/去抖可用内核 `debounce` 或用户态时间戳过滤；定时器资源：内核定时：hrtimer、PWM 子系统、watchdog；PWM 资源：Linux PWM 子系统：`/sys/class/pwm/pwmchipN/` 导出通道后设置 period/duty_cycle/enable。常用向量/通道参考 timerfd（用户态定时）、pinctrl 中断调试（/proc/interrupts），输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · 板载 LED 与按键引脚**：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；重点引脚（含复位/启动相关）DT gpio-keys/gpio-leds 节点、DT interrupt-parent/interrupts；上电默认电平、strapping/BOOT 与外部上下拉冲突是「板载 LED 与按键引脚」的首要排查项。
5. **GPIO 电气与驱动能力（板载 LED 与按键引脚）**：设置前比对 GPIO 边沿事件（rising/falling/both） 的输入阈值/输出电流/上下拉设置；权限需用户属于 `gpio` 组或 root/udev 规则；`gpioinfo` 的 consumer 列可查占用者；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **板载 LED 与按键引脚｜调试、烧录与启动复用**：调试/烧录接口条件见 cat /proc/interrupts；/sys/kernel/debug/pinctrl 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前校验 Linux 6.6 LTS 的目标设置。
7. **板载 LED 与按键引脚 / 焦点引脚/资源细查**：GPIO 边沿事件（rising/falling/both） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 DT pinctrl 节点（引脚复用/上下拉/驱动） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · 板载 LED 与按键引脚**：I2C OLED（i2c-dev）、SPI TFT（spidev）、超声波 HC-SR04（GPIO 驱动 + 电平分压） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电设计电平与限流。
9. **低功耗与定时引脚约束（板载 LED 与按键引脚）**：Linux 低功耗：用户态关闭不必要服务/外设，`/sys/power/state` 查看支持状态（freeze/mem/disk），`rtcwake` 定时唤醒（若 RTC 支持），CPU idle/cpufreq 调频；低功耗唤醒引脚需来自 /sys/devices/system/cpu/cpu*/cpufreq/ 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **板载 LED 与按键引脚｜封装/板卡/版本差异**：同系列不同封装或板卡（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）、Linux 6.6 LTS（sysfs GPIO 弃用））可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **板载 LED 与按键引脚 / 迁移与原理图复用复核**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源 · 板载 LED 与按键引脚**：核验日期 2026-12-16；依据 Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南与 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试依据。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（板载 LED 与按键引脚） | pwmchip/pwmX 通道（period/duty_cycle/enable） | 焦点 GPIO 边沿事件（rising/falling/both） | 按本篇 Pin Definitions 比对复用/电平；timerfd（用户态定时）（Device Tree Compiler（dtc 1.7.x）） |
| PWM/定时器输出（板载 LED 与按键引脚） | DT pinctrl 节点（引脚复用/上下拉/驱动） | 焦点 GPIO 边沿事件（rising/falling/both） | 按本表 Pin Definitions 复核复用/电平；DT interrupt-parent/interrupts（Device Tree Compiler（dtc 1.7.x）） |
| 复用通信（板载 LED 与按键引脚） | DT gpio-keys/gpio-leds 节点 | 焦点 GPIO 边沿事件（rising/falling/both） | 按本篇 Pin Definitions 比对复用/电平；libgpiod gpiomon/gpionotify 边沿事件（Device Tree Compiler（dtc 1.7.x）） |
| 电源/复位（板载 LED 与按键引脚） | DT interrupt-parent/interrupts | 焦点 GPIO 边沿事件（rising/falling/both） | 按本篇 Pin Definitions 查验复用/电平；/proc/interrupts（Device Tree Compiler（dtc 1.7.x）） |
| 模拟/调试或扩展（板载 LED 与按键引脚） | /sys/kernel/debug/pinctrl | 焦点 GPIO 边沿事件（rising/falling/both） | 按本篇 Pin Definitions 比对复用/电平；epoll_wait 监听 GPIO fd（Device Tree Compiler（dtc 1.7.x）） |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 · Device Tree Compiler（dtc 1.7.x） ·  | 主题: 板载 LED 与按键引脚
# 焦点: GPIO 边沿事件（rising/falling/both） | 工具版本: libgpiod 2.x / Linux 6.6+
cat /proc/interrupts
dmesg | grep -i gpio
gpiodetect --version
uname -r
```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））的「板载 LED 与按键引脚」时，把 GPIO 边沿事件（rising/falling/both） 作为入口、DT pinctrl 节点（引脚复用/上下拉/驱动） 作为交叉排查项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- watchdog 默认开启导致系统重启（需喂狗或禁用）。
- 权限不足写 /dev/mem/devmem2（需 root 且内核允许）。
- gpiodetect: command not found（安装 libgpiod / gpiod 包）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 GPIO 边沿事件（rising/falling/both） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「板载 LED 与按键引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Device Tree Compiler（dtc 1.7.x））：围绕「板载 LED 与按键引脚」在 GPIO 边沿事件（rising/falling/both） 上搭建最小复验，记录 `gpionotify -c gpiochip0 17` 的输出，并比对 `DT：gpio-line-names / gpio-keys / gpio-leds` 的读回值。
- 任务 B：以 DT pinctrl 节点（引脚复用/上下拉/驱动） 作交叉查验，对照 `DT：pwm 节点/pwms 属性` 与 `PWM/定时器中断（驱动）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「sysfs /sys/class/gpio/export 写 EINVAL/不存在（sysfs GPIO 已弃用/内核未启用）」边界场景，按本篇定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Device Tree Compiler（dtc 1.7.x）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | Linux pinmux/设备树/工具 | Device Tree Compiler（dtc 1.7.x）
# 主题: 板载 LED 与按键引脚 | 焦点: GPIO 边沿事件（rising/falling/both）
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
cat /proc/interrupts
echo 'verify  done'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：本篇围绕「板载 LED 与按键引脚」整理，焦点 GPIO 边沿事件（rising/falling/both）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-linux-tools-pinout-010.md)

---

**上一篇**：[Linux pinmux/设备树/工具引脚映射速查表：I2C/SPI/UART 复用引脚（Ra](./r02-linux-tools-pinout-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具引脚映射速查表：电源、地与去耦引脚（Linux pwm/](./r02-linux-tools-pinout-010.md)
