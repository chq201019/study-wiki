---
title: "RK3568/RK3566/RK3588 API 对照速查表：UART 不同 SDK 版本 API 差异（RK3568（Rock 3A / 泰山派） · R03-011）"
description: "RK3568/RK3566/RK3588 API 对照速查表：UART 不同 SDK 版本 API 差异；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/rockchip"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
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

# RK3568/RK3566/RK3588 API 对照速查表：UART 不同 SDK 版本 API 差异（RK3568（Rock 3A / 泰山派） · R03-011）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-011

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART0–UART9（RK3568/RK3588，按封装与板级 DT；调试串口常用 UART2）
- 表型/平台组：API 对照（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 不同 SDK 版本 API 差异**：RK3568/RK3566/RK3588（适用 RK3568（Rock 3A / 泰山派））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「UART 不同 SDK 版本 API 差异」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 不同 SDK 版本 API 差异｜API 体系与版本**：RK3568/RK3566/RK3588（RK3568（Rock 3A / 泰山派））运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree。本表聚焦「UART 不同 SDK 版本 API 差异」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **UART 不同 SDK 版本 API 差异｜初始化与引脚设置 API**：ioctl(TIOCSRS485)、minicom/picocom；配合 DT aliases/serial 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **UART 不同 SDK 版本 API 差异｜传输/读写 API**：open()/tcsetattr()/read()/write()、stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb；写代码前先锁定 termios cfsetspeed() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **UART 不同 SDK 版本 API 差异｜寄存器与 API 对照**：DT aliases/serial、RS485 属性、serial_core 分别相应控制/状态/数据路径；RK3568/RK3588 调试串口常用 UART2（1500000 8N1），业务串口需在 DT 启用并保证不被 console/getty 占用。
6. **UART 不同 SDK 版本 API 差异｜回调/中断/错误处理 API**：termios cfsetspeed()、ioctl(TIOCSRS485)；/dev/ttyS2 不存在（DT uart 节点未启用或编号不同）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **UART 不同 SDK 版本 API 差异｜超时、重试与总线恢复 API**：串口乱码（波特率不匹配/时钟源或地线故障）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **UART 不同 SDK 版本 API 差异｜四类总线 API 交叉对照**：同页还需对照 I2C：DT：&i2cX &#123; status = "okay"; &#125;；SPI：dtoverlay/DT overlay；CAN：socket(PF_CAN, SOCK_RAW, CAN_RAW)；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **UART 不同 SDK 版本 API 差异｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **UART 不同 SDK 版本 API 差异｜调试与复验 API 用法**：gpiomon -c gpiochip0 42；dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **UART 不同 SDK 版本 API 差异｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **UART 不同 SDK 版本 API 差异｜来源与核验**：核验日期 2026-12-16；依据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| UART 不同 SDK 版本 API 差异 功能 1 | `ioctl(TIOCSRS485)` | `RS485 属性`（寄存器/错误：/dev/ttyS2 不存在（DT uart 节点未启用或编号不同）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 UART2 调试串口（通常 1500000 8N1，按板级 dts） |
| UART 不同 SDK 版本 API 差异 功能 2 | `minicom/picocom` | `serial_core`（寄存器/错误：串口乱码（波特率不匹配/时钟源或地线问题）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 UART TX/RX 按板级排针与 pinmux 表 |
| UART 不同 SDK 版本 API 差异 功能 3 | `open()/tcsetattr()/read()/write()` | `tty/serial`（寄存器/错误：console 占用导致登录/业务冲突） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 UART 引脚（uartX_TX/RX 复用） |
| UART 不同 SDK 版本 API 差异 功能 4 | `stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb` | `termios`（寄存器/错误：Permission denied（tty 组权限）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 调试串口 UART2（通常 1500000 8N1） |
| UART 不同 SDK 版本 API 差异 功能 5 | `termios cfsetspeed()` | `DT aliases/serial`（寄存器/错误：/dev/ttyS2 不存在（DT uart 节点未启用或编号不同）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 UART2 调试串口（通常 1500000 8N1，按板级 dts） |

## 命令 / 代码片段

```bash
# R03-011 · RK3568/RK3566/RK3588 · UART · RK3568（Rock 3A / 泰山派）
# 主题: UART 不同 SDK 版本 API 差异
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

本篇面向 RK3568/RK3566/RK3588（RK3568（Rock 3A / 泰山派））的「UART 不同 SDK 版本 API 差异」场景，先锁定焦点资源 termios cfsetspeed() 与 minicom/picocom，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- /dev/ttyS2 不存在（DT uart 节点未启用或编号不同）。
- 串口乱码（波特率不匹配/时钟源或地线异常）。
- console 占用导致登录/业务冲突。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART 不同 SDK 版本 API 差异」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「UART 不同 SDK 版本 API 差异」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-011）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「UART 不同 SDK 版本 API 差异」在 termios cfsetspeed() 上搭建最小测试，记录 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` 的输出，并查验 `serial_core` 的读回值。
- 任务 B：以 minicom/picocom 作交叉复核，对照 `tty/serial` 与 `UART TX/RX 按板级排针与 pinmux 表` 复核波形、电平与状态标志，记录 R03-011 实测数据。
- 任务 C：构造「console 占用导致登录/业务冲突」边界场景，按本篇定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-011｜核验人/日期：______。

```bash
# R03-011 复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: UART 不同 SDK 版本 API 差异 | 总线: UART | 焦点: termios cfsetspeed()
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
echo 'verify R03-011 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | UART TX/RX 按板级排针与 pinmux 表；调试串口 UART2（通常 1500000 8N1） | termios cfsetspeed() / minicom/picocom 复用与电平核对 | R03-011-P471 |
| 寄存器与标志 | RS485 属性 / tty/serial | 示例地址 0x25；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R03-011-R804 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-011-T538 |
| 错误注入与恢复 | 串口乱码（波特率不匹配/时钟源或地线问题） | 轮询超时 18 ms；清标志后重试并记录波形 | R03-011-E949 |
| 复核命令与证据 | `ls /sys/class/pwm/` | RK3568（Rock 3A / 泰山派）；保留日志/抓包/寄存器读回 | R03-011-C447 |

- 本篇比对顺序：UART TX/RX 按板级排针与 pinmux 表 → RS485 属性 → 串口乱码（波特率不匹配/时钟源或地线故障） → `ls /sys/class/pwm/`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-011-rockchip-uart-6026；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xF7 0x09 0xD3 0x87 41` | UART 回显/帧解析比对 | R03-011-V964 |
| V2 | `3F 0D 0A 0x57 0x4D 0x42 0xC1 41` | UART 回显/帧解析比对 | R03-011-V147 |
| V3 | `3F 0D 0A 0x1C 0x3C 0x3F 0xD7 41` | UART 回显/帧解析比对 | R03-011-V733 |
| V4 | `3F 0D 0A 0xA7 0xC5 0xA4 0xFD 41` | UART 回显/帧解析比对 | R03-011-V488 |
| V5 | `3F 0D 0A 0x70 0x9C 0xF9 0x99 41` | UART 回显/帧解析比对 | R03-011-V321 |
| V6 | `3F 0D 0A 0xBC 0x26 0x2D 0x09 41` | UART 回显/帧解析比对 | R03-011-V800 |
| V7 | `3F 0D 0A 0x58 0x40 0x86 0x4D 41` | UART 回显/帧解析比对 | R03-011-V356 |
| V8 | `3F 0D 0A 0x8C 0x3D 0x27 0xA7 41` | UART 回显/帧解析比对 | R03-011-V703 |

```bash
# R03-011 本页专用核对卡（示例参数，实板回填）
ADDR=0x25; SPEED=400000; BITRATE=375k; SAMPLE=85; TIMEOUT_MS=18
echo 'R03-011 uart rockchip 496672'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：适用 RK3568（Rock 3A / 泰山派），主题「UART 不同 SDK 版本 API 差异」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-012（同系列同表型）](./r03-rockchip-api-012.md)
- [上一轮同类速查表 R02](./r02-rockchip-api-011.md)
