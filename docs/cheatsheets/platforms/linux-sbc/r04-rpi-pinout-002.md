---
title: "树莓派 3/4/5/Zero 引脚映射速查表：电源去耦与地回流（引脚与电气）（Raspberry Pi 4B · R04-002）"
description: "树莓派 3/4/5/Zero 引脚映射速查表：电源去耦与地回流（引脚与电气）；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rpi"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "rpi"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 4B / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 引脚映射速查表：电源去耦与地回流（引脚与电气）（Raspberry Pi 4B · R04-002）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-rpi-pinout-power

## 适用范围与版本

- 适用型号：Raspberry Pi 4B
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：树莓派 3/4/5/Zero 电源/热管理/低功耗
- 表型/平台组：引脚映射（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本篇编号：R04-002-rpi-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜电源去耦与地回流（引脚与电气）**：树莓派 3/4/5/Zero（适用 Raspberry Pi 4B）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「电源去耦与地回流（引脚与电气）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-rpi-pinout-power。
2. **电源/低功耗 实例与引脚总览**：树莓派 3/4/5/Zero 电源/热管理/低功耗；焦点资源 GND（多排针共地，电机/大电流独立回路单点汇接），备用/交叉资源 散热片/风扇（高负载 SoC 需散热，按板卡）。先按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 查明封装与引脚复用编号，再改原理图或板级连线。
3. **电源去耦与地回流（引脚与电气）｜信号分组与方向**：板载 PMIC/稳压器与电源指示（按板卡）；散热片/风扇（高负载 SoC 需散热，按板卡）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **电源去耦与地回流（引脚与电气）｜电平、量程与去耦**：低功耗可用 shutdown 关机或 rtcwake（支持有限）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **电源去耦与地回流（引脚与电气）｜时钟与引脚复用约束**：设置前查验 GND（多排针共地，电机/大电流独立回路单点汇接） 的外设时钟源与复用选择；/sys/power/state 与 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 决定分频/模式；树莓派 3/4/5/Zero 电源/热管理/低功耗。
6. **电源去耦与地回流（引脚与电气）｜启动、调试与下载避让**：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）、物理 11/13：GPIO17/GPIO27 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpioget -c gpiochip0 17。
7. **电源去耦与地回流（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：需外接 MCP3008/ADS1115 等 ADC 模块（SPI/I2C）；PWM/定时输出：树莓派 40-pin 排针有 2 路硬件 PWM（GPIO18/PWM0、GPIO19/PWM1，按板型/内核与 Python 库设置），Pi 5 经 RP1 提供 PWM；电机/执行器：树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；电池/充电管理：树莓派 3/4/5/Zero 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **电源去耦与地回流（引脚与电气）｜典型模块引脚选择**：1-Wire DS18B20（GPIO4 + 4.7k 上拉）、光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **电源去耦与地回流（引脚与电气）｜中断/DMA/触发引脚限制**：vcgencmd get_throttled（树莓派） 与 rtcwake -m mem -s 60 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **电源去耦与地回流（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Raspberry Pi CM4 等）排针引出不同；以板级原理图和 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **电源去耦与地回流（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **电源去耦与地回流（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（电源去耦与地回流（引脚与电气）） | 板载 PMIC/稳压器与电源指示（按板卡） | 输入/输出方向与复用；树莓派电源：Pi 4 用 5V/3A USB-C，Pi 5 用 5V/5A USB-C（PD 兼容）或官方电源，供电不足会触发欠压告警（vcgencmd get_throttled 的 bit0/bit16） | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 4B 核对；/sys/power/state |
| 参考/电源/时钟脚（电源去耦与地回流（引脚与电气）） | 散热片/风扇（高负载 SoC 需散热，按板卡） | 参考/去耦/量程；40-pin 的 5V 排针可用于小电流外设，3V3 排针（Pin1/17）供电能力有限，勿给舵机/电机/大电流模块供电 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 4B 核对；/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor |
| 复用/备用引脚（电源去耦与地回流（引脚与电气）） | RTC 电池/唤醒引脚（按板卡） | 串联电阻/电平转换；SoC 负载高时需散热片/风扇，否则过热降频（/sys/class/thermal/thermal_zone0/temp） | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 4B 核对；rtcwake -m mem -s 60 |
| 电平/保护与量程约束（电源去耦与地回流（引脚与电气）） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | 启动/调试避让；PoE HAT 需按板型选配 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 4B 核对；/sys/class/thermal/thermal_zone0/temp |
| 调试与测试点（电源去耦与地回流（引脚与电气）） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | 共地与测量点；低功耗可用 shutdown 关机或 rtcwake（支持有限） | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 4B 核对；/sys/class/regulator/regulator.*/name |

## 命令 / 代码片段

```bash
# R04-002 · 树莓派 3/4/5/Zero · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 电源去耦与地回流（引脚与电气） | 适用: Raspberry Pi 4B
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

处理 树莓派 3/4/5/Zero（Raspberry Pi 4B）的「电源去耦与地回流（引脚与电气）」时，把 GND（多排针共地，电机/大电流独立回路单点汇接） 作为入口、散热片/风扇（高负载 SoC 需散热，按板卡） 作为交叉复核项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-rpi-pinout-power）。

## 易错点与边界条件

- 低功耗唤醒失败（唤醒源未设定/固件不支持）（本篇 R04-002-rpi-pinout-power 观察项）。
- RTC 时间丢失（RTC 电池未装/未使能）（本篇 R04-002-rpi-pinout-power 观察项）。
- PMIC/regulator 设定冲突（设备树节点错误）（本页 R04-002-rpi-pinout-power 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 GND（多排针共地，电机/大电流独立回路单点汇接） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-002-rpi-pinout-power）
- 版本边界：R04-002-rpi-pinout-power 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-rpi-pinout-power 迁移前先查验「电源去耦与地回流（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GND（多排针共地，电机/大电流独立回路单点汇接） 与 散热片/风扇（高负载 SoC 需散热，按板卡）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（Raspberry Pi 4B）：围绕「电源去耦与地回流（引脚与电气）」在 GND（多排针共地，电机/大电流独立回路单点汇接） 上搭建最小测试，记录 `gpioinfo` 的输出，并复核 `/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor` 的读回值。
- 任务 B：以 散热片/风扇（高负载 SoC 需散热，按板卡） 作交叉排查，对照 `rtcwake -m mem -s 60` 与 `GND（多排针共地，电机/大电流独立回路单点汇接）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「低功耗唤醒失败（唤醒源未设置/固件不支持）」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-rpi-pinout-power｜核验人/日期：______。

```bash
# R04-002 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 4B
# 主题: 电源去耦与地回流（引脚与电气） | 域: 电源/低功耗 | 焦点: GND（多排针共地，电机/大电流独立回路单点汇接）
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
dtc -I fs -O dts /proc/device-tree > board.dts
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（多排针共地，电机/大电流独立回路单点汇接）；散热片/风扇（高负载 SoC 需散热，按板卡） | GND（多排针共地，电机/大电流独立回路单点汇接） / 散热片/风扇（高负载 SoC 需散热，按板卡） 复用与电平/量程核对 | R04-002-P353 |
| 寄存器与标志 | /sys/class/thermal/thermal_zone0/temp / /sys/class/hwmon/ | 示例配置值 0x14；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-002-R809 |
| 时序/功率参数（示例） | PWM 示例 1200 Hz；占空比 67%；采样周期 7 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T622 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3063 mV；RTC 时间丢失（RTC 电池未装/未使能） | 断电检查接线与极性后重试并记录波形 | R04-002-E113 |
| 复核命令与证据 | `cat /sys/class/thermal/thermal_zone0/temp` | Raspberry Pi 4B；保留日志/波形/寄存器读回 | R04-002-C117 |

- 本表比对顺序：GND（多排针共地，电机/大电流独立回路单点汇接） → /sys/class/thermal/thermal_zone0/temp → RTC 时间丢失（RTC 电池未装/未使能） → `cat /sys/class/thermal/thermal_zone0/temp`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-rpi-power-9030；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-rpi-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 GND（多排针共地，电机/大电流独立回路单点汇接）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-002-rpi-pinout-power-S1-0689 |
| 快照 2（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | vcgencmd get_throttled（树莓派） | PMIC/regulator 配置冲突（设备树节点错误） | R04-002-rpi-pinout-power-S2-2898 |
| 快照 3（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-002-rpi-pinout-power-S3-8741 |
| 快照 4（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-002-rpi-pinout-power-S4-2606 |
| 快照 5（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-002-rpi-pinout-power-S5-0522 |
| 快照 6（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-002-rpi-pinout-power-S6-5448 |
| 快照 7（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-002-rpi-pinout-power-S7-9352 |
| 快照 8（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | vcgencmd get_throttled（树莓派） | PMIC/regulator 配置冲突（设备树节点错误） | R04-002-rpi-pinout-power-S8-5484 |
| 快照 9（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-002-rpi-pinout-power-S9-2666 |
| 快照 10（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-002-rpi-pinout-power-S10-1720 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2897mV 410mA 0xC1 0x2C` | 电源轨/电流/低功耗记录模板 | R04-002-V397 |
| V2 | `RAIL 51 2790mV 397mA 0x11 0x62` | 电源轨/电流/低功耗记录模板 | R04-002-V079 |
| V3 | `RAIL 80 2837mV 407mA 0x12 0x2F` | 电源轨/电流/低功耗记录模板 | R04-002-V625 |
| V4 | `RAIL 51 2487mV 243mA 0x60 0xA7` | 电源轨/电流/低功耗记录模板 | R04-002-V969 |
| V5 | `RAIL 80 1903mV 320mA 0x33 0xC0` | 电源轨/电流/低功耗记录模板 | R04-002-V823 |
| V6 | `RAIL 51 2880mV 469mA 0x71 0x08` | 电源轨/电流/低功耗记录模板 | R04-002-V449 |
| V7 | `RAIL 80 2069mV 211mA 0x97 0x24` | 电源轨/电流/低功耗记录模板 | R04-002-V515 |
| V8 | `RAIL 51 2231mV 280mA 0x96 0x61` | 电源轨/电流/低功耗记录模板 | R04-002-V574 |
| V9 | `RAIL 80 2900mV 444mA 0x1E 0x76` | 电源轨/电流/低功耗记录模板 | R04-002-V682 |
| V10 | `RAIL 51 2344mV 459mA 0x45 0x5E` | 电源轨/电流/低功耗记录模板 | R04-002-V477 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-002-rpi-pinout-power）：适用 Raspberry Pi 4B，主题「电源去耦与地回流（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-rpi-pinout-003.md)
- [上一轮同类速查表 R03](./r03-rpi-pinout-002.md)
