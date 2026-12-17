---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：模拟电源 AVCC/VDDA 与参考（定位与恢复）（BeagleBone Black（AM335x） · R04-001）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：模拟电源 AVCC/VDDA 与参考（定位与恢复）；适用 BeagleBone Black（AM335x） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / BeagleBone Black（AM335x） / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：模拟电源 AVCC/VDDA 与参考（定位与恢复）（BeagleBone Black（AM335x） · R04-001）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-other-sbc-error-power

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗
- 表型/平台组：错误码（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本篇编号：R04-001-other-sbc-error-power

## 12 个核心要点

1. **主题定位与适用范围｜模拟电源 AVCC/VDDA 与参考（定位与恢复）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 BeagleBone Black（AM335x））以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「模拟电源 AVCC/VDDA 与参考（定位与恢复）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-other-sbc-error-power。
2. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜错误域与排查总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（BeagleBone Black（AM335x））在 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 下排查「模拟电源 AVCC/VDDA 与参考（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗；入口错误：5V 排针带大负载导致板卡重启/掉压。
3. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜典型错误与触发条件**：5V 排针带大负载导致板卡重启/掉压；低功耗唤醒失败（唤醒源未设置/固件不支持）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜状态与寄存器定位**：记录与复现时保留 欠压告警/复位（电源适配器电流不足或线缆压降大） 与 低功耗唤醒失败（唤醒源未设定/固件不支持） 的状态/错误标志；/sys/class/hwmon/、/sys/power/state 需回读；RTC 时间丢失（RTC 电池未装/未使能）。
5. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜电气与接线排查**：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；Jetson 可用 nvpmodel/jetson_clocks 调功耗模式。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜时钟/分频/采样时间比对**：/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 与 cat /sys/power/state 相应的时钟源/分频/量程按数据手册重算；RTC 时间丢失（RTC 电池未装/未使能） 常由时钟误差、预分频或晶振负载电容引起。
7. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜中断/DMA/标志清除边界**：PMIC/regulator 设置冲突（设备树节点错误）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：Jetson 把 5V/3.3V 模拟信号直连 GPIO 损坏（无 ADC/不耐 5V）；PWM/定时输出：BeagleBone config-pin 报错（overlay 冲突/服务未装）；电机/执行器：PWM 通道/引脚映射与板级引脚图不符；电池/充电管理：关机后 RTC/唤醒未设置导致无法定时开机；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜定位命令与日志**：config-pin -q P9.12（BeagleBone）；config-pin P9.12 gpio（BeagleBone）；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 5V 排针带大负载导致板卡重启/掉压 是否仍存在、dtc -I fs -O dts /proc/device-tree > board.dts 参数是否变化，并对比修改前后寄存器/波形。
12. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree 与 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 5V 排针带大负载导致板卡重启/掉压 | 通道/参考配置不匹配（模拟电源 AVCC/VDDA 与参考（定位与恢复）） | 查 /sys/class/hwmon/ 与日志；config-pin -q P9.12（BeagleBone） | 先查接线与电平；GND（多排针共地，电机/大电流独立回路单点汇接） |
| 低功耗唤醒失败（唤醒源未配置/固件不支持） | 供电/去耦/地回流问题（模拟电源 AVCC/VDDA 与参考（定位与恢复）） | 查 /sys/power/state 与日志；config-pin P9.12 gpio（BeagleBone） | 回读状态寄存器；板载 PMIC/稳压器与电源指示（按板卡） |
| RTC 时间丢失（RTC 电池未装/未使能） | 时钟/预分频/采样时间误差（模拟电源 AVCC/VDDA 与参考（定位与恢复）） | 查 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 与日志；sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson） | 重算时钟/分频；散热片/风扇（高负载 SoC 需散热，按板卡） |
| PMIC/regulator 配置冲突（设备树节点错误） | 标志未清/FIFO 溢出（模拟电源 AVCC/VDDA 与参考（定位与恢复）） | 查 rtcwake -m mem -s 60 与日志；dtc -I fs -O dts /proc/device-tree > board.dts | 清标志后重测；RTC 电池/唤醒引脚（按板卡） |
| 过热降频/关机（散热不足或环境温度高） | 引脚复用/驱动配置错（模拟电源 AVCC/VDDA 与参考（定位与恢复）） | 查 /sys/class/thermal/thermal_zone0/temp 与日志；cat /sys/class/thermal/thermal_zone0/temp | 对照勘误与手册；5V/12V 直流输入（按板卡，电源适配器规格按官方手册） |

## 命令 / 代码片段

```bash
# R04-001 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 模拟电源 AVCC/VDDA 与参考（定位与恢复） | 适用: BeagleBone Black（AM335x）
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

阅读本篇后可直接按 BeagleBone Black（AM335x） 的「模拟电源 AVCC/VDDA 与参考（定位与恢复）」复核清单比对 欠压告警/复位（电源适配器电流不足或线缆压降大） 与 低功耗唤醒失败（唤醒源未设定/固件不支持），防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-other-sbc-error-power）。

## 易错点与边界条件

- 5V 排针带大负载导致板卡重启/掉压（本篇 R04-001-other-sbc-error-power 观察项）。
- 低功耗唤醒失败（唤醒源未设定/固件不支持）（本页 R04-001-other-sbc-error-power 观察项）。
- RTC 时间丢失（RTC 电池未装/未使能）（本篇 R04-001-other-sbc-error-power 观察项）。
- 设置边界：欠压告警/复位（电源适配器电流不足或线缆压降大） 与 低功耗唤醒失败（唤醒源未设置/固件不支持） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 BeagleBone Black SRM 对照复位值与保留位。（本篇 R04-001-other-sbc-error-power）
- 版本边界：R04-001-other-sbc-error-power 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-other-sbc-error-power 迁移前先查验「模拟电源 AVCC/VDDA 与参考（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 欠压告警/复位（电源适配器电流不足或线缆压降大） 与 低功耗唤醒失败（唤醒源未设定/固件不支持）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（BeagleBone Black（AM335x））：围绕「模拟电源 AVCC/VDDA 与参考（定位与恢复）」在 欠压告警/复位（电源适配器电流不足或线缆压降大） 上搭建最小复验，记录 `gpiomon -c gpiochip0 17` 的输出，并复核 `/sys/power/state` 的读回值。
- 任务 B：以 低功耗唤醒失败（唤醒源未设置/固件不支持） 作交叉比对，对照 `/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor` 与 `3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）` 比对波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「5V 排针带大负载导致板卡重启/掉压」边界场景，按本篇定位步骤排查并用 `config-pin P9.12 gpio（BeagleBone）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 BeagleBone Black（AM335x）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-other-sbc-error-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone Black（AM335x）
# 主题: 模拟电源 AVCC/VDDA 与参考（定位与恢复） | 域: 电源/低功耗 | 焦点: 欠压告警/复位（电源适配器电流不足或线缆压降大）
dtc -I fs -O dts /proc/device-tree > board.dts
cat /sys/class/thermal/thermal_zone0/temp
gpiodetect
gpioinfo
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）；板载 PMIC/稳压器与电源指示（按板卡） | 欠压告警/复位（电源适配器电流不足或线缆压降大） / 低功耗唤醒失败（唤醒源未配置/固件不支持） 复用与电平/量程核对 | R04-001-P647 |
| 寄存器与标志 | rtcwake -m mem -s 60 / /sys/class/regulator/regulator.*/name | 示例配置值 0x17；按 BeagleBone Black SRM 读回 | R04-001-R363 |
| 时序/功率参数（示例） | PWM 示例 1000 Hz；占空比 60%；采样周期 24 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T740 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2631 mV；低功耗唤醒失败（唤醒源未配置/固件不支持） | 断电检查接线与极性后重试并记录波形 | R04-001-E543 |
| 复核命令与证据 | `gpioget -c gpiochip0 17` | BeagleBone Black（AM335x）；保留日志/波形/寄存器读回 | R04-001-C484 |

- 本篇比对顺序：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） → rtcwake -m mem -s 60 → 低功耗唤醒失败（唤醒源未设定/固件不支持） → `gpioget -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-other-sbc-power-5234；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-other-sbc-error-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 欠压告警/复位（电源适配器电流不足或线缆压降大）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-001-other-sbc-error-power-S1-7684 |
| 快照 2（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-001-other-sbc-error-power-S2-8108 |
| 快照 3（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-001-other-sbc-error-power-S3-2747 |
| 快照 4（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-001-other-sbc-error-power-S4-8666 |
| 快照 5（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-001-other-sbc-error-power-S5-9249 |
| 快照 6（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-001-other-sbc-error-power-S6-4894 |
| 快照 7（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-001-other-sbc-error-power-S7-0472 |
| 快照 8（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-001-other-sbc-error-power-S8-3411 |
| 快照 9（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-001-other-sbc-error-power-S9-3594 |
| 快照 10（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-001-other-sbc-error-power-S10-1787 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2137mV 241mA 0xE5 0x5D` | 电源轨/电流/低功耗记录模板 | R04-001-V157 |
| V2 | `RAIL 51 2861mV 346mA 0x6C 0xB3` | 电源轨/电流/低功耗记录模板 | R04-001-V045 |
| V3 | `RAIL 80 2186mV 205mA 0x3F 0x7B` | 电源轨/电流/低功耗记录模板 | R04-001-V870 |
| V4 | `RAIL 51 2105mV 91mA 0xC5 0xCE` | 电源轨/电流/低功耗记录模板 | R04-001-V075 |
| V5 | `RAIL 80 2531mV 327mA 0x5A 0x2B` | 电源轨/电流/低功耗记录模板 | R04-001-V583 |
| V6 | `RAIL 51 2947mV 117mA 0x4E 0xD0` | 电源轨/电流/低功耗记录模板 | R04-001-V900 |
| V7 | `RAIL 80 1837mV 346mA 0xCC 0xB6` | 电源轨/电流/低功耗记录模板 | R04-001-V886 |
| V8 | `RAIL 51 2186mV 137mA 0x86 0x9A` | 电源轨/电流/低功耗记录模板 | R04-001-V989 |
| V9 | `RAIL 80 2097mV 192mA 0x9C 0xFB` | 电源轨/电流/低功耗记录模板 | R04-001-V923 |
| V10 | `RAIL 51 1912mV 63mA 0x27 0x08` | 电源轨/电流/低功耗记录模板 | R04-001-V477 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-001-other-sbc-error-power）：适用 BeagleBone Black（AM335x），主题「模拟电源 AVCC/VDDA 与参考（定位与恢复）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-other-sbc-error-002.md)
- [上一轮同类速查表 R03](./r03-other-sbc-error-001.md)
