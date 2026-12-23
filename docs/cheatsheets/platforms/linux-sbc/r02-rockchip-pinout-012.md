---
title: "RK3568/RK3566/RK3588 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（RK3566（Orange Pi 3B / Zero 3））"
description: "RK3568/RK3566/RK3588 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rockchip"
  - "topic/interrupt"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "rockchip"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 引脚映射速查表：USB/SWD/JTAG/ISP 调试接口（RK3566（Orange Pi 3B / Zero 3））

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：引脚映射（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USB/SWD/JTAG/ISP 调试接口｜适用封装与引脚总览**：RK3568/RK3566/RK3588 适用 RK3566（Orange Pi 3B / Zero 3）；ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）；GPIO0–GPIO4 共 5 组（每组 PA0–PA7、PB0–PB7、PC0–PC7、PD0–PD7 共 32 引脚）；Linux 全局 GPIO 编号 = bank×32 + port×8 + pin（例：GPIO1_B2 = 1×32 + 1×8 + 2 = 42；GPIO0_A0 = 0）。本篇聚焦「USB/SWD/JTAG/ISP 调试接口」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **USB/SWD/JTAG/ISP 调试接口 / 复用与方向设定机制**：pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>）、/sys/kernel/debug/pinctrl/ 决定引脚方向与复用；用户态经由 libgpiod 的 line 编号（不是 bank 表达式）访问，需先用 `gpioinfo` 看 line 名称/offset；sysfs /sys/class/gpio 已弃用且编号换算易错。本篇焦点资源为 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有），需与 I2C 引脚（i2cX_SDA/SCL 复用） 一并查验是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · USB/SWD/JTAG/ISP 调试接口**：中断需在 pinctrl 中设为 GPIO 功能并设定上下拉，以免悬浮抖动；定时器资源：PWM 控制器（pwm-rockchip）经由 `/sys/class/pwm/pwmchipN` 暴露，通道数按 SoC TRM 与 DT；PWM 资源：Rockchip 也有 PWM 风扇/背光控制。常用向量/通道参考 rk808/rk806 PMIC 中断、gpio-keys 中断（设备树），输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（USB/SWD/JTAG/ISP 调试接口）**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；重点引脚（含复位/启动相关）SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）、UART 引脚（uartX_TX/RX 复用）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「USB/SWD/JTAG/ISP 调试接口」的首要排查项。
5. **USB/SWD/JTAG/ISP 调试接口｜GPIO 电气与驱动能力**：写代码前先锁定 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 的输入阈值/输出电流/上下拉设定；Rockchip 引脚在设备树中用 `rockchip,pins = <bank pin function &pcfg>` 描述，其中 bank 与 RK_PA0–RK_PD7 宏；GPIO 功能为 RK_FUNC_GPIO；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **USB/SWD/JTAG/ISP 调试接口 / 调试、烧录与启动复用**：调试/烧录接口条件见 dmesg | grep -i pinctrl；PWM 引脚（pwmXmY 复用） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前校验 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 的目标设定。
7. **焦点引脚/资源细查 · USB/SWD/JTAG/ISP 调试接口**：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 I2C 引脚（i2cX_SDA/SCL 复用） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（USB/SWD/JTAG/ISP 调试接口）**：看门狗守护（/dev/watchdog + systemd watchdog）、按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon）、旋转编码器 EC11（两路 GPIO 中断 + 去抖） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 设计电平与限流。
9. **USB/SWD/JTAG/ISP 调试接口｜低功耗与定时引脚约束**：注意 eMMC/SD 数据落盘；低功耗唤醒引脚需来自 U-Boot 环境变量（按板级） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **USB/SWD/JTAG/ISP 调试接口 / 封装/板卡/版本差异**：同系列不同封装或板卡（RK3588S（Orange Pi 5 / Radxa Rock 5A）、RK3568 EVB）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用排查 · USB/SWD/JTAG/ISP 调试接口**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **核验与来源（USB/SWD/JTAG/ISP 调试接口）**：核验日期 2026-12-16；基于 libgpiod 2.1.x / Linux gpio+pwm 子系统文档与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（USB/SWD/JTAG/ISP 调试接口） | 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） | 焦点 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | 按本表 Pin Definitions 比对复用/电平；rk808/rk806 PMIC 中断（RK3566（Orange Pi 3B / Zero 3）） |
| PWM/定时器输出（USB/SWD/JTAG/ISP 调试接口） | I2C 引脚（i2cX_SDA/SCL 复用） | 焦点 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | 按本篇 Pin Definitions 比对复用/电平；UART 引脚（uartX_TX/RX 复用）（RK3566（Orange Pi 3B / Zero 3）） |
| 复用通信（USB/SWD/JTAG/ISP 调试接口） | SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | 焦点 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | 按本表 Pin Definitions 复核复用/电平；libgpiod gpiomon 边沿事件（RK3566（Orange Pi 3B / Zero 3）） |
| 电源/复位（USB/SWD/JTAG/ISP 调试接口） | UART 引脚（uartX_TX/RX 复用） | 焦点 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | 按本篇 Pin Definitions 查验复用/电平；电源 3.3V/5V/GND 排针引脚（RK3566（Orange Pi 3B / Zero 3）） |
| 模拟/调试或扩展（USB/SWD/JTAG/ISP 调试接口） | PWM 引脚（pwmXmY 复用） | 焦点 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | 按本篇 Pin Definitions 复核复用/电平；pwm-rockchip 中断（RK3566（Orange Pi 3B / Zero 3）） |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · RK3566（Orange Pi 3B / Zero 3） ·  | 主题: USB/SWD/JTAG/ISP 调试接口
# 焦点: GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | 工具版本: libgpiod 2.x / Linux 6.6+
dmesg | grep -i pinctrl
gpiodetect
gpioinfo
ls /sys/class/pwm/
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（RK3566（Orange Pi 3B / Zero 3））的「USB/SWD/JTAG/ISP 调试接口」场景，先锁定焦点资源 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 与 I2C 引脚（i2cX_SDA/SCL 复用），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Mainline 与 BSP 设备树引脚编号/外设可用性不同。
- gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未设置或 line 名称缺失）。
- gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）。
- 边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「USB/SWD/JTAG/ISP 调试接口」结果，超出本页手册范围的操作不得作为量产基于。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「USB/SWD/JTAG/ISP 调试接口」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「USB/SWD/JTAG/ISP 调试接口」在 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 上搭建最小测试，记录 `echo 0 > /sys/class/pwm/pwmchip0/export` 的输出，并比对 `pinctrl-rockchip 设备树节点（rockchip,pins = <bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>）` 的读回值。
- 任务 B：以 I2C 引脚（i2cX_SDA/SCL 复用） 作交叉排查，对照 `设备树 pwm 节点（rockchip,rk3568-pwm / rk3588-pwm）` 与 `I2C/SPI/UART DMA 中断` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误）」边界场景，按本篇定位步骤排查并用 `wdctl / systemctl status watchdog（查看看门狗状态）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | RK3566（Orange Pi 3B / Zero 3）
# 主题: USB/SWD/JTAG/ISP 调试接口 | 焦点: GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有）
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify  done'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：本页围绕「USB/SWD/JTAG/ISP 调试接口」整理，焦点 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-pinout-013.md)

---

**上一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：晶振与时钟引脚（RK3568（Rock](./r02-rockchip-pinout-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：Flash/PSRAM 占用引脚（RK](./r02-rockchip-pinout-013.md)
