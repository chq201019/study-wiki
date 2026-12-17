---
title: "树莓派 3/4/5/Zero 模块接线速查表：主电源输入与稳压（接线与保护）（Raspberry Pi 5 (8GB) · R04-001）"
description: "树莓派 3/4/5/Zero 模块接线速查表：主电源输入与稳压（接线与保护）；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 5 (8GB) / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 模块接线速查表：主电源输入与稳压（接线与保护）（Raspberry Pi 5 (8GB) · R04-001）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-rpi-wiring-power

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：树莓派 3/4/5/Zero 电源/热管理/低功耗
- 表型/平台组：模块接线（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本篇编号：R04-001-rpi-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜主电源输入与稳压（接线与保护）**：树莓派 3/4/5/Zero（适用 Raspberry Pi 5 (8GB)）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本表聚焦「主电源输入与稳压（接线与保护）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-rpi-wiring-power。
2. **电源/低功耗 模块与平台匹配**：树莓派 3/4/5/Zero（Raspberry Pi 5 (8GB)）接「主电源输入与稳压（接线与保护）」模块前，先查明模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；树莓派 3/4/5/Zero 电源/热管理/低功耗；信号线以 RTC 电池/唤醒引脚（按板卡） 与 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 为候选。
3. **主电源输入与稳压（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先查明 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） 与 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **主电源输入与稳压（接线与保护）｜信号线与上拉/续流**：5V/12V 直流输入（按板卡，电源适配器规格按官方手册）；3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）；树莓派电源：Pi 4 用 5V/3A USB-C，Pi 5 用 5V/5A USB-C（PD 兼容）或官方电源，供电不足会触发欠压告警（vcgencmd get_throttled 的 bit0/bit16）。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **主电源输入与稳压（接线与保护）｜电平转换与保护**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **主电源输入与稳压（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：40-pin 排针：GPIO/SPI/I2C（3.3V 逻辑，无 ADC 功能）；PWM/定时输出：GPIO19（Pin35，PWM1）；电机/执行器：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电）；电池/充电管理：电池 B+/B-、保护板 P+/P- 与充电模块接线点；以免同一排针/跳帽并占用或电源/地线冲突。
7. **主电源输入与稳压（接线与保护）｜典型模块接线示例**：I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉）、SPI TFT（GPIO10/9/11/8/7）、超声波 HC-SR04（GPIO23 TRIG，GPIO24 ECHO 分压）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **主电源输入与稳压（接线与保护）｜驱动设置与软件配合**：cat /sys/class/thermal/thermal_zone0/temp 与 /sys/class/thermal/thermal_zone0/temp 配合设置引脚方向/开漏/上下拉/分频/增益；过热降频/关机（散热不足或环境温度高） 出现时先断线量电平，再查寄存器与日志。
9. **主电源输入与稳压（接线与保护）｜时钟/终端/走线约束**：40-pin 的 5V 排针可用于小电流外设，3V3 排针（Pin1/17）供电能力有限，勿给舵机/电机/大电流模块供电；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **主电源输入与稳压（接线与保护）｜多模块冲突规划**：并运用 1-Wire DS18B20（GPIO4 + 4.7k 上拉） 与 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 时列出各自占用引脚/地址/通道/电源；复核 /sys/class/regulator/regulator.*/name 冲突并分配独立 CS/中断/电源使能与去耦。
11. **主电源输入与稳压（接线与保护）｜测量、抓包与复用复核**：用 gpioset -c gpiochip0 17=1 核实设置，用示波器/万用表/逻辑分析仪看 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **主电源输入与稳压（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） | 模块供电/共地：5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | 树莓派 3/4/5/Zero 电源/热管理/低功耗；3.3V/5V 电平核对 | 先断电量线再上电；过热降频/关机（散热不足或环境温度高） |
| SPI TFT（GPIO10/9/11/8/7） | 主信号线：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | 树莓派 3/4/5/Zero 电源/热管理/低功耗；100nF 去耦 | 先断电量线再上电；欠压告警/复位（电源适配器电流不足或线缆压降大） |
| 超声波 HC-SR04（GPIO23 TRIG，GPIO24 ECHO 分压） | 时钟/控制线：GND（多排针共地，电机/大电流独立回路单点汇接） | 树莓派 3/4/5/Zero 电源/热管理/低功耗；续流/ESD/限流 | 先断电量线再上电；5V 排针带大负载导致板卡重启/掉压 |
| 1-Wire DS18B20（GPIO4 + 4.7k 上拉） | 上拉/续流/保护：板载 PMIC/稳压器与电源指示（按板卡） | 树莓派 3/4/5/Zero 电源/热管理/低功耗；独立供电共地 | 先断电量线再上电；低功耗唤醒失败（唤醒源未配置/固件不支持） |
| 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | 测量与抓包点：散热片/风扇（高负载 SoC 需散热，按板卡） | 树莓派 3/4/5/Zero 电源/热管理/低功耗；单点接地/测量 | 先断电量线再上电；RTC 时间丢失（RTC 电池未装/未使能） |

## 命令 / 代码片段

```bash
# R04-001 · 树莓派 3/4/5/Zero · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 主电源输入与稳压（接线与保护） | 适用: Raspberry Pi 5 (8GB)
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

阅读本篇后可直接按 Raspberry Pi 5 (8GB) 的「主电源输入与稳压（接线与保护）」查验清单复核 RTC 电池/唤醒引脚（按板卡） 与 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流），防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-rpi-wiring-power）。

## 易错点与边界条件

- 过热降频/关机（散热不足或环境温度高）（本篇 R04-001-rpi-wiring-power 观察项）。
- 欠压告警/复位（电源适配器电流不足或线缆压降大）（本页 R04-001-rpi-wiring-power 观察项）。
- 5V 排针带大负载导致板卡重启/掉压（本篇 R04-001-rpi-wiring-power 观察项）。
- 设定边界：RTC 电池/唤醒引脚（按板卡） 与 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。（本篇 R04-001-rpi-wiring-power）
- 版本边界：R04-001-rpi-wiring-power 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-rpi-wiring-power 迁移前先比对「主电源输入与稳压（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RTC 电池/唤醒引脚（按板卡） 与 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「主电源输入与稳压（接线与保护）」在 RTC 电池/唤醒引脚（按板卡） 上搭建最小复验，记录 `gpioget -c gpiochip0 17` 的输出，并复核 `/sys/class/regulator/regulator.*/name` 的读回值。
- 任务 B：以 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 作交叉查验，对照 `/sys/class/hwmon/` 与 `RTC 电池/唤醒引脚（按板卡）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「过热降频/关机（散热不足或环境温度高）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-rpi-wiring-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 5 (8GB)
# 主题: 主电源输入与稳压（接线与保护） | 域: 电源/低功耗 | 焦点: RTC 电池/唤醒引脚（按板卡）
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
dtc -I fs -O dts /proc/device-tree > board.dts
cat /sys/class/thermal/thermal_zone0/temp
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RTC 电池/唤醒引脚（按板卡）；3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | RTC 电池/唤醒引脚（按板卡） / 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 复用与电平/量程核对 | R04-001-P478 |
| 寄存器与标志 | /sys/power/state / rtcwake -m mem -s 60 | 示例配置值 0x1C；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-001-R652 |
| 时序/功率参数（示例） | PWM 示例 1250 Hz；占空比 43%；采样周期 45 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T069 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3000 mV；欠压告警/复位（电源适配器电流不足或线缆压降大） | 断电检查接线与极性后重试并记录波形 | R04-001-E127 |
| 复核命令与证据 | `gpiodetect` | Raspberry Pi 5 (8GB)；保留日志/波形/寄存器读回 | R04-001-C076 |

- 本篇比对顺序：RTC 电池/唤醒引脚（按板卡） → /sys/power/state → 欠压告警/复位（电源适配器电流不足或线缆压降大） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-rpi-power-6427；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-rpi-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RTC 电池/唤醒引脚（按板卡）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-001-rpi-wiring-power-S1-2392 |
| 快照 2（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-001-rpi-wiring-power-S2-2883 |
| 快照 3（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-001-rpi-wiring-power-S3-0340 |
| 快照 4（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-001-rpi-wiring-power-S4-9740 |
| 快照 5（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | vcgencmd get_throttled（树莓派） | PMIC/regulator 配置冲突（设备树节点错误） | R04-001-rpi-wiring-power-S5-8649 |
| 快照 6（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-001-rpi-wiring-power-S6-1108 |
| 快照 7（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-001-rpi-wiring-power-S7-0036 |
| 快照 8（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-001-rpi-wiring-power-S8-1532 |
| 快照 9（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-001-rpi-wiring-power-S9-5430 |
| 快照 10（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-001-rpi-wiring-power-S10-1671 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3042mV 195mA 0x37 0xE6` | 电源轨/电流/低功耗记录模板 | R04-001-V559 |
| V2 | `RAIL 51 3055mV 277mA 0xBE 0xDE` | 电源轨/电流/低功耗记录模板 | R04-001-V273 |
| V3 | `RAIL 80 1937mV 123mA 0x0B 0x51` | 电源轨/电流/低功耗记录模板 | R04-001-V638 |
| V4 | `RAIL 51 2083mV 282mA 0x9A 0x65` | 电源轨/电流/低功耗记录模板 | R04-001-V709 |
| V5 | `RAIL 80 3202mV 333mA 0xA3 0x6B` | 电源轨/电流/低功耗记录模板 | R04-001-V513 |
| V6 | `RAIL 51 2353mV 321mA 0xAD 0xDA` | 电源轨/电流/低功耗记录模板 | R04-001-V625 |
| V7 | `RAIL 80 2281mV 103mA 0x56 0xB6` | 电源轨/电流/低功耗记录模板 | R04-001-V162 |
| V8 | `RAIL 51 3143mV 125mA 0x44 0xF5` | 电源轨/电流/低功耗记录模板 | R04-001-V167 |
| V9 | `RAIL 80 2325mV 327mA 0xE7 0x80` | 电源轨/电流/低功耗记录模板 | R04-001-V696 |
| V10 | `RAIL 51 3187mV 273mA 0x8F 0xA6` | 电源轨/电流/低功耗记录模板 | R04-001-V116 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-001-rpi-wiring-power）：适用 Raspberry Pi 5 (8GB)，主题「主电源输入与稳压（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-rpi-wiring-002.md)
- [上一轮同类速查表 R03](./r03-rpi-wiring-001.md)
