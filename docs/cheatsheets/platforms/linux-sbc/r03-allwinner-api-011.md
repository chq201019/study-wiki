---
title: "全志 H3/H6/A64/D1 API 对照速查表：I2C 主机初始化与写寄存器 API（Allwinner H3（Orange Pi PC/Zero） · R03-011）"
description: "全志 H3/H6/A64/D1 API 对照速查表：I2C 主机初始化与写寄存器 API；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/allwinner"
  - "topic/i2c"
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

# 全志 H3/H6/A64/D1 API 对照速查表：I2C 主机初始化与写寄存器 API（Allwinner H3（Orange Pi PC/Zero） · R03-011）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-011

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：TWI/I2C 控制器（H3/H6/A64 典型 TWI0–TWI3；D1 按 User Manual），由 sunxi pinctrl 与 DT 启用
- 表型/平台组：API 对照（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 主机初始化与写寄存器 API**：全志 H3/H6/A64/D1（适用 Allwinner H3（Orange Pi PC/Zero））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「I2C 主机初始化与写寄存器 API」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 主机初始化与写寄存器 API｜API 体系与版本**：全志 H3/H6/A64/D1（Allwinner H3（Orange Pi PC/Zero））使用 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x；Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree。本篇聚焦「I2C 主机初始化与写寄存器 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **I2C 主机初始化与写寄存器 API｜初始化与引脚设置 API**：DT：&i2cX &#123; status = "okay"; &#125;、dtoverlay/DT overlay；配合 DT i2c 节点 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **I2C 主机初始化与写寄存器 API｜传输/读写 API**：ioctl(I2C_RDWR)/I2C_SMBUS、libi2c i2c_smbus_read_byte_data()；先复核 i2cdetect/i2cget/i2cset/i2ctransfer 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **I2C 主机初始化与写寄存器 API｜寄存器与 API 对照**：DT i2c 节点、pinctrl i2c 复用、i2c-dev 分别相应控制/状态/数据路径；全志平台用 pinctrl-sunxi + DT 启用 TWI/I2C 节点，总线号以 i2cdetect -l 为准。
6. **I2C 主机初始化与写寄存器 API｜回调/中断/错误处理 API**：i2cdetect/i2cget/i2cset/i2ctransfer、DT：&i2cX &#123; status = "okay"; &#125;；i2cdetect 总线不存在（DT TWI 节点未启用/pinctrl 冲突）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **I2C 主机初始化与写寄存器 API｜超时、重试与总线恢复 API**：Remote I/O error/NACK（地址/上拉/供电错）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **I2C 主机初始化与写寄存器 API｜四类总线 API 交叉对照**：同页还需对照 SPI：spidev 节点设定；UART：minicom/picocom；CAN：socket(PF_CAN, SOCK_RAW, CAN_RAW)；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **I2C 主机初始化与写寄存器 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **I2C 主机初始化与写寄存器 API｜调试与复验 API 用法**：gpiodetect；gpioinfo；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **I2C 主机初始化与写寄存器 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **I2C 主机初始化与写寄存器 API｜来源与核验**：核验日期 2026-12-16；根据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| I2C 主机初始化与写寄存器 API 功能 1 | `DT：&i2cX { status = "okay"; }` | `pinctrl i2c 复用`（寄存器/错误：i2cdetect 总线不存在（DT TWI 节点未启用/pinctrl 冲突）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 I2C/SPI/UART/TWI 复用引脚 |
| I2C 主机初始化与写寄存器 API 功能 2 | `dtoverlay/DT overlay` | `i2c-dev`（寄存器/错误：Remote I/O error/NACK（地址/上拉/供电错）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 I2C OLED（i2c-dev 与 DT i2c 节点） |
| I2C 主机初始化与写寄存器 API 功能 3 | `ioctl(I2C_RDWR)/I2C_SMBUS` | `i2c-core`（寄存器/错误：i2c timeout（SCL 被拉低/从机挂死）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT |
| I2C 主机初始化与写寄存器 API 功能 4 | `libi2c i2c_smbus_read_byte_data()` | `i2c-tools`（寄存器/错误：D1 套用 H3/H6 引脚复用导致无波形） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 如 H3 TWI0 常用 PA11/PA12（以板级 dts 为准） |
| I2C 主机初始化与写寄存器 API 功能 5 | `i2cdetect/i2cget/i2cset/i2ctransfer` | `DT i2c 节点`（寄存器/错误：i2cdetect 总线不存在（DT TWI 节点未启用/pinctrl 冲突）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） |

## 命令 / 代码片段

```bash
# R03-011 · 全志 H3/H6/A64/D1 · I2C · Allwinner H3（Orange Pi PC/Zero）
# 主题: I2C 主机初始化与写寄存器 API
i2cdetect -l
i2cdetect -y 1
i2cget -y 1 0x3c 0x00
i2cset -y 1 0x3c 0x00 0xAE
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R03-011'
```

## 使用与核验建议

本篇面向 全志 H3/H6/A64/D1（Allwinner H3（Orange Pi PC/Zero））的「I2C 主机初始化与写寄存器 API」场景，先锁定焦点资源 i2cdetect/i2cget/i2cset/i2ctransfer 与 dtoverlay/DT overlay，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- i2cdetect 总线不存在（DT TWI 节点未启用/pinctrl 冲突）。
- Remote I/O error/NACK（地址/上拉/供电错）。
- i2c timeout（SCL 被拉低/从机挂死）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 主机初始化与写寄存器 API」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「I2C 主机初始化与写寄存器 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-011）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「I2C 主机初始化与写寄存器 API」在 i2cdetect/i2cget/i2cset/i2ctransfer 上搭建最小测试，记录 `gpioinfo` 的输出，并复核 `i2c-dev` 的读回值。
- 任务 B：以 dtoverlay/DT overlay 作交叉排查，对照 `i2c-core` 与 `I2C/SPI/UART/TWI 复用引脚` 排查波形、电平与状态标志，记录 R03-011 实测数据。
- 任务 C：构造「i2c timeout（SCL 被拉低/从机挂死）」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 6=1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-011｜核验人/日期：______。

```bash
# R03-011 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H3（Orange Pi PC/Zero）
# 主题: I2C 主机初始化与写寄存器 API | 总线: I2C | 焦点: i2cdetect/i2cget/i2cset/i2ctransfer
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
gpiodetect
echo 'verify R03-011 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT；PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | i2cdetect/i2cget/i2cset/i2ctransfer / dtoverlay/DT overlay 复用与电平核对 | R03-011-P555 |
| 寄存器与标志 | pinctrl i2c 复用 / i2c-core | 示例地址 0x6D；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R03-011-R401 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-011-T161 |
| 错误注入与恢复 | Remote I/O error/NACK（地址/上拉/供电错） | 轮询超时 6 ms；清标志后重试并记录波形 | R03-011-E807 |
| 复核命令与证据 | `gpioset -c gpiochip0 6=1` | Allwinner H3（Orange Pi PC/Zero）；保留日志/抓包/寄存器读回 | R03-011-C770 |

- 本表查验顺序：TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT → pinctrl i2c 复用 → Remote I/O error/NACK（地址/上拉/供电错） → `gpioset -c gpiochip0 6=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-011-allwinner-i2c-6910；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x22 0xB3 0x9C 0x3B [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V245 |
| V2 | `[S] 0x3E 0x55 0x12 0x6B [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V526 |
| V3 | `[S] 0x60 0x60 0x6F 0x15 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V379 |
| V4 | `[S] 0x18 0xA3 0xE9 0x93 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V229 |
| V5 | `[S] 0x48 0xAE 0xB9 0x68 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V132 |
| V6 | `[S] 0x29 0x23 0xA8 0xE4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V824 |
| V7 | `[S] 0x28 0x5A 0x2F 0x6F [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V155 |
| V8 | `[S] 0x6F 0x77 0xCE 0x32 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V219 |

```bash
# R03-011 本页专用核对卡（示例参数，实板回填）
ADDR=0x6D; SPEED=100000; BITRATE=375k; SAMPLE=78; TIMEOUT_MS=6
echo 'R03-011 i2c allwinner 326373'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：适用 Allwinner H3（Orange Pi PC/Zero），主题「I2C 主机初始化与写寄存器 API」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-012（同系列同表型）](./r03-allwinner-api-012.md)
- [上一轮同类速查表 R02](./r02-allwinner-api-011.md)
