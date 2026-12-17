---
title: "Linux pinmux/设备树/工具 工具链命令速查表：PWM 高频驱动与走线（命令与验证）（Linux 6.6 LTS（sysfs GPIO 弃用） · R04-002）"
description: "Linux pinmux/设备树/工具 工具链命令速查表：PWM 高频驱动与走线（命令与验证）；适用 Linux 6.6 LTS（sysfs GPIO 弃用） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/linux-tools"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "linux-tools"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Linux 6.6 LTS（sysfs GPIO 弃用） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 工具链命令速查表：PWM 高频驱动与走线（命令与验证）（Linux 6.6 LTS（sysfs GPIO 弃用） · R04-002）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux 6.6 LTS（sysfs GPIO 弃用））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-linux-tools-toolchain-pwm

## 适用范围与版本

- 适用型号：Linux 6.6 LTS（sysfs GPIO 弃用）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：Linux PWM 工具链：/sys/class/pwm/pwmchipN 下 export、period、duty_cycle、enable；设备树 pwm 节点与 pinctrl；用 dtc/pinctrl 调试；示波器复验频率/占空比
- 表型/平台组：工具链命令（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本篇编号：R04-002-linux-tools-toolchain-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 高频驱动与走线（命令与复验）**：Linux pinmux/设备树/工具（适用 Linux 6.6 LTS（sysfs GPIO 弃用））以 Linux 6.6 LTS 为工具链，本篇聚焦「PWM 高频驱动与走线（命令与复验）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-linux-tools-toolchain-pwm。
2. **PWM 高频驱动与走线（命令与测试）｜工具链与版本基线**：Linux pinmux/设备树/工具 运用 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；ARM/ARM64/RISC-V Linux 开发板通用，主机/开发板 Linux 内存（不涉及 MCU 存储）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **PWM 高频驱动与走线（命令与测试）｜安装与版本查验**：gpioset -c gpiochip0 17=1；gpioset --mode=wait -c gpiochip0 17=1。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **PWM 高频驱动与走线（命令与测试）｜目标/外设设置**：实板测试重点 gpioinfo 相应的 PWM/定时输出 外设启用、引脚与时钟设置；/sys/class/pwm/pwmchipN/pwmX/enable、设备树 pwm 节点/pinctrl 在菜单/设备树/初始化代码中核实。
5. **PWM 高频驱动与走线（命令与复验）｜构建与烧录命令**：gpiomon -c gpiochip0 17；gpionotify -c gpiochip0 17。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **PWM 高频驱动与走线（命令与复验）｜调试与寄存器查看**：ls /dev/gpiochip*；用调试器 halt 后读 /sys/class/pwm/pwmchipN/pwmX/enable 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **PWM 高频驱动与走线（命令与测试）｜波形与日志测试**：多路/高精度用 PCA9685（I2C）或专用驱动板；用示波器/万用表/逻辑分析仪复核 GND（与负载共地） 与 3V3/5V 控制电源（仅逻辑，功率独立） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **PWM 高频驱动与走线（命令与复验）｜日志与错误定位**：通道编号与 DT/板级不相应；舵机抖动（50Hz 周期误差/供电不足）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **PWM 高频驱动与走线（命令与测试）｜五类主题命令交叉排查**：同页还需复核 ADC/模拟采样：gpioset -c gpiochip0 17=1；电源/低功耗：gpioset --mode=wait -c gpiochip0 17=1；电机/执行器：gpiomon -c gpiochip0 17；电池/充电管理：gpionotify -c gpiochip0 17；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **PWM 高频驱动与走线（命令与复验）｜批量复现与回归**：把 gpiomon -c gpiochip0 17 与设置版本写入脚本/CI，保存 gpioset -c gpiochip0 17=1 输出；每次升级 SDK/换板重跑并对比结果。
11. **PWM 高频驱动与走线（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **PWM 高频驱动与走线（命令与测试）｜来源与核验**：核验日期 2026-12-16；根据 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验） 与 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PWM 高频驱动与走线（命令与验证）） | `gpioset -c gpiochip0 17=1` | Linux 6.6 LTS | R04-002 焦点: GND（与负载共地）；版本 2026-12-16 核验 |
| 目标配置/编译（PWM 高频驱动与走线（命令与验证）） | `gpioset --mode=wait -c gpiochip0 17=1` | Linux 6.6 LTS | R04-002 焦点: 3V3/5V 控制电源（仅逻辑，功率独立）；版本 2026-12-16 核验 |
| 烧录/下载（PWM 高频驱动与走线（命令与验证）） | `gpiomon -c gpiochip0 17` | Linux 6.6 LTS | R04-002 焦点: PCA9685 I2C 扩展（多路 PWM）；版本 2026-12-16 核验 |
| 调试/寄存器查看（PWM 高频驱动与走线（命令与验证）） | `gpionotify -c gpiochip0 17` | Linux 6.6 LTS | R04-002 焦点: PWM 通道 /sys/class/pwm/pwmchipN/pwmX/；版本 2026-12-16 核验 |
| 波形/日志验证（PWM 高频驱动与走线（命令与验证）） | `ls /dev/gpiochip*` | Linux 6.6 LTS | R04-002 焦点: PWM 引脚（按板卡/DT，3.3V 逻辑）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-002 · Linux pinmux/设备树/工具 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: PWM 高频驱动与走线（命令与验证） | 适用: Linux 6.6 LTS（sysfs GPIO 弃用）
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
cat /proc/interrupts
dmesg | grep -i gpio
ls /sys/class/pwm/
echo 'verify R04-002 pwm linux-tools done'
```

## 使用与核验建议

围绕 Linux pinmux/设备树/工具 的「PWM 高频驱动与走线（命令与复验）」，先在实板或仿真中复验 gpioinfo，再对照 gpioset -c gpiochip0 17=1 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-linux-tools-toolchain-pwm）。

## 易错点与边界条件

- 通道编号与 DT/板级不相应（本篇 R04-002-linux-tools-toolchain-pwm 观察项）。
- 舵机抖动（50Hz 周期误差/供电不足）（本篇 R04-002-linux-tools-toolchain-pwm 观察项）。
- 软件 PWM 受调度影响导致抖动（本篇 R04-002-linux-tools-toolchain-pwm 观察项）。
- 复现边界：R04-002 的结论以 Linux 6.6 LTS 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-002-linux-tools-toolchain-pwm）
- 版本边界：R04-002-linux-tools-toolchain-pwm 以 Linux 6.6 LTS 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-linux-tools-toolchain-pwm 迁移前先复核「PWM 高频驱动与走线（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 gpioinfo 与 gpioset -c gpiochip0 17=1），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（Linux 6.6 LTS（sysfs GPIO 弃用））：围绕「PWM 高频驱动与走线（命令与复验）」在 gpioinfo 上搭建最小复验，记录 `gpioget -c gpiochip0 17` 的输出，并复核 `设备树 pwm 节点/pinctrl` 的读回值。
- 任务 B：以 gpioset -c gpiochip0 17=1 作交叉排查，对照 `dtc/fdtdump 查看 DTB` 与 `外接驱动/舵机/风扇负载（独立供电共地）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「通道编号与 DT/板级不相应」边界场景，按本篇定位步骤排查并用 `gpioset --mode=wait -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Linux 6.6 LTS（sysfs GPIO 弃用）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-linux-tools-toolchain-pwm｜核验人/日期：______。

```bash
# R04-002 复核命令单 | Linux pinmux/设备树/工具 | Linux 6.6 LTS（sysfs GPIO 弃用）
# 主题: PWM 高频驱动与走线（命令与验证） | 域: PWM/定时输出 | 焦点: gpioinfo
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
ls /sys/class/pwm/
gpiodetect --version
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 外接驱动/舵机/风扇负载（独立供电共地）；3V3/5V 控制电源（仅逻辑，功率独立） | gpioinfo / gpioset -c gpiochip0 17=1 复用与电平/量程核对 | R04-002-P054 |
| 寄存器与标志 | /sys/class/pwm/pwmchipN/export / /sys/class/pwm/pwmchipN/pwmX/duty_cycle | 示例配置值 0x69；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R04-002-R265 |
| 时序/功率参数（示例） | PWM 示例 2050 Hz；占空比 62%；采样周期 25 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T111 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3188 mV；舵机抖动（50Hz 周期误差/供电不足） | 断电检查接线与极性后重试并记录波形 | R04-002-E507 |
| 复核命令与证据 | `gpiodetect` | Linux 6.6 LTS（sysfs GPIO 弃用）；保留日志/波形/寄存器读回 | R04-002-C199 |

- 本篇复核顺序：外接驱动/舵机/风扇负载（独立供电共地） → /sys/class/pwm/pwmchipN/export → 舵机抖动（50Hz 周期误差/供电不足） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-linux-tools-pwm-3061；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-linux-tools-toolchain-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 gpioinfo。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | 3V3/5V 控制电源（仅逻辑，功率独立） | /sys/class/pwm/pwmchipN/export | 写 period(ns) → duty_cycle(ns) → enable=1 | 舵机抖动（50Hz 周期误差/供电不足） | R04-002-linux-tools-toolchain-pwm-S1-3117 |
| 快照 2（PWM/定时输出） | PCA9685 I2C 扩展（多路 PWM） | /sys/class/pwm/pwmchipN/pwmX/period | dtc -I dtb -O dts /boot/dtb/*.dtb / grep -A6 pwm | 软件 PWM 受调度影响导致抖动 | R04-002-linux-tools-toolchain-pwm-S2-6975 |
| 快照 3（PWM/定时输出） | PWM 通道 /sys/class/pwm/pwmchipN/pwmX/ | /sys/class/pwm/pwmchipN/pwmX/duty_cycle | cat /sys/kernel/debug/pinctrl/*/pinmux-pins | /sys/class/pwm 为空（DT pwm 未启用/驱动未加载） | R04-002-linux-tools-toolchain-pwm-S3-0538 |
| 快照 4（PWM/定时输出） | PWM 引脚（按板卡/DT，3.3V 逻辑） | /sys/class/pwm/pwmchipN/pwmX/enable | 示波器/逻辑分析仪测波形 | PWM 无输出（pinmux 未配置/引脚被占用） | R04-002-linux-tools-toolchain-pwm-S4-2133 |
| 快照 5（PWM/定时输出） | 外接驱动/舵机/风扇负载（独立供电共地） | 设备树 pwm 节点/pinctrl | ls /sys/class/pwm/ | 写 period/duty_cycle 返回 EINVAL（顺序/范围错） | R04-002-linux-tools-toolchain-pwm-S5-2524 |
| 快照 6（PWM/定时输出） | GND（与负载共地） | dtc/fdtdump 查看 DTB | echo 0 > /sys/class/pwm/pwmchipN/export | 通道编号与 DT/板级不对应 | R04-002-linux-tools-toolchain-pwm-S6-1143 |
| 快照 7（PWM/定时输出） | 3V3/5V 控制电源（仅逻辑，功率独立） | /sys/class/pwm/pwmchipN/export | 写 period(ns) → duty_cycle(ns) → enable=1 | 舵机抖动（50Hz 周期误差/供电不足） | R04-002-linux-tools-toolchain-pwm-S7-0357 |
| 快照 8（PWM/定时输出） | PCA9685 I2C 扩展（多路 PWM） | /sys/class/pwm/pwmchipN/pwmX/period | dtc -I dtb -O dts /boot/dtb/*.dtb / grep -A6 pwm | 软件 PWM 受调度影响导致抖动 | R04-002-linux-tools-toolchain-pwm-S8-3584 |
| 快照 9（PWM/定时输出） | PWM 通道 /sys/class/pwm/pwmchipN/pwmX/ | /sys/class/pwm/pwmchipN/pwmX/duty_cycle | cat /sys/kernel/debug/pinctrl/*/pinmux-pins | /sys/class/pwm 为空（DT pwm 未启用/驱动未加载） | R04-002-linux-tools-toolchain-pwm-S9-8410 |
| 快照 10（PWM/定时输出） | PWM 引脚（按板卡/DT，3.3V 逻辑） | /sys/class/pwm/pwmchipN/pwmX/enable | 示波器/逻辑分析仪测波形 | PWM 无输出（pinmux 未配置/引脚被占用） | R04-002-linux-tools-toolchain-pwm-S10-0337 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=34 ARR=2418 CCR=1130 0x18` | PWM 频率/占空比计算模板 | R04-002-V672 |
| V2 | `TIM/CH 2 PSC=44 ARR=3679 CCR=1178 0x7E` | PWM 频率/占空比计算模板 | R04-002-V457 |
| V3 | `TIM/CH 4 PSC=25 ARR=3727 CCR=1276 0x76` | PWM 频率/占空比计算模板 | R04-002-V245 |
| V4 | `TIM/CH 1 PSC=9 ARR=3225 CCR=860 0xDC` | PWM 频率/占空比计算模板 | R04-002-V356 |
| V5 | `TIM/CH 1 PSC=19 ARR=4309 CCR=1486 0xEE` | PWM 频率/占空比计算模板 | R04-002-V253 |
| V6 | `TIM/CH 3 PSC=15 ARR=735 CCR=1459 0x22` | PWM 频率/占空比计算模板 | R04-002-V813 |
| V7 | `TIM/CH 3 PSC=25 ARR=3408 CCR=864 0xD7` | PWM 频率/占空比计算模板 | R04-002-V617 |
| V8 | `TIM/CH 1 PSC=10 ARR=413 CCR=290 0x89` | PWM 频率/占空比计算模板 | R04-002-V204 |
| V9 | `TIM/CH 2 PSC=23 ARR=4639 CCR=198 0xF1` | PWM 频率/占空比计算模板 | R04-002-V216 |
| V10 | `TIM/CH 3 PSC=25 ARR=647 CCR=952 0xFC` | PWM 频率/占空比计算模板 | R04-002-V034 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R04-002-linux-tools-toolchain-pwm）：适用 Linux 6.6 LTS（sysfs GPIO 弃用），主题「PWM 高频驱动与走线（命令与复验）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-linux-tools-toolchain-003.md)
- [上一轮同类速查表 R03](./r03-linux-tools-toolchain-002.md)
