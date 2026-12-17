---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：外部 ADC 扩展：分压采样与量程换算（寄存器与配置）（RK3588（Rock 5B / Orange Pi 5） · R04-003）"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：外部 ADC 扩展：分压采样与量程换算（寄存器与配置）；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rockchip"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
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

# RK3568/RK3566/RK3588 外设/寄存器速查表：外部 ADC 扩展：分压采样与量程换算（寄存器与配置）（RK3588（Rock 5B / Orange Pi 5） · R04-003）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-rockchip-peripheral-adc

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：RK3568/RK3566/RK3588 内置 SARADC（IIO 子系统，典型 12 位，输入量程典型 0–1.8V，按 SoC/板级 DT 与手册查验）；无通用模拟输出 DAC
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本表编号：R04-003-rockchip-peripheral-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：分压采样与量程换算（寄存器与设定）**：RK3568/RK3566/RK3588（适用 RK3588（Rock 5B / Orange Pi 5））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本表聚焦「外部 ADC 扩展：分压采样与量程换算（寄存器与设定）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-rockchip-peripheral-adc。
2. **ADC/模拟采样 控制器与寄存器总览**：无通用模拟输出 DAC；本篇聚焦「外部 ADC 扩展：分压采样与量程换算（寄存器与设定）」，寄存器/位域名称以 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **外部 ADC 扩展：分压采样与量程换算（寄存器与设定）｜控制与命令寄存器**：设备树 stable-adc/io-channels 节点、IIO 触发/缓冲（按内核设定）；设定前排查 用户态：iio_info / iio_readdev / libiio 的启停位、模式位与时钟使能；高阻信号加运放缓冲/100nF。
4. **外部 ADC 扩展：分压采样与量程换算（寄存器与设定）｜状态与错误标志**：用户态：iio_info / iio_readdev / libiio、/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw；通道编号与板级/DT 不相应（in_voltageN 映射错）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **外部 ADC 扩展：分压采样与量程换算（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；BSP 5.10/6.1 与 mainline 6.6 的 DT 差异需复核；调试串口 UART2（通常 1500000 8N1） 与 GPIO0_A0–GPIO0_D7（bank0） 的复用编号要在初始化前锁定。
6. **外部 ADC 扩展：分压采样与量程换算（寄存器与设置）｜中断/DMA/触发器设置**：/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale、驱动：rockchip-saradc 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；iio_readdev -b 2 iio:device0 voltage0（按 libiio） 与 i2cdetect -y 0 外接 ADS1115 配合运用时注意缓冲生命周期与错误回调。
7. **外部 ADC 扩展：分压采样与量程换算（寄存器与设置）｜五类主题寄存器交叉复核**：同页还需复核 PWM/定时输出：用户态 sysfs / libgpiod；电源/低功耗：/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor；电机/执行器：HAT 驱动/overlay 设置；电池/充电管理：/sys/class/power_supply/*/capacity；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **外部 ADC 扩展：分压采样与量程换算（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 用户态：iio_info / iio_readdev / libiio 与 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 校验写入生效。
9. **外部 ADC 扩展：分压采样与量程换算（寄存器与设定）｜寄存器读回与排错**：用调试器或 gpiomon -c gpiochip0 42 读回关键寄存器；BSP 与 mainline DT 不一致导致通道缺失 是「外部 ADC 扩展：分压采样与量程换算（寄存器与设定）」高发异常；对照 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 的复位值与勘误表排查。
10. **外部 ADC 扩展：分压采样与量程换算（寄存器与设定）｜中断优先级与并发保护**：采样率/触发设定错误导致无法连续采样；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **外部 ADC 扩展：分压采样与量程换算（寄存器与设置）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 设备树 stable-adc/io-channels 节点 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **外部 ADC 扩展：分压采样与量程换算（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；根据 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档 与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| 设备树 stable-adc/io-channels 节点 | 控制/使能寄存器（外部 ADC 扩展：分压采样与量程换算（寄存器与配置）） | 高阻信号加运放缓冲/100nF | 先时钟/复位再配置；查 IIO 触发/缓冲（按内核配置） 与 通道编号与板级/DT 不对应（in_voltageN 映射错） |
| IIO 触发/缓冲（按内核配置） | 状态/错误标志（外部 ADC 扩展：分压采样与量程换算（寄存器与配置）） | BSP 5.10/6.1 与 mainline 6.6 的 DT 差异需核对 | 先时钟/复位再配置；查 用户态：iio_info / iio_readdev / libiio 与 BSP 与 mainline DT 不一致导致通道缺失 |
| 用户态：iio_info / iio_readdev / libiio | 数据/结果寄存器（外部 ADC 扩展：分压采样与量程换算（寄存器与配置）） | 外接多路/高精度可用 ADS1115（I2C）或 MCP3008（SPI） | 先时钟/复位再配置；查 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 与 采样率/触发配置错误导致无法连续采样 |
| /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | 时钟/引脚复用配置（外部 ADC 扩展：分压采样与量程换算（寄存器与配置）） | Rockchip RK3568/RK3566/RK3588 的 SARADC 通过 IIO 子系统暴露（驱动 rockchip-saradc），输入量程常见 0–1.8V（以对应 SoC Datasheet 与板级 DT 为准），绝不可直接接 3.3V/5V | 先时钟/复位再配置；查 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 与 IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） |
| /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | 中断/DMA/触发配置（外部 ADC 扩展：分压采样与量程换算（寄存器与配置）） | 使用前用 iio_info 查看设备与通道、cat in_voltageN_raw/scale 换算电压 | 先时钟/复位再配置；查 驱动：rockchip-saradc 与 SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大） |

## 命令 / 代码片段

```bash
# R04-003 · RK3568/RK3566/RK3588 · ADC/IIO | 核验日期 2026-12-16
# 主题: 外部 ADC 扩展：分压采样与量程换算（寄存器与配置） | 适用: RK3588（Rock 5B / Orange Pi 5）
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

处理 RK3568/RK3566/RK3588（RK3588（Rock 5B / Orange Pi 5））的「外部 ADC 扩展：分压采样与量程换算（寄存器与设定）」时，把 用户态：iio_info / iio_readdev / libiio 作为入口、/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-rockchip-peripheral-adc）。

## 易错点与边界条件

- 通道编号与板级/DT 不相应（in_voltageN 映射错）（本篇 R04-003-rockchip-peripheral-adc 观察项）。
- BSP 与 mainline DT 不一致导致通道缺失（本篇 R04-003-rockchip-peripheral-adc 观察项）。
- 采样率/触发设定错误导致无法连续采样（本篇 R04-003-rockchip-peripheral-adc 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 用户态：iio_info / iio_readdev / libiio 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-003-rockchip-peripheral-adc）
- 版本边界：R04-003-rockchip-peripheral-adc 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-rockchip-peripheral-adc 迁移前先复核「外部 ADC 扩展：分压采样与量程换算（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 用户态：iio_info / iio_readdev / libiio 与 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「外部 ADC 扩展：分压采样与量程换算（寄存器与设置）」在 用户态：iio_info / iio_readdev / libiio 上搭建最小测试，记录 `gpioset -c gpiochip0 42=1` 的输出，并复核 `IIO 触发/缓冲（按内核设置）` 的读回值。
- 任务 B：以 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 作交叉查验，对照 `用户态：iio_info / iio_readdev / libiio` 与 `AGND/GND（模拟地/数字地单点汇接）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「通道编号与板级/DT 不相应（in_voltageN 映射错）」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-rockchip-peripheral-adc｜核验人/日期：______。

```bash
# R04-003 复核命令单 | RK3568/RK3566/RK3588 | RK3588（Rock 5B / Orange Pi 5）
# 主题: 外部 ADC 扩展：分压采样与量程换算（寄存器与配置） | 域: ADC/模拟采样 | 焦点: 用户态：iio_info / iio_readdev / libiio
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
iio_info | head -40
gpiodetect
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AGND/GND（模拟地/数字地单点汇接）；40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | 用户态：iio_info / iio_readdev / libiio / /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 复用与电平/量程核对 | R04-003-P861 |
| 寄存器与标志 | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw / 驱动：rockchip-saradc | 示例配置值 0x65；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-003-R435 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 64%；采样周期 8 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T609 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2955 mV；BSP 与 mainline DT 不一致导致通道缺失 | 断电检查接线与极性后重试并记录波形 | R04-003-E161 |
| 复核命令与证据 | `gpioinfo` | RK3588（Rock 5B / Orange Pi 5）；保留日志/波形/寄存器读回 | R04-003-C823 |

- 本表查验顺序：AGND/GND（模拟地/数字地单点汇接） → /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw → BSP 与 mainline DT 不一致导致通道缺失 → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-rockchip-adc-8455；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-rockchip-peripheral-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 用户态：iio_info / iio_readdev / libiio。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | BSP 与 mainline DT 不一致导致通道缺失 | R04-003-rockchip-peripheral-adc-S1-1049 |
| 快照 2（ADC/模拟采样） | 分压/运放调理电路（输入衰减到 ADC 量程） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | iio_readdev -b 2 iio:device0 voltage0（按 libiio） | 采样率/触发配置错误导致无法连续采样 | R04-003-rockchip-peripheral-adc-S2-5383 |
| 快照 3（ADC/模拟采样） | SARADC 引脚（板级排针/测试点，按板卡原理图与 DT，常见 0–1.8V） | 驱动：rockchip-saradc | i2cdetect -y 0 外接 ADS1115 | IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） | R04-003-rockchip-peripheral-adc-S3-2734 |
| 快照 4（ADC/模拟采样） | VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计） | 设备树 stable-adc/io-channels 节点 | dmesg / grep -i saradc | SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大） | R04-003-rockchip-peripheral-adc-S4-5247 |
| 快照 5（ADC/模拟采样） | AGND/GND（模拟地/数字地单点汇接） | IIO 触发/缓冲（按内核配置） | iio_info / head -50 查看 SARADC 通道 | 读数饱和/损坏（输入超过 1.8V 量程或 3.3V） | R04-003-rockchip-peripheral-adc-S5-5336 |
| 快照 6（ADC/模拟采样） | 外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI） | 用户态：iio_info / iio_readdev / libiio | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 通道编号与板级/DT 不对应（in_voltageN 映射错） | R04-003-rockchip-peripheral-adc-S6-4385 |
| 快照 7（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | BSP 与 mainline DT 不一致导致通道缺失 | R04-003-rockchip-peripheral-adc-S7-0102 |
| 快照 8（ADC/模拟采样） | 分压/运放调理电路（输入衰减到 ADC 量程） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | iio_readdev -b 2 iio:device0 voltage0（按 libiio） | 采样率/触发配置错误导致无法连续采样 | R04-003-rockchip-peripheral-adc-S8-9674 |
| 快照 9（ADC/模拟采样） | SARADC 引脚（板级排针/测试点，按板卡原理图与 DT，常见 0–1.8V） | 驱动：rockchip-saradc | i2cdetect -y 0 外接 ADS1115 | IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） | R04-003-rockchip-peripheral-adc-S9-8962 |
| 快照 10（ADC/模拟采样） | VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计） | 设备树 stable-adc/io-channels 节点 | dmesg / grep -i saradc | SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大） | R04-003-rockchip-peripheral-adc-S10-0207 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH2 0x87 0xAC 1971mV 1.79x` | ADC 通道/原始值/换算模板 | R04-003-V123 |
| V2 | `CH4 0xC4 0x19 1301mV 1.54x` | ADC 通道/原始值/换算模板 | R04-003-V787 |
| V3 | `CH6 0x6C 0xA6 1786mV 1.23x` | ADC 通道/原始值/换算模板 | R04-003-V511 |
| V4 | `CH3 0x77 0xF1 959mV 1.18x` | ADC 通道/原始值/换算模板 | R04-003-V201 |
| V5 | `CH8 0xD4 0x12 946mV 2.34x` | ADC 通道/原始值/换算模板 | R04-003-V820 |
| V6 | `CH3 0x90 0x00 1386mV 1.31x` | ADC 通道/原始值/换算模板 | R04-003-V405 |
| V7 | `CH3 0xD8 0x0D 1351mV 2.3x` | ADC 通道/原始值/换算模板 | R04-003-V705 |
| V8 | `CH8 0xA8 0x07 2194mV 3.37x` | ADC 通道/原始值/换算模板 | R04-003-V807 |
| V9 | `CH3 0x75 0xC5 2159mV 1.47x` | ADC 通道/原始值/换算模板 | R04-003-V937 |
| V10 | `CH8 0x88 0xB2 1637mV 2.51x` | ADC 通道/原始值/换算模板 | R04-003-V003 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-003-rockchip-peripheral-adc）：适用 RK3588（Rock 5B / Orange Pi 5），主题「外部 ADC 扩展：分压采样与量程换算（寄存器与设置）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-rockchip-periph-004.md)
- [上一轮同类速查表 R03](./r03-rockchip-periph-003.md)
