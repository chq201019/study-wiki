---
title: "树莓派 3/4/5/Zero API 对照速查表：保险丝与反接保护（API 与寄存器）（Raspberry Pi 4B · R04-002）"
description: "树莓派 3/4/5/Zero API 对照速查表：保险丝与反接保护（API 与寄存器）；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/rpi"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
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

# 树莓派 3/4/5/Zero API 对照速查表：保险丝与反接保护（API 与寄存器）（Raspberry Pi 4B · R04-002）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-rpi-api-power

## 适用范围与版本

- 适用型号：Raspberry Pi 4B
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：树莓派 3/4/5/Zero 电源/热管理/低功耗
- 表型/平台组：API 对照（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本表编号：R04-002-rpi-api-power

## 12 个核心要点

1. **主题定位与适用范围｜保险丝与反接保护（API 与寄存器）**：树莓派 3/4/5/Zero（适用 Raspberry Pi 4B）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本表聚焦「保险丝与反接保护（API 与寄存器）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-rpi-api-power。
2. **保险丝与反接保护（API 与寄存器）｜API 体系与版本**：树莓派 3/4/5/Zero（Raspberry Pi 4B）运用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）。本篇聚焦「保险丝与反接保护（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **保险丝与反接保护（API 与寄存器）｜初始化与引脚设置 API**：rtcwake -m mem -s 60、cat /sys/class/thermal/thermal_zone0/temp；配合 rtcwake -m mem -s 60 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **保险丝与反接保护（API 与寄存器）｜采样/输出/读写 API**：cat /sys/class/regulator/regulator.*/name、cat /sys/power/state；实板测试重点 cat /sys/class/regulator/regulator.*/name 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **保险丝与反接保护（API 与寄存器）｜寄存器与 API 对照**：rtcwake -m mem -s 60、/sys/class/thermal/thermal_zone0/temp、/sys/class/regulator/regulator.*/name 分别相应控制/状态/数据路径；USB 外设电流大时需独立供电 Hub。
6. **保险丝与反接保护（API 与寄存器）｜回调/中断/错误处理 API**：vcgencmd get_throttled（树莓派）、dmesg | grep -i -E 'thermal|regulator|brownout'；PMIC/regulator 设置冲突（设备树节点错误）；比对每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **保险丝与反接保护（API 与寄存器）｜超时、重试与故障恢复 API**：过热降频/关机（散热不足或环境温度高）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **保险丝与反接保护（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：校准：用万用表对比采样值与参考电压/分压比；PWM/定时输出：ls /sys/class/pwm/（查明 pwmchip 存在）；电机/执行器：gpioinfo；电池/充电管理：i2cdetect -y 1；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **保险丝与反接保护（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **保险丝与反接保护（API 与寄存器）｜调试与复验 API 用法**：dtc -I fs -O dts /proc/device-tree > board.dts；cat /sys/class/thermal/thermal_zone0/temp；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **保险丝与反接保护（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **保险丝与反接保护（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 保险丝与反接保护（API 与寄存器） 功能 1 | `rtcwake -m mem -s 60` | `/sys/class/thermal/thermal_zone0/temp`（错误：PMIC/regulator 配置冲突（设备树节点错误）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 RTC 电池/唤醒引脚（按板卡） |
| 保险丝与反接保护（API 与寄存器） 功能 2 | `cat /sys/class/thermal/thermal_zone0/temp` | `/sys/class/regulator/regulator.*/name`（错误：过热降频/关机（散热不足或环境温度高）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） |
| 保险丝与反接保护（API 与寄存器） 功能 3 | `cat /sys/class/regulator/regulator.*/name` | `/sys/class/hwmon/`（错误：欠压告警/复位（电源适配器电流不足或线缆压降大）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） |
| 保险丝与反接保护（API 与寄存器） 功能 4 | `cat /sys/power/state` | `/sys/power/state`（错误：5V 排针带大负载导致板卡重启/掉压） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 GND（多排针共地，电机/大电流独立回路单点汇接） |
| 保险丝与反接保护（API 与寄存器） 功能 5 | `vcgencmd get_throttled（树莓派）` | `/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor`（错误：低功耗唤醒失败（唤醒源未配置/固件不支持）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 板载 PMIC/稳压器与电源指示（按板卡） |

## 命令 / 代码片段

```bash
# R04-002 · 树莓派 3/4/5/Zero · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 保险丝与反接保护（API 与寄存器） | 适用: Raspberry Pi 4B
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

围绕 树莓派 3/4/5/Zero 的「保险丝与反接保护（API 与寄存器）」，先在实板或仿真中测试 cat /sys/class/regulator/regulator.*/name，再对照 vcgencmd get_throttled（树莓派） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-rpi-api-power）。

## 易错点与边界条件

- PMIC/regulator 设置冲突（设备树节点错误）（本篇 R04-002-rpi-api-power 观察项）。
- 过热降频/关机（散热不足或环境温度高）（本篇 R04-002-rpi-api-power 观察项）。
- 欠压告警/复位（电源适配器电流不足或线缆压降大）（本页 R04-002-rpi-api-power 观察项）。
- 复现边界：R04-002 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-002-rpi-api-power）
- 版本边界：R04-002-rpi-api-power 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-rpi-api-power 迁移前先复核「保险丝与反接保护（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 cat /sys/class/regulator/regulator.*/name 与 vcgencmd get_throttled（树莓派）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（Raspberry Pi 4B）：围绕「保险丝与反接保护（API 与寄存器）」在 cat /sys/class/regulator/regulator.*/name 上搭建最小复验，记录 `raspi-gpio get 18（旧 Pi）` 的输出，并查验 `/sys/class/thermal/thermal_zone0/temp` 的读回值。
- 任务 B：以 vcgencmd get_throttled（树莓派） 作交叉排查，对照 `/sys/class/regulator/regulator.*/name` 与 `散热片/风扇（高负载 SoC 需散热，按板卡）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「PMIC/regulator 设置冲突（设备树节点错误）」边界场景，按本页定位步骤排查并用 `cat /sys/class/thermal/thermal_zone0/temp` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-rpi-api-power｜核验人/日期：______。

```bash
# R04-002 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 4B
# 主题: 保险丝与反接保护（API 与寄存器） | 域: 电源/低功耗 | 焦点: cat /sys/class/regulator/regulator.*/name
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 散热片/风扇（高负载 SoC 需散热，按板卡）；5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | cat /sys/class/regulator/regulator.*/name / vcgencmd get_throttled（树莓派） 复用与电平/量程核对 | R04-002-P889 |
| 寄存器与标志 | /sys/class/hwmon/ / /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | 示例配置值 0x1B；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-002-R041 |
| 时序/功率参数（示例） | PWM 示例 1900 Hz；占空比 85%；采样周期 19 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T019 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3323 mV；过热降频/关机（散热不足或环境温度高） | 断电检查接线与极性后重试并记录波形 | R04-002-E852 |
| 复核命令与证据 | `gpionotify -c gpiochip0 17` | Raspberry Pi 4B；保留日志/波形/寄存器读回 | R04-002-C358 |

- 本篇比对顺序：散热片/风扇（高负载 SoC 需散热，按板卡） → /sys/class/hwmon/ → 过热降频/关机（散热不足或环境温度高） → `gpionotify -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-rpi-power-5530；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-rpi-api-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 cat /sys/class/regulator/regulator.*/name。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-002-rpi-api-power-S1-2927 |
| 快照 2（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-002-rpi-api-power-S2-4978 |
| 快照 3（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-002-rpi-api-power-S3-6496 |
| 快照 4（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-002-rpi-api-power-S4-5762 |
| 快照 5（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-002-rpi-api-power-S5-6147 |
| 快照 6（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | vcgencmd get_throttled（树莓派） | PMIC/regulator 配置冲突（设备树节点错误） | R04-002-rpi-api-power-S6-6615 |
| 快照 7（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-002-rpi-api-power-S7-2733 |
| 快照 8（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-002-rpi-api-power-S8-9007 |
| 快照 9（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-002-rpi-api-power-S9-6597 |
| 快照 10（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-002-rpi-api-power-S10-8933 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2741mV 117mA 0xA9 0xFE` | 电源轨/电流/低功耗记录模板 | R04-002-V252 |
| V2 | `RAIL 51 3277mV 165mA 0xC0 0xC5` | 电源轨/电流/低功耗记录模板 | R04-002-V053 |
| V3 | `RAIL 80 2485mV 476mA 0x89 0x65` | 电源轨/电流/低功耗记录模板 | R04-002-V546 |
| V4 | `RAIL 51 2916mV 179mA 0x52 0xC9` | 电源轨/电流/低功耗记录模板 | R04-002-V749 |
| V5 | `RAIL 80 3099mV 161mA 0x93 0x53` | 电源轨/电流/低功耗记录模板 | R04-002-V285 |
| V6 | `RAIL 51 2121mV 69mA 0xCE 0x69` | 电源轨/电流/低功耗记录模板 | R04-002-V855 |
| V7 | `RAIL 80 3169mV 249mA 0x29 0x69` | 电源轨/电流/低功耗记录模板 | R04-002-V858 |
| V8 | `RAIL 51 2869mV 198mA 0x10 0xFF` | 电源轨/电流/低功耗记录模板 | R04-002-V342 |
| V9 | `RAIL 80 2638mV 38mA 0xEB 0x90` | 电源轨/电流/低功耗记录模板 | R04-002-V754 |
| V10 | `RAIL 51 2598mV 209mA 0x80 0xD8` | 电源轨/电流/低功耗记录模板 | R04-002-V281 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-002-rpi-api-power）：适用 Raspberry Pi 4B，主题「保险丝与反接保护（API 与寄存器）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-rpi-api-003.md)
- [上一轮同类速查表 R03](./r03-rpi-api-002.md)
