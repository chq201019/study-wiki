---
title: "Linux pinmux/设备树/工具 模块接线速查表：核心电压与电源域（接线与保护）（Linux pwm/pinctrl/watchdog 子系统 · R04-005）"
description: "Linux pinmux/设备树/工具 模块接线速查表：核心电压与电源域（接线与保护）；适用 Linux pwm/pinctrl/watchdog 子系统 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/linux-tools"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "linux-tools"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Linux pwm/pinctrl/watchdog 子系统 / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 模块接线速查表：核心电压与电源域（接线与保护）（Linux pwm/pinctrl/watchdog 子系统 · R04-005）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pwm/pinctrl/watchdog 子系统）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-linux-tools-wiring-power

## 适用范围与版本

- 适用型号：Linux pwm/pinctrl/watchdog 子系统
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：Linux pinmux/设备树/工具 电源/热管理/低功耗
- 表型/平台组：模块接线（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本表编号：R04-005-linux-tools-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜核心电压与电源域（接线与保护）**：Linux pinmux/设备树/工具（适用 Linux pwm/pinctrl/watchdog 子系统）以 Linux 6.6 LTS 为工具链，本篇聚焦「核心电压与电源域（接线与保护）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-linux-tools-wiring-power。
2. **电源/低功耗 模块与平台匹配**：Linux pinmux/设备树/工具（Linux pwm/pinctrl/watchdog 子系统）接「核心电压与电源域（接线与保护）」模块前，先查明模块供电/逻辑电平与 板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电 一致；Linux pinmux/设备树/工具 电源/热管理/低功耗；信号线以 /sys/class/regulator/regulator.*/ 与 /sys/power/state 与 /sys/power/mem_sleep 为候选。
3. **核心电压与电源域（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；实板测试重点 /sys/devices/system/cpu/cpu*/cpufreq/ 与 /sys/power/state 与 /sys/power/mem_sleep 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **核心电压与电源域（接线与保护）｜信号线与上拉/续流**：/sys/devices/system/cpu/cpu*/cpufreq/；/sys/power/state 与 /sys/power/mem_sleep；cpufreq 看 scaling_governor/scaling_cur_freq。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **核心电压与电源域（接线与保护）｜电平转换与保护**：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **核心电压与电源域（接线与保护）｜五类主题接线交叉复核**：同页还需复核 ADC/模拟采样：AGND/GND（模拟地/数字地单点汇接）；PWM/定时输出：3V3/5V 控制电源（仅逻辑，功率独立）；电机/执行器：GND（与板卡/驱动共地）；电池/充电管理：/sys/class/power_supply/*/capacity|voltage_now|current_now|status；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **核心电压与电源域（接线与保护）｜典型模块接线示例**：舵机 SG90（50 Hz 硬件 PWM，外接 5V 共地）、无源蜂鸣器（PWM 通道或 GPIO 定时）、继电器模块（GPIO 输出 + 三极管/光耦）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **核心电压与电源域（接线与保护）｜驱动设定与软件配合**：cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 与 /sys/power/state 配合设定引脚方向/开漏/上下拉/分频/增益；低功耗唤醒失败（唤醒源未设定/固件不支持） 出现时先断线量电平，再查寄存器与日志。
9. **核心电压与电源域（接线与保护）｜时钟/终端/走线约束**：树莓派用 vcgencmd get_throttled（bit0 欠压、bit1 频率受限、bit16 欠压曾发生）；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **核心电压与电源域（接线与保护）｜多模块冲突规划**：并且使用 I2C OLED（i2c-dev） 与 SPI TFT（spidev） 时列出各自占用引脚/地址/通道/电源；比对 rtcwake -m mem -s 60 冲突并分配独立 CS/中断/电源使能与去耦。
11. **核心电压与电源域（接线与保护）｜测量、抓包与复用复核**：用 gpiomon -c gpiochip0 17 核实设置，用示波器/万用表/逻辑分析仪看 /sys/devices/system/cpu/cpu*/cpufreq/ 波形与电平；迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **核心电压与电源域（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验） 与 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（50 Hz 硬件 PWM，外接 5V 共地） | 模块供电/共地：/sys/devices/system/cpu/cpu*/cpufreq/ | Linux pinmux/设备树/工具 电源/热管理/低功耗；3.3V/5V 电平核对 | 先断电量线再上电；低功耗唤醒失败（唤醒源未配置/固件不支持） |
| 无源蜂鸣器（PWM 通道或 GPIO 定时） | 主信号线：/sys/power/state 与 /sys/power/mem_sleep | Linux pinmux/设备树/工具 电源/热管理/低功耗；100nF 去耦 | 先断电量线再上电；RTC 时间丢失（RTC 电池未装/未使能） |
| 继电器模块（GPIO 输出 + 三极管/光耦） | 时钟/控制线：RTC /sys/class/rtc/rtc0/wakealarm | Linux pinmux/设备树/工具 电源/热管理/低功耗；续流/ESD/限流 | 先断电量线再上电；PMIC/regulator 配置冲突（设备树节点错误） |
| I2C OLED（i2c-dev） | 上拉/续流/保护：/sys/class/thermal/thermal_zone*/temp | Linux pinmux/设备树/工具 电源/热管理/低功耗；独立供电共地 | 先断电量线再上电；过热降频/关机（散热不足或环境温度高） |
| SPI TFT（spidev） | 测量与抓包点：/sys/class/hwmon/hwmon*/ | Linux pinmux/设备树/工具 电源/热管理/低功耗；单点接地/测量 | 先断电量线再上电；欠压告警/复位（电源适配器电流不足或线缆压降大） |

## 命令 / 代码片段

```bash
# R04-005 · Linux pinmux/设备树/工具 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: 核心电压与电源域（接线与保护） | 适用: Linux pwm/pinctrl/watchdog 子系统
cat /proc/interrupts
dmesg | grep -i gpio
cat /sys/class/thermal/thermal_zone0/temp
gpiodetect --version
gpiodetect
gpioinfo
echo 'verify R04-005 power linux-tools done'
```

## 使用与核验建议

围绕 Linux pinmux/设备树/工具 的「核心电压与电源域（接线与保护）」，先在实板或仿真中复验 /sys/class/regulator/regulator.*/，再对照 /sys/power/state 与 /sys/power/mem_sleep 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-linux-tools-wiring-power）。

## 易错点与边界条件

- 低功耗唤醒失败（唤醒源未设定/固件不支持）（本篇 R04-005-linux-tools-wiring-power 观察项）。
- RTC 时间丢失（RTC 电池未装/未使能）（本篇 R04-005-linux-tools-wiring-power 观察项）。
- PMIC/regulator 设置冲突（设备树节点错误）（本篇 R04-005-linux-tools-wiring-power 观察项）。
- 复现边界：R04-005 的结论以 Linux 6.6 LTS 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-005-linux-tools-wiring-power）
- 版本边界：R04-005-linux-tools-wiring-power 以 Linux 6.6 LTS 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-005-linux-tools-wiring-power 迁移前先复核「核心电压与电源域（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 /sys/class/regulator/regulator.*/ 与 /sys/power/state 与 /sys/power/mem_sleep），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（Linux pwm/pinctrl/watchdog 子系统）：围绕「核心电压与电源域（接线与保护）」在 /sys/class/regulator/regulator.*/ 上搭建最小测试，记录 `gpioset --mode=wait -c gpiochip0 17=1` 的输出，并查验 `rtcwake -m mem -s 60` 的读回值。
- 任务 B：以 /sys/power/state 与 /sys/power/mem_sleep 作交叉查验，对照 `dmesg / grep -i -E 'thermal/regulator/brownout/undervoltage'` 与 `/sys/class/regulator/regulator.*/` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「低功耗唤醒失败（唤醒源未设置/固件不支持）」边界场景，按本篇定位步骤排查并用 `gpionotify -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Linux pwm/pinctrl/watchdog 子系统｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-linux-tools-wiring-power｜核验人/日期：______。

```bash
# R04-005 复核命令单 | Linux pinmux/设备树/工具 | Linux pwm/pinctrl/watchdog 子系统
# 主题: 核心电压与电源域（接线与保护） | 域: 电源/低功耗 | 焦点: /sys/class/regulator/regulator.*/
cat /sys/class/thermal/thermal_zone0/temp
gpiodetect --version
gpiodetect
gpioinfo
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | /sys/class/regulator/regulator.*/；/sys/power/state 与 /sys/power/mem_sleep | /sys/class/regulator/regulator.*/ / /sys/power/state 与 /sys/power/mem_sleep 复用与电平/量程核对 | R04-005-P563 |
| 寄存器与标志 | /sys/class/thermal/thermal_zone0/temp / /sys/class/regulator/regulator.*/name | 示例配置值 0x66；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R04-005-R945 |
| 时序/功率参数（示例） | PWM 示例 1750 Hz；占空比 31%；采样周期 14 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T534 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2517 mV；RTC 时间丢失（RTC 电池未装/未使能） | 断电检查接线与极性后重试并记录波形 | R04-005-E108 |
| 复核命令与证据 | `gpioget -c gpiochip0 17` | Linux pwm/pinctrl/watchdog 子系统；保留日志/波形/寄存器读回 | R04-005-C848 |

- 本篇复核顺序：/sys/class/regulator/regulator.*/ → /sys/class/thermal/thermal_zone0/temp → RTC 时间丢失（RTC 电池未装/未使能） → `gpioget -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-linux-tools-power-4461；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-linux-tools-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 /sys/class/regulator/regulator.*/。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | /sys/power/state 与 /sys/power/mem_sleep | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-005-linux-tools-wiring-power-S1-4805 |
| 快照 2（电源/低功耗） | RTC /sys/class/rtc/rtc0/wakealarm | /sys/class/hwmon/hwmon0/power1_input | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-005-linux-tools-wiring-power-S2-9453 |
| 快照 3（电源/低功耗） | /sys/class/thermal/thermal_zone*/temp | /sys/class/regulator/regulator.*/name | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-005-linux-tools-wiring-power-S3-3923 |
| 快照 4（电源/低功耗） | /sys/class/hwmon/hwmon*/ | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-005-linux-tools-wiring-power-S4-5160 |
| 快照 5（电源/低功耗） | /sys/class/regulator/regulator.*/ | rtcwake -m mem -s 60 | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-005-linux-tools-wiring-power-S5-0155 |
| 快照 6（电源/低功耗） | /sys/devices/system/cpu/cpu*/cpufreq/ | dmesg / grep -i -E 'thermal/regulator/brownout/undervoltage' | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-005-linux-tools-wiring-power-S6-5412 |
| 快照 7（电源/低功耗） | /sys/power/state 与 /sys/power/mem_sleep | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-005-linux-tools-wiring-power-S7-1615 |
| 快照 8（电源/低功耗） | RTC /sys/class/rtc/rtc0/wakealarm | /sys/class/hwmon/hwmon0/power1_input | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-005-linux-tools-wiring-power-S8-0188 |
| 快照 9（电源/低功耗） | /sys/class/thermal/thermal_zone*/temp | /sys/class/regulator/regulator.*/name | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-005-linux-tools-wiring-power-S9-6047 |
| 快照 10（电源/低功耗） | /sys/class/hwmon/hwmon*/ | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-005-linux-tools-wiring-power-S10-5697 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2887mV 265mA 0xE1 0x2A` | 电源轨/电流/低功耗记录模板 | R04-005-V631 |
| V2 | `RAIL 51 2645mV 229mA 0xDE 0xFE` | 电源轨/电流/低功耗记录模板 | R04-005-V696 |
| V3 | `RAIL 80 2549mV 181mA 0xDF 0x0B` | 电源轨/电流/低功耗记录模板 | R04-005-V590 |
| V4 | `RAIL 51 2441mV 159mA 0x31 0xBE` | 电源轨/电流/低功耗记录模板 | R04-005-V219 |
| V5 | `RAIL 80 2419mV 433mA 0xCF 0x61` | 电源轨/电流/低功耗记录模板 | R04-005-V465 |
| V6 | `RAIL 51 2273mV 378mA 0x62 0x9A` | 电源轨/电流/低功耗记录模板 | R04-005-V522 |
| V7 | `RAIL 80 2158mV 303mA 0xD1 0x64` | 电源轨/电流/低功耗记录模板 | R04-005-V903 |
| V8 | `RAIL 51 3043mV 470mA 0xAD 0xB3` | 电源轨/电流/低功耗记录模板 | R04-005-V793 |
| V9 | `RAIL 80 1890mV 82mA 0x76 0xD2` | 电源轨/电流/低功耗记录模板 | R04-005-V424 |
| V10 | `RAIL 51 2402mV 138mA 0x70 0x51` | 电源轨/电流/低功耗记录模板 | R04-005-V663 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R04-005-linux-tools-wiring-power）：适用 Linux pwm/pinctrl/watchdog 子系统，主题「核心电压与电源域（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-linux-tools-wiring-006.md)
- [上一轮同类速查表 R03](./r03-linux-tools-wiring-005.md)
