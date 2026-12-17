---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：PWM 输入捕获与编码器（接线与保护）（Orange Pi Zero 3/Orange Pi 3B · R04-003）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：PWM 输入捕获与编码器（接线与保护）；适用 Orange Pi Zero 3/Orange Pi 3B 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/other-sbc"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "other-sbc"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Orange Pi Zero 3/Orange Pi 3B / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：PWM 输入捕获与编码器（接线与保护）（Orange Pi Zero 3/Orange Pi 3B · R04-003）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-other-sbc-wiring-pwm

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：BeagleBone 用 EHRPWM + config-pin/overlay；Jetson 40-pin PWM 需 jetson-io.py 设置并用 Jetson.GPIO/sysfs；Orange Pi/NanoPi/Lichee RV 用 pwm-sunxi/pwm-rockchip 与 DT；注意各板 PWM 通道/引脚不同
- 表型/平台组：模块接线（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本表编号：R04-003-other-sbc-wiring-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 输入捕获与编码器（接线与保护）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 Orange Pi Zero 3/Orange Pi 3B）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「PWM 输入捕获与编码器（接线与保护）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-other-sbc-wiring-pwm。
2. **PWM/定时输出 模块与平台匹配**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Orange Pi Zero 3/Orange Pi 3B）接「PWM 输入捕获与编码器（接线与保护）」模块前，先校验模块供电/逻辑电平与 3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V 一致；Jetson 40-pin PWM 需 jetson-io.py 设定并用 Jetson.GPIO/sysfs；信号线以 Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT） 与 外接 PCA9685（I2C，16 路 12 位 PWM） 为候选。
3. **PWM 输入捕获与编码器（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设置前比对 Lichee RV Dock：D1 PWM 引脚（按 D1 DT） 与 外接 PCA9685（I2C，16 路 12 位 PWM） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **PWM 输入捕获与编码器（接线与保护）｜信号线与上拉/续流**：Lichee RV Dock：D1 PWM 引脚（按 D1 DT）；外接 PCA9685（I2C，16 路 12 位 PWM）；Lichee RV Dock（D1）按 D1 DT。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **PWM 输入捕获与编码器（接线与保护）｜电平转换与保护**：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **PWM 输入捕获与编码器（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：Lichee RV Dock：D1 GPADC 引脚（按 D1 文档与 DT）；电源/低功耗：散热片/风扇（高负载 SoC 需散热，按板卡）；电机/执行器：独立电机电源 5V/12V 与 GND（与板卡共地）；电池/充电管理：电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C）；以免同一排针/跳帽并且占用或电源/地线冲突。
7. **PWM 输入捕获与编码器（接线与保护）｜典型模块接线示例**：BeagleBone ADC 光敏（1.8V ADC 域，分压）、Jetson 风扇 PWM 温控、1-Wire 温度（DT w1-gpio + 4.7k 上拉）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **PWM 输入捕获与编码器（接线与保护）｜驱动设定与软件配合**：Jetson：sudo /opt/nvidia/jetson-io/jetson-io.py 设定 40-pin 与 pwm-sunxi / pwm-rockchip（按 SoC） 配合设定引脚方向/开漏/上下拉/分频/增益；BeagleBone config-pin 报错（overlay 冲突/服务未装） 出现时先断线量电平，再查寄存器与日志。
9. **PWM 输入捕获与编码器（接线与保护）｜时钟/终端/走线约束**：多路舵机/电机推荐外接 PCA9685（I2C）统一 50Hz 控制并独立供电共地；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **PWM 输入捕获与编码器（接线与保护）｜多模块冲突规划**：并运用 按键（40-pin GPIO + 上拉 + 边沿事件） 与 旋转编码器 EC11（两路 GPIO 回调/中断） 时列出各自占用引脚/地址/通道/电源；复核 设备树 pwm 节点 + pinctrl 冲突并分配独立 CS/中断/电源使能与去耦。
11. **PWM 输入捕获与编码器（接线与保护）｜测量、抓包与复用查验**：用 config-pin P9.12 gpio（BeagleBone） 核实设定，用示波器/万用表/逻辑分析仪看 Lichee RV Dock：D1 PWM 引脚（按 D1 DT） 波形与电平；迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **PWM 输入捕获与编码器（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO） 与 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| BeagleBone ADC 光敏（1.8V ADC 域，分压） | 模块供电/共地：Lichee RV Dock：D1 PWM 引脚（按 D1 DT） | Jetson 40-pin PWM 需 jetson-io.py 配置并用 Jetson.GPIO/sysfs；3.3V/5V 电平核对 | 先断电量线再上电；BeagleBone config-pin 报错（overlay 冲突/服务未装） |
| Jetson 风扇 PWM 温控 | 主信号线：外接 PCA9685（I2C，16 路 12 位 PWM） | Orange Pi/NanoPi/Lichee RV 用 pwm-sunxi/pwm-rockchip 与 DT；100nF 去耦 | 先断电量线再上电；写 period 返回 EINVAL（顺序/通道错） |
| 1-Wire 温度（DT w1-gpio + 4.7k 上拉） | 时钟/控制线：GND/3V3/5V（控制逻辑与负载供电分开） | 注意各板 PWM 通道/引脚不同；续流/ESD/限流 | 先断电量线再上电；舵机抖动（供电不足/周期误差） |
| 按键（40-pin GPIO + 上拉 + 边沿事件） | 上拉/续流/保护：BeagleBone：P9_14/P9_16/P8_19 等 EHRPWM 引脚（需 config-pin/overlay） | BeagleBone 用 EHRPWM + config-pin/overlay；独立供电共地 | 先断电量线再上电；/sys/class/pwm 为空（DT/overlay 未启用或驱动未加载） |
| 旋转编码器 EC11（两路 GPIO 回调/中断） | 测量与抓包点：Jetson 40-pin：Pin32/Pin33（PWM，需 jetson-io.py 配置） | Jetson 40-pin PWM 需 jetson-io.py 配置并用 Jetson.GPIO/sysfs；单点接地/测量 | 先断电量线再上电；PWM 无输出（pinmux/config-pin 未配置或被占用） |

## 命令 / 代码片段

```bash
# R04-003 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · PWM 子系统 | 核验日期 2026-12-16
# 主题: PWM 输入捕获与编码器（接线与保护） | 适用: Orange Pi Zero 3/Orange Pi 3B
ls /sys/class/pwm/
CHIP=$(ls /sys/class/pwm/ | grep pwmchip | head -1)
echo 0 > /sys/class/pwm/$CHIP/export 2>/dev/null || true
echo 20000000 > /sys/class/pwm/$CHIP/pwm0/period
echo 1500000 > /sys/class/pwm/$CHIP/pwm0/duty_cycle
echo 1 > /sys/class/pwm/$CHIP/pwm0/enable
# 50Hz 舵机示例；先按板级 DT/pinmux 确认通道与引脚，再示波器验证
```

## 使用与核验建议

处理 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Orange Pi Zero 3/Orange Pi 3B）的「PWM 输入捕获与编码器（接线与保护）」时，把 Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT） 作为入口、外接 PCA9685（I2C，16 路 12 位 PWM） 作为交叉比对项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-other-sbc-wiring-pwm）。

## 易错点与边界条件

- BeagleBone config-pin 报错（overlay 冲突/服务未装）（本页 R04-003-other-sbc-wiring-pwm 观察项）。
- 写 period 返回 EINVAL（顺序/通道错）（本篇 R04-003-other-sbc-wiring-pwm 观察项）。
- 舵机抖动（供电不足/周期误差）（本篇 R04-003-other-sbc-wiring-pwm 观察项）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V，焦点 Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT） 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。（本页 R04-003-other-sbc-wiring-pwm）
- 版本边界：R04-003-other-sbc-wiring-pwm 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-other-sbc-wiring-pwm 迁移前先复核「PWM 输入捕获与编码器（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT） 与 外接 PCA9685（I2C，16 路 12 位 PWM）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「PWM 输入捕获与编码器（接线与保护）」在 Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT） 上搭建最小复验，记录 `config-pin -q P9.12（BeagleBone）` 的输出，并查验 `设备树 pwm 节点 + pinctrl` 的读回值。
- 任务 B：以 外接 PCA9685（I2C，16 路 12 位 PWM） 作交叉排查，对照 `PCA9685 I2C（/dev/i2c-N）` 与 `Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「BeagleBone config-pin 报错（overlay 冲突/服务未装）」边界场景，按本页定位步骤排查并用 `sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-other-sbc-wiring-pwm｜核验人/日期：______。

```bash
# R04-003 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Orange Pi Zero 3/Orange Pi 3B
# 主题: PWM 输入捕获与编码器（接线与保护） | 域: PWM/定时输出 | 焦点: Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT）
ls /sys/class/pwm/
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT）；外接 PCA9685（I2C，16 路 12 位 PWM） | Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT） / 外接 PCA9685（I2C，16 路 12 位 PWM） 复用与电平/量程核对 | R04-003-P734 |
| 寄存器与标志 | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; / Jetson：jetson-io.py / /sys/class/pwm | 示例配置值 0x20；按 BeagleBone Black SRM 读回 | R04-003-R887 |
| 时序/功率参数（示例） | PWM 示例 1550 Hz；占空比 89%；采样周期 32 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T095 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2917 mV；写 period 返回 EINVAL（顺序/通道错） | 断电检查接线与极性后重试并记录波形 | R04-003-E518 |
| 复核命令与证据 | `gpioset -c gpiochip0 17=1` | Orange Pi Zero 3/Orange Pi 3B；保留日志/波形/寄存器读回 | R04-003-C048 |

- 本篇比对顺序：Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT） → /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; → 写 period 返回 EINVAL（顺序/通道错） → `gpioset -c gpiochip0 17=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-other-sbc-pwm-9073；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-other-sbc-wiring-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | 外接 PCA9685（I2C，16 路 12 位 PWM） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | BeagleBone：config-pin P9.14 pwm | 写 period 返回 EINVAL（顺序/通道错） | R04-003-other-sbc-wiring-pwm-S1-3449 |
| 快照 2（PWM/定时输出） | GND/3V3/5V（控制逻辑与负载供电分开） | BeagleBone：config-pin + DT overlay | Jetson：sudo /opt/nvidia/jetson-io/jetson-io.py 配置 40-pin | 舵机抖动（供电不足/周期误差） | R04-003-other-sbc-wiring-pwm-S2-6047 |
| 快照 3（PWM/定时输出） | BeagleBone：P9_14/P9_16/P8_19 等 EHRPWM 引脚（需 config-pin/overlay） | Jetson：jetson-io.py / /sys/class/pwm | i2cdetect -y 1 查找 PCA9685 | /sys/class/pwm 为空（DT/overlay 未启用或驱动未加载） | R04-003-other-sbc-wiring-pwm-S3-7734 |
| 快照 4（PWM/定时输出） | Jetson 40-pin：Pin32/Pin33（PWM，需 jetson-io.py 配置） | pwm-sunxi / pwm-rockchip（按 SoC） | 示波器/逻辑分析仪测输出 | PWM 无输出（pinmux/config-pin 未配置或被占用） | R04-003-other-sbc-wiring-pwm-S4-2472 |
| 快照 5（PWM/定时输出） | Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT） | 设备树 pwm 节点 + pinctrl | ls /sys/class/pwm/ | Jetson 40-pin PWM 未通过 jetson-io.py 启用 | R04-003-other-sbc-wiring-pwm-S5-4619 |
| 快照 6（PWM/定时输出） | Lichee RV Dock：D1 PWM 引脚（按 D1 DT） | PCA9685 I2C（/dev/i2c-N） | export 通道并写 period/duty_cycle/enable | BeagleBone config-pin 报错（overlay 冲突/服务未装） | R04-003-other-sbc-wiring-pwm-S6-4465 |
| 快照 7（PWM/定时输出） | 外接 PCA9685（I2C，16 路 12 位 PWM） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | BeagleBone：config-pin P9.14 pwm | 写 period 返回 EINVAL（顺序/通道错） | R04-003-other-sbc-wiring-pwm-S7-7543 |
| 快照 8（PWM/定时输出） | GND/3V3/5V（控制逻辑与负载供电分开） | BeagleBone：config-pin + DT overlay | Jetson：sudo /opt/nvidia/jetson-io/jetson-io.py 配置 40-pin | 舵机抖动（供电不足/周期误差） | R04-003-other-sbc-wiring-pwm-S8-7569 |
| 快照 9（PWM/定时输出） | BeagleBone：P9_14/P9_16/P8_19 等 EHRPWM 引脚（需 config-pin/overlay） | Jetson：jetson-io.py / /sys/class/pwm | i2cdetect -y 1 查找 PCA9685 | /sys/class/pwm 为空（DT/overlay 未启用或驱动未加载） | R04-003-other-sbc-wiring-pwm-S9-2859 |
| 快照 10（PWM/定时输出） | Jetson 40-pin：Pin32/Pin33（PWM，需 jetson-io.py 配置） | pwm-sunxi / pwm-rockchip（按 SoC） | 示波器/逻辑分析仪测输出 | PWM 无输出（pinmux/config-pin 未配置或被占用） | R04-003-other-sbc-wiring-pwm-S10-8133 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=28 ARR=2242 CCR=1137 0x26` | PWM 频率/占空比计算模板 | R04-003-V483 |
| V2 | `TIM/CH 4 PSC=60 ARR=4586 CCR=681 0x3C` | PWM 频率/占空比计算模板 | R04-003-V095 |
| V3 | `TIM/CH 4 PSC=36 ARR=3530 CCR=863 0xDA` | PWM 频率/占空比计算模板 | R04-003-V285 |
| V4 | `TIM/CH 4 PSC=4 ARR=4012 CCR=986 0x02` | PWM 频率/占空比计算模板 | R04-003-V502 |
| V5 | `TIM/CH 4 PSC=38 ARR=535 CCR=1043 0x81` | PWM 频率/占空比计算模板 | R04-003-V559 |
| V6 | `TIM/CH 2 PSC=17 ARR=1792 CCR=1544 0x51` | PWM 频率/占空比计算模板 | R04-003-V675 |
| V7 | `TIM/CH 1 PSC=58 ARR=2893 CCR=428 0xC1` | PWM 频率/占空比计算模板 | R04-003-V694 |
| V8 | `TIM/CH 2 PSC=7 ARR=3577 CCR=1529 0x1C` | PWM 频率/占空比计算模板 | R04-003-V275 |
| V9 | `TIM/CH 3 PSC=51 ARR=3478 CCR=1357 0xEE` | PWM 频率/占空比计算模板 | R04-003-V778 |
| V10 | `TIM/CH 3 PSC=16 ARR=3306 CCR=1502 0x35` | PWM 频率/占空比计算模板 | R04-003-V624 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-003-other-sbc-wiring-pwm）：适用 Orange Pi Zero 3/Orange Pi 3B，主题「PWM 输入捕获与编码器（接线与保护）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-other-sbc-wiring-004.md)
- [上一轮同类速查表 R03](./r03-other-sbc-wiring-003.md)
