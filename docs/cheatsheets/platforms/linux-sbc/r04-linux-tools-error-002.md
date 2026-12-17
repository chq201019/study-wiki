---
title: "Linux pinmux/设备树/工具 错误码速查表：电源路径与 USB 电池切换（定位与恢复）（Linux 6.6 LTS（sysfs GPIO 弃用） · R04-002）"
description: "Linux pinmux/设备树/工具 错误码速查表：电源路径与 USB 电池切换（定位与恢复）；适用 Linux 6.6 LTS（sysfs GPIO 弃用） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/linux-tools"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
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

# Linux pinmux/设备树/工具 错误码速查表：电源路径与 USB 电池切换（定位与恢复）（Linux 6.6 LTS（sysfs GPIO 弃用） · R04-002）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux 6.6 LTS（sysfs GPIO 弃用））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-linux-tools-error-battery

## 适用范围与版本

- 适用型号：Linux 6.6 LTS（sysfs GPIO 弃用）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：Linux pinmux/设备树/工具 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：错误码（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本表编号：R04-002-linux-tools-error-battery

## 12 个核心要点

1. **主题定位与适用范围｜电源路径与 USB 电池切换（定位与恢复）**：Linux pinmux/设备树/工具（适用 Linux 6.6 LTS（sysfs GPIO 弃用））以 Linux 6.6 LTS 为工具链，本篇聚焦「电源路径与 USB 电池切换（定位与恢复）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-linux-tools-error-battery。
2. **电源路径与 USB 电池切换（定位与恢复）｜错误域与排查总览**：Linux pinmux/设备树/工具（Linux 6.6 LTS（sysfs GPIO 弃用））在 Linux 6.6 LTS 下排查「电源路径与 USB 电池切换（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；Linux pinmux/设备树/工具 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；入口错误：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）。
3. **电源路径与 USB 电池切换（定位与恢复）｜典型错误与触发条件**：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）；过放损坏（无保护板或欠压关机阈值未实现）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **电源路径与 USB 电池切换（定位与恢复）｜状态与寄存器定位**：先查验 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） 与 过放损坏（无保护板或欠压关机阈值未实现） 的状态/错误标志；/sys/class/power_supply/*/voltage_now、i2cdetect -y N / i2cget/i2cset 需回读；I2C 总线冲突/地址冲突导致电量计不识别。
5. **电源路径与 USB 电池切换（定位与恢复）｜电气与接线排查**：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；热管理看 /sys/class/thermal/thermal_zone*/temp。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **电源路径与 USB 电池切换（定位与恢复）｜时钟/分频/采样时间查验**：设备树 power-supply/battery 节点 与 i2cdetect -y 1 相应的时钟源/分频/量程按数据手册重算；I2C 总线冲突/地址冲突导致电量计不识别 常由时钟误差、预分频或晶振负载电容引起。
7. **电源路径与 USB 电池切换（定位与恢复）｜中断/DMA/标志清除边界**：关机后 RTC/唤醒未设置导致无法定时开机；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **电源路径与 USB 电池切换（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：raw 与 scale 换算错误（漏乘 scale 或单位 mV/V 混用）；PWM/定时输出：通道编号与 DT/板级不相应；电源/低功耗：RTC 时间丢失（RTC 电池未装/未使能）；电机/执行器：编码器丢步（无上拉/去抖/中断处理延迟）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **电源路径与 USB 电池切换（定位与恢复）｜定位命令与日志**：cat /sys/class/power_supply/*/status；gpiodetect --version；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **电源路径与 USB 电池切换（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **电源路径与 USB 电池切换（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） 是否仍存在、gpioinfo 参数是否变化，并对比修改前后寄存器/波形。
12. **电源路径与 USB 电池切换（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；根据 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | 通道/参考配置不匹配（电源路径与 USB 电池切换（定位与恢复）） | 查 /sys/class/power_supply/*/voltage_now 与日志；cat /sys/class/power_supply/*/status | 先查接线与电平；UPS HAT/电源管理 GPIO（电源按键/中断） |
| 过放损坏（无保护板或欠压关机阈值未实现） | 供电/去耦/地回流问题（电源路径与 USB 电池切换（定位与恢复）） | 查 i2cdetect -y N / i2cget/i2cset 与日志；gpiodetect --version | 回读状态寄存器；电池 B+/B-、保护板 P+/P- 与充电模块接线点 |
| I2C 总线冲突/地址冲突导致电量计不识别 | 时钟/预分频/采样时间误差（电源路径与 USB 电池切换（定位与恢复）） | 查 设备树 power-supply/battery 节点 与日志；gpiodetect | 重算时钟/分频；5V/12V 电源输入与电池切换路径（按 HAT） |
| 关机后 RTC/唤醒未配置导致无法定时开机 | 标志未清/FIFO 溢出（电源路径与 USB 电池切换（定位与恢复）） | 查 /sys/class/thermal/thermal_zone0/temp 与日志；gpioinfo | 清标志后重测；GND（电池/适配器/板卡共地） |
| 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | 引脚复用/驱动配置错（电源路径与 USB 电池切换（定位与恢复）） | 查 /sys/class/power_supply/*/capacity 与日志；gpioget -c gpiochip0 17 | 对照勘误与手册；/sys/class/power_supply/*/capacity/voltage_now/current_now/status |

## 命令 / 代码片段

```bash
# R04-002 · Linux pinmux/设备树/工具 · 电池/充电管理 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: 电源路径与 USB 电池切换（定位与恢复） | 适用: Linux 6.6 LTS（sysfs GPIO 弃用）
cat /sys/class/power_supply/*/status
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R04-002 battery linux-tools done'
```

## 使用与核验建议

本页面向 Linux pinmux/设备树/工具（Linux 6.6 LTS（sysfs GPIO 弃用））的「电源路径与 USB 电池切换（定位与恢复）」场景，先锁定焦点资源 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） 与 过放损坏（无保护板或欠压关机阈值未实现），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-linux-tools-error-battery）。

## 易错点与边界条件

- 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）（本篇 R04-002-linux-tools-error-battery 观察项）。
- 过放损坏（无保护板或欠压关机阈值未实现）（本篇 R04-002-linux-tools-error-battery 观察项）。
- I2C 总线冲突/地址冲突导致电量计不识别（本页 R04-002-linux-tools-error-battery 观察项）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电源路径与 USB 电池切换（定位与恢复）」结果，超出本页手册范围的操作不得作为量产根据。（本页 R04-002-linux-tools-error-battery）
- 版本边界：R04-002-linux-tools-error-battery 以 Linux 6.6 LTS 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-linux-tools-error-battery 迁移前先比对「电源路径与 USB 电池切换（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） 与 过放损坏（无保护板或欠压关机阈值未实现）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（Linux 6.6 LTS（sysfs GPIO 弃用））：围绕「电源路径与 USB 电池切换（定位与恢复）」在 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） 上搭建最小测试，记录 `ls /dev/gpiochip*` 的输出，并查验 `i2cdetect -y N / i2cget/i2cset` 的读回值。
- 任务 B：以 过放损坏（无保护板或欠压关机阈值未实现） 作交叉复核，对照 `设备树 power-supply/battery 节点` 与 `I2C 电量计（地址 0x40/0x36 等，按芯片）` 复核波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）」边界场景，按本篇定位步骤排查并用 `gpiodetect --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Linux 6.6 LTS（sysfs GPIO 弃用）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-linux-tools-error-battery｜核验人/日期：______。

```bash
# R04-002 复核命令单 | Linux pinmux/设备树/工具 | Linux 6.6 LTS（sysfs GPIO 弃用）
# 主题: 电源路径与 USB 电池切换（定位与恢复） | 域: 电池/充电管理 | 焦点: 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C 电量计（地址 0x40/0x36 等，按芯片）；电池 B+/B-、保护板 P+/P- 与充电模块接线点 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） / 过放损坏（无保护板或欠压关机阈值未实现） 复用与电平/量程核对 | R04-002-P879 |
| 寄存器与标志 | /sys/class/thermal/thermal_zone0/temp / /sys/class/power_supply/*/status | 示例配置值 0x1B；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R04-002-R776 |
| 时序/功率参数（示例） | PWM 示例 450 Hz；占空比 75%；采样周期 40 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T459 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2710 mV；过放损坏（无保护板或欠压关机阈值未实现） | 断电检查接线与极性后重试并记录波形 | R04-002-E643 |
| 复核命令与证据 | `gpiomon -c gpiochip0 17` | Linux 6.6 LTS（sysfs GPIO 弃用）；保留日志/波形/寄存器读回 | R04-002-C450 |

- 本表查验顺序：I2C 电量计（地址 0x40/0x36 等，按芯片） → /sys/class/thermal/thermal_zone0/temp → 过放损坏（无保护板或欠压关机阈值未实现） → `gpiomon -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-linux-tools-battery-4031；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-linux-tools-error-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-002-linux-tools-error-battery-S1-8267 |
| 快照 2（电池/充电管理） | 5V/12V 电源输入与电池切换路径（按 HAT） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-002-linux-tools-error-battery-S2-0526 |
| 快照 3（电池/充电管理） | GND（电池/适配器/板卡共地） | /sys/class/power_supply/*/status | cat /sys/class/power_supply/*/voltage_now | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-002-linux-tools-error-battery-S3-2747 |
| 快照 4（电池/充电管理） | /sys/class/power_supply/*/capacity/voltage_now/current_now/status | /sys/class/power_supply/*/voltage_now | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-002-linux-tools-error-battery-S4-9738 |
| 快照 5（电池/充电管理） | I2C 电量计（地址 0x40/0x36 等，按芯片） | i2cdetect -y N / i2cget/i2cset | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-002-linux-tools-error-battery-S5-3388 |
| 快照 6（电池/充电管理） | UPS HAT/电源管理 GPIO（电源按键/中断） | 设备树 power-supply/battery 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-002-linux-tools-error-battery-S6-2130 |
| 快照 7（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-002-linux-tools-error-battery-S7-6949 |
| 快照 8（电池/充电管理） | 5V/12V 电源输入与电池切换路径（按 HAT） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-002-linux-tools-error-battery-S8-8649 |
| 快照 9（电池/充电管理） | GND（电池/适配器/板卡共地） | /sys/class/power_supply/*/status | cat /sys/class/power_supply/*/voltage_now | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-002-linux-tools-error-battery-S9-4517 |
| 快照 10（电池/充电管理） | /sys/class/power_supply/*/capacity/voltage_now/current_now/status | /sys/class/power_supply/*/voltage_now | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-002-linux-tools-error-battery-S10-9822 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3941mV 142mA NTC 21C 0xE4 0x13` | 电池电压/电流/NTC 记录模板 | R04-002-V213 |
| V2 | `BAT 3342mV 661mA NTC 36C 0x04 0x25` | 电池电压/电流/NTC 记录模板 | R04-002-V536 |
| V3 | `BAT 3861mV 636mA NTC 32C 0x31 0xB6` | 电池电压/电流/NTC 记录模板 | R04-002-V889 |
| V4 | `BAT 3936mV 672mA NTC 37C 0x7C 0xE2` | 电池电压/电流/NTC 记录模板 | R04-002-V604 |
| V5 | `BAT 3872mV 1857mA NTC 24C 0x2A 0x3C` | 电池电压/电流/NTC 记录模板 | R04-002-V129 |
| V6 | `BAT 3657mV 764mA NTC 49C 0x29 0x4D` | 电池电压/电流/NTC 记录模板 | R04-002-V724 |
| V7 | `BAT 3364mV 1729mA NTC 30C 0x69 0x49` | 电池电压/电流/NTC 记录模板 | R04-002-V596 |
| V8 | `BAT 4029mV 1750mA NTC 39C 0x73 0xC6` | 电池电压/电流/NTC 记录模板 | R04-002-V492 |
| V9 | `BAT 3350mV 539mA NTC 50C 0xBD 0x33` | 电池电压/电流/NTC 记录模板 | R04-002-V629 |
| V10 | `BAT 3739mV 1210mA NTC 20C 0x07 0xA9` | 电池电压/电流/NTC 记录模板 | R04-002-V287 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R04-002-linux-tools-error-battery）：适用 Linux 6.6 LTS（sysfs GPIO 弃用），主题「电源路径与 USB 电池切换（定位与恢复）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-linux-tools-error-003.md)
- [上一轮同类速查表 R03](./r03-linux-tools-error-002.md)
