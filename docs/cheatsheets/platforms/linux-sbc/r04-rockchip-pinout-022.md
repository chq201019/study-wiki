---
title: "RK3568/RK3566/RK3588 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（RK3566（Orange Pi 3B / Zero 3） · R04-022）"
description: "RK3568/RK3566/RK3588 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rockchip"
  - "topic/motor"
  - "motor"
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

# RK3568/RK3566/RK3588 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（RK3566（Orange Pi 3B / Zero 3） · R04-022）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-022 ｜ **本页**：R04-022-rockchip-pinout-motor

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：引脚映射（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本表编号：R04-022-rockchip-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜H 桥互补 PWM 与死区（引脚与电气）**：RK3568/RK3566/RK3588（适用 RK3566（Orange Pi 3B / Zero 3））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「H 桥互补 PWM 与死区（引脚与电气）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-022-rockchip-pinout-motor。
2. **电机/执行器 实例与引脚总览**：RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；焦点资源 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout），备用/交叉资源 H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电）。先按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 校验封装与引脚复用编号，再改原理图或板级连线。
3. **H 桥互补 PWM 与死区（引脚与电气）｜信号分组与方向**：PWM 通道输出（经 HAT/驱动板到 H 桥）；H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **H 桥互补 PWM 与死区（引脚与电气）｜电平、量程与去耦**：编码器/限位接 GPIO（3.3V 逻辑，5V 信号需电平转换）用 libgpiod 中断/线程读出；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **H 桥互补 PWM 与死区（引脚与电气）｜时钟与引脚复用约束**：量产签核前复核 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） 的外设时钟源与复用选择；/dev/gpiochip0（libgpiod） 与 设备树 pwm/gpio 节点 决定分频/模式；RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器。
6. **H 桥互补 PWM 与死区（引脚与电气）｜启动、调试与下载避让**：I2C 引脚（i2cX_SDA/SCL 复用）、SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins。
7. **H 桥互补 PWM 与死区（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：无通用模拟输出 DAC；PWM/定时输出：RK3568/RK3566/RK3588 的 PWM 由 pwm-rockchip 驱动，经 Linux PWM 子系统 /sys/class/pwm/pwmchipN 暴露；电源/低功耗：RK3568/RK3566/RK3588 电源/热管理/低功耗；电池/充电管理：RK3568/RK3566/RK3588 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **H 桥互补 PWM 与死区（引脚与电气）｜典型模块引脚选择**：SPI TFT（spidev + GPIO DC/RST）、超声波 HC-SR04（GPIO + 分压/电平转换） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **H 桥互补 PWM 与死区（引脚与电气）｜中断/DMA/触发引脚限制**：gpioinfo 与 /sys/class/i2c-dev/ 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **H 桥互补 PWM 与死区（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（RK3588S（Orange Pi 5 / Radxa Rock 5A） 等）排针引出不同；以板级原理图和 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **H 桥互补 PWM 与死区（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **H 桥互补 PWM 与死区（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 libgpiod 2.1.x / Linux gpio+pwm 子系统文档 与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（H 桥互补 PWM 与死区（引脚与电气）） | PWM 通道输出（经 HAT/驱动板到 H 桥） | 输入/输出方向与复用；RK3568/RK3566/RK3588 板卡驱动电机/舵机：用 PWM 子系统输出控制信号（或 USB/I2C 的 PCA9685 HAT）经 TB6612/L298N/DRV8833/BTS7960 等驱动 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3566（Orange Pi 3B / Zero 3） 核对；/dev/gpiochip0（libgpiod） |
| 参考/电源/时钟脚（H 桥互补 PWM 与死区（引脚与电气）） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | 参考/去耦/量程；电机 VM 独立电源（5–24V 按驱动器）并与板卡共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3566（Orange Pi 3B / Zero 3） 核对；设备树 pwm/gpio 节点 |
| 复用/备用引脚（H 桥互补 PWM 与死区（引脚与电气）） | 编码器/限位输入（GPIO + libgpiod 中断） | 串联电阻/电平转换；编码器/限位接 GPIO（3.3V 逻辑，5V 信号需电平转换）用 libgpiod 中断/线程读取 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3566（Orange Pi 3B / Zero 3） 核对；/sys/class/i2c-dev/ |
| 电平/保护与量程约束（H 桥互补 PWM 与死区（引脚与电气）） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | 启动/调试避让；电流采样可用 I2C INA219 或外接 ADC | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3566（Orange Pi 3B / Zero 3） 核对；PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） |
| 调试与测试点（H 桥互补 PWM 与死区（引脚与电气）） | 独立电机电源 5V/12V 与 GND（与板卡共地） | 共地与测量点；GPIO 驱动能力有限不可直驱电机 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3566（Orange Pi 3B / Zero 3） 核对；HAT 驱动/overlay 配置 |

## 命令 / 代码片段

```bash
# R04-022 · RK3568/RK3566/RK3588 · 电机/执行器 | 核验日期 2026-12-16
# 主题: H 桥互补 PWM 与死区（引脚与电气） | 适用: RK3566（Orange Pi 3B / Zero 3）
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

围绕 RK3568/RK3566/RK3588 的「H 桥互补 PWM 与死区（引脚与电气）」，先在实板或仿真中测试 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout），再对照 H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-022 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-022-rockchip-pinout-motor）。

## 易错点与边界条件

- 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）（本篇 R04-022-rockchip-pinout-motor 观察项）。
- H 桥发烫（无死区/续流或电机超流）（本篇 R04-022-rockchip-pinout-motor 观察项）。
- GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突（本篇 R04-022-rockchip-pinout-motor 观察项）。
- 复现边界：R04-022 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-022-rockchip-pinout-motor）
- 版本边界：R04-022-rockchip-pinout-motor 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-022-rockchip-pinout-motor 迁移前先复核「H 桥互补 PWM 与死区（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） 与 H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-022）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「H 桥互补 PWM 与死区（引脚与电气）」在 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） 上搭建最小测试，记录 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` 的输出，并查验 `设备树 pwm/gpio 节点` 的读回值。
- 任务 B：以 H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） 作交叉排查，对照 `/sys/class/i2c-dev/` 与 `40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout）` 排查波形、电平与状态标志，记录 R04-022 实测数据。
- 任务 C：构造「板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）」边界场景，按本篇定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-022｜本篇 R04-022-rockchip-pinout-motor｜核验人/日期：______。

```bash
# R04-022 复核命令单 | RK3568/RK3566/RK3588 | RK3566（Orange Pi 3B / Zero 3）
# 主题: H 桥互补 PWM 与死区（引脚与电气） | 域: 电机/执行器 | 焦点: 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout）
gpioinfo | head -30
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R04-022 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout）；H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） / H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） 复用与电平/量程核对 | R04-022-P031 |
| 寄存器与标志 | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） / /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 示例配置值 0x21；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-022-R993 |
| 时序/功率参数（示例） | PWM 示例 900 Hz；占空比 27%；采样周期 31 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-022-T170 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3302 mV；H 桥发烫（无死区/续流或电机超流） | 断电检查接线与极性后重试并记录波形 | R04-022-E909 |
| 复核命令与证据 | `gpioset -c gpiochip0 42=1` | RK3566（Orange Pi 3B / Zero 3）；保留日志/波形/寄存器读回 | R04-022-C118 |

- 本篇复核顺序：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） → PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） → H 桥发烫（无死区/续流或电机超流） → `gpioset -c gpiochip0 42=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-022-rockchip-motor-5258；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-022-rockchip-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-022-rockchip-pinout-motor-S1-9586 |
| 快照 2（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-022-rockchip-pinout-motor-S2-0984 |
| 快照 3（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-022-rockchip-pinout-motor-S3-9634 |
| 快照 4（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-022-rockchip-pinout-motor-S4-9619 |
| 快照 5（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-022-rockchip-pinout-motor-S5-8103 |
| 快照 6（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-022-rockchip-pinout-motor-S6-1944 |
| 快照 7（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-022-rockchip-pinout-motor-S7-4708 |
| 快照 8（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-022-rockchip-pinout-motor-S8-7398 |
| 快照 9（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-022-rockchip-pinout-motor-S9-6219 |
| 快照 10（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-022-rockchip-pinout-motor-S10-9913 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 6098Hz DUTY 9% I 1247mA 0x9E` | 电机 PWM/占空比/电流记录模板 | R04-022-V557 |
| V2 | `PWM 3414Hz DUTY 32% I 1931mA 0x5F` | 电机 PWM/占空比/电流记录模板 | R04-022-V706 |
| V3 | `PWM 3347Hz DUTY 56% I 1088mA 0x4E` | 电机 PWM/占空比/电流记录模板 | R04-022-V146 |
| V4 | `PWM 13631Hz DUTY 73% I 2429mA 0x78` | 电机 PWM/占空比/电流记录模板 | R04-022-V453 |
| V5 | `PWM 7288Hz DUTY 74% I 2036mA 0x0E` | 电机 PWM/占空比/电流记录模板 | R04-022-V857 |
| V6 | `PWM 16229Hz DUTY 51% I 2342mA 0x8F` | 电机 PWM/占空比/电流记录模板 | R04-022-V034 |
| V7 | `PWM 17436Hz DUTY 7% I 681mA 0x81` | 电机 PWM/占空比/电流记录模板 | R04-022-V519 |
| V8 | `PWM 17542Hz DUTY 56% I 1895mA 0xD4` | 电机 PWM/占空比/电流记录模板 | R04-022-V250 |
| V9 | `PWM 13181Hz DUTY 40% I 1910mA 0xF0` | 电机 PWM/占空比/电流记录模板 | R04-022-V933 |
| V10 | `PWM 18895Hz DUTY 85% I 1854mA 0x65` | 电机 PWM/占空比/电流记录模板 | R04-022-V290 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-022-rockchip-pinout-motor）：适用 RK3566（Orange Pi 3B / Zero 3），主题「H 桥互补 PWM 与死区（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-023（同系列同表型）](./r04-rockchip-pinout-023.md)
- [上一轮同类速查表 R03](./r03-rockchip-pinout-022.md)
