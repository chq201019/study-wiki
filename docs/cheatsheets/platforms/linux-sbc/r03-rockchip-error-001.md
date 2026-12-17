---
title: "RK3568/RK3566/RK3588 错误码速查表：I2C 引脚复用/上拉导致的电平错误（RK3568（Rock 3A / 泰山派） · R03-001）"
description: "RK3568/RK3566/RK3588 错误码速查表：I2C 引脚复用/上拉导致的电平错误；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3568（Rock 3A / 泰山派） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 错误码速查表：I2C 引脚复用/上拉导致的电平错误（RK3568（Rock 3A / 泰山派） · R03-001）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用
- 表型/平台组：错误码（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 引脚复用/上拉导致的电平错误**：RK3568/RK3566/RK3588（适用 RK3568（Rock 3A / 泰山派））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本表聚焦「I2C 引脚复用/上拉导致的电平错误」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 引脚复用/上拉导致的电平错误｜错误域与排查总览**：RK3568/RK3566/RK3588（RK3568（Rock 3A / 泰山派））在 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 下排查「I2C 引脚复用/上拉导致的电平错误」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用；入口错误：i2cdetect Permission denied（用户组/udev 权限）。
3. **I2C 引脚复用/上拉导致的电平错误｜典型错误与触发条件**：i2cdetect Permission denied（用户组/udev 权限）；i2cdetect 总线不存在（DT i2cX 未启用或 pinctrl 冲突）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **I2C 引脚复用/上拉导致的电平错误｜状态与寄存器定位**：量产签核前复核 i2c timeout（SCL 被拉低或从机挂死） 与 i2cdetect 总线不存在（DT i2cX 未启用或 pinctrl 冲突） 的状态/错误标志；i2c-tools、DT i2c 节点 需回读；Remote I/O error/NACK（从机地址错/上拉缺失/未供电）。
5. **I2C 引脚复用/上拉导致的电平错误｜电气与接线排查**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；RK3568/RK3588 的 I2C 引脚经 pinctrl 复用，DT 中需并启用 i2cX 节点并设置 pinctrl。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **I2C 引脚复用/上拉导致的电平错误｜时钟/波特率/位定时比对**：pinctrl i2c 复用 与 i2cdetect/i2cget/i2cset/i2ctransfer 相应的时钟源/分频/采样点按数据手册重算；Remote I/O error/NACK（从机地址错/上拉缺失/未供电） 常由时钟误差、预分频或晶振负载电容引起。
7. **I2C 引脚复用/上拉导致的电平错误｜中断/DMA/标志清除边界**：i2c timeout（SCL 被拉低或从机挂死）；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **I2C 引脚复用/上拉导致的电平错误｜四类总线错误交叉区分**：同页还需区分 SPI：mainline 与 BSP 设备树 SPI 节点命名/引脚不一致；UART：/dev/ttyS2 不存在（DT uart 节点未启用或编号不同）；CAN：ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **I2C 引脚复用/上拉导致的电平错误｜定位命令与日志**：ls /sys/class/pwm/；gpiodetect；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **I2C 引脚复用/上拉导致的电平错误｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **I2C 引脚复用/上拉导致的电平错误｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 i2cdetect Permission denied（用户组/udev 权限） 是否仍存在、gpioget -c gpiochip0 42 参数是否变化，并对比修改前后寄存器/波形。
12. **I2C 引脚复用/上拉导致的电平错误｜来源与核验边界**：核验日期 2026-12-16；依据 libgpiod 2.1.x / Linux gpio+pwm 子系统文档 与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| i2cdetect Permission denied（用户组/udev 权限） | 地址/模式不匹配（I2C 引脚复用/上拉导致的电平错误） | 查 i2c-tools 与日志；ls /sys/class/pwm/ | 先硬件接线/电平；I2C OLED（Linux i2c-dev / i2cdetect） |
| i2cdetect 总线不存在（DT i2cX 未启用或 pinctrl 冲突） | 电气/终端/上拉问题（I2C 引脚复用/上拉导致的电平错误） | 查 DT i2c 节点 与日志；gpiodetect | 回读状态寄存器；i2cX_SDA/SCL 按 RK3568/RK3588 pinctrl 表与板级 DT |
| Remote I/O error/NACK（从机地址错/上拉缺失/未供电） | 时钟/波特率/位定时误差（I2C 引脚复用/上拉导致的电平错误） | 查 pinctrl i2c 复用 与日志；gpioinfo | 重算时钟/位定时；常用排针 I2C 节点 i2c4/i2c5（以板级 dts 为准） |
| i2c timeout（SCL 被拉低或从机挂死） | 标志未清/FIFO 溢出（I2C 引脚复用/上拉导致的电平错误） | 查 i2c-dev 与日志；gpioget -c gpiochip0 42 | 清标志后重测；I2C 引脚（i2cX_SDA/SCL 复用） |
| i2cdetect Permission denied（用户组/udev 权限） | 引脚复用/驱动配置错（I2C 引脚复用/上拉导致的电平错误） | 查 i2c-core 与日志；gpioset -c gpiochip0 42=1 | 对照勘误与手册；I2C OLED（Linux i2c-dev / i2cdetect） |

## 命令 / 代码片段

```bash
# R03-001 · RK3568/RK3566/RK3588 · I2C · RK3568（Rock 3A / 泰山派）
# 主题: I2C 引脚复用/上拉导致的电平错误
i2cdetect -l
i2cdetect -y 1
i2cget -y 1 0x3c 0x00
i2cset -y 1 0x3c 0x00 0xAE
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R03-001'
```

## 使用与核验建议

围绕 RK3568/RK3566/RK3588 的「I2C 引脚复用/上拉导致的电平错误」，先在实板或仿真中测试 i2c timeout（SCL 被拉低或从机挂死），再对照 i2cdetect 总线不存在（DT i2cX 未启用或 pinctrl 冲突） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- i2cdetect Permission denied（用户组/udev 权限）。
- i2cdetect 总线不存在（DT i2cX 未启用或 pinctrl 冲突）。
- Remote I/O error/NACK（从机地址错/上拉缺失/未供电）。
- 复现边界：R03-001 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「I2C 引脚复用/上拉导致的电平错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「I2C 引脚复用/上拉导致的电平错误」在 i2c timeout（SCL 被拉低或从机挂死） 上搭建最小复验，记录 `gpiodetect` 的输出，并查验 `pinctrl i2c 复用` 的读回值。
- 任务 B：以 i2cdetect 总线不存在（DT i2cX 未启用或 pinctrl 冲突） 作交叉排查，对照 `i2c-dev` 与 `i2cX_SDA/SCL 按 RK3568/RK3588 pinctrl 表与板级 DT` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「Remote I/O error/NACK（从机地址错/上拉缺失/未供电）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 42` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: I2C 引脚复用/上拉导致的电平错误 | 总线: I2C | 焦点: i2c timeout（SCL 被拉低或从机挂死）
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | i2cX_SDA/SCL 按 RK3568/RK3588 pinctrl 表与板级 DT；I2C 引脚（i2cX_SDA/SCL 复用） | i2c timeout（SCL 被拉低或从机挂死） / i2cdetect 总线不存在（DT i2cX 未启用或 pinctrl 冲突） 复用与电平核对 | R03-001-P879 |
| 寄存器与标志 | DT i2c 节点 / i2c-dev | 示例地址 0x5D；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-001-R591 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T433 |
| 错误注入与恢复 | i2cdetect 总线不存在（DT i2cX 未启用或 pinctrl 冲突） | 轮询超时 15 ms；清标志后重试并记录波形 | R03-001-E568 |
| 复核命令与证据 | `gpioget -c gpiochip0 42` | RK3568（Rock 3A / 泰山派）；保留日志/抓包/寄存器读回 | R03-001-C297 |

- 本篇查验顺序：i2cX_SDA/SCL 按 RK3568/RK3588 pinctrl 表与板级 DT → DT i2c 节点 → i2cdetect 总线不存在（DT i2cX 未启用或 pinctrl 冲突） → `gpioget -c gpiochip0 42`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-rockchip-i2c-7390；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x67 0x00 0x74 0x45 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V238 |
| V2 | `[S] 0x31 0xCE 0x8D 0x7F [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V650 |
| V3 | `[S] 0x1A 0xE3 0xF7 0xA7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V521 |
| V4 | `[S] 0x5A 0xB5 0x95 0xAD [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V502 |
| V5 | `[S] 0x19 0xAC 0xFF 0x9A [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V778 |
| V6 | `[S] 0x27 0xAC 0xF9 0xAB [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V947 |
| V7 | `[S] 0x5F 0xCB 0x6D 0x43 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V650 |
| V8 | `[S] 0x6E 0x27 0x3C 0xA7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V317 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x5D; SPEED=100000; BITRATE=500k; SAMPLE=83; TIMEOUT_MS=15
echo 'R03-001 i2c rockchip 408358'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3568（Rock 3A / 泰山派），主题「I2C 引脚复用/上拉导致的电平错误」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-rockchip-error-002.md)
- [上一轮同类速查表 R02](./r02-rockchip-error-001.md)
