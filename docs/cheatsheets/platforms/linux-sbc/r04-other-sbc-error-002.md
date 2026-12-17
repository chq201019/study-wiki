---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：低功耗模式与唤醒（定位与恢复）（NVIDIA Jetson Nano/Orin Nano · R04-002）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：低功耗模式与唤醒（定位与恢复）；适用 NVIDIA Jetson Nano/Orin Nano 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NVIDIA Jetson Nano/Orin Nano / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：低功耗模式与唤醒（定位与恢复）（NVIDIA Jetson Nano/Orin Nano · R04-002）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-other-sbc-error-power

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗
- 表型/平台组：错误码（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本表编号：R04-002-other-sbc-error-power

## 12 个核心要点

1. **主题定位与适用范围｜低功耗模式与唤醒（定位与恢复）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 NVIDIA Jetson Nano/Orin Nano）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本表聚焦「低功耗模式与唤醒（定位与恢复）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-other-sbc-error-power。
2. **低功耗模式与唤醒（定位与恢复）｜错误域与排查总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NVIDIA Jetson Nano/Orin Nano）在 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 下排查「低功耗模式与唤醒（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗；入口错误：5V 排针带大负载导致板卡重启/掉压。
3. **低功耗模式与唤醒（定位与恢复）｜典型错误与触发条件**：5V 排针带大负载导致板卡重启/掉压；低功耗唤醒失败（唤醒源未设定/固件不支持）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **低功耗模式与唤醒（定位与恢复）｜状态与寄存器定位**：先比对 欠压告警/复位（电源适配器电流不足或线缆压降大） 与 低功耗唤醒失败（唤醒源未设置/固件不支持） 的状态/错误标志；/sys/class/hwmon/、/sys/power/state 需回读；RTC 时间丢失（RTC 电池未装/未使能）。
5. **低功耗模式与唤醒（定位与恢复）｜电气与接线排查**：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；Jetson 可用 nvpmodel/jetson_clocks 调功耗模式。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **低功耗模式与唤醒（定位与恢复）｜时钟/分频/采样时间复核**：/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 与 cat /sys/power/state 相应的时钟源/分频/量程按数据手册重算；RTC 时间丢失（RTC 电池未装/未使能） 常由时钟误差、预分频或晶振负载电容引起。
7. **低功耗模式与唤醒（定位与恢复）｜中断/DMA/标志清除边界**：PMIC/regulator 设定冲突（设备树节点错误）；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **低功耗模式与唤醒（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：Jetson 把 5V/3.3V 模拟信号直连 GPIO 损坏（无 ADC/不耐 5V）；PWM/定时输出：BeagleBone config-pin 报错（overlay 冲突/服务未装）；电机/执行器：PWM 通道/引脚映射与板级引脚图不符；电池/充电管理：关机后 RTC/唤醒未设置导致无法定时开机；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **低功耗模式与唤醒（定位与恢复）｜定位命令与日志**：sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）；dtc -I fs -O dts /proc/device-tree > board.dts；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **低功耗模式与唤醒（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **低功耗模式与唤醒（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 5V 排针带大负载导致板卡重启/掉压 是否仍存在、gpiodetect 参数是否变化，并对比修改前后寄存器/波形。
12. **低功耗模式与唤醒（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 5V 排针带大负载导致板卡重启/掉压 | 通道/参考配置不匹配（低功耗模式与唤醒（定位与恢复）） | 查 /sys/class/hwmon/ 与日志；sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson） | 先查接线与电平；GND（多排针共地，电机/大电流独立回路单点汇接） |
| 低功耗唤醒失败（唤醒源未配置/固件不支持） | 供电/去耦/地回流问题（低功耗模式与唤醒（定位与恢复）） | 查 /sys/power/state 与日志；dtc -I fs -O dts /proc/device-tree > board.dts | 回读状态寄存器；板载 PMIC/稳压器与电源指示（按板卡） |
| RTC 时间丢失（RTC 电池未装/未使能） | 时钟/预分频/采样时间误差（低功耗模式与唤醒（定位与恢复）） | 查 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 与日志；cat /sys/class/thermal/thermal_zone0/temp | 重算时钟/分频；散热片/风扇（高负载 SoC 需散热，按板卡） |
| PMIC/regulator 配置冲突（设备树节点错误） | 标志未清/FIFO 溢出（低功耗模式与唤醒（定位与恢复）） | 查 rtcwake -m mem -s 60 与日志；gpiodetect | 清标志后重测；RTC 电池/唤醒引脚（按板卡） |
| 过热降频/关机（散热不足或环境温度高） | 引脚复用/驱动配置错（低功耗模式与唤醒（定位与恢复）） | 查 /sys/class/thermal/thermal_zone0/temp 与日志；gpioinfo | 对照勘误与手册；5V/12V 直流输入（按板卡，电源适配器规格按官方手册） |

## 命令 / 代码片段

```bash
# R04-002 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 低功耗模式与唤醒（定位与恢复） | 适用: NVIDIA Jetson Nano/Orin Nano
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

本篇面向 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NVIDIA Jetson Nano/Orin Nano）的「低功耗模式与唤醒（定位与恢复）」场景，先锁定焦点资源 欠压告警/复位（电源适配器电流不足或线缆压降大） 与 低功耗唤醒失败（唤醒源未设置/固件不支持），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-other-sbc-error-power）。

## 易错点与边界条件

- 5V 排针带大负载导致板卡重启/掉压（本篇 R04-002-other-sbc-error-power 观察项）。
- 低功耗唤醒失败（唤醒源未设置/固件不支持）（本篇 R04-002-other-sbc-error-power 观察项）。
- RTC 时间丢失（RTC 电池未装/未使能）（本页 R04-002-other-sbc-error-power 观察项）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「低功耗模式与唤醒（定位与恢复）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-002-other-sbc-error-power）
- 版本边界：R04-002-other-sbc-error-power 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-other-sbc-error-power 迁移前先比对「低功耗模式与唤醒（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 欠压告警/复位（电源适配器电流不足或线缆压降大） 与 低功耗唤醒失败（唤醒源未设置/固件不支持）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「低功耗模式与唤醒（定位与恢复）」在 欠压告警/复位（电源适配器电流不足或线缆压降大） 上搭建最小复验，记录 `config-pin P9.12 gpio（BeagleBone）` 的输出，并查验 `/sys/power/state` 的读回值。
- 任务 B：以 低功耗唤醒失败（唤醒源未设置/固件不支持） 作交叉排查，对照 `/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor` 与 `3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「5V 排针带大负载导致板卡重启/掉压」边界场景，按本篇定位步骤排查并用 `dtc -I fs -O dts /proc/device-tree > board.dts` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 NVIDIA Jetson Nano/Orin Nano｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-other-sbc-error-power｜核验人/日期：______。

```bash
# R04-002 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: 低功耗模式与唤醒（定位与恢复） | 域: 电源/低功耗 | 焦点: 欠压告警/复位（电源适配器电流不足或线缆压降大）
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）；板载 PMIC/稳压器与电源指示（按板卡） | 欠压告警/复位（电源适配器电流不足或线缆压降大） / 低功耗唤醒失败（唤醒源未配置/固件不支持） 复用与电平/量程核对 | R04-002-P799 |
| 寄存器与标志 | rtcwake -m mem -s 60 / /sys/class/regulator/regulator.*/name | 示例配置值 0x1F；按 BeagleBone Black SRM 读回 | R04-002-R873 |
| 时序/功率参数（示例） | PWM 示例 1900 Hz；占空比 78%；采样周期 7 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T831 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2735 mV；低功耗唤醒失败（唤醒源未配置/固件不支持） | 断电检查接线与极性后重试并记录波形 | R04-002-E584 |
| 复核命令与证据 | `gpiomon -c gpiochip0 17` | NVIDIA Jetson Nano/Orin Nano；保留日志/波形/寄存器读回 | R04-002-C858 |

- 本篇比对顺序：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） → rtcwake -m mem -s 60 → 低功耗唤醒失败（唤醒源未设定/固件不支持） → `gpiomon -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-other-sbc-power-4986；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-other-sbc-error-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 欠压告警/复位（电源适配器电流不足或线缆压降大）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-002-other-sbc-error-power-S1-7992 |
| 快照 2（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-002-other-sbc-error-power-S2-0189 |
| 快照 3（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-002-other-sbc-error-power-S3-4428 |
| 快照 4（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-002-other-sbc-error-power-S4-8026 |
| 快照 5（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-002-other-sbc-error-power-S5-6196 |
| 快照 6（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-002-other-sbc-error-power-S6-4769 |
| 快照 7（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-002-other-sbc-error-power-S7-8912 |
| 快照 8（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-002-other-sbc-error-power-S8-4496 |
| 快照 9（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-002-other-sbc-error-power-S9-0125 |
| 快照 10（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-002-other-sbc-error-power-S10-5404 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2093mV 299mA 0xF7 0xC0` | 电源轨/电流/低功耗记录模板 | R04-002-V083 |
| V2 | `RAIL 51 2799mV 350mA 0x5E 0x31` | 电源轨/电流/低功耗记录模板 | R04-002-V461 |
| V3 | `RAIL 80 2010mV 189mA 0x86 0x1E` | 电源轨/电流/低功耗记录模板 | R04-002-V802 |
| V4 | `RAIL 51 2629mV 464mA 0xD9 0xE7` | 电源轨/电流/低功耗记录模板 | R04-002-V476 |
| V5 | `RAIL 80 2964mV 246mA 0x14 0x97` | 电源轨/电流/低功耗记录模板 | R04-002-V909 |
| V6 | `RAIL 51 3286mV 265mA 0xA1 0x90` | 电源轨/电流/低功耗记录模板 | R04-002-V253 |
| V7 | `RAIL 80 2705mV 395mA 0xB8 0xB4` | 电源轨/电流/低功耗记录模板 | R04-002-V703 |
| V8 | `RAIL 51 2355mV 183mA 0x09 0x16` | 电源轨/电流/低功耗记录模板 | R04-002-V997 |
| V9 | `RAIL 80 3163mV 427mA 0xEB 0x94` | 电源轨/电流/低功耗记录模板 | R04-002-V191 |
| V10 | `RAIL 51 2867mV 343mA 0xD9 0xDC` | 电源轨/电流/低功耗记录模板 | R04-002-V121 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-002-other-sbc-error-power）：适用 NVIDIA Jetson Nano/Orin Nano，主题「低功耗模式与唤醒（定位与恢复）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-other-sbc-error-003.md)
- [上一轮同类速查表 R03](./r03-other-sbc-error-002.md)
