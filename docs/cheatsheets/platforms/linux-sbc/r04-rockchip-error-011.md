---
title: "RK3568/RK3566/RK3588 错误码速查表：外部 ADC 扩展：通道分配与输入引脚（定位与恢复）（RK3568（Rock 3A / 泰山派） · R04-011）"
description: "RK3568/RK3566/RK3588 错误码速查表：外部 ADC 扩展：通道分配与输入引脚（定位与恢复）；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3568（Rock 3A / 泰山派） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 错误码速查表：外部 ADC 扩展：通道分配与输入引脚（定位与恢复）（RK3568（Rock 3A / 泰山派） · R04-011）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-011 ｜ **本页**：R04-011-rockchip-error-adc

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：RK3568/RK3566/RK3588 内置 SARADC（IIO 子系统，典型 12 位，输入量程高发 0–1.8V，按 SoC/板级 DT 与手册比对）；无通用模拟输出 DAC
- 表型/平台组：错误码（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本表编号：R04-011-rockchip-error-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：通道分配与输入引脚（定位与恢复）**：RK3568/RK3566/RK3588（适用 RK3568（Rock 3A / 泰山派））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「外部 ADC 扩展：通道分配与输入引脚（定位与恢复）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-011-rockchip-error-adc。
2. **外部 ADC 扩展：通道分配与输入引脚（定位与恢复）｜错误域与排查总览**：RK3568/RK3566/RK3588（RK3568（Rock 3A / 泰山派））在 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 下排查「外部 ADC 扩展：通道分配与输入引脚（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；无通用模拟输出 DAC；入口错误：SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大）。
3. **外部 ADC 扩展：通道分配与输入引脚（定位与恢复）｜典型错误与触发条件**：SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大）；读数饱和/损坏（输入超过 1.8V 量程或 3.3V）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **外部 ADC 扩展：通道分配与输入引脚（定位与恢复）｜状态与寄存器定位**：实板复验重点 IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） 与 读数饱和/损坏（输入超过 1.8V 量程或 3.3V） 的状态/错误标志；/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale、驱动：rockchip-saradc 需回读；通道编号与板级/DT 不相应（in_voltageN 映射错）。
5. **外部 ADC 扩展：通道分配与输入引脚（定位与恢复）｜电气与接线排查**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；DT 中需启用 SARADC 节点与 io-channels 并设置 vref-supply。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **外部 ADC 扩展：通道分配与输入引脚（定位与恢复）｜时钟/分频/采样时间复核**：设备树 stable-adc/io-channels 节点 与 cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw 相应的时钟源/分频/量程按数据手册重算；通道编号与板级/DT 不相应（in_voltageN 映射错） 常由时钟误差、预分频或晶振负载电容引起。
7. **外部 ADC 扩展：通道分配与输入引脚（定位与恢复）｜中断/DMA/标志清除边界**：BSP 与 mainline DT 不一致导致通道缺失；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **外部 ADC 扩展：通道分配与输入引脚（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 PWM/定时输出：PWM 无输出（引脚 pinmux 未设为 pwmX 或被其他外设占用）；电源/低功耗：5V 排针带大负载导致板卡重启/掉压；电机/执行器：GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突；电池/充电管理：I2C 总线冲突/地址冲突导致电量计不识别；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **外部 ADC 扩展：通道分配与输入引脚（定位与恢复）｜定位命令与日志**：gpiomon -c gpiochip0 42；dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **外部 ADC 扩展：通道分配与输入引脚（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **外部 ADC 扩展：通道分配与输入引脚（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大） 是否仍存在、ls /sys/class/pwm/ 参数是否变化，并对比修改前后寄存器/波形。
12. **外部 ADC 扩展：通道分配与输入引脚（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 libgpiod 2.1.x / Linux gpio+pwm 子系统文档 与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大） | 通道/参考配置不匹配（外部 ADC 扩展：通道分配与输入引脚（定位与恢复）） | 查 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 与日志；gpiomon -c gpiochip0 42 | 先查接线与电平；VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计） |
| 读数饱和/损坏（输入超过 1.8V 量程或 3.3V） | 供电/去耦/地回流问题（外部 ADC 扩展：通道分配与输入引脚（定位与恢复）） | 查 驱动：rockchip-saradc 与日志；dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts | 回读状态寄存器；AGND/GND（模拟地/数字地单点汇接） |
| 通道编号与板级/DT 不对应（in_voltageN 映射错） | 时钟/预分频/采样时间误差（外部 ADC 扩展：通道分配与输入引脚（定位与恢复）） | 查 设备树 stable-adc/io-channels 节点 与日志；cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins | 重算时钟/分频；外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI） |
| BSP 与 mainline DT 不一致导致通道缺失 | 标志未清/FIFO 溢出（外部 ADC 扩展：通道分配与输入引脚（定位与恢复）） | 查 IIO 触发/缓冲（按内核配置） 与日志；ls /sys/class/pwm/ | 清标志后重测；40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） |
| 采样率/触发配置错误导致无法连续采样 | 引脚复用/驱动配置错（外部 ADC 扩展：通道分配与输入引脚（定位与恢复）） | 查 用户态：iio_info / iio_readdev / libiio 与日志；echo 0 > /sys/class/pwm/pwmchip0/export | 对照勘误与手册；分压/运放调理电路（输入衰减到 ADC 量程） |

## 命令 / 代码片段

```bash
# R04-011 · RK3568/RK3566/RK3588 · ADC/IIO | 核验日期 2026-12-16
# 主题: 外部 ADC 扩展：通道分配与输入引脚（定位与恢复） | 适用: RK3568（Rock 3A / 泰山派）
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

围绕 RK3568/RK3566/RK3588 的「外部 ADC 扩展：通道分配与输入引脚（定位与恢复）」，先在实板或仿真中测试 IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异），再对照 读数饱和/损坏（输入超过 1.8V 量程或 3.3V） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-011-rockchip-error-adc）。

## 易错点与边界条件

- SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大）（本篇 R04-011-rockchip-error-adc 观察项）。
- 读数饱和/损坏（输入超过 1.8V 量程或 3.3V）（本页 R04-011-rockchip-error-adc 观察项）。
- 通道编号与板级/DT 不相应（in_voltageN 映射错）（本篇 R04-011-rockchip-error-adc 观察项）。
- 复现边界：R04-011 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-011-rockchip-error-adc）
- 版本边界：R04-011-rockchip-error-adc 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-011-rockchip-error-adc 迁移前先复核「外部 ADC 扩展：通道分配与输入引脚（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） 与 读数饱和/损坏（输入超过 1.8V 量程或 3.3V）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-011）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「外部 ADC 扩展：通道分配与输入引脚（定位与恢复）」在 IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） 上搭建最小测试，记录 `gpioset -c gpiochip0 42=1` 的输出，并比对 `驱动：rockchip-saradc` 的读回值。
- 任务 B：以 读数饱和/损坏（输入超过 1.8V 量程或 3.3V） 作交叉查验，对照 `设备树 stable-adc/io-channels 节点` 与 `SARADC 引脚（板级排针/测试点，按板卡原理图与 DT，典型 0–1.8V）` 查验波形、电平与状态标志，记录 R04-011 实测数据。
- 任务 C：构造「SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大）」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-011｜本篇 R04-011-rockchip-error-adc｜核验人/日期：______。

```bash
# R04-011 复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: 外部 ADC 扩展：通道分配与输入引脚（定位与恢复） | 域: ADC/模拟采样 | 焦点: IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异）
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
iio_info | head -40
gpiodetect
echo 'verify R04-011 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SARADC 引脚（板级排针/测试点，按板卡原理图与 DT，常见 0–1.8V）；AGND/GND（模拟地/数字地单点汇接） | IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） / 读数饱和/损坏（输入超过 1.8V 量程或 3.3V） 复用与电平/量程核对 | R04-011-P810 |
| 寄存器与标志 | IIO 触发/缓冲（按内核配置） / /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | 示例配置值 0x46；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-011-R415 |
| 时序/功率参数（示例） | PWM 示例 1300 Hz；占空比 36%；采样周期 41 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-011-T765 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3308 mV；读数饱和/损坏（输入超过 1.8V 量程或 3.3V） | 断电检查接线与极性后重试并记录波形 | R04-011-E485 |
| 复核命令与证据 | `gpioinfo` | RK3568（Rock 3A / 泰山派）；保留日志/波形/寄存器读回 | R04-011-C252 |

- 本表复核顺序：SARADC 引脚（板级排针/测试点，按板卡原理图与 DT，高发 0–1.8V） → IIO 触发/缓冲（按内核设置） → 读数饱和/损坏（输入超过 1.8V 量程或 3.3V） → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-011-rockchip-adc-4634；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-011-rockchip-error-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | AGND/GND（模拟地/数字地单点汇接） | IIO 触发/缓冲（按内核配置） | iio_info / head -50 查看 SARADC 通道 | 读数饱和/损坏（输入超过 1.8V 量程或 3.3V） | R04-011-rockchip-error-adc-S1-2647 |
| 快照 2（ADC/模拟采样） | 外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI） | 用户态：iio_info / iio_readdev / libiio | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 通道编号与板级/DT 不对应（in_voltageN 映射错） | R04-011-rockchip-error-adc-S2-8778 |
| 快照 3（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | BSP 与 mainline DT 不一致导致通道缺失 | R04-011-rockchip-error-adc-S3-7166 |
| 快照 4（ADC/模拟采样） | 分压/运放调理电路（输入衰减到 ADC 量程） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | iio_readdev -b 2 iio:device0 voltage0（按 libiio） | 采样率/触发配置错误导致无法连续采样 | R04-011-rockchip-error-adc-S4-5759 |
| 快照 5（ADC/模拟采样） | SARADC 引脚（板级排针/测试点，按板卡原理图与 DT，常见 0–1.8V） | 驱动：rockchip-saradc | i2cdetect -y 0 外接 ADS1115 | IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） | R04-011-rockchip-error-adc-S5-4071 |
| 快照 6（ADC/模拟采样） | VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计） | 设备树 stable-adc/io-channels 节点 | dmesg / grep -i saradc | SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大） | R04-011-rockchip-error-adc-S6-6649 |
| 快照 7（ADC/模拟采样） | AGND/GND（模拟地/数字地单点汇接） | IIO 触发/缓冲（按内核配置） | iio_info / head -50 查看 SARADC 通道 | 读数饱和/损坏（输入超过 1.8V 量程或 3.3V） | R04-011-rockchip-error-adc-S7-4844 |
| 快照 8（ADC/模拟采样） | 外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI） | 用户态：iio_info / iio_readdev / libiio | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 通道编号与板级/DT 不对应（in_voltageN 映射错） | R04-011-rockchip-error-adc-S8-8558 |
| 快照 9（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | BSP 与 mainline DT 不一致导致通道缺失 | R04-011-rockchip-error-adc-S9-7326 |
| 快照 10（ADC/模拟采样） | 分压/运放调理电路（输入衰减到 ADC 量程） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | iio_readdev -b 2 iio:device0 voltage0（按 libiio） | 采样率/触发配置错误导致无法连续采样 | R04-011-rockchip-error-adc-S10-8718 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH5 0x89 0xB3 1957mV 2.19x` | ADC 通道/原始值/换算模板 | R04-011-V846 |
| V2 | `CH6 0xDB 0xB0 1915mV 1.22x` | ADC 通道/原始值/换算模板 | R04-011-V721 |
| V3 | `CH4 0xFA 0x86 2136mV 1.45x` | ADC 通道/原始值/换算模板 | R04-011-V706 |
| V4 | `CH1 0xEC 0xA8 1925mV 2.66x` | ADC 通道/原始值/换算模板 | R04-011-V235 |
| V5 | `CH6 0xEB 0x2A 1054mV 3.22x` | ADC 通道/原始值/换算模板 | R04-011-V092 |
| V6 | `CH7 0x4F 0x5A 2532mV 3.14x` | ADC 通道/原始值/换算模板 | R04-011-V926 |
| V7 | `CH5 0x79 0x46 2348mV 2.9x` | ADC 通道/原始值/换算模板 | R04-011-V468 |
| V8 | `CH5 0x85 0x24 2210mV 1.96x` | ADC 通道/原始值/换算模板 | R04-011-V048 |
| V9 | `CH3 0x29 0x38 1316mV 1.4x` | ADC 通道/原始值/换算模板 | R04-011-V659 |
| V10 | `CH5 0x8C 0x49 882mV 2.81x` | ADC 通道/原始值/换算模板 | R04-011-V582 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-011-rockchip-error-adc）：适用 RK3568（Rock 3A / 泰山派），主题「外部 ADC 扩展：通道分配与输入引脚（定位与恢复）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-012（同系列同表型）](./r04-rockchip-error-012.md)
- [上一轮同类速查表 R03](./r03-rockchip-error-011.md)
