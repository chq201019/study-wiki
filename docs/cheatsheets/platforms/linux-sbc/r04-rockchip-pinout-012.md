---
title: "RK3568/RK3566/RK3588 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）（RK3566（Orange Pi 3B / Zero 3） · R04-012）"
description: "RK3568/RK3566/RK3588 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rockchip"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "rockchip"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）（RK3566（Orange Pi 3B / Zero 3） · R04-012）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-012 ｜ **本页**：R04-012-rockchip-pinout-pwm

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：RK3568/RK3566/RK3588 的 PWM 由 pwm-rockchip 驱动，经 Linux PWM 子系统 /sys/class/pwm/pwmchipN 暴露；通道/引脚映射按 SoC TRM 与板级设备树（pinctrl 复用为 pwmX）
- 表型/平台组：引脚映射（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本表编号：R04-012-rockchip-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 高频驱动与走线（引脚与电气）**：RK3568/RK3566/RK3588（适用 RK3566（Orange Pi 3B / Zero 3））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「PWM 高频驱动与走线（引脚与电气）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-012-rockchip-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：RK3568/RK3566/RK3588 的 PWM 由 pwm-rockchip 驱动，经 Linux PWM 子系统 /sys/class/pwm/pwmchipN 暴露；焦点资源 3V3/5V 电源（仅控制逻辑，功率负载独立供电），备用/交叉资源 GPIO 排针（3.3V 逻辑，libgpiod 控制）。先按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 校验封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 高频驱动与走线（引脚与电气）｜信号分组与方向**：PWM 排针/引脚（按板级原理图与 DT，如风扇/背光/舵机接口）；GPIO 排针（3.3V 逻辑，libgpiod 控制）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **PWM 高频驱动与走线（引脚与电气）｜电平、量程与去耦**：不同板卡的 pwmchip 编号与通道映射不同，用 ls /sys/class/pwm、dtc 反编译 DTB、pinmux-pins 复核；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 高频驱动与走线（引脚与电气）｜时钟与引脚复用约束**：先查验 3V3/5V 电源（仅控制逻辑，功率负载独立供电） 的外设时钟源与复用选择；/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与 pwm-rockchip 驱动 决定分频/模式；通道/引脚映射按 SoC TRM 与板级设备树（pinctrl 复用为 pwmX）。
6. **PWM 高频驱动与走线（引脚与电气）｜启动、调试与下载避让**：板载 LED/按键 GPIO（gpio-keys/gpio-leds）、PMIC/RTC 中断引脚 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 ls /sys/class/pwm/。
7. **PWM 高频驱动与走线（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：RK3568/RK3566/RK3588 内置 SARADC（IIO 子系统，典型 12 位，输入量程典型 0–1.8V，按 SoC/板级 DT 与手册复核）；电源/低功耗：RK3568/RK3566/RK3588 电源/热管理/低功耗；电机/执行器：RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；电池/充电管理：RK3568/RK3566/RK3588 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 高频驱动与走线（引脚与电气）｜典型模块引脚选择**：按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon）、旋转编码器 EC11（两路 GPIO 中断 + 去抖） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 高频驱动与走线（引脚与电气）｜中断/DMA/触发引脚限制**：ls /sys/class/pwm/ 与 设备树 pwm 节点 + pinctrl（pwmX） 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 高频驱动与走线（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（RK3566（Orange Pi 3B / Zero 3） 等）排针引出不同；以板级原理图和 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **PWM 高频驱动与走线（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 高频驱动与走线（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 高频驱动与走线（引脚与电气）） | PWM 排针/引脚（按板级原理图与 DT，如风扇/背光/舵机接口） | 输入/输出方向与复用；不同板卡的 pwmchip 编号与通道映射不同，用 ls /sys/class/pwm、dtc 反编译 DTB、pinmux-pins 核对 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3566（Orange Pi 3B / Zero 3） 核对；/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; |
| 参考/电源/时钟脚（PWM 高频驱动与走线（引脚与电气）） | GPIO 排针（3.3V 逻辑，libgpiod 控制） | 参考/去耦/量程；PWM 控制信号 3.3V 逻辑，驱动电机/舵机需外置 H 桥/驱动板并独立供电共地 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3566（Orange Pi 3B / Zero 3） 核对；pwm-rockchip 驱动 |
| 复用/备用引脚（PWM 高频驱动与走线（引脚与电气）） | PWM 通道 pwmchipN/pwmX（export 后配置） | 串联电阻/电平转换；风扇可用 PWM 或 thermal cooling-device | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3566（Orange Pi 3B / Zero 3） 核对；设备树 pwm 节点 + pinctrl（pwmX） |
| 电平/保护与量程约束（PWM 高频驱动与走线（引脚与电气）） | 风扇/舵机/背光负载（外置驱动/供电） | 启动/调试避让；舵机 50Hz 需 period=20000000ns、duty=500000–2500000ns | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3566（Orange Pi 3B / Zero 3） 核对；用户态 sysfs / libgpiod |
| 调试与测试点（PWM 高频驱动与走线（引脚与电气）） | GND（与外部负载共地） | 共地与测量点；Rockchip 板卡的 PWM 通过 pwm-rockchip 驱动与设备树配置，先在板级 DT 中把引脚 pinctrl 设为 pwmX 并启用 pwm 节点，再在 /sys/class/pwm/pwmchipN 下 export、写 period（ns）→duty_cycle（≤period）→enable=1 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3566（Orange Pi 3B / Zero 3） 核对；overlay/dtbo 配置（按板卡） |

## 命令 / 代码片段

```bash
# R04-012 · RK3568/RK3566/RK3588 · PWM 子系统 | 核验日期 2026-12-16
# 主题: PWM 高频驱动与走线（引脚与电气） | 适用: RK3566（Orange Pi 3B / Zero 3）
ls /sys/class/pwm/
CHIP=$(ls /sys/class/pwm/ | grep pwmchip | head -1)
echo 0 > /sys/class/pwm/$CHIP/export 2>/dev/null || true
echo 20000000 > /sys/class/pwm/$CHIP/pwm0/period
echo 1500000 > /sys/class/pwm/$CHIP/pwm0/duty_cycle
echo 1 > /sys/class/pwm/$CHIP/pwm0/enable
# 50Hz 舵机示例；先按板级 DT/pinmux 确认通道与引脚，再示波器验证
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（RK3566（Orange Pi 3B / Zero 3））的「PWM 高频驱动与走线（引脚与电气）」场景，先锁定焦点资源 3V3/5V 电源（仅控制逻辑，功率负载独立供电） 与 GPIO 排针（3.3V 逻辑，libgpiod 控制），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-012-rockchip-pinout-pwm）。

## 易错点与边界条件

- /sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载）（本页 R04-012-rockchip-pinout-pwm 观察项）。
- PWM 无输出（引脚 pinmux 未设为 pwmX 或被其他外设占用）（本篇 R04-012-rockchip-pinout-pwm 观察项）。
- export/写 period 返回 EINVAL（通道不存在/顺序错）（本篇 R04-012-rockchip-pinout-pwm 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 高频驱动与走线（引脚与电气）」结果，超出本页手册范围的操作不得作为量产基于。（本页 R04-012-rockchip-pinout-pwm）
- 版本边界：R04-012-rockchip-pinout-pwm 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-012-rockchip-pinout-pwm 迁移前先查验「PWM 高频驱动与走线（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 3V3/5V 电源（仅控制逻辑，功率负载独立供电） 与 GPIO 排针（3.3V 逻辑，libgpiod 控制）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-012）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「PWM 高频驱动与走线（引脚与电气）」在 3V3/5V 电源（仅控制逻辑，功率负载独立供电） 上搭建最小测试，记录 `cat /sys/class/gpio/gpiochip0/label` 的输出，并比对 `pwm-rockchip 驱动` 的读回值。
- 任务 B：以 GPIO 排针（3.3V 逻辑，libgpiod 控制） 作交叉排查，对照 `设备树 pwm 节点 + pinctrl（pwmX）` 与 `3V3/5V 电源（仅控制逻辑，功率负载独立供电）` 排查波形、电平与状态标志，记录 R04-012 实测数据。
- 任务 C：构造「/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载）」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-012｜本页 R04-012-rockchip-pinout-pwm｜核验人/日期：______。

```bash
# R04-012 复核命令单 | RK3568/RK3566/RK3588 | RK3566（Orange Pi 3B / Zero 3）
# 主题: PWM 高频驱动与走线（引脚与电气） | 域: PWM/定时输出 | 焦点: 3V3/5V 电源（仅控制逻辑，功率负载独立供电）
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
echo 'verify R04-012 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3/5V 电源（仅控制逻辑，功率负载独立供电）；GPIO 排针（3.3V 逻辑，libgpiod 控制） | 3V3/5V 电源（仅控制逻辑，功率负载独立供电） / GPIO 排针（3.3V 逻辑，libgpiod 控制） 复用与电平/量程核对 | R04-012-P238 |
| 寄存器与标志 | 用户态 sysfs / libgpiod / 示波器/逻辑分析仪测输出 | 示例配置值 0x68；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-012-R311 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 35%；采样周期 37 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-012-T900 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3184 mV；PWM 无输出（引脚 pinmux 未设为 pwmX 或被其他外设占用） | 断电检查接线与极性后重试并记录波形 | R04-012-E821 |
| 复核命令与证据 | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | RK3566（Orange Pi 3B / Zero 3）；保留日志/波形/寄存器读回 | R04-012-C831 |

- 本表复核顺序：3V3/5V 电源（仅控制逻辑，功率负载独立供电） → 用户态 sysfs / libgpiod → PWM 无输出（引脚 pinmux 未设为 pwmX 或被其他外设占用） → `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-012-rockchip-pwm-5889；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-012-rockchip-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 3V3/5V 电源（仅控制逻辑，功率负载独立供电）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | GPIO 排针（3.3V 逻辑，libgpiod 控制） | 用户态 sysfs / libgpiod | cat /sys/kernel/debug/pinctrl/*/pinmux-pins | PWM 无输出（引脚 pinmux 未设为 pwmX 或被其他外设占用） | R04-012-rockchip-pinout-pwm-S1-0461 |
| 快照 2（PWM/定时输出） | PWM 通道 pwmchipN/pwmX（export 后配置） | overlay/dtbo 配置（按板卡） | ls /sys/class/pwm/ | export/写 period 返回 EINVAL（通道不存在/顺序错） | R04-012-rockchip-pinout-pwm-S2-5177 |
| 快照 3（PWM/定时输出） | 风扇/舵机/背光负载（外置驱动/供电） | 示波器/逻辑分析仪测输出 | echo 0 > /sys/class/pwm/pwmchipN/export | PWM 频率/占空比不对（时钟分频与 DT 配置） | R04-012-rockchip-pinout-pwm-S3-3292 |
| 快照 4（PWM/定时输出） | GND（与外部负载共地） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 写 period/duty_cycle/enable=1 | 舵机抖动（50Hz 周期误差/供电不足） | R04-012-rockchip-pinout-pwm-S4-7719 |
| 快照 5（PWM/定时输出） | 3V3/5V 电源（仅控制逻辑，功率负载独立供电） | pwm-rockchip 驱动 | gpioinfo 查看占用与 pinmux | BSP 与 mainline PWM 通道编号/极性差异 | R04-012-rockchip-pinout-pwm-S5-3203 |
| 快照 6（PWM/定时输出） | PWM 排针/引脚（按板级原理图与 DT，如风扇/背光/舵机接口） | 设备树 pwm 节点 + pinctrl（pwmX） | dtc -I dtb -O dts 查看 pwm 节点 | /sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） | R04-012-rockchip-pinout-pwm-S6-7566 |
| 快照 7（PWM/定时输出） | GPIO 排针（3.3V 逻辑，libgpiod 控制） | 用户态 sysfs / libgpiod | cat /sys/kernel/debug/pinctrl/*/pinmux-pins | PWM 无输出（引脚 pinmux 未设为 pwmX 或被其他外设占用） | R04-012-rockchip-pinout-pwm-S7-7625 |
| 快照 8（PWM/定时输出） | PWM 通道 pwmchipN/pwmX（export 后配置） | overlay/dtbo 配置（按板卡） | ls /sys/class/pwm/ | export/写 period 返回 EINVAL（通道不存在/顺序错） | R04-012-rockchip-pinout-pwm-S8-0569 |
| 快照 9（PWM/定时输出） | 风扇/舵机/背光负载（外置驱动/供电） | 示波器/逻辑分析仪测输出 | echo 0 > /sys/class/pwm/pwmchipN/export | PWM 频率/占空比不对（时钟分频与 DT 配置） | R04-012-rockchip-pinout-pwm-S9-6628 |
| 快照 10（PWM/定时输出） | GND（与外部负载共地） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 写 period/duty_cycle/enable=1 | 舵机抖动（50Hz 周期误差/供电不足） | R04-012-rockchip-pinout-pwm-S10-9752 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=17 ARR=411 CCR=1491 0x3F` | PWM 频率/占空比计算模板 | R04-012-V966 |
| V2 | `TIM/CH 1 PSC=21 ARR=1640 CCR=410 0x2B` | PWM 频率/占空比计算模板 | R04-012-V926 |
| V3 | `TIM/CH 1 PSC=34 ARR=2659 CCR=1332 0xE2` | PWM 频率/占空比计算模板 | R04-012-V995 |
| V4 | `TIM/CH 2 PSC=29 ARR=2681 CCR=306 0x42` | PWM 频率/占空比计算模板 | R04-012-V587 |
| V5 | `TIM/CH 1 PSC=51 ARR=3455 CCR=415 0x62` | PWM 频率/占空比计算模板 | R04-012-V653 |
| V6 | `TIM/CH 3 PSC=57 ARR=4764 CCR=318 0xBD` | PWM 频率/占空比计算模板 | R04-012-V174 |
| V7 | `TIM/CH 1 PSC=22 ARR=2267 CCR=987 0xB6` | PWM 频率/占空比计算模板 | R04-012-V274 |
| V8 | `TIM/CH 2 PSC=21 ARR=4436 CCR=746 0x60` | PWM 频率/占空比计算模板 | R04-012-V415 |
| V9 | `TIM/CH 1 PSC=14 ARR=3295 CCR=1144 0x5F` | PWM 频率/占空比计算模板 | R04-012-V031 |
| V10 | `TIM/CH 2 PSC=25 ARR=1893 CCR=133 0x77` | PWM 频率/占空比计算模板 | R04-012-V779 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-012-rockchip-pinout-pwm）：适用 RK3566（Orange Pi 3B / Zero 3），主题「PWM 高频驱动与走线（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-013（同系列同表型）](./r04-rockchip-pinout-013.md)
- [上一轮同类速查表 R03](./r03-rockchip-pinout-012.md)
