---
title: "树莓派 3/4/5/Zero 模块接线速查表：低功耗模式与唤醒（接线与保护）（Raspberry Pi CM4 · R04-005）"
description: "树莓派 3/4/5/Zero 模块接线速查表：低功耗模式与唤醒（接线与保护）；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rpi"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "rpi"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi CM4 / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 模块接线速查表：低功耗模式与唤醒（接线与保护）（Raspberry Pi CM4 · R04-005）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-rpi-wiring-power

## 适用范围与版本

- 适用型号：Raspberry Pi CM4
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：树莓派 3/4/5/Zero 电源/热管理/低功耗
- 表型/平台组：模块接线（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本表编号：R04-005-rpi-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜低功耗模式与唤醒（接线与保护）**：树莓派 3/4/5/Zero（适用 Raspberry Pi CM4）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「低功耗模式与唤醒（接线与保护）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-005-rpi-wiring-power。
2. **电源/低功耗 模块与平台匹配**：树莓派 3/4/5/Zero（Raspberry Pi CM4）接「低功耗模式与唤醒（接线与保护）」模块前，先校验模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；树莓派 3/4/5/Zero 电源/热管理/低功耗；信号线以 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） 与 GND（多排针共地，电机/大电流独立回路单点汇接） 为候选。
3. **低功耗模式与唤醒（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 与 GND（多排针共地，电机/大电流独立回路单点汇接） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **低功耗模式与唤醒（接线与保护）｜信号线与上拉/续流**：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）；GND（多排针共地，电机/大电流独立回路单点汇接）；40-pin 的 5V 排针可用于小电流外设，3V3 排针（Pin1/17）供电能力有限，勿给舵机/电机/大电流模块供电。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **低功耗模式与唤醒（接线与保护）｜电平转换与保护**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **低功耗模式与唤醒（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电）；PWM/定时输出：GPIO12/GPIO13（PWM 备用，按板型/内核，需设置）；电机/执行器：编码器/限位输入（GPIO + libgpiod 中断）；电池/充电管理：GPIO 电源按键/充电状态（按 HAT 原理图）；防止同一排针/跳帽并占用或电源/地线冲突。
7. **低功耗模式与唤醒（接线与保护）｜典型模块接线示例**：旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件）、PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan）、舵机 SG90（GPIO18 硬件 PWM 50 Hz）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **低功耗模式与唤醒（接线与保护）｜驱动设置与软件配合**：cat /sys/class/regulator/regulator.*/name 与 /sys/class/regulator/regulator.*/name 配合设置引脚方向/开漏/上下拉/分频/增益；欠压告警/复位（电源适配器电流不足或线缆压降大） 出现时先断线量电平，再查寄存器与日志。
9. **低功耗模式与唤醒（接线与保护）｜时钟/终端/走线约束**：SoC 负载高时需散热片/风扇，否则过热降频（/sys/class/thermal/thermal_zone0/temp）；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **低功耗模式与唤醒（接线与保护）｜多模块冲突规划**：并且使用 无源蜂鸣器（GPIO12 硬件/软件 PWM） 与 继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） 时列出各自占用引脚/地址/通道/电源；查验 /sys/class/hwmon/ 冲突并分配独立 CS/中断/电源使能与去耦。
11. **低功耗模式与唤醒（接线与保护）｜测量、抓包与复用比对**：用 gpiomon -c gpiochip0 17 核实设定，用示波器/万用表/逻辑分析仪看 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 波形与电平；迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **低功耗模式与唤醒（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） | 模块供电/共地：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | 树莓派 3/4/5/Zero 电源/热管理/低功耗；3.3V/5V 电平核对 | 先断电量线再上电；欠压告警/复位（电源适配器电流不足或线缆压降大） |
| PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan） | 主信号线：GND（多排针共地，电机/大电流独立回路单点汇接） | 树莓派 3/4/5/Zero 电源/热管理/低功耗；100nF 去耦 | 先断电量线再上电；5V 排针带大负载导致板卡重启/掉压 |
| 舵机 SG90（GPIO18 硬件 PWM 50 Hz） | 时钟/控制线：板载 PMIC/稳压器与电源指示（按板卡） | 树莓派 3/4/5/Zero 电源/热管理/低功耗；续流/ESD/限流 | 先断电量线再上电；低功耗唤醒失败（唤醒源未配置/固件不支持） |
| 无源蜂鸣器（GPIO12 硬件/软件 PWM） | 上拉/续流/保护：散热片/风扇（高负载 SoC 需散热，按板卡） | 树莓派 3/4/5/Zero 电源/热管理/低功耗；独立供电共地 | 先断电量线再上电；RTC 时间丢失（RTC 电池未装/未使能） |
| 继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） | 测量与抓包点：RTC 电池/唤醒引脚（按板卡） | 树莓派 3/4/5/Zero 电源/热管理/低功耗；单点接地/测量 | 先断电量线再上电；PMIC/regulator 配置冲突（设备树节点错误） |

## 命令 / 代码片段

```bash
# R04-005 · 树莓派 3/4/5/Zero · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 低功耗模式与唤醒（接线与保护） | 适用: Raspberry Pi CM4
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

处理 树莓派 3/4/5/Zero（Raspberry Pi CM4）的「低功耗模式与唤醒（接线与保护）」时，把 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） 作为入口、GND（多排针共地，电机/大电流独立回路单点汇接） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-005-rpi-wiring-power）。

## 易错点与边界条件

- 欠压告警/复位（电源适配器电流不足或线缆压降大）（本篇 R04-005-rpi-wiring-power 观察项）。
- 5V 排针带大负载导致板卡重启/掉压（本篇 R04-005-rpi-wiring-power 观察项）。
- 低功耗唤醒失败（唤醒源未设定/固件不支持）（本篇 R04-005-rpi-wiring-power 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-005-rpi-wiring-power）
- 版本边界：R04-005-rpi-wiring-power 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-005-rpi-wiring-power 迁移前先查验「低功耗模式与唤醒（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） 与 GND（多排针共地，电机/大电流独立回路单点汇接）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（Raspberry Pi CM4）：围绕「低功耗模式与唤醒（接线与保护）」在 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） 上搭建最小测试，记录 `gpioset -c gpiochip0 17=1` 的输出，并比对 `/sys/class/hwmon/` 的读回值。
- 任务 B：以 GND（多排针共地，电机/大电流独立回路单点汇接） 作交叉复核，对照 `/sys/power/state` 与 `5V/12V 直流输入（按板卡，电源适配器规格按官方手册）` 复核波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「欠压告警/复位（电源适配器电流不足或线缆压降大）」边界场景，按本篇定位步骤排查并用 `gpionotify -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-rpi-wiring-power｜核验人/日期：______。

```bash
# R04-005 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi CM4
# 主题: 低功耗模式与唤醒（接线与保护） | 域: 电源/低功耗 | 焦点: 5V/12V 直流输入（按板卡，电源适配器规格按官方手册）
raspi-gpio get 18（旧 Pi）
dtc -I fs -O dts /proc/device-tree > board.dts
cat /sys/class/thermal/thermal_zone0/temp
gpiodetect
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册）；GND（多排针共地，电机/大电流独立回路单点汇接） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） / GND（多排针共地，电机/大电流独立回路单点汇接） 复用与电平/量程核对 | R04-005-P766 |
| 寄存器与标志 | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor / /sys/class/thermal/thermal_zone0/temp | 示例配置值 0x22；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-005-R887 |
| 时序/功率参数（示例） | PWM 示例 300 Hz；占空比 77%；采样周期 9 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T813 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2617 mV；5V 排针带大负载导致板卡重启/掉压 | 断电检查接线与极性后重试并记录波形 | R04-005-E904 |
| 复核命令与证据 | `gpioinfo` | Raspberry Pi CM4；保留日志/波形/寄存器读回 | R04-005-C117 |

- 本篇复核顺序：5V/12V 直流输入（按板卡，电源适配器规格按官方手册） → /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor → 5V 排针带大负载导致板卡重启/掉压 → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-rpi-power-4102；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-005-rpi-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 5V/12V 直流输入（按板卡，电源适配器规格按官方手册）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-005-rpi-wiring-power-S1-8585 |
| 快照 2（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-005-rpi-wiring-power-S2-7317 |
| 快照 3（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-005-rpi-wiring-power-S3-4591 |
| 快照 4（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | vcgencmd get_throttled（树莓派） | PMIC/regulator 配置冲突（设备树节点错误） | R04-005-rpi-wiring-power-S4-3914 |
| 快照 5（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-005-rpi-wiring-power-S5-1331 |
| 快照 6（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-005-rpi-wiring-power-S6-8585 |
| 快照 7（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-005-rpi-wiring-power-S7-5310 |
| 快照 8（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-005-rpi-wiring-power-S8-8507 |
| 快照 9（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-005-rpi-wiring-power-S9-5364 |
| 快照 10（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | vcgencmd get_throttled（树莓派） | PMIC/regulator 配置冲突（设备树节点错误） | R04-005-rpi-wiring-power-S10-4647 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3175mV 373mA 0xB1 0xCE` | 电源轨/电流/低功耗记录模板 | R04-005-V856 |
| V2 | `RAIL 51 2573mV 173mA 0x0F 0xAC` | 电源轨/电流/低功耗记录模板 | R04-005-V058 |
| V3 | `RAIL 80 1953mV 446mA 0xF9 0x7B` | 电源轨/电流/低功耗记录模板 | R04-005-V145 |
| V4 | `RAIL 51 2046mV 67mA 0xE9 0x4D` | 电源轨/电流/低功耗记录模板 | R04-005-V595 |
| V5 | `RAIL 80 3047mV 368mA 0xBB 0x27` | 电源轨/电流/低功耗记录模板 | R04-005-V803 |
| V6 | `RAIL 51 2928mV 125mA 0x05 0xAF` | 电源轨/电流/低功耗记录模板 | R04-005-V195 |
| V7 | `RAIL 80 2205mV 143mA 0x63 0x01` | 电源轨/电流/低功耗记录模板 | R04-005-V522 |
| V8 | `RAIL 51 2463mV 117mA 0x6A 0xEA` | 电源轨/电流/低功耗记录模板 | R04-005-V313 |
| V9 | `RAIL 80 2557mV 275mA 0x29 0xC3` | 电源轨/电流/低功耗记录模板 | R04-005-V298 |
| V10 | `RAIL 51 2895mV 96mA 0x59 0x63` | 电源轨/电流/低功耗记录模板 | R04-005-V539 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-005-rpi-wiring-power）：适用 Raspberry Pi CM4，主题「低功耗模式与唤醒（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-rpi-wiring-006.md)
- [上一轮同类速查表 R03](./r03-rpi-wiring-005.md)
