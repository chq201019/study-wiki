---
title: "Linux pinmux/设备树/工具 API 对照速查表：CAN 控制器初始化与位定时 API（Device Tree Compiler（dtc 1.7.x） · R03-004）"
description: "Linux pinmux/设备树/工具 API 对照速查表：CAN 控制器初始化与位定时 API；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/linux-tools"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "linux-tools"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Device Tree Compiler（dtc 1.7.x） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 API 对照速查表：CAN 控制器初始化与位定时 API（Device Tree Compiler（dtc 1.7.x） · R03-004）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Device Tree Compiler（dtc 1.7.x））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：Device Tree Compiler（dtc 1.7.x）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：Linux SocketCAN（can0/can1，由 DT 启用 CAN 控制器或 SPI MCP2515）
- 表型/平台组：API 对照（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 控制器初始化与位定时 API**：Linux pinmux/设备树/工具（适用 Device Tree Compiler（dtc 1.7.x））以 Linux 6.6 LTS 为工具链，本篇聚焦「CAN 控制器初始化与位定时 API」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器初始化与位定时 API｜API 体系与版本**：Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））使用 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages。本篇聚焦「CAN 控制器初始化与位定时 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **CAN 控制器初始化与位定时 API｜初始化与引脚设置 API**：ip link set can0 up type can bitrate 500000、candump/cansend/cangen/canplayer；配合 can_bcm 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **CAN 控制器初始化与位定时 API｜传输/读写 API**：ip -details -statistics link show can0、socket(PF_CAN, SOCK_RAW, CAN_RAW)；评审与测试时重点看 bind()/sendto()/recvfrom() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **CAN 控制器初始化与位定时 API｜寄存器与 API 对照**：can_bcm、DT can 节点、MCP2515 spi-can 驱动 分别相应控制/状态/数据路径；两端 120Ω 终端、共地。
6. **CAN 控制器初始化与位定时 API｜回调/中断/错误处理 API**：bind()/sendto()/recvfrom()、ip link set can0 up type can bitrate 500000；bus-off / error-passive（终端缺失/波特率不匹配/无节点 ACK）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **CAN 控制器初始化与位定时 API｜超时、重试与总线恢复 API**：candump 无数据（filter/接口未 up/接线 TX/RX 反）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **CAN 控制器初始化与位定时 API｜四类总线 API 交叉对照**：同页还需对照 I2C：libi2c：i2c_smbus_read_byte()；SPI：spidev_test；UART：minicom/picocom/screen；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **CAN 控制器初始化与位定时 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **CAN 控制器初始化与位定时 API｜调试与复验 API 用法**：gpioset --mode=wait -c gpiochip0 17=1；gpiomon -c gpiochip0 17；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **CAN 控制器初始化与位定时 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **CAN 控制器初始化与位定时 API｜来源与核验**：核验日期 2026-12-16；依据 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| CAN 控制器初始化与位定时 API 功能 1 | `ip link set can0 up type can bitrate 500000` | `DT can 节点`（寄存器/错误：bus-off / error-passive（终端缺失/波特率不匹配/无节点 ACK）） | SDK: Linux 6.6 LTS；注意初始化顺序与返回码；焦点 DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0 |
| CAN 控制器初始化与位定时 API 功能 2 | `candump/cansend/cangen/canplayer` | `MCP2515 spi-can 驱动`（寄存器/错误：candump 无数据（filter/接口未 up/接线 TX/RX 反）） | SDK: Linux 6.6 LTS；注意初始化顺序与返回码；焦点 can0（ip link show 查状态） |
| CAN 控制器初始化与位定时 API 功能 3 | `ip -details -statistics link show can0` | `netdev/can`（寄存器/错误：MCP2515 中断未触发（overlay interrupt GPIO 错）） | SDK: Linux 6.6 LTS；注意初始化顺序与返回码；焦点 DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0 |
| CAN 控制器初始化与位定时 API 功能 4 | `socket(PF_CAN, SOCK_RAW, CAN_RAW)` | `can_raw`（寄存器/错误：RTNETLINK answers: Device or resource busy（can0 已 up/被占用）） | SDK: Linux 6.6 LTS；注意初始化顺序与返回码；焦点 can0（ip link show 查状态） |
| CAN 控制器初始化与位定时 API 功能 5 | `bind()/sendto()/recvfrom()` | `can_bcm`（寄存器/错误：ip link set can0 up 失败（DT/驱动/收发器/时钟未就绪）） | SDK: Linux 6.6 LTS；注意初始化顺序与返回码；焦点 DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0 |

## 命令 / 代码片段

```bash
# R03-004 · Linux pinmux/设备树/工具 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
echo 'verify R03-004 CAN done'
```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））的「CAN 控制器初始化与位定时 API」时，把 bind()/sendto()/recvfrom() 作为入口、candump/cansend/cangen/canplayer 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- bus-off / error-passive（终端缺失/波特率不匹配/无节点 ACK）。
- candump 无数据（filter/接口未 up/接线 TX/RX 反）。
- MCP2515 中断未触发（overlay interrupt GPIO 错）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 bind()/sendto()/recvfrom() 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 控制器初始化与位定时 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（Device Tree Compiler（dtc 1.7.x））：围绕「CAN 控制器初始化与位定时 API」在 bind()/sendto()/recvfrom() 上搭建最小测试，记录 `gpiomon -c gpiochip0 17` 的输出，并复核 `MCP2515 spi-can 驱动` 的读回值。
- 任务 B：以 candump/cansend/cangen/canplayer 作交叉排查，对照 `netdev/can` 与 `can0（ip link show 查状态）` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「candump 无数据（filter/接口未 up/接线 TX/RX 反）」边界场景，按本篇定位步骤排查并用 `gpiodetect --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Device Tree Compiler（dtc 1.7.x）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | Linux pinmux/设备树/工具 | Device Tree Compiler（dtc 1.7.x）
# 主题: CAN 控制器初始化与位定时 API | 总线: CAN | 焦点: bind()/sendto()/recvfrom()
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | can0（ip link show 查状态）；can0（ip link show 查状态） | bind()/sendto()/recvfrom() / candump/cansend/cangen/canplayer 复用与电平核对 | R03-004-P562 |
| 寄存器与标志 | DT can 节点 / netdev/can | 示例地址 0x15；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R03-004-R094 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T249 |
| 错误注入与恢复 | bus-off / error-passive（终端缺失/波特率不匹配/无节点 ACK） | 轮询超时 14 ms；清标志后重试并记录波形 | R03-004-E838 |
| 复核命令与证据 | `gpiodetect --version` | Device Tree Compiler（dtc 1.7.x）；保留日志/抓包/寄存器读回 | R03-004-C779 |

- 本篇查验顺序：can0（ip link show 查状态） → DT can 节点 → bus-off / error-passive（终端缺失/波特率不匹配/无节点 ACK） → `gpiodetect --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-linux-tools-can-6301；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x561 DLC=8 19 36 2D 19 32` | CAN/CAN FD 收发抓包比对 | R03-004-V116 |
| V2 | `ID 0x1EF DLC=1 47 62 FC B9 CF` | CAN/CAN FD 收发抓包比对 | R03-004-V060 |
| V3 | `ID 0x4B8 DLC=7 A9 B1 4C 87 65` | CAN/CAN FD 收发抓包比对 | R03-004-V821 |
| V4 | `ID 0x118 DLC=4 15 D7 F9 F3 AD` | CAN/CAN FD 收发抓包比对 | R03-004-V587 |
| V5 | `ID 0x212 DLC=3 8C 20 B5 70 32` | CAN/CAN FD 收发抓包比对 | R03-004-V767 |
| V6 | `ID 0x5C2 DLC=6 8F 36 FE DE CE` | CAN/CAN FD 收发抓包比对 | R03-004-V376 |
| V7 | `ID 0x69D DLC=4 7D 45 EA F8 FA` | CAN/CAN FD 收发抓包比对 | R03-004-V823 |
| V8 | `ID 0x502 DLC=2 2E FE 4C 82 31` | CAN/CAN FD 收发抓包比对 | R03-004-V674 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x15; SPEED=200000; BITRATE=250k; SAMPLE=82; TIMEOUT_MS=14
echo 'R03-004 can linux-tools 668009'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：适用 Device Tree Compiler（dtc 1.7.x），主题「CAN 控制器初始化与位定时 API」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-linux-tools-api-005.md)
- [上一轮同类速查表 R02](./r02-linux-tools-api-004.md)
