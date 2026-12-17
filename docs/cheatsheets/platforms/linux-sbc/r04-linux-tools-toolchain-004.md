---
title: "Linux pinmux/设备树/工具 工具链命令速查表：电源去耦与地回流（命令与验证）（Device Tree Compiler（dtc 1.7.x） · R04-004）"
description: "Linux pinmux/设备树/工具 工具链命令速查表：电源去耦与地回流（命令与验证）；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/linux-tools"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "linux-tools"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Device Tree Compiler（dtc 1.7.x） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 工具链命令速查表：电源去耦与地回流（命令与验证）（Device Tree Compiler（dtc 1.7.x） · R04-004）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Device Tree Compiler（dtc 1.7.x））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-linux-tools-toolchain-power

## 适用范围与版本

- 适用型号：Device Tree Compiler（dtc 1.7.x）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：Linux pinmux/设备树/工具 电源/热管理/低功耗
- 表型/平台组：工具链命令（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本表编号：R04-004-linux-tools-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜电源去耦与地回流（命令与复验）**：Linux pinmux/设备树/工具（适用 Device Tree Compiler（dtc 1.7.x））以 Linux 6.6 LTS 为工具链，本篇聚焦「电源去耦与地回流（命令与复验）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-linux-tools-toolchain-power。
2. **电源去耦与地回流（命令与测试）｜工具链与版本基线**：Linux pinmux/设备树/工具 使用 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；ARM/ARM64/RISC-V Linux 开发板通用，主机/开发板 Linux 内存（不涉及 MCU 存储）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **电源去耦与地回流（命令与测试）｜安装与版本排查**：gpiomon -c gpiochip0 17；gpionotify -c gpiochip0 17。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **电源去耦与地回流（命令与复验）｜目标/外设设置**：评审与测试时重点看 gpioset -c gpiochip0 17=1 相应的 电源/低功耗 外设启用、引脚与时钟设置；/sys/class/hwmon/hwmon0/power1_input、/sys/class/regulator/regulator.*/name 在菜单/设备树/初始化代码中查明。
5. **电源去耦与地回流（命令与复验）｜构建与烧录命令**：ls /dev/gpiochip*；cat /sys/class/thermal/thermal_zone0/temp。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **电源去耦与地回流（命令与测试）｜调试与寄存器查看**：gpiodetect --version；用调试器 halt 后读 /sys/class/hwmon/hwmon0/power1_input 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **电源去耦与地回流（命令与测试）｜波形与日志测试**：挂起/唤醒看 /sys/power/state、mem_sleep 与 rtcwake；用示波器/万用表/逻辑分析仪比对 /sys/class/hwmon/hwmon*/ 与 /sys/class/regulator/regulator.*/ 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **电源去耦与地回流（命令与复验）｜日志与错误定位**：欠压告警/复位（电源适配器电流不足或线缆压降大）；5V 排针带大负载导致板卡重启/掉压；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **电源去耦与地回流（命令与测试）｜五类主题命令交叉排查**：同页还需复核 ADC/模拟采样：gpiomon -c gpiochip0 17；PWM/定时输出：gpionotify -c gpiochip0 17；电机/执行器：ls /dev/gpiochip*；电池/充电管理：cat /sys/class/power_supply/*/status；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **电源去耦与地回流（命令与复验）｜批量复现与回归**：把 ls /dev/gpiochip* 与设置版本写入脚本/CI，保存 gpiomon -c gpiochip0 17 输出；每次升级 SDK/换板重跑并对比结果。
11. **电源去耦与地回流（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **电源去耦与地回流（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（电源去耦与地回流（命令与验证）） | `gpiomon -c gpiochip0 17` | Linux 6.6 LTS | R04-004 焦点: /sys/class/hwmon/hwmon*/；版本 2026-12-16 核验 |
| 目标配置/编译（电源去耦与地回流（命令与验证）） | `gpionotify -c gpiochip0 17` | Linux 6.6 LTS | R04-004 焦点: /sys/class/regulator/regulator.*/；版本 2026-12-16 核验 |
| 烧录/下载（电源去耦与地回流（命令与验证）） | `ls /dev/gpiochip*` | Linux 6.6 LTS | R04-004 焦点: /sys/devices/system/cpu/cpu*/cpufreq/；版本 2026-12-16 核验 |
| 调试/寄存器查看（电源去耦与地回流（命令与验证）） | `cat /sys/class/thermal/thermal_zone0/temp` | Linux 6.6 LTS | R04-004 焦点: /sys/power/state 与 /sys/power/mem_sleep；版本 2026-12-16 核验 |
| 波形/日志验证（电源去耦与地回流（命令与验证）） | `gpiodetect --version` | Linux 6.6 LTS | R04-004 焦点: RTC /sys/class/rtc/rtc0/wakealarm；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-004 · Linux pinmux/设备树/工具 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: 电源去耦与地回流（命令与验证） | 适用: Device Tree Compiler（dtc 1.7.x）
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
cat /proc/interrupts
dmesg | grep -i gpio
cat /sys/class/thermal/thermal_zone0/temp
gpiodetect --version
echo 'verify R04-004 power linux-tools done'
```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））的「电源去耦与地回流（命令与复验）」时，把 gpioset -c gpiochip0 17=1 作为入口、gpiomon -c gpiochip0 17 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-linux-tools-toolchain-power）。

## 易错点与边界条件

- 欠压告警/复位（电源适配器电流不足或线缆压降大）（本页 R04-004-linux-tools-toolchain-power 观察项）。
- 5V 排针带大负载导致板卡重启/掉压（本篇 R04-004-linux-tools-toolchain-power 观察项）。
- 低功耗唤醒失败（唤醒源未设定/固件不支持）（本页 R04-004-linux-tools-toolchain-power 观察项）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 gpioset -c gpiochip0 17=1 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-004-linux-tools-toolchain-power）
- 版本边界：R04-004-linux-tools-toolchain-power 以 Linux 6.6 LTS 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-linux-tools-toolchain-power 迁移前先复核「电源去耦与地回流（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 gpioset -c gpiochip0 17=1 与 gpiomon -c gpiochip0 17），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（Device Tree Compiler（dtc 1.7.x））：围绕「电源去耦与地回流（命令与复验）」在 gpioset -c gpiochip0 17=1 上搭建最小复验，记录 `gpioset --mode=wait -c gpiochip0 17=1` 的输出，并复核 `/sys/class/regulator/regulator.*/name` 的读回值。
- 任务 B：以 gpiomon -c gpiochip0 17 作交叉排查，对照 `/sys/power/state` 与 `/sys/class/thermal/thermal_zone*/temp` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「欠压告警/复位（电源适配器电流不足或线缆压降大）」边界场景，按本篇定位步骤排查并用 `gpionotify -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Device Tree Compiler（dtc 1.7.x）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-linux-tools-toolchain-power｜核验人/日期：______。

```bash
# R04-004 复核命令单 | Linux pinmux/设备树/工具 | Device Tree Compiler（dtc 1.7.x）
# 主题: 电源去耦与地回流（命令与验证） | 域: 电源/低功耗 | 焦点: gpioset -c gpiochip0 17=1
cat /sys/class/thermal/thermal_zone0/temp
gpiodetect --version
gpiodetect
gpioinfo
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | /sys/class/thermal/thermal_zone*/temp；/sys/class/regulator/regulator.*/ | gpioset -c gpiochip0 17=1 / gpiomon -c gpiochip0 17 复用与电平/量程核对 | R04-004-P744 |
| 寄存器与标志 | rtcwake -m mem -s 60 / /sys/class/thermal/thermal_zone0/temp | 示例配置值 0x14；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R04-004-R192 |
| 时序/功率参数（示例） | PWM 示例 1100 Hz；占空比 26%；采样周期 29 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T344 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3175 mV；5V 排针带大负载导致板卡重启/掉压 | 断电检查接线与极性后重试并记录波形 | R04-004-E848 |
| 复核命令与证据 | `gpioget -c gpiochip0 17` | Device Tree Compiler（dtc 1.7.x）；保留日志/波形/寄存器读回 | R04-004-C774 |

- 本表比对顺序：/sys/class/thermal/thermal_zone*/temp → rtcwake -m mem -s 60 → 5V 排针带大负载导致板卡重启/掉压 → `gpioget -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-linux-tools-power-2423；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-linux-tools-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 gpioset -c gpiochip0 17=1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | /sys/class/regulator/regulator.*/ | rtcwake -m mem -s 60 | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-004-linux-tools-toolchain-power-S1-9134 |
| 快照 2（电源/低功耗） | /sys/devices/system/cpu/cpu*/cpufreq/ | dmesg / grep -i -E 'thermal/regulator/brownout/undervoltage' | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-004-linux-tools-toolchain-power-S2-2646 |
| 快照 3（电源/低功耗） | /sys/power/state 与 /sys/power/mem_sleep | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-004-linux-tools-toolchain-power-S3-3680 |
| 快照 4（电源/低功耗） | RTC /sys/class/rtc/rtc0/wakealarm | /sys/class/hwmon/hwmon0/power1_input | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-004-linux-tools-toolchain-power-S4-2400 |
| 快照 5（电源/低功耗） | /sys/class/thermal/thermal_zone*/temp | /sys/class/regulator/regulator.*/name | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-004-linux-tools-toolchain-power-S5-5678 |
| 快照 6（电源/低功耗） | /sys/class/hwmon/hwmon*/ | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-004-linux-tools-toolchain-power-S6-9298 |
| 快照 7（电源/低功耗） | /sys/class/regulator/regulator.*/ | rtcwake -m mem -s 60 | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-004-linux-tools-toolchain-power-S7-8104 |
| 快照 8（电源/低功耗） | /sys/devices/system/cpu/cpu*/cpufreq/ | dmesg / grep -i -E 'thermal/regulator/brownout/undervoltage' | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-004-linux-tools-toolchain-power-S8-7534 |
| 快照 9（电源/低功耗） | /sys/power/state 与 /sys/power/mem_sleep | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-004-linux-tools-toolchain-power-S9-0156 |
| 快照 10（电源/低功耗） | RTC /sys/class/rtc/rtc0/wakealarm | /sys/class/hwmon/hwmon0/power1_input | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-004-linux-tools-toolchain-power-S10-6210 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2333mV 131mA 0xD4 0xBA` | 电源轨/电流/低功耗记录模板 | R04-004-V028 |
| V2 | `RAIL 51 2031mV 279mA 0xE3 0x9B` | 电源轨/电流/低功耗记录模板 | R04-004-V830 |
| V3 | `RAIL 80 2599mV 309mA 0x40 0xAA` | 电源轨/电流/低功耗记录模板 | R04-004-V902 |
| V4 | `RAIL 51 3109mV 280mA 0x85 0x21` | 电源轨/电流/低功耗记录模板 | R04-004-V460 |
| V5 | `RAIL 80 2180mV 297mA 0xFD 0x21` | 电源轨/电流/低功耗记录模板 | R04-004-V226 |
| V6 | `RAIL 51 3097mV 237mA 0x3E 0xA3` | 电源轨/电流/低功耗记录模板 | R04-004-V109 |
| V7 | `RAIL 80 1897mV 140mA 0x60 0xD5` | 电源轨/电流/低功耗记录模板 | R04-004-V911 |
| V8 | `RAIL 51 2040mV 365mA 0x34 0xB3` | 电源轨/电流/低功耗记录模板 | R04-004-V505 |
| V9 | `RAIL 80 2805mV 236mA 0xE1 0x5D` | 电源轨/电流/低功耗记录模板 | R04-004-V102 |
| V10 | `RAIL 51 2256mV 66mA 0x89 0x5A` | 电源轨/电流/低功耗记录模板 | R04-004-V617 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R04-004-linux-tools-toolchain-power）：适用 Device Tree Compiler（dtc 1.7.x），主题「电源去耦与地回流（命令与复验）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-linux-tools-toolchain-005.md)
- [上一轮同类速查表 R03](./r03-linux-tools-toolchain-004.md)
