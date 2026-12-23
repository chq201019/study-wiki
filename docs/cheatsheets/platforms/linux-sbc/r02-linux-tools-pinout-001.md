---
title: "Linux pinmux/设备树/工具引脚映射速查表：GPIO 输入输出与上下拉（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））"
description: "Linux pinmux/设备树/工具引脚映射速查表：GPIO 输入输出与上下拉；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/linux-tools"
  - "topic/gpio"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "linux-tools"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具引脚映射速查表：GPIO 输入输出与上下拉（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 表型/平台组：引脚映射（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（GPIO 输入输出与上下拉）**：Linux pinmux/设备树/工具适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；ARM/ARM64/RISC-V Linux 开发板通用；GPIO 编号换算依赖 SoC 与驱动（如 Rockchip bank×32+port×8+pin），务必 `gpioinfo` 查验；Linux GPIO 经由 gpiochip 字符设备 `/dev/gpiochipN` 访问。本篇聚焦「GPIO 输入输出与上下拉」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **GPIO 输入输出与上下拉｜复用与方向设置机制**：/dev/gpiochipN（字符设备）、gpioinfo 显示 line offset/name/direction/consumer 决定引脚方向与复用；gpioset 进程退出会释放 line（除非 `--mode=wait`/`--mode=time`）；权限需用户属于 `gpio` 组或 root/udev 规则。本篇焦点资源为 DT gpio-keys/gpio-leds 节点，需与 /sys/kernel/debug/pinctrl 一并复核是否共享同一端口/定时器/中断组。
3. **GPIO 输入输出与上下拉 / 中断/定时器/PWM 引脚**：epoll 监听 gpio fd；定时器资源：硬件 PWM 经由 `/sys/class/pwm/pwmchipN/pwmX` 设置 period/duty_cycle/enable（单位 ns）；PWM 资源：硬件 PWM 通道有限，须 pinmux。常用向量/通道参考 I2C/SPI/UART 中断、timerfd（用户态定时），输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · GPIO 输入输出与上下拉**：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；重点引脚（含复位/启动相关）/proc/interrupts、/dev/watchdog；上电默认电平、strapping/BOOT 与外部上下拉冲突是「GPIO 输入输出与上下拉」的首要排查项。
5. **GPIO 电气与驱动能力（GPIO 输入输出与上下拉）**：设置前排查 DT gpio-keys/gpio-leds 节点的输入阈值/输出电流/上下拉设置；`gpioinfo` 的 consumer 列可查占用者；libgpiod 2.x 与 1.x 命令语法不同：2.x 用 `-c gpiochip0 17=1` / `gpioset -c gpiochip0 17=1`，1.x 为 `gpioset gpiochip0 17=1`；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **GPIO 输入输出与上下拉｜调试、烧录与启动复用**：调试/烧录接口条件见 fdtdump board.dtb；RTC /dev/rtc0（wakealarm） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前查明 Linux 6.6 LTS 的目标设置。
7. **GPIO 输入输出与上下拉 / 焦点引脚/资源细查**：DT gpio-keys/gpio-leds 节点 —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 /sys/kernel/debug/pinctrl 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · GPIO 输入输出与上下拉**：旋转编码器 EC11（两路 GPIO + gpiomon 双向事件）、PWM 调光 LED（pwmchip sysfs）、舵机 SG90（50 Hz 硬件 PWM，外接 5V 共地） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电设计电平与限流。
9. **低功耗与定时引脚约束（GPIO 输入输出与上下拉）**：测量功耗用外接电流表/USB 功率计，注意调试串口/网口耗电；低功耗唤醒引脚需来自 /sys/power/state 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **GPIO 输入输出与上下拉｜封装/板卡/版本差异**：同系列不同封装或板卡（Raspberry Pi pinctrl/raspi-utils、Device Tree Compiler（dtc 1.7.x））可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉复核，丝印编号不等于芯片物理引脚号。
11. **GPIO 输入输出与上下拉 / 迁移与原理图复用查验**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **核验与来源 · GPIO 输入输出与上下拉**：核验日期 2026-12-16；依据 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试依据。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（GPIO 输入输出与上下拉） | DT interrupt-parent/interrupts | 焦点 DT gpio-keys/gpio-leds 节点 | 按本表 Pin Definitions 比对复用/电平；I2C/SPI/UART 中断（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） |
| PWM/定时器输出（GPIO 输入输出与上下拉） | /sys/kernel/debug/pinctrl | 焦点 DT gpio-keys/gpio-leds 节点 | 按本表 Pin Definitions 复核复用/电平；/dev/watchdog（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） |
| 复用通信（GPIO 输入输出与上下拉） | /proc/interrupts | 焦点 DT gpio-keys/gpio-leds 节点 | 按本篇 Pin Definitions 复核复用/电平；pinctrl 中断调试（/proc/interrupts）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） |
| 电源/复位（GPIO 输入输出与上下拉） | /dev/watchdog | 焦点 DT gpio-keys/gpio-leds 节点 | 按本篇 Pin Definitions 复核复用/电平；调试串口 /dev/ttyS0 或 /dev/ttyAMA0（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） |
| 模拟/调试或扩展（GPIO 输入输出与上下拉） | RTC /dev/rtc0（wakealarm） | 焦点 DT gpio-keys/gpio-leds 节点 | 按本表 Pin Definitions 查验复用/电平；DT gpio-keys 中断（IRQ_TYPE_EDGE_FALLING/RISING/BOTH）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 · libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） ·  | 主题: GPIO 输入输出与上下拉
# 焦点: DT gpio-keys/gpio-leds 节点 | 工具版本: libgpiod 2.x / Linux 6.6+
fdtdump board.dtb
cat /proc/interrupts
dmesg | grep -i gpio
dmesg | tail -n 20
```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））的「GPIO 输入输出与上下拉」时，把 DT gpio-keys/gpio-leds 节点作为入口、/sys/kernel/debug/pinctrl 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- pwm export 写 EINVAL（通道未在 DT 启用或 duty>period）。
- pwmchip 编号与文档不一致（按当前内核/DT 重新查明）。
- watchdog 默认开启导致系统重启（需喂狗或禁用）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 DT gpio-keys/gpio-leds 节点的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「GPIO 输入输出与上下拉」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「GPIO 输入输出与上下拉」在 DT gpio-keys/gpio-leds 节点上搭建最小复验，记录 `gpiomon -c gpiochip0 17` 的输出，并比对 `/dev/gpiochipN（字符设备）` 的读回值。
- 任务 B：以 /sys/kernel/debug/pinctrl 作交叉查验，对照 `/dev/watchdog` 与 `epoll_wait 监听 GPIO fd` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）」边界场景，按本篇定位步骤排查并用 `ls /dev/gpiochip*` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: GPIO 输入输出与上下拉 | 焦点: DT gpio-keys/gpio-leds 节点
echo 0 > /sys/class/pwm/pwmchip0/export
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
echo 'verify  done'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：口径：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「GPIO 输入输出与上下拉」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-linux-tools-pinout-002.md)

---

**上一篇**：[Linux pinmux/设备树/工具外设/寄存器速查表：ADC/比较器触发与采样寄存器（Ra](./r02-linux-tools-periph-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具引脚映射速查表：中断引脚与边沿触发映射（Linux 6.](./r02-linux-tools-pinout-002.md)
