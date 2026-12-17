---
title: "Linux pinmux/设备树/工具 引脚映射速查表：NTC 温度采样（引脚与电气）（Device Tree Compiler（dtc 1.7.x） · R04-009）"
description: "Linux pinmux/设备树/工具 引脚映射速查表：NTC 温度采样（引脚与电气）；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/linux-tools"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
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

# Linux pinmux/设备树/工具 引脚映射速查表：NTC 温度采样（引脚与电气）（Device Tree Compiler（dtc 1.7.x） · R04-009）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Device Tree Compiler（dtc 1.7.x））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-linux-tools-pinout-battery

## 适用范围与版本

- 适用型号：Device Tree Compiler（dtc 1.7.x）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：Linux pinmux/设备树/工具 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：引脚映射（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本表编号：R04-009-linux-tools-pinout-battery

## 12 个核心要点

1. **主题定位与适用范围｜NTC 温度采样（引脚与电气）**：Linux pinmux/设备树/工具（适用 Device Tree Compiler（dtc 1.7.x））以 Linux 6.6 LTS 为工具链，本表聚焦「NTC 温度采样（引脚与电气）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-009-linux-tools-pinout-battery。
2. **电池/充电管理 实例与引脚总览**：Linux pinmux/设备树/工具 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；焦点资源 /sys/class/power_supply/*/capacity|voltage_now|current_now|status，备用/交叉资源 UPS HAT/电源管理 GPIO（电源按键/中断）。先按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核实封装与引脚复用编号，再改原理图或板级连线。
3. **NTC 温度采样（引脚与电气）｜信号分组与方向**：I2C 电量计（地址 0x40/0x36 等，按芯片）；UPS HAT/电源管理 GPIO（电源按键/中断）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **NTC 温度采样（引脚与电气）｜电平、量程与去耦**：外接 INA219/MAX17048 等用 I2C（i2cdetect 查地址，用户态库或 i2cget/i2cset，注意 INA219 设定/校准寄存器与分流电阻）；板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **NTC 温度采样（引脚与电气）｜时钟与引脚复用约束**：设置前查验 /sys/class/power_supply/*/capacity|voltage_now|current_now|status 的外设时钟源与复用选择；/sys/class/power_supply/*/status 与 /sys/class/power_supply/*/voltage_now 决定分频/模式；Linux pinmux/设备树/工具 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径。
6. **NTC 温度采样（引脚与电气）｜启动、调试与下载避让**：/sys/kernel/debug/pinctrl、/proc/interrupts 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpioset -c gpiochip0 17=1。
7. **NTC 温度采样（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：Linux ADC/IIO 工具链：iio_info/iio_readdev/libiio、sysfs in_voltageN_raw/scale、设备树 ADC 节点与触发设置；PWM/定时输出：用 dtc/pinctrl 调试；电源/低功耗：Linux pinmux/设备树/工具 电源/热管理/低功耗；电机/执行器：Linux pinmux/设备树/工具 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **NTC 温度采样（引脚与电气）｜典型模块引脚选择**：旋转编码器 EC11（两路 GPIO + gpiomon 双向事件）、PWM 调光 LED（pwmchip sysfs） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **NTC 温度采样（引脚与电气）｜中断/DMA/触发引脚限制**：cat /sys/class/power_supply/*/status 与 i2cdetect -y N / i2cget/i2cset 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **NTC 温度采样（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Linux 6.6 LTS（sysfs GPIO 弃用） 等）排针引出不同；以板级原理图和 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **NTC 温度采样（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **NTC 温度采样（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（NTC 温度采样（引脚与电气）） | I2C 电量计（地址 0x40/0x36 等，按芯片） | 输入/输出方向与复用；测试记录充电/放电曲线与切换延迟 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Device Tree Compiler（dtc 1.7.x） 核对；/sys/class/power_supply/*/status |
| 参考/电源/时钟脚（NTC 温度采样（引脚与电气）） | UPS HAT/电源管理 GPIO（电源按键/中断） | 参考/去耦/量程；Linux 电池/电源工具链：优先用标准 /sys/class/power_supply 接口读取 capacity/status/voltage_now/current_now（PMIC 或电量计驱动支持时） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Device Tree Compiler（dtc 1.7.x） 核对；/sys/class/power_supply/*/voltage_now |
| 复用/备用引脚（NTC 温度采样（引脚与电气）） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | 串联电阻/电平转换；外接 INA219/MAX17048 等用 I2C（i2cdetect 查地址，用户态库或 i2cget/i2cset，注意 INA219 配置/校准寄存器与分流电阻） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Device Tree Compiler（dtc 1.7.x） 核对；i2cdetect -y N / i2cget/i2cset |
| 电平/保护与量程约束（NTC 温度采样（引脚与电气）） | 5V/12V 电源输入与电池切换路径（按 HAT） | 启动/调试避让；UPS 守护脚本轮询电源状态，掉电时按阈值触发安全关机（systemctl poweroff），防止文件系统损坏 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Device Tree Compiler（dtc 1.7.x） 核对；设备树 power-supply/battery 节点 |
| 调试与测试点（NTC 温度采样（引脚与电气）） | GND（电池/适配器/板卡共地） | 共地与测量点；电池组必须带保护板/BMS（过充/过放/过流/温度保护与均衡），充电模块与适配器功率匹配 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Device Tree Compiler（dtc 1.7.x） 核对；/sys/class/thermal/thermal_zone0/temp |

## 命令 / 代码片段

```bash
# R04-009 · Linux pinmux/设备树/工具 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: NTC 温度采样（引脚与电气） | 适用: Device Tree Compiler（dtc 1.7.x）
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
echo 'verify R04-009 battery linux-tools done'
```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））的「NTC 温度采样（引脚与电气）」时，把 /sys/class/power_supply/*/capacity/voltage_now/current_now/status 作为入口、UPS HAT/电源管理 GPIO（电源按键/中断） 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-009-linux-tools-pinout-battery）。

## 易错点与边界条件

- 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）（本篇 R04-009-linux-tools-pinout-battery 观察项）。
- 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）（本篇 R04-009-linux-tools-pinout-battery 观察项）。
- 过放损坏（无保护板或欠压关机阈值未实现）（本页 R04-009-linux-tools-pinout-battery 观察项）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 /sys/class/power_supply/*/capacity|voltage_now|current_now|status 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-009-linux-tools-pinout-battery）
- 版本边界：R04-009-linux-tools-pinout-battery 以 Linux 6.6 LTS 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-009-linux-tools-pinout-battery 迁移前先查验「NTC 温度采样（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 /sys/class/power_supply/*/capacity|voltage_now|current_now|status 与 UPS HAT/电源管理 GPIO（电源按键/中断）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（Device Tree Compiler（dtc 1.7.x））：围绕「NTC 温度采样（引脚与电气）」在 /sys/class/power_supply/*/capacity/voltage_now/current_now/status 上搭建最小复验，记录 `gpioget -c gpiochip0 17` 的输出，并比对 `/sys/class/power_supply/*/voltage_now` 的读回值。
- 任务 B：以 UPS HAT/电源管理 GPIO（电源按键/中断） 作交叉复核，对照 `i2cdetect -y N / i2cget/i2cset` 与 `/sys/class/power_supply/*/capacity/voltage_now/current_now/status` 复核波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）」边界场景，按本篇定位步骤排查并用 `gpioset --mode=wait -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Device Tree Compiler（dtc 1.7.x）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本页 R04-009-linux-tools-pinout-battery｜核验人/日期：______。

```bash
# R04-009 复核命令单 | Linux pinmux/设备树/工具 | Device Tree Compiler（dtc 1.7.x）
# 主题: NTC 温度采样（引脚与电气） | 域: 电池/充电管理 | 焦点: /sys/class/power_supply/*/capacity/voltage_now/current_now/status
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
cat /sys/class/power_supply/*/status
gpiodetect --version
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | /sys/class/power_supply/*/capacity/voltage_now/current_now/status；UPS HAT/电源管理 GPIO（电源按键/中断） | /sys/class/power_supply/*/capacity/voltage_now/current_now/status / UPS HAT/电源管理 GPIO（电源按键/中断） 复用与电平/量程核对 | R04-009-P545 |
| 寄存器与标志 | 设备树 power-supply/battery 节点 / /sys/class/power_supply/*/capacity | 示例配置值 0x4E；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R04-009-R873 |
| 时序/功率参数（示例） | PWM 示例 1850 Hz；占空比 61%；采样周期 38 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T634 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3184 mV；欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | 断电检查接线与极性后重试并记录波形 | R04-009-E173 |
| 复核命令与证据 | `gpiodetect` | Device Tree Compiler（dtc 1.7.x）；保留日志/波形/寄存器读回 | R04-009-C377 |

- 本篇查验顺序：/sys/class/power_supply/*/capacity/voltage_now/current_now/status → 设备树 power-supply/battery 节点 → 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-009-linux-tools-battery-3354；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-009-linux-tools-pinout-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 /sys/class/power_supply/*/capacity/voltage_now/current_now/status。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | UPS HAT/电源管理 GPIO（电源按键/中断） | 设备树 power-supply/battery 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-009-linux-tools-pinout-battery-S1-4144 |
| 快照 2（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-009-linux-tools-pinout-battery-S2-2056 |
| 快照 3（电池/充电管理） | 5V/12V 电源输入与电池切换路径（按 HAT） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-009-linux-tools-pinout-battery-S3-2036 |
| 快照 4（电池/充电管理） | GND（电池/适配器/板卡共地） | /sys/class/power_supply/*/status | cat /sys/class/power_supply/*/voltage_now | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-009-linux-tools-pinout-battery-S4-0180 |
| 快照 5（电池/充电管理） | /sys/class/power_supply/*/capacity/voltage_now/current_now/status | /sys/class/power_supply/*/voltage_now | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-009-linux-tools-pinout-battery-S5-0078 |
| 快照 6（电池/充电管理） | I2C 电量计（地址 0x40/0x36 等，按芯片） | i2cdetect -y N / i2cget/i2cset | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-009-linux-tools-pinout-battery-S6-3923 |
| 快照 7（电池/充电管理） | UPS HAT/电源管理 GPIO（电源按键/中断） | 设备树 power-supply/battery 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-009-linux-tools-pinout-battery-S7-3459 |
| 快照 8（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-009-linux-tools-pinout-battery-S8-0190 |
| 快照 9（电池/充电管理） | 5V/12V 电源输入与电池切换路径（按 HAT） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-009-linux-tools-pinout-battery-S9-3037 |
| 快照 10（电池/充电管理） | GND（电池/适配器/板卡共地） | /sys/class/power_supply/*/status | cat /sys/class/power_supply/*/voltage_now | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-009-linux-tools-pinout-battery-S10-6922 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3449mV 1529mA NTC 28C 0x45 0xC0` | 电池电压/电流/NTC 记录模板 | R04-009-V639 |
| V2 | `BAT 3829mV 608mA NTC 25C 0xAA 0x01` | 电池电压/电流/NTC 记录模板 | R04-009-V105 |
| V3 | `BAT 3508mV 1605mA NTC 23C 0x8A 0xBB` | 电池电压/电流/NTC 记录模板 | R04-009-V306 |
| V4 | `BAT 3505mV 1783mA NTC 59C 0x90 0xE0` | 电池电压/电流/NTC 记录模板 | R04-009-V764 |
| V5 | `BAT 3583mV 319mA NTC 40C 0x3E 0xAA` | 电池电压/电流/NTC 记录模板 | R04-009-V674 |
| V6 | `BAT 3819mV 1220mA NTC 38C 0x3F 0x65` | 电池电压/电流/NTC 记录模板 | R04-009-V585 |
| V7 | `BAT 3920mV 1078mA NTC 31C 0x2F 0x33` | 电池电压/电流/NTC 记录模板 | R04-009-V564 |
| V8 | `BAT 4078mV 1791mA NTC 48C 0xE3 0x99` | 电池电压/电流/NTC 记录模板 | R04-009-V994 |
| V9 | `BAT 3791mV 608mA NTC 37C 0xFE 0xD5` | 电池电压/电流/NTC 记录模板 | R04-009-V153 |
| V10 | `BAT 3908mV 457mA NTC 20C 0xF8 0x63` | 电池电压/电流/NTC 记录模板 | R04-009-V476 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R04-009-linux-tools-pinout-battery）：适用 Device Tree Compiler（dtc 1.7.x），主题「NTC 温度采样（引脚与电气）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-010（同系列同表型）](./r04-linux-tools-pinout-010.md)
- [上一轮同类速查表 R03](./r03-linux-tools-pinout-009.md)
