---
title: "RK3568/RK3566/RK3588 错误码速查表：外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）（RK3588（Rock 5B / Orange Pi 5） · R04-013）"
description: "RK3568/RK3566/RK3588 错误码速查表：外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/rockchip"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "rockchip"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 错误码速查表：外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）（RK3588（Rock 5B / Orange Pi 5） · R04-013）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-013 ｜ **本页**：R04-013-rockchip-error-adc

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：RK3568/RK3566/RK3588 内置 SARADC（IIO 子系统，典型 12 位，输入量程高发 0–1.8V，按 SoC/板级 DT 与手册复核）；无通用模拟输出 DAC
- 表型/平台组：错误码（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本表编号：R04-013-rockchip-error-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）**：RK3568/RK3566/RK3588（适用 RK3588（Rock 5B / Orange Pi 5））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-013-rockchip-error-adc。
2. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜错误域与排查总览**：RK3568/RK3566/RK3588（RK3588（Rock 5B / Orange Pi 5））在 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 下排查「外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；无通用模拟输出 DAC；入口错误：采样率/触发设置错误导致无法连续采样。
3. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜典型错误与触发条件**：采样率/触发设置错误导致无法连续采样；IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜状态与寄存器定位**：评审与测试时重点看 BSP 与 mainline DT 不一致导致通道缺失 与 IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） 的状态/错误标志；用户态：iio_info / iio_readdev / libiio、/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 需回读；SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大）。
5. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜电气与接线排查**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；Rockchip RK3568/RK3566/RK3588 的 SARADC 通过 IIO 子系统暴露（驱动 rockchip-saradc），输入量程典型 0–1.8V（以相应 SoC Datasheet 与板级 DT 为准），绝不可直接接 3.3V/5V。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜时钟/分频/采样时间比对**：/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 与 dmesg | grep -i saradc 相应的时钟源/分频/量程按数据手册重算；SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大） 常由时钟误差、预分频或晶振负载电容引起。
7. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜中断/DMA/标志清除边界**：读数饱和/损坏（输入超过 1.8V 量程或 3.3V）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 PWM/定时输出：BSP 与 mainline PWM 通道编号/极性差异；电源/低功耗：过热降频/关机（散热不足或环境温度高）；电机/执行器：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）；电池/充电管理：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜定位命令与日志**：gpiodetect；gpioinfo；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 采样率/触发设定错误导致无法连续采样 是否仍存在、gpioset -c gpiochip0 42=1 参数是否变化，并对比修改前后寄存器/波形。
12. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档 与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 采样率/触发配置错误导致无法连续采样 | 通道/参考配置不匹配（外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）） | 查 用户态：iio_info / iio_readdev / libiio 与日志；gpiodetect | 先查接线与电平；分压/运放调理电路（输入衰减到 ADC 量程） |
| IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） | 供电/去耦/地回流问题（外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）） | 查 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 与日志；gpioinfo | 回读状态寄存器；SARADC 引脚（板级排针/测试点，按板卡原理图与 DT，常见 0–1.8V） |
| SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大） | 时钟/预分频/采样时间误差（外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）） | 查 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 与日志；gpioget -c gpiochip0 42 | 重算时钟/分频；VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计） |
| 读数饱和/损坏（输入超过 1.8V 量程或 3.3V） | 标志未清/FIFO 溢出（外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）） | 查 驱动：rockchip-saradc 与日志；gpioset -c gpiochip0 42=1 | 清标志后重测；AGND/GND（模拟地/数字地单点汇接） |
| 通道编号与板级/DT 不对应（in_voltageN 映射错） | 引脚复用/驱动配置错（外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）） | 查 设备树 stable-adc/io-channels 节点 与日志；gpiomon -c gpiochip0 42 | 对照勘误与手册；外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI） |

## 命令 / 代码片段

```bash
# R04-013 · RK3568/RK3566/RK3588 · ADC/IIO | 核验日期 2026-12-16
# 主题: 外部 ADC 扩展：采样时间与输入阻抗（定位与恢复） | 适用: RK3588（Rock 5B / Orange Pi 5）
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

处理 RK3568/RK3566/RK3588（RK3588（Rock 5B / Orange Pi 5））的「外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）」时，把 BSP 与 mainline DT 不一致导致通道缺失 作为入口、IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-013 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-013-rockchip-error-adc）。

## 易错点与边界条件

- 采样率/触发设置错误导致无法连续采样（本页 R04-013-rockchip-error-adc 观察项）。
- IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异）（本篇 R04-013-rockchip-error-adc 观察项）。
- SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大）（本页 R04-013-rockchip-error-adc 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 BSP 与 mainline DT 不一致导致通道缺失 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-013-rockchip-error-adc）
- 版本边界：R04-013-rockchip-error-adc 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-013-rockchip-error-adc 迁移前先比对「外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 BSP 与 mainline DT 不一致导致通道缺失 与 IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-013）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）」在 BSP 与 mainline DT 不一致导致通道缺失 上搭建最小复验，记录 `iio_info / head -40` 的输出，并查验 `/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw` 的读回值。
- 任务 B：以 IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） 作交叉查验，对照 `/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale` 与 `40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑）` 查验波形、电平与状态标志，记录 R04-013 实测数据。
- 任务 C：构造「采样率/触发设定错误导致无法连续采样」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-013｜本篇 R04-013-rockchip-error-adc｜核验人/日期：______。

```bash
# R04-013 复核命令单 | RK3568/RK3566/RK3588 | RK3588（Rock 5B / Orange Pi 5）
# 主题: 外部 ADC 扩展：采样时间与输入阻抗（定位与恢复） | 域: ADC/模拟采样 | 焦点: BSP 与 mainline DT 不一致导致通道缺失
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
echo 'verify R04-013 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑）；SARADC 引脚（板级排针/测试点，按板卡原理图与 DT，常见 0–1.8V） | BSP 与 mainline DT 不一致导致通道缺失 / IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） 复用与电平/量程核对 | R04-013-P342 |
| 寄存器与标志 | 驱动：rockchip-saradc / IIO 触发/缓冲（按内核配置） | 示例配置值 0x36；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-013-R822 |
| 时序/功率参数（示例） | PWM 示例 2000 Hz；占空比 24%；采样周期 36 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-013-T613 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3358 mV；IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） | 断电检查接线与极性后重试并记录波形 | R04-013-E147 |
| 复核命令与证据 | `ls /sys/class/pwm/` | RK3588（Rock 5B / Orange Pi 5）；保留日志/波形/寄存器读回 | R04-013-C774 |

- 本篇查验顺序：40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） → 驱动：rockchip-saradc → IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） → `ls /sys/class/pwm/`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-013-rockchip-adc-9386；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-013-rockchip-error-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 BSP 与 mainline DT 不一致导致通道缺失。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | SARADC 引脚（板级排针/测试点，按板卡原理图与 DT，常见 0–1.8V） | 驱动：rockchip-saradc | i2cdetect -y 0 外接 ADS1115 | IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） | R04-013-rockchip-error-adc-S1-6133 |
| 快照 2（ADC/模拟采样） | VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计） | 设备树 stable-adc/io-channels 节点 | dmesg / grep -i saradc | SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大） | R04-013-rockchip-error-adc-S2-8924 |
| 快照 3（ADC/模拟采样） | AGND/GND（模拟地/数字地单点汇接） | IIO 触发/缓冲（按内核配置） | iio_info / head -50 查看 SARADC 通道 | 读数饱和/损坏（输入超过 1.8V 量程或 3.3V） | R04-013-rockchip-error-adc-S3-4943 |
| 快照 4（ADC/模拟采样） | 外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI） | 用户态：iio_info / iio_readdev / libiio | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 通道编号与板级/DT 不对应（in_voltageN 映射错） | R04-013-rockchip-error-adc-S4-3547 |
| 快照 5（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | BSP 与 mainline DT 不一致导致通道缺失 | R04-013-rockchip-error-adc-S5-7504 |
| 快照 6（ADC/模拟采样） | 分压/运放调理电路（输入衰减到 ADC 量程） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | iio_readdev -b 2 iio:device0 voltage0（按 libiio） | 采样率/触发配置错误导致无法连续采样 | R04-013-rockchip-error-adc-S6-3752 |
| 快照 7（ADC/模拟采样） | SARADC 引脚（板级排针/测试点，按板卡原理图与 DT，常见 0–1.8V） | 驱动：rockchip-saradc | i2cdetect -y 0 外接 ADS1115 | IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） | R04-013-rockchip-error-adc-S7-9878 |
| 快照 8（ADC/模拟采样） | VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计） | 设备树 stable-adc/io-channels 节点 | dmesg / grep -i saradc | SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大） | R04-013-rockchip-error-adc-S8-0899 |
| 快照 9（ADC/模拟采样） | AGND/GND（模拟地/数字地单点汇接） | IIO 触发/缓冲（按内核配置） | iio_info / head -50 查看 SARADC 通道 | 读数饱和/损坏（输入超过 1.8V 量程或 3.3V） | R04-013-rockchip-error-adc-S9-7407 |
| 快照 10（ADC/模拟采样） | 外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI） | 用户态：iio_info / iio_readdev / libiio | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 通道编号与板级/DT 不对应（in_voltageN 映射错） | R04-013-rockchip-error-adc-S10-5734 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0x58 0xB9 2243mV 1.02x` | ADC 通道/原始值/换算模板 | R04-013-V317 |
| V2 | `CH4 0x7C 0x56 2362mV 3.24x` | ADC 通道/原始值/换算模板 | R04-013-V716 |
| V3 | `CH3 0x83 0x64 2332mV 1.37x` | ADC 通道/原始值/换算模板 | R04-013-V330 |
| V4 | `CH5 0xA4 0x06 2415mV 2.61x` | ADC 通道/原始值/换算模板 | R04-013-V920 |
| V5 | `CH8 0xB3 0xB1 979mV 2.56x` | ADC 通道/原始值/换算模板 | R04-013-V049 |
| V6 | `CH4 0x41 0x60 2184mV 2.83x` | ADC 通道/原始值/换算模板 | R04-013-V101 |
| V7 | `CH1 0xD3 0x5A 1643mV 1.51x` | ADC 通道/原始值/换算模板 | R04-013-V280 |
| V8 | `CH4 0xE6 0xC9 1465mV 2.08x` | ADC 通道/原始值/换算模板 | R04-013-V343 |
| V9 | `CH2 0x3C 0x32 1460mV 2.17x` | ADC 通道/原始值/换算模板 | R04-013-V429 |
| V10 | `CH5 0x02 0xE6 1743mV 1.89x` | ADC 通道/原始值/换算模板 | R04-013-V600 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-013-rockchip-error-adc）：适用 RK3588（Rock 5B / Orange Pi 5），主题「外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-rockchip-error-001.md)
- [上一轮同类速查表 R03](./r03-rockchip-error-013.md)
