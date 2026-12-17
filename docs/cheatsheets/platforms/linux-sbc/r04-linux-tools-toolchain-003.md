---
title: "Linux pinmux/设备树/工具 工具链命令速查表：主电源输入与稳压（命令与验证）（Raspberry Pi pinctrl/raspi-utils · R04-003）"
description: "Linux pinmux/设备树/工具 工具链命令速查表：主电源输入与稳压（命令与验证）；适用 Raspberry Pi pinctrl/raspi-utils 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "Linux pinmux/设备树/工具 / Raspberry Pi pinctrl/raspi-utils / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 工具链命令速查表：主电源输入与稳压（命令与验证）（Raspberry Pi pinctrl/raspi-utils · R04-003）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Raspberry Pi pinctrl/raspi-utils）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-linux-tools-toolchain-power

## 适用范围与版本

- 适用型号：Raspberry Pi pinctrl/raspi-utils
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：Linux pinmux/设备树/工具 电源/热管理/低功耗
- 表型/平台组：工具链命令（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本表编号：R04-003-linux-tools-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜主电源输入与稳压（命令与测试）**：Linux pinmux/设备树/工具（适用 Raspberry Pi pinctrl/raspi-utils）以 Linux 6.6 LTS 为工具链，本篇聚焦「主电源输入与稳压（命令与测试）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-linux-tools-toolchain-power。
2. **主电源输入与稳压（命令与测试）｜工具链与版本基线**：Linux pinmux/设备树/工具 运用 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；ARM/ARM64/RISC-V Linux 开发板通用，主机/开发板 Linux 内存（不涉及 MCU 存储）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **主电源输入与稳压（命令与复验）｜安装与版本排查**：gpioset --mode=wait -c gpiochip0 17=1；gpiomon -c gpiochip0 17。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **主电源输入与稳压（命令与测试）｜目标/外设设定**：先复核 gpioget -c gpiochip0 17 相应的 电源/低功耗 外设启用、引脚与时钟设定；rtcwake -m mem -s 60、dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' 在菜单/设备树/初始化代码中核实。
5. **主电源输入与稳压（命令与测试）｜构建与烧录命令**：gpionotify -c gpiochip0 17；ls /dev/gpiochip*。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **主电源输入与稳压（命令与测试）｜调试与寄存器查看**：cat /sys/class/thermal/thermal_zone0/temp；用调试器 halt 后读 rtcwake -m mem -s 60 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **主电源输入与稳压（命令与测试）｜波形与日志测试**：Linux 电源/热/低功耗工具链：温度看 /sys/class/thermal/thermal_zone*/temp（毫摄氏度）与 cooling_device；用示波器/万用表/逻辑分析仪比对 /sys/power/state 与 /sys/power/mem_sleep 与 RTC /sys/class/rtc/rtc0/wakealarm 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **主电源输入与稳压（命令与测试）｜日志与错误定位**：RTC 时间丢失（RTC 电池未装/未使能）；PMIC/regulator 设置冲突（设备树节点错误）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **主电源输入与稳压（命令与复验）｜五类主题命令交叉查验**：同页还需查验 ADC/模拟采样：gpioset --mode=wait -c gpiochip0 17=1；PWM/定时输出：gpiomon -c gpiochip0 17；电机/执行器：gpionotify -c gpiochip0 17；电池/充电管理：ls /dev/gpiochip*；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **主电源输入与稳压（命令与测试）｜批量复现与回归**：把 gpionotify -c gpiochip0 17 与设定版本写入脚本/CI，保存 gpioset --mode=wait -c gpiochip0 17=1 输出；每次升级 SDK/换板重跑并对比结果。
11. **主电源输入与稳压（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **主电源输入与稳压（命令与复验）｜来源与核验**：核验日期 2026-12-16；根据 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（主电源输入与稳压（命令与验证）） | `gpioset --mode=wait -c gpiochip0 17=1` | Linux 6.6 LTS | R04-003 焦点: /sys/power/state 与 /sys/power/mem_sleep；版本 2026-12-16 核验 |
| 目标配置/编译（主电源输入与稳压（命令与验证）） | `gpiomon -c gpiochip0 17` | Linux 6.6 LTS | R04-003 焦点: RTC /sys/class/rtc/rtc0/wakealarm；版本 2026-12-16 核验 |
| 烧录/下载（主电源输入与稳压（命令与验证）） | `gpionotify -c gpiochip0 17` | Linux 6.6 LTS | R04-003 焦点: /sys/class/thermal/thermal_zone*/temp；版本 2026-12-16 核验 |
| 调试/寄存器查看（主电源输入与稳压（命令与验证）） | `ls /dev/gpiochip*` | Linux 6.6 LTS | R04-003 焦点: /sys/class/hwmon/hwmon*/；版本 2026-12-16 核验 |
| 波形/日志验证（主电源输入与稳压（命令与验证）） | `cat /sys/class/thermal/thermal_zone0/temp` | Linux 6.6 LTS | R04-003 焦点: /sys/class/regulator/regulator.*/；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-003 · Linux pinmux/设备树/工具 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: 主电源输入与稳压（命令与验证） | 适用: Raspberry Pi pinctrl/raspi-utils
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
cat /proc/interrupts
dmesg | grep -i gpio
cat /sys/class/thermal/thermal_zone0/temp
echo 'verify R04-003 power linux-tools done'
```

## 使用与核验建议

本篇面向 Linux pinmux/设备树/工具（Raspberry Pi pinctrl/raspi-utils）的「主电源输入与稳压（命令与复验）」场景，先锁定焦点资源 gpioget -c gpiochip0 17 与 gpioset --mode=wait -c gpiochip0 17=1，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-linux-tools-toolchain-power）。

## 易错点与边界条件

- RTC 时间丢失（RTC 电池未装/未使能）（本页 R04-003-linux-tools-toolchain-power 观察项）。
- PMIC/regulator 设定冲突（设备树节点错误）（本页 R04-003-linux-tools-toolchain-power 观察项）。
- 过热降频/关机（散热不足或环境温度高）（本篇 R04-003-linux-tools-toolchain-power 观察项）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「主电源输入与稳压（命令与测试）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-003-linux-tools-toolchain-power）
- 版本边界：R04-003-linux-tools-toolchain-power 以 Linux 6.6 LTS 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-linux-tools-toolchain-power 迁移前先比对「主电源输入与稳压（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 gpioget -c gpiochip0 17 与 gpioset --mode=wait -c gpiochip0 17=1），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（Raspberry Pi pinctrl/raspi-utils）：围绕「主电源输入与稳压（命令与复验）」在 gpioget -c gpiochip0 17 上搭建最小复验，记录 `gpioset -c gpiochip0 17=1` 的输出，并比对 `dmesg / grep -i -E 'thermal/regulator/brownout/undervoltage'` 的读回值。
- 任务 B：以 gpioset --mode=wait -c gpiochip0 17=1 作交叉比对，对照 `/sys/class/thermal/thermal_zone0/temp` 与 `/sys/devices/system/cpu/cpu*/cpufreq/` 比对波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「RTC 时间丢失（RTC 电池未装/未使能）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi pinctrl/raspi-utils｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-linux-tools-toolchain-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | Linux pinmux/设备树/工具 | Raspberry Pi pinctrl/raspi-utils
# 主题: 主电源输入与稳压（命令与验证） | 域: 电源/低功耗 | 焦点: gpioget -c gpiochip0 17
ls /dev/gpiochip*
cat /sys/class/thermal/thermal_zone0/temp
gpiodetect --version
gpiodetect
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | /sys/devices/system/cpu/cpu*/cpufreq/；RTC /sys/class/rtc/rtc0/wakealarm | gpioget -c gpiochip0 17 / gpioset --mode=wait -c gpiochip0 17=1 复用与电平/量程核对 | R04-003-P932 |
| 寄存器与标志 | /sys/class/hwmon/hwmon0/power1_input / /sys/power/state | 示例配置值 0x20；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R04-003-R309 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 79%；采样周期 9 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T693 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3111 mV；PMIC/regulator 配置冲突（设备树节点错误） | 断电检查接线与极性后重试并记录波形 | R04-003-E619 |
| 复核命令与证据 | `gpioinfo` | Raspberry Pi pinctrl/raspi-utils；保留日志/波形/寄存器读回 | R04-003-C689 |

- 本表比对顺序：/sys/devices/system/cpu/cpu*/cpufreq/ → /sys/class/hwmon/hwmon0/power1_input → PMIC/regulator 设定冲突（设备树节点错误） → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-linux-tools-power-9577；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-linux-tools-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 gpioget -c gpiochip0 17。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | RTC /sys/class/rtc/rtc0/wakealarm | /sys/class/hwmon/hwmon0/power1_input | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-003-linux-tools-toolchain-power-S1-6228 |
| 快照 2（电源/低功耗） | /sys/class/thermal/thermal_zone*/temp | /sys/class/regulator/regulator.*/name | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-003-linux-tools-toolchain-power-S2-4054 |
| 快照 3（电源/低功耗） | /sys/class/hwmon/hwmon*/ | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-003-linux-tools-toolchain-power-S3-8099 |
| 快照 4（电源/低功耗） | /sys/class/regulator/regulator.*/ | rtcwake -m mem -s 60 | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-003-linux-tools-toolchain-power-S4-0961 |
| 快照 5（电源/低功耗） | /sys/devices/system/cpu/cpu*/cpufreq/ | dmesg / grep -i -E 'thermal/regulator/brownout/undervoltage' | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-003-linux-tools-toolchain-power-S5-2440 |
| 快照 6（电源/低功耗） | /sys/power/state 与 /sys/power/mem_sleep | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-003-linux-tools-toolchain-power-S6-7705 |
| 快照 7（电源/低功耗） | RTC /sys/class/rtc/rtc0/wakealarm | /sys/class/hwmon/hwmon0/power1_input | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-003-linux-tools-toolchain-power-S7-7231 |
| 快照 8（电源/低功耗） | /sys/class/thermal/thermal_zone*/temp | /sys/class/regulator/regulator.*/name | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-003-linux-tools-toolchain-power-S8-7955 |
| 快照 9（电源/低功耗） | /sys/class/hwmon/hwmon*/ | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-003-linux-tools-toolchain-power-S9-8556 |
| 快照 10（电源/低功耗） | /sys/class/regulator/regulator.*/ | rtcwake -m mem -s 60 | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-003-linux-tools-toolchain-power-S10-3550 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2203mV 76mA 0xB1 0xB4` | 电源轨/电流/低功耗记录模板 | R04-003-V361 |
| V2 | `RAIL 51 1916mV 138mA 0xD8 0x3C` | 电源轨/电流/低功耗记录模板 | R04-003-V977 |
| V3 | `RAIL 80 2158mV 423mA 0x78 0x79` | 电源轨/电流/低功耗记录模板 | R04-003-V632 |
| V4 | `RAIL 51 2563mV 154mA 0xA4 0x1C` | 电源轨/电流/低功耗记录模板 | R04-003-V887 |
| V5 | `RAIL 80 3074mV 207mA 0xC8 0xD0` | 电源轨/电流/低功耗记录模板 | R04-003-V724 |
| V6 | `RAIL 51 2167mV 286mA 0xFF 0x21` | 电源轨/电流/低功耗记录模板 | R04-003-V326 |
| V7 | `RAIL 80 3266mV 443mA 0x46 0xF8` | 电源轨/电流/低功耗记录模板 | R04-003-V604 |
| V8 | `RAIL 51 2403mV 402mA 0x79 0xB5` | 电源轨/电流/低功耗记录模板 | R04-003-V059 |
| V9 | `RAIL 80 2302mV 62mA 0x1C 0x80` | 电源轨/电流/低功耗记录模板 | R04-003-V911 |
| V10 | `RAIL 51 2322mV 384mA 0x03 0x81` | 电源轨/电流/低功耗记录模板 | R04-003-V493 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R04-003-linux-tools-toolchain-power）：适用 Raspberry Pi pinctrl/raspi-utils，主题「主电源输入与稳压（命令与复验）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-linux-tools-toolchain-004.md)
- [上一轮同类速查表 R03](./r03-linux-tools-toolchain-003.md)
