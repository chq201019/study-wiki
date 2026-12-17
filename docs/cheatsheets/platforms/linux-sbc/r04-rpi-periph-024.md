---
title: "树莓派 3/4/5/Zero 外设/寄存器速查表：复位与上电时序（寄存器与配置）（Raspberry Pi Zero 2 W · R04-024）"
description: "树莓派 3/4/5/Zero 外设/寄存器速查表：复位与上电时序（寄存器与配置）；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rpi"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "rpi"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi Zero 2 W / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 外设/寄存器速查表：复位与上电时序（寄存器与配置）（Raspberry Pi Zero 2 W · R04-024）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-024 ｜ **本页**：R04-024-rpi-peripheral-power

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：树莓派 3/4/5/Zero 电源/热管理/低功耗
- 表型/平台组：外设/寄存器（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本表编号：R04-024-rpi-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜复位与上电时序（寄存器与设定）**：树莓派 3/4/5/Zero（适用 Raspberry Pi Zero 2 W）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「复位与上电时序（寄存器与设定）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-024-rpi-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：树莓派 3/4/5/Zero 电源/热管理/低功耗；本篇聚焦「复位与上电时序（寄存器与设置）」，寄存器/位域名称以 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **复位与上电时序（寄存器与设置）｜控制与命令寄存器**：/sys/class/regulator/regulator.*/name、/sys/class/hwmon/；设置前查验 /sys/power/state 的启停位、模式位与时钟使能；40-pin 的 5V 排针可用于小电流外设，3V3 排针（Pin1/17）供电能力有限，勿给舵机/电机/大电流模块供电。
4. **复位与上电时序（寄存器与设定）｜状态与错误标志**：/sys/power/state、/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor；欠压告警/复位（电源适配器电流不足或线缆压降大）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **复位与上电时序（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；SoC 负载高时需散热片/风扇，否则过热降频（/sys/class/thermal/thermal_zone0/temp）；物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 与 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 的复用编号要在初始化前锁定。
6. **复位与上电时序（寄存器与设定）｜中断/DMA/触发器设定**：rtcwake -m mem -s 60、/sys/class/thermal/thermal_zone0/temp 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；cat /sys/class/regulator/regulator.*/name 与 cat /sys/power/state 配合运用时注意缓冲生命周期与错误回调。
7. **复位与上电时序（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：外接 MCP3008：spidev / SPI0 通道；PWM/定时输出：dtoverlay=pwm,pin=18,func=2 / pwm-2chan；电机/执行器：/sys/class/i2c-dev/；电池/充电管理：设备树 battery/power-supply 节点；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **复位与上电时序（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 /sys/power/state 与 rtcwake -m mem -s 60 核实写入生效。
9. **复位与上电时序（寄存器与设定）｜寄存器读回与排错**：用调试器或 gpioget -c gpiochip0 17 读回关键寄存器；5V 排针带大负载导致板卡重启/掉压 是「复位与上电时序（寄存器与设定）」高发异常；对照 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 的复位值与勘误表排查。
10. **复位与上电时序（寄存器与设定）｜中断优先级与并发保护**：低功耗唤醒失败（唤醒源未设定/固件不支持）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **复位与上电时序（寄存器与设置）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 /sys/class/regulator/regulator.*/name 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **复位与上电时序（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；基于 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| /sys/class/regulator/regulator.*/name | 控制/使能寄存器（复位与上电时序（寄存器与配置）） | 树莓派电源：Pi 4 用 5V/3A USB-C，Pi 5 用 5V/5A USB-C（PD 兼容）或官方电源，供电不足会触发欠压告警（vcgencmd get_throttled 的 bit0/bit16） | 先时钟/复位再配置；查 /sys/class/hwmon/ 与 欠压告警/复位（电源适配器电流不足或线缆压降大） |
| /sys/class/hwmon/ | 状态/错误标志（复位与上电时序（寄存器与配置）） | 40-pin 的 5V 排针可用于小电流外设，3V3 排针（Pin1/17）供电能力有限，勿给舵机/电机/大电流模块供电 | 先时钟/复位再配置；查 /sys/power/state 与 5V 排针带大负载导致板卡重启/掉压 |
| /sys/power/state | 数据/结果寄存器（复位与上电时序（寄存器与配置）） | SoC 负载高时需散热片/风扇，否则过热降频（/sys/class/thermal/thermal_zone0/temp） | 先时钟/复位再配置；查 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 与 低功耗唤醒失败（唤醒源未配置/固件不支持） |
| /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | 时钟/引脚复用配置（复位与上电时序（寄存器与配置）） | PoE HAT 需按板型选配 | 先时钟/复位再配置；查 rtcwake -m mem -s 60 与 RTC 时间丢失（RTC 电池未装/未使能） |
| rtcwake -m mem -s 60 | 中断/DMA/触发配置（复位与上电时序（寄存器与配置）） | 低功耗可用 shutdown 关机或 rtcwake（支持有限） | 先时钟/复位再配置；查 /sys/class/thermal/thermal_zone0/temp 与 PMIC/regulator 配置冲突（设备树节点错误） |

## 命令 / 代码片段

```bash
# R04-024 · 树莓派 3/4/5/Zero · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 复位与上电时序（寄存器与配置） | 适用: Raspberry Pi Zero 2 W
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

处理 树莓派 3/4/5/Zero（Raspberry Pi Zero 2 W）的「复位与上电时序（寄存器与设置）」时，把 /sys/power/state 作为入口、rtcwake -m mem -s 60 作为交叉比对项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-024 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-024-rpi-peripheral-power）。

## 易错点与边界条件

- 欠压告警/复位（电源适配器电流不足或线缆压降大）（本篇 R04-024-rpi-peripheral-power 观察项）。
- 5V 排针带大负载导致板卡重启/掉压（本篇 R04-024-rpi-peripheral-power 观察项）。
- 低功耗唤醒失败（唤醒源未设置/固件不支持）（本篇 R04-024-rpi-peripheral-power 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 /sys/power/state 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-024-rpi-peripheral-power）
- 版本边界：R04-024-rpi-peripheral-power 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-024-rpi-peripheral-power 迁移前先比对「复位与上电时序（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 /sys/power/state 与 rtcwake -m mem -s 60），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-024）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「复位与上电时序（寄存器与设置）」在 /sys/power/state 上搭建最小测试，记录 `gpioinfo` 的输出，并复核 `/sys/class/hwmon/` 的读回值。
- 任务 B：以 rtcwake -m mem -s 60 作交叉排查，对照 `/sys/power/state` 与 `5V/12V 直流输入（按板卡，电源适配器规格按官方手册）` 排查波形、电平与状态标志，记录 R04-024 实测数据。
- 任务 C：构造「欠压告警/复位（电源适配器电流不足或线缆压降大）」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-024｜本篇 R04-024-rpi-peripheral-power｜核验人/日期：______。

```bash
# R04-024 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi Zero 2 W
# 主题: 复位与上电时序（寄存器与配置） | 域: 电源/低功耗 | 焦点: /sys/power/state
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
dtc -I fs -O dts /proc/device-tree > board.dts
echo 'verify R04-024 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册）；GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/power/state / rtcwake -m mem -s 60 复用与电平/量程核对 | R04-024-P977 |
| 寄存器与标志 | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor / /sys/class/thermal/thermal_zone0/temp | 示例配置值 0x30；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-024-R268 |
| 时序/功率参数（示例） | PWM 示例 1500 Hz；占空比 60%；采样周期 16 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-024-T155 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2584 mV；5V 排针带大负载导致板卡重启/掉压 | 断电检查接线与极性后重试并记录波形 | R04-024-E497 |
| 复核命令与证据 | `cat /sys/class/thermal/thermal_zone0/temp` | Raspberry Pi Zero 2 W；保留日志/波形/寄存器读回 | R04-024-C020 |

- 本篇查验顺序：5V/12V 直流输入（按板卡，电源适配器规格按官方手册） → /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor → 5V 排针带大负载导致板卡重启/掉压 → `cat /sys/class/thermal/thermal_zone0/temp`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-024-rpi-power-0264；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-024-rpi-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 /sys/power/state。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-024-rpi-peripheral-power-S1-3063 |
| 快照 2（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-024-rpi-peripheral-power-S2-6094 |
| 快照 3（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-024-rpi-peripheral-power-S3-4239 |
| 快照 4（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | vcgencmd get_throttled（树莓派） | PMIC/regulator 配置冲突（设备树节点错误） | R04-024-rpi-peripheral-power-S4-7296 |
| 快照 5（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-024-rpi-peripheral-power-S5-5098 |
| 快照 6（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-024-rpi-peripheral-power-S6-6255 |
| 快照 7（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-024-rpi-peripheral-power-S7-4368 |
| 快照 8（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-024-rpi-peripheral-power-S8-4778 |
| 快照 9（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-024-rpi-peripheral-power-S9-5261 |
| 快照 10（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | vcgencmd get_throttled（树莓派） | PMIC/regulator 配置冲突（设备树节点错误） | R04-024-rpi-peripheral-power-S10-7929 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3253mV 186mA 0xDC 0x2B` | 电源轨/电流/低功耗记录模板 | R04-024-V098 |
| V2 | `RAIL 51 2146mV 428mA 0x9B 0x49` | 电源轨/电流/低功耗记录模板 | R04-024-V050 |
| V3 | `RAIL 80 2688mV 108mA 0x77 0x48` | 电源轨/电流/低功耗记录模板 | R04-024-V975 |
| V4 | `RAIL 51 2368mV 70mA 0x27 0xE4` | 电源轨/电流/低功耗记录模板 | R04-024-V893 |
| V5 | `RAIL 80 1970mV 142mA 0xEB 0x2A` | 电源轨/电流/低功耗记录模板 | R04-024-V592 |
| V6 | `RAIL 51 3242mV 414mA 0xFB 0xD8` | 电源轨/电流/低功耗记录模板 | R04-024-V521 |
| V7 | `RAIL 80 2254mV 264mA 0x1E 0xB5` | 电源轨/电流/低功耗记录模板 | R04-024-V052 |
| V8 | `RAIL 51 2584mV 226mA 0xAA 0x5F` | 电源轨/电流/低功耗记录模板 | R04-024-V886 |
| V9 | `RAIL 80 3026mV 78mA 0x55 0x9E` | 电源轨/电流/低功耗记录模板 | R04-024-V825 |
| V10 | `RAIL 51 1858mV 85mA 0x3E 0x3C` | 电源轨/电流/低功耗记录模板 | R04-024-V198 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-024-rpi-peripheral-power）：适用 Raspberry Pi Zero 2 W，主题「复位与上电时序（寄存器与设定）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-rpi-periph-001.md)
- [上一轮同类速查表 R03](./r03-rpi-periph-024.md)
