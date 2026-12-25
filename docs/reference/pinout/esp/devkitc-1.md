---
title: "ESP32-S3-DevKitC-1 引脚映射"
sidebar_label: "ESP32-S3-DevKitC-1"
description: "ESP32-S3-DevKitC-1 完整引脚映射：J1/J3 排针、禁用脚、Strapping、ADC/触摸通道、JTAG、外设默认脚与供电。"
---

# ESP32-S3-DevKitC-1 引脚映射

> 本页是 ESP32-S3-DevKitC-1 的完整排针与选脚速查；芯片与模组选脚原则见 [ESP32-S3 开发板页](../../../hardware/boards/esp/esp32-s3)。

## 排针对照表

### 左排（J1）

| 序号 | 丝印 | GPIO | 特殊功能 |
| --- | --- | --- | --- |
| 1 | 3V3 | — | 3.3V 电源 |
| 2 | 3V3 | — | 3.3V 电源 |
| 3 | RST | EN | 复位 |
| 4 | 4 | GPIO4 | ADC1_CH3, TOUCH4 |
| 5 | 5 | GPIO5 | ADC1_CH4, TOUCH5 |
| 6 | 6 | GPIO6 | ADC1_CH5, TOUCH6 |
| 7 | 7 | GPIO7 | ADC1_CH6, TOUCH7 |
| 8 | 15 | GPIO15 | ADC2_CH4, U0RTS, XTAL_32K_P |
| 9 | 16 | GPIO16 | ADC2_CH5, U0CTS, XTAL_32K_N |
| 10 | 17 | GPIO17 | ADC2_CH6, U1TXD |
| 11 | 18 | GPIO18 | ADC2_CH7, U1RXD |
| 12 | 8 | GPIO8 | ADC1_CH7, **I2C SDA** |
| 13 | 3 | GPIO3 | ADC1_CH2, strapping |
| 14 | 46 | GPIO46 | strapping |
| 15 | 9 | GPIO9 | ADC1_CH8, **I2C SCL** |
| 16 | 10 | GPIO10 | ADC1_CH9, **SPI SS** |
| 17 | 11 | GPIO11 | ADC2_CH0, **SPI MOSI** |
| 18 | 12 | GPIO12 | ADC2_CH1, **SPI SCK** |
| 19 | 13 | GPIO13 | ADC2_CH2, **SPI MISO** |
| 20 | 14 | GPIO14 | ADC2_CH3, SPI WP |
| 21 | 5V | — | 5V 电源 |
| 22 | G | — | 地 |

### 右排（J3）

| 序号 | 丝印 | GPIO | 特殊功能 |
| --- | --- | --- | --- |
| 1 | G | — | 地 |
| 2 | TX | GPIO43 | UART0 TX, CLK_OUT1 |
| 3 | RX | GPIO44 | UART0 RX, CLK_OUT2 |
| 4 | 1 | GPIO1 | ADC1_CH0, TOUCH1 |
| 5 | 2 | GPIO2 | ADC1_CH1, TOUCH2 |
| 6 | 42 | GPIO42 | MTMS（JTAG） |
| 7 | 41 | GPIO41 | MTDI（JTAG） |
| 8 | 40 | GPIO40 | MTDO（JTAG） |
| 9 | 39 | GPIO39 | MTCK（JTAG） |
| 10 | 38 | GPIO38 | **RGB LED（v1.1 板）** |
| 11 | 37 | — | ⚠️ **Flash/PSRAM 占用** |
| 12 | 36 | — | ⚠️ **Flash/PSRAM 占用** |
| 13 | 35 | — | ⚠️ **Flash/PSRAM 占用** |
| 14 | 0 | GPIO0 | **BOOT 键**, strapping |
| 15 | 45 | GPIO45 | strapping（VDD_SPI 电压） |
| 16 | 48 | GPIO48 | **RGB LED（v1.0 板）** |
| 17 | 47 | GPIO47 | SPI 时钟差分对 |
| 18 | 21 | GPIO21 | — |
| 19 | 20 | GPIO20 | ADC2_CH9, **USB D+** |
| 20 | 19 | GPIO19 | ADC2_CH8, **USB D-** |
| 21 | G | — | 地 |
| 22 | G | — | 地 |

## ⚠️ 禁止使用

| 引脚 | 原因 |
| --- | --- |
| **GPIO35 / 36 / 37** | WROOM-1 的 Octal Flash/PSRAM 占用，**接了会损坏固件甚至变砖** |
| GPIO19 / 20 | 用原生 USB 时被占用（不用 USB 时可用） |
| GPIO43 / 44 | UART0 调试口，占用后看不到日志 |
| GPIO0 | 复位时被采样，接模块可能导致意外进下载模式 |
| GPIO45 | 决定 Flash 电压，选错会开不了机 |
| GPIO46 | strapping 脚，复位瞬间被采样，外设慎接 |

![ESP32-S3 引脚能力分区：先认禁区再排外设——GPIO35/36/37 被 Octal Flash 与 PSRAM 占用、接了会写坏固件甚至变砖，GPIO33/34 模组内部建议避开，GPIO19/20 用原生 USB 时被占用，GPIO43/44 是 UART0 调试口，GPIO0/3/45/46 是复位瞬间被采样的 strapping 脚；ADC1 在 GPIO1～10、ADC2 在 GPIO11～20，剩下的（GPIO1～18 等）才是自由引脚；S3 没有任何仅输出脚](/img/diagrams/esp32-pin-capability-map.svg)

## 深睡眠可唤醒引脚

Deep Sleep 时**只有 RTC 域 GPIO0～GPIO21 能作为唤醒源**。想用 GPIO22 以上唤醒，只能用 `esp_sleep_enable_ext1_wakeup()` 配合 RTC IO，或改用 Light Sleep。

## RGB LED 版本差异

| 板子版本 | RGB LED |
| --- | --- |
| ESP32-S3-DevKitC-1 **v1.0**（首批） | **GPIO48** |
| ESP32-S3-DevKitC-1 **v1.1** | **GPIO38** |

不确定时两个都写上，或看板上丝印或日期。

![板载 WS2812 RGB 灯的数据线：v1.0 板接 GPIO48、v1.1 板接 GPIO38，两个批次只差这一根线接哪个脚；它是可寻址灯珠，颜色和亮度靠特定时序的脉冲编码，普通 digitalWrite 点不亮](/img/diagrams/esp32-wire-rgb-led.svg)

## 常用引脚规划建议

| 功能 | 推荐引脚 | 理由 |
| --- | --- | --- |
| I2C | 8 / 9 | Arduino 默认值，也是 S3 的 FSPIHD/FSPIHD 外设脚但平时空着 |
| SPI | 12 / 11 / 13 / 10 | Arduino 默认值（FSPI 完整一组） |
| 备用 UART | 16(TX) / 17(RX) | 没有额外外设功能冲突（S3 没有 DAC，别按老教程避开 25/26） |
| ADC（只用 ADC1） | 1～10 | **WiFi 开启时 ADC2 不可用** |
| 触摸 | 1～14 | |
| LED | 4 / 5 | |

## 常见模块接线速查

| 模块 | 电源 | 信号 |
| --- | --- | --- |
| SSD1306 OLED | 3V3 | SDA→8, SCL→9 |
| DHT11/22 | 3V3 | DATA→任意 + 4.7kΩ 上拉 |
| SD 卡（SPI） | 3V3 | SCK→12, MISO→13, MOSI→11, CS→10 |
| ST7789 LCD | 3V3 | SCK→12, MOSI→11, DC→13, CS→10, RST→14, BL→21 |
| OV2640 摄像头 | 3V3 | 占用 15 个脚，见 [摄像头章节](../../../course/l4-peripherals/touch-camera) |
| WS2812 灯带 | 5V（+共地） | DIN→任意，**必须共地** |
| 舵机 | **独立 5V** | 信号→任意 |

## 查芯片实际信息

```bash
# Flash 大小、MAC 地址、芯片型号
esptool.py --chip esp32s3 --port COM5 flash_id
```

**模块型号命名规则**：`ESP32-S3-WROOM-1-N16R8` = N16R8 表示 16MB Flash + 8MB PSRAM。

## ADC 与触摸通道全表

ESP32-S3 有两组 ADC、14 路电容触摸，**通道号和 GPIO 号不是一回事**，写代码时用的是通道号。

| GPIO | ADC1 | ADC2 | 触摸 | 备注 |
| --- | --- | --- | --- | --- |
| GPIO1 | CH0 | — | TOUCH1 | |
| GPIO2 | CH1 | — | TOUCH2 | |
| GPIO3 | CH2 | — | TOUCH3 | strapping，慎用 |
| GPIO4 | CH3 | — | TOUCH4 | |
| GPIO5 | CH4 | — | TOUCH5 | |
| GPIO6 | CH5 | — | TOUCH6 | |
| GPIO7 | CH6 | — | TOUCH7 | |
| GPIO8 | CH7 | — | TOUCH8 | 默认 I2C SDA |
| GPIO9 | CH8 | — | TOUCH9 | 默认 I2C SCL |
| GPIO10 | CH9 | — | TOUCH10 | 默认 SPI SS |
| GPIO11 | — | CH0 | TOUCH11 | 默认 SPI MOSI |
| GPIO12 | — | CH1 | TOUCH12 | 默认 SPI SCK |
| GPIO13 | — | CH2 | TOUCH13 | 默认 SPI MISO |
| GPIO14 | — | CH3 | TOUCH14 | |
| GPIO15 | — | CH4 | — | |
| GPIO16 | — | CH5 | — | |
| GPIO17 | — | CH6 | — | |
| GPIO18 | — | CH7 | — | |
| GPIO19 | — | CH8 | — | USB D- |
| GPIO20 | — | CH9 | — | USB D+ |

**两条铁律**：

1. **WiFi / BLE 开启时 ADC2 不可用**（射频占用），读出来全是 4095 或直接报错。要联网又要采模拟量，只能全排到 ADC1（GPIO1～10）。
2. **S3 没有 DAC**。老 ESP32 教程里的 GPIO25/26 输出模拟电压在 S3 上不存在，替代方案是 LEDC 做 PWM 再 RC 滤波，或用外部 I2S DAC。

:::warning[S3 上不存在的 GPIO]
ESP32-S3 的 GPIO 编号只有 **0～21 与 26～48**。GPIO22～25 在 S3 上根本不存在，网上抄来的代码如果用了 22/23/24/25，编译能过但引脚无响应——因为那是老 ESP32 的编号。
:::

## Strapping 脚：复位瞬间被采样

这四个脚在上电/复位的一瞬间会被芯片读取电平，**决定启动方式**。外设如果把它们拉错电平，板子会表现为"烧录失败"或"程序不跑"。

| GPIO | 作用 | 电平含义 | 接线建议 |
| --- | --- | --- | --- |
| GPIO0 | 启动模式选择 | 1 = 正常 Flash 启动；0 = 下载模式 | 板载 BOOT 键，别外接下拉 |
| GPIO3 | JTAG 信号源 | 0 = USB-JTAG；1 = 排针 JTAG | 别在复位时被拉低 |
| GPIO45 | VDD_SPI 电压 | 0 = 3.3V；1 = 1.8V | 拉错会开不了机，接了外设务必确认 |
| GPIO46 | ROM 日志打印 | 0 = 打印；1 = 关闭 | 一般悬空 |

**排查口诀**：板子插上就进下载模式（串口一直等 `....`）→ 先怀疑 GPIO0 被外设拉低；烧录完不运行 → 怀疑 GPIO45/46。

## JTAG 调试脚

| 信号 | GPIO | 说明 |
| --- | --- | --- |
| MTCK | GPIO39 | JTAG 时钟 |
| MTDO | GPIO40 | JTAG 数据输出 |
| MTDI | GPIO41 | JTAG 数据输入 |
| MTMS | GPIO42 | JTAG 模式选择 |

DevKitC-1 上这四个脚已经引到排针，可以直接接 ESP-Prog 或用 OpenOCD 的 `esp_usb_jtag`（走 USB 口，不占排针）。**占了这四个脚就失去硬件断点能力**，调试期建议留空。

## 外设默认脚（Arduino-ESP32 约定）

S3 有 GPIO 交换矩阵（GPIO Matrix），理论上绝大多数外设可以路由到任意引脚；下表只是"库默认值"，改 `begin()` 参数就能换。

| 外设 | 默认脚 | 可改吗 |
| --- | --- | --- |
| I2C | SDA=8, SCL=9 | 可，`Wire.begin(sda, scl)` |
| SPI（FSPI） | SCK=12, MISO=13, MOSI=11, SS=10 | 可，`SPI.begin(sck, miso, mosi, ss)` |
| UART0（日志） | TX=43, RX=44 | 不建议改 |
| USB CDC | D-=19, D+=20 | 不可改 |
| LED | 48（v1.0）/ 38（v1.1） | — |
| ADC | 见上表 | 通道固定，脚不可换 |

## 供电与电流

| 项 | 数值 | 说明 |
| --- | --- | --- |
| 板载 3V3 输出能力 | 约 600 mA | 由 USB 5V 经 LDO 变换，扣除芯片自身约 100 mA 后的余量 |
| 单个 GPIO 拉/灌电流 | 建议 ≤ 20 mA，极限 40 mA | 直驱 LED 要串 220Ω～1kΩ |
| 所有 GPIO 电流总和 | 建议 ≤ 200 mA | 超了会掉压复位 |
| WiFi 发射瞬时电流 | 峰值约 350 mA | 供电不足的典型现象是"一联网就重启" |
| 5V 引脚 | 直通 USB | 可给舵机、灯带取电，但**必须共地** |

:::caution[大电流外设必须独立供电]
舵机、直流电机、WS2812 灯带、继电器不要从板载 3V3 取电。正确做法：外设用独立 5V 电源，**GND 与开发板 GND 连在一起**，信号线照常接 GPIO。共地这一步漏了，表现为"信号乱跳"或"完全不动"。
:::

## 按用途选脚的四条原则

1. **能不用 strapping 脚就不用**（0/3/45/46），省掉一类玄学故障。
2. **模拟量只排 ADC1**（1～10），除非确定永远不联网。
3. **要中断的输入脚避开 39～42**，留作 JTAG 调试。
4. **RGB 灯、USB、UART0 三组脚先固定下来**，剩下的再分给外设。

排完脚建议直接画一张自己的接线表贴在工作台，比记住 40 多个编号靠谱。
