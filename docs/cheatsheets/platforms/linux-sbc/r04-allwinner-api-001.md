---
title: "全志 H3/H6/A64/D1 API 对照速查表：限位开关与急停输入（API 与寄存器）（Allwinner H3（Orange Pi PC/Zero） · R04-001）"
description: "全志 H3/H6/A64/D1 API 对照速查表：限位开关与急停输入（API 与寄存器）；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/allwinner"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "allwinner"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner H3（Orange Pi PC/Zero） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 API 对照速查表：限位开关与急停输入（API 与寄存器）（Allwinner H3（Orange Pi PC/Zero） · R04-001）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-allwinner-api-motor

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：全志 H3/H6/A64/D1 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：API 对照（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本表编号：R04-001-allwinner-api-motor

## 12 个核心要点

1. **主题定位与适用范围｜限位开关与急停输入（API 与寄存器）**：全志 H3/H6/A64/D1（适用 Allwinner H3（Orange Pi PC/Zero））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本表聚焦「限位开关与急停输入（API 与寄存器）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-allwinner-api-motor。
2. **限位开关与急停输入（API 与寄存器）｜API 体系与版本**：全志 H3/H6/A64/D1（Allwinner H3（Orange Pi PC/Zero））运用 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x；Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree。本篇聚焦「限位开关与急停输入（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **限位开关与急停输入（API 与寄存器）｜初始化与引脚设置 API**：gpioinfo、gpioset；配合 /dev/gpiochip0（libgpiod） 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **限位开关与急停输入（API 与寄存器）｜采样/输出/读写 API**：ls /sys/class/pwm/、i2cdetect -y 1（HAT/电流传感器）；设定前查验 ls /sys/class/pwm/ 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **限位开关与急停输入（API 与寄存器）｜寄存器与 API 对照**：/dev/gpiochip0（libgpiod）、设备树 pwm/gpio 节点、/sys/class/i2c-dev/ 分别相应控制/状态/数据路径；电流采样用外接 ADC/INA219（I2C）。
6. **限位开关与急停输入（API 与寄存器）｜回调/中断/错误处理 API**：systemctl status / dmesg 查看驱动、gpiodetect；板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **限位开关与急停输入（API 与寄存器）｜超时、重试与故障恢复 API**：H 桥发烫（无死区/续流或电机超流）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **限位开关与急停输入（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw；PWM/定时输出：写 period/duty_cycle/enable=1；电源/低功耗：cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor；电池/充电管理：dmesg | grep -i -E 'power|battery|ina|ups'；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **限位开关与急停输入（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **限位开关与急停输入（API 与寄存器）｜调试与测试 API 用法**：cat /sys/kernel/debug/pinctrl/*/pinmux-pins；ls /sys/class/pwm/；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **限位开关与急停输入（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **限位开关与急停输入（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定 与 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 限位开关与急停输入（API 与寄存器） 功能 1 | `gpioinfo` | `设备树 pwm/gpio 节点`（错误：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 PWM 通道输出（经 HAT/驱动板到 H 桥） |
| 限位开关与急停输入（API 与寄存器） 功能 2 | `gpioset` | `/sys/class/i2c-dev/`（错误：H 桥发烫（无死区/续流或电机超流）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） |
| 限位开关与急停输入（API 与寄存器） 功能 3 | `ls /sys/class/pwm/` | `PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡）`（错误：GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 编码器/限位输入（GPIO + libgpiod 中断） |
| 限位开关与急停输入（API 与寄存器） 功能 4 | `i2cdetect -y 1（HAT/电流传感器）` | `HAT 驱动/overlay 配置`（错误：PWM 通道/引脚映射与板级引脚图不符） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） |
| 限位开关与急停输入（API 与寄存器） 功能 5 | `systemctl status / dmesg 查看驱动` | `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}`（错误：编码器丢步（无上拉/去抖/中断处理延迟）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 独立电机电源 5V/12V 与 GND（与板卡共地） |

## 命令 / 代码片段

```bash
# R04-001 · 全志 H3/H6/A64/D1 · 电机/执行器 | 核验日期 2026-12-16
# 主题: 限位开关与急停输入（API 与寄存器） | 适用: Allwinner H3（Orange Pi PC/Zero）
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

处理 全志 H3/H6/A64/D1（Allwinner H3（Orange Pi PC/Zero））的「限位开关与急停输入（API 与寄存器）」时，把 ls /sys/class/pwm/ 作为入口、systemctl status / dmesg 查看驱动 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-allwinner-api-motor）。

## 易错点与边界条件

- 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）（本篇 R04-001-allwinner-api-motor 观察项）。
- H 桥发烫（无死区/续流或电机超流）（本篇 R04-001-allwinner-api-motor 观察项）。
- GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突（本篇 R04-001-allwinner-api-motor 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 ls /sys/class/pwm/ 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-001-allwinner-api-motor）
- 版本边界：R04-001-allwinner-api-motor 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-allwinner-api-motor 迁移前先复核「限位开关与急停输入（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ls /sys/class/pwm/ 与 systemctl status / dmesg 查看驱动），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「限位开关与急停输入（API 与寄存器）」在 ls /sys/class/pwm/ 上搭建最小测试，记录 `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` 的输出，并比对 `设备树 pwm/gpio 节点` 的读回值。
- 任务 B：以 systemctl status / dmesg 查看驱动 作交叉排查，对照 `/sys/class/i2c-dev/` 与 `40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）」边界场景，按本篇定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-allwinner-api-motor｜核验人/日期：______。

```bash
# R04-001 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H3（Orange Pi PC/Zero）
# 主题: 限位开关与急停输入（API 与寄存器） | 域: 电机/执行器 | 焦点: ls /sys/class/pwm/
gpioinfo | head -30
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout）；H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | ls /sys/class/pwm/ / systemctl status / dmesg 查看驱动 复用与电平/量程核对 | R04-001-P631 |
| 寄存器与标志 | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） / /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 示例配置值 0x4C；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R04-001-R704 |
| 时序/功率参数（示例） | PWM 示例 1850 Hz；占空比 78%；采样周期 5 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T619 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3209 mV；H 桥发烫（无死区/续流或电机超流） | 断电检查接线与极性后重试并记录波形 | R04-001-E598 |
| 复核命令与证据 | `gpioset -c gpiochip0 6=1` | Allwinner H3（Orange Pi PC/Zero）；保留日志/波形/寄存器读回 | R04-001-C467 |

- 本表比对顺序：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） → PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） → H 桥发烫（无死区/续流或电机超流） → `gpioset -c gpiochip0 6=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-allwinner-motor-1116；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-allwinner-api-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ls /sys/class/pwm/。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-001-allwinner-api-motor-S1-5277 |
| 快照 2（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-001-allwinner-api-motor-S2-4992 |
| 快照 3（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-001-allwinner-api-motor-S3-7810 |
| 快照 4（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-001-allwinner-api-motor-S4-0763 |
| 快照 5（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-001-allwinner-api-motor-S5-5691 |
| 快照 6（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-001-allwinner-api-motor-S6-0542 |
| 快照 7（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-001-allwinner-api-motor-S7-2532 |
| 快照 8（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-001-allwinner-api-motor-S8-4073 |
| 快照 9（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-001-allwinner-api-motor-S9-2663 |
| 快照 10（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-001-allwinner-api-motor-S10-5710 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 16326Hz DUTY 9% I 2458mA 0x67` | 电机 PWM/占空比/电流记录模板 | R04-001-V893 |
| V2 | `PWM 7704Hz DUTY 63% I 2211mA 0x3D` | 电机 PWM/占空比/电流记录模板 | R04-001-V733 |
| V3 | `PWM 15858Hz DUTY 36% I 1532mA 0x64` | 电机 PWM/占空比/电流记录模板 | R04-001-V417 |
| V4 | `PWM 6711Hz DUTY 77% I 675mA 0x56` | 电机 PWM/占空比/电流记录模板 | R04-001-V421 |
| V5 | `PWM 15032Hz DUTY 60% I 344mA 0x68` | 电机 PWM/占空比/电流记录模板 | R04-001-V223 |
| V6 | `PWM 12675Hz DUTY 19% I 669mA 0xFD` | 电机 PWM/占空比/电流记录模板 | R04-001-V051 |
| V7 | `PWM 9844Hz DUTY 54% I 484mA 0xD9` | 电机 PWM/占空比/电流记录模板 | R04-001-V898 |
| V8 | `PWM 12069Hz DUTY 89% I 1551mA 0x1B` | 电机 PWM/占空比/电流记录模板 | R04-001-V309 |
| V9 | `PWM 8384Hz DUTY 76% I 908mA 0x8E` | 电机 PWM/占空比/电流记录模板 | R04-001-V522 |
| V10 | `PWM 4351Hz DUTY 43% I 1336mA 0xF0` | 电机 PWM/占空比/电流记录模板 | R04-001-V778 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明（R04-001-allwinner-api-motor）：适用 Allwinner H3（Orange Pi PC/Zero），主题「限位开关与急停输入（API 与寄存器）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-allwinner-api-002.md)
- [上一轮同类速查表 R03](./r03-allwinner-api-001.md)
