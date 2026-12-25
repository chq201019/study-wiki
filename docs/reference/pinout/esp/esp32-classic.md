---
title: "ESP32（ESP32-DevKitC V4） 引脚映射"
sidebar_label: "ESP32（ESP32-DevKitC V4）"
description: "ESP32（ESP32-DevKitC V4） 引脚映射速查：引脚定义、电源约束、复用功能与禁区。"
---

# ESP32（ESP32-DevKitC V4） 引脚映射

> 本页是「ESP32（ESP32-DevKitC V4）」的引脚、电源与接线约束速查，内容同步自[开发板图鉴](../../../hardware/boards/esp/esp32-classic.mdx)。接线前请以实物丝印、板卡 revision 与芯片数据手册核对。

## 引脚、电源与接线

### 先记住34 个可用 pad，编号不连续

经典 ESP32 的 GPIO 编号**不连续**。芯片编号范围是 0～39，但：

- **GPIO24 在编号里根本不存在**
- **GPIO20、28、29、30、31 未引出到封装**，软件上不可用
- 对外可用的 34 个 pad 是：**0～19、21～23、25～27、32～39**

```text
可用： 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19
       21 22 23 25 26 27 32 33 34 35 36 37 38 39
不存在 / 未引出：20 24 28 29 30 31
仅输入：34 35 36 37 38 39
```

我核对了本机 ESP-IDF 的 `components/soc/esp32/include/soc/gpio_num.h` 和 `soc_caps.h`：有效 GPIO 掩码排除了 24、28、29、30、31，输出掩码又额外排除了 34～39。

### 电源引脚（DevKitC / NodeMCU-32S 类板子）

| 丝印 | 是什么 | 能做什么 | 不能做什么 |
| --- | --- | --- | --- |
| **5V**（有时标 VIN） | USB 进来的 5 V | 给外设供电（电流受 USB 口限制） | 不要一边从这里供电一边插 USB，两个 5 V 会打架 |
| **3V3** | 板载 LDO 输出的 3.3 V | 给传感器、OLED、逻辑芯片供电 | **舵机、电机、继电器绝不能接** |
| **G / GND** | 地 | 所有外设必须共地 | — |
| **EN / CHIP_PU** | 芯片使能复位脚 | 接按键到地即复位 | 不能悬空，板子上已配上拉和 RC 电路 |

:::danger[3V3 到底能给多少电流]
开发板上的 LDO（DevKitC V4 常见 AMS1117-3.3 一类 SOT-223 器件）标称 **1 A 级**，但 AMS1117 手册给的 SOT-223 保证功耗上限是 1.2 W，5 V 降到 3.3 V 时持续电流远低于 1 A。**这点余量要分给 ESP32 自己、WiFi 发射峰值、你的 OLED、你的传感器**。

真实后果：接一个 SG90 舵机，静态测试一切正常，一让它动，板子就重启——串口刷 `Brownout detector was triggered`。这不是代码问题，是供电塌了。舵机供电的完整分析见 [舵机控制](../../../hardware/servo)。

**判断标准：任何「会动」的东西（舵机、电机、继电器、蜂鸣器）都从独立电源取电，只共地，不共 3V3。**
:::

### 绝对不能碰的脚

| 引脚 | 被谁占用 | 碰了会怎样 |
| --- | --- | --- |
| **GPIO6 ～ GPIO11** | 模组内部 SPI Flash 的 CLK / MISO / MOSI / HD / WP / CS0 | **最典型的禁区**：接了外设后电平被打乱，芯片从 Flash 取指失败，**根本不启动，串口一片死寂** |
| **GPIO16 / 17** | 仅 WROVER 模组：外挂 PSRAM 的片选 / 时钟（数据线与 Flash 共用） | 在 WROVER 板上接外设会打乱 PSRAM；纯 WROOM-32 板上这两个脚空闲可用 |
| **GPIO34 ～ GPIO39** | 仅输入脚，没有输出驱动器，也没有内部上下拉 | 接 LED 不亮；当输入必须外加确定电平，悬空读数是乱码 |
| **GPIO1 / GPIO3** | UART0 的 TXD / RXD，也就是日志口 | 占了就看不到 `ESP_LOG` 输出，等于调试瞎了 |
| **GPIO0 / 2 / 5 / 12 / 15** | Strapping 脚，复位瞬间被采样 | 复位瞬间电平被外设拉错会开不了机，见下表 |

:::warning[为什么偏偏是 6 ～ 11]
模组里的 Flash 走芯片专用的 MSPI 总线。我核对了本机 ESP-IDF 的 `components/soc/esp32/include/soc/spi_pins.h`：

```c
#define MSPI_IOMUX_PIN_NUM_CLK    6
#define MSPI_IOMUX_PIN_NUM_MISO   7
#define MSPI_IOMUX_PIN_NUM_MOSI   8
#define MSPI_IOMUX_PIN_NUM_HD     9
#define MSPI_IOMUX_PIN_NUM_WP     10
#define MSPI_IOMUX_PIN_NUM_CS0    11
```

这六个脚虽然被引到了开发板排针上，但**内部已经接死 Flash**。你一驱动它，就等于往正在跑数据的总线上强行灌电平，破坏的是正在执行的代码本身。**接线前先把 6～11 在脑子里划掉。**

WROVER 模组的 PSRAM 占用 16/17，见 WROVER 数据手册的管脚说明表。
:::

### 关于「仅输入脚」34 ～ 39

| 型号 | 有没有仅输入脚 |
| --- | --- |
| 经典 ESP32 | **有，GPIO34～39，连输出都做不到** |
| ESP32-S3 | 没有，45 个脚全是双向的 |

这一点很重要：老教程里「GPIO34 只能输入，不能接 LED」的说法，在 S3 上完全不适用；但在经典 ESP32 上是硬约束。我核对了 `soc_caps.h` 里的输出掩码：

```c
/* GPIO >= 34 are input only */
#define SOC_GPIO_VALID_OUTPUT_GPIO_MASK \
    (SOC_GPIO_VALID_GPIO_MASK & ~(0ULL | BIT34 | BIT35 | BIT36 | BIT37 | BIT38 | BIT39))
```

这六个脚**没有软件使能的上拉 / 下拉电阻**。它们的典型用途是接模拟量输入（ADC1 的通道正好落在这几个脚上，见下表）；当普通按键输入时，必须外加上拉或下拉电阻，不能指望芯片内部。

### Strapping 脚（复位瞬间被采样）

Strapping 是「上电或复位那一刻，芯片读几个脚的电平来决定怎么启动」的机制。这几个脚只在复位释放的瞬间被采样，之后就是普通 GPIO。经典 ESP32 一共有 5 个 strapping 脚：**GPIO0、GPIO2、GPIO5、GPIO12（MTDI）、GPIO15（MTDO）**。

| 引脚 | 内部默认 | 决定什么 | 复位时的电平含义 | 你能怎么用 |
| --- | --- | --- | --- | --- |
| **GPIO0** | 上拉 | 启动模式：SPI 启动还是下载启动 | 1 = SPI Flash 启动；0 = 串口下载启动 | 已接 BOOT 按键；**别外接下拉** |
| **GPIO2** | 下拉 | 下载模式的附加条件 | SPI 启动时任意值；下载模式要求 GPIO0 = 0 且 GPIO2 = 0（数据手册 Table 3-3） | 可以用，但别在复位瞬间被拉高 |
| **GPIO12**（MTDI） | 下拉 | 内置 LDO（VDD_SDIO）电压 | 0 = **3.3 V**；1 = **1.8 V** | **最容易出事的一个**，见下方警告 |
| **GPIO15**（MTDO） | 上拉 | 启动过程中 U0TXD 是否打印日志 | 1 = 正常打印；0 = 上电静默 | 可用，别加上拉之外的强拉 |
| **GPIO5** | 上拉 | SDIO 从机的采样 / 输出时序沿 | 复位瞬间采样，启动后可改 | 普通脚，避免复位瞬间接强上下拉 |

:::danger[GPIO12 上电被拉高的后果]
GPIO12（MTDI）决定给模组 Flash / PSRAM 供电的内置 LDO 电压。模组内置的是 **3.3 V** Flash，所以上电瞬间 GPIO12 **必须保持低电平**。

如果你的外设（很多 I2C 模块板载 4.7 kΩ 上拉到 3.3 V）在复位瞬间把 GPIO12 拉高，芯片会把 VDD_SDIO 切成 **1.8 V**，Flash 供电电压对不上，于是**根本不启动，串口一片死寂**——和 GPIO45 在 S3 上的坑是同类问题。

现象是「板子完全不工作，连 ROM 日志都没有」。**第一件事就是拔掉 GPIO12 上的所有东西。** 数据手册 Strapping 表里也明确写了：模组内置 3.3 V SPI Flash，上电时不能将 MTDI 置 1。
:::

### ADC 通道分布

| ADC 单元 | 通道数 | 对应 GPIO | 注意事项 |
| --- | --- | --- | --- |
| **ADC1** | 8（通道 0～7） | **36、37、38、39、32、33、34、35** | **首选**，WiFi 开着也能用 |
| **ADC2** | 10（通道 0～9） | **4、0、2、15、13、12、14、27、25、26** | **WiFi 开启时不可用**（射频抢占硬件） |
| 分辨率 | 12 位（0～4095） | 全部通道 | 经典 ESP32 最高就是 12 位 |

这条映射我对着 `components/soc/esp32/include/soc/adc_channel.h` 逐个抄的：`ADC1_CHANNEL_0_GPIO_NUM` 是 36，`ADC2_CHANNEL_0_GPIO_NUM` 是 4，`ADC2_CHANNEL_8_GPIO_NUM` 是 25。

这是新手最容易踩的一条：「为什么我的 ADC 读数一直是 0 或者乱跳？」——因为接了 ADC2 的脚，同时又开了 WiFi。ESP-IDF 的 oneshot 驱动会在 WiFi 与 ADC2 之间做仲裁，结果通常是读失败（超时/无效值），也可能读到被射频干扰的值。

**ADC 衰减档与量程**（VDD3P3 = 3.3 V，数据手册 Table 4-4 的 eFuse 校准后结果）：

| 衰减档 | 可测输入电压范围 | 校准后总误差（最大） | 说明 |
| --- | --- | --- | --- |
| `ADC_ATTEN_DB_0`（atten = 0） | 100 mV ～ 950 mV | ±23 mV | 量程最小，线性最好 |
| `ADC_ATTEN_DB_2_5`（atten = 1） | 100 mV ～ 1250 mV | ±30 mV | — |
| `ADC_ATTEN_DB_6`（atten = 2） | 150 mV ～ 1750 mV | ±40 mV | — |
| `ADC_ATTEN_DB_12`（atten = 3） | 150 mV ～ 2450 mV | ±60 mV | 量程最大；读数超过约 2450 mV 后精度明显变差（Table 4-3 注） |

:::tip[ADC 的选脚原则]
**只规划 ADC1（GPIO32～39）。** 站内 [10 ADC](../../../hardware/esp-basics/10-adc) 和 [35 ADC 深度](../../../hardware/esp-basics/35-adc-esp) 里有完整的衰减档位、校准和真实精度讨论。

另外注意：经典 ESP32 的 **ADC2 不支持 DMA 连续转换**（`SOC_ADC_DIG_SUPPORTED_UNIT()` 只对 unit 0 返回 1）；要 DMA 采样只能用 ADC1。
:::

### 常用功能推荐引脚

| 功能 | 推荐脚 | 理由 |
| --- | --- | --- |
| I2C（软件或硬件都行） | **GPIO21（SDA）/ GPIO22（SCL）** | 经典 ESP32 常用默认约定 |
| SPI（用户 SPI2 / HSPI） | **14 SCK / 13 MOSI / 12 MISO / 15 CS** | HSPI 的 IOMUX 脚，走硬件路径最快 |
| SPI（用户 SPI3 / VSPI） | **18 SCK / 23 MOSI / 19 MISO / 5 CS** | VSPI 的 IOMUX 脚 |
| 备用 UART | **GPIO17（TX）/ GPIO16（RX）** | 注意 16 在 WROVER 上被占 |
| ADC | **GPIO32～39** | 只有 ADC1 在 WiFi 下稳定 |
| 触摸 | **4、0、2、15、13、12、14、27、33、32** | 10 个触摸通道 |
| DAC | **GPIO25（通道 0）/ GPIO26（通道 1）** | 仅此两路，不可换脚 |
| LED / 继电器 | **GPIO4、16、17、18、19、21、22、23** | 无特殊功能，优先用这些 |
| 板载 LED | 常见 **GPIO2** | 不同批次位置不同，看板子丝印 |

上面 SPI 那组也是对着 `spi_pins.h` 抄的：`HSPI_IOMUX_PIN_NUM_CLK 14 / MOSI 13 / MISO 12 / CS 15`，`VSPI_IOMUX_PIN_NUM_CLK 18 / MOSI 23 / MISO 19 / CS 5`。

### 深睡眠唤醒的引脚限制

**只有 RTC 域内的 GPIO 能做深睡眠唤醒源。** 我核对过 `soc_caps.h`，`SOC_RTCIO_PIN_COUNT` 是 18；RTC IO 通道落在 GPIO36/37/38/39/34/35/25/26/33/32/4/0/2/15/13/12/14/27 上。

把唤醒按键接到非 RTC 脚（比如 18、19、21～23）→ 深睡眠后再也醒不过来，只能断电重来。这条在 [31 低功耗](../../../hardware/esp-basics/31-lowpower) 里反复强调。

完整板卡介绍、开箱验证与排错见：[ESP32（ESP32-DevKitC V4） 开发板页](../../../hardware/boards/esp/esp32-classic.mdx)。
