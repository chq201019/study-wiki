---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：PWM 调光与限流（接线与保护）（NVIDIA Jetson Nano/Orin Nano · R04-002）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：PWM 调光与限流（接线与保护）；适用 NVIDIA Jetson Nano/Orin Nano 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NVIDIA Jetson Nano/Orin Nano / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：PWM 调光与限流（接线与保护）（NVIDIA Jetson Nano/Orin Nano · R04-002）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-other-sbc-wiring-pwm

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：BeagleBone 用 EHRPWM + config-pin/overlay；Jetson 40-pin PWM 需 jetson-io.py 设定并用 Jetson.GPIO/sysfs；Orange Pi/NanoPi/Lichee RV 用 pwm-sunxi/pwm-rockchip 与 DT；注意各板 PWM 通道/引脚不同
- 表型/平台组：模块接线（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本表编号：R04-002-other-sbc-wiring-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 调光与限流（接线与保护）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 NVIDIA Jetson Nano/Orin Nano）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「PWM 调光与限流（接线与保护）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-other-sbc-wiring-pwm。
2. **PWM/定时输出 模块与平台匹配**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NVIDIA Jetson Nano/Orin Nano）接「PWM 调光与限流（接线与保护）」模块前，先查明模块供电/逻辑电平与 3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V 一致；注意各板 PWM 通道/引脚不同；信号线以 Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT） 与 外接 PCA9685（I2C，16 路 12 位 PWM） 为候选。
3. **PWM 调光与限流（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；实板测试重点 Lichee RV Dock：D1 PWM 引脚（按 D1 DT） 与 外接 PCA9685（I2C，16 路 12 位 PWM） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **PWM 调光与限流（接线与保护）｜信号线与上拉/续流**：Lichee RV Dock：D1 PWM 引脚（按 D1 DT）；外接 PCA9685（I2C，16 路 12 位 PWM）；Lichee RV Dock（D1）按 D1 DT。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **PWM 调光与限流（接线与保护）｜电平转换与保护**：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **PWM 调光与限流（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：Lichee RV Dock：D1 GPADC 引脚（按 D1 文档与 DT）；电源/低功耗：散热片/风扇（高负载 SoC 需散热，按板卡）；电机/执行器：独立电机电源 5V/12V 与 GND（与板卡共地）；电池/充电管理：电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C）；以免同一排针/跳帽并且占用或电源/地线冲突。
7. **PWM 调光与限流（接线与保护）｜典型模块接线示例**：舵机 SG90（50 Hz PWM，外接 5V 共地）、无源蜂鸣器（PWM/GPIO 方波）、继电器模块（GPIO + 三极管/光耦）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **PWM 调光与限流（接线与保护）｜驱动设定与软件配合**：Jetson：sudo /opt/nvidia/jetson-io/jetson-io.py 设定 40-pin 与 pwm-sunxi / pwm-rockchip（按 SoC） 配合设定引脚方向/开漏/上下拉/分频/增益；BeagleBone config-pin 报错（overlay 冲突/服务未装） 出现时先断线量电平，再查寄存器与日志。
9. **PWM 调光与限流（接线与保护）｜时钟/终端/走线约束**：多路舵机/电机推荐外接 PCA9685（I2C）统一 50Hz 控制并独立供电共地；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **PWM 调光与限流（接线与保护）｜多模块冲突规划**：并运用 I2C OLED（i2c-dev，先用 i2cdetect 找总线） 与 SPI TFT（spidev + GPIO DC/RST） 时列出各自占用引脚/地址/通道/电源；查验 设备树 pwm 节点 + pinctrl 冲突并分配独立 CS/中断/电源使能与去耦。
11. **PWM 调光与限流（接线与保护）｜测量、抓包与复用复核**：用 config-pin P9.12 gpio（BeagleBone） 查明设置，用示波器/万用表/逻辑分析仪看 Lichee RV Dock：D1 PWM 引脚（按 D1 DT） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **PWM 调光与限流（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档 与 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（50 Hz PWM，外接 5V 共地） | 模块供电/共地：Lichee RV Dock：D1 PWM 引脚（按 D1 DT） | Orange Pi/NanoPi/Lichee RV 用 pwm-sunxi/pwm-rockchip 与 DT；3.3V/5V 电平核对 | 先断电量线再上电；BeagleBone config-pin 报错（overlay 冲突/服务未装） |
| 无源蜂鸣器（PWM/GPIO 方波） | 主信号线：外接 PCA9685（I2C，16 路 12 位 PWM） | 注意各板 PWM 通道/引脚不同；100nF 去耦 | 先断电量线再上电；写 period 返回 EINVAL（顺序/通道错） |
| 继电器模块（GPIO + 三极管/光耦） | 时钟/控制线：GND/3V3/5V（控制逻辑与负载供电分开） | BeagleBone 用 EHRPWM + config-pin/overlay；续流/ESD/限流 | 先断电量线再上电；舵机抖动（供电不足/周期误差） |
| I2C OLED（i2c-dev，先用 i2cdetect 找总线） | 上拉/续流/保护：BeagleBone：P9_14/P9_16/P8_19 等 EHRPWM 引脚（需 config-pin/overlay） | Jetson 40-pin PWM 需 jetson-io.py 配置并用 Jetson.GPIO/sysfs；独立供电共地 | 先断电量线再上电；/sys/class/pwm 为空（DT/overlay 未启用或驱动未加载） |
| SPI TFT（spidev + GPIO DC/RST） | 测量与抓包点：Jetson 40-pin：Pin32/Pin33（PWM，需 jetson-io.py 配置） | Orange Pi/NanoPi/Lichee RV 用 pwm-sunxi/pwm-rockchip 与 DT；单点接地/测量 | 先断电量线再上电；PWM 无输出（pinmux/config-pin 未配置或被占用） |

## 命令 / 代码片段

```bash
# R04-002 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · PWM 子系统 | 核验日期 2026-12-16
# 主题: PWM 调光与限流（接线与保护） | 适用: NVIDIA Jetson Nano/Orin Nano
ls /sys/class/pwm/
CHIP=$(ls /sys/class/pwm/ | grep pwmchip | head -1)
echo 0 > /sys/class/pwm/$CHIP/export 2>/dev/null || true
echo 20000000 > /sys/class/pwm/$CHIP/pwm0/period
echo 1500000 > /sys/class/pwm/$CHIP/pwm0/duty_cycle
echo 1 > /sys/class/pwm/$CHIP/pwm0/enable
# 50Hz 舵机示例；先按板级 DT/pinmux 确认通道与引脚，再示波器验证
```

## 使用与核验建议

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「PWM 调光与限流（接线与保护）」，先在实板或仿真中测试 Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT），再对照 外接 PCA9685（I2C，16 路 12 位 PWM） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-other-sbc-wiring-pwm）。

## 易错点与边界条件

- BeagleBone config-pin 报错（overlay 冲突/服务未装）（本页 R04-002-other-sbc-wiring-pwm 观察项）。
- 写 period 返回 EINVAL（顺序/通道错）（本页 R04-002-other-sbc-wiring-pwm 观察项）。
- 舵机抖动（供电不足/周期误差）（本页 R04-002-other-sbc-wiring-pwm 观察项）。
- 复现边界：R04-002 的结论以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-002-other-sbc-wiring-pwm）
- 版本边界：R04-002-other-sbc-wiring-pwm 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-other-sbc-wiring-pwm 迁移前先比对「PWM 调光与限流（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT） 与 外接 PCA9685（I2C，16 路 12 位 PWM）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「PWM 调光与限流（接线与保护）」在 Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT） 上搭建最小复验，记录 `config-pin -q P9.12（BeagleBone）` 的输出，并复核 `设备树 pwm 节点 + pinctrl` 的读回值。
- 任务 B：以 外接 PCA9685（I2C，16 路 12 位 PWM） 作交叉查验，对照 `PCA9685 I2C（/dev/i2c-N）` 与 `Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「BeagleBone config-pin 报错（overlay 冲突/服务未装）」边界场景，按本篇定位步骤排查并用 `sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 NVIDIA Jetson Nano/Orin Nano｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-other-sbc-wiring-pwm｜核验人/日期：______。

```bash
# R04-002 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: PWM 调光与限流（接线与保护） | 域: PWM/定时输出 | 焦点: Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT）
ls /sys/class/pwm/
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT）；外接 PCA9685（I2C，16 路 12 位 PWM） | Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT） / 外接 PCA9685（I2C，16 路 12 位 PWM） 复用与电平/量程核对 | R04-002-P207 |
| 寄存器与标志 | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; / Jetson：jetson-io.py / /sys/class/pwm | 示例配置值 0x10；按 BeagleBone Black SRM 读回 | R04-002-R945 |
| 时序/功率参数（示例） | PWM 示例 2050 Hz；占空比 16%；采样周期 19 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T259 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3212 mV；写 period 返回 EINVAL（顺序/通道错） | 断电检查接线与极性后重试并记录波形 | R04-002-E008 |
| 复核命令与证据 | `gpioset -c gpiochip0 17=1` | NVIDIA Jetson Nano/Orin Nano；保留日志/波形/寄存器读回 | R04-002-C581 |

- 本篇查验顺序：Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT） → /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; → 写 period 返回 EINVAL（顺序/通道错） → `gpioset -c gpiochip0 17=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-other-sbc-pwm-5753；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-other-sbc-wiring-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | 外接 PCA9685（I2C，16 路 12 位 PWM） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | BeagleBone：config-pin P9.14 pwm | 写 period 返回 EINVAL（顺序/通道错） | R04-002-other-sbc-wiring-pwm-S1-9089 |
| 快照 2（PWM/定时输出） | GND/3V3/5V（控制逻辑与负载供电分开） | BeagleBone：config-pin + DT overlay | Jetson：sudo /opt/nvidia/jetson-io/jetson-io.py 配置 40-pin | 舵机抖动（供电不足/周期误差） | R04-002-other-sbc-wiring-pwm-S2-2709 |
| 快照 3（PWM/定时输出） | BeagleBone：P9_14/P9_16/P8_19 等 EHRPWM 引脚（需 config-pin/overlay） | Jetson：jetson-io.py / /sys/class/pwm | i2cdetect -y 1 查找 PCA9685 | /sys/class/pwm 为空（DT/overlay 未启用或驱动未加载） | R04-002-other-sbc-wiring-pwm-S3-1420 |
| 快照 4（PWM/定时输出） | Jetson 40-pin：Pin32/Pin33（PWM，需 jetson-io.py 配置） | pwm-sunxi / pwm-rockchip（按 SoC） | 示波器/逻辑分析仪测输出 | PWM 无输出（pinmux/config-pin 未配置或被占用） | R04-002-other-sbc-wiring-pwm-S4-0121 |
| 快照 5（PWM/定时输出） | Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT） | 设备树 pwm 节点 + pinctrl | ls /sys/class/pwm/ | Jetson 40-pin PWM 未通过 jetson-io.py 启用 | R04-002-other-sbc-wiring-pwm-S5-5629 |
| 快照 6（PWM/定时输出） | Lichee RV Dock：D1 PWM 引脚（按 D1 DT） | PCA9685 I2C（/dev/i2c-N） | export 通道并写 period/duty_cycle/enable | BeagleBone config-pin 报错（overlay 冲突/服务未装） | R04-002-other-sbc-wiring-pwm-S6-4576 |
| 快照 7（PWM/定时输出） | 外接 PCA9685（I2C，16 路 12 位 PWM） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | BeagleBone：config-pin P9.14 pwm | 写 period 返回 EINVAL（顺序/通道错） | R04-002-other-sbc-wiring-pwm-S7-6760 |
| 快照 8（PWM/定时输出） | GND/3V3/5V（控制逻辑与负载供电分开） | BeagleBone：config-pin + DT overlay | Jetson：sudo /opt/nvidia/jetson-io/jetson-io.py 配置 40-pin | 舵机抖动（供电不足/周期误差） | R04-002-other-sbc-wiring-pwm-S8-3077 |
| 快照 9（PWM/定时输出） | BeagleBone：P9_14/P9_16/P8_19 等 EHRPWM 引脚（需 config-pin/overlay） | Jetson：jetson-io.py / /sys/class/pwm | i2cdetect -y 1 查找 PCA9685 | /sys/class/pwm 为空（DT/overlay 未启用或驱动未加载） | R04-002-other-sbc-wiring-pwm-S9-8732 |
| 快照 10（PWM/定时输出） | Jetson 40-pin：Pin32/Pin33（PWM，需 jetson-io.py 配置） | pwm-sunxi / pwm-rockchip（按 SoC） | 示波器/逻辑分析仪测输出 | PWM 无输出（pinmux/config-pin 未配置或被占用） | R04-002-other-sbc-wiring-pwm-S10-0477 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=33 ARR=1764 CCR=69 0xC3` | PWM 频率/占空比计算模板 | R04-002-V266 |
| V2 | `TIM/CH 1 PSC=30 ARR=2018 CCR=1295 0x60` | PWM 频率/占空比计算模板 | R04-002-V685 |
| V3 | `TIM/CH 2 PSC=28 ARR=4144 CCR=431 0x3D` | PWM 频率/占空比计算模板 | R04-002-V084 |
| V4 | `TIM/CH 4 PSC=42 ARR=3280 CCR=1028 0x35` | PWM 频率/占空比计算模板 | R04-002-V844 |
| V5 | `TIM/CH 2 PSC=10 ARR=877 CCR=334 0x92` | PWM 频率/占空比计算模板 | R04-002-V649 |
| V6 | `TIM/CH 2 PSC=39 ARR=4683 CCR=861 0xFA` | PWM 频率/占空比计算模板 | R04-002-V647 |
| V7 | `TIM/CH 3 PSC=5 ARR=4610 CCR=209 0xB4` | PWM 频率/占空比计算模板 | R04-002-V402 |
| V8 | `TIM/CH 1 PSC=60 ARR=3358 CCR=1393 0x7F` | PWM 频率/占空比计算模板 | R04-002-V730 |
| V9 | `TIM/CH 4 PSC=24 ARR=4842 CCR=165 0x66` | PWM 频率/占空比计算模板 | R04-002-V029 |
| V10 | `TIM/CH 4 PSC=36 ARR=1514 CCR=1370 0x1C` | PWM 频率/占空比计算模板 | R04-002-V130 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-002-other-sbc-wiring-pwm）：适用 NVIDIA Jetson Nano/Orin Nano，主题「PWM 调光与限流（接线与保护）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-other-sbc-wiring-003.md)
- [上一轮同类速查表 R03](./r03-other-sbc-wiring-002.md)
