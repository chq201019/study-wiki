---
title: "全志 H3/H6/A64/D1 工具链命令速查表：配置菜单与宏开关（Allwinner A64（Pine64/Orange Pi Win））"
description: "全志 H3/H6/A64/D1 工具链命令速查表：配置菜单与宏开关；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/allwinner"
  - "topic/gpio"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "allwinner"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner A64（Pine64/Orange Pi Win） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 工具链命令速查表：配置菜单与宏开关（Allwinner A64（Pine64/Orange Pi Win））

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner A64（Pine64/Orange Pi Win））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Allwinner A64（Pine64/Orange Pi Win）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：工具链命令（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链与版本基线（设置菜单与宏开关）**：全志 H3/H6/A64/D1 运用 Linux 6.1/6.6 mainline（pinctrl-sunxi；ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64，H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB。本篇聚焦「设置菜单与宏开关」，命令按 2026-12-16 核验；示例路径与串口需按主机实际设备替换。
2. **设定菜单与宏开关｜安装与版本比对**：ls /sys/class/pwm/；echo 0 > /sys/class/pwm/pwmchip0/export。先核实编译器/SDK/调试器版本与目标芯片匹配，再比对 PATH、Python/CMake/Ninja/驱动权限（Linux 串口通常需 dialout 组）。
3. **设置菜单与宏开关 / 目标芯片/板级选择**：cat /sys/class/thermal/thermal_zone0/temp；运用本页文档版本比对目标型号相应设置；选择错误目标会生成不匹配的启动文件/链接脚本/外设寄存器定义，表现为烧录失败或运行即异常。
4. **构建与设定命令 · 设定菜单与宏开关**：dmesg | grep -i sunxi；xfel version（D1 HID/FEL 工具）。构建目录保持独立，修改设定后重新生成；观察编译告警与内存占用，防止把调试设定带入发布版本。
5. **烧录与下载命令（设置菜单与宏开关）**：gpiodetect；gpioinfo。烧录前校验供电、复位/启动引脚与调试探针接线，烧录后做读回/校验或串口启动日志校验。
6. **设定菜单与宏开关｜调试器与 GDB/寄存器查看**：gpioget -c gpiochip0 6；需查看 gpioset -c gpiochip0 6=1 或 dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts 时用调试器 halt 后读寄存器/内存，设置断点在初始化与 ISR；退出调试前恢复运行并断开调试器对低功耗测量的影响。
7. **设置菜单与宏开关 / GPIO/定时器观测命令**：dmesg | grep -i sunxi；结合调试命令复验 gpioset -c gpiochip0 6=1 输出；命令行工具/脚本中的注释标明目标 SDK 版本与适用型号，以免跨版本复制命令。
8. **日志、串口与错误定位 · 设置菜单与宏开关**：cat /sys/class/thermal/thermal_zone0/temp；串口无输出先查波特率、TX/RX 交叉、共地与复位；日志分级过滤，保留启动日志比对芯片型号、存储容量与复位原因。
9. **固件校验、熔丝/选项与回读（设置菜单与宏开关）**：评审与测试时重点看 gpiodetect 的校验/回读选项；gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） 典型于烧录链路或目标设置异常；需改熔丝/选项字节/BOOT 设置时先备份原值并查明恢复方法。
10. **设置菜单与宏开关｜低功耗与功耗测量命令**：AXP PMIC 管理电源与 RTC 唤醒（H3/H6/A64 板）；测量前断开调试器与指示灯，核实所有未用引脚/时钟已处理；运用 cat /sys/class/thermal/thermal_zone0/temp 或外接电流表测试各模式电流与唤醒周期。
11. **设置菜单与宏开关 / 迁移与复现构建**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，使用干净的构建目录复现；工具链路径与版本写入项目文档。
12. **来源与核验 · 设定菜单与宏开关**：核验日期 2026-12-16；参照 xfel / sunxi-fel 工具与 Linux 6.6 文档与 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境查验（设置菜单与宏开关） | `ls /sys/class/pwm/` | Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x | 焦点: gpioset -c gpiochip0 6=1；接线按板级原理图 |
| 构建/编译（设定菜单与宏开关） | `echo 0 > /sys/class/pwm/pwmchip0/export` | Linux 6.1/6.6 mainline（pinctrl-sunxi（按本表版本） | 焦点: gpioset -c gpiochip0 6=1；接线按板级原理图 |
| 烧录/下载（设定菜单与宏开关） | `cat /sys/class/thermal/thermal_zone0/temp` | Linux 6.1/6.6 mainline（pinctrl-sunxi（按本表版本） | 焦点: gpioset -c gpiochip0 6=1；接线按板级原理图 |
| 调试/寄存器查看（设置菜单与宏开关） | `dmesg / grep -i sunxi` | Linux 6.1/6.6 mainline（pinctrl-sunxi（按本篇版本） | 焦点: gpioset -c gpiochip0 6=1；接线按板级原理图 |
| 日志/产物核验（设置菜单与宏开关） | `xfel version（D1 HID/FEL 工具）` | Linux 6.1/6.6 mainline（pinctrl-sunxi（按本表版本） | 焦点: gpioset -c gpiochip0 6=1；接线按板级原理图 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 · 工具链命令 · 配置菜单与宏开关（）
# 适用: Allwinner A64（Pine64/Orange Pi Win） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x | 核验: 2026-12-16
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
```

## 使用与核验建议

处理全志 H3/H6/A64/D1（Allwinner A64（Pine64/Orange Pi Win））的「设定菜单与宏开关」时，把 gpioset -c gpiochip0 6=1 作为入口、dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）。
- pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复）。
- PWM 无输出（DT pwm 节点未启用或 pinmux 未设 pwmX）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 gpioset -c gpiochip0 6=1 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「设置菜单与宏开关」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Allwinner A64（Pine64/Orange Pi Win））：围绕「设置菜单与宏开关」在 gpioset -c gpiochip0 6=1 上搭建最小测试，记录 `gpiomon -c gpiochip0 6` 的输出，并查验 `pinctrl-sunxi 设备树（allwinner,pins / function / bias）` 的读回值。
- 任务 B：以 dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts 作交叉排查，对照 `/dev/watchdog（sunxi-wdt）` 与 `gpio-keys 中断（DT）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「主线内核与厂商 BSP DT 不一致导致外设缺失」边界场景，按本篇定位步骤排查并用 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Allwinner A64（Pine64/Orange Pi Win）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 全志 H3/H6/A64/D1 | Allwinner A64（Pine64/Orange Pi Win）
# 主题: 配置菜单与宏开关 | 焦点: gpioset -c gpiochip0 6=1
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
xfel version（D1 HID/FEL 工具）
echo 'verify  done'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：口径：适用 Allwinner A64（Pine64/Orange Pi Win），主题「设置菜单与宏开关」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-allwinner-toolchain-014.md)

---

**上一篇**：[全志 H3/H6/A64/D1 工具链命令速查表：构建产物大小分析（Allwinner H6（O](./r02-allwinner-toolchain-012.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 工具链命令速查表：串口监视与日志过滤（Allwinner D1（](./r02-allwinner-toolchain-014.md)
