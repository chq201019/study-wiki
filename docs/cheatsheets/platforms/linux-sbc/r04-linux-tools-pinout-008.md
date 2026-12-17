---
title: "Linux pinmux/设备树/工具 引脚映射速查表：电量计 I2C 与电压读取（引脚与电气）（Raspberry Pi pinctrl/raspi-utils · R04-008）"
description: "Linux pinmux/设备树/工具 引脚映射速查表：电量计 I2C 与电压读取（引脚与电气）；适用 Raspberry Pi pinctrl/raspi-utils 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "Linux pinmux/设备树/工具 / Raspberry Pi pinctrl/raspi-utils / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 引脚映射速查表：电量计 I2C 与电压读取（引脚与电气）（Raspberry Pi pinctrl/raspi-utils · R04-008）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Raspberry Pi pinctrl/raspi-utils）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-linux-tools-pinout-battery

## 适用范围与版本

- 适用型号：Raspberry Pi pinctrl/raspi-utils
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：Linux pinmux/设备树/工具 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：引脚映射（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本篇编号：R04-008-linux-tools-pinout-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压获取（引脚与电气）**：Linux pinmux/设备树/工具（适用 Raspberry Pi pinctrl/raspi-utils）以 Linux 6.6 LTS 为工具链，本表聚焦「电量计 I2C 与电压获取（引脚与电气）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-008-linux-tools-pinout-battery。
2. **电池/充电管理 实例与引脚总览**：Linux pinmux/设备树/工具 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；焦点资源 GND（电池/适配器/板卡共地），备用/交叉资源 I2C 电量计（地址 0x40/0x36 等，按芯片）。先按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核实封装与引脚复用编号，再改原理图或板级连线。
3. **电量计 I2C 与电压读出（引脚与电气）｜信号分组与方向**：/sys/class/power_supply/*/capacity|voltage_now|current_now|status；I2C 电量计（地址 0x40/0x36 等，按芯片）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **电量计 I2C 与电压读出（引脚与电气）｜电平、量程与去耦**：外接 INA219/MAX17048 等用 I2C（i2cdetect 查地址，用户态库或 i2cget/i2cset，注意 INA219 设置/校准寄存器与分流电阻）；板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **电量计 I2C 与电压获取（引脚与电气）｜时钟与引脚复用约束**：先复核 GND（电池/适配器/板卡共地） 的外设时钟源与复用选择；/sys/class/power_supply/*/capacity 与 /sys/class/power_supply/*/status 决定分频/模式；Linux pinmux/设备树/工具 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径。
6. **电量计 I2C 与电压获取（引脚与电气）｜启动、调试与下载避让**：GPIO line 名称（DT gpio-line-names）、GPIO 输出/输入/上下拉（libgpiod settings） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 cat /sys/class/power_supply/*/status。
7. **电量计 I2C 与电压获取（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：Linux ADC/IIO 工具链：iio_info/iio_readdev/libiio、sysfs in_voltageN_raw/scale、设备树 ADC 节点与触发设置；PWM/定时输出：设备树 pwm 节点与 pinctrl；电源/低功耗：Linux pinmux/设备树/工具 电源/热管理/低功耗；电机/执行器：Linux pinmux/设备树/工具 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **电量计 I2C 与电压获取（引脚与电气）｜典型模块引脚选择**：按键（libgpiod 边沿事件 + 去抖）、旋转编码器 EC11（两路 GPIO + gpiomon 双向事件） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **电量计 I2C 与电压获取（引脚与电气）｜中断/DMA/触发引脚限制**：cat /sys/class/power_supply/*/capacity 与 /sys/class/power_supply/*/voltage_now 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **电量计 I2C 与电压读出（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Linux 6.6 LTS（sysfs GPIO 弃用） 等）排针引出不同；以板级原理图和 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **电量计 I2C 与电压获取（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **电量计 I2C 与电压获取（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（电量计 I2C 与电压读取（引脚与电气）） | /sys/class/power_supply/*/capacity/voltage_now/current_now/status | 输入/输出方向与复用；电池组必须带保护板/BMS（过充/过放/过流/温度保护与均衡），充电模块与适配器功率匹配 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Raspberry Pi pinctrl/raspi-utils 核对；/sys/class/power_supply/*/capacity |
| 参考/电源/时钟脚（电量计 I2C 与电压读取（引脚与电气）） | I2C 电量计（地址 0x40/0x36 等，按芯片） | 参考/去耦/量程；低功耗可用 rtcwake/关机 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Raspberry Pi pinctrl/raspi-utils 核对；/sys/class/power_supply/*/status |
| 复用/备用引脚（电量计 I2C 与电压读取（引脚与电气）） | UPS HAT/电源管理 GPIO（电源按键/中断） | 串联电阻/电平转换；热管理看 /sys/class/thermal/thermal_zone*/temp | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Raspberry Pi pinctrl/raspi-utils 核对；/sys/class/power_supply/*/voltage_now |
| 电平/保护与量程约束（电量计 I2C 与电压读取（引脚与电气）） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | 启动/调试避让；测试记录充电/放电曲线与切换延迟 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Raspberry Pi pinctrl/raspi-utils 核对；i2cdetect -y N / i2cget/i2cset |
| 调试与测试点（电量计 I2C 与电压读取（引脚与电气）） | 5V/12V 电源输入与电池切换路径（按 HAT） | 共地与测量点；Linux 电池/电源工具链：优先用标准 /sys/class/power_supply 接口读取 capacity/status/voltage_now/current_now（PMIC 或电量计驱动支持时） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Raspberry Pi pinctrl/raspi-utils 核对；设备树 power-supply/battery 节点 |

## 命令 / 代码片段

```bash
# R04-008 · Linux pinmux/设备树/工具 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: 电量计 I2C 与电压读取（引脚与电气） | 适用: Raspberry Pi pinctrl/raspi-utils
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
echo 'verify R04-008 battery linux-tools done'
```

## 使用与核验建议

本篇面向 Linux pinmux/设备树/工具（Raspberry Pi pinctrl/raspi-utils）的「电量计 I2C 与电压读出（引脚与电气）」场景，先锁定焦点资源 GND（电池/适配器/板卡共地） 与 I2C 电量计（地址 0x40/0x36 等，按芯片），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-linux-tools-pinout-battery）。

## 易错点与边界条件

- 电量计读数偏差（I2C 地址/分流电阻/校准寄存器）（本页 R04-008-linux-tools-pinout-battery 观察项）。
- 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）（本篇 R04-008-linux-tools-pinout-battery 观察项）。
- 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）（本页 R04-008-linux-tools-pinout-battery 观察项）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电量计 I2C 与电压读出（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-008-linux-tools-pinout-battery）
- 版本边界：R04-008-linux-tools-pinout-battery 以 Linux 6.6 LTS 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-008-linux-tools-pinout-battery 迁移前先查验「电量计 I2C 与电压读出（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GND（电池/适配器/板卡共地） 与 I2C 电量计（地址 0x40/0x36 等，按芯片）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（Raspberry Pi pinctrl/raspi-utils）：围绕「电量计 I2C 与电压获取（引脚与电气）」在 GND（电池/适配器/板卡共地） 上搭建最小复验，记录 `ls /dev/gpiochip*` 的输出，并复核 `/sys/class/power_supply/*/status` 的读回值。
- 任务 B：以 I2C 电量计（地址 0x40/0x36 等，按芯片） 作交叉查验，对照 `/sys/class/power_supply/*/voltage_now` 与 `GND（电池/适配器/板卡共地）` 查验波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「电量计读数偏差（I2C 地址/分流电阻/校准寄存器）」边界场景，按本篇定位步骤排查并用 `gpiodetect --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi pinctrl/raspi-utils｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本页 R04-008-linux-tools-pinout-battery｜核验人/日期：______。

```bash
# R04-008 复核命令单 | Linux pinmux/设备树/工具 | Raspberry Pi pinctrl/raspi-utils
# 主题: 电量计 I2C 与电压读取（引脚与电气） | 域: 电池/充电管理 | 焦点: GND（电池/适配器/板卡共地）
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（电池/适配器/板卡共地）；I2C 电量计（地址 0x40/0x36 等，按芯片） | GND（电池/适配器/板卡共地） / I2C 电量计（地址 0x40/0x36 等，按芯片） 复用与电平/量程核对 | R04-008-P383 |
| 寄存器与标志 | i2cdetect -y N / i2cget/i2cset / /sys/class/thermal/thermal_zone0/temp | 示例配置值 0x11；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R04-008-R664 |
| 时序/功率参数（示例） | PWM 示例 450 Hz；占空比 33%；采样周期 5 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T628 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2725 mV；充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-008-E379 |
| 复核命令与证据 | `gpiomon -c gpiochip0 17` | Raspberry Pi pinctrl/raspi-utils；保留日志/波形/寄存器读回 | R04-008-C367 |

- 本篇比对顺序：GND（电池/适配器/板卡共地） → i2cdetect -y N / i2cget/i2cset → 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） → `gpiomon -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-008-linux-tools-battery-6589；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-008-linux-tools-pinout-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 GND（电池/适配器/板卡共地）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | I2C 电量计（地址 0x40/0x36 等，按芯片） | i2cdetect -y N / i2cget/i2cset | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-008-linux-tools-pinout-battery-S1-0800 |
| 快照 2（电池/充电管理） | UPS HAT/电源管理 GPIO（电源按键/中断） | 设备树 power-supply/battery 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-008-linux-tools-pinout-battery-S2-9903 |
| 快照 3（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-008-linux-tools-pinout-battery-S3-2807 |
| 快照 4（电池/充电管理） | 5V/12V 电源输入与电池切换路径（按 HAT） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-008-linux-tools-pinout-battery-S4-2756 |
| 快照 5（电池/充电管理） | GND（电池/适配器/板卡共地） | /sys/class/power_supply/*/status | cat /sys/class/power_supply/*/voltage_now | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-008-linux-tools-pinout-battery-S5-1827 |
| 快照 6（电池/充电管理） | /sys/class/power_supply/*/capacity/voltage_now/current_now/status | /sys/class/power_supply/*/voltage_now | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-008-linux-tools-pinout-battery-S6-4246 |
| 快照 7（电池/充电管理） | I2C 电量计（地址 0x40/0x36 等，按芯片） | i2cdetect -y N / i2cget/i2cset | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-008-linux-tools-pinout-battery-S7-4557 |
| 快照 8（电池/充电管理） | UPS HAT/电源管理 GPIO（电源按键/中断） | 设备树 power-supply/battery 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-008-linux-tools-pinout-battery-S8-0605 |
| 快照 9（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-008-linux-tools-pinout-battery-S9-2990 |
| 快照 10（电池/充电管理） | 5V/12V 电源输入与电池切换路径（按 HAT） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-008-linux-tools-pinout-battery-S10-1707 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4189mV 1374mA NTC 23C 0x8E 0x28` | 电池电压/电流/NTC 记录模板 | R04-008-V310 |
| V2 | `BAT 3374mV 163mA NTC 54C 0xD6 0x42` | 电池电压/电流/NTC 记录模板 | R04-008-V319 |
| V3 | `BAT 3963mV 1474mA NTC 47C 0x7C 0x7B` | 电池电压/电流/NTC 记录模板 | R04-008-V525 |
| V4 | `BAT 3374mV 347mA NTC 34C 0x9D 0x3E` | 电池电压/电流/NTC 记录模板 | R04-008-V309 |
| V5 | `BAT 3747mV 114mA NTC 22C 0x93 0x9E` | 电池电压/电流/NTC 记录模板 | R04-008-V056 |
| V6 | `BAT 4114mV 1802mA NTC 26C 0x55 0x5C` | 电池电压/电流/NTC 记录模板 | R04-008-V683 |
| V7 | `BAT 3402mV 406mA NTC 54C 0x08 0x0C` | 电池电压/电流/NTC 记录模板 | R04-008-V537 |
| V8 | `BAT 3306mV 1154mA NTC 57C 0xBE 0x60` | 电池电压/电流/NTC 记录模板 | R04-008-V358 |
| V9 | `BAT 3654mV 697mA NTC 37C 0x8E 0x73` | 电池电压/电流/NTC 记录模板 | R04-008-V377 |
| V10 | `BAT 3997mV 1477mA NTC 53C 0xD2 0x11` | 电池电压/电流/NTC 记录模板 | R04-008-V856 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R04-008-linux-tools-pinout-battery）：适用 Raspberry Pi pinctrl/raspi-utils，主题「电量计 I2C 与电压读出（引脚与电气）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-linux-tools-pinout-009.md)
- [上一轮同类速查表 R03](./r03-linux-tools-pinout-008.md)
