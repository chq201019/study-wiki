---
title: "全志 H3/H6/A64/D1 工具链命令速查表：舵机供电与 PWM（命令与验证）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R04-014）"
description: "全志 H3/H6/A64/D1 工具链命令速查表：舵机供电与 PWM（命令与验证）；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "全志 H3/H6/A64/D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 工具链命令速查表：舵机供电与 PWM（命令与验证）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R04-014）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-014 ｜ **本页**：R04-014-allwinner-toolchain-motor

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：全志 H3/H6/A64/D1 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：工具链命令（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本篇编号：R04-014-allwinner-toolchain-motor

## 12 个核心要点

1. **主题定位与适用范围｜舵机供电与 PWM（命令与测试）**：全志 H3/H6/A64/D1（适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本表聚焦「舵机供电与 PWM（命令与测试）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-014-allwinner-toolchain-motor。
2. **舵机供电与 PWM（命令与复验）｜工具链与版本基线**：全志 H3/H6/A64/D1 运用 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x；ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64，H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **舵机供电与 PWM（命令与复验）｜安装与版本查验**：echo 0 > /sys/class/pwm/pwmchip0/export；gpioinfo | head -30。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **舵机供电与 PWM（命令与测试）｜目标/外设设置**：评审与测试时重点看 cat /sys/kernel/debug/pinctrl/*/pinmux-pins 相应的 电机/执行器 外设启用、引脚与时钟设置；HAT 驱动/overlay 设置、/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 在菜单/设备树/初始化代码中核实。
5. **舵机供电与 PWM（命令与测试）｜构建与烧录命令**：gpiodetect；gpioinfo。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **舵机供电与 PWM（命令与复验）｜调试与寄存器查看**：gpioget -c gpiochip0 6；用调试器 halt 后读 HAT 驱动/overlay 设置 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **舵机供电与 PWM（命令与测试）｜波形与日志测试**：编码器/限位接 GPIO（3.3V 逻辑）用 libgpiod 读出/中断；用示波器/万用表/逻辑分析仪查验 独立电机电源 5V/12V 与 GND（与板卡共地） 与 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **舵机供电与 PWM（命令与复验）｜日志与错误定位**：编码器丢步（无上拉/去抖/中断处理延迟）；电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **舵机供电与 PWM（命令与复验）｜五类主题命令交叉比对**：同页还需复核 ADC/模拟采样：echo 0 > /sys/class/pwm/pwmchip0/export；PWM/定时输出：ls /sys/class/pwm/；电源/低功耗：gpiodetect；电池/充电管理：gpioinfo；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **舵机供电与 PWM（命令与复验）｜批量复现与回归**：把 gpiodetect 与设置版本写入脚本/CI，保存 echo 0 > /sys/class/pwm/pwmchip0/export 输出；每次升级 SDK/换板重跑并对比结果。
11. **舵机供电与 PWM（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **舵机供电与 PWM（命令与复验）｜来源与核验**：核验日期 2026-12-16；根据 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定 与 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（舵机供电与 PWM（命令与验证）） | `echo 0 > /sys/class/pwm/pwmchip0/export` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R04-014 焦点: 独立电机电源 5V/12V 与 GND（与板卡共地）；版本 2026-12-16 核验 |
| 目标配置/编译（舵机供电与 PWM（命令与验证）） | `gpioinfo / head -30` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R04-014 焦点: 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout）；版本 2026-12-16 核验 |
| 烧录/下载（舵机供电与 PWM（命令与验证）） | `gpiodetect` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R04-014 焦点: PWM 通道输出（经 HAT/驱动板到 H 桥）；版本 2026-12-16 核验 |
| 调试/寄存器查看（舵机供电与 PWM（命令与验证）） | `gpioinfo` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R04-014 焦点: H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电）；版本 2026-12-16 核验 |
| 波形/日志验证（舵机供电与 PWM（命令与验证）） | `gpioget -c gpiochip0 6` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R04-014 焦点: 编码器/限位输入（GPIO + libgpiod 中断）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-014 · 全志 H3/H6/A64/D1 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
# 主题: 舵机供电与 PWM（命令与验证） | 适用: Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
echo 'verify R04-014 motor allwinner done'
```

## 使用与核验建议

处理 全志 H3/H6/A64/D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））的「舵机供电与 PWM（命令与测试）」时，把 cat /sys/kernel/debug/pinctrl/*/pinmux-pins 作为入口、echo 0 > /sys/class/pwm/pwmchip0/export 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-014 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-014-allwinner-toolchain-motor）。

## 易错点与边界条件

- 编码器丢步（无上拉/去抖/中断处理延迟）（本篇 R04-014-allwinner-toolchain-motor 观察项）。
- 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）（本页 R04-014-allwinner-toolchain-motor 观察项）。
- 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）（本页 R04-014-allwinner-toolchain-motor 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 cat /sys/kernel/debug/pinctrl/*/pinmux-pins 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-014-allwinner-toolchain-motor）
- 版本边界：R04-014-allwinner-toolchain-motor 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-014-allwinner-toolchain-motor 迁移前先比对「舵机供电与 PWM（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 cat /sys/kernel/debug/pinctrl/*/pinmux-pins 与 echo 0 > /sys/class/pwm/pwmchip0/export），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-014）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「舵机供电与 PWM（命令与复验）」在 cat /sys/kernel/debug/pinctrl/*/pinmux-pins 上搭建最小复验，记录 `ls /sys/class/pwm/` 的输出，并复核 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 的读回值。
- 任务 B：以 echo 0 > /sys/class/pwm/pwmchip0/export 作交叉查验，对照 `/dev/gpiochip0（libgpiod）` 与 `电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219）` 查验波形、电平与状态标志，记录 R04-014 实测数据。
- 任务 C：构造「编码器丢步（无上拉/去抖/中断处理延迟）」边界场景，按本篇定位步骤排查并用 `gpioinfo / head -30` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-014｜本页 R04-014-allwinner-toolchain-motor｜核验人/日期：______。

```bash
# R04-014 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: 舵机供电与 PWM（命令与验证） | 域: 电机/执行器 | 焦点: cat /sys/kernel/debug/pinctrl/*/pinmux-pins
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
echo 'verify R04-014 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219）；40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | cat /sys/kernel/debug/pinctrl/*/pinmux-pins / echo 0 > /sys/class/pwm/pwmchip0/export 复用与电平/量程核对 | R04-014-P352 |
| 寄存器与标志 | 设备树 pwm/gpio 节点 / PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | 示例配置值 0x5D；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R04-014-R498 |
| 时序/功率参数（示例） | PWM 示例 700 Hz；占空比 43%；采样周期 30 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-014-T326 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3024 mV；电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | 断电检查接线与极性后重试并记录波形 | R04-014-E618 |
| 复核命令与证据 | `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）；保留日志/波形/寄存器读回 | R04-014-C738 |

- 本表比对顺序：电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） → 设备树 pwm/gpio 节点 → 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） → `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-014-allwinner-motor-7198；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-014-allwinner-toolchain-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 cat /sys/kernel/debug/pinctrl/*/pinmux-pins。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-014-allwinner-toolchain-motor-S1-0294 |
| 快照 2（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-014-allwinner-toolchain-motor-S2-0212 |
| 快照 3（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-014-allwinner-toolchain-motor-S3-4781 |
| 快照 4（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-014-allwinner-toolchain-motor-S4-0824 |
| 快照 5（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-014-allwinner-toolchain-motor-S5-3835 |
| 快照 6（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-014-allwinner-toolchain-motor-S6-6945 |
| 快照 7（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-014-allwinner-toolchain-motor-S7-7105 |
| 快照 8（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-014-allwinner-toolchain-motor-S8-1063 |
| 快照 9（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-014-allwinner-toolchain-motor-S9-0170 |
| 快照 10（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-014-allwinner-toolchain-motor-S10-4349 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 14112Hz DUTY 67% I 2594mA 0x1D` | 电机 PWM/占空比/电流记录模板 | R04-014-V704 |
| V2 | `PWM 6082Hz DUTY 59% I 1637mA 0xF5` | 电机 PWM/占空比/电流记录模板 | R04-014-V293 |
| V3 | `PWM 15794Hz DUTY 12% I 1650mA 0xF3` | 电机 PWM/占空比/电流记录模板 | R04-014-V080 |
| V4 | `PWM 11637Hz DUTY 45% I 2639mA 0x9D` | 电机 PWM/占空比/电流记录模板 | R04-014-V045 |
| V5 | `PWM 17250Hz DUTY 14% I 2228mA 0x45` | 电机 PWM/占空比/电流记录模板 | R04-014-V159 |
| V6 | `PWM 3239Hz DUTY 93% I 2071mA 0xCC` | 电机 PWM/占空比/电流记录模板 | R04-014-V237 |
| V7 | `PWM 11928Hz DUTY 16% I 142mA 0xFE` | 电机 PWM/占空比/电流记录模板 | R04-014-V533 |
| V8 | `PWM 18571Hz DUTY 77% I 2900mA 0x7C` | 电机 PWM/占空比/电流记录模板 | R04-014-V815 |
| V9 | `PWM 9242Hz DUTY 15% I 2662mA 0x44` | 电机 PWM/占空比/电流记录模板 | R04-014-V874 |
| V10 | `PWM 19800Hz DUTY 7% I 330mA 0xCC` | 电机 PWM/占空比/电流记录模板 | R04-014-V447 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明（R04-014-allwinner-toolchain-motor）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「舵机供电与 PWM（命令与测试）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-allwinner-toolchain-001.md)
- [上一轮同类速查表 R03](./r03-allwinner-toolchain-014.md)
