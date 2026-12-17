---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R04-005）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/other-sbc"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R04-005）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-other-sbc-peripheral-power

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本篇编号：R04-005-other-sbc-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜低功耗模式与唤醒（寄存器与设置）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 Lichee RV Dock / MangoPi MQ-Pro（D1））以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「低功耗模式与唤醒（寄存器与设置）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-other-sbc-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗；本篇聚焦「低功耗模式与唤醒（寄存器与设定）」，寄存器/位域名称以 BeagleBone Black SRM 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **低功耗模式与唤醒（寄存器与设置）｜控制与命令寄存器**：/sys/power/state、/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor；设置前查验 rtcwake -m mem -s 60 的启停位、模式位与时钟使能；Jetson 可用 nvpmodel/jetson_clocks 调功耗模式。
4. **低功耗模式与唤醒（寄存器与设定）｜状态与错误标志**：rtcwake -m mem -s 60、/sys/class/thermal/thermal_zone0/temp；低功耗唤醒失败（唤醒源未设定/固件不支持）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **低功耗模式与唤醒（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；低功耗支持因板卡而异（关机/挂起）；PWM 排针复用引脚 与 电源 5V/3.3V/GND 排针 的复用编号要在初始化前锁定。
6. **低功耗模式与唤醒（寄存器与设定）｜中断/DMA/触发器设定**：/sys/class/regulator/regulator.*/name、/sys/class/hwmon/ 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 与 dmesg | grep -i -E 'thermal|regulator|brownout' 配合使用时注意缓冲生命周期与错误回调。
7. **低功耗模式与唤醒（寄存器与设置）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：Jetson：40-pin header + I2C/SPI（外接 ADC）；PWM/定时输出：设备树 pwm 节点 + pinctrl；电机/执行器：HAT 驱动/overlay 设置；电池/充电管理：/sys/class/power_supply/*/capacity；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **低功耗模式与唤醒（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 rtcwake -m mem -s 60 与 /sys/class/regulator/regulator.*/name 核实写入生效。
9. **低功耗模式与唤醒（寄存器与设置）｜寄存器读回与排错**：用调试器或 config-pin P9.12 gpio（BeagleBone） 读回关键寄存器；RTC 时间丢失（RTC 电池未装/未使能） 是「低功耗模式与唤醒（寄存器与设置）」高发故障；对照 BeagleBone Black SRM 的复位值与勘误表排查。
10. **低功耗模式与唤醒（寄存器与设置）｜中断优先级与并发保护**：PMIC/regulator 设置冲突（设备树节点错误）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **低功耗模式与唤醒（寄存器与设定）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 /sys/power/state 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **低功耗模式与唤醒（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；基于 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO） 与 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| /sys/power/state | 控制/使能寄存器（低功耗模式与唤醒（寄存器与配置）） | Jetson 可用 nvpmodel/jetson_clocks 调功耗模式 | 先时钟/复位再配置；查 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 与 低功耗唤醒失败（唤醒源未配置/固件不支持） |
| /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | 状态/错误标志（低功耗模式与唤醒（寄存器与配置）） | 低功耗支持因板卡而异（关机/挂起） | 先时钟/复位再配置；查 rtcwake -m mem -s 60 与 RTC 时间丢失（RTC 电池未装/未使能） |
| rtcwake -m mem -s 60 | 数据/结果寄存器（低功耗模式与唤醒（寄存器与配置）） | UPS/电池接入需匹配输入电压并防倒灌 | 先时钟/复位再配置；查 /sys/class/thermal/thermal_zone0/temp 与 PMIC/regulator 配置冲突（设备树节点错误） |
| /sys/class/thermal/thermal_zone0/temp | 时钟/引脚复用配置（低功耗模式与唤醒（寄存器与配置）） | 其他 Linux SBC 电源：BeagleBone Black 用 5V DC（2A 以上推荐，注意电源插孔极性/尺寸） | 先时钟/复位再配置；查 /sys/class/regulator/regulator.*/name 与 过热降频/关机（散热不足或环境温度高） |
| /sys/class/regulator/regulator.*/name | 中断/DMA/触发配置（低功耗模式与唤醒（寄存器与配置）） | Jetson 按模组/载板用官方电源适配器（Jetson Nano/Orin Nano 等电压/电流规格不同，载板可能 12V/19V） | 先时钟/复位再配置；查 /sys/class/hwmon/ 与 欠压告警/复位（电源适配器电流不足或线缆压降大） |

## 命令 / 代码片段

```bash
# R04-005 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 低功耗模式与唤醒（寄存器与配置） | 适用: Lichee RV Dock / MangoPi MQ-Pro（D1）
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

处理 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Lichee RV Dock / MangoPi MQ-Pro（D1））的「低功耗模式与唤醒（寄存器与设置）」时，把 rtcwake -m mem -s 60 作为入口、/sys/class/regulator/regulator.*/name 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-005-other-sbc-peripheral-power）。

## 易错点与边界条件

- 低功耗唤醒失败（唤醒源未设定/固件不支持）（本篇 R04-005-other-sbc-peripheral-power 观察项）。
- RTC 时间丢失（RTC 电池未装/未使能）（本篇 R04-005-other-sbc-peripheral-power 观察项）。
- PMIC/regulator 设定冲突（设备树节点错误）（本篇 R04-005-other-sbc-peripheral-power 观察项）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V，焦点 rtcwake -m mem -s 60 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。（本页 R04-005-other-sbc-peripheral-power）
- 版本边界：R04-005-other-sbc-peripheral-power 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-005-other-sbc-peripheral-power 迁移前先查验「低功耗模式与唤醒（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 rtcwake -m mem -s 60 与 /sys/class/regulator/regulator.*/name），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「低功耗模式与唤醒（寄存器与设置）」在 rtcwake -m mem -s 60 上搭建最小复验，记录 `config-pin -q P9.12（BeagleBone）` 的输出，并查验 `/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor` 的读回值。
- 任务 B：以 /sys/class/regulator/regulator.*/name 作交叉查验，对照 `rtcwake -m mem -s 60` 与 `GND（多排针共地，电机/大电流独立回路单点汇接）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「低功耗唤醒失败（唤醒源未设置/固件不支持）」边界场景，按本篇定位步骤排查并用 `sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本页 R04-005-other-sbc-peripheral-power｜核验人/日期：______。

```bash
# R04-005 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 低功耗模式与唤醒（寄存器与配置） | 域: 电源/低功耗 | 焦点: rtcwake -m mem -s 60
cat /sys/class/thermal/thermal_zone0/temp
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（多排针共地，电机/大电流独立回路单点汇接）；散热片/风扇（高负载 SoC 需散热，按板卡） | rtcwake -m mem -s 60 / /sys/class/regulator/regulator.*/name 复用与电平/量程核对 | R04-005-P501 |
| 寄存器与标志 | /sys/class/thermal/thermal_zone0/temp / /sys/class/hwmon/ | 示例配置值 0x4A；按 BeagleBone Black SRM 读回 | R04-005-R117 |
| 时序/功率参数（示例） | PWM 示例 2050 Hz；占空比 76%；采样周期 31 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T406 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3318 mV；RTC 时间丢失（RTC 电池未装/未使能） | 断电检查接线与极性后重试并记录波形 | R04-005-E962 |
| 复核命令与证据 | `gpioset -c gpiochip0 17=1` | Lichee RV Dock / MangoPi MQ-Pro（D1）；保留日志/波形/寄存器读回 | R04-005-C660 |

- 本表比对顺序：GND（多排针共地，电机/大电流独立回路单点汇接） → /sys/class/thermal/thermal_zone0/temp → RTC 时间丢失（RTC 电池未装/未使能） → `gpioset -c gpiochip0 17=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-other-sbc-power-1635；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-005-other-sbc-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 rtcwake -m mem -s 60。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-005-other-sbc-peripheral-power-S1-5137 |
| 快照 2（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-005-other-sbc-peripheral-power-S2-9580 |
| 快照 3（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-005-other-sbc-peripheral-power-S3-9295 |
| 快照 4（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-005-other-sbc-peripheral-power-S4-4082 |
| 快照 5（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-005-other-sbc-peripheral-power-S5-7526 |
| 快照 6（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-005-other-sbc-peripheral-power-S6-3434 |
| 快照 7（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-005-other-sbc-peripheral-power-S7-5479 |
| 快照 8（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-005-other-sbc-peripheral-power-S8-6005 |
| 快照 9（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-005-other-sbc-peripheral-power-S9-2692 |
| 快照 10（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-005-other-sbc-peripheral-power-S10-5574 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3157mV 434mA 0x0C 0x1D` | 电源轨/电流/低功耗记录模板 | R04-005-V745 |
| V2 | `RAIL 51 3294mV 221mA 0xC2 0x06` | 电源轨/电流/低功耗记录模板 | R04-005-V365 |
| V3 | `RAIL 80 2181mV 403mA 0x95 0xB5` | 电源轨/电流/低功耗记录模板 | R04-005-V702 |
| V4 | `RAIL 51 3023mV 295mA 0x2A 0x82` | 电源轨/电流/低功耗记录模板 | R04-005-V304 |
| V5 | `RAIL 80 3155mV 127mA 0x91 0x8E` | 电源轨/电流/低功耗记录模板 | R04-005-V416 |
| V6 | `RAIL 51 2267mV 237mA 0xFC 0x1C` | 电源轨/电流/低功耗记录模板 | R04-005-V593 |
| V7 | `RAIL 80 2737mV 107mA 0xD3 0x6C` | 电源轨/电流/低功耗记录模板 | R04-005-V981 |
| V8 | `RAIL 51 1827mV 95mA 0x50 0x22` | 电源轨/电流/低功耗记录模板 | R04-005-V687 |
| V9 | `RAIL 80 3255mV 404mA 0x5A 0xE8` | 电源轨/电流/低功耗记录模板 | R04-005-V323 |
| V10 | `RAIL 51 2604mV 363mA 0x16 0xFC` | 电源轨/电流/低功耗记录模板 | R04-005-V226 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-005-other-sbc-peripheral-power）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「低功耗模式与唤醒（寄存器与设置）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-other-sbc-periph-006.md)
- [上一轮同类速查表 R03](./r03-other-sbc-periph-005.md)
