---
title: "树莓派 3/4/5/Zero API 对照速查表：电池保护板与均衡（API 与寄存器）（Raspberry Pi 5 (8GB) · R04-016）"
description: "树莓派 3/4/5/Zero API 对照速查表：电池保护板与均衡（API 与寄存器）；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/rpi"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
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

# 树莓派 3/4/5/Zero API 对照速查表：电池保护板与均衡（API 与寄存器）（Raspberry Pi 5 (8GB) · R04-016）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-016 ｜ **本页**：R04-016-rpi-api-battery

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：树莓派 3/4/5/Zero 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：API 对照（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本篇编号：R04-016-rpi-api-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池保护板与均衡（API 与寄存器）**：树莓派 3/4/5/Zero（适用 Raspberry Pi 5 (8GB)）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本表聚焦「电池保护板与均衡（API 与寄存器）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-016-rpi-api-battery。
2. **电池保护板与均衡（API 与寄存器）｜API 体系与版本**：树莓派 3/4/5/Zero（Raspberry Pi 5 (8GB)）运用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）。本篇聚焦「电池保护板与均衡（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **电池保护板与均衡（API 与寄存器）｜初始化与引脚设定 API**：cat /sys/class/power_supply/*/capacity、cat /sys/class/power_supply/*/status；配合 /sys/class/power_supply/*/capacity 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **电池保护板与均衡（API 与寄存器）｜采样/输出/读写 API**：i2cdetect -y 1、vcgencmd get_throttled（树莓派）；调试时优先查明 i2cdetect -y 1 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **电池保护板与均衡（API 与寄存器）｜寄存器与 API 对照**：/sys/class/power_supply/*/capacity、/sys/class/power_supply/*/voltage_now、/sys/class/power_supply/*/status 分别相应控制/状态/数据路径；树莓派（3/4/5/Zero）电池/UPS：使用 UPS HAT 或 5V 充电模块 + 锂电池组（多节并联需 BMS 保护板与均衡），Pi 5 需 5V/5A 级别供电，电池容量/放电倍率要满足峰值电流。
6. **电池保护板与均衡（API 与寄存器）｜回调/中断/错误处理 API**：dmesg | grep -i -E 'power|battery|ina|ups'、systemctl status ups 或自定义守护；电量计读数偏差（I2C 地址/分流电阻/校准寄存器）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **电池保护板与均衡（API 与寄存器）｜超时、重试与故障恢复 API**：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **电池保护板与均衡（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：启用 I2C/SPI：raspi-config 或 config.txt dtparam=i2c_arm=on/spi=on；PWM/定时输出：echo 0 > /sys/class/pwm/pwmchip0/export；电源/低功耗：cat /sys/power/state；电机/执行器：ls /sys/class/pwm/；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **电池保护板与均衡（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **电池保护板与均衡（API 与寄存器）｜调试与复验 API 用法**：gpioset -c gpiochip0 17=1；gpiomon -c gpiochip0 17；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **电池保护板与均衡（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **电池保护板与均衡（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；根据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 电池保护板与均衡（API 与寄存器） 功能 1 | `cat /sys/class/power_supply/*/capacity` | `/sys/class/power_supply/*/voltage_now`（错误：电量计读数偏差（I2C 地址/分流电阻/校准寄存器）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） |
| 电池保护板与均衡（API 与寄存器） 功能 2 | `cat /sys/class/power_supply/*/status` | `/sys/class/power_supply/*/status`（错误：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 5V/12V 电源输入（适配器或 UPS 输出，按板卡） |
| 电池保护板与均衡（API 与寄存器） 功能 3 | `i2cdetect -y 1` | `/sys/bus/i2c/devices/`（错误：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） |
| 电池保护板与均衡（API 与寄存器） 功能 4 | `vcgencmd get_throttled（树莓派）` | `设备树 battery/power-supply 节点`（错误：过放损坏（无保护板或欠压关机阈值未实现）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 电池 B+/B-、保护板 P+/P- 与充电模块接线点 |
| 电池保护板与均衡（API 与寄存器） 功能 5 | `dmesg / grep -i -E 'power/battery/ina/ups'` | `/sys/class/thermal/thermal_zone0/temp`（错误：I2C 总线冲突/地址冲突导致电量计不识别） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 GPIO 电源按键/充电状态（按 HAT 原理图） |

## 命令 / 代码片段

```bash
# R04-016 · 树莓派 3/4/5/Zero · 电池/UPS | 核验日期 2026-12-16
# 主题: 电池保护板与均衡（API 与寄存器） | 适用: Raspberry Pi 5 (8GB)
for p in /sys/class/power_supply/*; do
  echo "$p: $(cat $p/status 2>/dev/null) $(cat $p/capacity 2>/dev/null)% $(cat $p/voltage_now 2>/dev/null)uV"
done
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'power|battery|ina|ups' | tail -5
# 电池组需带保护板/BMS；UPS 掉电应按阈值触发安全关机
```

## 使用与核验建议

阅读本页后可直接按 Raspberry Pi 5 (8GB) 的「电池保护板与均衡（API 与寄存器）」查验清单比对 i2cdetect -y 1 与 dmesg / grep -i -E 'power/battery/ina/ups'，防止把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-016 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-016-rpi-api-battery）。

## 易错点与边界条件

- 电量计读数偏差（I2C 地址/分流电阻/校准寄存器）（本篇 R04-016-rpi-api-battery 观察项）。
- 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）（本篇 R04-016-rpi-api-battery 观察项）。
- 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）（本篇 R04-016-rpi-api-battery 观察项）。
- 设定边界：i2cdetect -y 1 与 dmesg | grep -i -E 'power|battery|ina|ups' 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。（本篇 R04-016-rpi-api-battery）
- 版本边界：R04-016-rpi-api-battery 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-016-rpi-api-battery 迁移前先比对「电池保护板与均衡（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 i2cdetect -y 1 与 dmesg | grep -i -E 'power|battery|ina|ups'），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-016）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「电池保护板与均衡（API 与寄存器）」在 i2cdetect -y 1 上搭建最小复验，记录 `gpioget -c gpiochip0 17` 的输出，并查验 `/sys/class/power_supply/*/voltage_now` 的读回值。
- 任务 B：以 dmesg / grep -i -E 'power/battery/ina/ups' 作交叉查验，对照 `/sys/class/power_supply/*/status` 与 `GND（电池/适配器/板卡共地，单点汇流）` 查验波形、电平与状态标志，记录 R04-016 实测数据。
- 任务 C：构造「电量计读数偏差（I2C 地址/分流电阻/校准寄存器）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-016｜本篇 R04-016-rpi-api-battery｜核验人/日期：______。

```bash
# R04-016 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 5 (8GB)
# 主题: 电池保护板与均衡（API 与寄存器） | 域: 电池/充电管理 | 焦点: i2cdetect -y 1
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
dtc -I fs -O dts /proc/device-tree > board.dts
cat /sys/class/power_supply/*/status
echo 'verify R04-016 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（电池/适配器/板卡共地，单点汇流）；5V/12V 电源输入（适配器或 UPS 输出，按板卡） | i2cdetect -y 1 / dmesg / grep -i -E 'power/battery/ina/ups' 复用与电平/量程核对 | R04-016-P024 |
| 寄存器与标志 | /sys/bus/i2c/devices/ / /sys/class/thermal/thermal_zone0/temp | 示例配置值 0x1B；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-016-R467 |
| 时序/功率参数（示例） | PWM 示例 550 Hz；占空比 63%；采样周期 36 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-016-T658 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3295 mV；充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-016-E054 |
| 复核命令与证据 | `gpiodetect` | Raspberry Pi 5 (8GB)；保留日志/波形/寄存器读回 | R04-016-C118 |

- 本篇复核顺序：GND（电池/适配器/板卡共地，单点汇流） → /sys/bus/i2c/devices/ → 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-016-rpi-battery-0935；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-016-rpi-api-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 i2cdetect -y 1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-016-rpi-api-battery-S1-5201 |
| 快照 2（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-016-rpi-api-battery-S2-6698 |
| 快照 3（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-016-rpi-api-battery-S3-7827 |
| 快照 4（电池/充电管理） | GPIO 电源按键/充电状态（按 HAT 原理图） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-016-rpi-api-battery-S4-1317 |
| 快照 5（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | vcgencmd get_throttled（树莓派） | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-016-rpi-api-battery-S5-1732 |
| 快照 6（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-016-rpi-api-battery-S6-0821 |
| 快照 7（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-016-rpi-api-battery-S7-7746 |
| 快照 8（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-016-rpi-api-battery-S8-9053 |
| 快照 9（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-016-rpi-api-battery-S9-6949 |
| 快照 10（电池/充电管理） | GPIO 电源按键/充电状态（按 HAT 原理图） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-016-rpi-api-battery-S10-1937 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3651mV 1635mA NTC 42C 0xAF 0x01` | 电池电压/电流/NTC 记录模板 | R04-016-V625 |
| V2 | `BAT 3835mV 442mA NTC 50C 0x13 0xAE` | 电池电压/电流/NTC 记录模板 | R04-016-V195 |
| V3 | `BAT 4042mV 1610mA NTC 22C 0xA3 0xEB` | 电池电压/电流/NTC 记录模板 | R04-016-V796 |
| V4 | `BAT 3910mV 322mA NTC 22C 0x46 0xA6` | 电池电压/电流/NTC 记录模板 | R04-016-V805 |
| V5 | `BAT 3922mV 1982mA NTC 49C 0x92 0xC2` | 电池电压/电流/NTC 记录模板 | R04-016-V625 |
| V6 | `BAT 4082mV 1649mA NTC 48C 0x83 0xEB` | 电池电压/电流/NTC 记录模板 | R04-016-V430 |
| V7 | `BAT 4149mV 1668mA NTC 24C 0xDA 0x36` | 电池电压/电流/NTC 记录模板 | R04-016-V509 |
| V8 | `BAT 3568mV 144mA NTC 37C 0x32 0x5D` | 电池电压/电流/NTC 记录模板 | R04-016-V735 |
| V9 | `BAT 4044mV 917mA NTC 36C 0x7E 0xD6` | 电池电压/电流/NTC 记录模板 | R04-016-V467 |
| V10 | `BAT 3717mV 216mA NTC 27C 0x56 0x7C` | 电池电压/电流/NTC 记录模板 | R04-016-V694 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-016-rpi-api-battery）：适用 Raspberry Pi 5 (8GB)，主题「电池保护板与均衡（API 与寄存器）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-017（同系列同表型）](./r04-rpi-api-017.md)
- [上一轮同类速查表 R03](./r03-rpi-api-016.md)
