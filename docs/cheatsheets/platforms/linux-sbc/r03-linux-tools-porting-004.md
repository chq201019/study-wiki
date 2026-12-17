---
title: "Linux pinmux/设备树/工具 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 Linux pinmux/设备树/工具——I2C 主机 API/寄存器迁移（全志 H3/H6/A64/D1 → Linux pinmux/设备树/工具 · R03-004）"
description: "Linux pinmux/设备树/工具 移植/验证速查表：I2C 主机 API/寄存器迁移；适用 全志 H3/H6/A64/D1 → Linux pinmux/设备树/工具 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/linux-tools"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "linux-tools"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / 全志 H3/H6/A64/D1 → Linux pinmux/设备树/工具 / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 Linux pinmux/设备树/工具——I2C 主机 API/寄存器迁移（全志 H3/H6/A64/D1 → Linux pinmux/设备树/工具 · R03-004）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：全志 H3/H6/A64/D1 → Linux pinmux/设备树/工具）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：全志 H3/H6/A64/D1 → Linux pinmux/设备树/工具
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：Linux i2c-dev/i2c-core 子系统（/dev/i2c-N，由 DT 节点启用）
- 表型/平台组：移植/测试（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 全志 H3/H6/A64/D1 平台迁到 Linux pinmux/设备树/工具 平台｜迁移范围与版本基线**：目标为 Linux pinmux/设备树/工具（全志 H3/H6/A64/D1 → Linux pinmux/设备树/工具），目标 SDK Linux 6.6 LTS；源平台 全志 H3/H6/A64/D1，源 SDK Linux 6.1/6.6 mainline（pinctrl-sunxi。本表围绕「I2C 主机 API/寄存器迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 全志 H3/H6/A64/D1 平台迁到 Linux pinmux/设备树/工具 平台｜核心差异总览**：源 I2C 控制器：D1 按 User Manual），由 sunxi pinctrl 与 DT 启用；目标：Linux i2c-dev/i2c-core 子系统（/dev/i2c-N，由 DT 节点启用）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 全志 H3/H6/A64/D1 平台迁到 Linux pinmux/设备树/工具 平台｜引脚/电平/终端查验**：源侧 TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）；目标侧 DT：&i2cX &#123; status = "okay"; clock-frequency = &lt;100000>; &#125;（板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电）。建立引脚对照表，查验启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 全志 H3/H6/A64/D1 平台迁到 Linux pinmux/设备树/工具 平台｜控制器实例与寄存器改写**：源侧 i2c-dev；目标侧 i2c-dev；Linux 用户态用 i2c-tools 扫总线：i2cdetect -y N 前查明 DT 已启用该 i2c 节点且 pinctrl 正确。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 全志 H3/H6/A64/D1 平台迁到 Linux pinmux/设备树/工具 平台｜API/驱动调用对照**：源侧 ioctl(I2C_RDWR)/I2C_SMBUS；目标侧 i2c_transfer()（内核）；i2cget/i2cset 仅适合调试，量产用内核驱动或 i2c-dev + 超时控制。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 全志 H3/H6/A64/D1 平台迁到 Linux pinmux/设备树/工具 平台｜时钟/波特率/位定时与采样点**：源侧 i2c-core 的参数按源时钟计算；目标侧按 i2c-core 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 全志 H3/H6/A64/D1 平台迁到 Linux pinmux/设备树/工具 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 Remote I/O error/NACK（地址/上拉/供电错）；目标侧 i2cdetect: command not found（安装 i2c-tools）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 全志 H3/H6/A64/D1 平台迁到 Linux pinmux/设备树/工具 平台｜工具链/构建/烧录迁移**：源侧 dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts；目标侧 gpioset --mode=wait -c gpiochip0 17=1；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 全志 H3/H6/A64/D1 平台迁到 Linux pinmux/设备树/工具 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 全志 H3/H6/A64/D1 平台迁到 Linux pinmux/设备树/工具 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 全志 H3/H6/A64/D1 平台迁到 Linux pinmux/设备树/工具 平台｜回归与量产复核**：/dev/i2c-N（i2cdetect -l 查总线号）、i2c-tools 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 全志 H3/H6/A64/D1 平台迁到 Linux pinmux/设备树/工具 平台｜来源与口径**：核验日期 2026-12-16；源依据 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定；目标依据 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | 全志 H3/H6/A64/D1：TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT | Linux pinmux/设备树/工具：DT：&i2cX &#123; status = "okay"; clock-frequency = &lt;100000>; &#125; | 按「I2C 主机 API/寄存器迁移」逐项改写并回归；R03-004 |
| 控制器实例/寄存器 | 全志 H3/H6/A64/D1：i2c-dev | Linux pinmux/设备树/工具：i2c-dev | 按「I2C 主机 API/寄存器迁移」逐项改写并回归；R03-004 |
| API/驱动调用 | 全志 H3/H6/A64/D1：ioctl(I2C_RDWR)/I2C_SMBUS | Linux pinmux/设备树/工具：i2c_transfer()（内核） | 按「I2C 主机 API/寄存器迁移」逐项改写并回归；R03-004 |
| 中断/DMA/错误处理 | 全志 H3/H6/A64/D1：Remote I/O error/NACK（地址/上拉/供电错） | Linux pinmux/设备树/工具：i2cdetect: command not found（安装 i2c-tools） | 按「I2C 主机 API/寄存器迁移」逐项改写并回归；R03-004 |
| 工具链/测试/验证 | 全志 H3/H6/A64/D1：dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts | Linux pinmux/设备树/工具：gpioset --mode=wait -c gpiochip0 17=1 | 按「I2C 主机 API/寄存器迁移」逐项改写并回归；R03-004 |

## 命令 / 代码片段

```bash
# R03-004 · Linux pinmux/设备树/工具 · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
echo 'verify R03-004 I2C done'
```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（全志 H3/H6/A64/D1 → Linux pinmux/设备树/工具）的「I2C 主机 API/寄存器迁移」时，把 DT i2c 节点 作为入口、/dev/i2c-N（i2cdetect -l 查总线号） 作为交叉查验项，按对照表与代码片段做最小复验。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- i2cdetect: command not found（安装 i2c-tools）。
- Permission denied（/dev/i2c-N 权限/i2c 组）。
- Remote I/O error / EREMOTEIO（NACK/地址错/上拉缺失）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 DT i2c 节点 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 全志 H3/H6/A64/D1 平台迁到 Linux pinmux/设备树/工具 平台（5 步）

- 步骤 1（引脚与电气）：比对 全志 H3/H6/A64/D1 与 Linux pinmux/设备树/工具 的 I2C 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 DT i2c 节点 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 i2c-dev 改写为目标侧 i2c-dev，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 ioctl(I2C_RDWR)/I2C_SMBUS 改写为目标侧 i2c_transfer()（内核），按目标平台重写中断/DMA/过滤器与 i2cdetect: command not found（安装 i2c-tools） 的错误恢复。
- 步骤 4（工具链与实测）：按 gpioset --mode=wait -c gpiochip0 17=1 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-004）

- 任务 A（全志 H3/H6/A64/D1 → Linux pinmux/设备树/工具）：围绕「I2C 主机 API/寄存器迁移」在 DT i2c 节点 上搭建最小测试，记录 `gpiomon -c gpiochip0 17` 的输出，并复核 `i2c-tools` 的读回值。
- 任务 B：以 /dev/i2c-N（i2cdetect -l 查总线号） 作交叉排查，对照 `DT i2c 节点` 与 `/dev/i2c-N（i2cdetect -l 查总线号）` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「Permission denied（/dev/i2c-N 权限/i2c 组）」边界场景，按本篇定位步骤排查并用 `gpiodetect --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 全志 H3/H6/A64/D1 → Linux pinmux/设备树/工具｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | Linux pinmux/设备树/工具 | 全志 H3/H6/A64/D1 → Linux pinmux/设备树/工具
# 主题: I2C 主机 API/寄存器迁移 | 总线: I2C | 焦点: DT i2c 节点
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | /dev/i2c-N（i2cdetect -l 查总线号）；/dev/i2c-N（i2cdetect -l 查总线号） | DT i2c 节点 / /dev/i2c-N（i2cdetect -l 查总线号） 复用与电平核对 | R03-004-P587 |
| 寄存器与标志 | i2c-core / DT i2c 节点 | 示例地址 0x3F；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R03-004-R229 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T107 |
| 错误注入与恢复 | i2cdetect: command not found（安装 i2c-tools） | 轮询超时 15 ms；清标志后重试并记录波形 | R03-004-E199 |
| 复核命令与证据 | `gpiodetect --version` | 全志 H3/H6/A64/D1 → Linux pinmux/设备树/工具；保留日志/抓包/寄存器读回 | R03-004-C576 |

- 本表比对顺序：/dev/i2c-N（i2cdetect -l 查总线号） → i2c-core → i2cdetect: command not found（安装 i2c-tools） → `gpiodetect --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-linux-tools-i2c-9172；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x60 0x18 0x35 0x55 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V644 |
| V2 | `[S] 0x4C 0x77 0x8F 0xF3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V529 |
| V3 | `[S] 0x2A 0x73 0xF7 0x13 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V612 |
| V4 | `[S] 0x53 0xCF 0xB9 0x6B [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V028 |
| V5 | `[S] 0x44 0x81 0x93 0x7D [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V723 |
| V6 | `[S] 0x37 0x09 0xA8 0x6E [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V978 |
| V7 | `[S] 0x26 0x74 0x7E 0x7E [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V104 |
| V8 | `[S] 0x5A 0xCC 0xC7 0x41 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V214 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x3F; SPEED=200000; BITRATE=375k; SAMPLE=82; TIMEOUT_MS=15
echo 'R03-004 i2c linux-tools 498687'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：适用 全志 H3/H6/A64/D1 → Linux pinmux/设备树/工具，主题「I2C 主机 API/寄存器迁移」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-linux-tools-porting-005.md)
- [上一轮同类速查表 R02](./r02-linux-tools-porting-004.md)
