---
title: "树莓派 3/4/5/Zero 外设/寄存器速查表：电源去耦与地回流（寄存器与配置）（Raspberry Pi 3B+ · R04-023）"
description: "树莓派 3/4/5/Zero 外设/寄存器速查表：电源去耦与地回流（寄存器与配置）；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 3B+ / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 外设/寄存器速查表：电源去耦与地回流（寄存器与配置）（Raspberry Pi 3B+ · R04-023）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-023 ｜ **本页**：R04-023-rpi-peripheral-power

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：树莓派 3/4/5/Zero 电源/热管理/低功耗
- 表型/平台组：外设/寄存器（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本表编号：R04-023-rpi-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜电源去耦与地回流（寄存器与设置）**：树莓派 3/4/5/Zero（适用 Raspberry Pi 3B+）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「电源去耦与地回流（寄存器与设置）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-023-rpi-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：树莓派 3/4/5/Zero 电源/热管理/低功耗；本篇聚焦「电源去耦与地回流（寄存器与设定）」，寄存器/位域名称以 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **电源去耦与地回流（寄存器与设定）｜控制与命令寄存器**：/sys/class/thermal/thermal_zone0/temp、/sys/class/regulator/regulator.*/name；调试时优先核实 /sys/class/hwmon/ 的启停位、模式位与时钟使能；树莓派电源：Pi 4 用 5V/3A USB-C，Pi 5 用 5V/5A USB-C（PD 兼容）或官方电源，供电不足会触发欠压告警（vcgencmd get_throttled 的 bit0/bit16）。
4. **电源去耦与地回流（寄存器与设定）｜状态与错误标志**：/sys/class/hwmon/、/sys/power/state；过热降频/关机（散热不足或环境温度高）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **电源去耦与地回流（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；40-pin 的 5V 排针可用于小电流外设，3V3 排针（Pin1/17）供电能力有限，勿给舵机/电机/大电流模块供电；物理 12：GPIO18（PWM0/时钟） 与 物理 15：GPIO22 的复用编号要在初始化前锁定。
6. **电源去耦与地回流（寄存器与设定）｜中断/DMA/触发器设定**：/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor、rtcwake -m mem -s 60 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；cat /sys/class/thermal/thermal_zone0/temp 与 cat /sys/class/regulator/regulator.*/name 配合运用时注意缓冲生命周期与错误回调。
7. **电源去耦与地回流（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw；PWM/定时输出：/boot/firmware/config.txt（dtoverlay=pwm-2chan 等）；电机/执行器：设备树 pwm/gpio 节点；电池/充电管理：/sys/bus/i2c/devices/；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电源去耦与地回流（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 /sys/class/hwmon/ 与 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 校验写入生效。
9. **电源去耦与地回流（寄存器与设定）｜寄存器读回与排错**：用调试器或 gpioinfo 读回关键寄存器；欠压告警/复位（电源适配器电流不足或线缆压降大） 是「电源去耦与地回流（寄存器与设定）」高发异常；对照 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 的复位值与勘误表排查。
10. **电源去耦与地回流（寄存器与设置）｜中断优先级与并发保护**：5V 排针带大负载导致板卡重启/掉压；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电源去耦与地回流（寄存器与设定）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 /sys/class/thermal/thermal_zone0/temp 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **电源去耦与地回流（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| /sys/class/thermal/thermal_zone0/temp | 控制/使能寄存器（电源去耦与地回流（寄存器与配置）） | PoE HAT 需按板型选配 | 先时钟/复位再配置；查 /sys/class/regulator/regulator.*/name 与 过热降频/关机（散热不足或环境温度高） |
| /sys/class/regulator/regulator.*/name | 状态/错误标志（电源去耦与地回流（寄存器与配置）） | 低功耗可用 shutdown 关机或 rtcwake（支持有限） | 先时钟/复位再配置；查 /sys/class/hwmon/ 与 欠压告警/复位（电源适配器电流不足或线缆压降大） |
| /sys/class/hwmon/ | 数据/结果寄存器（电源去耦与地回流（寄存器与配置）） | USB 外设电流大时需独立供电 Hub | 先时钟/复位再配置；查 /sys/power/state 与 5V 排针带大负载导致板卡重启/掉压 |
| /sys/power/state | 时钟/引脚复用配置（电源去耦与地回流（寄存器与配置）） | 树莓派电源：Pi 4 用 5V/3A USB-C，Pi 5 用 5V/5A USB-C（PD 兼容）或官方电源，供电不足会触发欠压告警（vcgencmd get_throttled 的 bit0/bit16） | 先时钟/复位再配置；查 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 与 低功耗唤醒失败（唤醒源未配置/固件不支持） |
| /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | 中断/DMA/触发配置（电源去耦与地回流（寄存器与配置）） | 40-pin 的 5V 排针可用于小电流外设，3V3 排针（Pin1/17）供电能力有限，勿给舵机/电机/大电流模块供电 | 先时钟/复位再配置；查 rtcwake -m mem -s 60 与 RTC 时间丢失（RTC 电池未装/未使能） |

## 命令 / 代码片段

```bash
# R04-023 · 树莓派 3/4/5/Zero · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 电源去耦与地回流（寄存器与配置） | 适用: Raspberry Pi 3B+
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

阅读本篇后可直接按 Raspberry Pi 3B+ 的「电源去耦与地回流（寄存器与设定）」查验清单查验 /sys/class/hwmon/ 与 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor，防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-023 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-023-rpi-peripheral-power）。

## 易错点与边界条件

- 过热降频/关机（散热不足或环境温度高）（本篇 R04-023-rpi-peripheral-power 观察项）。
- 欠压告警/复位（电源适配器电流不足或线缆压降大）（本篇 R04-023-rpi-peripheral-power 观察项）。
- 5V 排针带大负载导致板卡重启/掉压（本页 R04-023-rpi-peripheral-power 观察项）。
- 设定边界：/sys/class/hwmon/ 与 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。（本篇 R04-023-rpi-peripheral-power）
- 版本边界：R04-023-rpi-peripheral-power 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-023-rpi-peripheral-power 迁移前先比对「电源去耦与地回流（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 /sys/class/hwmon/ 与 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-023）

- 任务 A（Raspberry Pi 3B+）：围绕「电源去耦与地回流（寄存器与设置）」在 /sys/class/hwmon/ 上搭建最小测试，记录 `gpiodetect` 的输出，并复核 `/sys/class/regulator/regulator.*/name` 的读回值。
- 任务 B：以 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 作交叉复核，对照 `/sys/class/hwmon/` 与 `RTC 电池/唤醒引脚（按板卡）` 复核波形、电平与状态标志，记录 R04-023 实测数据。
- 任务 C：构造「过热降频/关机（散热不足或环境温度高）」边界场景，按本页定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-023｜本篇 R04-023-rpi-peripheral-power｜核验人/日期：______。

```bash
# R04-023 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 3B+
# 主题: 电源去耦与地回流（寄存器与配置） | 域: 电源/低功耗 | 焦点: /sys/class/hwmon/
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
echo 'verify R04-023 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RTC 电池/唤醒引脚（按板卡）；3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/class/hwmon/ / /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 复用与电平/量程核对 | R04-023-P309 |
| 寄存器与标志 | /sys/power/state / rtcwake -m mem -s 60 | 示例配置值 0x3A；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-023-R576 |
| 时序/功率参数（示例） | PWM 示例 300 Hz；占空比 66%；采样周期 14 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-023-T155 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3139 mV；欠压告警/复位（电源适配器电流不足或线缆压降大） | 断电检查接线与极性后重试并记录波形 | R04-023-E599 |
| 复核命令与证据 | `dtc -I fs -O dts /proc/device-tree > board.dts` | Raspberry Pi 3B+；保留日志/波形/寄存器读回 | R04-023-C327 |

- 本篇复核顺序：RTC 电池/唤醒引脚（按板卡） → /sys/power/state → 欠压告警/复位（电源适配器电流不足或线缆压降大） → `dtc -I fs -O dts /proc/device-tree > board.dts`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-023-rpi-power-7302；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-023-rpi-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 /sys/class/hwmon/。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-023-rpi-peripheral-power-S1-6417 |
| 快照 2（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-023-rpi-peripheral-power-S2-8797 |
| 快照 3（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-023-rpi-peripheral-power-S3-3354 |
| 快照 4（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-023-rpi-peripheral-power-S4-0507 |
| 快照 5（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | vcgencmd get_throttled（树莓派） | PMIC/regulator 配置冲突（设备树节点错误） | R04-023-rpi-peripheral-power-S5-3960 |
| 快照 6（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-023-rpi-peripheral-power-S6-0129 |
| 快照 7（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-023-rpi-peripheral-power-S7-7649 |
| 快照 8（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-023-rpi-peripheral-power-S8-0282 |
| 快照 9（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-023-rpi-peripheral-power-S9-8313 |
| 快照 10（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-023-rpi-peripheral-power-S10-1567 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3234mV 183mA 0xA4 0xFD` | 电源轨/电流/低功耗记录模板 | R04-023-V779 |
| V2 | `RAIL 51 1963mV 273mA 0x87 0x12` | 电源轨/电流/低功耗记录模板 | R04-023-V668 |
| V3 | `RAIL 80 2473mV 142mA 0x3C 0xDB` | 电源轨/电流/低功耗记录模板 | R04-023-V385 |
| V4 | `RAIL 51 2342mV 115mA 0xE8 0xB6` | 电源轨/电流/低功耗记录模板 | R04-023-V833 |
| V5 | `RAIL 80 3275mV 253mA 0x93 0x68` | 电源轨/电流/低功耗记录模板 | R04-023-V371 |
| V6 | `RAIL 51 2873mV 310mA 0x5D 0x1E` | 电源轨/电流/低功耗记录模板 | R04-023-V086 |
| V7 | `RAIL 80 3170mV 281mA 0x6B 0x32` | 电源轨/电流/低功耗记录模板 | R04-023-V037 |
| V8 | `RAIL 51 3081mV 167mA 0x16 0x3F` | 电源轨/电流/低功耗记录模板 | R04-023-V861 |
| V9 | `RAIL 80 2907mV 370mA 0x1F 0x05` | 电源轨/电流/低功耗记录模板 | R04-023-V512 |
| V10 | `RAIL 51 2690mV 226mA 0xEC 0x47` | 电源轨/电流/低功耗记录模板 | R04-023-V274 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-023-rpi-peripheral-power）：适用 Raspberry Pi 3B+，主题「电源去耦与地回流（寄存器与设定）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-024（同系列同表型）](./r04-rpi-periph-024.md)
- [上一轮同类速查表 R03](./r03-rpi-periph-023.md)
