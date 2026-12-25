---
title: "ESP32-S2（ESP32-S2-Saola-1） 引脚映射"
sidebar_label: "ESP32-S2（ESP32-S2-Saola-1）"
description: "ESP32-S2（ESP32-S2-Saola-1） 引脚映射速查：引脚定义、电源约束、复用功能与禁区。"
---

# ESP32-S2（ESP32-S2-Saola-1） 引脚映射

> 本页是「ESP32-S2（ESP32-S2-Saola-1）」的引脚、电源与接线约束速查，内容同步自[开发板图鉴](../../../hardware/boards/esp/esp32-s2.mdx)。接线前请以实物丝印、板卡 revision 与芯片数据手册核对。

## 引脚、电源与接线

### 先记住三组数字：43 / 0～21 / 26～46

ESP32-S2 的 GPIO 编号**不连续**：0～21 有 22 个，26～46 有 21 个，一共 **43 个**。**GPIO22、23、24、25 这四个编号在芯片里根本不存在**，写 `gpio_set_level(GPIO_NUM_23, 1)` 只会返回错误。这是照抄老代码最容易翻车的地方——经典 ESP32 的 GPIO22/23 是正常的 I2C 脚。

```text
可用： 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21
       26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46
不存在：22 23 24 25
```

我核对了 IDF v5.5.2 的 `components/soc/esp32s2/include/soc/gpio_num.h`：枚举从 `GPIO_NUM_21` 直接跳到 `GPIO_NUM_26`，中间四个编号没有定义；`SOC_GPIO_PIN_COUNT` 是 47（编号空间到 46），有效掩码 `SOC_GPIO_VALID_GPIO_MASK` 把 22～25 位清掉了。数据手册 Table 2-3「IO MUX Functions」的 GPIO 列也是从 GPIO21 直接跳到 GPIO26，两边对得上。

### 电源引脚（Saola-1）

| 丝印 | 是什么 | 能做什么 | 不能做什么 |
| --- | --- | --- | --- |
| **5V** | USB 进来的 5 V | 给外设供电（电流受 USB 口限制） | 不要一边从这里供电一边插 USB，两个 5 V 会打架 |
| **3V3** | 板载 LDO 输出的 3.3 V | 给传感器、OLED、逻辑芯片供电 | **舵机、电机、继电器绝不能接** |
| **G** | 地 | 所有外设必须共地 | — |

:::danger[3V3 到底能给多少电流]
开发板上的 LDO 额定电流有限，这路 3.3 V 要分给 ESP32 自己、WiFi 发射峰值、OLED、传感器。真实后果：接一个 SG90 舵机，静态测试一切正常，一让它动，板子就重启——串口刷 `Brownout detector was triggered`。这不是代码问题，是供电塌了。舵机供电的完整分析见 [舵机控制](../../../hardware/servo)。

**判断标准：任何「会动」的东西（舵机、电机、继电器、蜂鸣器）都从独立电源取电，只共地，不共 3V3。**
:::

### 绝对不能碰的脚

| 引脚 | 被谁占用 | 碰了会怎样 |
| --- | --- | --- |
| **GPIO26～32** | SPI0/1 片上 Flash / PSRAM 总线（CS1、HD、WP、CS0、CLK、MISO、MOSI） | 驱动这些脚等于打乱正在跑代码的 Flash 总线，程序立刻崩，严重时写坏 Flash 内容 |
| **GPIO33～37** | 8 线（Octal/OPI）模式下的 D4～D7 与 DQS | 模组若用 OSPI 模式，这几根同样是禁区；Quad 模组下理论可配，但**同板不同批次可能不一样，别赌** |
| **GPIO19 / 20** | 原生 USB 的 D- / D+ | 用原生 USB 时不能接别的东西；不用 USB 时可以当普通脚（也是 ADC2_CH8 / CH9、U1RTS / U1CTS） |
| **GPIO43 / 44** | UART0 的 TX / RX，也就是日志口 | 占了就看不到 `ESP_LOG` 输出，等于瞎了 |
| **GPIO0** | BOOT 按键 + strapping（复位瞬间被采样） | 复位时被拉低会进下载模式，程序不跑 |
| **GPIO45 / 46** | strapping | 复位瞬间电平不对会开不了机；外设慎接，别随便加上拉下拉 |
| **GPIO39～42** | 外部 JTAG（MTCK / MTDO / MTDI / MTMS） | 不用 JTAG 调试时可作普通脚，但接了外设就没法外接调试器 |

:::warning[为什么 Flash 占用脚是 26～37]
模组里的 Flash 和 PSRAM 走芯片专用 MSPI 总线。我核对了 IDF `components/soc/esp32s2/include/soc/spi_pins.h`：CS1=GPIO26、HD=27、WP=28、CS0=29、CLK=30、MISO=31、MOSI=32，8 线模式下 D4～D7=GPIO33～36、DQS=GPIO37。

数据手册 Table 2-14「Pin Mapping Between Chip and Flash or PSRAM」按 Single / Dual / Quad / Octal 四种模式分别列了映射（它的 Pin No. 列是 QFN 封装脚号，不是 GPIO 编号，别对着那一列接线；GPIO 编号看 Table 2-3）。**结论：排针上规划外设时，先把 26～37 整段划掉。** 站内 [引脚速查](..) 的口径与此一致。
:::

### 关于「仅输入脚」

| 型号 | 有没有仅输入脚 |
| --- | --- |
| 经典 ESP32 | **有，GPIO34～39，连输出都做不到** |
| ESP32-S2 | **有 1 个：GPIO46，固定下拉，只能输入** |
| ESP32-S3 | 没有，45 个脚全双向 |

核对依据是 `soc_caps.h`：

```c
/* 0~46 valid except 22~25 */
#define SOC_GPIO_VALID_GPIO_MASK         (0x7FFFFFFFFFFFULL & ~(0ULL | BIT22 | BIT23 | BIT24 | BIT25))
/* GPIO 46 is input only */
#define SOC_GPIO_VALID_OUTPUT_GPIO_MASK  (SOC_GPIO_VALID_GPIO_MASK & ~(0ULL | BIT46))
```

**除了 GPIO46，其余 42 个有效脚都是双向的。** 但「能输出」不等于「该输出」——上面那张禁区表优先级更高。老教程里「GPIO34 只能输入」的说法在 S2 上不适用（那个号在 S2 上根本不存在）。

### Strapping 脚（复位瞬间被采样）

strapping 是「上电或复位那一刻，芯片读几个脚的电平来决定怎么启动」的机制。这几个脚只在复位释放的瞬间被采样，之后就是普通 GPIO。数据手册 Table 3-1、3-3：

| 引脚 | 决定什么 | 默认电平（内部电阻） | 你能怎么用 |
| --- | --- | --- | --- |
| **GPIO0** | 从 Flash 启动，还是进 Joint Download 下载模式 | 弱上拉，默认 1（SPI Boot） | 已接 BOOT 按键；**别外接下拉** |
| **GPIO45** | VDD_SPI 电压（3.3 V 还是 1.8 V） | 弱下拉，默认 0 | **最危险的一个**，选错直接开不了机 |
| **GPIO46** | 启动模式采样位 + ROM 日志输出通道选择 | 弱下拉，默认 0 | 可以接输入设备，别加上拉；它本身还是仅输入脚 |

:::danger[GPIO45 是最容易被外设搞坏的一个]
GPIO45 决定 Flash 的供电电压。模组内部 Flash 大多是 3.3 V 的，此时 GPIO45 必须保持低。

如果你在 GPIO45 上接了一个自带上拉电阻的模块（很多 I2C 模块板载 4.7 kΩ 上拉到 3.3 V），复位瞬间它被拉高，芯片以为 Flash 是 1.8 V 的，于是**根本不启动，串口一片死寂**。

现象是「板子完全不工作，连 ROM 日志都没有」。**第一件事就是拔掉 GPIO45 上的所有东西。**
:::

### ADC 通道分布

| ADC 单元 | 通道 | 对应 GPIO | 注意事项 |
| --- | --- | --- | --- |
| **ADC1** | 0～9 | **GPIO1～GPIO10** | **首选**，WiFi 开着也能用 |
| ADC2 | 0～9 | **GPIO11～GPIO20** | WiFi 开启时与射频共用，读数可能超时失败（驱动返回 `ESP_ERR_TIMEOUT`），关键采样别放这儿 |
| RTC 控制器（单次转换） | **12 位**（0～4095，Vref 1100 mV） | 全部通道 | DS 4.2.2.1 与 TRM 32.2.3.2 的换算公式；13 位只对 chip revision v0.0 |
| 数字控制器（DMA） | 12 位 | 全部通道 | TRM 32.2.3.2：12 位分辨率，`Vdata = Vref / 4095 × data` |

这条映射对着 `components/soc/esp32s2/include/soc/adc_channel.h` 逐个抄的：`ADC1_CHANNEL_0_GPIO_NUM` 是 1，`ADC1_CHANNEL_9_GPIO_NUM` 是 10，`ADC2_CHANNEL_0_GPIO_NUM` 是 11。

:::tip[ADC 的选脚原则]
**只规划 ADC1（GPIO1～10）。** 站内 [10 ADC](../../../hardware/esp-basics/10-adc) 和 [35 ADC 深度](../../../hardware/esp-basics/35-adc-esp) 里有完整的衰减档位、校准和真实精度讨论。

S2 各衰减档的有效测量区间见数据手册 Table 5-6：0 dB 档 0～700 mV、2.5 dB 档 0～950 mV、6 dB 档 0～1200 mV、11 dB 档 0～2300 mV。11 dB 档量程最大，但输入超过 **2450 mV** 后精度会明显变差（Table 5-5 的注），实际用建议留在这条线以下。
:::

:::warning[ADC 到底几位：13 位还是 12 位，取舍依据在这里]
这个分歧的根源是**芯片改版**，不是文档写错：

| 说法 | 出处 | 适用范围 |
| --- | --- | --- |
| 13 位，满量程 0～8191 | TRM v1.3 第 32.1 节注 | **只有 chip revision v0.0** |
| 12 位，满量程 0～4095 | DS v1.9 4.2.2.1；TRM v1.3 32.2.3.2 的 `Vdata = Vref / 4095 × data` | v1.0 及以后，也就是现在买得到的片子 |

数据手册 Revision History 的 v1.7（2024.07）写得很明确：按 PCN20240602，芯片从 revision v0.0 升到 v1.0，同时「更新了 Features 与 4.2.2.1 的 SAR ADC 分辨率」。所以 13 bit / 8191 是**给 v0.0 老片用的口径**，老教程和部分驱动版本沿用至今；对 v1.0 芯片，实际有效位就是 12 位。

**取舍：换算公式一律按 12 位、4095 满量程；Vref 设计值 1100 mV（单颗芯片的实际值在 1000～1200 mV 之间，要准就用校准 API）。** 只有确认手上是 v0.0 老片（极少见）才用 8191。
:::

### DAC 通道分布

| DAC 通道 | GPIO | 备注 |
| --- | --- | --- |
| **DAC_CHAN_0**（老名 DAC_CHANNEL_1） | **GPIO17** | 同时是 ADC2_CH6、U1TXD |
| **DAC_CHAN_1**（老名 DAC_CHANNEL_2） | **GPIO18** | 同时是 ADC2_CH7、U1RXD；**Saola-1 上这只脚接了板载 WS2812 RGB 灯** |

核对依据：`dac_channel.h` 与 HAL 层 `hal/dac_types.h` 注释——「DAC channel 0 is GPIO17(ESP32S2)」「DAC channel 1 is GPIO18(ESP32S2)」。**别照经典 ESP32 老教程接 GPIO25 / GPIO26**，那两个号在 S2 上不存在。

### 常用功能推荐引脚

| 功能 | 推荐脚 | 理由 |
| --- | --- | --- |
| I2C（软件或硬件都行） | **GPIO8 (SDA) / GPIO9 (SCL)** | 避开禁区，站内教程一致 |
| SPI（用户 SPI2） | **12 SCK / 11 MOSI / 13 MISO / 10 CS** | SPI2 固定 IOMUX 脚，走硬件路径最快（`spi_pins.h`） |
| 备用 UART（UART1） | **GPIO17 (TX) / GPIO18 (RX)** | 注意和 DAC、板载 RGB 灯复用；能换 GPIO 矩阵就换开 |
| ADC | **GPIO1～10** | 只有 ADC1 在 WiFi 下稳定 |
| DAC | **GPIO17**（CHAN0） | CHAN1 在 GPIO18，Saola-1 被 RGB 灯占用 |
| 触摸 | **GPIO1～14** | 触摸通道只到 14 |
| LED / 继电器 | **GPIO4 / GPIO5 / GPIO6 / GPIO7** | 无特殊功能，随便用 |
| 板载 RGB 灯（Saola-1） | **GPIO18** | WS2812 单线，走 RMT 驱动 |
| 深睡眠唤醒 | **GPIO0～21 之内** | RTC 域只覆盖到 21 |

SPI2 那组同样对着 `spi_pins.h` 抄的：`SPI2_IOMUX_PIN_NUM_CS 10 / MOSI 11 / CLK 12 / MISO 13 / WP 14 / HD 9`。SPI3 没有固定 IOMUX 脚，只能走 GPIO 矩阵。

### 深睡眠唤醒的引脚限制

**只有 GPIO0～21 落在 RTC 域里，能做深睡眠唤醒源。** 核对 `soc_caps.h`：`SOC_RTCIO_PIN_COUNT` 是 22；数据手册 Table 2-6「RTC Functions」列出的 RTC_GPIO0～RTC_GPIO21 正好覆盖 GPIO0～GPIO21，GPIO45 / 46 不在其中。

把唤醒按键接到 GPIO26 以上（很常见的省脚思路）→ 深睡眠后再也醒不过来，只能断电重来。这条在站内 [31 低功耗](../../../hardware/esp-basics/31-lowpower) 里反复强调。

完整板卡介绍、开箱验证与排错见：[ESP32-S2（ESP32-S2-Saola-1） 开发板页](../../../hardware/boards/esp/esp32-s2.mdx)。
