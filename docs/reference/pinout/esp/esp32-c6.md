---
title: "ESP32-C6（ESP32-C6-DevKitC-1） 引脚映射"
sidebar_label: "ESP32-C6（ESP32-C6-DevKitC-1）"
description: "ESP32-C6（ESP32-C6-DevKitC-1） 引脚映射速查：引脚定义、电源约束、复用功能与禁区。"
---

# ESP32-C6（ESP32-C6-DevKitC-1） 引脚映射

> 本页是「ESP32-C6（ESP32-C6-DevKitC-1）」的引脚、电源与接线约束速查，内容同步自[开发板图鉴](../../../hardware/boards/esp/esp32-c6.mdx)。接线前请以实物丝印、板卡 revision 与芯片数据手册核对。

## 引脚、电源与接线

### 先记住三个数字：30 / 0～30 / 6 个 Flash 脚

C6（QFN40）芯片一共有 **GPIO0～GPIO30** 共 31 个编号，其中可用 GPIO 为 30 个（GPIO27 与 VDD_SPI 引脚复用：片内 Flash 由 VDD_SPI 供电时它只能当电源脚，只有 Flash 改由外部供电才能配置成普通 GPIO）。QFN32 封装只引出 22 个。模组把除 Flash 总线外的脚引到排针上，WROOM 模组对外提供 23 个 GPIO。

### 绝对不能碰的脚

| 脚 | 功能 | 碰了会怎样 |
| --- | --- | --- |
| **GPIO24** | SPI Flash CS0（SPICS0） | 打乱 Flash 总线，程序跑飞甚至起不来 |
| **GPIO25** | SPI Flash MISO（SPIQ） | 同上 |
| **GPIO26** | SPI Flash WP（SPIWP） | 同上 |
| **GPIO28** | SPI Flash HD（SPIHD） | 同上 |
| **GPIO29** | SPI Flash CLK（SPICLK） | 同上 |
| **GPIO30** | SPI Flash MOSI（SPID） | 同上 |
| **GPIO27** | **VDD_SPI 电源脚**（与 GPIO27 复用） | 默认当普通 IO 会直接影响 Flash 供电；只有 Flash 外供电时才可配置成 GPIO27 |

这 6 个 Flash 脚的对应关系来自 ESP-IDF `components/soc/esp32c6/include/soc/spi_pins.h` 和数据手册 Table 2-4。**接线前先把 24、25、26、28、29、30 这六个号从你的引脚分配表里划掉。**

### 其他被专用功能占用的脚

| 脚 | 专用功能 | 说明 |
| --- | --- | --- |
| **GPIO12** | USB Serial/JTAG **D-** | 用 USB 串口/JTAG 时不能当普通 IO |
| **GPIO13** | USB Serial/JTAG **D+** | 同上 |
| **GPIO16** | U0TXD（UART0 发送） | 默认日志口，占了没法看启动日志 |
| **GPIO17** | U0RXD（UART0 接收） | 同上 |
| **GPIO4 / 5 / 6 / 7** | JTAG MTMS / MTDI / MTCK / MTDO | 4、5 同时是 Strapping 脚；6、7 复用 LP I2C，见下表 |
| **GPIO18～23** | SDIO 从机 CMD / CLK / DATA0～3 | 不用 SDIO 从机时可释放给 GPIO 矩阵 |

### Strapping 脚（复位瞬间被采样）

C6 一共有 **5 个 Strapping 脚**：**GPIO4（MTMS）、GPIO5（MTDI）、GPIO8、GPIO9、GPIO15**。这些脚在 CHIP_PU 拉高复位的瞬间被锁存，决定启动模式等配置；复位释放后才作为普通 IO 使用。

| Strapping 脚 | 采样什么 | 默认电平 | 备注 |
| --- | --- | --- | --- |
| **GPIO8** | 启动模式位之一；同时控制 ROM 消息是否从 UART0 打印 | 浮空 | 还连着板载 RGB 灯的数据脚 |
| **GPIO9** | 启动模式位之一 | **内部弱上拉（默认 1）** | 拉成 0 会进入 Joint Download 下载模式 |
| **GPIO4（MTMS）** | SDIO 采样 / 驱动时钟边沿 | 浮空 | 也是 JTAG 脚 |
| **GPIO5（MTDI）** | SDIO 采样 / 驱动时钟边沿 | 浮空 | 也是 JTAG 脚 |
| **GPIO15** | JTAG 信号来源选择（Pad JTAG 还是 USB JTAG） | 浮空，无内部上下拉 | 外部电平必须确定 |

启动模式真值表（数据手册 Table 3-3）：

| 启动模式 | GPIO8 | GPIO9 |
| --- | --- | --- |
| SPI Boot（从 Flash 正常启动） | 任意值 | **1**（默认） |
| Joint Download Boot（USB-JTAG / UART / SDIO 下载） | 1 | 0 |
| 非法组合，应避免 | 0 | 0 |

:::danger[Strapping 脚上别接会把电平拉死的外设]
复位瞬间，如果 GPIO8 / GPIO9 被外设拉到错误电平，芯片会进下载模式或者直接起不来，表现为"板子插上去没反应、串口刷下载模式日志"。接传感器、LED、按键之前先查这张表；GPIO8 本身还驱动板载 RGB 灯，复用它时要知道这个背景。
:::

### LP 核能用的脚：GPIO0～7

深睡眠下 HP IO MUX 不工作，只有 **LP IO MUX** 可用。C6 的 LP GPIO 就是 **GPIO0～GPIO7**（LP_GPIO0～7），由 **VDDPST1** 供电：

| LP GPIO | 复用的 LP 外设功能 |
| --- | --- |
| LP_GPIO0（GPIO0） | LP_UART_DTRN / ADC1_CH0 / XTAL_32K_P |
| LP_GPIO1（GPIO1） | LP_UART_DSRN / ADC1_CH1 / XTAL_32K_N |
| LP_GPIO2（GPIO2） | LP_UART_RTSN / ADC1_CH2 |
| LP_GPIO3（GPIO3） | LP_UART_CTSN / ADC1_CH3 |
| LP_GPIO4（GPIO4） | LP_UART_RXD / ADC1_CH4 |
| LP_GPIO5（GPIO5） | LP_UART_TXD / ADC1_CH5 |
| LP_GPIO6（GPIO6） | **LP_I2C_SDA** / ADC1_CH6 |
| LP_GPIO7（GPIO7） | **LP_I2C_SCL** |

深睡眠唤醒源也只在这 8 个脚里（`soc_caps.h`：`SOC_GPIO_DEEP_SLEEP_WAKE_VALID_GPIO_MASK` = BIT0～BIT7）。**GPIO8 以上的脚不能做深睡眠唤醒脚。**

### ADC 通道分布

C6 只有 **1 个 ADC（ADC1）**，7 个通道，全部在 GPIO0～6：

| ADC 通道 | 引脚 | 备注 |
| --- | --- | --- |
| ADC1_CH0 | GPIO0 | 同时是 LP_GPIO0 |
| ADC1_CH1 | GPIO1 | 同时是 LP_GPIO1 |
| ADC1_CH2 | GPIO2 | 同时是 LP_GPIO2 |
| ADC1_CH3 | GPIO3 | 同时是 LP_GPIO3 |
| ADC1_CH4 | GPIO4 | Strapping / JTAG 脚 |
| ADC1_CH5 | GPIO5 | Strapping / JTAG 脚 |
| ADC1_CH6 | GPIO6 | LP_I2C_SDA |

分辨率 12 位，采样率最高 100 kSPS（数据手册 Table 5-5）。四个衰减档对应量程：0～1000 mV / 0～1300 mV / 0～1900 mV / 0～3300 mV（Table 5-6）。**没有 ADC2**，所以不存在 S3 那种"开 WiFi 后 ADC2 读不了"的冲突；但 GPIO4 / GPIO5 是 Strapping 脚，做模拟输入要权衡。

### 常用功能推荐引脚（DevKitC-1 排针）

| 用途 | 推荐脚 | 说明 |
| --- | --- | --- |
| 普通数字输出 / 输入 | GPIO2、GPIO3、GPIO10、GPIO11 | 不在 Strapping / USB / Flash 名单里，最省心 |
| I2C（HP） | SDA / SCL 任意可映射脚，如 GPIO10 / GPIO11 | GPIO 矩阵映射，优先避开禁区 |
| SPI2（通用 SPI） | SCK=GPIO6、MOSI=GPIO7、MISO=GPIO2、CS=GPIO16 附近 | IOMUX 固定脚见 `spi_pins.h`，也可矩阵映射 |
| 普通 LED（电平翻转） | GPIO2 等空闲脚 | 板载 RGB 是 WS2812，见第八节说明 |
| 单总线（DHT / 红外） | 任意空闲脚，RMT 驱动 | 如 GPIO3 |
| LP I2C（深睡眠下用） | SDA=GPIO6、SCL=GPIO7 | 由 LP 核控制 |
| LP UART（深睡眠下用） | RXD=GPIO4、TXD=GPIO5 | 由 LP 核控制 |

完整排针对照见官方 DevKitC-1 用户指南 Header Block 表，站内 [引脚速查](..) 有通用映射规则。

完整板卡介绍、开箱验证与排错见：[ESP32-C6（ESP32-C6-DevKitC-1） 开发板页](../../../hardware/boards/esp/esp32-c6.mdx)。
