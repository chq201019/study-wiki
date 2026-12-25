---
title: "ESP32-S3（ESP32-S3-DevKitC-1） 引脚映射"
sidebar_label: "ESP32-S3（ESP32-S3-DevKitC-1）"
description: "ESP32-S3（ESP32-S3-DevKitC-1） 引脚映射速查：引脚定义、电源约束、复用功能与禁区。"
---

# ESP32-S3（ESP32-S3-DevKitC-1） 引脚映射

> 本页是「ESP32-S3（ESP32-S3-DevKitC-1）」的引脚、电源与接线约束速查，内容同步自[开发板图鉴](../../../hardware/boards/esp/esp32-s3.mdx)。接线前请以实物丝印、板卡 revision 与芯片数据手册核对。

## 引脚、电源与接线

### 先记住三个数字：45 / 0～21 / 26～48

ESP32-S3 的 GPIO 编号**不连续**：0～21 有 22 个，26～48 有 23 个，一共 **45 个**。**GPIO22、23、24、25 这四个编号在芯片里根本不存在**，写 `gpio_set_level(GPIO_NUM_23, 1)` 只会返回一个错误。这是我见过的第一个"照抄老代码就翻车"的地方——经典 ESP32 的 GPIO22/23 是正常的 I2C 脚。

```text
可用： 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21
       26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48
不存在：22 23 24 25
```

我核对了本机 ESP-IDF 的 `components/soc/esp32s3/include/soc/gpio_num.h`，里面从 `GPIO_NUM_21` 直接跳到 `GPIO_NUM_26`，中间四个编号根本没有定义。

### 电源引脚（DevKitC-1）

| 丝印 | 是什么 | 能做什么 | 不能做什么 |
| --- | --- | --- | --- |
| **5V** | USB 进来的 5 V | 给外设供电（电流受 USB 口限制） | 不要一边从这里供电一边插 USB，两个 5 V 会打架 |
| **3V3** | 板载 LDO 输出的 3.3 V | 给传感器、OLED、逻辑芯片供电 | **舵机、电机、继电器绝不能接** |
| **G** | 地 | 所有外设必须共地 | — |

:::danger[3V3 到底能给多少电流]
开发板上的 LDO 只标"5 V 转 3.3 V"，**没有标额定电流**（ESP32-S3-DevKitC-1 用户指南的硬件说明就这一句）；
实际能出多少取决于板上那颗器件的型号（同类板常见 AMS1117 档 800 mA～1 A 量级，**以你板子上的丝印为准**）。
厂商原理图检查单给的下限是：**单电源供电时 3.3 V 输出不小于 500 mA**。这 500 mA～1 A 要分给
ESP32 自己、WiFi 发射峰值（表 5-7 里 802.11b 峰值 340 mA），再分给你的 OLED、你的传感器。

真实后果：接一个 SG90 舵机，静态测试一切正常，一让它动，板子就重启——串口刷 `Brownout detector was triggered`。这不是代码问题，是供电塌了。舵机供电的完整分析见 [舵机控制](../../../hardware/servo)。

**判断标准：任何"会动"的东西（舵机、电机、继电器、蜂鸣器）都从独立电源取电，只共地，不共 3V3。**
:::

### 绝对不能碰的脚

| 引脚 | 被谁占用 | 碰了会怎样 |
| --- | --- | --- |
| **GPIO35 / 36 / 37** | Octal Flash / PSRAM 的 SPI 信号线 | **最严重**：一驱动就把 Flash 总线的数据打乱，程序立刻崩，反复几次可能写坏 Flash 内容，板子起不来（俗称变砖），只能用 `esptool.py erase_flash` 救 |
| **GPIO33 / 34** | Octal Flash 的 D4 / D5 数据线 | 原理上同样是禁区，但 **DevKitC-1 根本没把它们引到排针上**，所以你碰不到 |
| **GPIO19 / 20** | 原生 USB 的 D- / D+ | 用原生 USB 时不能接别的东西；不用原生 USB 时可以当普通脚 |
| **GPIO43 / 44** | UART0 的 TX / RX，也就是你的日志口 | 占了就看不到 `ESP_LOG` 输出，等于瞎了 |
| **GPIO0** | BOOT 按键 + strapping（复位瞬间被采样） | 复位时被拉低会进下载模式，程序不跑 |
| **GPIO45 / 46** | strapping | 复位瞬间电平不对会开不了机；外设慎接，别加上拉下拉 |

:::warning[为什么偏偏是 35 / 36 / 37]
模组里的 Flash 和 PSRAM 走的是芯片专用的 MSPI 总线，不占用你能用的那些 GPIO。但在 **Octal（八线）模式**下，这条总线要多出 4 根数据线，落点如下：

我核对了本机 ESP-IDF 的 `components/soc/esp32s3/include/soc/spi_pins.h`：

```c
/* MSPI：模组内部 Flash / PSRAM 走的引脚 */
#define MSPI_IOMUX_PIN_NUM_D4   33
#define MSPI_IOMUX_PIN_NUM_D5   34
#define MSPI_IOMUX_PIN_NUM_D6   35
#define MSPI_IOMUX_PIN_NUM_D7   36
#define MSPI_IOMUX_PIN_NUM_DQS  37
```

- **GPIO33 / 34（D4 / D5）**：DevKitC-1 **没有把它们引到排针上**，你在板子上根本找不到，所以碰不到
- **GPIO35 / 36 / 37（D6 / D7 / DQS）**：**引出来了**，而且丝印就标着 35/36/37 —— 这才是真正要防的三个脚

**结论：排针上不能碰的就是 35/36/37 这三个。** 站内 [引脚速查](..) 的口径与此完全一致。买的是不带 PSRAM 的 N4 版本时这几个脚理论可用，**但同一块板子的不同批次可能不一样，别赌**。
:::

### 关于"仅输入脚"

| 型号 | 有没有仅输入脚 |
| --- | --- |
| 经典 ESP32 | **有，GPIO34～39，连输出都做不到** |
| ESP32-S3 | **没有，45 个脚全是双向的** |

这一点很重要：老教程里"GPIO34 只能输入，不能接 LED"的说法在 S3 上完全不适用。我核对了 `soc_caps.h` 里的这两行：

```c
#define SOC_GPIO_VALID_GPIO_MASK         (0x1FFFFFFFFFFFFULL & ~(0ULL | BIT22 | BIT23 | BIT24 | BIT25))
#define SOC_GPIO_VALID_OUTPUT_GPIO_MASK  (SOC_GPIO_VALID_GPIO_MASK)   /* 两者完全相同 */
```

**S3 没有任何仅输入脚。** 但"能输出"不等于"该输出"——上面那张禁区表优先级更高。

### Strapping 脚（复位瞬间被采样）

strapping 是"上电或复位那一刻，芯片读几个脚的电平来决定怎么启动"的机制。这几个脚只在复位释放的瞬间被采样，之后就是普通 GPIO。

| 引脚 | 决定什么 | 正常电平 | 你能怎么用 |
| --- | --- | --- | --- |
| **GPIO0** | 从 Flash 启动还是进串口下载模式 | 高（内部上拉） | 已接 BOOT 按键；**别外接下拉** |
| **GPIO3** | JTAG 信号来源（内置 USB-JTAG 还是外部脚） | 高 | 一般悬空，别加下拉 |
| **GPIO45** | VDD_SPI 电压（3.3 V 还是 1.8 V） | 低 | **最危险的一个**，选错直接开不了机 |
| **GPIO46** | 启动模式相关的采样位 | 低 | 可以接输入设备，别加**上拉** |

:::danger[GPIO45 是最容易被外设搞坏的一个]
GPIO45 决定 Flash 的供电电压。模组内部 Flash 大多是 3.3 V 的，此时 GPIO45 必须保持低。

如果你在 GPIO45 上接了一个自带上拉电阻的模块（很多 I2C 模块板载 4.7 kΩ 上拉到 3.3 V），复位瞬间它被拉高，芯片以为 Flash 是 1.8 V 的，于是**根本不启动，串口一片死寂**。

现象是"板子完全不工作，连 ROM 日志都没有"。**第一件事就是拔掉 GPIO45 上的所有东西。**
:::

### ADC 通道分布

| ADC 单元 | 通道 | 对应 GPIO | 注意事项 |
| --- | --- | --- | --- |
| **ADC1** | 0～9 | **GPIO1～GPIO10** | **首选**，WiFi 开着也能用 |
| ADC2 | 0～9 | **GPIO11～GPIO20** | **WiFi 开启时不可用**（射频抢硬件） |
| 分辨率 | 12 位（0～4095） | 全部通道 | S3 最高就是 12 位 |

这条映射我对着 `components/soc/esp32s3/include/soc/adc_channel.h` 逐个抄的：`ADC1_CHANNEL_0_GPIO_NUM` 是 1，`ADC1_CHANNEL_9_GPIO_NUM` 是 10，`ADC2_CHANNEL_0_GPIO_NUM` 是 11。

这是新手最容易踩的一条："为什么我的 ADC 读数一直是 0 或者乱跳？"——因为接了 GPIO11～20，同时又开了 WiFi。

:::tip[ADC 的选脚原则]
**只规划 ADC1（GPIO1～10）。** 站内 [10 ADC](../../../hardware/esp-basics/10-adc) 和 [35 ADC 深度](../../../hardware/esp-basics/35-adc-esp) 里有完整的衰减档位、校准和真实精度讨论。

S3 的 ADC 在最高衰减档（ESP-IDF v5.4 起写作 **12 dB**，旧版写作 11 dB）下的有效测量区间，
按数据手册 **Table 5-6（ADC 校准结果）** 是 **0～2900 mV、总误差 ±50 mV**：靠近两端（几十 mV 以内、
或接近 2900 mV）读数不可信，中间段才是可用区。ESP-IDF 的 ADC 文档现在也只给"参考数据手册
ADC Characteristics 查量程"，不再在驱动文档里写死一个区间。
:::

### 常用功能推荐引脚

| 功能 | 推荐脚 | 理由 |
| --- | --- | --- |
| I2C（软件或硬件都行） | **GPIO8 (SDA) / GPIO9 (SCL)** | Arduino 默认值，站内教程一致 |
| SPI（用户 SPI2） | **12 SCK / 11 MOSI / 13 MISO / 10 CS** | SPI2 的固定 IOMUX 脚，走硬件路径最快 |
| 备用 UART | **GPIO17 (TX) / GPIO18 (RX)** | UART1 默认脚 |
| ADC | **GPIO1～10** | 只有 ADC1 稳定 |
| 触摸 | **GPIO1～14** | 触摸通道只到 14 |
| LED / 继电器 | **GPIO4 / GPIO5 / GPIO6 / GPIO7** | 无特殊功能，随便用 |
| 板载 RGB 灯 | **GPIO48（v1.0）或 GPIO38（v1.1）** | 两个批次不同 |
| 深睡眠唤醒 | **GPIO0～21 之内** | RTC 域只覆盖到 21 |

上面 SPI 那组也是对着 `spi_pins.h` 抄的：`SPI2_IOMUX_PIN_NUM_CLK 12 / MOSI 11 / MISO 13 / CS 10`。

:::warning[板载 RGB 灯的两个版本]
**ESP32-S3-DevKitC-1 v1.0 的 RGB 灯在 GPIO48，v1.1 改到了 GPIO38。** 两块板外观几乎一样。

代码里最省事的写法是两个脚都点一遍（点错的那个不会亮，也不会坏）。判断依据：板子背面的版本丝印，或者"哪个脚点亮哪个"。这个坑在 [ESP 系列总览](../../../hardware/esp/) 里也标了出来。
:::

### 深睡眠唤醒的引脚限制

**只有 GPIO0～21 落在 RTC 域里，能做深睡眠唤醒源。** 我核对过 `soc_caps.h` 里的 `SOC_RTCIO_PIN_COUNT` 是 22。

把唤醒按键接到 GPIO35（很常见的省脚思路）→ 深睡眠后再也醒不过来，只能断电重来。这是站内 [31 低功耗](../../../hardware/esp-basics/31-lowpower) 里反复强调的一条。

完整板卡介绍、开箱验证与排错见：[ESP32-S3（ESP32-S3-DevKitC-1） 开发板页](../../../hardware/boards/esp/esp32-s3.mdx)。
