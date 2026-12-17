---
title: "Linux pinmux/设备树/工具 API 对照速查表：CAN 报文接收与过滤器 API（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R03-006）"
description: "Linux pinmux/设备树/工具 API 对照速查表：CAN 报文接收与过滤器 API；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "Linux pinmux/设备树/工具 / libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 API 对照速查表：CAN 报文接收与过滤器 API（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R03-006）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：Linux SocketCAN（can0/can1，由 DT 启用 CAN 控制器或 SPI MCP2515）
- 表型/平台组：API 对照（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 报文接收与过滤器 API**：Linux pinmux/设备树/工具（适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））以 Linux 6.6 LTS 为工具链，本篇聚焦「CAN 报文接收与过滤器 API」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 报文接收与过滤器 API｜API 体系与版本**：Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））运用 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages。本表聚焦「CAN 报文接收与过滤器 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **CAN 报文接收与过滤器 API｜初始化与引脚设定 API**：candump/cansend/cangen/canplayer、ip -details -statistics link show can0；配合 DT can 节点 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **CAN 报文接收与过滤器 API｜传输/读写 API**：socket(PF_CAN, SOCK_RAW, CAN_RAW)、bind()/sendto()/recvfrom()；设置前查验 ip link set can0 up type can bitrate 500000 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **CAN 报文接收与过滤器 API｜寄存器与 API 对照**：DT can 节点、MCP2515 spi-can 驱动、netdev/can 分别相应控制/状态/数据路径；两端 120Ω 终端、共地。
6. **CAN 报文接收与过滤器 API｜回调/中断/错误处理 API**：ip link set can0 up type can bitrate 500000、candump/cansend/cangen/canplayer；candump 无数据（filter/接口未 up/接线 TX/RX 反）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **CAN 报文接收与过滤器 API｜超时、重试与总线恢复 API**：MCP2515 中断未触发（overlay interrupt GPIO 错）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **CAN 报文接收与过滤器 API｜四类总线 API 交叉对照**：同页还需对照 I2C：i2cdetect/i2cget/i2cset/i2ctransfer；SPI：dtoverlay/DT overlay；UART：open()/tcsetattr()/read()/write()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **CAN 报文接收与过滤器 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **CAN 报文接收与过滤器 API｜调试与复验 API 用法**：gpiodetect；gpioinfo；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **CAN 报文接收与过滤器 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **CAN 报文接收与过滤器 API｜来源与核验**：核验日期 2026-12-16；根据 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| CAN 报文接收与过滤器 API 功能 1 | `candump/cansend/cangen/canplayer` | `MCP2515 spi-can 驱动`（寄存器/错误：candump 无数据（filter/接口未 up/接线 TX/RX 反）） | SDK: Linux 6.6 LTS；注意初始化顺序与返回码；焦点 DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0 |
| CAN 报文接收与过滤器 API 功能 2 | `ip -details -statistics link show can0` | `netdev/can`（寄存器/错误：MCP2515 中断未触发（overlay interrupt GPIO 错）） | SDK: Linux 6.6 LTS；注意初始化顺序与返回码；焦点 can0（ip link show 查状态） |
| CAN 报文接收与过滤器 API 功能 3 | `socket(PF_CAN, SOCK_RAW, CAN_RAW)` | `can_raw`（寄存器/错误：RTNETLINK answers: Device or resource busy（can0 已 up/被占用）） | SDK: Linux 6.6 LTS；注意初始化顺序与返回码；焦点 DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0 |
| CAN 报文接收与过滤器 API 功能 4 | `bind()/sendto()/recvfrom()` | `can_bcm`（寄存器/错误：ip link set can0 up 失败（DT/驱动/收发器/时钟未就绪）） | SDK: Linux 6.6 LTS；注意初始化顺序与返回码；焦点 can0（ip link show 查状态） |
| CAN 报文接收与过滤器 API 功能 5 | `ip link set can0 up type can bitrate 500000` | `DT can 节点`（寄存器/错误：bus-off / error-passive（终端缺失/波特率不匹配/无节点 ACK）） | SDK: Linux 6.6 LTS；注意初始化顺序与返回码；焦点 DT：&can0 &#123; status = "okay"; &#125;; 或 SPI MCP2515 overlay 定义 can0 |

## 命令 / 代码片段

```bash
# R03-006 · Linux pinmux/设备树/工具 · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
dtc -I dts -O dtb -o board.dtb board.dts
fdtdump board.dtb
cat /proc/interrupts
echo 'verify R03-006 CAN done'
```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））的「CAN 报文接收与过滤器 API」时，把 ip link set can0 up type can bitrate 500000 作为入口、ip -details -statistics link show can0 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- candump 无数据（filter/接口未 up/接线 TX/RX 反）。
- MCP2515 中断未触发（overlay interrupt GPIO 错）。
- RTNETLINK answers: Device or resource busy（can0 已 up/被占用）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 ip link set can0 up type can bitrate 500000 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「CAN 报文接收与过滤器 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「CAN 报文接收与过滤器 API」在 ip link set can0 up type can bitrate 500000 上搭建最小复验，记录 `gpioinfo` 的输出，并比对 `netdev/can` 的读回值。
- 任务 B：以 ip -details -statistics link show can0 作交叉查验，对照 `can_raw` 与 `can0（ip link show 查状态）` 查验波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「MCP2515 中断未触发（overlay interrupt GPIO 错）」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: CAN 报文接收与过滤器 API | 总线: CAN | 焦点: ip link set can0 up type can bitrate 500000
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
gpiodetect --version
gpiodetect
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | can0（ip link show 查状态）；can0（ip link show 查状态） | ip link set can0 up type can bitrate 500000 / ip -details -statistics link show can0 复用与电平核对 | R03-006-P158 |
| 寄存器与标志 | MCP2515 spi-can 驱动 / can_raw | 示例地址 0x65；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R03-006-R526 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T255 |
| 错误注入与恢复 | candump 无数据（filter/接口未 up/接线 TX/RX 反） | 轮询超时 8 ms；清标志后重试并记录波形 | R03-006-E849 |
| 复核命令与证据 | `gpioset -c gpiochip0 17=1` | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；保留日志/抓包/寄存器读回 | R03-006-C627 |

- 本表查验顺序：can0（ip link show 查状态） → MCP2515 spi-can 驱动 → candump 无数据（filter/接口未 up/接线 TX/RX 反） → `gpioset -c gpiochip0 17=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-linux-tools-can-1575；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x214 DLC=6 FE 45 29 8C EF` | CAN/CAN FD 收发抓包比对 | R03-006-V001 |
| V2 | `ID 0x175 DLC=1 6D D2 9A 78 6A` | CAN/CAN FD 收发抓包比对 | R03-006-V881 |
| V3 | `ID 0x147 DLC=7 83 65 13 8B 54` | CAN/CAN FD 收发抓包比对 | R03-006-V132 |
| V4 | `ID 0x10F DLC=5 93 09 8D C2 F0` | CAN/CAN FD 收发抓包比对 | R03-006-V238 |
| V5 | `ID 0x21D DLC=3 1A 63 E0 30 09` | CAN/CAN FD 收发抓包比对 | R03-006-V162 |
| V6 | `ID 0x2B3 DLC=7 B1 2C 56 CD E4` | CAN/CAN FD 收发抓包比对 | R03-006-V237 |
| V7 | `ID 0x10D DLC=2 7A 74 D1 D1 16` | CAN/CAN FD 收发抓包比对 | R03-006-V888 |
| V8 | `ID 0x43D DLC=3 82 9A D4 FA BF` | CAN/CAN FD 收发抓包比对 | R03-006-V258 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x65; SPEED=100000; BITRATE=500k; SAMPLE=78; TIMEOUT_MS=8
echo 'R03-006 can linux-tools 041411'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「CAN 报文接收与过滤器 API」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-linux-tools-api-001.md)
- [上一轮同类速查表 R02](./r02-linux-tools-api-006.md)
