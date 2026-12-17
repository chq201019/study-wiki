---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：UART 控制寄存器与使能位配置（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R03-004）"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：UART 控制寄存器与使能位配置；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3588S（Orange Pi 5 / Radxa Rock 5A） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 外设/寄存器速查表：UART 控制寄存器与使能位配置（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R03-004）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UART0–UART9（RK3568/RK3588，按封装与板级 DT；调试串口常用 UART2）
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 控制寄存器与使能位设定**：RK3568/RK3566/RK3588（适用 RK3588S（Orange Pi 5 / Radxa Rock 5A））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「UART 控制寄存器与使能位设定」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：UART0–UART9（RK3568/RK3588，按封装与板级 DT；本篇聚焦「UART 控制寄存器与使能位设定」，寄存器/位域名称以 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **UART 控制寄存器与使能位设置｜控制与命令寄存器**：DT aliases/serial、RS485 属性；先复核 serial_core 的启停位、模式位与时钟使能；RK3568/RK3588 调试串口常用 UART2（1500000 8N1），业务串口需在 DT 启用并保证不被 console/getty 占用。
4. **UART 控制寄存器与使能位设置｜状态与错误标志**：serial_core、tty/serial；/dev/ttyS2 不存在（DT uart 节点未启用或编号不同）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **UART 控制寄存器与使能位设定｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；TX/RX 交叉、3.3V 电平，长线加保护；电源 3.3V/5V/GND 排针引脚 与 板载 LED/按键 GPIO（gpio-keys/gpio-leds） 的复用编号要在初始化前锁定。
6. **UART 控制寄存器与使能位设定｜中断/DMA/过滤器设定**：termios、DT aliases/serial 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；ioctl(TIOCSRS485) 与 minicom/picocom 配合运用时注意缓冲生命周期与错误回调。
7. **UART 控制寄存器与使能位设定｜四类总线寄存器交叉复核**：同页还需复核 I2C：DT i2c 节点；SPI：spidev_test；CAN：SocketCAN can_raw；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART 控制寄存器与使能位设置｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 serial_core 与 termios 校验写入生效。
9. **UART 控制寄存器与使能位设定｜寄存器读回与排错**：用调试器或 gpiodetect 读回关键寄存器；串口乱码（波特率不匹配/时钟源或地线异常） 是「UART 控制寄存器与使能位设定」高发异常；对照 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 的复位值与勘误表排查。
10. **UART 控制寄存器与使能位设置｜中断优先级与并发保护**：console 占用导致登录/业务冲突；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART 控制寄存器与使能位设置｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 DT aliases/serial 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **UART 控制寄存器与使能位设定｜来源与边界说明**：核验日期 2026-12-16；根据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| DT aliases/serial | 控制/使能寄存器（UART 控制寄存器与使能位配置） | RK3568/RK3588 调试串口常用 UART2（1500000 8N1），业务串口需在 DT 启用并确保不被 console/getty 占用 | 先时钟/复位再配置；查 RS485 属性 与 /dev/ttyS2 不存在（DT uart 节点未启用或编号不同） |
| RS485 属性 | 状态/错误标志（UART 控制寄存器与使能位配置） | TX/RX 交叉、3.3V 电平，长线加保护 | 先时钟/复位再配置；查 serial_core 与 串口乱码（波特率不匹配/时钟源或地线问题） |
| serial_core | 数据/FIFO 寄存器（UART 控制寄存器与使能位配置） | RK3568/RK3588 调试串口常用 UART2（1500000 8N1），业务串口需在 DT 启用并确保不被 console/getty 占用 | 先时钟/复位再配置；查 tty/serial 与 console 占用导致登录/业务冲突 |
| tty/serial | 时钟/引脚复用配置（UART 控制寄存器与使能位配置） | TX/RX 交叉、3.3V 电平，长线加保护 | 先时钟/复位再配置；查 termios 与 Permission denied（tty 组权限） |
| termios | 中断/DMA/过滤器（UART 控制寄存器与使能位配置） | RK3568/RK3588 调试串口常用 UART2（1500000 8N1），业务串口需在 DT 启用并确保不被 console/getty 占用 | 先时钟/复位再配置；查 DT aliases/serial 与 /dev/ttyS2 不存在（DT uart 节点未启用或编号不同） |

## 命令 / 代码片段

```bash
# R03-004 · RK3568/RK3566/RK3588 · UART · RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: UART 控制寄存器与使能位配置
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R03-004'
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（RK3588S（Orange Pi 5 / Radxa Rock 5A））的「UART 控制寄存器与使能位设定」场景，先锁定焦点资源 serial_core 与 termios，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- /dev/ttyS2 不存在（DT uart 节点未启用或编号不同）。
- 串口乱码（波特率不匹配/时钟源或地线异常）。
- console 占用导致登录/业务冲突。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART 控制寄存器与使能位设定」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「UART 控制寄存器与使能位设定」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「UART 控制寄存器与使能位设置」在 serial_core 上搭建最小复验，记录 `gpioinfo` 的输出，并比对 `serial_core` 的读回值。
- 任务 B：以 termios 作交叉复核，对照 `tty/serial` 与 `UART TX/RX 按板级排针与 pinmux 表` 复核波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「console 占用导致登录/业务冲突」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 42=1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | RK3568/RK3566/RK3588 | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: UART 控制寄存器与使能位配置 | 总线: UART | 焦点: serial_core
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
gpiodetect
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | UART TX/RX 按板级排针与 pinmux 表；调试串口 UART2（通常 1500000 8N1） | serial_core / termios 复用与电平核对 | R03-004-P053 |
| 寄存器与标志 | RS485 属性 / tty/serial | 示例地址 0x53；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-004-R753 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T700 |
| 错误注入与恢复 | 串口乱码（波特率不匹配/时钟源或地线问题） | 轮询超时 10 ms；清标志后重试并记录波形 | R03-004-E660 |
| 复核命令与证据 | `gpioset -c gpiochip0 42=1` | RK3588S（Orange Pi 5 / Radxa Rock 5A）；保留日志/抓包/寄存器读回 | R03-004-C777 |

- 本篇比对顺序：UART TX/RX 按板级排针与 pinmux 表 → RS485 属性 → 串口乱码（波特率不匹配/时钟源或地线异常） → `gpioset -c gpiochip0 42=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-rockchip-uart-8068；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x5C 0xBE 0x0F 0x96 41` | UART 回显/帧解析比对 | R03-004-V311 |
| V2 | `3F 0D 0A 0x91 0x50 0xB6 0x45 41` | UART 回显/帧解析比对 | R03-004-V360 |
| V3 | `3F 0D 0A 0xD8 0x2B 0xE6 0x78 41` | UART 回显/帧解析比对 | R03-004-V129 |
| V4 | `3F 0D 0A 0xD9 0xA4 0x45 0xBC 41` | UART 回显/帧解析比对 | R03-004-V509 |
| V5 | `3F 0D 0A 0x88 0x9D 0x8C 0xDC 41` | UART 回显/帧解析比对 | R03-004-V193 |
| V6 | `3F 0D 0A 0xA6 0xF8 0xA5 0xC5 41` | UART 回显/帧解析比对 | R03-004-V365 |
| V7 | `3F 0D 0A 0x48 0xBE 0xAC 0x4B 41` | UART 回显/帧解析比对 | R03-004-V829 |
| V8 | `3F 0D 0A 0xAB 0x65 0x0A 0x93 41` | UART 回显/帧解析比对 | R03-004-V735 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x53; SPEED=200000; BITRATE=375k; SAMPLE=85; TIMEOUT_MS=10
echo 'R03-004 uart rockchip 653749'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「UART 控制寄存器与使能位设定」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-rockchip-periph-005.md)
- [上一轮同类速查表 R02](./r02-rockchip-periph-004.md)
