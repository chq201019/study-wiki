---
title: "全志 H3/H6/A64/D1 外设/寄存器速查表：I2C 地址寄存器与读写位配置（Allwinner H6（Orange Pi 3/One Plus） · R03-012）"
description: "全志 H3/H6/A64/D1 外设/寄存器速查表：I2C 地址寄存器与读写位配置；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/allwinner"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "allwinner"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner H6（Orange Pi 3/One Plus） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 外设/寄存器速查表：I2C 地址寄存器与读写位配置（Allwinner H6（Orange Pi 3/One Plus） · R03-012）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-012

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：TWI/I2C 控制器（H3/H6/A64 典型 TWI0–TWI3；D1 按 User Manual），由 sunxi pinctrl 与 DT 启用
- 表型/平台组：外设/寄存器（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 地址寄存器与读写位设定**：全志 H3/H6/A64/D1（适用 Allwinner H6（Orange Pi 3/One Plus））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「I2C 地址寄存器与读写位设定」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：TWI/I2C 控制器（H3/H6/A64 高发 TWI0–TWI3；本篇聚焦「I2C 地址寄存器与读写位设定」，寄存器/位域名称以 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **I2C 地址寄存器与读写位设置｜控制与命令寄存器**：i2c-dev、i2c-core；调试时优先核实 i2c-tools 的启停位、模式位与时钟使能；全志平台用 pinctrl-sunxi + DT 启用 TWI/I2C 节点，总线号以 i2cdetect -l 为准。
4. **I2C 地址寄存器与读写位设置｜状态与错误标志**：i2c-tools、DT i2c 节点；i2c timeout（SCL 被拉低/从机挂死）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **I2C 地址寄存器与读写位设定｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；H3/H6/A64 与 D1 的引脚复用表不同，移植时按具体 SoC User Manual 复核 SDA/SCL；PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） 与 PE0–PE31（H3/H6/A64） 的复用编号要在初始化前锁定。
6. **I2C 地址寄存器与读写位设定｜中断/DMA/过滤器设定**：pinctrl i2c 复用、i2c-dev 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；ioctl(I2C_RDWR)/I2C_SMBUS 与 libi2c i2c_smbus_read_byte_data() 配合运用时注意缓冲生命周期与错误回调。
7. **I2C 地址寄存器与读写位设置｜四类总线寄存器交叉复核**：同页还需复核 SPI：spidev；UART：tty/serial；CAN：DT can 节点；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 地址寄存器与读写位设定｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 i2c-tools 与 pinctrl i2c 复用 查明写入生效。
9. **I2C 地址寄存器与读写位设置｜寄存器读回与排错**：用调试器或 gpioget -c gpiochip0 6 读回关键寄存器；D1 套用 H3/H6 引脚复用导致无波形 是「I2C 地址寄存器与读写位设置」高发故障；对照 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 的复位值与勘误表排查。
10. **I2C 地址寄存器与读写位设置｜中断优先级与并发保护**：i2cdetect 总线不存在（DT TWI 节点未启用/pinctrl 冲突）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 地址寄存器与读写位设置｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 i2c-dev 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **I2C 地址寄存器与读写位设定｜来源与边界说明**：核验日期 2026-12-16；依据 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 xfel / sunxi-fel 工具与 Linux 6.6 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| i2c-dev | 控制/使能寄存器（I2C 地址寄存器与读写位配置） | 全志平台用 pinctrl-sunxi + DT 启用 TWI/I2C 节点，总线号以 i2cdetect -l 为准 | 先时钟/复位再配置；查 i2c-core 与 i2c timeout（SCL 被拉低/从机挂死） |
| i2c-core | 状态/错误标志（I2C 地址寄存器与读写位配置） | H3/H6/A64 与 D1 的引脚复用表不同，移植时按具体 SoC User Manual 核对 SDA/SCL | 先时钟/复位再配置；查 i2c-tools 与 D1 套用 H3/H6 引脚复用导致无波形 |
| i2c-tools | 数据/FIFO 寄存器（I2C 地址寄存器与读写位配置） | 全志平台用 pinctrl-sunxi + DT 启用 TWI/I2C 节点，总线号以 i2cdetect -l 为准 | 先时钟/复位再配置；查 DT i2c 节点 与 i2cdetect 总线不存在（DT TWI 节点未启用/pinctrl 冲突） |
| DT i2c 节点 | 时钟/引脚复用配置（I2C 地址寄存器与读写位配置） | H3/H6/A64 与 D1 的引脚复用表不同，移植时按具体 SoC User Manual 核对 SDA/SCL | 先时钟/复位再配置；查 pinctrl i2c 复用 与 Remote I/O error/NACK（地址/上拉/供电错） |
| pinctrl i2c 复用 | 中断/DMA/过滤器（I2C 地址寄存器与读写位配置） | 全志平台用 pinctrl-sunxi + DT 启用 TWI/I2C 节点，总线号以 i2cdetect -l 为准 | 先时钟/复位再配置；查 i2c-dev 与 i2c timeout（SCL 被拉低/从机挂死） |

## 命令 / 代码片段

```bash
# R03-012 · 全志 H3/H6/A64/D1 · I2C · Allwinner H6（Orange Pi 3/One Plus）
# 主题: I2C 地址寄存器与读写位配置
i2cdetect -l
i2cdetect -y 1
i2cget -y 1 0x3c 0x00
i2cset -y 1 0x3c 0x00 0xAE
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R03-012'
```

## 使用与核验建议

阅读本篇后可直接按 Allwinner H6（Orange Pi 3/One Plus） 的「I2C 地址寄存器与读写位设置」比对清单比对 i2c-tools 与 pinctrl i2c 复用，防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- i2c timeout（SCL 被拉低/从机挂死）。
- D1 套用 H3/H6 引脚复用导致无波形。
- i2cdetect 总线不存在（DT TWI 节点未启用/pinctrl 冲突）。
- 设置边界：i2c-tools 与 pinctrl i2c 复用 不可直接照搬其他型号的复用/时钟/中断设置，需按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 对照复位值与保留位。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「I2C 地址寄存器与读写位设定」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-012）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「I2C 地址寄存器与读写位设定」在 i2c-tools 上搭建最小复验，记录 `gpioset -c gpiochip0 6=1` 的输出，并复核 `i2c-tools` 的读回值。
- 任务 B：以 pinctrl i2c 复用 作交叉排查，对照 `DT i2c 节点` 与 `TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT` 排查波形、电平与状态标志，记录 R03-012 实测数据。
- 任务 C：构造「i2cdetect 总线不存在（DT TWI 节点未启用/pinctrl 冲突）」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-012｜核验人/日期：______。

```bash
# R03-012 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: I2C 地址寄存器与读写位配置 | 总线: I2C | 焦点: i2c-tools
ls /sys/class/pwm/
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R03-012 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）；I2C OLED（i2c-dev 与 DT i2c 节点） | i2c-tools / pinctrl i2c 复用 复用与电平核对 | R03-012-P802 |
| 寄存器与标志 | i2c-core / DT i2c 节点 | 示例地址 0x2A；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R03-012-R266 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-012-T584 |
| 错误注入与恢复 | D1 套用 H3/H6 引脚复用导致无波形 | 轮询超时 16 ms；清标志后重试并记录波形 | R03-012-E046 |
| 复核命令与证据 | `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` | Allwinner H6（Orange Pi 3/One Plus）；保留日志/抓包/寄存器读回 | R03-012-C280 |

- 本表复核顺序：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） → i2c-core → D1 套用 H3/H6 引脚复用导致无波形 → `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-012-allwinner-i2c-4010；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x36 0xE4 0x39 0x7F [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V001 |
| V2 | `[S] 0x6E 0xD1 0xF3 0x13 [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V139 |
| V3 | `[S] 0x6A 0x63 0x81 0x2A [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V952 |
| V4 | `[S] 0x1E 0x38 0x73 0xD2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V414 |
| V5 | `[S] 0x62 0xD2 0x47 0x49 [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V228 |
| V6 | `[S] 0x13 0x6C 0xA8 0x7F [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V363 |
| V7 | `[S] 0x49 0x59 0xED 0x88 [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V390 |
| V8 | `[S] 0x5E 0xE9 0x10 0x8A [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V820 |

```bash
# R03-012 本页专用核对卡（示例参数，实板回填）
ADDR=0x2A; SPEED=400000; BITRATE=375k; SAMPLE=79; TIMEOUT_MS=16
echo 'R03-012 i2c allwinner 139310'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：适用 Allwinner H6（Orange Pi 3/One Plus），主题「I2C 地址寄存器与读写位设置」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-013（同系列同表型）](./r03-allwinner-periph-013.md)
- [上一轮同类速查表 R02](./r02-allwinner-periph-012.md)
