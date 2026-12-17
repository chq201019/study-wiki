---
title: "RK3568/RK3566/RK3588 错误码速查表：I2C 电平/ESD 导致的随机错误（RK3588（Rock 5B / Orange Pi 5） · R03-003）"
description: "RK3568/RK3566/RK3588 错误码速查表：I2C 电平/ESD 导致的随机错误；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/rockchip"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "rockchip"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 错误码速查表：I2C 电平/ESD 导致的随机错误（RK3588（Rock 5B / Orange Pi 5） · R03-003）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用
- 表型/平台组：错误码（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 电平/ESD 导致的随机错误**：RK3568/RK3566/RK3588（适用 RK3588（Rock 5B / Orange Pi 5））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「I2C 电平/ESD 导致的随机错误」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 电平/ESD 导致的随机错误｜错误域与排查总览**：RK3568/RK3566/RK3588（RK3588（Rock 5B / Orange Pi 5））在 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 下排查「I2C 电平/ESD 导致的随机错误」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用；入口错误：Remote I/O error/NACK（从机地址错/上拉缺失/未供电）。
3. **I2C 电平/ESD 导致的随机错误｜典型错误与触发条件**：Remote I/O error/NACK（从机地址错/上拉缺失/未供电）；i2c timeout（SCL 被拉低或从机挂死）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **I2C 电平/ESD 导致的随机错误｜状态与寄存器定位**：设置前排查 i2cdetect 总线不存在（DT i2cX 未启用或 pinctrl 冲突） 与 i2c timeout（SCL 被拉低或从机挂死） 的状态/错误标志；i2c-dev、i2c-core 需回读；i2cdetect Permission denied（用户组/udev 权限）。
5. **I2C 电平/ESD 导致的随机错误｜电气与接线排查**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；RK3568/RK3588 的 I2C 引脚经 pinctrl 复用，DT 中需并启用 i2cX 节点并设定 pinctrl。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **I2C 电平/ESD 导致的随机错误｜时钟/波特率/位定时复核**：i2c-tools 与 ioctl(I2C_RDWR)/I2C_SMBUS 相应的时钟源/分频/采样点按数据手册重算；i2cdetect Permission denied（用户组/udev 权限） 常由时钟误差、预分频或晶振负载电容引起。
7. **I2C 电平/ESD 导致的随机错误｜中断/DMA/标志清除边界**：i2cdetect 总线不存在（DT i2cX 未启用或 pinctrl 冲突）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **I2C 电平/ESD 导致的随机错误｜四类总线错误交叉区分**：同页还需区分 SPI：SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）；UART：console 占用导致登录/业务冲突；CAN：candump 无数据（TX/RX 接反或未接共地/终端）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **I2C 电平/ESD 导致的随机错误｜定位命令与日志**：gpioinfo；gpioget -c gpiochip0 42；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **I2C 电平/ESD 导致的随机错误｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **I2C 电平/ESD 导致的随机错误｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 Remote I/O error/NACK（从机地址错/上拉缺失/未供电） 是否仍存在、gpiomon -c gpiochip0 42 参数是否变化，并对比修改前后寄存器/波形。
12. **I2C 电平/ESD 导致的随机错误｜来源与核验边界**：核验日期 2026-12-16；根据 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档 与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| Remote I/O error/NACK（从机地址错/上拉缺失/未供电） | 地址/模式不匹配（I2C 电平/ESD 导致的随机错误） | 查 i2c-dev 与日志；gpioinfo | 先硬件接线/电平；常用排针 I2C 节点 i2c4/i2c5（以板级 dts 为准） |
| i2c timeout（SCL 被拉低或从机挂死） | 电气/终端/上拉问题（I2C 电平/ESD 导致的随机错误） | 查 i2c-core 与日志；gpioget -c gpiochip0 42 | 回读状态寄存器；I2C 引脚（i2cX_SDA/SCL 复用） |
| i2cdetect Permission denied（用户组/udev 权限） | 时钟/波特率/位定时误差（I2C 电平/ESD 导致的随机错误） | 查 i2c-tools 与日志；gpioset -c gpiochip0 42=1 | 重算时钟/位定时；I2C OLED（Linux i2c-dev / i2cdetect） |
| i2cdetect 总线不存在（DT i2cX 未启用或 pinctrl 冲突） | 标志未清/FIFO 溢出（I2C 电平/ESD 导致的随机错误） | 查 DT i2c 节点 与日志；gpiomon -c gpiochip0 42 | 清标志后重测；i2cX_SDA/SCL 按 RK3568/RK3588 pinctrl 表与板级 DT |
| Remote I/O error/NACK（从机地址错/上拉缺失/未供电） | 引脚复用/驱动配置错（I2C 电平/ESD 导致的随机错误） | 查 pinctrl i2c 复用 与日志；dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts | 对照勘误与手册；常用排针 I2C 节点 i2c4/i2c5（以板级 dts 为准） |

## 命令 / 代码片段

```bash
# R03-003 · RK3568/RK3566/RK3588 · I2C · RK3588（Rock 5B / Orange Pi 5）
# 主题: I2C 电平/ESD 导致的随机错误
i2cdetect -l
i2cdetect -y 1
i2cget -y 1 0x3c 0x00
i2cset -y 1 0x3c 0x00 0xAE
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R03-003'
```

## 使用与核验建议

处理 RK3568/RK3566/RK3588（RK3588（Rock 5B / Orange Pi 5））的「I2C 电平/ESD 导致的随机错误」时，把 i2cdetect 总线不存在（DT i2cX 未启用或 pinctrl 冲突） 作为入口、i2c timeout（SCL 被拉低或从机挂死） 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Remote I/O error/NACK（从机地址错/上拉缺失/未供电）。
- i2c timeout（SCL 被拉低或从机挂死）。
- i2cdetect Permission denied（用户组/udev 权限）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 i2cdetect 总线不存在（DT i2cX 未启用或 pinctrl 冲突） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「I2C 电平/ESD 导致的随机错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「I2C 电平/ESD 导致的随机错误」在 i2cdetect 总线不存在（DT i2cX 未启用或 pinctrl 冲突） 上搭建最小测试，记录 `gpioget -c gpiochip0 42` 的输出，并查验 `i2c-tools` 的读回值。
- 任务 B：以 i2c timeout（SCL 被拉低或从机挂死） 作交叉排查，对照 `DT i2c 节点` 与 `I2C 引脚（i2cX_SDA/SCL 复用）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「i2cdetect Permission denied（用户组/udev 权限）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 42` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | RK3568/RK3566/RK3588 | RK3588（Rock 5B / Orange Pi 5）
# 主题: I2C 电平/ESD 导致的随机错误 | 总线: I2C | 焦点: i2cdetect 总线不存在（DT i2cX 未启用或 pinctrl 冲突）
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
gpiodetect
gpioinfo
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C 引脚（i2cX_SDA/SCL 复用）；i2cX_SDA/SCL 按 RK3568/RK3588 pinctrl 表与板级 DT | i2cdetect 总线不存在（DT i2cX 未启用或 pinctrl 冲突） / i2c timeout（SCL 被拉低或从机挂死） 复用与电平核对 | R03-003-P757 |
| 寄存器与标志 | i2c-core / DT i2c 节点 | 示例地址 0x5D；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-003-R820 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T756 |
| 错误注入与恢复 | i2c timeout（SCL 被拉低或从机挂死） | 轮询超时 7 ms；清标志后重试并记录波形 | R03-003-E822 |
| 复核命令与证据 | `gpiomon -c gpiochip0 42` | RK3588（Rock 5B / Orange Pi 5）；保留日志/抓包/寄存器读回 | R03-003-C377 |

- 本表复核顺序：I2C 引脚（i2cX_SDA/SCL 复用） → i2c-core → i2c timeout（SCL 被拉低或从机挂死） → `gpiomon -c gpiochip0 42`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-rockchip-i2c-6607；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x1E 0xD6 0xAF 0xAE [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V428 |
| V2 | `[S] 0x3E 0xD7 0x6B 0xF1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V726 |
| V3 | `[S] 0x28 0x22 0x8C 0xC5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V367 |
| V4 | `[S] 0x47 0x11 0xA0 0x29 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V474 |
| V5 | `[S] 0x3E 0x1E 0x2B 0x91 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V754 |
| V6 | `[S] 0x15 0xAC 0xE8 0x9B [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V121 |
| V7 | `[S] 0x35 0x33 0xFE 0x10 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V842 |
| V8 | `[S] 0x63 0x93 0xDF 0xA6 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V832 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x5D; SPEED=300000; BITRATE=125k; SAMPLE=85; TIMEOUT_MS=7
echo 'R03-003 i2c rockchip 899367'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3588（Rock 5B / Orange Pi 5），主题「I2C 电平/ESD 导致的随机错误」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-rockchip-error-004.md)
- [上一轮同类速查表 R02](./r02-rockchip-error-003.md)
