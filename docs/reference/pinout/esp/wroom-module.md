---
title: "ESP32-S3-WROOM-1（邮票孔模组） 引脚映射"
sidebar_label: "ESP32-S3-WROOM-1（邮票孔模组）"
description: "ESP32-S3-WROOM-1（邮票孔模组） 引脚映射速查：引脚定义、电源约束、复用功能与禁区。"
---

# ESP32-S3-WROOM-1（邮票孔模组） 引脚映射

> 本页是「ESP32-S3-WROOM-1（邮票孔模组）」的引脚、电源与接线约束速查，内容同步自[开发板图鉴](../../../hardware/boards/esp/wroom-module.mdx)。接线前请以实物丝印、板卡 revision 与芯片数据手册核对。

## 引脚、电源与接线

### 先记住三个数字：41 / 40 / 36

| 数字 | 含义 |
| --- | --- |
| **41** | 模组的引脚总数：40 个半孔焊盘 + 1 个底部散热焊盘 EPAD |
| **40** | 三条边上的半孔总数：左 14、下 13、右 13（天线那头不排焊盘），焊盘节距 **1.27 mm** |
| **36** | 其中真正是 GPIO 的个数。八线 PSRAM 型号（`R8` / `R16V`）上只剩 **33** 个可用 |

ESP32-S3 芯片一共 45 个 GPIO，**GPIO26 ～ GPIO34 这 9 个没有引出到模组焊盘**：其中 GPIO26～GPIO32 是封装内 Flash 的 SPI0/1 总线，GPIO33/34 是 FSPI 高位信号（数据手册第 2.3.4 / 2.3.5 节把它们列为 P4 / P3 级）。

### 完整引脚表（第 1 ～ 41 脚）

| 脚号 | 丝印名 | 对应 GPIO | 复用与备注 |
| --- | --- | --- | --- |
| 1 | `GND` | — | 地 |
| 2 | `3V3` | — | **电源输入 3.0 ～ 3.6 V，全模组只有这一个电源脚** |
| 3 | `EN` | — | 复位/使能，高电平工作。**数据手册注明：不可悬空** |
| 4 | `IO4` | GPIO4 | RTC_GPIO4, TOUCH4, ADC1_CH3 |
| 5 | `IO5` | GPIO5 | RTC_GPIO5, TOUCH5, ADC1_CH4 |
| 6 | `IO6` | GPIO6 | RTC_GPIO6, TOUCH6, ADC1_CH5 |
| 7 | `IO7` | GPIO7 | RTC_GPIO7, TOUCH7, ADC1_CH6 |
| 8 | `IO15` | GPIO15 | RTC_GPIO15, U0RTS, ADC2_CH4, **XTAL_32K_P** |
| 9 | `IO16` | GPIO16 | RTC_GPIO16, U0CTS, ADC2_CH5, **XTAL_32K_N** |
| 10 | `IO17` | GPIO17 | RTC_GPIO17, U1TXD, ADC2_CH6 |
| 11 | `IO18` | GPIO18 | RTC_GPIO18, U1RXD, ADC2_CH7, CLK_OUT3 |
| 12 | `IO8` | GPIO8 | RTC_GPIO8, TOUCH8, ADC1_CH7, SUBSPICS1 |
| 13 | `IO19` | GPIO19 | U1RTS, ADC2_CH8, **USB D−** |
| 14 | `IO20` | GPIO20 | U1CTS, ADC2_CH9, **USB D+** |
| 15 | `IO3` | GPIO3 | TOUCH3, ADC1_CH2。**JTAG 源 strapping 脚，无内部上下拉** |
| 16 | `IO46` | GPIO46 | **strapping，内部弱下拉（默认 0）** |
| 17 | `IO9` | GPIO9 | TOUCH9, ADC1_CH8, FSPIHD |
| 18 | `IO10` | GPIO10 | TOUCH10, ADC1_CH9, FSPICS0, FSPIIO4 |
| 19 | `IO11` | GPIO11 | TOUCH11, ADC2_CH0, FSPID, FSPIIO5 |
| 20 | `IO12` | GPIO12 | TOUCH12, ADC2_CH1, FSPICLK, FSPIIO6 |
| 21 | `IO13` | GPIO13 | TOUCH13, ADC2_CH2, FSPIQ, FSPIIO7 |
| 22 | `IO14` | GPIO14 | TOUCH14, ADC2_CH3, FSPIWP, FSPIDQS |
| 23 | `IO21` | GPIO21 | RTC_GPIO21 |
| 24 | `IO47` | GPIO47 | SPICLK_P_DIFF（八线 Flash 才用；`R16V` 上为 1.8 V 电平） |
| 25 | `IO48` | GPIO48 | SPICLK_N_DIFF（同上） |
| 26 | `IO45` | GPIO45 | **strapping，内部弱下拉，决定 VDD_SPI 电压** |
| 27 | `IO0` | GPIO0 | **strapping，内部弱上拉，BOOT 键接这里** |
| 28 | `IO35` | GPIO35 | **八线 PSRAM 型号上不可用** |
| 29 | `IO36` | GPIO36 | **八线 PSRAM 型号上不可用** |
| 30 | `IO37` | GPIO37 | **八线 PSRAM 型号上不可用** |
| 31 | `IO38` | GPIO38 | FSPIWP, SUBSPIWP |
| 32 | `IO39` | GPIO39 | MTCK, CLK_OUT3 |
| 33 | `IO40` | GPIO40 | MTDO, CLK_OUT2 |
| 34 | `IO41` | GPIO41 | MTDI, CLK_OUT1 |
| 35 | `IO42` | GPIO42 | MTMS |
| 36 | `RXD0` | GPIO44 | **U0RXD，烧录与日志的接收脚** |
| 37 | `TXD0` | GPIO43 | **U0TXD，烧录与日志的发送脚** |
| 38 | `IO2` | GPIO2 | TOUCH2, ADC1_CH1 |
| 39 | `IO1` | GPIO1 | TOUCH1, ADC1_CH0 |
| 40 | `GND` | — | 地 |
| 41 | `EPAD` | — | 底部散热焊盘，接 GND |

:::tip[画封装别自己量]
乐鑫在第 11 章提供了**推荐 land pattern 的图、源文件（可用 Autodesk Viewer 打开）和 STEP 格式的 3D 模型**。直接用源文件比对着 PDF 量尺寸靠谱得多。

本表只保证"哪个脚是哪个信号"，焊盘几何以官方 land pattern 为准。
:::

### 不能碰的脚

| 引脚 | 状态 | 说明 |
| --- | --- | --- |
| **IO35 / IO36 / IO37** | `R8` / `R16V` 型号上**不可用** | 被八线 PSRAM 占用，数据手册明确写"不可用于其他用途" |
| **IO0** | 能当 IO，但**别外接较强上拉/下拉** | 复位时采样决定启动模式 |
| **IO46** | 能当 IO；**进下载模式时必须为低**（SPI 启动时可为任意值） | 进下载模式需要 IO0 = 0 **且** IO46 = 0 |
| **IO45** | 能当 IO，但**上电时不能为高** | 决定 VDD_SPI 电压；内部弱下拉 |
| **IO3** | 能当 IO，但**没有内部上下拉** | 只在 eFuse 烧了 `STRAP_JTAG_SEL` 时才被采样，官方要求它不能处于高阻态 |
| **IO19 / IO20** | 用原生 USB 或 USB-Serial-JTAG 时被占用 | 两者共用这对脚，同一时刻只能用其一 |
| **IO43 / IO44**（第 37 / 36 脚） | UART0 | 占了就看不到日志、烧不了程序 |
| **EN** | 不是 GPIO | 复位用，不能编程读写 |

启动模式在数据手册里是一张两行表：**IO0 = 1 → SPI 启动（正常运行）；IO0 = 0 且 IO46 = 0 → 联合下载模式（能烧录）。**

### 电源脚怎么接

| 引脚 | 是什么 | 能做什么 | 不能做什么 |
| --- | --- | --- | --- |
| `3V3`（第 2 脚） | 模组**唯一**的电源输入 | 接 3.0 ～ 3.6 V 稳压电源，就近放 10 μF + 0.1 μF | 别接 5 V；别接未经稳压的电池 |
| `GND`（第 1、40 脚 + EPAD） | 地 | 所有地都要接 | 只接一两个地，射频会变差 |

**模组内部所有电源域都已经并联好了**，你不需要、也没法在外面分别给 VDD3P3、VDD3P3_RTC 供电。这是模组相对裸芯片最大的便利之一。

完整板卡介绍、开箱验证与排错见：[ESP32-S3-WROOM-1（邮票孔模组） 开发板页](../../../hardware/boards/esp/wroom-module.mdx)。
