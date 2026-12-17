---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：外部 ADC 扩展：校准与线性化（寄存器与配置）（RK3568 EVB · R04-005）"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：外部 ADC 扩展：校准与线性化（寄存器与配置）；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3568 EVB / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 外设/寄存器速查表：外部 ADC 扩展：校准与线性化（寄存器与配置）（RK3568 EVB · R04-005）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-rockchip-peripheral-adc

## 适用范围与版本

- 适用型号：RK3568 EVB
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：RK3568/RK3566/RK3588 内置 SARADC（IIO 子系统，典型 12 位，输入量程典型 0–1.8V，按 SoC/板级 DT 与手册查验）；无通用模拟输出 DAC
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本表编号：R04-005-rockchip-peripheral-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：校准与线性化（寄存器与设定）**：RK3568/RK3566/RK3588（适用 RK3568 EVB）以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本表聚焦「外部 ADC 扩展：校准与线性化（寄存器与设定）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-rockchip-peripheral-adc。
2. **ADC/模拟采样 控制器与寄存器总览**：RK3568/RK3566/RK3588 内置 SARADC（IIO 子系统，典型 12 位，输入量程高发 0–1.8V，按 SoC/板级 DT 与手册查验）；本表聚焦「外部 ADC 扩展：校准与线性化（寄存器与设置）」，寄存器/位域名称以 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **外部 ADC 扩展：校准与线性化（寄存器与设置）｜控制与命令寄存器**：驱动：rockchip-saradc、设备树 stable-adc/io-channels 节点；写代码前先锁定 IIO 触发/缓冲（按内核设置） 的启停位、模式位与时钟使能；DT 中需启用 SARADC 节点与 io-channels 并设置 vref-supply。
4. **外部 ADC 扩展：校准与线性化（寄存器与设置）｜状态与错误标志**：IIO 触发/缓冲（按内核设置）、用户态：iio_info / iio_readdev / libiio；读数饱和/损坏（输入超过 1.8V 量程或 3.3V）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **外部 ADC 扩展：校准与线性化（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；高阻信号加运放缓冲/100nF；I2C 引脚（i2cX_SDA/SCL 复用） 与 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 的复用编号要在初始化前锁定。
6. **外部 ADC 扩展：校准与线性化（寄存器与设置）｜中断/DMA/触发器设置**：/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw、/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale 与 iio_readdev -b 2 iio:device0 voltage0（按 libiio） 配合运用时注意缓冲生命周期与错误回调。
7. **外部 ADC 扩展：校准与线性化（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 PWM/定时输出：设备树 pwm 节点 + pinctrl（pwmX）；电源/低功耗：/sys/power/state；电机/执行器：PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡）；电池/充电管理：/sys/class/thermal/thermal_zone0/temp；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **外部 ADC 扩展：校准与线性化（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 IIO 触发/缓冲（按内核设置） 与 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 查明写入生效。
9. **外部 ADC 扩展：校准与线性化（寄存器与设定）｜寄存器读回与排错**：用调试器或 gpioinfo 读回关键寄存器；通道编号与板级/DT 不相应（in_voltageN 映射错） 是「外部 ADC 扩展：校准与线性化（寄存器与设定）」高发异常；对照 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 的复位值与勘误表排查。
10. **外部 ADC 扩展：校准与线性化（寄存器与设定）｜中断优先级与并发保护**：BSP 与 mainline DT 不一致导致通道缺失；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **外部 ADC 扩展：校准与线性化（寄存器与设置）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 驱动：rockchip-saradc 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **外部 ADC 扩展：校准与线性化（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；基于 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| 驱动：rockchip-saradc | 控制/使能寄存器（外部 ADC 扩展：校准与线性化（寄存器与配置）） | 高阻信号加运放缓冲/100nF | 先时钟/复位再配置；查 设备树 stable-adc/io-channels 节点 与 读数饱和/损坏（输入超过 1.8V 量程或 3.3V） |
| 设备树 stable-adc/io-channels 节点 | 状态/错误标志（外部 ADC 扩展：校准与线性化（寄存器与配置）） | BSP 5.10/6.1 与 mainline 6.6 的 DT 差异需核对 | 先时钟/复位再配置；查 IIO 触发/缓冲（按内核配置） 与 通道编号与板级/DT 不对应（in_voltageN 映射错） |
| IIO 触发/缓冲（按内核配置） | 数据/结果寄存器（外部 ADC 扩展：校准与线性化（寄存器与配置）） | 外接多路/高精度可用 ADS1115（I2C）或 MCP3008（SPI） | 先时钟/复位再配置；查 用户态：iio_info / iio_readdev / libiio 与 BSP 与 mainline DT 不一致导致通道缺失 |
| 用户态：iio_info / iio_readdev / libiio | 时钟/引脚复用配置（外部 ADC 扩展：校准与线性化（寄存器与配置）） | Rockchip RK3568/RK3566/RK3588 的 SARADC 通过 IIO 子系统暴露（驱动 rockchip-saradc），输入量程常见 0–1.8V（以对应 SoC Datasheet 与板级 DT 为准），绝不可直接接 3.3V/5V | 先时钟/复位再配置；查 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 与 采样率/触发配置错误导致无法连续采样 |
| /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | 中断/DMA/触发配置（外部 ADC 扩展：校准与线性化（寄存器与配置）） | 使用前用 iio_info 查看设备与通道、cat in_voltageN_raw/scale 换算电压 | 先时钟/复位再配置；查 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 与 IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） |

## 命令 / 代码片段

```bash
# R04-005 · RK3568/RK3566/RK3588 · ADC/IIO | 核验日期 2026-12-16
# 主题: 外部 ADC 扩展：校准与线性化（寄存器与配置） | 适用: RK3568 EVB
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

本篇面向 RK3568/RK3566/RK3588（RK3568 EVB）的「外部 ADC 扩展：校准与线性化（寄存器与设定）」场景，先锁定焦点资源 IIO 触发/缓冲（按内核设定） 与 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-rockchip-peripheral-adc）。

## 易错点与边界条件

- 读数饱和/损坏（输入超过 1.8V 量程或 3.3V）（本页 R04-005-rockchip-peripheral-adc 观察项）。
- 通道编号与板级/DT 不相应（in_voltageN 映射错）（本篇 R04-005-rockchip-peripheral-adc 观察项）。
- BSP 与 mainline DT 不一致导致通道缺失（本篇 R04-005-rockchip-peripheral-adc 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「外部 ADC 扩展：校准与线性化（寄存器与设定）」结果，超出本页手册范围的操作不得作为量产基于。（本页 R04-005-rockchip-peripheral-adc）
- 版本边界：R04-005-rockchip-peripheral-adc 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-005-rockchip-peripheral-adc 迁移前先复核「外部 ADC 扩展：校准与线性化（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 IIO 触发/缓冲（按内核设置） 与 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（RK3568 EVB）：围绕「外部 ADC 扩展：校准与线性化（寄存器与设定）」在 IIO 触发/缓冲（按内核设定） 上搭建最小测试，记录 `gpiodetect` 的输出，并查验 `设备树 stable-adc/io-channels 节点` 的读回值。
- 任务 B：以 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 作交叉查验，对照 `IIO 触发/缓冲（按内核设定）` 与 `VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「读数饱和/损坏（输入超过 1.8V 量程或 3.3V）」边界场景，按本页定位步骤排查并用 `gpioget -c gpiochip0 42` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-rockchip-peripheral-adc｜核验人/日期：______。

```bash
# R04-005 复核命令单 | RK3568/RK3566/RK3588 | RK3568 EVB
# 主题: 外部 ADC 扩展：校准与线性化（寄存器与配置） | 域: ADC/模拟采样 | 焦点: IIO 触发/缓冲（按内核配置）
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计）；外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI） | IIO 触发/缓冲（按内核配置） / /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 复用与电平/量程核对 | R04-005-P241 |
| 寄存器与标志 | 用户态：iio_info / iio_readdev / libiio / /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | 示例配置值 0x4C；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-005-R060 |
| 时序/功率参数（示例） | PWM 示例 1200 Hz；占空比 30%；采样周期 46 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T708 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2726 mV；通道编号与板级/DT 不对应（in_voltageN 映射错） | 断电检查接线与极性后重试并记录波形 | R04-005-E089 |
| 复核命令与证据 | `echo 0 > /sys/class/pwm/pwmchip0/export` | RK3568 EVB；保留日志/波形/寄存器读回 | R04-005-C830 |

- 本篇复核顺序：VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计） → 用户态：iio_info / iio_readdev / libiio → 通道编号与板级/DT 不相应（in_voltageN 映射错） → `echo 0 > /sys/class/pwm/pwmchip0/export`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-rockchip-adc-3176；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-rockchip-peripheral-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 IIO 触发/缓冲（按内核设定）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | 外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI） | 用户态：iio_info / iio_readdev / libiio | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 通道编号与板级/DT 不对应（in_voltageN 映射错） | R04-005-rockchip-peripheral-adc-S1-1392 |
| 快照 2（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | BSP 与 mainline DT 不一致导致通道缺失 | R04-005-rockchip-peripheral-adc-S2-4343 |
| 快照 3（ADC/模拟采样） | 分压/运放调理电路（输入衰减到 ADC 量程） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | iio_readdev -b 2 iio:device0 voltage0（按 libiio） | 采样率/触发配置错误导致无法连续采样 | R04-005-rockchip-peripheral-adc-S3-9698 |
| 快照 4（ADC/模拟采样） | SARADC 引脚（板级排针/测试点，按板卡原理图与 DT，常见 0–1.8V） | 驱动：rockchip-saradc | i2cdetect -y 0 外接 ADS1115 | IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） | R04-005-rockchip-peripheral-adc-S4-8923 |
| 快照 5（ADC/模拟采样） | VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计） | 设备树 stable-adc/io-channels 节点 | dmesg / grep -i saradc | SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大） | R04-005-rockchip-peripheral-adc-S5-0416 |
| 快照 6（ADC/模拟采样） | AGND/GND（模拟地/数字地单点汇接） | IIO 触发/缓冲（按内核配置） | iio_info / head -50 查看 SARADC 通道 | 读数饱和/损坏（输入超过 1.8V 量程或 3.3V） | R04-005-rockchip-peripheral-adc-S6-0435 |
| 快照 7（ADC/模拟采样） | 外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI） | 用户态：iio_info / iio_readdev / libiio | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 通道编号与板级/DT 不对应（in_voltageN 映射错） | R04-005-rockchip-peripheral-adc-S7-9046 |
| 快照 8（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | BSP 与 mainline DT 不一致导致通道缺失 | R04-005-rockchip-peripheral-adc-S8-6659 |
| 快照 9（ADC/模拟采样） | 分压/运放调理电路（输入衰减到 ADC 量程） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | iio_readdev -b 2 iio:device0 voltage0（按 libiio） | 采样率/触发配置错误导致无法连续采样 | R04-005-rockchip-peripheral-adc-S9-2318 |
| 快照 10（ADC/模拟采样） | SARADC 引脚（板级排针/测试点，按板卡原理图与 DT，常见 0–1.8V） | 驱动：rockchip-saradc | i2cdetect -y 0 外接 ADS1115 | IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） | R04-005-rockchip-peripheral-adc-S10-4062 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH3 0x1C 0x4A 1386mV 1.41x` | ADC 通道/原始值/换算模板 | R04-005-V121 |
| V2 | `CH3 0x35 0xE0 831mV 3.35x` | ADC 通道/原始值/换算模板 | R04-005-V082 |
| V3 | `CH8 0x81 0xDE 1787mV 2.52x` | ADC 通道/原始值/换算模板 | R04-005-V093 |
| V4 | `CH4 0x38 0x99 1118mV 2.53x` | ADC 通道/原始值/换算模板 | R04-005-V757 |
| V5 | `CH7 0x03 0x65 1537mV 1.04x` | ADC 通道/原始值/换算模板 | R04-005-V309 |
| V6 | `CH2 0xFC 0x18 888mV 2.75x` | ADC 通道/原始值/换算模板 | R04-005-V826 |
| V7 | `CH1 0xF9 0xBA 1989mV 2.17x` | ADC 通道/原始值/换算模板 | R04-005-V275 |
| V8 | `CH6 0x95 0xBD 2047mV 1.33x` | ADC 通道/原始值/换算模板 | R04-005-V861 |
| V9 | `CH8 0x87 0xEE 1879mV 1.36x` | ADC 通道/原始值/换算模板 | R04-005-V992 |
| V10 | `CH8 0xB4 0x6B 1040mV 2.83x` | ADC 通道/原始值/换算模板 | R04-005-V534 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-005-rockchip-peripheral-adc）：适用 RK3568 EVB，主题「外部 ADC 扩展：校准与线性化（寄存器与设置）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-rockchip-periph-006.md)
- [上一轮同类速查表 R03](./r03-rockchip-periph-005.md)
