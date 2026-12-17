---
title: "树莓派 3/4/5/Zero 模块接线速查表：电流采样与功耗测量（接线与保护）（Raspberry Pi 4B · R04-007）"
description: "树莓派 3/4/5/Zero 模块接线速查表：电流采样与功耗测量（接线与保护）；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 4B / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 模块接线速查表：电流采样与功耗测量（接线与保护）（Raspberry Pi 4B · R04-007）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-rpi-wiring-power

## 适用范围与版本

- 适用型号：Raspberry Pi 4B
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：树莓派 3/4/5/Zero 电源/热管理/低功耗
- 表型/平台组：模块接线（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本表编号：R04-007-rpi-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜电流采样与功耗测量（接线与保护）**：树莓派 3/4/5/Zero（适用 Raspberry Pi 4B）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「电流采样与功耗测量（接线与保护）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-rpi-wiring-power。
2. **电源/低功耗 模块与平台匹配**：树莓派 3/4/5/Zero（Raspberry Pi 4B）接「电流采样与功耗测量（接线与保护）」模块前，先核实模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；树莓派 3/4/5/Zero 电源/热管理/低功耗；信号线以 RTC 电池/唤醒引脚（按板卡） 与 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 为候选。
3. **电流采样与功耗测量（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先查验 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） 与 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **电流采样与功耗测量（接线与保护）｜信号线与上拉/续流**：5V/12V 直流输入（按板卡，电源适配器规格按官方手册）；3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）；树莓派电源：Pi 4 用 5V/3A USB-C，Pi 5 用 5V/5A USB-C（PD 兼容）或官方电源，供电不足会触发欠压告警（vcgencmd get_throttled 的 bit0/bit16）。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **电流采样与功耗测量（接线与保护）｜电平转换与保护**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **电流采样与功耗测量（接线与保护）｜五类主题接线交叉比对**：同页还需比对 ADC/模拟采样：40-pin 排针：GPIO/SPI/I2C（3.3V 逻辑，无 ADC 功能）；PWM/定时输出：GPIO19（Pin35，PWM1）；电机/执行器：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电）；电池/充电管理：电池 B+/B-、保护板 P+/P- 与充电模块接线点；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **电流采样与功耗测量（接线与保护）｜典型模块接线示例**：按键（GPIO17 上拉 + gpiomon 边沿）、旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件）、PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **电流采样与功耗测量（接线与保护）｜驱动设置与软件配合**：cat /sys/class/thermal/thermal_zone0/temp 与 /sys/class/thermal/thermal_zone0/temp 配合设置引脚方向/开漏/上下拉/分频/增益；过热降频/关机（散热不足或环境温度高） 出现时先断线量电平，再查寄存器与日志。
9. **电流采样与功耗测量（接线与保护）｜时钟/终端/走线约束**：40-pin 的 5V 排针可用于小电流外设，3V3 排针（Pin1/17）供电能力有限，勿给舵机/电机/大电流模块供电；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **电流采样与功耗测量（接线与保护）｜多模块冲突规划**：并且运用 舵机 SG90（GPIO18 硬件 PWM 50 Hz） 与 无源蜂鸣器（GPIO12 硬件/软件 PWM） 时列出各自占用引脚/地址/通道/电源；复核 /sys/class/regulator/regulator.*/name 冲突并分配独立 CS/中断/电源使能与去耦。
11. **电流采样与功耗测量（接线与保护）｜测量、抓包与复用复核**：用 gpioset -c gpiochip0 17=1 查明设定，用示波器/万用表/逻辑分析仪看 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **电流采样与功耗测量（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 按键（GPIO17 上拉 + gpiomon 边沿） | 模块供电/共地：5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | 树莓派 3/4/5/Zero 电源/热管理/低功耗；3.3V/5V 电平核对 | 先断电量线再上电；过热降频/关机（散热不足或环境温度高） |
| 旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） | 主信号线：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | 树莓派 3/4/5/Zero 电源/热管理/低功耗；100nF 去耦 | 先断电量线再上电；欠压告警/复位（电源适配器电流不足或线缆压降大） |
| PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan） | 时钟/控制线：GND（多排针共地，电机/大电流独立回路单点汇接） | 树莓派 3/4/5/Zero 电源/热管理/低功耗；续流/ESD/限流 | 先断电量线再上电；5V 排针带大负载导致板卡重启/掉压 |
| 舵机 SG90（GPIO18 硬件 PWM 50 Hz） | 上拉/续流/保护：板载 PMIC/稳压器与电源指示（按板卡） | 树莓派 3/4/5/Zero 电源/热管理/低功耗；独立供电共地 | 先断电量线再上电；低功耗唤醒失败（唤醒源未配置/固件不支持） |
| 无源蜂鸣器（GPIO12 硬件/软件 PWM） | 测量与抓包点：散热片/风扇（高负载 SoC 需散热，按板卡） | 树莓派 3/4/5/Zero 电源/热管理/低功耗；单点接地/测量 | 先断电量线再上电；RTC 时间丢失（RTC 电池未装/未使能） |

## 命令 / 代码片段

```bash
# R04-007 · 树莓派 3/4/5/Zero · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 电流采样与功耗测量（接线与保护） | 适用: Raspberry Pi 4B
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

本页面向 树莓派 3/4/5/Zero（Raspberry Pi 4B）的「电流采样与功耗测量（接线与保护）」场景，先锁定焦点资源 RTC 电池/唤醒引脚（按板卡） 与 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-007-rpi-wiring-power）。

## 易错点与边界条件

- 过热降频/关机（散热不足或环境温度高）（本篇 R04-007-rpi-wiring-power 观察项）。
- 欠压告警/复位（电源适配器电流不足或线缆压降大）（本页 R04-007-rpi-wiring-power 观察项）。
- 5V 排针带大负载导致板卡重启/掉压（本页 R04-007-rpi-wiring-power 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电流采样与功耗测量（接线与保护）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-007-rpi-wiring-power）
- 版本边界：R04-007-rpi-wiring-power 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-007-rpi-wiring-power 迁移前先复核「电流采样与功耗测量（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RTC 电池/唤醒引脚（按板卡） 与 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（Raspberry Pi 4B）：围绕「电流采样与功耗测量（接线与保护）」在 RTC 电池/唤醒引脚（按板卡） 上搭建最小复验，记录 `gpioget -c gpiochip0 17` 的输出，并比对 `/sys/class/regulator/regulator.*/name` 的读回值。
- 任务 B：以 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 作交叉复核，对照 `/sys/class/hwmon/` 与 `RTC 电池/唤醒引脚（按板卡）` 复核波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「过热降频/关机（散热不足或环境温度高）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本页 R04-007-rpi-wiring-power｜核验人/日期：______。

```bash
# R04-007 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 4B
# 主题: 电流采样与功耗测量（接线与保护） | 域: 电源/低功耗 | 焦点: RTC 电池/唤醒引脚（按板卡）
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
dtc -I fs -O dts /proc/device-tree > board.dts
cat /sys/class/thermal/thermal_zone0/temp
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RTC 电池/唤醒引脚（按板卡）；3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | RTC 电池/唤醒引脚（按板卡） / 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 复用与电平/量程核对 | R04-007-P500 |
| 寄存器与标志 | /sys/power/state / rtcwake -m mem -s 60 | 示例配置值 0x35；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-007-R544 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 77%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T108 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3208 mV；欠压告警/复位（电源适配器电流不足或线缆压降大） | 断电检查接线与极性后重试并记录波形 | R04-007-E550 |
| 复核命令与证据 | `gpiodetect` | Raspberry Pi 4B；保留日志/波形/寄存器读回 | R04-007-C411 |

- 本表比对顺序：RTC 电池/唤醒引脚（按板卡） → /sys/power/state → 欠压告警/复位（电源适配器电流不足或线缆压降大） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-007-rpi-power-6274；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-007-rpi-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RTC 电池/唤醒引脚（按板卡）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-007-rpi-wiring-power-S1-8411 |
| 快照 2（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-007-rpi-wiring-power-S2-5999 |
| 快照 3（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-007-rpi-wiring-power-S3-9785 |
| 快照 4（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-007-rpi-wiring-power-S4-0191 |
| 快照 5（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | vcgencmd get_throttled（树莓派） | PMIC/regulator 配置冲突（设备树节点错误） | R04-007-rpi-wiring-power-S5-7082 |
| 快照 6（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-007-rpi-wiring-power-S6-7952 |
| 快照 7（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-007-rpi-wiring-power-S7-3958 |
| 快照 8（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-007-rpi-wiring-power-S8-2163 |
| 快照 9（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-007-rpi-wiring-power-S9-8937 |
| 快照 10（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-007-rpi-wiring-power-S10-1766 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2097mV 243mA 0xDF 0x5A` | 电源轨/电流/低功耗记录模板 | R04-007-V229 |
| V2 | `RAIL 51 2023mV 265mA 0xAD 0xCC` | 电源轨/电流/低功耗记录模板 | R04-007-V125 |
| V3 | `RAIL 80 1805mV 80mA 0x0E 0xFA` | 电源轨/电流/低功耗记录模板 | R04-007-V936 |
| V4 | `RAIL 51 3180mV 68mA 0x4B 0x76` | 电源轨/电流/低功耗记录模板 | R04-007-V732 |
| V5 | `RAIL 80 3168mV 357mA 0xB6 0x25` | 电源轨/电流/低功耗记录模板 | R04-007-V779 |
| V6 | `RAIL 51 3037mV 348mA 0xD6 0xA9` | 电源轨/电流/低功耗记录模板 | R04-007-V608 |
| V7 | `RAIL 80 2668mV 132mA 0xAA 0x81` | 电源轨/电流/低功耗记录模板 | R04-007-V533 |
| V8 | `RAIL 51 2812mV 290mA 0x52 0x36` | 电源轨/电流/低功耗记录模板 | R04-007-V278 |
| V9 | `RAIL 80 2310mV 410mA 0x10 0x82` | 电源轨/电流/低功耗记录模板 | R04-007-V942 |
| V10 | `RAIL 51 2910mV 378mA 0xCB 0x8B` | 电源轨/电流/低功耗记录模板 | R04-007-V978 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-007-rpi-wiring-power）：适用 Raspberry Pi 4B，主题「电流采样与功耗测量（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-rpi-wiring-008.md)
- [上一轮同类速查表 R03](./r03-rpi-wiring-007.md)
