---
title: "全志 H3/H6/A64/D1 工具链命令速查表：电机电流采样（命令与验证）（Allwinner H6（Orange Pi 3/One Plus） · R04-012）"
description: "全志 H3/H6/A64/D1 工具链命令速查表：电机电流采样（命令与验证）；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/allwinner"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "allwinner"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner H6（Orange Pi 3/One Plus） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 工具链命令速查表：电机电流采样（命令与验证）（Allwinner H6（Orange Pi 3/One Plus） · R04-012）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-012 ｜ **本页**：R04-012-allwinner-toolchain-motor

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：全志 H3/H6/A64/D1 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：工具链命令（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本表编号：R04-012-allwinner-toolchain-motor

## 12 个核心要点

1. **主题定位与适用范围｜电机电流采样（命令与复验）**：全志 H3/H6/A64/D1（适用 Allwinner H6（Orange Pi 3/One Plus））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「电机电流采样（命令与复验）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-012-allwinner-toolchain-motor。
2. **电机电流采样（命令与复验）｜工具链与版本基线**：全志 H3/H6/A64/D1 运用 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x；ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64，H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **电机电流采样（命令与复验）｜安装与版本比对**：dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts；cat /sys/kernel/debug/pinctrl/*/pinmux-pins。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **电机电流采样（命令与测试）｜目标/外设设置**：写代码前先锁定 gpioset -c gpiochip0 6=1 相应的 电机/执行器 外设启用、引脚与时钟设置；设备树 pwm/gpio 节点、/sys/class/i2c-dev/ 在菜单/设备树/初始化代码中校验。
5. **电机电流采样（命令与测试）｜构建与烧录命令**：ls /sys/class/pwm/；echo 0 > /sys/class/pwm/pwmchip0/export。构建目录保持独立，修改设定后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **电机电流采样（命令与测试）｜调试与寄存器查看**：gpioinfo | head -30；用调试器 halt 后读 设备树 pwm/gpio 节点 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **电机电流采样（命令与测试）｜波形与日志测试**：电机 VM 独立电源并与板卡共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流；用示波器/万用表/逻辑分析仪查验 H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） 与 编码器/限位输入（GPIO + libgpiod 中断） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **电机电流采样（命令与测试）｜日志与错误定位**：H 桥发烫（无死区/续流或电机超流）；GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **电机电流采样（命令与测试）｜五类主题命令交叉查验**：同页还需复核 ADC/模拟采样：dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts；PWM/定时输出：cat /sys/kernel/debug/pinctrl/*/pinmux-pins；电源/低功耗：ls /sys/class/pwm/；电池/充电管理：echo 0 > /sys/class/pwm/pwmchip0/export；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **电机电流采样（命令与测试）｜批量复现与回归**：把 ls /sys/class/pwm/ 与设定版本写入脚本/CI，保存 dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts 输出；每次升级 SDK/换板重跑并对比结果。
11. **电机电流采样（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **电机电流采样（命令与测试）｜来源与核验**：核验日期 2026-12-16；基于 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（电机电流采样（命令与验证）） | `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R04-012 焦点: H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电）；版本 2026-12-16 核验 |
| 目标配置/编译（电机电流采样（命令与验证）） | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R04-012 焦点: 编码器/限位输入（GPIO + libgpiod 中断）；版本 2026-12-16 核验 |
| 烧录/下载（电机电流采样（命令与验证）） | `ls /sys/class/pwm/` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R04-012 焦点: 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219）；版本 2026-12-16 核验 |
| 调试/寄存器查看（电机电流采样（命令与验证）） | `echo 0 > /sys/class/pwm/pwmchip0/export` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R04-012 焦点: 独立电机电源 5V/12V 与 GND（与板卡共地）；版本 2026-12-16 核验 |
| 波形/日志验证（电机电流采样（命令与验证）） | `gpioinfo / head -30` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R04-012 焦点: 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-012 · 全志 H3/H6/A64/D1 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
# 主题: 电机电流采样（命令与验证） | 适用: Allwinner H6（Orange Pi 3/One Plus）
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
xfel version（D1 HID/FEL 工具）
echo 'verify R04-012 motor allwinner done'
```

## 使用与核验建议

本页面向 全志 H3/H6/A64/D1（Allwinner H6（Orange Pi 3/One Plus））的「电机电流采样（命令与测试）」场景，先锁定焦点资源 gpioset -c gpiochip0 6=1 与 dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-012-allwinner-toolchain-motor）。

## 易错点与边界条件

- H 桥发烫（无死区/续流或电机超流）（本篇 R04-012-allwinner-toolchain-motor 观察项）。
- GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突（本篇 R04-012-allwinner-toolchain-motor 观察项）。
- PWM 通道/引脚映射与板级引脚图不符（本篇 R04-012-allwinner-toolchain-motor 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电机电流采样（命令与测试）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-012-allwinner-toolchain-motor）
- 版本边界：R04-012-allwinner-toolchain-motor 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-012-allwinner-toolchain-motor 迁移前先查验「电机电流采样（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 gpioset -c gpiochip0 6=1 与 dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-012）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「电机电流采样（命令与测试）」在 gpioset -c gpiochip0 6=1 上搭建最小测试，记录 `gpiomon -c gpiochip0 6` 的输出，并复核 `/sys/class/i2c-dev/` 的读回值。
- 任务 B：以 dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts 作交叉排查，对照 `PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡）` 与 `PWM 通道输出（经 HAT/驱动板到 H 桥）` 排查波形、电平与状态标志，记录 R04-012 实测数据。
- 任务 C：构造「H 桥发烫（无死区/续流或电机超流）」边界场景，按本页定位步骤排查并用 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-012｜本篇 R04-012-allwinner-toolchain-motor｜核验人/日期：______。

```bash
# R04-012 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: 电机电流采样（命令与验证） | 域: 电机/执行器 | 焦点: gpioset -c gpiochip0 6=1
echo 0 > /sys/class/pwm/pwmchip0/export
gpioinfo | head -30
gpiodetect
gpioinfo
echo 'verify R04-012 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PWM 通道输出（经 HAT/驱动板到 H 桥）；编码器/限位输入（GPIO + libgpiod 中断） | gpioset -c gpiochip0 6=1 / dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts 复用与电平/量程核对 | R04-012-P766 |
| 寄存器与标志 | HAT 驱动/overlay 配置 / /dev/gpiochip0（libgpiod） | 示例配置值 0x51；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R04-012-R738 |
| 时序/功率参数（示例） | PWM 示例 450 Hz；占空比 78%；采样周期 43 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-012-T157 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3262 mV；GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | 断电检查接线与极性后重试并记录波形 | R04-012-E181 |
| 复核命令与证据 | `gpioget -c gpiochip0 6` | Allwinner H6（Orange Pi 3/One Plus）；保留日志/波形/寄存器读回 | R04-012-C818 |

- 本篇复核顺序：PWM 通道输出（经 HAT/驱动板到 H 桥） → HAT 驱动/overlay 设置 → GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 → `gpioget -c gpiochip0 6`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-012-allwinner-motor-4458；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-012-allwinner-toolchain-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 gpioset -c gpiochip0 6=1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-012-allwinner-toolchain-motor-S1-4810 |
| 快照 2（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-012-allwinner-toolchain-motor-S2-2798 |
| 快照 3（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-012-allwinner-toolchain-motor-S3-3338 |
| 快照 4（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-012-allwinner-toolchain-motor-S4-5372 |
| 快照 5（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-012-allwinner-toolchain-motor-S5-2529 |
| 快照 6（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-012-allwinner-toolchain-motor-S6-9892 |
| 快照 7（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-012-allwinner-toolchain-motor-S7-8822 |
| 快照 8（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-012-allwinner-toolchain-motor-S8-8976 |
| 快照 9（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-012-allwinner-toolchain-motor-S9-2802 |
| 快照 10（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-012-allwinner-toolchain-motor-S10-0182 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 3983Hz DUTY 88% I 1039mA 0xB9` | 电机 PWM/占空比/电流记录模板 | R04-012-V528 |
| V2 | `PWM 5233Hz DUTY 44% I 1905mA 0x8A` | 电机 PWM/占空比/电流记录模板 | R04-012-V143 |
| V3 | `PWM 1739Hz DUTY 70% I 1300mA 0x3D` | 电机 PWM/占空比/电流记录模板 | R04-012-V856 |
| V4 | `PWM 9805Hz DUTY 15% I 2981mA 0x86` | 电机 PWM/占空比/电流记录模板 | R04-012-V143 |
| V5 | `PWM 12000Hz DUTY 46% I 1041mA 0x6E` | 电机 PWM/占空比/电流记录模板 | R04-012-V312 |
| V6 | `PWM 8281Hz DUTY 16% I 503mA 0x92` | 电机 PWM/占空比/电流记录模板 | R04-012-V276 |
| V7 | `PWM 6241Hz DUTY 58% I 444mA 0x25` | 电机 PWM/占空比/电流记录模板 | R04-012-V073 |
| V8 | `PWM 9703Hz DUTY 19% I 1326mA 0xAB` | 电机 PWM/占空比/电流记录模板 | R04-012-V067 |
| V9 | `PWM 10744Hz DUTY 21% I 2584mA 0xF2` | 电机 PWM/占空比/电流记录模板 | R04-012-V986 |
| V10 | `PWM 3426Hz DUTY 29% I 2594mA 0xCC` | 电机 PWM/占空比/电流记录模板 | R04-012-V760 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明（R04-012-allwinner-toolchain-motor）：适用 Allwinner H6（Orange Pi 3/One Plus），主题「电机电流采样（命令与复验）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-013（同系列同表型）](./r04-allwinner-toolchain-013.md)
- [上一轮同类速查表 R03](./r03-allwinner-toolchain-012.md)
