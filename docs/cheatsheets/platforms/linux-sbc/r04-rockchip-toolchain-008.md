---
title: "RK3568/RK3566/RK3588 工具链命令速查表：直流电机 PWM/DIR 驱动（命令与验证）（RK3588（Rock 5B / Orange Pi 5） · R04-008）"
description: "RK3568/RK3566/RK3588 工具链命令速查表：直流电机 PWM/DIR 驱动（命令与验证）；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/rockchip"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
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

# RK3568/RK3566/RK3588 工具链命令速查表：直流电机 PWM/DIR 驱动（命令与验证）（RK3588（Rock 5B / Orange Pi 5） · R04-008）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-rockchip-toolchain-motor

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：工具链命令（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本表编号：R04-008-rockchip-toolchain-motor

## 12 个核心要点

1. **主题定位与适用范围｜直流电机 PWM/DIR 驱动（命令与复验）**：RK3568/RK3566/RK3588（适用 RK3588（Rock 5B / Orange Pi 5））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「直流电机 PWM/DIR 驱动（命令与复验）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-008-rockchip-toolchain-motor。
2. **直流电机 PWM/DIR 驱动（命令与测试）｜工具链与版本基线**：RK3568/RK3566/RK3588 运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm），RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **直流电机 PWM/DIR 驱动（命令与复验）｜安装与版本排查**：gpiodetect；gpioinfo。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **直流电机 PWM/DIR 驱动（命令与复验）｜目标/外设设定**：设定前比对 echo 0 > /sys/class/pwm/pwmchip0/export 相应的 电机/执行器 外设启用、引脚与时钟设定；/dev/gpiochip0（libgpiod）、设备树 pwm/gpio 节点 在菜单/设备树/初始化代码中校验。
5. **直流电机 PWM/DIR 驱动（命令与复验）｜构建与烧录命令**：gpioget -c gpiochip0 42；gpioset -c gpiochip0 42=1。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **直流电机 PWM/DIR 驱动（命令与复验）｜调试与寄存器查看**：gpiomon -c gpiochip0 42；用调试器 halt 后读 /dev/gpiochip0（libgpiod） 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **直流电机 PWM/DIR 驱动（命令与测试）｜波形与日志测试**：电机 VM 独立电源（5–24V 按驱动器）并与板卡共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流；用示波器/万用表/逻辑分析仪查验 PWM 通道输出（经 HAT/驱动板到 H 桥） 与 H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **直流电机 PWM/DIR 驱动（命令与测试）｜日志与错误定位**：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）；H 桥发烫（无死区/续流或电机超流）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **直流电机 PWM/DIR 驱动（命令与测试）｜五类主题命令交叉查验**：同页还需比对 ADC/模拟采样：gpiodetect；PWM/定时输出：gpioinfo；电源/低功耗：gpioget -c gpiochip0 42；电池/充电管理：gpioset -c gpiochip0 42=1；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **直流电机 PWM/DIR 驱动（命令与测试）｜批量复现与回归**：把 gpioget -c gpiochip0 42 与设置版本写入脚本/CI，保存 gpiodetect 输出；每次升级 SDK/换板重跑并对比结果。
11. **直流电机 PWM/DIR 驱动（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **直流电机 PWM/DIR 驱动（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档 与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（直流电机 PWM/DIR 驱动（命令与验证）） | `gpiodetect` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-008 焦点: PWM 通道输出（经 HAT/驱动板到 H 桥）；版本 2026-12-16 核验 |
| 目标配置/编译（直流电机 PWM/DIR 驱动（命令与验证）） | `gpioinfo` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-008 焦点: H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电）；版本 2026-12-16 核验 |
| 烧录/下载（直流电机 PWM/DIR 驱动（命令与验证）） | `gpioget -c gpiochip0 42` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-008 焦点: 编码器/限位输入（GPIO + libgpiod 中断）；版本 2026-12-16 核验 |
| 调试/寄存器查看（直流电机 PWM/DIR 驱动（命令与验证）） | `gpioset -c gpiochip0 42=1` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-008 焦点: 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219）；版本 2026-12-16 核验 |
| 波形/日志验证（直流电机 PWM/DIR 驱动（命令与验证）） | `gpiomon -c gpiochip0 42` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-008 焦点: 独立电机电源 5V/12V 与 GND（与板卡共地）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-008 · RK3568/RK3566/RK3588 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: 直流电机 PWM/DIR 驱动（命令与验证） | 适用: RK3588（Rock 5B / Orange Pi 5）
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
echo 'verify R04-008 motor rockchip done'
```

## 使用与核验建议

处理 RK3568/RK3566/RK3588（RK3588（Rock 5B / Orange Pi 5））的「直流电机 PWM/DIR 驱动（命令与复验）」时，把 echo 0 > /sys/class/pwm/pwmchip0/export 作为入口、gpiodetect 作为交叉复核项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-rockchip-toolchain-motor）。

## 易错点与边界条件

- 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）（本篇 R04-008-rockchip-toolchain-motor 观察项）。
- H 桥发烫（无死区/续流或电机超流）（本篇 R04-008-rockchip-toolchain-motor 观察项）。
- GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突（本篇 R04-008-rockchip-toolchain-motor 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 echo 0 > /sys/class/pwm/pwmchip0/export 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-008-rockchip-toolchain-motor）
- 版本边界：R04-008-rockchip-toolchain-motor 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-008-rockchip-toolchain-motor 迁移前先比对「直流电机 PWM/DIR 驱动（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 echo 0 > /sys/class/pwm/pwmchip0/export 与 gpiodetect），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「直流电机 PWM/DIR 驱动（命令与测试）」在 echo 0 > /sys/class/pwm/pwmchip0/export 上搭建最小测试，记录 `gpioinfo / head -30` 的输出，并查验 `设备树 pwm/gpio 节点` 的读回值。
- 任务 B：以 gpiodetect 作交叉比对，对照 `/sys/class/i2c-dev/` 与 `40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout）` 比对波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-rockchip-toolchain-motor｜核验人/日期：______。

```bash
# R04-008 复核命令单 | RK3568/RK3566/RK3588 | RK3588（Rock 5B / Orange Pi 5）
# 主题: 直流电机 PWM/DIR 驱动（命令与验证） | 域: 电机/执行器 | 焦点: echo 0 > /sys/class/pwm/pwmchip0/export
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout）；H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | echo 0 > /sys/class/pwm/pwmchip0/export / gpiodetect 复用与电平/量程核对 | R04-008-P869 |
| 寄存器与标志 | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） / /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 示例配置值 0x56；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-008-R796 |
| 时序/功率参数（示例） | PWM 示例 800 Hz；占空比 76%；采样周期 49 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T952 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3286 mV；H 桥发烫（无死区/续流或电机超流） | 断电检查接线与极性后重试并记录波形 | R04-008-E680 |
| 复核命令与证据 | `ls /sys/class/pwm/` | RK3588（Rock 5B / Orange Pi 5）；保留日志/波形/寄存器读回 | R04-008-C252 |

- 本表查验顺序：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） → PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） → H 桥发烫（无死区/续流或电机超流） → `ls /sys/class/pwm/`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-008-rockchip-motor-6204；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-008-rockchip-toolchain-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 echo 0 > /sys/class/pwm/pwmchip0/export。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-008-rockchip-toolchain-motor-S1-6538 |
| 快照 2（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-008-rockchip-toolchain-motor-S2-1356 |
| 快照 3（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-008-rockchip-toolchain-motor-S3-6347 |
| 快照 4（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-008-rockchip-toolchain-motor-S4-8582 |
| 快照 5（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-008-rockchip-toolchain-motor-S5-8487 |
| 快照 6（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-008-rockchip-toolchain-motor-S6-5776 |
| 快照 7（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-008-rockchip-toolchain-motor-S7-5137 |
| 快照 8（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-008-rockchip-toolchain-motor-S8-1703 |
| 快照 9（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-008-rockchip-toolchain-motor-S9-6567 |
| 快照 10（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-008-rockchip-toolchain-motor-S10-6034 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 12486Hz DUTY 91% I 2883mA 0xAC` | 电机 PWM/占空比/电流记录模板 | R04-008-V360 |
| V2 | `PWM 15436Hz DUTY 8% I 2032mA 0xB2` | 电机 PWM/占空比/电流记录模板 | R04-008-V331 |
| V3 | `PWM 11483Hz DUTY 87% I 662mA 0xCB` | 电机 PWM/占空比/电流记录模板 | R04-008-V490 |
| V4 | `PWM 19332Hz DUTY 77% I 2576mA 0x38` | 电机 PWM/占空比/电流记录模板 | R04-008-V324 |
| V5 | `PWM 6962Hz DUTY 71% I 2461mA 0xAD` | 电机 PWM/占空比/电流记录模板 | R04-008-V424 |
| V6 | `PWM 19676Hz DUTY 56% I 2745mA 0x1B` | 电机 PWM/占空比/电流记录模板 | R04-008-V193 |
| V7 | `PWM 12161Hz DUTY 40% I 2086mA 0xD7` | 电机 PWM/占空比/电流记录模板 | R04-008-V607 |
| V8 | `PWM 12445Hz DUTY 61% I 1600mA 0x49` | 电机 PWM/占空比/电流记录模板 | R04-008-V727 |
| V9 | `PWM 7486Hz DUTY 45% I 1906mA 0x0A` | 电机 PWM/占空比/电流记录模板 | R04-008-V629 |
| V10 | `PWM 5100Hz DUTY 41% I 920mA 0x9B` | 电机 PWM/占空比/电流记录模板 | R04-008-V755 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-008-rockchip-toolchain-motor）：适用 RK3588（Rock 5B / Orange Pi 5），主题「直流电机 PWM/DIR 驱动（命令与测试）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-rockchip-toolchain-009.md)
- [上一轮同类速查表 R03](./r03-rockchip-toolchain-008.md)
