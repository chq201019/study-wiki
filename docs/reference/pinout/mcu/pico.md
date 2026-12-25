---
title: "Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板） 引脚映射"
sidebar_label: "Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）"
description: "Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板） 引脚映射速查：引脚定义、电源约束、复用功能与禁区。"
---

# Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板） 引脚映射

> 本页是「Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）」的引脚、电源与接线约束速查，内容同步自[开发板图鉴](../../../hardware/boards/mcu/pico.mdx)。接线前请以实物丝印、板卡 revision 与芯片数据手册核对。

## 引脚、电源与接线

### 先记住三个数字：30 / 26 / 40

| 数字 | 含义 |
| --- | --- |
| **30** | RP2040 一共有 30 个用户 GPIO（GP0～GP29），另有 6 个 QSPI 专用脚接 Flash |
| **26** | 这块板**真正引到排针上**的 GPIO 个数：GP0～GP22 + GP26～GP28 |
| **40** | 排针总针数（两根各 20 针），其中 26 个是 GPIO，其余是地、电源和 RUN |

**没引出的 4 个是 GP23 / GP24 / GP25 / GP29**——它们在板上被电源管理、VBUS 检测、板载 LED、VSYS 电压检测占用了。另外那 3 个 DEBUG 焊盘不算在 40 针里。

### 一侧 20 针（USB 朝上时的**左列**，从上到下）

| 针号 | 丝印 | 类型 | 芯片脚 | 丝印标注的常用复用 |
| --- | --- | --- | --- | --- |
| 1 | GP0 | I/O | GP0 | UART0 TX / I2C0 SDA / SPI0 RX |
| 2 | GP1 | I/O | GP1 | UART0 RX / I2C0 SCL / SPI0 CSn |
| 3 | GND | 地 | — | — |
| 4 | GP2 | I/O | GP2 | I2C1 SDA / SPI0 SCK |
| 5 | GP3 | I/O | GP3 | I2C1 SCL / SPI0 TX |
| 6 | GP4 | I/O | GP4 | I2C0 SDA / SPI0 RX |
| 7 | GP5 | I/O | GP5 | I2C0 SCL / SPI0 CSn |
| 8 | GND | 地 | — | — |
| 9 | GP6 | I/O | GP6 | I2C1 SDA / SPI0 SCK |
| 10 | GP7 | I/O | GP7 | I2C1 SCL / SPI0 TX |
| 11 | GP8 | I/O | GP8 | I2C0 SDA / SPI1 RX |
| 12 | GP9 | I/O | GP9 | I2C0 SCL / SPI1 CSn |
| 13 | GND | 地 | — | — |
| 14 | GP10 | I/O | GP10 | I2C1 SDA / SPI1 SCK |
| 15 | GP11 | I/O | GP11 | I2C1 SCL / SPI1 TX |
| 16 | GP12 | I/O | GP12 | UART0 TX / I2C0 SDA / SPI1 RX |
| 17 | GP13 | I/O | GP13 | UART0 RX / I2C0 SCL / SPI1 CSn |
| 18 | GND | 地 | — | — |
| 19 | GP14 | I/O | GP14 | I2C1 SDA / SPI1 SCK |
| 20 | GP15 | I/O | GP15 | I2C1 SCL / SPI1 TX |

### 另一侧 20 针（**右列**，从下往上数针号 21～40；即 USB 朝上时第 40 针在最上面）

| 针号 | 丝印 | 类型 | 芯片脚 | 说明 |
| --- | --- | --- | --- | --- |
| 21 | GP16 | I/O | GP16 | SPI0 RX / I2C0 SDA |
| 22 | GP17 | I/O | GP17 | SPI0 CSn / I2C0 SCL / UART0 RX |
| 23 | GND | 地 | — | — |
| 24 | GP18 | I/O | GP18 | SPI0 SCK / I2C1 SDA |
| 25 | GP19 | I/O | GP19 | SPI0 TX / I2C1 SCL |
| 26 | GP20 | I/O | GP20 | I2C0 SDA / SPI0 RX |
| 27 | GP21 | I/O | GP21 | I2C0 SCL / SPI0 CSn |
| 28 | GND | 地 | — | — |
| 29 | GP22 | I/O | GP22 | 普通 GPIO（无默认外设） |
| 30 | RUN | 输入 | RP2040 使能脚 | 内部约 50 kΩ 上拉；**拉低即复位**，等于复位键 |
| 31 | GP26 | I/O / ADC | GP26（ADC0） | 模拟输入 0，I2C1 SDA |
| 32 | GP27 | I/O / ADC | GP27（ADC1） | 模拟输入 1，I2C1 SCL |
| 33 | AGND | 模拟地 | — | 接传感器地，采样更干净 |
| 34 | GP28 | I/O / ADC | GP28（ADC2） | 模拟输入 2 |
| 35 | ADC_VREF | 输入 | ADC 基准 | 默认由 3V3 经滤波供给；**外加电压不要超过 3.3 V** |
| 36 | 3V3(OUT) | 电源输出 | — | 板载 3.3 V 输出，**给外设的能力见第七节** |
| 37 | 3V3_EN | 输入 | 电源使能 | 拉低关掉 3.3 V；内部上拉到 VSYS，**别长期硬拉低** |
| 38 | GND | 地 | — | — |
| 39 | VSYS | 电源输入 | — | 板子主输入，**1.8～5.5 V**，电池接这里 |
| 40 | VBUS | 电源 | — | USB 的 5 V，经二极管进 VSYS；**别从这里倒灌 5 V** |

:::tip[两个反直觉的针号]
- **GP14 / GP15 在第 19、20 针，不是板子末尾**——很多人照着"GP0 到 GP22 顺排"去数，结果数到 GP13 就断了。
- **右列针号是"从下往上"数的**：第 40 针（VBUS）在最上面，第 21 针在最下面。**排版按机械位置走，不按数字大小走。**
:::

### 板内被占用的脚（能测不能用）

| 引脚 | 被谁占用 | 后果 |
| --- | --- | --- |
| **GP23** | 板上开关电源的省电模式控制 | 外接负载会把电源管理搞乱 |
| **GP24** | USB 供电检测（插着 USB 时为高） | 当输入用会误判供电状态 |
| **GP25** | 板载 LED（Pico / Pico 2） | 只能点灯；**Pico W 上这个脚是无线芯片的 WL_GPIO0，点它不亮灯** |
| **GP29** | ADC3，测 VSYS 的三分之一分压 | 不能接外部模拟量；Pico W 上还被无线 SPI 复用，**SPI 事务期间读不到 VSYS** |
| **6 个 QSPI 脚** | 外挂 Flash 的总线 | 根本没引到排针上，**想接也接不到** |
| **BOOTSEL** | QSPI Flash 片选 | 不是 GPIO；程序里没有"读 BOOTSEL 键"这回事 |

### 电源引出点怎么用

| 引出点 | 是什么 | 能做什么 | 不能做什么 |
| --- | --- | --- | --- |
| VBUS（40） | USB 5 V | 给 5 V 小外设取电（**电流算进 USB 口的总预算**） | 别从外部往这里灌 5 V，会和 USB 打架 |
| VSYS（39） | 板子主输入，1.8～5.5 V | 接电池盒、接 5 V 电源做独立供电 | 超过 5.5 V 会损坏板子；**外部供电时别同时插 USB** |
| 3V3(OUT)（36） | 板载 3.3 V 输出 | 给传感器、OLED、逻辑芯片 | 舵机、电机、继电器、灯带**绝对不能接** |
| 3V3_EN（37） | 3.3 V 使能 | 拉低关电（低功耗实验） | 别长期硬拉低，也别外加强上拉 |
| RUN（30） | 复位 | 接按钮做复位键；调试器用它复位 | 别外加强上拉 |
| GND / AGND | 地 | 所有外设必须共地 | AGND 只给模拟部分用 |

完整板卡介绍、开箱验证与排错见：[Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板） 开发板页](../../../hardware/boards/mcu/pico.mdx)。
