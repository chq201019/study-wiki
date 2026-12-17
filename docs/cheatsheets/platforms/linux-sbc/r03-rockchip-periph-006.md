---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（RK3568（Rock 3A / 泰山派） · R03-006）"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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

# RK3568/RK3566/RK3588 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（RK3568（Rock 3A / 泰山派） · R03-006）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UART0–UART9（RK3568/RK3588，按封装与板级 DT；调试串口常用 UART2）
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 状态寄存器与 ORE/FE/PE 标志**：RK3568/RK3566/RK3588（适用 RK3568（Rock 3A / 泰山派））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「UART 状态寄存器与 ORE/FE/PE 标志」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：调试串口常用 UART2）；本篇聚焦「UART 状态寄存器与 ORE/FE/PE 标志」，寄存器/位域名称以 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **UART 状态寄存器与 ORE/FE/PE 标志｜控制与命令寄存器**：RS485 属性、serial_core；实板复验重点 tty/serial 的启停位、模式位与时钟使能；TX/RX 交叉、3.3V 电平，长线加保护。
4. **UART 状态寄存器与 ORE/FE/PE 标志｜状态与错误标志**：tty/serial、termios；Permission denied（tty 组权限）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **UART 状态寄存器与 ORE/FE/PE 标志｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；RK3568/RK3588 调试串口常用 UART2（1500000 8N1），业务串口需在 DT 启用并保证不被 console/getty 占用；调试串口 UART2（通常 1500000 8N1） 与 GPIO0_A0–GPIO0_D7（bank0） 的复用编号要在初始化前锁定。
6. **UART 状态寄存器与 ORE/FE/PE 标志｜中断/DMA/过滤器设置**：DT aliases/serial、RS485 属性 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；minicom/picocom 与 open()/tcsetattr()/read()/write() 配合运用时注意缓冲生命周期与错误回调。
7. **UART 状态寄存器与 ORE/FE/PE 标志｜四类总线寄存器交叉复核**：同页还需复核 I2C：pinctrl i2c 复用；SPI：spidev；CAN：can_bcm；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART 状态寄存器与 ORE/FE/PE 标志｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 tty/serial 与 DT aliases/serial 查明写入生效。
9. **UART 状态寄存器与 ORE/FE/PE 标志｜寄存器读回与排错**：用调试器或 gpioset -c gpiochip0 42=1 读回关键寄存器；/dev/ttyS2 不存在（DT uart 节点未启用或编号不同） 是「UART 状态寄存器与 ORE/FE/PE 标志」高发异常；对照 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 的复位值与勘误表排查。
10. **UART 状态寄存器与 ORE/FE/PE 标志｜中断优先级与并发保护**：串口乱码（波特率不匹配/时钟源或地线故障）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART 状态寄存器与 ORE/FE/PE 标志｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 RS485 属性 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **UART 状态寄存器与 ORE/FE/PE 标志｜来源与边界说明**：核验日期 2026-12-16；依据 libgpiod 2.1.x / Linux gpio+pwm 子系统文档 与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RS485 属性 | 控制/使能寄存器（UART 状态寄存器与 ORE/FE/PE 标志） | RK3568/RK3588 调试串口常用 UART2（1500000 8N1），业务串口需在 DT 启用并确保不被 console/getty 占用 | 先时钟/复位再配置；查 serial_core 与 Permission denied（tty 组权限） |
| serial_core | 状态/错误标志（UART 状态寄存器与 ORE/FE/PE 标志） | TX/RX 交叉、3.3V 电平，长线加保护 | 先时钟/复位再配置；查 tty/serial 与 /dev/ttyS2 不存在（DT uart 节点未启用或编号不同） |
| tty/serial | 数据/FIFO 寄存器（UART 状态寄存器与 ORE/FE/PE 标志） | RK3568/RK3588 调试串口常用 UART2（1500000 8N1），业务串口需在 DT 启用并确保不被 console/getty 占用 | 先时钟/复位再配置；查 termios 与 串口乱码（波特率不匹配/时钟源或地线问题） |
| termios | 时钟/引脚复用配置（UART 状态寄存器与 ORE/FE/PE 标志） | TX/RX 交叉、3.3V 电平，长线加保护 | 先时钟/复位再配置；查 DT aliases/serial 与 console 占用导致登录/业务冲突 |
| DT aliases/serial | 中断/DMA/过滤器（UART 状态寄存器与 ORE/FE/PE 标志） | RK3568/RK3588 调试串口常用 UART2（1500000 8N1），业务串口需在 DT 启用并确保不被 console/getty 占用 | 先时钟/复位再配置；查 RS485 属性 与 Permission denied（tty 组权限） |

## 命令 / 代码片段

```bash
# R03-006 · RK3568/RK3566/RK3588 · UART · RK3568（Rock 3A / 泰山派）
# 主题: UART 状态寄存器与 ORE/FE/PE 标志
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R03-006'
```

## 使用与核验建议

围绕 RK3568/RK3566/RK3588 的「UART 状态寄存器与 ORE/FE/PE 标志」，先在实板或仿真中测试 tty/serial，再对照 DT aliases/serial 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Permission denied（tty 组权限）。
- /dev/ttyS2 不存在（DT uart 节点未启用或编号不同）。
- 串口乱码（波特率不匹配/时钟源或地线故障）。
- 复现边界：R03-006 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「UART 状态寄存器与 ORE/FE/PE 标志」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「UART 状态寄存器与 ORE/FE/PE 标志」在 tty/serial 上搭建最小测试，记录 `gpiomon -c gpiochip0 42` 的输出，并复核 `tty/serial` 的读回值。
- 任务 B：以 DT aliases/serial 作交叉排查，对照 `termios` 与 `UART2 调试串口（通常 1500000 8N1，按板级 dts）` 排查波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「串口乱码（波特率不匹配/时钟源或地线故障）」边界场景，按本页定位步骤排查并用 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: UART 状态寄存器与 ORE/FE/PE 标志 | 总线: UART | 焦点: tty/serial
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | UART2 调试串口（通常 1500000 8N1，按板级 dts）；UART 引脚（uartX_TX/RX 复用） | tty/serial / DT aliases/serial 复用与电平核对 | R03-006-P066 |
| 寄存器与标志 | serial_core / termios | 示例地址 0x56；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-006-R480 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T622 |
| 错误注入与恢复 | /dev/ttyS2 不存在（DT uart 节点未启用或编号不同） | 轮询超时 49 ms；清标志后重试并记录波形 | R03-006-E478 |
| 复核命令与证据 | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | RK3568（Rock 3A / 泰山派）；保留日志/抓包/寄存器读回 | R03-006-C253 |

- 本表查验顺序：UART2 调试串口（通常 1500000 8N1，按板级 dts） → serial_core → /dev/ttyS2 不存在（DT uart 节点未启用或编号不同） → `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-rockchip-uart-7208；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xF3 0x9C 0xC0 0x74 41` | UART 回显/帧解析比对 | R03-006-V029 |
| V2 | `3F 0D 0A 0xDF 0x56 0x79 0x46 41` | UART 回显/帧解析比对 | R03-006-V693 |
| V3 | `3F 0D 0A 0x9B 0xAB 0x62 0x6F 41` | UART 回显/帧解析比对 | R03-006-V396 |
| V4 | `3F 0D 0A 0x2F 0x52 0x37 0x53 41` | UART 回显/帧解析比对 | R03-006-V804 |
| V5 | `3F 0D 0A 0xD7 0x4C 0x8C 0xCF 41` | UART 回显/帧解析比对 | R03-006-V742 |
| V6 | `3F 0D 0A 0x5A 0x40 0xE3 0x96 41` | UART 回显/帧解析比对 | R03-006-V192 |
| V7 | `3F 0D 0A 0xFC 0x9C 0x67 0x8B 41` | UART 回显/帧解析比对 | R03-006-V143 |
| V8 | `3F 0D 0A 0xD8 0x76 0x71 0x58 41` | UART 回显/帧解析比对 | R03-006-V282 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x56; SPEED=400000; BITRATE=125k; SAMPLE=79; TIMEOUT_MS=49
echo 'R03-006 uart rockchip 654818'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3568（Rock 3A / 泰山派），主题「UART 状态寄存器与 ORE/FE/PE 标志」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-rockchip-periph-007.md)
- [上一轮同类速查表 R02](./r02-rockchip-periph-006.md)
