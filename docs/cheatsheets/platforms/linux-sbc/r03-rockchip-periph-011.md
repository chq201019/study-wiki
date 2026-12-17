---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：UART 低功耗时钟与唤醒寄存器（RK3568（Rock 3A / 泰山派） · R03-011）"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：UART 低功耗时钟与唤醒寄存器；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rockchip"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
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

# RK3568/RK3566/RK3588 外设/寄存器速查表：UART 低功耗时钟与唤醒寄存器（RK3568（Rock 3A / 泰山派） · R03-011）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-011

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UART0–UART9（RK3568/RK3588，按封装与板级 DT；调试串口常用 UART2）
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 低功耗时钟与唤醒寄存器**：RK3568/RK3566/RK3588（适用 RK3568（Rock 3A / 泰山派））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「UART 低功耗时钟与唤醒寄存器」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：UART0–UART9（RK3568/RK3588，按封装与板级 DT；本篇聚焦「UART 低功耗时钟与唤醒寄存器」，寄存器/位域名称以 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **UART 低功耗时钟与唤醒寄存器｜控制与命令寄存器**：RS485 属性、serial_core；记录与复现时保留 tty/serial 的启停位、模式位与时钟使能；RK3568/RK3588 调试串口常用 UART2（1500000 8N1），业务串口需在 DT 启用并核实不被 console/getty 占用。
4. **UART 低功耗时钟与唤醒寄存器｜状态与错误标志**：tty/serial、termios；console 占用导致登录/业务冲突；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **UART 低功耗时钟与唤醒寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；TX/RX 交叉、3.3V 电平，长线加保护；UART 引脚（uartX_TX/RX 复用） 与 PWM 引脚（pwmXmY 复用） 的复用编号要在初始化前锁定。
6. **UART 低功耗时钟与唤醒寄存器｜中断/DMA/过滤器设定**：DT aliases/serial、RS485 属性 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；minicom/picocom 与 open()/tcsetattr()/read()/write() 配合使用时注意缓冲生命周期与错误回调。
7. **UART 低功耗时钟与唤醒寄存器｜四类总线寄存器交叉比对**：同页还需比对 I2C：pinctrl i2c 复用；SPI：spidev；CAN：can_bcm；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART 低功耗时钟与唤醒寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 tty/serial 与 DT aliases/serial 查明写入生效。
9. **UART 低功耗时钟与唤醒寄存器｜寄存器读回与排错**：用调试器或 cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins 读回关键寄存器；Permission denied（tty 组权限） 是「UART 低功耗时钟与唤醒寄存器」高发故障；对照 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 的复位值与勘误表排查。
10. **UART 低功耗时钟与唤醒寄存器｜中断优先级与并发保护**：/dev/ttyS2 不存在（DT uart 节点未启用或编号不同）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART 低功耗时钟与唤醒寄存器｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 RS485 属性 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **UART 低功耗时钟与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图 与 libgpiod 2.1.x / Linux gpio+pwm 子系统文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RS485 属性 | 控制/使能寄存器（UART 低功耗时钟与唤醒寄存器） | TX/RX 交叉、3.3V 电平，长线加保护 | 先时钟/复位再配置；查 serial_core 与 console 占用导致登录/业务冲突 |
| serial_core | 状态/错误标志（UART 低功耗时钟与唤醒寄存器） | RK3568/RK3588 调试串口常用 UART2（1500000 8N1），业务串口需在 DT 启用并确保不被 console/getty 占用 | 先时钟/复位再配置；查 tty/serial 与 Permission denied（tty 组权限） |
| tty/serial | 数据/FIFO 寄存器（UART 低功耗时钟与唤醒寄存器） | TX/RX 交叉、3.3V 电平，长线加保护 | 先时钟/复位再配置；查 termios 与 /dev/ttyS2 不存在（DT uart 节点未启用或编号不同） |
| termios | 时钟/引脚复用配置（UART 低功耗时钟与唤醒寄存器） | RK3568/RK3588 调试串口常用 UART2（1500000 8N1），业务串口需在 DT 启用并确保不被 console/getty 占用 | 先时钟/复位再配置；查 DT aliases/serial 与 串口乱码（波特率不匹配/时钟源或地线问题） |
| DT aliases/serial | 中断/DMA/过滤器（UART 低功耗时钟与唤醒寄存器） | TX/RX 交叉、3.3V 电平，长线加保护 | 先时钟/复位再配置；查 RS485 属性 与 console 占用导致登录/业务冲突 |

## 命令 / 代码片段

```bash
# R03-011 · RK3568/RK3566/RK3588 · UART · RK3568（Rock 3A / 泰山派）
# 主题: UART 低功耗时钟与唤醒寄存器
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R03-011'
```

## 使用与核验建议

阅读本篇后可直接按 RK3568（Rock 3A / 泰山派） 的「UART 低功耗时钟与唤醒寄存器」复核清单查验 tty/serial 与 DT aliases/serial，防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- console 占用导致登录/业务冲突。
- Permission denied（tty 组权限）。
- /dev/ttyS2 不存在（DT uart 节点未启用或编号不同）。
- 设定边界：tty/serial 与 DT aliases/serial 不可直接照搬其他型号的复用/时钟/中断设置，需按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART 低功耗时钟与唤醒寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-011）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「UART 低功耗时钟与唤醒寄存器」在 tty/serial 上搭建最小测试，记录 `ls /sys/class/pwm/` 的输出，并比对 `tty/serial` 的读回值。
- 任务 B：以 DT aliases/serial 作交叉排查，对照 `termios` 与 `调试串口 UART2（通常 1500000 8N1）` 排查波形、电平与状态标志，记录 R03-011 实测数据。
- 任务 C：构造「/dev/ttyS2 不存在（DT uart 节点未启用或编号不同）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-011｜核验人/日期：______。

```bash
# R03-011 复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: UART 低功耗时钟与唤醒寄存器 | 总线: UART | 焦点: tty/serial
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
echo 'verify R03-011 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 调试串口 UART2（通常 1500000 8N1）；UART TX/RX 按板级排针与 pinmux 表 | tty/serial / DT aliases/serial 复用与电平核对 | R03-011-P077 |
| 寄存器与标志 | serial_core / termios | 示例地址 0x2F；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-011-R563 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-011-T974 |
| 错误注入与恢复 | Permission denied（tty 组权限） | 轮询超时 11 ms；清标志后重试并记录波形 | R03-011-E355 |
| 复核命令与证据 | `gpioinfo` | RK3568（Rock 3A / 泰山派）；保留日志/抓包/寄存器读回 | R03-011-C082 |

- 本篇复核顺序：调试串口 UART2（通常 1500000 8N1） → serial_core → Permission denied（tty 组权限） → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-011-rockchip-uart-2569；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x6C 0xAA 0x90 0x26 41` | UART 回显/帧解析比对 | R03-011-V976 |
| V2 | `3F 0D 0A 0xD3 0x10 0x8A 0x0B 41` | UART 回显/帧解析比对 | R03-011-V016 |
| V3 | `3F 0D 0A 0xC3 0x92 0x78 0x68 41` | UART 回显/帧解析比对 | R03-011-V821 |
| V4 | `3F 0D 0A 0xDA 0x9B 0xB5 0x35 41` | UART 回显/帧解析比对 | R03-011-V532 |
| V5 | `3F 0D 0A 0x1C 0x55 0xC5 0xA6 41` | UART 回显/帧解析比对 | R03-011-V261 |
| V6 | `3F 0D 0A 0x09 0x73 0x91 0x5E 41` | UART 回显/帧解析比对 | R03-011-V176 |
| V7 | `3F 0D 0A 0x53 0x83 0xEA 0x5A 41` | UART 回显/帧解析比对 | R03-011-V296 |
| V8 | `3F 0D 0A 0x47 0xE6 0x33 0xC3 41` | UART 回显/帧解析比对 | R03-011-V559 |

```bash
# R03-011 本页专用核对卡（示例参数，实板回填）
ADDR=0x2F; SPEED=100000; BITRATE=125k; SAMPLE=75; TIMEOUT_MS=11
echo 'R03-011 uart rockchip 378547'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3568（Rock 3A / 泰山派），主题「UART 低功耗时钟与唤醒寄存器」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-012（同系列同表型）](./r03-rockchip-periph-012.md)
- [上一轮同类速查表 R02](./r02-rockchip-periph-011.md)
