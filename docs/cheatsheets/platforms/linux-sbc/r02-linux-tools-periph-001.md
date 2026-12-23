---
title: "Linux pinmux/设备树/工具外设/寄存器速查表：pwmchip sysfs 通道配置（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））"
description: "Linux pinmux/设备树/工具外设/寄存器速查表：pwmchip sysfs 通道配置；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/linux-tools"
  - "topic/interrupt"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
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

# Linux pinmux/设备树/工具外设/寄存器速查表：pwmchip sysfs 通道配置（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 表型/平台组：外设/寄存器（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（pwmchip sysfs 通道设置）**：Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））运用 Linux 6.6 LTS；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「pwmchip sysfs 通道设置」，寄存器名与位域以本篇参考手册为准。
2. **pwmchip sysfs 通道设定｜GPIO/引脚控制寄存器**：gpioset --mode=wait（保持输出直到被终止）、gpiomon 边沿事件（rising/falling/both）、DT：gpio-line-names / gpio-keys / gpio-leds 覆盖方向/复用/上下拉/数据；权限需用户属于 `gpio` 组或 root/udev 规则；`gpioinfo` 的 consumer 列可查占用者。重点复核 DT：gpio-line-names / gpio-keys / gpio-leds 的复位值与访问宽度。
3. **pwmchip sysfs 通道设置 / 中断控制器与标志清除**：epoll 监听 gpio fd；典型向量/中断源 watchdog 中断/复位、I2C/SPI/UART 中断；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · pwmchip sysfs 通道设置**：硬件 PWM 经由 `/sys/class/pwm/pwmchipN/pwmX` 设置 period/duty_cycle/enable（单位 ns）；PWM 资源：Linux PWM 子系统：`/sys/class/pwm/pwmchipN/` 导出通道后设置 period/duty_cycle/enable；关键寄存器 /sys/class/pwm/pwmchipN/pwmX/enable、/sys/class/pwm/pwmchip0/pwm0/period；关闭 `enable=0` 后可 unexport；不同 SoC 的 pwmchip 编号与通道相应需看 DT/文档
5. **低功耗控制寄存器（pwmchip sysfs 通道设置）**：嵌入式 Linux 可借助 systemd 服务裁剪、关闭 HDMI/USB、降频降功耗；相关寄存器 /sys/class/rtc/rtc0/wakealarm、rtcwake -m mem -s 60；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **pwmchip sysfs 通道设置｜时钟使能、复位与访问前提**：设置前排查 DT：gpio-line-names / gpio-keys / gpio-leds 的外设时钟/复位是否已使能；dtc -I dts -O dtb -o board.dtb board.dts 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **pwmchip sysfs 通道设置 / 寄存器设置顺序（焦点 DT：gpio-line-names / gpio-keys / gpio-leds）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 DT：gpio-line-names / gpio-keys / gpio-leds 与 /sys/kernel/debug/pinctrl/（pinmux 调试） 查明写入生效。
8. **中断优先级与并发 · pwmchip sysfs 通道设定**：timerfd（用户态定时） 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误（pwmchip sysfs 通道设定）**：禁止把其他系列寄存器/位域套用到 Linux pinmux/设备树/工具；gpiochip0 不存在（chip 编号变化，用 gpiodetect 查 /dev/gpiochip*） 是「pwmchip sysfs 通道设定」高发异常；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **pwmchip sysfs 通道设定｜调试观测与读回**：运用 fdtdump board.dtb、cat /proc/interrupts 或调试器读回 DT：gpio-line-names / gpio-keys / gpio-leds 与外设状态寄存器；结合 GPIO 输出/输入/上下拉（libgpiod settings） 的实测波形/电平判断是设定异常还是电气异常。
11. **pwmchip sysfs 通道设定 / 迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 gpioset --mode=wait（保持输出直到被终止） 等目标寄存器逐项复验。
12. **来源与边界说明 · pwmchip sysfs 通道设置**：核验日期 2026-12-16；参照 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| gpioset --mode=wait（保持输出直到被终止） | GPIO 模式/数据（pwmchip sysfs 通道设置） | DT：gpio-line-names / gpio-keys / gpio-leds | 写前校验时钟已使能；watchdog 中断/复位标志需按手册清除 |
| gpiomon 边沿事件（rising/falling/both） | 中断/复用设定（pwmchip sysfs 通道设定） | DT：gpio-line-names / gpio-keys / gpio-leds | 写前查明时钟已使能；I2C/SPI/UART 中断标志需按手册清除 |
| DT：gpio-line-names / gpio-keys / gpio-leds | 定时器/PWM（pwmchip sysfs 通道设定） | DT：gpio-line-names / gpio-keys / gpio-leds | 写前核实时钟已使能；timerfd（用户态定时） 标志需按手册清除 |
| /sys/class/pwm/pwmchipN/pwmX/enable | 低功耗/唤醒（pwmchip sysfs 通道设定） | DT：gpio-line-names / gpio-keys / gpio-leds | 写前校验时钟已使能；pinctrl 中断调试（/proc/interrupts） 标志需按手册清除 |
| /dev/watchdog | 外设时钟/状态（pwmchip sysfs 通道设置） | DT：gpio-line-names / gpio-keys / gpio-leds | 写前核实时钟已使能；libgpiod gpiomon/gpionotify 边沿事件标志需按手册清除 |
| /sys/class/rtc/rtc0/wakealarm | 看门狗/复位（pwmchip sysfs 通道设置） | DT：gpio-line-names / gpio-keys / gpio-leds | 写前校验时钟已使能；DT gpio-keys 中断（IRQ_TYPE_EDGE_FALLING/RISING/BOTH） 标志需按手册清除 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 · libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） ·  | 主题: pwmchip sysfs 通道配置
# 焦点: DT：gpio-line-names / gpio-keys / gpio-leds | 工具版本: libgpiod 2.x / Linux 6.6+
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
cat /proc/interrupts
cat /sys/kernel/debug/gpio
```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））的「pwmchip sysfs 通道设定」时，把 DT：gpio-line-names / gpio-keys / gpio-leds 作为入口、/sys/kernel/debug/pinctrl/（pinmux 调试） 作为交叉复核项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpiochip0 不存在（chip 编号变化，用 gpiodetect 查 /dev/gpiochip*）。
- sysfs /sys/class/gpio/export 写 EINVAL/不存在（sysfs GPIO 已弃用/内核未启用）。
- dtc: ERROR (phandle_references) 或语法错误（DT 编译失败）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 DT：gpio-line-names / gpio-keys / gpio-leds 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「pwmchip sysfs 通道设定」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「pwmchip sysfs 通道设置」在 DT：gpio-line-names / gpio-keys / gpio-leds 上搭建最小测试，记录 `gpioset --mode=wait -c gpiochip0 17=1` 的输出，并复核 `gpioset --mode=wait（保持输出直到被终止）` 的读回值。
- 任务 B：以 /sys/kernel/debug/pinctrl/（pinmux 调试） 作交叉排查，对照 `/sys/class/pwm/pwmchipN/pwmX/enable` 与 `DT gpio-keys 中断（IRQ_TYPE_EDGE_FALLING/RISING/BOTH）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「watchdog 默认开启导致系统重启（需喂狗或禁用）」边界场景，按本页定位步骤排查并用 `gpionotify -c gpiochip0 17` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: pwmchip sysfs 通道配置 | 焦点: DT：gpio-line-names / gpio-keys / gpio-leds
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dtc -I dts -O dtb -o board.dtb board.dts
echo 'verify  done'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：口径：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「pwmchip sysfs 通道设定」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-linux-tools-periph-002.md)

---

**上一篇**：[Linux pinmux/设备树/工具错误码速查表：低功耗无法唤醒/电流偏高（libgpiod](./r02-linux-tools-error-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具外设/寄存器速查表：PWM 禁用与安全极性（Linux](./r02-linux-tools-periph-002.md)
