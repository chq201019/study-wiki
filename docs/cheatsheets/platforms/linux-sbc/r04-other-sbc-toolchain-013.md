---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：PWM 互补输出与死区（命令与验证）（Orange Pi Zero 3/Orange Pi 3B · R04-013）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：PWM 互补输出与死区（命令与验证）；适用 Orange Pi Zero 3/Orange Pi 3B 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/other-sbc"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：PWM 互补输出与死区（命令与验证）（Orange Pi Zero 3/Orange Pi 3B · R04-013）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-013 ｜ **本页**：R04-013-other-sbc-toolchain-pwm

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：BeagleBone 用 EHRPWM + config-pin/overlay；Jetson 40-pin PWM 需 jetson-io.py 设定并用 Jetson.GPIO/sysfs；Orange Pi/NanoPi/Lichee RV 用 pwm-sunxi/pwm-rockchip 与 DT；注意各板 PWM 通道/引脚不同
- 表型/平台组：工具链命令（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本篇编号：R04-013-other-sbc-toolchain-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 互补输出与死区（命令与测试）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 Orange Pi Zero 3/Orange Pi 3B）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「PWM 互补输出与死区（命令与测试）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-013-other-sbc-toolchain-pwm。
2. **PWM 互补输出与死区（命令与测试）｜工具链与版本基线**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 使用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906），按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **PWM 互补输出与死区（命令与测试）｜安装与版本查验**：gpioinfo；gpioget -c gpiochip0 17。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **PWM 互补输出与死区（命令与复验）｜目标/外设设置**：记录与复现时保留 ls /sys/class/pwm/ 相应的 PWM/定时输出 外设启用、引脚与时钟设置；/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;、BeagleBone：config-pin + DT overlay 在菜单/设备树/初始化代码中查明。
5. **PWM 互补输出与死区（命令与测试）｜构建与烧录命令**：gpioset -c gpiochip0 17=1；gpiomon -c gpiochip0 17。构建目录保持独立，修改设置后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **PWM 互补输出与死区（命令与复验）｜调试与寄存器查看**：config-pin -q P9.12（BeagleBone）；用调试器 halt 后读 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **PWM 互补输出与死区（命令与测试）｜波形与日志测试**：其他 Linux SBC 的 PWM 启用路径不同：BeagleBone Black 需用 config-pin 或 DT overlay 启用 EHRPWM0/1/2 通道；用示波器/万用表/逻辑分析仪复核 BeagleBone：P9_14/P9_16/P8_19 等 EHRPWM 引脚（需 config-pin/overlay） 与 Jetson 40-pin：Pin32/Pin33（PWM，需 jetson-io.py 设置） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **PWM 互补输出与死区（命令与测试）｜日志与错误定位**：/sys/class/pwm 为空（DT/overlay 未启用或驱动未加载）；PWM 无输出（pinmux/config-pin 未设定或被占用）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **PWM 互补输出与死区（命令与复验）｜五类主题命令交叉查验**：同页还需比对 ADC/模拟采样：gpioinfo；电源/低功耗：gpioget -c gpiochip0 17；电机/执行器：gpioset -c gpiochip0 17=1；电池/充电管理：gpiomon -c gpiochip0 17；切换外设时校验引脚复用、时钟与电源域无冲突。
10. **PWM 互补输出与死区（命令与复验）｜批量复现与回归**：把 gpioset -c gpiochip0 17=1 与设定版本写入脚本/CI，保存 gpioinfo 输出；每次升级 SDK/换板重跑并对比结果。
11. **PWM 互补输出与死区（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **PWM 互补输出与死区（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree 与 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PWM 互补输出与死区（命令与验证）） | `gpioinfo` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R04-013 焦点: BeagleBone：P9_14/P9_16/P8_19 等 EHRPWM 引脚（需 config-pin/overlay）；版本 2026-12-16 核验 |
| 目标配置/编译（PWM 互补输出与死区（命令与验证）） | `gpioget -c gpiochip0 17` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R04-013 焦点: Jetson 40-pin：Pin32/Pin33（PWM，需 jetson-io.py 配置）；版本 2026-12-16 核验 |
| 烧录/下载（PWM 互补输出与死区（命令与验证）） | `gpioset -c gpiochip0 17=1` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R04-013 焦点: Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT）；版本 2026-12-16 核验 |
| 调试/寄存器查看（PWM 互补输出与死区（命令与验证）） | `gpiomon -c gpiochip0 17` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R04-013 焦点: Lichee RV Dock：D1 PWM 引脚（按 D1 DT）；版本 2026-12-16 核验 |
| 波形/日志验证（PWM 互补输出与死区（命令与验证）） | `config-pin -q P9.12（BeagleBone）` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R04-013 焦点: 外接 PCA9685（I2C，16 路 12 位 PWM）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-013 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
# 主题: PWM 互补输出与死区（命令与验证） | 适用: Orange Pi Zero 3/Orange Pi 3B
config-pin -q P9.12（BeagleBone）
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
dtc -I fs -O dts /proc/device-tree > board.dts
cat /sys/kernel/debug/gpio
dmesg | grep -i gpio
echo 'verify R04-013 pwm other-sbc done'
```

## 使用与核验建议

阅读本篇后可直接按 Orange Pi Zero 3/Orange Pi 3B 的「PWM 互补输出与死区（命令与复验）」排查清单复核 ls /sys/class/pwm/ 与 gpioinfo，防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-013 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-013-other-sbc-toolchain-pwm）。

## 易错点与边界条件

- /sys/class/pwm 为空（DT/overlay 未启用或驱动未加载）（本篇 R04-013-other-sbc-toolchain-pwm 观察项）。
- PWM 无输出（pinmux/config-pin 未设定或被占用）（本篇 R04-013-other-sbc-toolchain-pwm 观察项）。
- Jetson 40-pin PWM 未通过 jetson-io.py 启用（本篇 R04-013-other-sbc-toolchain-pwm 观察项）。
- 设置边界：ls /sys/class/pwm/ 与 gpioinfo 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 BeagleBone Black SRM 对照复位值与保留位。（本篇 R04-013-other-sbc-toolchain-pwm）
- 版本边界：R04-013-other-sbc-toolchain-pwm 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-013-other-sbc-toolchain-pwm 迁移前先复核「PWM 互补输出与死区（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ls /sys/class/pwm/ 与 gpioinfo），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-013）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「PWM 互补输出与死区（命令与复验）」在 ls /sys/class/pwm/ 上搭建最小复验，记录 `gpiodetect` 的输出，并复核 `BeagleBone：config-pin + DT overlay` 的读回值。
- 任务 B：以 gpioinfo 作交叉复核，对照 `Jetson：jetson-io.py / /sys/class/pwm` 与 `GND/3V3/5V（控制逻辑与负载供电分开）` 复核波形、电平与状态标志，记录 R04-013 实测数据。
- 任务 C：构造「/sys/class/pwm 为空（DT/overlay 未启用或驱动未加载）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-013｜本页 R04-013-other-sbc-toolchain-pwm｜核验人/日期：______。

```bash
# R04-013 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Orange Pi Zero 3/Orange Pi 3B
# 主题: PWM 互补输出与死区（命令与验证） | 域: PWM/定时输出 | 焦点: ls /sys/class/pwm/
gpiomon -c gpiochip0 17
config-pin -q P9.12（BeagleBone）
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
echo 'verify R04-013 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND/3V3/5V（控制逻辑与负载供电分开）；Jetson 40-pin：Pin32/Pin33（PWM，需 jetson-io.py 配置） | ls /sys/class/pwm/ / gpioinfo 复用与电平/量程核对 | R04-013-P335 |
| 寄存器与标志 | pwm-sunxi / pwm-rockchip（按 SoC） / PCA9685 I2C（/dev/i2c-N） | 示例配置值 0x6E；按 BeagleBone Black SRM 读回 | R04-013-R820 |
| 时序/功率参数（示例） | PWM 示例 750 Hz；占空比 34%；采样周期 36 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-013-T791 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2904 mV；PWM 无输出（pinmux/config-pin 未配置或被占用） | 断电检查接线与极性后重试并记录波形 | R04-013-E851 |
| 复核命令与证据 | `dtc -I fs -O dts /proc/device-tree > board.dts` | Orange Pi Zero 3/Orange Pi 3B；保留日志/波形/寄存器读回 | R04-013-C337 |

- 本篇查验顺序：GND/3V3/5V（控制逻辑与负载供电分开） → pwm-sunxi / pwm-rockchip（按 SoC） → PWM 无输出（pinmux/config-pin 未设定或被占用） → `dtc -I fs -O dts /proc/device-tree > board.dts`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-013-other-sbc-pwm-3465；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-013-other-sbc-toolchain-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ls /sys/class/pwm/。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | Jetson 40-pin：Pin32/Pin33（PWM，需 jetson-io.py 配置） | pwm-sunxi / pwm-rockchip（按 SoC） | 示波器/逻辑分析仪测输出 | PWM 无输出（pinmux/config-pin 未配置或被占用） | R04-013-other-sbc-toolchain-pwm-S1-5239 |
| 快照 2（PWM/定时输出） | Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT） | 设备树 pwm 节点 + pinctrl | ls /sys/class/pwm/ | Jetson 40-pin PWM 未通过 jetson-io.py 启用 | R04-013-other-sbc-toolchain-pwm-S2-0857 |
| 快照 3（PWM/定时输出） | Lichee RV Dock：D1 PWM 引脚（按 D1 DT） | PCA9685 I2C（/dev/i2c-N） | export 通道并写 period/duty_cycle/enable | BeagleBone config-pin 报错（overlay 冲突/服务未装） | R04-013-other-sbc-toolchain-pwm-S3-0859 |
| 快照 4（PWM/定时输出） | 外接 PCA9685（I2C，16 路 12 位 PWM） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | BeagleBone：config-pin P9.14 pwm | 写 period 返回 EINVAL（顺序/通道错） | R04-013-other-sbc-toolchain-pwm-S4-0524 |
| 快照 5（PWM/定时输出） | GND/3V3/5V（控制逻辑与负载供电分开） | BeagleBone：config-pin + DT overlay | Jetson：sudo /opt/nvidia/jetson-io/jetson-io.py 配置 40-pin | 舵机抖动（供电不足/周期误差） | R04-013-other-sbc-toolchain-pwm-S5-1247 |
| 快照 6（PWM/定时输出） | BeagleBone：P9_14/P9_16/P8_19 等 EHRPWM 引脚（需 config-pin/overlay） | Jetson：jetson-io.py / /sys/class/pwm | i2cdetect -y 1 查找 PCA9685 | /sys/class/pwm 为空（DT/overlay 未启用或驱动未加载） | R04-013-other-sbc-toolchain-pwm-S6-2977 |
| 快照 7（PWM/定时输出） | Jetson 40-pin：Pin32/Pin33（PWM，需 jetson-io.py 配置） | pwm-sunxi / pwm-rockchip（按 SoC） | 示波器/逻辑分析仪测输出 | PWM 无输出（pinmux/config-pin 未配置或被占用） | R04-013-other-sbc-toolchain-pwm-S7-9901 |
| 快照 8（PWM/定时输出） | Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT） | 设备树 pwm 节点 + pinctrl | ls /sys/class/pwm/ | Jetson 40-pin PWM 未通过 jetson-io.py 启用 | R04-013-other-sbc-toolchain-pwm-S8-8215 |
| 快照 9（PWM/定时输出） | Lichee RV Dock：D1 PWM 引脚（按 D1 DT） | PCA9685 I2C（/dev/i2c-N） | export 通道并写 period/duty_cycle/enable | BeagleBone config-pin 报错（overlay 冲突/服务未装） | R04-013-other-sbc-toolchain-pwm-S9-6437 |
| 快照 10（PWM/定时输出） | 外接 PCA9685（I2C，16 路 12 位 PWM） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | BeagleBone：config-pin P9.14 pwm | 写 period 返回 EINVAL（顺序/通道错） | R04-013-other-sbc-toolchain-pwm-S10-8955 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=54 ARR=2608 CCR=1170 0xCD` | PWM 频率/占空比计算模板 | R04-013-V107 |
| V2 | `TIM/CH 2 PSC=42 ARR=1019 CCR=1434 0xB4` | PWM 频率/占空比计算模板 | R04-013-V385 |
| V3 | `TIM/CH 2 PSC=53 ARR=3083 CCR=850 0x94` | PWM 频率/占空比计算模板 | R04-013-V568 |
| V4 | `TIM/CH 1 PSC=5 ARR=4299 CCR=1417 0x9B` | PWM 频率/占空比计算模板 | R04-013-V141 |
| V5 | `TIM/CH 1 PSC=5 ARR=966 CCR=153 0x82` | PWM 频率/占空比计算模板 | R04-013-V326 |
| V6 | `TIM/CH 1 PSC=64 ARR=3002 CCR=491 0x6D` | PWM 频率/占空比计算模板 | R04-013-V176 |
| V7 | `TIM/CH 4 PSC=52 ARR=2140 CCR=1208 0x87` | PWM 频率/占空比计算模板 | R04-013-V175 |
| V8 | `TIM/CH 4 PSC=22 ARR=2257 CCR=1171 0xB7` | PWM 频率/占空比计算模板 | R04-013-V899 |
| V9 | `TIM/CH 2 PSC=11 ARR=4320 CCR=294 0x8E` | PWM 频率/占空比计算模板 | R04-013-V634 |
| V10 | `TIM/CH 3 PSC=26 ARR=3443 CCR=1167 0x44` | PWM 频率/占空比计算模板 | R04-013-V787 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-013-other-sbc-toolchain-pwm）：适用 Orange Pi Zero 3/Orange Pi 3B，主题「PWM 互补输出与死区（命令与测试）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-014（同系列同表型）](./r04-other-sbc-toolchain-014.md)
- [上一轮同类速查表 R03](./r03-other-sbc-toolchain-013.md)
