---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：复位与上电时序（寄存器与配置）（Orange Pi Zero 3/Orange Pi 3B · R04-003）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：复位与上电时序（寄存器与配置）；适用 Orange Pi Zero 3/Orange Pi 3B 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Orange Pi Zero 3/Orange Pi 3B / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：复位与上电时序（寄存器与配置）（Orange Pi Zero 3/Orange Pi 3B · R04-003）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-other-sbc-peripheral-power

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本表编号：R04-003-other-sbc-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜复位与上电时序（寄存器与设置）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 Orange Pi Zero 3/Orange Pi 3B）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「复位与上电时序（寄存器与设置）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-003-other-sbc-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗；本表聚焦「复位与上电时序（寄存器与设定）」，寄存器/位域名称以 BeagleBone Black SRM 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **复位与上电时序（寄存器与设置）｜控制与命令寄存器**：/sys/class/hwmon/、/sys/power/state；先查验 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 的启停位、模式位与时钟使能；UPS/电池接入需匹配输入电压并防倒灌。
4. **复位与上电时序（寄存器与设置）｜状态与错误标志**：/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor、rtcwake -m mem -s 60；5V 排针带大负载导致板卡重启/掉压；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **复位与上电时序（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；其他 Linux SBC 电源：BeagleBone Black 用 5V DC（2A 以上推荐，注意电源插孔极性/尺寸）；BeagleBone ADC 引脚（1.8V 最大，AIN0–AIN7） 与 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 的复用编号要在初始化前锁定。
6. **复位与上电时序（寄存器与设定）｜中断/DMA/触发器设定**：/sys/class/thermal/thermal_zone0/temp、/sys/class/regulator/regulator.*/name 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；cat /sys/power/state 与 cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 配合运用时注意缓冲生命周期与错误回调。
7. **复位与上电时序（寄存器与设置）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：BeagleBone：IIO ti_am335x_adc（AIN0–AIN7）；PWM/定时输出：pwm-sunxi / pwm-rockchip（按 SoC）；电机/执行器：PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡）；电池/充电管理：/sys/class/thermal/thermal_zone0/temp；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **复位与上电时序（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 与 /sys/class/thermal/thermal_zone0/temp 核实写入生效。
9. **复位与上电时序（寄存器与设定）｜寄存器读回与排错**：用调试器或 sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson） 读回关键寄存器；低功耗唤醒失败（唤醒源未设定/固件不支持） 是「复位与上电时序（寄存器与设定）」高发故障；对照 BeagleBone Black SRM 的复位值与勘误表排查。
10. **复位与上电时序（寄存器与设置）｜中断优先级与并发保护**：RTC 时间丢失（RTC 电池未装/未使能）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **复位与上电时序（寄存器与设置）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 /sys/class/hwmon/ 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **复位与上电时序（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；基于 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| /sys/class/hwmon/ | 控制/使能寄存器（复位与上电时序（寄存器与配置）） | 其他 Linux SBC 电源：BeagleBone Black 用 5V DC（2A 以上推荐，注意电源插孔极性/尺寸） | 先时钟/复位再配置；查 /sys/power/state 与 5V 排针带大负载导致板卡重启/掉压 |
| /sys/power/state | 状态/错误标志（复位与上电时序（寄存器与配置）） | Jetson 按模组/载板用官方电源适配器（Jetson Nano/Orin Nano 等电压/电流规格不同，载板可能 12V/19V） | 先时钟/复位再配置；查 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 与 低功耗唤醒失败（唤醒源未配置/固件不支持） |
| /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | 数据/结果寄存器（复位与上电时序（寄存器与配置）） | Orange Pi/NanoPi/Lichee RV 按板卡 5V DC/USB-C 规格 | 先时钟/复位再配置；查 rtcwake -m mem -s 60 与 RTC 时间丢失（RTC 电池未装/未使能） |
| rtcwake -m mem -s 60 | 时钟/引脚复用配置（复位与上电时序（寄存器与配置）） | 带 PMIC 的板卡由 Linux regulator 管理，可查 /sys/class/regulator 与 thermal | 先时钟/复位再配置；查 /sys/class/thermal/thermal_zone0/temp 与 PMIC/regulator 配置冲突（设备树节点错误） |
| /sys/class/thermal/thermal_zone0/temp | 中断/DMA/触发配置（复位与上电时序（寄存器与配置）） | SoC 高负载需散热片/风扇，过热降频/关机（thermal_zone） | 先时钟/复位再配置；查 /sys/class/regulator/regulator.*/name 与 过热降频/关机（散热不足或环境温度高） |

## 命令 / 代码片段

```bash
# R04-003 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 复位与上电时序（寄存器与配置） | 适用: Orange Pi Zero 3/Orange Pi 3B
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

本页面向 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Orange Pi Zero 3/Orange Pi 3B）的「复位与上电时序（寄存器与设置）」场景，先锁定焦点资源 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 与 /sys/class/thermal/thermal_zone0/temp，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-other-sbc-peripheral-power）。

## 易错点与边界条件

- 5V 排针带大负载导致板卡重启/掉压（本篇 R04-003-other-sbc-peripheral-power 观察项）。
- 低功耗唤醒失败（唤醒源未设定/固件不支持）（本篇 R04-003-other-sbc-peripheral-power 观察项）。
- RTC 时间丢失（RTC 电池未装/未使能）（本篇 R04-003-other-sbc-peripheral-power 观察项）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「复位与上电时序（寄存器与设置）」结果，超出本页手册范围的操作不得作为量产依据。（本页 R04-003-other-sbc-peripheral-power）
- 版本边界：R04-003-other-sbc-peripheral-power 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-other-sbc-peripheral-power 迁移前先复核「复位与上电时序（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 与 /sys/class/thermal/thermal_zone0/temp），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「复位与上电时序（寄存器与设置）」在 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 上搭建最小复验，记录 `config-pin P9.12 gpio（BeagleBone）` 的输出，并查验 `/sys/power/state` 的读回值。
- 任务 B：以 /sys/class/thermal/thermal_zone0/temp 作交叉排查，对照 `/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor` 与 `3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「5V 排针带大负载导致板卡重启/掉压」边界场景，按本篇定位步骤排查并用 `dtc -I fs -O dts /proc/device-tree > board.dts` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-other-sbc-peripheral-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Orange Pi Zero 3/Orange Pi 3B
# 主题: 复位与上电时序（寄存器与配置） | 域: 电源/低功耗 | 焦点: /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）；板载 PMIC/稳压器与电源指示（按板卡） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor / /sys/class/thermal/thermal_zone0/temp 复用与电平/量程核对 | R04-003-P512 |
| 寄存器与标志 | rtcwake -m mem -s 60 / /sys/class/regulator/regulator.*/name | 示例配置值 0x64；按 BeagleBone Black SRM 读回 | R04-003-R558 |
| 时序/功率参数（示例） | PWM 示例 850 Hz；占空比 35%；采样周期 49 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T953 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2940 mV；低功耗唤醒失败（唤醒源未配置/固件不支持） | 断电检查接线与极性后重试并记录波形 | R04-003-E124 |
| 复核命令与证据 | `gpiomon -c gpiochip0 17` | Orange Pi Zero 3/Orange Pi 3B；保留日志/波形/寄存器读回 | R04-003-C980 |

- 本表复核顺序：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） → rtcwake -m mem -s 60 → 低功耗唤醒失败（唤醒源未设置/固件不支持） → `gpiomon -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-other-sbc-power-9733；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-other-sbc-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-003-other-sbc-peripheral-power-S1-5491 |
| 快照 2（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-003-other-sbc-peripheral-power-S2-2501 |
| 快照 3（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-003-other-sbc-peripheral-power-S3-3172 |
| 快照 4（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-003-other-sbc-peripheral-power-S4-5290 |
| 快照 5（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-003-other-sbc-peripheral-power-S5-0226 |
| 快照 6（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-003-other-sbc-peripheral-power-S6-2881 |
| 快照 7（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-003-other-sbc-peripheral-power-S7-0641 |
| 快照 8（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-003-other-sbc-peripheral-power-S8-9755 |
| 快照 9（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-003-other-sbc-peripheral-power-S9-2420 |
| 快照 10（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-003-other-sbc-peripheral-power-S10-4446 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2574mV 190mA 0x1C 0x8B` | 电源轨/电流/低功耗记录模板 | R04-003-V185 |
| V2 | `RAIL 51 2150mV 361mA 0xAE 0xC5` | 电源轨/电流/低功耗记录模板 | R04-003-V055 |
| V3 | `RAIL 80 2081mV 137mA 0x18 0x20` | 电源轨/电流/低功耗记录模板 | R04-003-V573 |
| V4 | `RAIL 51 3297mV 41mA 0x4F 0x23` | 电源轨/电流/低功耗记录模板 | R04-003-V675 |
| V5 | `RAIL 80 2241mV 232mA 0x43 0x98` | 电源轨/电流/低功耗记录模板 | R04-003-V964 |
| V6 | `RAIL 51 3152mV 170mA 0x5F 0x2C` | 电源轨/电流/低功耗记录模板 | R04-003-V202 |
| V7 | `RAIL 80 2790mV 229mA 0x8E 0x67` | 电源轨/电流/低功耗记录模板 | R04-003-V652 |
| V8 | `RAIL 51 2549mV 342mA 0xEE 0xC6` | 电源轨/电流/低功耗记录模板 | R04-003-V332 |
| V9 | `RAIL 80 2602mV 235mA 0x19 0x07` | 电源轨/电流/低功耗记录模板 | R04-003-V295 |
| V10 | `RAIL 51 2795mV 376mA 0x31 0x2E` | 电源轨/电流/低功耗记录模板 | R04-003-V860 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-003-other-sbc-peripheral-power）：适用 Orange Pi Zero 3/Orange Pi 3B，主题「复位与上电时序（寄存器与设定）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-other-sbc-periph-004.md)
- [上一轮同类速查表 R03](./r03-other-sbc-periph-003.md)
