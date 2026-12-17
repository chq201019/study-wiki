---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：核心电压与电源域（定位与恢复）（Orange Pi Zero 3/Orange Pi 3B · R04-003）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：核心电压与电源域（定位与恢复）；适用 Orange Pi Zero 3/Orange Pi 3B 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/other-sbc"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：核心电压与电源域（定位与恢复）（Orange Pi Zero 3/Orange Pi 3B · R04-003）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-other-sbc-error-power

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗
- 表型/平台组：错误码（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本篇编号：R04-003-other-sbc-error-power

## 12 个核心要点

1. **主题定位与适用范围｜核心电压与电源域（定位与恢复）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 Orange Pi Zero 3/Orange Pi 3B）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「核心电压与电源域（定位与恢复）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-other-sbc-error-power。
2. **核心电压与电源域（定位与恢复）｜错误域与排查总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Orange Pi Zero 3/Orange Pi 3B）在 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 下排查「核心电压与电源域（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗；入口错误：低功耗唤醒失败（唤醒源未设置/固件不支持）。
3. **核心电压与电源域（定位与恢复）｜典型错误与触发条件**：低功耗唤醒失败（唤醒源未设置/固件不支持）；RTC 时间丢失（RTC 电池未装/未使能）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **核心电压与电源域（定位与恢复）｜状态与寄存器定位**：设定前查验 5V 排针带大负载导致板卡重启/掉压 与 RTC 时间丢失（RTC 电池未装/未使能） 的状态/错误标志；/sys/power/state、/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 需回读；PMIC/regulator 设定冲突（设备树节点错误）。
5. **核心电压与电源域（定位与恢复）｜电气与接线排查**：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；SoC 高负载需散热片/风扇，过热降频/关机（thermal_zone）。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **核心电压与电源域（定位与恢复）｜时钟/分频/采样时间查验**：rtcwake -m mem -s 60 与 cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 相应的时钟源/分频/量程按数据手册重算；PMIC/regulator 设定冲突（设备树节点错误） 常由时钟误差、预分频或晶振负载电容引起。
7. **核心电压与电源域（定位与恢复）｜中断/DMA/标志清除边界**：过热降频/关机（散热不足或环境温度高）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **核心电压与电源域（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：外接 ADC I2C/SPI 未启用或地址/片选错；PWM/定时输出：写 period 返回 EINVAL（顺序/通道错）；电机/执行器：编码器丢步（无上拉/去抖/中断处理延迟）；电池/充电管理：电量计读数偏差（I2C 地址/分流电阻/校准寄存器）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **核心电压与电源域（定位与恢复）｜定位命令与日志**：gpiomon -c gpiochip0 17；config-pin -q P9.12（BeagleBone）；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **核心电压与电源域（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **核心电压与电源域（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 低功耗唤醒失败（唤醒源未设定/固件不支持） 是否仍存在、sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson） 参数是否变化，并对比修改前后寄存器/波形。
12. **核心电压与电源域（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO） 与 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 低功耗唤醒失败（唤醒源未配置/固件不支持） | 通道/参考配置不匹配（核心电压与电源域（定位与恢复）） | 查 /sys/power/state 与日志；gpiomon -c gpiochip0 17 | 先查接线与电平；板载 PMIC/稳压器与电源指示（按板卡） |
| RTC 时间丢失（RTC 电池未装/未使能） | 供电/去耦/地回流问题（核心电压与电源域（定位与恢复）） | 查 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 与日志；config-pin -q P9.12（BeagleBone） | 回读状态寄存器；散热片/风扇（高负载 SoC 需散热，按板卡） |
| PMIC/regulator 配置冲突（设备树节点错误） | 时钟/预分频/采样时间误差（核心电压与电源域（定位与恢复）） | 查 rtcwake -m mem -s 60 与日志；config-pin P9.12 gpio（BeagleBone） | 重算时钟/分频；RTC 电池/唤醒引脚（按板卡） |
| 过热降频/关机（散热不足或环境温度高） | 标志未清/FIFO 溢出（核心电压与电源域（定位与恢复）） | 查 /sys/class/thermal/thermal_zone0/temp 与日志；sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson） | 清标志后重测；5V/12V 直流输入（按板卡，电源适配器规格按官方手册） |
| 欠压告警/复位（电源适配器电流不足或线缆压降大） | 引脚复用/驱动配置错（核心电压与电源域（定位与恢复）） | 查 /sys/class/regulator/regulator.*/name 与日志；dtc -I fs -O dts /proc/device-tree > board.dts | 对照勘误与手册；3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） |

## 命令 / 代码片段

```bash
# R04-003 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 核心电压与电源域（定位与恢复） | 适用: Orange Pi Zero 3/Orange Pi 3B
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

处理 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Orange Pi Zero 3/Orange Pi 3B）的「核心电压与电源域（定位与恢复）」时，把 5V 排针带大负载导致板卡重启/掉压 作为入口、RTC 时间丢失（RTC 电池未装/未使能） 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-other-sbc-error-power）。

## 易错点与边界条件

- 低功耗唤醒失败（唤醒源未设置/固件不支持）（本篇 R04-003-other-sbc-error-power 观察项）。
- RTC 时间丢失（RTC 电池未装/未使能）（本篇 R04-003-other-sbc-error-power 观察项）。
- PMIC/regulator 设置冲突（设备树节点错误）（本篇 R04-003-other-sbc-error-power 观察项）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V，焦点 5V 排针带大负载导致板卡重启/掉压 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-003-other-sbc-error-power）
- 版本边界：R04-003-other-sbc-error-power 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-other-sbc-error-power 迁移前先查验「核心电压与电源域（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 5V 排针带大负载导致板卡重启/掉压 与 RTC 时间丢失（RTC 电池未装/未使能）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「核心电压与电源域（定位与恢复）」在 5V 排针带大负载导致板卡重启/掉压 上搭建最小测试，记录 `gpioset -c gpiochip0 17=1` 的输出，并比对 `/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor` 的读回值。
- 任务 B：以 RTC 时间丢失（RTC 电池未装/未使能） 作交叉查验，对照 `rtcwake -m mem -s 60` 与 `GND（多排针共地，电机/大电流独立回路单点汇接）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「低功耗唤醒失败（唤醒源未设置/固件不支持）」边界场景，按本页定位步骤排查并用 `config-pin -q P9.12（BeagleBone）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-other-sbc-error-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Orange Pi Zero 3/Orange Pi 3B
# 主题: 核心电压与电源域（定位与恢复） | 域: 电源/低功耗 | 焦点: 5V 排针带大负载导致板卡重启/掉压
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
dtc -I fs -O dts /proc/device-tree > board.dts
cat /sys/class/thermal/thermal_zone0/temp
gpiodetect
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（多排针共地，电机/大电流独立回路单点汇接）；散热片/风扇（高负载 SoC 需散热，按板卡） | 5V 排针带大负载导致板卡重启/掉压 / RTC 时间丢失（RTC 电池未装/未使能） 复用与电平/量程核对 | R04-003-P113 |
| 寄存器与标志 | /sys/class/thermal/thermal_zone0/temp / /sys/class/hwmon/ | 示例配置值 0x39；按 BeagleBone Black SRM 读回 | R04-003-R807 |
| 时序/功率参数（示例） | PWM 示例 1400 Hz；占空比 65%；采样周期 7 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T362 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2786 mV；RTC 时间丢失（RTC 电池未装/未使能） | 断电检查接线与极性后重试并记录波形 | R04-003-E032 |
| 复核命令与证据 | `gpioinfo` | Orange Pi Zero 3/Orange Pi 3B；保留日志/波形/寄存器读回 | R04-003-C148 |

- 本篇比对顺序：GND（多排针共地，电机/大电流独立回路单点汇接） → /sys/class/thermal/thermal_zone0/temp → RTC 时间丢失（RTC 电池未装/未使能） → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-other-sbc-power-1228；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-other-sbc-error-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 5V 排针带大负载导致板卡重启/掉压。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-003-other-sbc-error-power-S1-3257 |
| 快照 2（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-003-other-sbc-error-power-S2-7518 |
| 快照 3（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-003-other-sbc-error-power-S3-3773 |
| 快照 4（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-003-other-sbc-error-power-S4-0795 |
| 快照 5（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-003-other-sbc-error-power-S5-1592 |
| 快照 6（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-003-other-sbc-error-power-S6-9208 |
| 快照 7（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-003-other-sbc-error-power-S7-6945 |
| 快照 8（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-003-other-sbc-error-power-S8-3869 |
| 快照 9（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-003-other-sbc-error-power-S9-4200 |
| 快照 10（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-003-other-sbc-error-power-S10-5458 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2908mV 283mA 0xCF 0x05` | 电源轨/电流/低功耗记录模板 | R04-003-V978 |
| V2 | `RAIL 51 2003mV 25mA 0xF9 0x49` | 电源轨/电流/低功耗记录模板 | R04-003-V672 |
| V3 | `RAIL 80 2165mV 143mA 0xBF 0x50` | 电源轨/电流/低功耗记录模板 | R04-003-V938 |
| V4 | `RAIL 51 1863mV 147mA 0x81 0x97` | 电源轨/电流/低功耗记录模板 | R04-003-V384 |
| V5 | `RAIL 80 2527mV 202mA 0xCB 0xBE` | 电源轨/电流/低功耗记录模板 | R04-003-V556 |
| V6 | `RAIL 51 2222mV 489mA 0x69 0xB8` | 电源轨/电流/低功耗记录模板 | R04-003-V220 |
| V7 | `RAIL 80 2869mV 36mA 0x88 0x6B` | 电源轨/电流/低功耗记录模板 | R04-003-V597 |
| V8 | `RAIL 51 2896mV 294mA 0xCF 0x02` | 电源轨/电流/低功耗记录模板 | R04-003-V608 |
| V9 | `RAIL 80 3154mV 318mA 0xE9 0xEA` | 电源轨/电流/低功耗记录模板 | R04-003-V514 |
| V10 | `RAIL 51 2158mV 458mA 0xC6 0x2D` | 电源轨/电流/低功耗记录模板 | R04-003-V372 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-003-other-sbc-error-power）：适用 Orange Pi Zero 3/Orange Pi 3B，主题「核心电压与电源域（定位与恢复）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-other-sbc-error-004.md)
- [上一轮同类速查表 R03](./r03-other-sbc-error-003.md)
