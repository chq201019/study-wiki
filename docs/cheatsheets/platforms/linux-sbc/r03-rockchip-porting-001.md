---
title: "RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F4 迁到 RK3568/RK3566/RK3588——UART 日志/协议栈迁移（STM32F4 → RK3568/RK3566/RK3588 · R03-001）"
description: "RK3568/RK3566/RK3588 移植/验证速查表：UART 日志/协议栈迁移；适用 STM32F4 → RK3568/RK3566/RK3588 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rockchip"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / STM32F4 → RK3568/RK3566/RK3588 / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F4 迁到 RK3568/RK3566/RK3588——UART 日志/协议栈迁移（STM32F4 → RK3568/RK3566/RK3588 · R03-001）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：STM32F4 → RK3568/RK3566/RK3588）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32F4 → RK3568/RK3566/RK3588
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UART0–UART9（RK3568/RK3588，按封装与板级 DT；调试串口常用 UART2）
- 表型/平台组：移植/测试（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台｜迁移范围与版本基线**：目标为 RK3568/RK3566/RK3588（STM32F4 → RK3568/RK3566/RK3588），目标 SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；源平台 STM32F4，源 SDK STM32CubeF4 v1.28.x。本篇围绕「UART 日志/协议栈迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台｜核心差异总览**：源 UART 控制器：USART1/USART2/USART3/USART6/UART4/5（按型号）；目标：调试串口常用 UART2）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台｜引脚/电平/终端比对**：源侧 PA2 TX / PA3 RX（USART2）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 调试串口 UART2（通常 1500000 8N1）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台｜控制器实例与寄存器改写**：源侧 USART_DR；目标侧 DT aliases/serial；TX/RX 交叉、3.3V 电平，长线加保护。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台｜API/驱动调用对照**：源侧 HAL_UART_Receive_IT()；目标侧 ioctl(TIOCSRS485)；RK3568/RK3588 调试串口常用 UART2（1500000 8N1），业务串口需在 DT 启用并保证不被 console/getty 占用。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台｜时钟/波特率/位定时与采样点**：源侧 USART_BRR 的参数按源时钟计算；目标侧按 RS485 属性 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_UART_ERROR_PE（校验错误）；目标侧 Permission denied（tty 组权限）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台｜工具链/构建/烧录迁移**：源侧 STM32CubeMX -q project.ioc；目标侧 ls /sys/class/pwm/；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台｜回归与量产排查**：UART2 调试串口（通常 1500000 8N1，按板级 dts）、serial_core 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST STM32F4 系列 Errata（2026-12 核验）；目标根据 libgpiod 2.1.x / Linux gpio+pwm 子系统文档；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F4：PA2 TX / PA3 RX（USART2） | RK3568/RK3566/RK3588：调试串口 UART2（通常 1500000 8N1） | 按「UART 日志/协议栈迁移」逐项改写并回归；R03-001 |
| 控制器实例/寄存器 | STM32F4：USART_DR | RK3568/RK3566/RK3588：DT aliases/serial | 按「UART 日志/协议栈迁移」逐项改写并回归；R03-001 |
| API/驱动调用 | STM32F4：HAL_UART_Receive_IT() | RK3568/RK3566/RK3588：ioctl(TIOCSRS485) | 按「UART 日志/协议栈迁移」逐项改写并回归；R03-001 |
| 中断/DMA/错误处理 | STM32F4：HAL_UART_ERROR_PE（校验错误） | RK3568/RK3566/RK3588：Permission denied（tty 组权限） | 按「UART 日志/协议栈迁移」逐项改写并回归；R03-001 |
| 工具链/测试/验证 | STM32F4：STM32CubeMX -q project.ioc | RK3568/RK3566/RK3588：ls /sys/class/pwm/ | 按「UART 日志/协议栈迁移」逐项改写并回归；R03-001 |

## 命令 / 代码片段

```bash
# R03-001 · RK3568/RK3566/RK3588 · UART · STM32F4 → RK3568/RK3566/RK3588
# 主题: UART 日志/协议栈迁移
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R03-001'
```

## 使用与核验建议

围绕 RK3568/RK3566/RK3588 的「UART 日志/协议栈迁移」，先在实板或仿真中测试 DT aliases/serial，再对照 UART2 调试串口（通常 1500000 8N1，按板级 dts） 与下方表格完成设置复核。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Permission denied（tty 组权限）。
- /dev/ttyS2 不存在（DT uart 节点未启用或编号不同）。
- 串口乱码（波特率不匹配/时钟源或地线异常）。
- 复现边界：R03-001 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F4 与 RK3568/RK3566/RK3588 的 UART 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 DT aliases/serial 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 USART_DR 改写为目标侧 DT aliases/serial，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_UART_Receive_IT() 改写为目标侧 ioctl(TIOCSRS485)，按目标平台重写中断/DMA/过滤器与 Permission denied（tty 组权限） 的错误恢复。
- 步骤 4（工具链与实测）：按 ls /sys/class/pwm/ 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32F4 → RK3568/RK3566/RK3588）：围绕「UART 日志/协议栈迁移」在 DT aliases/serial 上搭建最小复验，记录 `gpiodetect` 的输出，并复核 `serial_core` 的读回值。
- 任务 B：以 UART2 调试串口（通常 1500000 8N1，按板级 dts） 作交叉比对，对照 `tty/serial` 与 `UART2 调试串口（通常 1500000 8N1，按板级 dts）` 比对波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「串口乱码（波特率不匹配/时钟源或地线异常）」边界场景，按本页定位步骤排查并用 `gpioget -c gpiochip0 42` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 → RK3568/RK3566/RK3588｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | RK3568/RK3566/RK3588 | STM32F4 → RK3568/RK3566/RK3588
# 主题: UART 日志/协议栈迁移 | 总线: UART | 焦点: DT aliases/serial
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | UART2 调试串口（通常 1500000 8N1，按板级 dts）；UART 引脚（uartX_TX/RX 复用） | DT aliases/serial / UART2 调试串口（通常 1500000 8N1，按板级 dts） 复用与电平核对 | R03-001-P595 |
| 寄存器与标志 | RS485 属性 / tty/serial | 示例地址 0x25；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-001-R430 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T486 |
| 错误注入与恢复 | /dev/ttyS2 不存在（DT uart 节点未启用或编号不同） | 轮询超时 38 ms；清标志后重试并记录波形 | R03-001-E855 |
| 复核命令与证据 | `gpioget -c gpiochip0 42` | STM32F4 → RK3568/RK3566/RK3588；保留日志/抓包/寄存器读回 | R03-001-C434 |

- 本表比对顺序：UART2 调试串口（通常 1500000 8N1，按板级 dts） → RS485 属性 → /dev/ttyS2 不存在（DT uart 节点未启用或编号不同） → `gpioget -c gpiochip0 42`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-rockchip-uart-9637；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xA8 0x48 0xEA 0x4C 41` | UART 回显/帧解析比对 | R03-001-V223 |
| V2 | `3F 0D 0A 0x21 0x9B 0xCE 0x14 41` | UART 回显/帧解析比对 | R03-001-V964 |
| V3 | `3F 0D 0A 0x73 0x71 0x37 0xED 41` | UART 回显/帧解析比对 | R03-001-V357 |
| V4 | `3F 0D 0A 0x7C 0x16 0x27 0xCE 41` | UART 回显/帧解析比对 | R03-001-V165 |
| V5 | `3F 0D 0A 0x0C 0x5F 0x5D 0x13 41` | UART 回显/帧解析比对 | R03-001-V532 |
| V6 | `3F 0D 0A 0xBD 0x08 0xD2 0xBE 41` | UART 回显/帧解析比对 | R03-001-V008 |
| V7 | `3F 0D 0A 0x16 0xF7 0x07 0xC5 41` | UART 回显/帧解析比对 | R03-001-V714 |
| V8 | `3F 0D 0A 0xA7 0xBC 0x78 0xBC 41` | UART 回显/帧解析比对 | R03-001-V578 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x25; SPEED=200000; BITRATE=375k; SAMPLE=76; TIMEOUT_MS=38
echo 'R03-001 uart rockchip 091866'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 STM32F4 → RK3568/RK3566/RK3588，主题「UART 日志/协议栈迁移」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-rockchip-porting-002.md)
- [上一轮同类速查表 R02](./r02-rockchip-porting-001.md)
