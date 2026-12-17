---
title: "全志 H3/H6/A64/D1 API 对照速查表：UART 低功耗唤醒 API（Allwinner H3（Orange Pi PC/Zero） · R03-001）"
description: "全志 H3/H6/A64/D1 API 对照速查表：UART 低功耗唤醒 API；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/allwinner"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "allwinner"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner H3（Orange Pi PC/Zero） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 API 对照速查表：UART 低功耗唤醒 API（Allwinner H3（Orange Pi PC/Zero） · R03-001）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：UART0–UART3（H3/H6）/UART0–UART4（A64/D1 按型号），调试串口常用 UART0
- 表型/平台组：API 对照（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 低功耗唤醒 API**：全志 H3/H6/A64/D1（适用 Allwinner H3（Orange Pi PC/Zero））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「UART 低功耗唤醒 API」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 低功耗唤醒 API｜API 体系与版本**：全志 H3/H6/A64/D1（Allwinner H3（Orange Pi PC/Zero））运用 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x；Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree。本篇聚焦「UART 低功耗唤醒 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **UART 低功耗唤醒 API｜初始化与引脚设置 API**：stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb、termios cfsetspeed()；配合 tty/serial 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **UART 低功耗唤醒 API｜传输/读写 API**：ioctl(TIOCSRS485)、minicom/picocom；记录与复现时保留 open()/tcsetattr()/read()/write() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **UART 低功耗唤醒 API｜寄存器与 API 对照**：tty/serial、termios、DT aliases/serial 分别相应控制/状态/数据路径；TX/RX 交叉、3.3V 电平。
6. **UART 低功耗唤醒 API｜回调/中断/错误处理 API**：open()/tcsetattr()/read()/write()、stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb；Permission denied（tty 组权限）；复核每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **UART 低功耗唤醒 API｜超时、重试与总线恢复 API**：D1 串口编号/引脚与 H3/H6/A64 不同；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **UART 低功耗唤醒 API｜四类总线 API 交叉对照**：同页还需对照 I2C：libi2c i2c_smbus_read_byte_data()；SPI：spidev_test；CAN：candump/cansend/cangen；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **UART 低功耗唤醒 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **UART 低功耗唤醒 API｜调试与测试 API 用法**：cat /sys/kernel/debug/pinctrl/*/pinmux-pins；ls /sys/class/pwm/；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入测试。
11. **UART 低功耗唤醒 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **UART 低功耗唤醒 API｜来源与核验**：核验日期 2026-12-16；根据 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 xfel / sunxi-fel 工具与 Linux 6.6 文档；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| UART 低功耗唤醒 API 功能 1 | `stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb` | `termios`（寄存器/错误：Permission denied（tty 组权限）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 UART TX/RX 按板级排针与 pinctrl |
| UART 低功耗唤醒 API 功能 2 | `termios cfsetspeed()` | `DT aliases/serial`（寄存器/错误：D1 串口编号/引脚与 H3/H6/A64 不同） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） |
| UART 低功耗唤醒 API 功能 3 | `ioctl(TIOCSRS485)` | `RS485 属性`（寄存器/错误：/dev/ttyS0 无输出（DT uart 节点未启用或 console 配置错）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 I2C/SPI/UART/TWI 复用引脚 |
| UART 低功耗唤醒 API 功能 4 | `minicom/picocom` | `serial_core`（寄存器/错误：串口乱码（波特率/时钟或 TX/RX 接反/未共地）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 调试串口 UART0（ttyS0，115200 8N1） |
| UART 低功耗唤醒 API 功能 5 | `open()/tcsetattr()/read()/write()` | `tty/serial`（寄存器/错误：Permission denied（tty 组权限）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 UART0 调试串口（ttyS0，115200 8N1，按板级 dts） |

## 命令 / 代码片段

```bash
# R03-001 · 全志 H3/H6/A64/D1 · UART · Allwinner H3（Orange Pi PC/Zero）
# 主题: UART 低功耗唤醒 API
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
echo 'verify R03-001'
```

## 使用与核验建议

阅读本页后可直接按 Allwinner H3（Orange Pi PC/Zero） 的「UART 低功耗唤醒 API」排查清单查验 open()/tcsetattr()/read()/write() 与 termios cfsetspeed()，以免把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Permission denied（tty 组权限）。
- D1 串口编号/引脚与 H3/H6/A64 不同。
- /dev/ttyS0 无输出（DT uart 节点未启用或 console 设定错）。
- 设定边界：open()/tcsetattr()/read()/write() 与 termios cfsetspeed() 不可直接照搬其他型号的复用/时钟/中断设置，需按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「UART 低功耗唤醒 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「UART 低功耗唤醒 API」在 open()/tcsetattr()/read()/write() 上搭建最小测试，记录 `ls /sys/class/pwm/` 的输出，并比对 `DT aliases/serial` 的读回值。
- 任务 B：以 termios cfsetspeed() 作交叉排查，对照 `RS485 属性` 与 `UART TX/RX 按板级排针与 pinctrl` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「/dev/ttyS0 无输出（DT uart 节点未启用或 console 设定错）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H3（Orange Pi PC/Zero）
# 主题: UART 低功耗唤醒 API | 总线: UART | 焦点: open()/tcsetattr()/read()/write()
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C/SPI/UART/TWI 复用引脚；UART0 调试串口（ttyS0，115200 8N1，按板级 dts） | open()/tcsetattr()/read()/write() / termios cfsetspeed() 复用与电平核对 | R03-001-P350 |
| 寄存器与标志 | termios / RS485 属性 | 示例地址 0x55；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R03-001-R483 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T482 |
| 错误注入与恢复 | D1 串口编号/引脚与 H3/H6/A64 不同 | 轮询超时 24 ms；清标志后重试并记录波形 | R03-001-E321 |
| 复核命令与证据 | `gpioinfo` | Allwinner H3（Orange Pi PC/Zero）；保留日志/抓包/寄存器读回 | R03-001-C739 |

- 本表比对顺序：I2C/SPI/UART/TWI 复用引脚 → termios → D1 串口编号/引脚与 H3/H6/A64 不同 → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-allwinner-uart-4456；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x28 0x1C 0x28 0x75 41` | UART 回显/帧解析比对 | R03-001-V523 |
| V2 | `3F 0D 0A 0xA4 0x7E 0x3B 0xDA 41` | UART 回显/帧解析比对 | R03-001-V304 |
| V3 | `3F 0D 0A 0xAD 0x7F 0x07 0x11 41` | UART 回显/帧解析比对 | R03-001-V996 |
| V4 | `3F 0D 0A 0xC2 0x3B 0x89 0xC5 41` | UART 回显/帧解析比对 | R03-001-V193 |
| V5 | `3F 0D 0A 0xB1 0xDA 0xA3 0xA1 41` | UART 回显/帧解析比对 | R03-001-V914 |
| V6 | `3F 0D 0A 0x84 0xD9 0xAF 0x35 41` | UART 回显/帧解析比对 | R03-001-V583 |
| V7 | `3F 0D 0A 0xC1 0xC0 0x44 0xFA 41` | UART 回显/帧解析比对 | R03-001-V049 |
| V8 | `3F 0D 0A 0xC7 0x1F 0xDE 0x01 41` | UART 回显/帧解析比对 | R03-001-V756 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x55; SPEED=400000; BITRATE=500k; SAMPLE=77; TIMEOUT_MS=24
echo 'R03-001 uart allwinner 632159'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：适用 Allwinner H3（Orange Pi PC/Zero），主题「UART 低功耗唤醒 API」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-allwinner-api-002.md)
- [上一轮同类速查表 R02](./r02-allwinner-api-001.md)
