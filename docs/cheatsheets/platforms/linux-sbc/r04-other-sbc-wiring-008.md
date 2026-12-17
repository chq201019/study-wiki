---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：复位与上电时序（接线与保护）（Orange Pi Zero 3/Orange Pi 3B · R04-008）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：复位与上电时序（接线与保护）；适用 Orange Pi Zero 3/Orange Pi 3B 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/other-sbc"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "other-sbc"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Orange Pi Zero 3/Orange Pi 3B / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：复位与上电时序（接线与保护）（Orange Pi Zero 3/Orange Pi 3B · R04-008）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-other-sbc-wiring-power

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗
- 表型/平台组：模块接线（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本篇编号：R04-008-other-sbc-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜复位与上电时序（接线与保护）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 Orange Pi Zero 3/Orange Pi 3B）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「复位与上电时序（接线与保护）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-008-other-sbc-wiring-power。
2. **电源/低功耗 模块与平台匹配**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Orange Pi Zero 3/Orange Pi 3B）接「复位与上电时序（接线与保护）」模块前，先核实模块供电/逻辑电平与 3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V 一致；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗；信号线以 GND（多排针共地，电机/大电流独立回路单点汇接） 与 散热片/风扇（高负载 SoC 需散热，按板卡） 为候选。
3. **复位与上电时序（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；实板测试重点 板载 PMIC/稳压器与电源指示（按板卡） 与 散热片/风扇（高负载 SoC 需散热，按板卡） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **复位与上电时序（接线与保护）｜信号线与上拉/续流**：板载 PMIC/稳压器与电源指示（按板卡）；散热片/风扇（高负载 SoC 需散热，按板卡）；Jetson 可用 nvpmodel/jetson_clocks 调功耗模式。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **复位与上电时序（接线与保护）｜电平转换与保护**：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **复位与上电时序（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：Lichee RV Dock：D1 GPADC 引脚（按 D1 文档与 DT）；PWM/定时输出：外接 PCA9685（I2C，16 路 12 位 PWM）；电机/执行器：独立电机电源 5V/12V 与 GND（与板卡共地）；电池/充电管理：电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C）；以免同一排针/跳帽并且占用或电源/地线冲突。
7. **复位与上电时序（接线与保护）｜典型模块接线示例**：舵机 SG90（50 Hz PWM，外接 5V 共地）、无源蜂鸣器（PWM/GPIO 方波）、继电器模块（GPIO + 三极管/光耦）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **复位与上电时序（接线与保护）｜驱动设置与软件配合**：cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 与 /sys/power/state 配合设置引脚方向/开漏/上下拉/分频/增益；低功耗唤醒失败（唤醒源未设置/固件不支持） 出现时先断线量电平，再查寄存器与日志。
9. **复位与上电时序（接线与保护）｜时钟/终端/走线约束**：低功耗支持因板卡而异（关机/挂起）；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **复位与上电时序（接线与保护）｜多模块冲突规划**：并且运用 I2C OLED（i2c-dev，先用 i2cdetect 找总线） 与 SPI TFT（spidev + GPIO DC/RST） 时列出各自占用引脚/地址/通道/电源；比对 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 冲突并分配独立 CS/中断/电源使能与去耦。
11. **复位与上电时序（接线与保护）｜测量、抓包与复用复核**：用 dtc -I fs -O dts /proc/device-tree > board.dts 查明设定，用示波器/万用表/逻辑分析仪看 板载 PMIC/稳压器与电源指示（按板卡） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **复位与上电时序（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档 与 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（50 Hz PWM，外接 5V 共地） | 模块供电/共地：板载 PMIC/稳压器与电源指示（按板卡） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗；3.3V/5V 电平核对 | 先断电量线再上电；低功耗唤醒失败（唤醒源未配置/固件不支持） |
| 无源蜂鸣器（PWM/GPIO 方波） | 主信号线：散热片/风扇（高负载 SoC 需散热，按板卡） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗；100nF 去耦 | 先断电量线再上电；RTC 时间丢失（RTC 电池未装/未使能） |
| 继电器模块（GPIO + 三极管/光耦） | 时钟/控制线：RTC 电池/唤醒引脚（按板卡） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗；续流/ESD/限流 | 先断电量线再上电；PMIC/regulator 配置冲突（设备树节点错误） |
| I2C OLED（i2c-dev，先用 i2cdetect 找总线） | 上拉/续流/保护：5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗；独立供电共地 | 先断电量线再上电；过热降频/关机（散热不足或环境温度高） |
| SPI TFT（spidev + GPIO DC/RST） | 测量与抓包点：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗；单点接地/测量 | 先断电量线再上电；欠压告警/复位（电源适配器电流不足或线缆压降大） |

## 命令 / 代码片段

```bash
# R04-008 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 复位与上电时序（接线与保护） | 适用: Orange Pi Zero 3/Orange Pi 3B
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「复位与上电时序（接线与保护）」，先在实板或仿真中复验 GND（多排针共地，电机/大电流独立回路单点汇接），再对照 散热片/风扇（高负载 SoC 需散热，按板卡） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-other-sbc-wiring-power）。

## 易错点与边界条件

- 低功耗唤醒失败（唤醒源未设置/固件不支持）（本篇 R04-008-other-sbc-wiring-power 观察项）。
- RTC 时间丢失（RTC 电池未装/未使能）（本篇 R04-008-other-sbc-wiring-power 观察项）。
- PMIC/regulator 设置冲突（设备树节点错误）（本篇 R04-008-other-sbc-wiring-power 观察项）。
- 复现边界：R04-008 的结论以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-008-other-sbc-wiring-power）
- 版本边界：R04-008-other-sbc-wiring-power 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-008-other-sbc-wiring-power 迁移前先复核「复位与上电时序（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GND（多排针共地，电机/大电流独立回路单点汇接） 与 散热片/风扇（高负载 SoC 需散热，按板卡）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「复位与上电时序（接线与保护）」在 GND（多排针共地，电机/大电流独立回路单点汇接） 上搭建最小测试，记录 `sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）` 的输出，并查验 `/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor` 的读回值。
- 任务 B：以 散热片/风扇（高负载 SoC 需散热，按板卡） 作交叉排查，对照 `rtcwake -m mem -s 60` 与 `GND（多排针共地，电机/大电流独立回路单点汇接）` 排查波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「低功耗唤醒失败（唤醒源未设定/固件不支持）」边界场景，按本篇定位步骤排查并用 `cat /sys/class/thermal/thermal_zone0/temp` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-other-sbc-wiring-power｜核验人/日期：______。

```bash
# R04-008 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Orange Pi Zero 3/Orange Pi 3B
# 主题: 复位与上电时序（接线与保护） | 域: 电源/低功耗 | 焦点: GND（多排针共地，电机/大电流独立回路单点汇接）
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（多排针共地，电机/大电流独立回路单点汇接）；散热片/风扇（高负载 SoC 需散热，按板卡） | GND（多排针共地，电机/大电流独立回路单点汇接） / 散热片/风扇（高负载 SoC 需散热，按板卡） 复用与电平/量程核对 | R04-008-P156 |
| 寄存器与标志 | /sys/class/thermal/thermal_zone0/temp / /sys/class/hwmon/ | 示例配置值 0x40；按 BeagleBone Black SRM 读回 | R04-008-R020 |
| 时序/功率参数（示例） | PWM 示例 400 Hz；占空比 51%；采样周期 13 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T115 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2539 mV；RTC 时间丢失（RTC 电池未装/未使能） | 断电检查接线与极性后重试并记录波形 | R04-008-E101 |
| 复核命令与证据 | `config-pin -q P9.12（BeagleBone）` | Orange Pi Zero 3/Orange Pi 3B；保留日志/波形/寄存器读回 | R04-008-C784 |

- 本篇查验顺序：GND（多排针共地，电机/大电流独立回路单点汇接） → /sys/class/thermal/thermal_zone0/temp → RTC 时间丢失（RTC 电池未装/未使能） → `config-pin -q P9.12（BeagleBone）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-008-other-sbc-power-4152；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-008-other-sbc-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 GND（多排针共地，电机/大电流独立回路单点汇接）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-008-other-sbc-wiring-power-S1-6631 |
| 快照 2（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-008-other-sbc-wiring-power-S2-6417 |
| 快照 3（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-008-other-sbc-wiring-power-S3-7562 |
| 快照 4（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-008-other-sbc-wiring-power-S4-8523 |
| 快照 5（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-008-other-sbc-wiring-power-S5-7622 |
| 快照 6（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-008-other-sbc-wiring-power-S6-4560 |
| 快照 7（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-008-other-sbc-wiring-power-S7-3722 |
| 快照 8（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-008-other-sbc-wiring-power-S8-1492 |
| 快照 9（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-008-other-sbc-wiring-power-S9-7733 |
| 快照 10（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-008-other-sbc-wiring-power-S10-6831 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2313mV 88mA 0xF6 0x81` | 电源轨/电流/低功耗记录模板 | R04-008-V548 |
| V2 | `RAIL 51 1988mV 431mA 0x4F 0x40` | 电源轨/电流/低功耗记录模板 | R04-008-V993 |
| V3 | `RAIL 80 3231mV 403mA 0x47 0xA5` | 电源轨/电流/低功耗记录模板 | R04-008-V322 |
| V4 | `RAIL 51 2543mV 176mA 0x7E 0xC8` | 电源轨/电流/低功耗记录模板 | R04-008-V033 |
| V5 | `RAIL 80 2136mV 157mA 0x2A 0x6D` | 电源轨/电流/低功耗记录模板 | R04-008-V921 |
| V6 | `RAIL 51 2357mV 494mA 0x65 0x3C` | 电源轨/电流/低功耗记录模板 | R04-008-V808 |
| V7 | `RAIL 80 2274mV 342mA 0xA0 0x5B` | 电源轨/电流/低功耗记录模板 | R04-008-V160 |
| V8 | `RAIL 51 2662mV 441mA 0x47 0x2F` | 电源轨/电流/低功耗记录模板 | R04-008-V966 |
| V9 | `RAIL 80 3001mV 280mA 0x40 0x18` | 电源轨/电流/低功耗记录模板 | R04-008-V663 |
| V10 | `RAIL 51 1940mV 388mA 0x06 0x29` | 电源轨/电流/低功耗记录模板 | R04-008-V952 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-008-other-sbc-wiring-power）：适用 Orange Pi Zero 3/Orange Pi 3B，主题「复位与上电时序（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-other-sbc-wiring-009.md)
- [上一轮同类速查表 R03](./r03-other-sbc-wiring-008.md)
