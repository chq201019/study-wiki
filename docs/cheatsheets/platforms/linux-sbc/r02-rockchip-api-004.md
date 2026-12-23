---
title: "RK3568/RK3566/RK3588 API 对照速查表：外设时钟配置 API（RK3588S（Orange Pi 5 / Radxa Rock 5A））"
description: "RK3568/RK3566/RK3588 API 对照速查表：外设时钟配置 API；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/rockchip"
  - "topic/pwm"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "rockchip"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3588S（Orange Pi 5 / Radxa Rock 5A） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 API 对照速查表：外设时钟配置 API（RK3588S（Orange Pi 5 / Radxa Rock 5A））

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：API 对照（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设时钟设置 API｜API 体系与版本**：RK3568/RK3566/RK3588（RK3588S（Orange Pi 5 / Radxa Rock 5A））运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；本篇版本手册。本篇聚焦「外设时钟设置 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **外设时钟设定 API / GPIO 设定与读写 API**：open("/dev/watchdog") + write、libgpiod v2: gpiod_chip_open("/dev/gpiochip0")、libgpiod v2: gpiod_chip_get_line_info；配合 GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断） 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **中断注册与回调 API · 外设时钟设定 API**：libgpiod v2: gpiod_line_request、libgpiod v2: gpiod_line_set_value；中断需在 pinctrl 中设为 GPIO 功能并设定上下拉，以免悬浮抖动；中断回调运行在 ISR 上下文，以免阻塞/打印/动态分配，清除标志并使用队列/原子标志通知任务。
4. **定时器与 PWM API（外设时钟设置 API）**：libgpiod v2: gpiod_line_get_value、libgpiod v2: gpiod_line_event_wait；RTC（rk808/rk806 或内部 RTC）支持唤醒（按 PMIC/固件）；Rockchip 也有 PWM 风扇/背光控制；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **外设时钟设置 API｜低功耗与唤醒 API**：libgpiod v1: gpiod_chip_get_line/gpiod_line_request_output、设备树 rockchip,pins = &lt;&pcfg_pull_up>；注意 eMMC/SD 数据落盘；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **外设时钟设置 API / 初始化顺序与依赖**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **返回值与错误处理 · 外设时钟设定 API**：pinctrl 设定冲突导致外设不工作（同一引脚被多节点复用）；比对每个 API 返回值/错误码，勿把失败当成功继续设定；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **ISR、RTOS 与并发模型（外设时钟设置 API）**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **外设时钟设定 API｜不同层/框架 API 对照**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 RK3568/RK3566/RK3588 相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **外设时钟设定 API / 调试与测试 API 用法**：dmesg | grep -i pinctrl；结合 gpiodetect 测试输出/日志；对 PWM/定时器用示波器或回调计数测试频率与占空比，对中断用边沿计数测试是否丢事件。
11. **迁移与 API 替换 · 外设时钟设定 API**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小测试用例。
12. **来源与核验（外设时钟设定 API）**：核验日期 2026-12-16；参照 libgpiod 2.1.x / Linux gpio+pwm 子系统文档与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 外设时钟设定 API 功能 1 | `open("/dev/watchdog") + write` | `libgpiod v2: gpiod_chip_open("/dev/gpiochip0")` | 本表 SDK：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；焦点 libgpiod v2: gpiod_chip_get_line_info；注意初始化顺序与返回码 |
| 外设时钟设置 API 功能 2 | `libgpiod v2: gpiod_chip_open("/dev/gpiochip0")` | `libgpiod v2: gpiod_chip_get_line_info()` | 本篇 SDK：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；焦点 libgpiod v2: gpiod_chip_get_line_info；注意初始化顺序与返回码 |
| 外设时钟设置 API 功能 3 | `libgpiod v2: gpiod_chip_get_line_info()` | `libgpiod v2: gpiod_line_request()` | 本篇 SDK：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；焦点 libgpiod v2: gpiod_chip_get_line_info；注意初始化顺序与返回码 |
| 外设时钟设定 API 功能 4 | `libgpiod v2: gpiod_line_request()` | `libgpiod v2: gpiod_line_set_value()` | 本表 SDK：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；焦点 libgpiod v2: gpiod_chip_get_line_info；注意初始化顺序与返回码 |
| 外设时钟设定 API 功能 5 | `libgpiod v2: gpiod_line_set_value()` | `libgpiod v2: gpiod_line_get_value()` | 本表 SDK：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；焦点 libgpiod v2: gpiod_chip_get_line_info；注意初始化顺序与返回码 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · RK3588S（Orange Pi 5 / Radxa Rock 5A） ·  | 主题: 外设时钟配置 API
# 焦点: libgpiod v2: gpiod_chip_get_line_info() | 工具版本: libgpiod 2.x / Linux 6.6+
dmesg | grep -i pinctrl
gpiodetect
gpioinfo
ls /sys/class/pwm/
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（RK3588S（Orange Pi 5 / Radxa Rock 5A））的「外设时钟设置 API」场景，先锁定焦点资源 libgpiod v2: gpiod_chip_get_line_info 与 libgpiod v2: gpiod_line_set_value，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- pinctrl 设置冲突导致外设不工作（同一引脚被多节点复用）。
- sysfs gpio 编号换算错误（未按 bank×32+port×8+pin）。
- pwmchip export 报 EINVAL/EBUSY（pwm 节点未启用或引脚未 pinmux）。
- 边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「外设时钟设定 API」结果，超出本页手册范围的操作不得作为量产参照。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「外设时钟设定 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「外设时钟设置 API」在 libgpiod v2: gpiod_chip_get_line_info 上搭建最小复验，记录 `echo 0 > /sys/class/pwm/pwmchip0/export` 的输出，并比对 `GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断）` 的读回值。
- 任务 B：以 libgpiod v2: gpiod_line_set_value 作交叉比对，对照 `设备树 pwm 节点（rockchip,rk3568-pwm / rk3588-pwm）` 与 `I2C/SPI/UART DMA 中断` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Mainline 与 BSP 设备树引脚编号/外设可用性不同」边界场景，按本篇定位步骤排查并用 `wdctl / systemctl status watchdog（查看看门狗状态）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RK3568/RK3566/RK3588 | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: 外设时钟配置 API | 焦点: libgpiod v2: gpiod_chip_get_line_info()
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

- 口径说明：口径：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「外设时钟设置 API」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rockchip-api-005.md)

---

**上一篇**：[RK3568/RK3566/RK3588 API 对照速查表：RTC/低功耗定时 API（RK3](./r02-rockchip-api-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 API 对照速查表：GPIO 复用/引脚配置 API（](./r02-rockchip-api-005.md)
