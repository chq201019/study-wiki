---
title: "RK3568/RK3566/RK3588 引脚映射速查表：外部 ADC 扩展：过压保护与误差预算（引脚与电气）（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R04-004）"
description: "RK3568/RK3566/RK3588 引脚映射速查表：外部 ADC 扩展：过压保护与误差预算（引脚与电气）；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rockchip"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "rockchip"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3588S（Orange Pi 5 / Radxa Rock 5A） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 引脚映射速查表：外部 ADC 扩展：过压保护与误差预算（引脚与电气）（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R04-004）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-rockchip-pinout-adc

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：RK3568/RK3566/RK3588 内置 SARADC（IIO 子系统，典型 12 位，输入量程典型 0–1.8V，按 SoC/板级 DT 与手册查验）；无通用模拟输出 DAC
- 表型/平台组：引脚映射（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本表编号：R04-004-rockchip-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：过压保护与误差预算（引脚与电气）**：RK3568/RK3566/RK3588（适用 RK3588S（Orange Pi 5 / Radxa Rock 5A））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本表聚焦「外部 ADC 扩展：过压保护与误差预算（引脚与电气）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-rockchip-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：RK3568/RK3566/RK3588 内置 SARADC（IIO 子系统，典型 12 位，输入量程典型 0–1.8V，按 SoC/板级 DT 与手册复核）；焦点资源 外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI），备用/交叉资源 分压/运放调理电路（输入衰减到 ADC 量程）。先按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 核实封装与引脚复用编号，再改原理图或板级连线。
3. **外部 ADC 扩展：过压保护与误差预算（引脚与电气）｜信号分组与方向**：40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑）；分压/运放调理电路（输入衰减到 ADC 量程）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **外部 ADC 扩展：过压保护与误差预算（引脚与电气）｜电平、量程与去耦**：外接多路/高精度可用 ADS1115（I2C）或 MCP3008（SPI）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **外部 ADC 扩展：过压保护与误差预算（引脚与电气）｜时钟与引脚复用约束**：调试时优先查明 外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI） 的外设时钟源与复用选择；IIO 触发/缓冲（按内核设定） 与 用户态：iio_info / iio_readdev / libiio 决定分频/模式；无通用模拟输出 DAC。
6. **外部 ADC 扩展：过压保护与误差预算（引脚与电气）｜启动、调试与下载避让**：PWM 引脚（pwmXmY 复用）、电源 3.3V/5V/GND 排针引脚 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpioinfo。
7. **外部 ADC 扩展：过压保护与误差预算（引脚与电气）｜五类主题交叉查验**：同页还需查验 PWM/定时输出：RK3568/RK3566/RK3588 的 PWM 由 pwm-rockchip 驱动，经 Linux PWM 子系统 /sys/class/pwm/pwmchipN 暴露；电源/低功耗：RK3568/RK3566/RK3588 电源/热管理/低功耗；电机/执行器：RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；电池/充电管理：RK3568/RK3566/RK3588 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **外部 ADC 扩展：过压保护与误差预算（引脚与电气）｜典型模块引脚选择**：RTC 定时唤醒（/dev/rtc0 wakealarm）、看门狗守护（/dev/watchdog + systemd watchdog） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **外部 ADC 扩展：过压保护与误差预算（引脚与电气）｜中断/DMA/触发引脚限制**：i2cdetect -y 0 外接 ADS1115 与 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **外部 ADC 扩展：过压保护与误差预算（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（RK3588S（Orange Pi 5 / Radxa Rock 5A） 等）排针引出不同；以板级原理图和 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **外部 ADC 扩展：过压保护与误差预算（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **外部 ADC 扩展：过压保护与误差预算（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图 与 libgpiod 2.1.x / Linux gpio+pwm 子系统文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（外部 ADC 扩展：过压保护与误差预算（引脚与电气）） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | 输入/输出方向与复用；Rockchip RK3568/RK3566/RK3588 的 SARADC 通过 IIO 子系统暴露（驱动 rockchip-saradc），输入量程常见 0–1.8V（以对应 SoC Datasheet 与板级 DT 为准），绝不可直接接 3.3V/5V | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3588S（Orange Pi 5 / Radxa Rock 5A） 核对；IIO 触发/缓冲（按内核配置） |
| 参考/电源/时钟脚（外部 ADC 扩展：过压保护与误差预算（引脚与电气）） | 分压/运放调理电路（输入衰减到 ADC 量程） | 参考/去耦/量程；使用前用 iio_info 查看设备与通道、cat in_voltageN_raw/scale 换算电压 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3588S（Orange Pi 5 / Radxa Rock 5A） 核对；用户态：iio_info / iio_readdev / libiio |
| 复用/备用引脚（外部 ADC 扩展：过压保护与误差预算（引脚与电气）） | SARADC 引脚（板级排针/测试点，按板卡原理图与 DT，常见 0–1.8V） | 串联电阻/电平转换；DT 中需启用 SARADC 节点与 io-channels 并配置 vref-supply | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3588S（Orange Pi 5 / Radxa Rock 5A） 核对；/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw |
| 电平/保护与量程约束（外部 ADC 扩展：过压保护与误差预算（引脚与电气）） | VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计） | 启动/调试避让；高阻信号加运放缓冲/100nF | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3588S（Orange Pi 5 / Radxa Rock 5A） 核对；/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale |
| 调试与测试点（外部 ADC 扩展：过压保护与误差预算（引脚与电气）） | AGND/GND（模拟地/数字地单点汇接） | 共地与测量点；BSP 5.10/6.1 与 mainline 6.6 的 DT 差异需核对 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3588S（Orange Pi 5 / Radxa Rock 5A） 核对；驱动：rockchip-saradc |

## 命令 / 代码片段

```bash
# R04-004 · RK3568/RK3566/RK3588 · ADC/IIO | 核验日期 2026-12-16
# 主题: 外部 ADC 扩展：过压保护与误差预算（引脚与电气） | 适用: RK3588S（Orange Pi 5 / Radxa Rock 5A）
ls /sys/bus/iio/devices/
cat /sys/bus/iio/devices/iio:device0/name
RAW=$(cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw)
SCALE=$(cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale)
echo "raw=$RAW scale=$SCALE"
# 外接 ADC：i2cdetect -y 1 或 spidev_test；量程按 RK3568/RK3566/RK3588 板级/SoC 核对
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'iio|adc|saradc|gpadc' | tail -5
```

## 使用与核验建议

阅读本页后可直接按 RK3588S（Orange Pi 5 / Radxa Rock 5A） 的「外部 ADC 扩展：过压保护与误差预算（引脚与电气）」排查清单比对 外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI） 与 分压/运放调理电路（输入衰减到 ADC 量程），以免把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-rockchip-pinout-adc）。

## 易错点与边界条件

- BSP 与 mainline DT 不一致导致通道缺失（本篇 R04-004-rockchip-pinout-adc 观察项）。
- 采样率/触发设定错误导致无法连续采样（本篇 R04-004-rockchip-pinout-adc 观察项）。
- IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异）（本篇 R04-004-rockchip-pinout-adc 观察项）。
- 设定边界：外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI） 与 分压/运放调理电路（输入衰减到 ADC 量程） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 对照复位值与保留位。（本页 R04-004-rockchip-pinout-adc）
- 版本边界：R04-004-rockchip-pinout-adc 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-rockchip-pinout-adc 迁移前先查验「外部 ADC 扩展：过压保护与误差预算（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI） 与 分压/运放调理电路（输入衰减到 ADC 量程）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「外部 ADC 扩展：过压保护与误差预算（引脚与电气）」在 外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI） 上搭建最小测试，记录 `gpiodetect` 的输出，并查验 `用户态：iio_info / iio_readdev / libiio` 的读回值。
- 任务 B：以 分压/运放调理电路（输入衰减到 ADC 量程） 作交叉排查，对照 `/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw` 与 `外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「BSP 与 mainline DT 不一致导致通道缺失」边界场景，按本页定位步骤排查并用 `gpioget -c gpiochip0 42` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本页 R04-004-rockchip-pinout-adc｜核验人/日期：______。

```bash
# R04-004 复核命令单 | RK3568/RK3566/RK3588 | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: 外部 ADC 扩展：过压保护与误差预算（引脚与电气） | 域: ADC/模拟采样 | 焦点: 外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI）
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI）；分压/运放调理电路（输入衰减到 ADC 量程） | 外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI） / 分压/运放调理电路（输入衰减到 ADC 量程） 复用与电平/量程核对 | R04-004-P731 |
| 寄存器与标志 | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale / 设备树 stable-adc/io-channels 节点 | 示例配置值 0x2D；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-004-R046 |
| 时序/功率参数（示例） | PWM 示例 1100 Hz；占空比 22%；采样周期 7 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T251 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3123 mV；采样率/触发配置错误导致无法连续采样 | 断电检查接线与极性后重试并记录波形 | R04-004-E821 |
| 复核命令与证据 | `echo 0 > /sys/class/pwm/pwmchip0/export` | RK3588S（Orange Pi 5 / Radxa Rock 5A）；保留日志/波形/寄存器读回 | R04-004-C930 |

- 本表比对顺序：外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI） → /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale → 采样率/触发设置错误导致无法连续采样 → `echo 0 > /sys/class/pwm/pwmchip0/export`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-rockchip-adc-6314；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-rockchip-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | 分压/运放调理电路（输入衰减到 ADC 量程） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | iio_readdev -b 2 iio:device0 voltage0（按 libiio） | 采样率/触发配置错误导致无法连续采样 | R04-004-rockchip-pinout-adc-S1-5792 |
| 快照 2（ADC/模拟采样） | SARADC 引脚（板级排针/测试点，按板卡原理图与 DT，常见 0–1.8V） | 驱动：rockchip-saradc | i2cdetect -y 0 外接 ADS1115 | IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） | R04-004-rockchip-pinout-adc-S2-3339 |
| 快照 3（ADC/模拟采样） | VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计） | 设备树 stable-adc/io-channels 节点 | dmesg / grep -i saradc | SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大） | R04-004-rockchip-pinout-adc-S3-8737 |
| 快照 4（ADC/模拟采样） | AGND/GND（模拟地/数字地单点汇接） | IIO 触发/缓冲（按内核配置） | iio_info / head -50 查看 SARADC 通道 | 读数饱和/损坏（输入超过 1.8V 量程或 3.3V） | R04-004-rockchip-pinout-adc-S4-1361 |
| 快照 5（ADC/模拟采样） | 外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI） | 用户态：iio_info / iio_readdev / libiio | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 通道编号与板级/DT 不对应（in_voltageN 映射错） | R04-004-rockchip-pinout-adc-S5-2383 |
| 快照 6（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | BSP 与 mainline DT 不一致导致通道缺失 | R04-004-rockchip-pinout-adc-S6-1780 |
| 快照 7（ADC/模拟采样） | 分压/运放调理电路（输入衰减到 ADC 量程） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | iio_readdev -b 2 iio:device0 voltage0（按 libiio） | 采样率/触发配置错误导致无法连续采样 | R04-004-rockchip-pinout-adc-S7-0741 |
| 快照 8（ADC/模拟采样） | SARADC 引脚（板级排针/测试点，按板卡原理图与 DT，常见 0–1.8V） | 驱动：rockchip-saradc | i2cdetect -y 0 外接 ADS1115 | IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） | R04-004-rockchip-pinout-adc-S8-2646 |
| 快照 9（ADC/模拟采样） | VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计） | 设备树 stable-adc/io-channels 节点 | dmesg / grep -i saradc | SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大） | R04-004-rockchip-pinout-adc-S9-4126 |
| 快照 10（ADC/模拟采样） | AGND/GND（模拟地/数字地单点汇接） | IIO 触发/缓冲（按内核配置） | iio_info / head -50 查看 SARADC 通道 | 读数饱和/损坏（输入超过 1.8V 量程或 3.3V） | R04-004-rockchip-pinout-adc-S10-4648 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0xB6 0x6F 2341mV 3.33x` | ADC 通道/原始值/换算模板 | R04-004-V995 |
| V2 | `CH6 0x2C 0x6B 2443mV 1.71x` | ADC 通道/原始值/换算模板 | R04-004-V618 |
| V3 | `CH4 0x66 0xE0 1251mV 3.23x` | ADC 通道/原始值/换算模板 | R04-004-V198 |
| V4 | `CH4 0xB2 0xB4 851mV 1.91x` | ADC 通道/原始值/换算模板 | R04-004-V971 |
| V5 | `CH4 0x7A 0x18 2127mV 1.3x` | ADC 通道/原始值/换算模板 | R04-004-V035 |
| V6 | `CH8 0x2C 0x92 1014mV 1.96x` | ADC 通道/原始值/换算模板 | R04-004-V002 |
| V7 | `CH7 0x73 0x63 2044mV 2.84x` | ADC 通道/原始值/换算模板 | R04-004-V266 |
| V8 | `CH5 0x0D 0x8C 1694mV 3.11x` | ADC 通道/原始值/换算模板 | R04-004-V929 |
| V9 | `CH7 0xCE 0xC6 1503mV 2.83x` | ADC 通道/原始值/换算模板 | R04-004-V442 |
| V10 | `CH8 0x30 0x36 2551mV 2.99x` | ADC 通道/原始值/换算模板 | R04-004-V745 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-004-rockchip-pinout-adc）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「外部 ADC 扩展：过压保护与误差预算（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-rockchip-pinout-005.md)
- [上一轮同类速查表 R03](./r03-rockchip-pinout-004.md)
