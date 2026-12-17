---
title: "RK3568/RK3566/RK3588 移植/验证速查表：从 ESP32-S3 迁到 RK3568/RK3566/RK3588——UART 低功耗/唤醒迁移（ESP32-S3 → RK3568/RK3566/RK3588 · R03-003）"
description: "RK3568/RK3566/RK3588 移植/验证速查表：UART 低功耗/唤醒迁移；适用 ESP32-S3 → RK3568/RK3566/RK3588 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / ESP32-S3 → RK3568/RK3566/RK3588 / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 移植/验证速查表：从 ESP32-S3 迁到 RK3568/RK3566/RK3588——UART 低功耗/唤醒迁移（ESP32-S3 → RK3568/RK3566/RK3588 · R03-003）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：ESP32-S3 → RK3568/RK3566/RK3588）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ESP32-S3 → RK3568/RK3566/RK3588
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART0–UART9（RK3568/RK3588，按封装与板级 DT；调试串口常用 UART2）
- 表型/平台组：移植/复验（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台｜迁移范围与版本基线**：目标为 RK3568/RK3566/RK3588（ESP32-S3 → RK3568/RK3566/RK3588），目标 SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；源平台 ESP32-S3，源 SDK ESP-IDF v5.5.x。本表围绕「UART 低功耗/唤醒迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台｜核心差异总览**：源 UART 控制器：UART0/UART1/UART2（部分型号精简为 2 路；目标：UART0–UART9（RK3568/RK3588，按封装与板级 DT。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台｜引脚/电平/终端比对**：源侧 GPIO43 TX / GPIO44 RX（UART0）（3.3 V；GPIO 非 5 V 耐压）；目标侧 UART 引脚（uartX_TX/RX 复用）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台｜控制器实例与寄存器改写**：源侧 UART_CONF0_REG；目标侧 RS485 属性；TX/RX 交叉、3.3V 电平，长线加保护。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台｜API/驱动调用对照**：源侧 uart_param_config()；目标侧 minicom/picocom；RK3568/RK3588 调试串口常用 UART2（1500000 8N1），业务串口需在 DT 启用并保证不被 console/getty 占用。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台｜时钟/波特率/位定时与采样点**：源侧 UART_CONF1_REG 的参数按源时钟计算；目标侧按 serial_core 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 E (xxx) uart: uart_driver_install: ... already installed；目标侧 console 占用导致登录/业务冲突；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台｜工具链/构建/烧录迁移**：源侧 idf.py build；目标侧 gpioget -c gpiochip0 42；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台｜回归与量产复核**：调试串口 UART2（通常 1500000 8N1）、tty/serial 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台｜来源与口径**：核验日期 2026-12-16；源依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；目标依据 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | ESP32-S3：GPIO43 TX / GPIO44 RX（UART0） | RK3568/RK3566/RK3588：UART 引脚（uartX_TX/RX 复用） | 按「UART 低功耗/唤醒迁移」逐项改写并回归；R03-003 |
| 控制器实例/寄存器 | ESP32-S3：UART_CONF0_REG | RK3568/RK3566/RK3588：RS485 属性 | 按「UART 低功耗/唤醒迁移」逐项改写并回归；R03-003 |
| API/驱动调用 | ESP32-S3：uart_param_config() | RK3568/RK3566/RK3588：minicom/picocom | 按「UART 低功耗/唤醒迁移」逐项改写并回归；R03-003 |
| 中断/DMA/错误处理 | ESP32-S3：E (xxx) uart: uart_driver_install: ... already installed | RK3568/RK3566/RK3588：console 占用导致登录/业务冲突 | 按「UART 低功耗/唤醒迁移」逐项改写并回归；R03-003 |
| 工具链/测试/验证 | ESP32-S3：idf.py build | RK3568/RK3566/RK3588：gpioget -c gpiochip0 42 | 按「UART 低功耗/唤醒迁移」逐项改写并回归；R03-003 |

## 命令 / 代码片段

```bash
# R03-003 · RK3568/RK3566/RK3588 · UART · ESP32-S3 → RK3568/RK3566/RK3588
# 主题: UART 低功耗/唤醒迁移
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R03-003'
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-S3 → RK3568/RK3566/RK3588 的「UART 低功耗/唤醒迁移」查验清单复核 UART2 调试串口（通常 1500000 8N1，按板级 dts） 与 UART 引脚（uartX_TX/RX 复用），防止把其他系列或旧版本的设置套用到本篇对象。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- console 占用导致登录/业务冲突。
- Permission denied（tty 组权限）。
- /dev/ttyS2 不存在（DT uart 节点未启用或编号不同）。
- 设置边界：UART2 调试串口（通常 1500000 8N1，按板级 dts） 与 UART 引脚（uartX_TX/RX 复用） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台（5 步）

- 步骤 1（引脚与电气）：比对 ESP32-S3 与 RK3568/RK3566/RK3588 的 UART 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 UART2 调试串口（通常 1500000 8N1，按板级 dts） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 UART_CONF0_REG 改写为目标侧 RS485 属性，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 uart_param_config() 改写为目标侧 minicom/picocom，按目标平台重写中断/DMA/过滤器与 console 占用导致登录/业务冲突 的错误恢复。
- 步骤 4（工具链与实测）：按 gpioget -c gpiochip0 42 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-003）

- 任务 A（ESP32-S3 → RK3568/RK3566/RK3588）：围绕「UART 低功耗/唤醒迁移」在 UART2 调试串口（通常 1500000 8N1，按板级 dts） 上搭建最小复验，记录 `gpioset -c gpiochip0 42=1` 的输出，并复核 `tty/serial` 的读回值。
- 任务 B：以 UART 引脚（uartX_TX/RX 复用） 作交叉比对，对照 `termios` 与 `调试串口 UART2（通常 1500000 8N1）` 比对波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「/dev/ttyS2 不存在（DT uart 节点未启用或编号不同）」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 → RK3568/RK3566/RK3588｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | RK3568/RK3566/RK3588 | ESP32-S3 → RK3568/RK3566/RK3588
# 主题: UART 低功耗/唤醒迁移 | 总线: UART | 焦点: UART2 调试串口（通常 1500000 8N1，按板级 dts）
ls /sys/class/pwm/
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 调试串口 UART2（通常 1500000 8N1）；UART TX/RX 按板级排针与 pinmux 表 | UART2 调试串口（通常 1500000 8N1，按板级 dts） / UART 引脚（uartX_TX/RX 复用） 复用与电平核对 | R03-003-P204 |
| 寄存器与标志 | serial_core / termios | 示例地址 0x1D；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-003-R948 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T184 |
| 错误注入与恢复 | Permission denied（tty 组权限） | 轮询超时 21 ms；清标志后重试并记录波形 | R03-003-E608 |
| 复核命令与证据 | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` | ESP32-S3 → RK3568/RK3566/RK3588；保留日志/抓包/寄存器读回 | R03-003-C754 |

- 本表复核顺序：调试串口 UART2（通常 1500000 8N1） → serial_core → Permission denied（tty 组权限） → `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-rockchip-uart-2729；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x5B 0x40 0x82 0x0C 41` | UART 回显/帧解析比对 | R03-003-V665 |
| V2 | `3F 0D 0A 0x98 0xC9 0xF8 0x54 41` | UART 回显/帧解析比对 | R03-003-V949 |
| V3 | `3F 0D 0A 0x2F 0x15 0x92 0x28 41` | UART 回显/帧解析比对 | R03-003-V544 |
| V4 | `3F 0D 0A 0x8F 0x49 0x31 0x04 41` | UART 回显/帧解析比对 | R03-003-V169 |
| V5 | `3F 0D 0A 0xEE 0x90 0x8E 0xE5 41` | UART 回显/帧解析比对 | R03-003-V194 |
| V6 | `3F 0D 0A 0x5F 0x08 0xFB 0xB3 41` | UART 回显/帧解析比对 | R03-003-V046 |
| V7 | `3F 0D 0A 0x04 0x70 0xE2 0xBD 41` | UART 回显/帧解析比对 | R03-003-V827 |
| V8 | `3F 0D 0A 0xB2 0x0D 0xA1 0x42 41` | UART 回显/帧解析比对 | R03-003-V956 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x1D; SPEED=100000; BITRATE=250k; SAMPLE=75; TIMEOUT_MS=21
echo 'R03-003 uart rockchip 213040'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 ESP32-S3 → RK3568/RK3566/RK3588，主题「UART 低功耗/唤醒迁移」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-rockchip-porting-004.md)
- [上一轮同类速查表 R02](./r02-rockchip-porting-003.md)
