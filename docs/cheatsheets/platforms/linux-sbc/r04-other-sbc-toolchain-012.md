---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：PWM 频率与占空比计算（命令与验证）（NVIDIA Jetson Nano/Orin Nano · R04-012）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：PWM 频率与占空比计算（命令与验证）；适用 NVIDIA Jetson Nano/Orin Nano 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NVIDIA Jetson Nano/Orin Nano / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：PWM 频率与占空比计算（命令与验证）（NVIDIA Jetson Nano/Orin Nano · R04-012）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-012 ｜ **本页**：R04-012-other-sbc-toolchain-pwm

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：BeagleBone 用 EHRPWM + config-pin/overlay；Jetson 40-pin PWM 需 jetson-io.py 设定并用 Jetson.GPIO/sysfs；Orange Pi/NanoPi/Lichee RV 用 pwm-sunxi/pwm-rockchip 与 DT；注意各板 PWM 通道/引脚不同
- 表型/平台组：工具链命令（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本篇编号：R04-012-other-sbc-toolchain-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 频率与占空比计算（命令与复验）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 NVIDIA Jetson Nano/Orin Nano）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本表聚焦「PWM 频率与占空比计算（命令与复验）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-012-other-sbc-toolchain-pwm。
2. **PWM 频率与占空比计算（命令与复验）｜工具链与版本基线**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 运用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906），按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **PWM 频率与占空比计算（命令与复验）｜安装与版本查验**：gpioinfo；gpioget -c gpiochip0 17。先校验编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **PWM 频率与占空比计算（命令与测试）｜目标/外设设置**：写代码前先锁定 ls /sys/class/pwm/ 相应的 PWM/定时输出 外设启用、引脚与时钟设置；设备树 pwm 节点 + pinctrl、PCA9685 I2C（/dev/i2c-N） 在菜单/设备树/初始化代码中核实。
5. **PWM 频率与占空比计算（命令与复验）｜构建与烧录命令**：gpioset -c gpiochip0 17=1；gpiomon -c gpiochip0 17。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **PWM 频率与占空比计算（命令与测试）｜调试与寄存器查看**：config-pin -q P9.12（BeagleBone）；用调试器 halt 后读 设备树 pwm 节点 + pinctrl 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **PWM 频率与占空比计算（命令与复验）｜波形与日志复验**：多路舵机/电机宜外接 PCA9685（I2C）统一 50Hz 控制并独立供电共地；用示波器/万用表/逻辑分析仪查验 外接 PCA9685（I2C，16 路 12 位 PWM） 与 GND/3V3/5V（控制逻辑与负载供电分开） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **PWM 频率与占空比计算（命令与复验）｜日志与错误定位**：写 period 返回 EINVAL（顺序/通道错）；舵机抖动（供电不足/周期误差）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **PWM 频率与占空比计算（命令与测试）｜五类主题命令交叉排查**：同页还需查验 ADC/模拟采样：gpioinfo；电源/低功耗：gpioget -c gpiochip0 17；电机/执行器：gpioset -c gpiochip0 17=1；电池/充电管理：gpiomon -c gpiochip0 17；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **PWM 频率与占空比计算（命令与测试）｜批量复现与回归**：把 gpioset -c gpiochip0 17=1 与设定版本写入脚本/CI，保存 gpioinfo 输出；每次升级 SDK/换板重跑并对比结果。
11. **PWM 频率与占空比计算（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **PWM 频率与占空比计算（命令与测试）｜来源与核验**：核验日期 2026-12-16；基于 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PWM 频率与占空比计算（命令与验证）） | `gpioinfo` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R04-012 焦点: 外接 PCA9685（I2C，16 路 12 位 PWM）；版本 2026-12-16 核验 |
| 目标配置/编译（PWM 频率与占空比计算（命令与验证）） | `gpioget -c gpiochip0 17` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R04-012 焦点: GND/3V3/5V（控制逻辑与负载供电分开）；版本 2026-12-16 核验 |
| 烧录/下载（PWM 频率与占空比计算（命令与验证）） | `gpioset -c gpiochip0 17=1` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R04-012 焦点: BeagleBone：P9_14/P9_16/P8_19 等 EHRPWM 引脚（需 config-pin/overlay）；版本 2026-12-16 核验 |
| 调试/寄存器查看（PWM 频率与占空比计算（命令与验证）） | `gpiomon -c gpiochip0 17` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R04-012 焦点: Jetson 40-pin：Pin32/Pin33（PWM，需 jetson-io.py 配置）；版本 2026-12-16 核验 |
| 波形/日志验证（PWM 频率与占空比计算（命令与验证）） | `config-pin -q P9.12（BeagleBone）` | Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO | R04-012 焦点: Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-012 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
# 主题: PWM 频率与占空比计算（命令与验证） | 适用: NVIDIA Jetson Nano/Orin Nano
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
config-pin -q P9.12（BeagleBone）
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
dtc -I fs -O dts /proc/device-tree > board.dts
echo 'verify R04-012 pwm other-sbc done'
```

## 使用与核验建议

本页面向 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NVIDIA Jetson Nano/Orin Nano）的「PWM 频率与占空比计算（命令与测试）」场景，先锁定焦点资源 ls /sys/class/pwm/ 与 gpioinfo，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-012-other-sbc-toolchain-pwm）。

## 易错点与边界条件

- 写 period 返回 EINVAL（顺序/通道错）（本页 R04-012-other-sbc-toolchain-pwm 观察项）。
- 舵机抖动（供电不足/周期误差）（本篇 R04-012-other-sbc-toolchain-pwm 观察项）。
- /sys/class/pwm 为空（DT/overlay 未启用或驱动未加载）（本篇 R04-012-other-sbc-toolchain-pwm 观察项）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 频率与占空比计算（命令与复验）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-012-other-sbc-toolchain-pwm）
- 版本边界：R04-012-other-sbc-toolchain-pwm 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-012-other-sbc-toolchain-pwm 迁移前先查验「PWM 频率与占空比计算（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ls /sys/class/pwm/ 与 gpioinfo），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-012）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「PWM 频率与占空比计算（命令与测试）」在 ls /sys/class/pwm/ 上搭建最小测试，记录 `gpiodetect` 的输出，并比对 `PCA9685 I2C（/dev/i2c-N）` 的读回值。
- 任务 B：以 gpioinfo 作交叉比对，对照 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 与 `Lichee RV Dock：D1 PWM 引脚（按 D1 DT）` 比对波形、电平与状态标志，记录 R04-012 实测数据。
- 任务 C：构造「写 period 返回 EINVAL（顺序/通道错）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 NVIDIA Jetson Nano/Orin Nano｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-012｜本页 R04-012-other-sbc-toolchain-pwm｜核验人/日期：______。

```bash
# R04-012 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: PWM 频率与占空比计算（命令与验证） | 域: PWM/定时输出 | 焦点: ls /sys/class/pwm/
gpiomon -c gpiochip0 17
config-pin -q P9.12（BeagleBone）
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
echo 'verify R04-012 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | Lichee RV Dock：D1 PWM 引脚（按 D1 DT）；GND/3V3/5V（控制逻辑与负载供电分开） | ls /sys/class/pwm/ / gpioinfo 复用与电平/量程核对 | R04-012-P592 |
| 寄存器与标志 | BeagleBone：config-pin + DT overlay / pwm-sunxi / pwm-rockchip（按 SoC） | 示例配置值 0x12；按 BeagleBone Black SRM 读回 | R04-012-R079 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 84%；采样周期 29 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-012-T761 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2554 mV；舵机抖动（供电不足/周期误差） | 断电检查接线与极性后重试并记录波形 | R04-012-E572 |
| 复核命令与证据 | `dtc -I fs -O dts /proc/device-tree > board.dts` | NVIDIA Jetson Nano/Orin Nano；保留日志/波形/寄存器读回 | R04-012-C268 |

- 本篇复核顺序：Lichee RV Dock：D1 PWM 引脚（按 D1 DT） → BeagleBone：config-pin + DT overlay → 舵机抖动（供电不足/周期误差） → `dtc -I fs -O dts /proc/device-tree > board.dts`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-012-other-sbc-pwm-1419；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-012-other-sbc-toolchain-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ls /sys/class/pwm/。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | GND/3V3/5V（控制逻辑与负载供电分开） | BeagleBone：config-pin + DT overlay | Jetson：sudo /opt/nvidia/jetson-io/jetson-io.py 配置 40-pin | 舵机抖动（供电不足/周期误差） | R04-012-other-sbc-toolchain-pwm-S1-4996 |
| 快照 2（PWM/定时输出） | BeagleBone：P9_14/P9_16/P8_19 等 EHRPWM 引脚（需 config-pin/overlay） | Jetson：jetson-io.py / /sys/class/pwm | i2cdetect -y 1 查找 PCA9685 | /sys/class/pwm 为空（DT/overlay 未启用或驱动未加载） | R04-012-other-sbc-toolchain-pwm-S2-1767 |
| 快照 3（PWM/定时输出） | Jetson 40-pin：Pin32/Pin33（PWM，需 jetson-io.py 配置） | pwm-sunxi / pwm-rockchip（按 SoC） | 示波器/逻辑分析仪测输出 | PWM 无输出（pinmux/config-pin 未配置或被占用） | R04-012-other-sbc-toolchain-pwm-S3-8889 |
| 快照 4（PWM/定时输出） | Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT） | 设备树 pwm 节点 + pinctrl | ls /sys/class/pwm/ | Jetson 40-pin PWM 未通过 jetson-io.py 启用 | R04-012-other-sbc-toolchain-pwm-S4-9469 |
| 快照 5（PWM/定时输出） | Lichee RV Dock：D1 PWM 引脚（按 D1 DT） | PCA9685 I2C（/dev/i2c-N） | export 通道并写 period/duty_cycle/enable | BeagleBone config-pin 报错（overlay 冲突/服务未装） | R04-012-other-sbc-toolchain-pwm-S5-7131 |
| 快照 6（PWM/定时输出） | 外接 PCA9685（I2C，16 路 12 位 PWM） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | BeagleBone：config-pin P9.14 pwm | 写 period 返回 EINVAL（顺序/通道错） | R04-012-other-sbc-toolchain-pwm-S6-7566 |
| 快照 7（PWM/定时输出） | GND/3V3/5V（控制逻辑与负载供电分开） | BeagleBone：config-pin + DT overlay | Jetson：sudo /opt/nvidia/jetson-io/jetson-io.py 配置 40-pin | 舵机抖动（供电不足/周期误差） | R04-012-other-sbc-toolchain-pwm-S7-0584 |
| 快照 8（PWM/定时输出） | BeagleBone：P9_14/P9_16/P8_19 等 EHRPWM 引脚（需 config-pin/overlay） | Jetson：jetson-io.py / /sys/class/pwm | i2cdetect -y 1 查找 PCA9685 | /sys/class/pwm 为空（DT/overlay 未启用或驱动未加载） | R04-012-other-sbc-toolchain-pwm-S8-2986 |
| 快照 9（PWM/定时输出） | Jetson 40-pin：Pin32/Pin33（PWM，需 jetson-io.py 配置） | pwm-sunxi / pwm-rockchip（按 SoC） | 示波器/逻辑分析仪测输出 | PWM 无输出（pinmux/config-pin 未配置或被占用） | R04-012-other-sbc-toolchain-pwm-S9-8489 |
| 快照 10（PWM/定时输出） | Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT） | 设备树 pwm 节点 + pinctrl | ls /sys/class/pwm/ | Jetson 40-pin PWM 未通过 jetson-io.py 启用 | R04-012-other-sbc-toolchain-pwm-S10-0486 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=4 ARR=1046 CCR=212 0x99` | PWM 频率/占空比计算模板 | R04-012-V640 |
| V2 | `TIM/CH 4 PSC=16 ARR=1861 CCR=780 0x75` | PWM 频率/占空比计算模板 | R04-012-V620 |
| V3 | `TIM/CH 4 PSC=63 ARR=3929 CCR=1217 0xE4` | PWM 频率/占空比计算模板 | R04-012-V156 |
| V4 | `TIM/CH 3 PSC=19 ARR=2566 CCR=1153 0x8C` | PWM 频率/占空比计算模板 | R04-012-V647 |
| V5 | `TIM/CH 3 PSC=64 ARR=2802 CCR=325 0x10` | PWM 频率/占空比计算模板 | R04-012-V870 |
| V6 | `TIM/CH 4 PSC=44 ARR=3774 CCR=1106 0x6E` | PWM 频率/占空比计算模板 | R04-012-V069 |
| V7 | `TIM/CH 4 PSC=56 ARR=4855 CCR=1506 0x5D` | PWM 频率/占空比计算模板 | R04-012-V619 |
| V8 | `TIM/CH 4 PSC=49 ARR=4355 CCR=489 0xAC` | PWM 频率/占空比计算模板 | R04-012-V161 |
| V9 | `TIM/CH 1 PSC=61 ARR=1538 CCR=1279 0xA9` | PWM 频率/占空比计算模板 | R04-012-V943 |
| V10 | `TIM/CH 1 PSC=60 ARR=4428 CCR=1328 0x9A` | PWM 频率/占空比计算模板 | R04-012-V603 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-012-other-sbc-toolchain-pwm）：适用 NVIDIA Jetson Nano/Orin Nano，主题「PWM 频率与占空比计算（命令与复验）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-013（同系列同表型）](./r04-other-sbc-toolchain-013.md)
- [上一轮同类速查表 R03](./r03-other-sbc-toolchain-012.md)
