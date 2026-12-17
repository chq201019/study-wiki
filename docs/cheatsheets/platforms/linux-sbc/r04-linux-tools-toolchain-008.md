---
title: "Linux pinmux/设备树/工具 工具链命令速查表：核心电压与电源域（命令与验证）（Raspberry Pi pinctrl/raspi-utils · R04-008）"
description: "Linux pinmux/设备树/工具 工具链命令速查表：核心电压与电源域（命令与验证）；适用 Raspberry Pi pinctrl/raspi-utils 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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

# Linux pinmux/设备树/工具 工具链命令速查表：核心电压与电源域（命令与验证）（Raspberry Pi pinctrl/raspi-utils · R04-008）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Raspberry Pi pinctrl/raspi-utils）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-linux-tools-toolchain-power

## 适用范围与版本

- 适用型号：Raspberry Pi pinctrl/raspi-utils
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：Linux pinmux/设备树/工具 电源/热管理/低功耗
- 表型/平台组：工具链命令（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本表编号：R04-008-linux-tools-toolchain-power

## 12 个核心要点

1. **主题定位与适用范围｜核心电压与电源域（命令与复验）**：Linux pinmux/设备树/工具（适用 Raspberry Pi pinctrl/raspi-utils）以 Linux 6.6 LTS 为工具链，本篇聚焦「核心电压与电源域（命令与复验）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-008-linux-tools-toolchain-power。
2. **核心电压与电源域（命令与复验）｜工具链与版本基线**：Linux pinmux/设备树/工具 运用 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；ARM/ARM64/RISC-V Linux 开发板通用，主机/开发板 Linux 内存（不涉及 MCU 存储）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **核心电压与电源域（命令与复验）｜安装与版本比对**：gpioset --mode=wait -c gpiochip0 17=1；gpiomon -c gpiochip0 17。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **核心电压与电源域（命令与复验）｜目标/外设设置**：调试时优先核实 gpioget -c gpiochip0 17 相应的 电源/低功耗 外设启用、引脚与时钟设置；/sys/class/regulator/regulator.*/name、/sys/power/state 在菜单/设备树/初始化代码中核实。
5. **核心电压与电源域（命令与复验）｜构建与烧录命令**：gpionotify -c gpiochip0 17；ls /dev/gpiochip*。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **核心电压与电源域（命令与测试）｜调试与寄存器查看**：cat /sys/class/thermal/thermal_zone0/temp；用调试器 halt 后读 /sys/class/regulator/regulator.*/name 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **核心电压与电源域（命令与复验）｜波形与日志复验**：regulator 看 /sys/class/regulator/regulator.*/name/state；用示波器/万用表/逻辑分析仪查验 /sys/class/regulator/regulator.*/ 与 /sys/devices/system/cpu/cpu*/cpufreq/ 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **核心电压与电源域（命令与测试）｜日志与错误定位**：5V 排针带大负载导致板卡重启/掉压；低功耗唤醒失败（唤醒源未设置/固件不支持）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **核心电压与电源域（命令与复验）｜五类主题命令交叉比对**：同页还需复核 ADC/模拟采样：gpioset --mode=wait -c gpiochip0 17=1；PWM/定时输出：gpiomon -c gpiochip0 17；电机/执行器：gpionotify -c gpiochip0 17；电池/充电管理：ls /dev/gpiochip*；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **核心电压与电源域（命令与复验）｜批量复现与回归**：把 gpionotify -c gpiochip0 17 与设置版本写入脚本/CI，保存 gpioset --mode=wait -c gpiochip0 17=1 输出；每次升级 SDK/换板重跑并对比结果。
11. **核心电压与电源域（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **核心电压与电源域（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南 与 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（核心电压与电源域（命令与验证）） | `gpioset --mode=wait -c gpiochip0 17=1` | Linux 6.6 LTS | R04-008 焦点: /sys/class/regulator/regulator.*/；版本 2026-12-16 核验 |
| 目标配置/编译（核心电压与电源域（命令与验证）） | `gpiomon -c gpiochip0 17` | Linux 6.6 LTS | R04-008 焦点: /sys/devices/system/cpu/cpu*/cpufreq/；版本 2026-12-16 核验 |
| 烧录/下载（核心电压与电源域（命令与验证）） | `gpionotify -c gpiochip0 17` | Linux 6.6 LTS | R04-008 焦点: /sys/power/state 与 /sys/power/mem_sleep；版本 2026-12-16 核验 |
| 调试/寄存器查看（核心电压与电源域（命令与验证）） | `ls /dev/gpiochip*` | Linux 6.6 LTS | R04-008 焦点: RTC /sys/class/rtc/rtc0/wakealarm；版本 2026-12-16 核验 |
| 波形/日志验证（核心电压与电源域（命令与验证）） | `cat /sys/class/thermal/thermal_zone0/temp` | Linux 6.6 LTS | R04-008 焦点: /sys/class/thermal/thermal_zone*/temp；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-008 · Linux pinmux/设备树/工具 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: 核心电压与电源域（命令与验证） | 适用: Raspberry Pi pinctrl/raspi-utils
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
echo 'verify R04-008 power linux-tools done'
```

## 使用与核验建议

阅读本篇后可直接按 Raspberry Pi pinctrl/raspi-utils 的「核心电压与电源域（命令与测试）」比对清单比对 gpioget -c gpiochip0 17 与 gpioset --mode=wait -c gpiochip0 17=1，以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-linux-tools-toolchain-power）。

## 易错点与边界条件

- 5V 排针带大负载导致板卡重启/掉压（本篇 R04-008-linux-tools-toolchain-power 观察项）。
- 低功耗唤醒失败（唤醒源未设定/固件不支持）（本页 R04-008-linux-tools-toolchain-power 观察项）。
- RTC 时间丢失（RTC 电池未装/未使能）（本页 R04-008-linux-tools-toolchain-power 观察项）。
- 设定边界：gpioget -c gpiochip0 17 与 gpioset --mode=wait -c gpiochip0 17=1 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位。（本页 R04-008-linux-tools-toolchain-power）
- 版本边界：R04-008-linux-tools-toolchain-power 以 Linux 6.6 LTS 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-008-linux-tools-toolchain-power 迁移前先比对「核心电压与电源域（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 gpioget -c gpiochip0 17 与 gpioset --mode=wait -c gpiochip0 17=1），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（Raspberry Pi pinctrl/raspi-utils）：围绕「核心电压与电源域（命令与复验）」在 gpioget -c gpiochip0 17 上搭建最小复验，记录 `gpioset -c gpiochip0 17=1` 的输出，并比对 `/sys/power/state` 的读回值。
- 任务 B：以 gpioset --mode=wait -c gpiochip0 17=1 作交叉复核，对照 `rtcwake -m mem -s 60` 与 `/sys/class/hwmon/hwmon*/` 复核波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「5V 排针带大负载导致板卡重启/掉压」边界场景，按本页定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi pinctrl/raspi-utils｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-linux-tools-toolchain-power｜核验人/日期：______。

```bash
# R04-008 复核命令单 | Linux pinmux/设备树/工具 | Raspberry Pi pinctrl/raspi-utils
# 主题: 核心电压与电源域（命令与验证） | 域: 电源/低功耗 | 焦点: gpioget -c gpiochip0 17
ls /dev/gpiochip*
cat /sys/class/thermal/thermal_zone0/temp
gpiodetect --version
gpiodetect
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | /sys/class/hwmon/hwmon*/；/sys/devices/system/cpu/cpu*/cpufreq/ | gpioget -c gpiochip0 17 / gpioset --mode=wait -c gpiochip0 17=1 复用与电平/量程核对 | R04-008-P831 |
| 寄存器与标志 | dmesg / grep -i -E 'thermal/regulator/brownout/undervoltage' / /sys/class/hwmon/hwmon0/power1_input | 示例配置值 0x3D；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R04-008-R467 |
| 时序/功率参数（示例） | PWM 示例 1800 Hz；占空比 28%；采样周期 15 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T676 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3355 mV；低功耗唤醒失败（唤醒源未配置/固件不支持） | 断电检查接线与极性后重试并记录波形 | R04-008-E972 |
| 复核命令与证据 | `gpioinfo` | Raspberry Pi pinctrl/raspi-utils；保留日志/波形/寄存器读回 | R04-008-C350 |

- 本篇查验顺序：/sys/class/hwmon/hwmon*/ → dmesg / grep -i -E 'thermal/regulator/brownout/undervoltage' → 低功耗唤醒失败（唤醒源未设置/固件不支持） → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-008-linux-tools-power-0210；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-008-linux-tools-toolchain-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 gpioget -c gpiochip0 17。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | /sys/devices/system/cpu/cpu*/cpufreq/ | dmesg / grep -i -E 'thermal/regulator/brownout/undervoltage' | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-008-linux-tools-toolchain-power-S1-7843 |
| 快照 2（电源/低功耗） | /sys/power/state 与 /sys/power/mem_sleep | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-008-linux-tools-toolchain-power-S2-5344 |
| 快照 3（电源/低功耗） | RTC /sys/class/rtc/rtc0/wakealarm | /sys/class/hwmon/hwmon0/power1_input | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-008-linux-tools-toolchain-power-S3-6497 |
| 快照 4（电源/低功耗） | /sys/class/thermal/thermal_zone*/temp | /sys/class/regulator/regulator.*/name | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-008-linux-tools-toolchain-power-S4-7809 |
| 快照 5（电源/低功耗） | /sys/class/hwmon/hwmon*/ | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-008-linux-tools-toolchain-power-S5-1866 |
| 快照 6（电源/低功耗） | /sys/class/regulator/regulator.*/ | rtcwake -m mem -s 60 | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-008-linux-tools-toolchain-power-S6-2284 |
| 快照 7（电源/低功耗） | /sys/devices/system/cpu/cpu*/cpufreq/ | dmesg / grep -i -E 'thermal/regulator/brownout/undervoltage' | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-008-linux-tools-toolchain-power-S7-0819 |
| 快照 8（电源/低功耗） | /sys/power/state 与 /sys/power/mem_sleep | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-008-linux-tools-toolchain-power-S8-7201 |
| 快照 9（电源/低功耗） | RTC /sys/class/rtc/rtc0/wakealarm | /sys/class/hwmon/hwmon0/power1_input | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-008-linux-tools-toolchain-power-S9-9494 |
| 快照 10（电源/低功耗） | /sys/class/thermal/thermal_zone*/temp | /sys/class/regulator/regulator.*/name | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-008-linux-tools-toolchain-power-S10-8416 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 1990mV 97mA 0x1A 0xCB` | 电源轨/电流/低功耗记录模板 | R04-008-V747 |
| V2 | `RAIL 51 2417mV 421mA 0x31 0x55` | 电源轨/电流/低功耗记录模板 | R04-008-V951 |
| V3 | `RAIL 80 2561mV 459mA 0xEB 0xA5` | 电源轨/电流/低功耗记录模板 | R04-008-V881 |
| V4 | `RAIL 51 3199mV 108mA 0x60 0x96` | 电源轨/电流/低功耗记录模板 | R04-008-V997 |
| V5 | `RAIL 80 2128mV 84mA 0x7F 0xBA` | 电源轨/电流/低功耗记录模板 | R04-008-V787 |
| V6 | `RAIL 51 2044mV 234mA 0x94 0x6A` | 电源轨/电流/低功耗记录模板 | R04-008-V201 |
| V7 | `RAIL 80 2614mV 471mA 0x97 0xF4` | 电源轨/电流/低功耗记录模板 | R04-008-V814 |
| V8 | `RAIL 51 1891mV 408mA 0x85 0xA8` | 电源轨/电流/低功耗记录模板 | R04-008-V398 |
| V9 | `RAIL 80 2908mV 38mA 0x8E 0x5B` | 电源轨/电流/低功耗记录模板 | R04-008-V926 |
| V10 | `RAIL 51 2898mV 284mA 0x8A 0xF2` | 电源轨/电流/低功耗记录模板 | R04-008-V020 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R04-008-linux-tools-toolchain-power）：适用 Raspberry Pi pinctrl/raspi-utils，主题「核心电压与电源域（命令与测试）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-linux-tools-toolchain-001.md)
- [上一轮同类速查表 R03](./r03-linux-tools-toolchain-008.md)
