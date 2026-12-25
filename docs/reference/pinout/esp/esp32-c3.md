---
title: "ESP32-C3（ESP32-C3-DevKitM-1） 引脚映射"
sidebar_label: "ESP32-C3（ESP32-C3-DevKitM-1）"
description: "ESP32-C3（ESP32-C3-DevKitM-1） 引脚映射速查：引脚定义、电源约束、复用功能与禁区。"
---

# ESP32-C3（ESP32-C3-DevKitM-1） 引脚映射

> 本页是「ESP32-C3（ESP32-C3-DevKitM-1）」的引脚、电源与接线约束速查，内容同步自[开发板图鉴](../../../hardware/boards/esp/esp32-c3.mdx)。接线前请以实物丝印、板卡 revision 与芯片数据手册核对。

## 引脚、电源与接线

### 先记住编号范围：0～21，共 22 个

ESP32-C3 的 GPIO 编号是连续的 **0～21**，一共 22 个。我核对了 ESP-IDF 的 `soc_caps.h`：`SOC_GPIO_PIN_COUNT` 是 22，`SOC_GPIO_VALID_GPIO_MASK` 与 `SOC_GPIO_VALID_OUTPUT_GPIO_MASK` 完全相同——**C3 没有仅输入脚**，不存在经典 ESP32 上 GPIO34～39 那种"连输出都做不到"的脚。

但"编号存在"不等于"能自由用"，下面四类脚要先扣掉：

```text
可用0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21

GPIO11  : VDD_SPI 电源脚，默认不作 IO（数据手册 Table 2-1 注 8）
GPIO12～17: 接片内 Flash 的 SPI 总线，禁止当普通 IO
GPIO18  : USB D-
GPIO19  : USB D+
GPIO20  : UART0 RX
GPIO21  : UART0 TX
GPIO2/8/9: Strapping，复位瞬间被采样
GPIO4/5/6/7: JTAG 调试信号（MTMS/MTDI/MTCK/MTDO）
```

### 电源引脚（以官方 DevKit 板为例）

| 丝印 | 是什么 | 能做什么 | 不能做什么 |
| --- | --- | --- | --- |
| **5V** | USB 进来的 5 V | 给外设供电（电流受 USB 口和板载 LDO 限制） | 不要一边从这里供电一边另接电源，两个 5 V 会打架 |
| **3V3** | 板载 LDO 输出的 3.3 V | 给传感器、OLED、逻辑芯片供电 | **舵机、电机、继电器绝不能接** |
| **G / GND** | 地 | 所有外设必须共地 | — |

:::danger[3V3 到底能给多少电流]
开发板上的 LDO 额定电流有限，这路 3.3 V 要分给 ESP32 自己、WiFi 发射峰值、OLED、传感器。真实后果：接一个 SG90 舵机，静态测试正常，一让它动，板子重启——串口刷 `Brownout detector was triggered`。这不是代码问题，是供电塌了。舵机供电的完整分析见 [舵机控制](../../../hardware/servo)。

**判断标准：任何"会动"的东西（舵机、电机、继电器、蜂鸣器）都从独立电源取电，只共地，不共 3V3。**
:::

### 绝对不能碰的脚

| 引脚 | 被谁占用 | 碰了会怎样 |
| --- | --- | --- |
| **GPIO12** | 片内 Flash 的 SPIHD（HOLD#） | 一驱动就打乱 Flash 总线，程序崩溃；反复误操作可能影响 Flash 内容 |
| **GPIO13** | 片内 Flash 的 SPIWP（WP#） | 同上 |
| **GPIO14** | 片内 Flash 的 SPICS0（片选） | 同上 |
| **GPIO15** | 片内 Flash 的 SPICLK（时钟） | 同上，时钟线最敏感 |
| **GPIO16** | 片内 Flash 的 SPID（MOSI） | 同上 |
| **GPIO17** | 片内 Flash 的 SPIQ（MISO） | 同上 |
| **GPIO18** | USB D- | 用原生 USB 时不能接别的东西；不用 USB 时按数据手册说明重配置后可作普通脚 |
| **GPIO19** | USB D+ | 同上 |
| **GPIO20** | UART0 RX（日志口） | 占了就看不到 `ESP_LOG` 输出，等于瞎了 |
| **GPIO21** | UART0 TX（日志口） | 同上 |
| **GPIO2 / GPIO8 / GPIO9** | Strapping，复位瞬间被采样 | 复位时电平不对会进错启动模式；外设慎接，别随便加上拉下拉 |
| **GPIO4 / 5 / 6 / 7** | JTAG：MTMS / MTDI / MTCK / MTDO | 做 JTAG 调试时占用；不用调试可作普通脚 |

:::warning[为什么偏偏是 12～17 这六个脚]
模组里的 Flash 走芯片专用 SPI 总线。数据手册 Table 2-12（Pin Mapping Between Chip and In-package Flash）给出了这六根线的映射：GPIO12 SPIHD、GPIO13 SPIWP、GPIO14 SPICS0、GPIO15 SPICLK、GPIO16 SPID、GPIO17 SPIQ。

**Notice 原文：Do not use the pins connected to in-package flash for any other purposes.** 接上去看似偶尔能用，但破坏的是正在执行的代码本身，最坏情况是 Flash 内容被打乱、板子起不来，需要 `esptool.py erase_flash` 整片擦掉重来。接线前先把 12～17 从可用清单里划掉。
:::

### Strapping 脚（复位瞬间被采样）

strapping 是"上电或复位那一刻，芯片读几个脚的电平来决定怎么启动"的机制。这几个脚只在复位释放的瞬间被采样，锁存后整段运行期间保持，复位之后才释放为普通 IO。

| 引脚 | 决定什么 | 默认配置 | 你能怎么用 |
| --- | --- | --- | --- |
| **GPIO9** | 启动模式（SPI Boot / Joint Download Boot） | 弱上拉，默认位值 1 | 已接 BOOT 按键；**别外接下拉** |
| **GPIO8** | 启动模式参与采样；同时控制 ROM 日志打印通道 | 浮空 | 官方板载 RGB 灯在这个脚；接外设前想清楚 |
| **GPIO2** | 参与启动模式采样（注：实际不由它决定下载/启动，但建议上拉以防 glitch） | 浮空 | 可以接输入设备，别加**下拉** |

数据手册 Table 3-3（Chip Boot Mode Control）：

| 启动模式 | GPIO2 | GPIO8 | GPIO9 |
| --- | --- | --- | --- |
| SPI Boot（从 Flash 启动） | 1 | 任意值（建议 1） | 1 |
| Joint Download Boot（下载模式） | 1 | 1 | 0 |

:::danger[GPIO9 被外设拉低会直接不进程序]
GPIO9 是启动模式的关键采样位：复位时为低（且 GPIO8 为高）会进入下载模式，正常程序不跑。如果在 GPIO9 上接了一个自带上拉/下拉的模块，复位瞬间电平被拉错，现象就是"板子上电没反应、串口一片死寂"。**第一件事是拔掉 GPIO9 上的所有东西。** 另外 GPIO8 还控制 ROM 消息打印到哪个通道（UART0 还是 USB Serial/JTAG），复位时被外接电路拉扯也可能导致看不到启动日志。
:::

### ADC 通道分布

| ADC 单元 | 通道 | 对应 GPIO | 注意事项 |
| --- | --- | --- | --- |
| **ADC1** | 0～4 | **GPIO0～GPIO4** | **首选**，出厂校准；WiFi 开着也能用 |
| ADC2 | 0 | **GPIO5** | **与 WiFi 共享**；ESP-IDF 稳定版文档明确 ADC2 oneshot 不再支持（结果不稳定，见 Errata），可用 `CONFIG_ADC_ONESHOT_FORCE_USE_ADC2_ON_C3` 强制开启 |
| 分辨率 | 12 位（0～4095） | 全部通道 | 最高采样率 100 kSPS（数据手册 Table 5-5） |

这条映射对着 ESP-IDF `adc_channel.h` 逐个核对：`ADC1_CHANNEL_0_GPIO_NUM` 是 0，`ADC1_CHANNEL_4_GPIO_NUM` 是 4，`ADC2_CHANNEL_0_GPIO_NUM` 是 5。

ADC 衰减档位对应的推荐测量区间（数据手册 Table 5-6，总误差 ±10～±35 mV）：

| 衰减档 | 有效测量区间 |
| --- | --- |
| ATT0 | 0～750 mV |
| ATT1 | 0～1050 mV |
| ATT2 | 0～1300 mV |
| ATT3 | 0～2500 mV |

:::tip[ADC 的选脚原则]
**模拟量只规划 ADC1（GPIO0～4）。** ADC2 只有 GPIO5 一路，和 WiFi 共享、部分批次不稳，能不用就不用。站内 [10 ADC](../../../hardware/esp-basics/10-adc) 和 [35 ADC 深度](../../../hardware/esp-basics/35-adc-esp) 有衰减档位、校准和真实精度的完整讨论。
:::

### 常用功能推荐引脚

| 功能 | 推荐脚 | 理由 |
| --- | --- | --- |
| I2C（软件或硬件均可） | SDA / SCL 任选可用脚（如 **GPIO6 / GPIO7**） | 只有 1 个硬件 I2C，引脚走 GPIO 矩阵任意映射；避开 GPIO2/8/9 strapping 与 12～17 |
| SPI（用户 SPI2） | SCK / MOSI / MISO / CS 任选可用脚 | SPI2 支持 GPIO 矩阵映射；GPIO10 默认 FSPICS0 |
| 备用 UART（UART1） | 任选可用脚 | UART1 没有固定 IOMUX 脚，走 GPIO 矩阵 |
| ADC | **GPIO0～4** | 只有 ADC1 稳定可用 |
| LED / 继电器 | **GPIO3 / GPIO6 / GPIO7 / GPIO10** | 无特殊功能，相对干净 |
| 板载指示灯 | 官方板 RGB 灯 **GPIO8**；国产小板蓝灯 **GPIO8** | 官方板是可寻址 RGB，普通推挽点亮方式见第八节说明 |
| 深睡眠唤醒 | **GPIO0～GPIO5** 之内 | RTC 域只覆盖这 6 个脚 |

### 深睡眠唤醒的引脚限制

**只有 GPIO0～GPIO5 落在可唤醒域里**，能做 Deep Sleep 唤醒源。我核对过 `soc_caps.h`：可唤醒掩码是 `BIT0 | BIT1 | BIT2 | BIT3 | BIT4 | BIT5`。

把唤醒按键接到 GPIO8（很常见的省脚思路）→ 深睡眠后再也醒不过来，只能断电重来。这是站内 [31 低功耗](../../../hardware/esp-basics/31-lowpower) 反复强调的一条。

完整板卡介绍、开箱验证与排错见：[ESP32-C3（ESP32-C3-DevKitM-1） 开发板页](../../../hardware/boards/esp/esp32-c3.mdx)。
