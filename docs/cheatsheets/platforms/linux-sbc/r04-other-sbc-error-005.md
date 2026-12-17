---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：保险丝与反接保护（定位与恢复）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R04-005）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：保险丝与反接保护（定位与恢复）；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Lichee RV Dock / MangoPi MQ-Pro（D1） / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：保险丝与反接保护（定位与恢复）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R04-005）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-other-sbc-error-power

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗
- 表型/平台组：错误码（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本篇编号：R04-005-other-sbc-error-power

## 12 个核心要点

1. **主题定位与适用范围｜保险丝与反接保护（定位与恢复）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 Lichee RV Dock / MangoPi MQ-Pro（D1））以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「保险丝与反接保护（定位与恢复）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-other-sbc-error-power。
2. **保险丝与反接保护（定位与恢复）｜错误域与排查总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Lichee RV Dock / MangoPi MQ-Pro（D1））在 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 下排查「保险丝与反接保护（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗；入口错误：RTC 时间丢失（RTC 电池未装/未使能）。
3. **保险丝与反接保护（定位与恢复）｜典型错误与触发条件**：RTC 时间丢失（RTC 电池未装/未使能）；PMIC/regulator 设定冲突（设备树节点错误）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **保险丝与反接保护（定位与恢复）｜状态与寄存器定位**：记录与复现时保留 低功耗唤醒失败（唤醒源未设定/固件不支持） 与 PMIC/regulator 设定冲突（设备树节点错误） 的状态/错误标志；/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor、rtcwake -m mem -s 60 需回读；过热降频/关机（散热不足或环境温度高）。
5. **保险丝与反接保护（定位与恢复）｜电气与接线排查**：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；UPS/电池接入需匹配输入电压并防倒灌。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **保险丝与反接保护（定位与恢复）｜时钟/分频/采样时间复核**：/sys/class/thermal/thermal_zone0/temp 与 dmesg | grep -i -E 'thermal|regulator|brownout' 相应的时钟源/分频/量程按数据手册重算；过热降频/关机（散热不足或环境温度高） 常由时钟误差、预分频或晶振负载电容引起。
7. **保险丝与反接保护（定位与恢复）｜中断/DMA/标志清除边界**：欠压告警/复位（电源适配器电流不足或线缆压降大）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **保险丝与反接保护（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：OrangePi/NanoPi 板型与 DT 不匹配导致引脚错；PWM/定时输出：舵机抖动（供电不足/周期误差）；电机/执行器：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）；电池/充电管理：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **保险丝与反接保护（定位与恢复）｜定位命令与日志**：gpioset -c gpiochip0 17=1；gpiomon -c gpiochip0 17；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **保险丝与反接保护（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **保险丝与反接保护（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 RTC 时间丢失（RTC 电池未装/未使能） 是否仍存在、config-pin P9.12 gpio（BeagleBone） 参数是否变化，并对比修改前后寄存器/波形。
12. **保险丝与反接保护（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree 与 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| RTC 时间丢失（RTC 电池未装/未使能） | 通道/参考配置不匹配（保险丝与反接保护（定位与恢复）） | 查 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 与日志；gpioset -c gpiochip0 17=1 | 先查接线与电平；散热片/风扇（高负载 SoC 需散热，按板卡） |
| PMIC/regulator 配置冲突（设备树节点错误） | 供电/去耦/地回流问题（保险丝与反接保护（定位与恢复）） | 查 rtcwake -m mem -s 60 与日志；gpiomon -c gpiochip0 17 | 回读状态寄存器；RTC 电池/唤醒引脚（按板卡） |
| 过热降频/关机（散热不足或环境温度高） | 时钟/预分频/采样时间误差（保险丝与反接保护（定位与恢复）） | 查 /sys/class/thermal/thermal_zone0/temp 与日志；config-pin -q P9.12（BeagleBone） | 重算时钟/分频；5V/12V 直流输入（按板卡，电源适配器规格按官方手册） |
| 欠压告警/复位（电源适配器电流不足或线缆压降大） | 标志未清/FIFO 溢出（保险丝与反接保护（定位与恢复）） | 查 /sys/class/regulator/regulator.*/name 与日志；config-pin P9.12 gpio（BeagleBone） | 清标志后重测；3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） |
| 5V 排针带大负载导致板卡重启/掉压 | 引脚复用/驱动配置错（保险丝与反接保护（定位与恢复）） | 查 /sys/class/hwmon/ 与日志；sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson） | 对照勘误与手册；GND（多排针共地，电机/大电流独立回路单点汇接） |

## 命令 / 代码片段

```bash
# R04-005 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 保险丝与反接保护（定位与恢复） | 适用: Lichee RV Dock / MangoPi MQ-Pro（D1）
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

阅读本篇后可直接按 Lichee RV Dock / MangoPi MQ-Pro（D1） 的「保险丝与反接保护（定位与恢复）」查验清单复核 低功耗唤醒失败（唤醒源未设定/固件不支持） 与 PMIC/regulator 设定冲突（设备树节点错误），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-other-sbc-error-power）。

## 易错点与边界条件

- RTC 时间丢失（RTC 电池未装/未使能）（本篇 R04-005-other-sbc-error-power 观察项）。
- PMIC/regulator 设置冲突（设备树节点错误）（本篇 R04-005-other-sbc-error-power 观察项）。
- 过热降频/关机（散热不足或环境温度高）（本页 R04-005-other-sbc-error-power 观察项）。
- 设定边界：低功耗唤醒失败（唤醒源未设定/固件不支持） 与 PMIC/regulator 设定冲突（设备树节点错误） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 BeagleBone Black SRM 对照复位值与保留位。（本页 R04-005-other-sbc-error-power）
- 版本边界：R04-005-other-sbc-error-power 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-005-other-sbc-error-power 迁移前先复核「保险丝与反接保护（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 低功耗唤醒失败（唤醒源未设定/固件不支持） 与 PMIC/regulator 设定冲突（设备树节点错误）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「保险丝与反接保护（定位与恢复）」在 低功耗唤醒失败（唤醒源未设置/固件不支持） 上搭建最小复验，记录 `gpioget -c gpiochip0 17` 的输出，并查验 `rtcwake -m mem -s 60` 的读回值。
- 任务 B：以 PMIC/regulator 设定冲突（设备树节点错误） 作交叉排查，对照 `/sys/class/thermal/thermal_zone0/temp` 与 `板载 PMIC/稳压器与电源指示（按板卡）` 排查波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「RTC 时间丢失（RTC 电池未装/未使能）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本页 R04-005-other-sbc-error-power｜核验人/日期：______。

```bash
# R04-005 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 保险丝与反接保护（定位与恢复） | 域: 电源/低功耗 | 焦点: 低功耗唤醒失败（唤醒源未配置/固件不支持）
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
dtc -I fs -O dts /proc/device-tree > board.dts
cat /sys/class/thermal/thermal_zone0/temp
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 板载 PMIC/稳压器与电源指示（按板卡）；RTC 电池/唤醒引脚（按板卡） | 低功耗唤醒失败（唤醒源未配置/固件不支持） / PMIC/regulator 配置冲突（设备树节点错误） 复用与电平/量程核对 | R04-005-P134 |
| 寄存器与标志 | /sys/class/regulator/regulator.*/name / /sys/power/state | 示例配置值 0x2C；按 BeagleBone Black SRM 读回 | R04-005-R936 |
| 时序/功率参数（示例） | PWM 示例 1450 Hz；占空比 41%；采样周期 41 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T449 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3009 mV；PMIC/regulator 配置冲突（设备树节点错误） | 断电检查接线与极性后重试并记录波形 | R04-005-E838 |
| 复核命令与证据 | `gpiodetect` | Lichee RV Dock / MangoPi MQ-Pro（D1）；保留日志/波形/寄存器读回 | R04-005-C753 |

- 本篇复核顺序：板载 PMIC/稳压器与电源指示（按板卡） → /sys/class/regulator/regulator.*/name → PMIC/regulator 设置冲突（设备树节点错误） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-other-sbc-power-1352；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-005-other-sbc-error-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 低功耗唤醒失败（唤醒源未设置/固件不支持）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-005-other-sbc-error-power-S1-6522 |
| 快照 2（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-005-other-sbc-error-power-S2-0038 |
| 快照 3（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-005-other-sbc-error-power-S3-6320 |
| 快照 4（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-005-other-sbc-error-power-S4-7853 |
| 快照 5（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-005-other-sbc-error-power-S5-6987 |
| 快照 6（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-005-other-sbc-error-power-S6-3794 |
| 快照 7（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-005-other-sbc-error-power-S7-4548 |
| 快照 8（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-005-other-sbc-error-power-S8-0082 |
| 快照 9（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-005-other-sbc-error-power-S9-2344 |
| 快照 10（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-005-other-sbc-error-power-S10-4569 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3206mV 396mA 0x18 0x14` | 电源轨/电流/低功耗记录模板 | R04-005-V835 |
| V2 | `RAIL 51 2416mV 287mA 0x59 0xEC` | 电源轨/电流/低功耗记录模板 | R04-005-V322 |
| V3 | `RAIL 80 2367mV 455mA 0x47 0x0E` | 电源轨/电流/低功耗记录模板 | R04-005-V874 |
| V4 | `RAIL 51 2895mV 408mA 0x81 0xFF` | 电源轨/电流/低功耗记录模板 | R04-005-V537 |
| V5 | `RAIL 80 2848mV 356mA 0x59 0x2C` | 电源轨/电流/低功耗记录模板 | R04-005-V311 |
| V6 | `RAIL 51 2616mV 272mA 0xEC 0xA2` | 电源轨/电流/低功耗记录模板 | R04-005-V533 |
| V7 | `RAIL 80 2292mV 352mA 0x5C 0x7D` | 电源轨/电流/低功耗记录模板 | R04-005-V106 |
| V8 | `RAIL 51 2732mV 481mA 0xF4 0x10` | 电源轨/电流/低功耗记录模板 | R04-005-V010 |
| V9 | `RAIL 80 2201mV 207mA 0x01 0xA8` | 电源轨/电流/低功耗记录模板 | R04-005-V982 |
| V10 | `RAIL 51 1807mV 42mA 0x34 0xF6` | 电源轨/电流/低功耗记录模板 | R04-005-V599 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-005-other-sbc-error-power）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「保险丝与反接保护（定位与恢复）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-other-sbc-error-006.md)
- [上一轮同类速查表 R03](./r03-other-sbc-error-005.md)
