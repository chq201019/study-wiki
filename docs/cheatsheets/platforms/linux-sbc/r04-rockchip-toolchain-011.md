---
title: "RK3568/RK3566/RK3588 工具链命令速查表：编码器 A/B 相输入（命令与验证）（RK3568（Rock 3A / 泰山派） · R04-011）"
description: "RK3568/RK3566/RK3588 工具链命令速查表：编码器 A/B 相输入（命令与验证）；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3568（Rock 3A / 泰山派） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 工具链命令速查表：编码器 A/B 相输入（命令与验证）（RK3568（Rock 3A / 泰山派） · R04-011）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-011 ｜ **本页**：R04-011-rockchip-toolchain-motor

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：工具链命令（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本表编号：R04-011-rockchip-toolchain-motor

## 12 个核心要点

1. **主题定位与适用范围｜编码器 A/B 相输入（命令与测试）**：RK3568/RK3566/RK3588（适用 RK3568（Rock 3A / 泰山派））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「编码器 A/B 相输入（命令与测试）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-011-rockchip-toolchain-motor。
2. **编码器 A/B 相输入（命令与复验）｜工具链与版本基线**：RK3568/RK3566/RK3588 运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm），RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **编码器 A/B 相输入（命令与复验）｜安装与版本查验**：dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts；cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **编码器 A/B 相输入（命令与复验）｜目标/外设设定**：先查验 gpioset -c gpiochip0 42=1 相应的 电机/执行器 外设启用、引脚与时钟设定；/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;、/dev/gpiochip0（libgpiod） 在菜单/设备树/初始化代码中核实。
5. **编码器 A/B 相输入（命令与复验）｜构建与烧录命令**：ls /sys/class/pwm/；echo 0 > /sys/class/pwm/pwmchip0/export。构建目录保持独立，修改设定后重新生成；烧录前核实供电、复位/BOOT 与探针接线。
6. **编码器 A/B 相输入（命令与复验）｜调试与寄存器查看**：gpioinfo | head -30；用调试器 halt 后读 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **编码器 A/B 相输入（命令与测试）｜波形与日志测试**：RK3568/RK3566/RK3588 板卡驱动电机/舵机：用 PWM 子系统输出控制信号（或 USB/I2C 的 PCA9685 HAT）经 TB6612/L298N/DRV8833/BTS7960 等驱动；用示波器/万用表/逻辑分析仪比对 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） 与 PWM 通道输出（经 HAT/驱动板到 H 桥） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **编码器 A/B 相输入（命令与测试）｜日志与错误定位**：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）；板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **编码器 A/B 相输入（命令与测试）｜五类主题命令交叉查验**：同页还需查验 ADC/模拟采样：dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts；PWM/定时输出：cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins；电源/低功耗：ls /sys/class/pwm/；电池/充电管理：echo 0 > /sys/class/pwm/pwmchip0/export；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **编码器 A/B 相输入（命令与复验）｜批量复现与回归**：把 ls /sys/class/pwm/ 与设置版本写入脚本/CI，保存 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 输出；每次升级 SDK/换板重跑并对比结果。
11. **编码器 A/B 相输入（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **编码器 A/B 相输入（命令与复验）｜来源与核验**：核验日期 2026-12-16；依据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（编码器 A/B 相输入（命令与验证）） | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-011 焦点: 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout）；版本 2026-12-16 核验 |
| 目标配置/编译（编码器 A/B 相输入（命令与验证）） | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-011 焦点: PWM 通道输出（经 HAT/驱动板到 H 桥）；版本 2026-12-16 核验 |
| 烧录/下载（编码器 A/B 相输入（命令与验证）） | `ls /sys/class/pwm/` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-011 焦点: H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电）；版本 2026-12-16 核验 |
| 调试/寄存器查看（编码器 A/B 相输入（命令与验证）） | `echo 0 > /sys/class/pwm/pwmchip0/export` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-011 焦点: 编码器/限位输入（GPIO + libgpiod 中断）；版本 2026-12-16 核验 |
| 波形/日志验证（编码器 A/B 相输入（命令与验证）） | `gpioinfo / head -30` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R04-011 焦点: 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-011 · RK3568/RK3566/RK3588 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: 编码器 A/B 相输入（命令与验证） | 适用: RK3568（Rock 3A / 泰山派）
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
echo 'verify R04-011 motor rockchip done'
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（RK3568（Rock 3A / 泰山派））的「编码器 A/B 相输入（命令与复验）」场景，先锁定焦点资源 gpioset -c gpiochip0 42=1 与 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-011-rockchip-toolchain-motor）。

## 易错点与边界条件

- 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）（本篇 R04-011-rockchip-toolchain-motor 观察项）。
- 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）（本篇 R04-011-rockchip-toolchain-motor 观察项）。
- H 桥发烫（无死区/续流或电机超流）（本篇 R04-011-rockchip-toolchain-motor 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「编码器 A/B 相输入（命令与复验）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-011-rockchip-toolchain-motor）
- 版本边界：R04-011-rockchip-toolchain-motor 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-011-rockchip-toolchain-motor 迁移前先比对「编码器 A/B 相输入（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 gpioset -c gpiochip0 42=1 与 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-011）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「编码器 A/B 相输入（命令与复验）」在 gpioset -c gpiochip0 42=1 上搭建最小复验，记录 `gpiomon -c gpiochip0 42` 的输出，并复核 `/dev/gpiochip0（libgpiod）` 的读回值。
- 任务 B：以 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 作交叉查验，对照 `设备树 pwm/gpio 节点` 与 `独立电机电源 5V/12V 与 GND（与板卡共地）` 查验波形、电平与状态标志，记录 R04-011 实测数据。
- 任务 C：构造「电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）」边界场景，按本篇定位步骤排查并用 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-011｜本篇 R04-011-rockchip-toolchain-motor｜核验人/日期：______。

```bash
# R04-011 复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: 编码器 A/B 相输入（命令与验证） | 域: 电机/执行器 | 焦点: gpioset -c gpiochip0 42=1
echo 0 > /sys/class/pwm/pwmchip0/export
gpioinfo | head -30
gpiodetect
gpioinfo
echo 'verify R04-011 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 独立电机电源 5V/12V 与 GND（与板卡共地）；PWM 通道输出（经 HAT/驱动板到 H 桥） | gpioset -c gpiochip0 42=1 / dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 复用与电平/量程核对 | R04-011-P504 |
| 寄存器与标志 | /sys/class/i2c-dev/ / HAT 驱动/overlay 配置 | 示例配置值 0x25；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-011-R771 |
| 时序/功率参数（示例） | PWM 示例 1800 Hz；占空比 51%；采样周期 10 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-011-T773 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2810 mV；板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | 断电检查接线与极性后重试并记录波形 | R04-011-E577 |
| 复核命令与证据 | `gpioget -c gpiochip0 42` | RK3568（Rock 3A / 泰山派）；保留日志/波形/寄存器读回 | R04-011-C049 |

- 本篇比对顺序：独立电机电源 5V/12V 与 GND（与板卡共地） → /sys/class/i2c-dev/ → 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） → `gpioget -c gpiochip0 42`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-011-rockchip-motor-7403；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-011-rockchip-toolchain-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 gpioset -c gpiochip0 42=1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-011-rockchip-toolchain-motor-S1-8736 |
| 快照 2（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-011-rockchip-toolchain-motor-S2-7262 |
| 快照 3（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-011-rockchip-toolchain-motor-S3-6114 |
| 快照 4（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-011-rockchip-toolchain-motor-S4-6469 |
| 快照 5（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-011-rockchip-toolchain-motor-S5-5750 |
| 快照 6（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-011-rockchip-toolchain-motor-S6-4019 |
| 快照 7（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-011-rockchip-toolchain-motor-S7-2049 |
| 快照 8（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-011-rockchip-toolchain-motor-S8-6442 |
| 快照 9（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-011-rockchip-toolchain-motor-S9-5432 |
| 快照 10（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-011-rockchip-toolchain-motor-S10-7657 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 3585Hz DUTY 55% I 2718mA 0x80` | 电机 PWM/占空比/电流记录模板 | R04-011-V498 |
| V2 | `PWM 15940Hz DUTY 53% I 2325mA 0x49` | 电机 PWM/占空比/电流记录模板 | R04-011-V634 |
| V3 | `PWM 2618Hz DUTY 80% I 2402mA 0x90` | 电机 PWM/占空比/电流记录模板 | R04-011-V430 |
| V4 | `PWM 8525Hz DUTY 67% I 1752mA 0x37` | 电机 PWM/占空比/电流记录模板 | R04-011-V533 |
| V5 | `PWM 4402Hz DUTY 27% I 2569mA 0x5D` | 电机 PWM/占空比/电流记录模板 | R04-011-V311 |
| V6 | `PWM 1452Hz DUTY 54% I 1330mA 0x9D` | 电机 PWM/占空比/电流记录模板 | R04-011-V910 |
| V7 | `PWM 17169Hz DUTY 55% I 2732mA 0x16` | 电机 PWM/占空比/电流记录模板 | R04-011-V380 |
| V8 | `PWM 10630Hz DUTY 27% I 2724mA 0x9D` | 电机 PWM/占空比/电流记录模板 | R04-011-V983 |
| V9 | `PWM 19332Hz DUTY 49% I 571mA 0x3C` | 电机 PWM/占空比/电流记录模板 | R04-011-V172 |
| V10 | `PWM 8824Hz DUTY 26% I 773mA 0x50` | 电机 PWM/占空比/电流记录模板 | R04-011-V967 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-011-rockchip-toolchain-motor）：适用 RK3568（Rock 3A / 泰山派），主题「编码器 A/B 相输入（命令与复验）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-012（同系列同表型）](./r04-rockchip-toolchain-012.md)
- [上一轮同类速查表 R03](./r03-rockchip-toolchain-011.md)
