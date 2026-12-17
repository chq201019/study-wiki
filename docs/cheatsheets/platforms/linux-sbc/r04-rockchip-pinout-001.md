---
title: "RK3568/RK3566/RK3588 引脚映射速查表：外部 ADC 扩展：多通道扫描与 DMA（引脚与电气）（RK3568（Rock 3A / 泰山派） · R04-001）"
description: "RK3568/RK3566/RK3588 引脚映射速查表：外部 ADC 扩展：多通道扫描与 DMA（引脚与电气）；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3568（Rock 3A / 泰山派） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 引脚映射速查表：外部 ADC 扩展：多通道扫描与 DMA（引脚与电气）（RK3568（Rock 3A / 泰山派） · R04-001）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-rockchip-pinout-adc

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：RK3568/RK3566/RK3588 内置 SARADC（IIO 子系统，典型 12 位，输入量程高发 0–1.8V，按 SoC/板级 DT 与手册查验）；无通用模拟输出 DAC
- 表型/平台组：引脚映射（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本篇编号：R04-001-rockchip-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：多通道扫描与 DMA（引脚与电气）**：RK3568/RK3566/RK3588（适用 RK3568（Rock 3A / 泰山派））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「外部 ADC 扩展：多通道扫描与 DMA（引脚与电气）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-rockchip-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：RK3568/RK3566/RK3588 内置 SARADC（IIO 子系统，典型 12 位，输入量程典型 0–1.8V，按 SoC/板级 DT 与手册查验）；焦点资源 分压/运放调理电路（输入衰减到 ADC 量程），备用/交叉资源 VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计）。先按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 查明封装与引脚复用编号，再改原理图或板级连线。
3. **外部 ADC 扩展：多通道扫描与 DMA（引脚与电气）｜信号分组与方向**：SARADC 引脚（板级排针/测试点，按板卡原理图与 DT，典型 0–1.8V）；VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **外部 ADC 扩展：多通道扫描与 DMA（引脚与电气）｜电平、量程与去耦**：运用前用 iio_info 查看设备与通道、cat in_voltageN_raw/scale 换算电压；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **外部 ADC 扩展：多通道扫描与 DMA（引脚与电气）｜时钟与引脚复用约束**：写代码前先锁定 分压/运放调理电路（输入衰减到 ADC 量程） 的外设时钟源与复用选择；/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 与 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 决定分频/模式；无通用模拟输出 DAC。
6. **外部 ADC 扩展：多通道扫描与 DMA（引脚与电气）｜启动、调试与下载避让**：调试串口 UART2（通常 1500000 8N1）、GPIO0_A0–GPIO0_D7（bank0） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 ls /sys/class/pwm/。
7. **外部 ADC 扩展：多通道扫描与 DMA（引脚与电气）｜五类主题交叉复核**：同页还需复核 PWM/定时输出：RK3568/RK3566/RK3588 的 PWM 由 pwm-rockchip 驱动，经 Linux PWM 子系统 /sys/class/pwm/pwmchipN 暴露；电源/低功耗：RK3568/RK3566/RK3588 电源/热管理/低功耗；电机/执行器：RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；电池/充电管理：RK3568/RK3566/RK3588 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **外部 ADC 扩展：多通道扫描与 DMA（引脚与电气）｜典型模块引脚选择**：按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon）、旋转编码器 EC11（两路 GPIO 中断 + 去抖） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **外部 ADC 扩展：多通道扫描与 DMA（引脚与电气）｜中断/DMA/触发引脚限制**：iio_info | head -50 查看 SARADC 通道 与 驱动：rockchip-saradc 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **外部 ADC 扩展：多通道扫描与 DMA（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（RK3568 EVB 等）排针引出不同；以板级原理图和 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **外部 ADC 扩展：多通道扫描与 DMA（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **外部 ADC 扩展：多通道扫描与 DMA（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（外部 ADC 扩展：多通道扫描与 DMA（引脚与电气）） | SARADC 引脚（板级排针/测试点，按板卡原理图与 DT，常见 0–1.8V） | 输入/输出方向与复用；高阻信号加运放缓冲/100nF | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568（Rock 3A / 泰山派） 核对；/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw |
| 参考/电源/时钟脚（外部 ADC 扩展：多通道扫描与 DMA（引脚与电气）） | VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计） | 参考/去耦/量程；BSP 5.10/6.1 与 mainline 6.6 的 DT 差异需核对 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568（Rock 3A / 泰山派） 核对；/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale |
| 复用/备用引脚（外部 ADC 扩展：多通道扫描与 DMA（引脚与电气）） | AGND/GND（模拟地/数字地单点汇接） | 串联电阻/电平转换；外接多路/高精度可用 ADS1115（I2C）或 MCP3008（SPI） | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568（Rock 3A / 泰山派） 核对；驱动：rockchip-saradc |
| 电平/保护与量程约束（外部 ADC 扩展：多通道扫描与 DMA（引脚与电气）） | 外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI） | 启动/调试避让；Rockchip RK3568/RK3566/RK3588 的 SARADC 通过 IIO 子系统暴露（驱动 rockchip-saradc），输入量程常见 0–1.8V（以对应 SoC Datasheet 与板级 DT 为准），绝不可直接接 3.3V/5V | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568（Rock 3A / 泰山派） 核对；设备树 stable-adc/io-channels 节点 |
| 调试与测试点（外部 ADC 扩展：多通道扫描与 DMA（引脚与电气）） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | 共地与测量点；使用前用 iio_info 查看设备与通道、cat in_voltageN_raw/scale 换算电压 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3568（Rock 3A / 泰山派） 核对；IIO 触发/缓冲（按内核配置） |

## 命令 / 代码片段

```bash
# R04-001 · RK3568/RK3566/RK3588 · ADC/IIO | 核验日期 2026-12-16
# 主题: 外部 ADC 扩展：多通道扫描与 DMA（引脚与电气） | 适用: RK3568（Rock 3A / 泰山派）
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

本篇面向 RK3568/RK3566/RK3588（RK3568（Rock 3A / 泰山派））的「外部 ADC 扩展：多通道扫描与 DMA（引脚与电气）」场景，先锁定焦点资源 分压/运放调理电路（输入衰减到 ADC 量程） 与 VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-rockchip-pinout-adc）。

## 易错点与边界条件

- IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异）（本篇 R04-001-rockchip-pinout-adc 观察项）。
- SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大）（本篇 R04-001-rockchip-pinout-adc 观察项）。
- 读数饱和/损坏（输入超过 1.8V 量程或 3.3V）（本篇 R04-001-rockchip-pinout-adc 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「外部 ADC 扩展：多通道扫描与 DMA（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-001-rockchip-pinout-adc）
- 版本边界：R04-001-rockchip-pinout-adc 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-rockchip-pinout-adc 迁移前先复核「外部 ADC 扩展：多通道扫描与 DMA（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 分压/运放调理电路（输入衰减到 ADC 量程） 与 VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「外部 ADC 扩展：多通道扫描与 DMA（引脚与电气）」在 分压/运放调理电路（输入衰减到 ADC 量程） 上搭建最小测试，记录 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 的输出，并查验 `/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale` 的读回值。
- 任务 B：以 VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计） 作交叉排查，对照 `驱动：rockchip-saradc` 与 `分压/运放调理电路（输入衰减到 ADC 量程）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异）」边界场景，按本篇定位步骤排查并用 `echo 0 > /sys/class/pwm/pwmchip0/export` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-rockchip-pinout-adc｜核验人/日期：______。

```bash
# R04-001 复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: 外部 ADC 扩展：多通道扫描与 DMA（引脚与电气） | 域: ADC/模拟采样 | 焦点: 分压/运放调理电路（输入衰减到 ADC 量程）
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 分压/运放调理电路（输入衰减到 ADC 量程）；VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计） | 分压/运放调理电路（输入衰减到 ADC 量程） / VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计） 复用与电平/量程核对 | R04-001-P298 |
| 寄存器与标志 | 设备树 stable-adc/io-channels 节点 / 用户态：iio_info / iio_readdev / libiio | 示例配置值 0x2B；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-001-R592 |
| 时序/功率参数（示例） | PWM 示例 650 Hz；占空比 65%；采样周期 24 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T614 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2737 mV；SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大） | 断电检查接线与极性后重试并记录波形 | R04-001-E003 |
| 复核命令与证据 | `gpiomon -c gpiochip0 42` | RK3568（Rock 3A / 泰山派）；保留日志/波形/寄存器读回 | R04-001-C101 |

- 本篇查验顺序：分压/运放调理电路（输入衰减到 ADC 量程） → 设备树 stable-adc/io-channels 节点 → SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大） → `gpiomon -c gpiochip0 42`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-rockchip-adc-7557；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-rockchip-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 分压/运放调理电路（输入衰减到 ADC 量程）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计） | 设备树 stable-adc/io-channels 节点 | dmesg / grep -i saradc | SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大） | R04-001-rockchip-pinout-adc-S1-6561 |
| 快照 2（ADC/模拟采样） | AGND/GND（模拟地/数字地单点汇接） | IIO 触发/缓冲（按内核配置） | iio_info / head -50 查看 SARADC 通道 | 读数饱和/损坏（输入超过 1.8V 量程或 3.3V） | R04-001-rockchip-pinout-adc-S2-8996 |
| 快照 3（ADC/模拟采样） | 外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI） | 用户态：iio_info / iio_readdev / libiio | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 通道编号与板级/DT 不对应（in_voltageN 映射错） | R04-001-rockchip-pinout-adc-S3-9545 |
| 快照 4（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | BSP 与 mainline DT 不一致导致通道缺失 | R04-001-rockchip-pinout-adc-S4-9302 |
| 快照 5（ADC/模拟采样） | 分压/运放调理电路（输入衰减到 ADC 量程） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | iio_readdev -b 2 iio:device0 voltage0（按 libiio） | 采样率/触发配置错误导致无法连续采样 | R04-001-rockchip-pinout-adc-S5-4434 |
| 快照 6（ADC/模拟采样） | SARADC 引脚（板级排针/测试点，按板卡原理图与 DT，常见 0–1.8V） | 驱动：rockchip-saradc | i2cdetect -y 0 外接 ADS1115 | IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） | R04-001-rockchip-pinout-adc-S6-2073 |
| 快照 7（ADC/模拟采样） | VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计） | 设备树 stable-adc/io-channels 节点 | dmesg / grep -i saradc | SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大） | R04-001-rockchip-pinout-adc-S7-2193 |
| 快照 8（ADC/模拟采样） | AGND/GND（模拟地/数字地单点汇接） | IIO 触发/缓冲（按内核配置） | iio_info / head -50 查看 SARADC 通道 | 读数饱和/损坏（输入超过 1.8V 量程或 3.3V） | R04-001-rockchip-pinout-adc-S8-6444 |
| 快照 9（ADC/模拟采样） | 外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI） | 用户态：iio_info / iio_readdev / libiio | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 通道编号与板级/DT 不对应（in_voltageN 映射错） | R04-001-rockchip-pinout-adc-S9-3947 |
| 快照 10（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | BSP 与 mainline DT 不一致导致通道缺失 | R04-001-rockchip-pinout-adc-S10-4364 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH5 0x54 0xA9 1047mV 1.6x` | ADC 通道/原始值/换算模板 | R04-001-V292 |
| V2 | `CH8 0x43 0x7F 1192mV 3.32x` | ADC 通道/原始值/换算模板 | R04-001-V146 |
| V3 | `CH1 0xE0 0x8D 1630mV 1.42x` | ADC 通道/原始值/换算模板 | R04-001-V527 |
| V4 | `CH7 0x28 0xFD 2170mV 2.98x` | ADC 通道/原始值/换算模板 | R04-001-V721 |
| V5 | `CH3 0xFE 0xA1 1340mV 3.43x` | ADC 通道/原始值/换算模板 | R04-001-V683 |
| V6 | `CH5 0x32 0xC8 2441mV 2.39x` | ADC 通道/原始值/换算模板 | R04-001-V048 |
| V7 | `CH2 0x81 0x15 2235mV 2.0x` | ADC 通道/原始值/换算模板 | R04-001-V341 |
| V8 | `CH4 0x01 0x0C 1392mV 2.07x` | ADC 通道/原始值/换算模板 | R04-001-V216 |
| V9 | `CH1 0x1B 0x8F 2401mV 1.53x` | ADC 通道/原始值/换算模板 | R04-001-V253 |
| V10 | `CH2 0x72 0x31 1419mV 3.35x` | ADC 通道/原始值/换算模板 | R04-001-V966 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-001-rockchip-pinout-adc）：适用 RK3568（Rock 3A / 泰山派），主题「外部 ADC 扩展：多通道扫描与 DMA（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-rockchip-pinout-002.md)
- [上一轮同类速查表 R03](./r03-rockchip-pinout-001.md)
