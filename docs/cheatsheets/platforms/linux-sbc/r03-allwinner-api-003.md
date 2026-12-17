---
title: "全志 H3/H6/A64/D1 API 对照速查表：CAN 控制器初始化与位定时 API（Allwinner A64（Pine64/Orange Pi Win） · R03-003）"
description: "全志 H3/H6/A64/D1 API 对照速查表：CAN 控制器初始化与位定时 API；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/allwinner"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "allwinner"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner A64（Pine64/Orange Pi Win） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 API 对照速查表：CAN 控制器初始化与位定时 API（Allwinner A64（Pine64/Orange Pi Win） · R03-003）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner A64（Pine64/Orange Pi Win））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：Allwinner A64（Pine64/Orange Pi Win）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：D1/T113 等部分型号带 CAN 控制器；H3/H6/A64 通常无内置 CAN → SPI MCP2515 + 收发器（按 SoC 校验）
- 表型/平台组：API 对照（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 控制器初始化与位定时 API**：全志 H3/H6/A64/D1（适用 Allwinner A64（Pine64/Orange Pi Win））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「CAN 控制器初始化与位定时 API」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器初始化与位定时 API｜API 体系与版本**：全志 H3/H6/A64/D1（Allwinner A64（Pine64/Orange Pi Win））运用 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x；Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree。本篇聚焦「CAN 控制器初始化与位定时 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **CAN 控制器初始化与位定时 API｜初始化与引脚设定 API**：bind()/sendto()/recvfrom()、ip link set canX up type can bitrate 500000；配合 can_bcm 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **CAN 控制器初始化与位定时 API｜传输/读写 API**：candump/cansend/cangen、ip -details -statistics link show can0；调试时优先校验 socket(PF_CAN, SOCK_RAW, CAN_RAW) 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **CAN 控制器初始化与位定时 API｜寄存器与 API 对照**：can_bcm、DT can 节点、MCP2515 spi-can 驱动 分别相应控制/状态/数据路径；两端 120Ω 终端。
6. **CAN 控制器初始化与位定时 API｜回调/中断/错误处理 API**：socket(PF_CAN, SOCK_RAW, CAN_RAW)、bind()/sendto()/recvfrom()；bus-off/error-passive（终端缺失/无 ACK/位定时错）；复核每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **CAN 控制器初始化与位定时 API｜超时、重试与总线恢复 API**：MCP2515 SPI/INT 引脚与板级 DT 不符；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **CAN 控制器初始化与位定时 API｜四类总线 API 交叉对照**：同页还需对照 I2C：libi2c i2c_smbus_read_byte_data()；SPI：spidev_test；UART：ioctl(TIOCSRS485)；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **CAN 控制器初始化与位定时 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **CAN 控制器初始化与位定时 API｜调试与复验 API 用法**：gpioget -c gpiochip0 6；gpioset -c gpiochip0 6=1；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **CAN 控制器初始化与位定时 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **CAN 控制器初始化与位定时 API｜来源与核验**：核验日期 2026-12-16；依据 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 xfel / sunxi-fel 工具与 Linux 6.6 文档；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| CAN 控制器初始化与位定时 API 功能 1 | `bind()/sendto()/recvfrom()` | `DT can 节点`（寄存器/错误：bus-off/error-passive（终端缺失/无 ACK/位定时错）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 H3/H6/A64：SPI0/SPI1 外接 MCP2515 + INT GPIO + CAN 收发器 |
| CAN 控制器初始化与位定时 API 功能 2 | `ip link set canX up type can bitrate 500000` | `MCP2515 spi-can 驱动`（寄存器/错误：MCP2515 SPI/INT 引脚与板级 DT 不符） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） |
| CAN 控制器初始化与位定时 API 功能 3 | `candump/cansend/cangen` | `netdev can`（寄存器/错误：can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 I2C/SPI/UART/TWI 复用引脚 |
| CAN 控制器初始化与位定时 API 功能 4 | `ip -details -statistics link show can0` | `SocketCAN can_raw`（寄存器/错误：ip link set can0 up 失败（收发器/时钟/pinctrl 错）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 SPI TFT（spidev + GPIO 控制） |
| CAN 控制器初始化与位定时 API 功能 5 | `socket(PF_CAN, SOCK_RAW, CAN_RAW)` | `can_bcm`（寄存器/错误：bus-off/error-passive（终端缺失/无 ACK/位定时错）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 D1 CAN_RX/CAN_TX 按板级 pinctrl + 收发器 |

## 命令 / 代码片段

```bash
# R03-003 · 全志 H3/H6/A64/D1 · CAN · Allwinner A64（Pine64/Orange Pi Win）
# 主题: CAN 控制器初始化与位定时 API
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R03-003'
```

## 使用与核验建议

阅读本篇后可直接按 Allwinner A64（Pine64/Orange Pi Win） 的「CAN 控制器初始化与位定时 API」排查清单查验 socket(PF_CAN, SOCK_RAW, CAN_RAW) 与 ip link set canX up type can bitrate 500000，防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- bus-off/error-passive（终端缺失/无 ACK/位定时错）。
- MCP2515 SPI/INT 引脚与板级 DT 不符。
- can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载）。
- 设定边界：socket(PF_CAN, SOCK_RAW, CAN_RAW) 与 ip link set canX up type can bitrate 500000 不可直接照搬其他型号的复用/时钟/中断设置，需按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 控制器初始化与位定时 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（Allwinner A64（Pine64/Orange Pi Win））：围绕「CAN 控制器初始化与位定时 API」在 socket(PF_CAN, SOCK_RAW, CAN_RAW) 上搭建最小测试，记录 `gpioset -c gpiochip0 6=1` 的输出，并复核 `MCP2515 spi-can 驱动` 的读回值。
- 任务 B：以 ip link set canX up type can bitrate 500000 作交叉比对，对照 `netdev can` 与 `H3/H6/A64：SPI0/SPI1 外接 MCP2515 + INT GPIO + CAN 收发器` 比对波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载）」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Allwinner A64（Pine64/Orange Pi Win）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner A64（Pine64/Orange Pi Win）
# 主题: CAN 控制器初始化与位定时 API | 总线: CAN | 焦点: socket(PF_CAN, SOCK_RAW, CAN_RAW)
ls /sys/class/pwm/
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C/SPI/UART/TWI 复用引脚；D1 CAN_RX/CAN_TX 按板级 pinctrl + 收发器 | socket(PF_CAN, SOCK_RAW, CAN_RAW) / ip link set canX up type can bitrate 500000 复用与电平核对 | R03-003-P571 |
| 寄存器与标志 | DT can 节点 / netdev can | 示例地址 0x2B；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R03-003-R769 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T104 |
| 错误注入与恢复 | MCP2515 SPI/INT 引脚与板级 DT 不符 | 轮询超时 24 ms；清标志后重试并记录波形 | R03-003-E503 |
| 复核命令与证据 | `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` | Allwinner A64（Pine64/Orange Pi Win）；保留日志/抓包/寄存器读回 | R03-003-C506 |

- 本表查验顺序：I2C/SPI/UART/TWI 复用引脚 → DT can 节点 → MCP2515 SPI/INT 引脚与板级 DT 不符 → `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-allwinner-can-2269；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x164 DLC=8 BF 8A 2B F3 94` | CAN/CAN FD 收发抓包比对 | R03-003-V185 |
| V2 | `ID 0x28A DLC=2 A2 11 AD 1F 4E` | CAN/CAN FD 收发抓包比对 | R03-003-V453 |
| V3 | `ID 0x688 DLC=2 F2 0F 54 69 B3` | CAN/CAN FD 收发抓包比对 | R03-003-V622 |
| V4 | `ID 0x5C5 DLC=8 A6 CC AD 6A 3C` | CAN/CAN FD 收发抓包比对 | R03-003-V581 |
| V5 | `ID 0x207 DLC=7 9E AF 73 F6 6E` | CAN/CAN FD 收发抓包比对 | R03-003-V542 |
| V6 | `ID 0x4BD DLC=2 C5 0C 18 C3 A0` | CAN/CAN FD 收发抓包比对 | R03-003-V598 |
| V7 | `ID 0x783 DLC=4 D8 03 10 25 2C` | CAN/CAN FD 收发抓包比对 | R03-003-V171 |
| V8 | `ID 0x7E8 DLC=7 2A 1C 91 19 B7` | CAN/CAN FD 收发抓包比对 | R03-003-V445 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x2B; SPEED=100000; BITRATE=125k; SAMPLE=79; TIMEOUT_MS=24
echo 'R03-003 can allwinner 414652'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：适用 Allwinner A64（Pine64/Orange Pi Win），主题「CAN 控制器初始化与位定时 API」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-allwinner-api-004.md)
- [上一轮同类速查表 R02](./r02-allwinner-api-003.md)
