---
title: "ATmega328P（Arduino Uno R3） 引脚映射"
sidebar_label: "ATmega328P（Arduino Uno R3）"
description: "ATmega328P（Arduino Uno R3） 引脚映射速查：引脚定义、电源约束、复用功能与禁区。"
---

# ATmega328P（Arduino Uno R3） 引脚映射

> 本页是「ATmega328P（Arduino Uno R3）」的引脚、电源与接线约束速查，内容同步自[开发板图鉴](../../../hardware/boards/mcu/atmega328p.mdx)。接线前请以实物丝印、板卡 revision 与芯片数据手册核对。

## 引脚、电源与接线

### Uno R3 引脚映射总表

下表把 Arduino 脚号对应到芯片端口与复用功能，来自本机 AVR core 1.8.8 `variants/standard/pins_arduino.h` 与数据手册端口复用章节。**D0～D13 是数字脚，A0～A5 是模拟输入脚（也可当数字脚用）。**

| Arduino 脚 | 芯片端口 | 复用 / 备注 |
| --- | --- | --- |
| D0 | PD0 | **USART0 RX**，串口接收；下载与调试占用 |
| D1 | PD1 | **USART0 TX**，串口发送；下载与调试占用 |
| D2 | PD2 | **INT0** 外部中断 |
| D3 | PD3 | **INT1** 外部中断；PWM（TC2B） |
| D4 | PD4 | 普通数字 IO |
| D5 | PD5 | PWM（TC0B） |
| D6 | PD6 | PWM（TC0A） |
| D7 | PD7 | 普通数字 IO |
| D8 | PB0 | 普通数字 IO |
| D9 | PB1 | PWM（TC1A） |
| D10 | PB2 | PWM（TC1B）；SPI 从机选择 SS |
| D11 | PB3 | PWM（TC2A）；SPI MOSI |
| D12 | PB4 | SPI MISO |
| D13 | PB5 | SPI SCK；**板载 LED** |
| A0 | PC0 | ADC0 |
| A1 | PC1 | ADC1 |
| A2 | PC2 | ADC2 |
| A3 | PC3 | ADC3 |
| A4 | PC4 | ADC4；**TWI SDA** |
| A5 | PC5 | ADC5；**TWI SCL** |
| RESET | PC6 | 复位脚；低电平复位，不作普通 IO |
| AREF | — | ADC 外部参考电压输入脚 |

### 被内部功能占用、不要乱接的脚

| 引脚 | 占用原因 | 碰了会怎样 |
| --- | --- | --- |
| **D0 / D1（PD0/PD1）** | 硬件串口，bootloader 下载和串口日志都走这里 | 外接外设把这两脚拉住，会导致烧不进去、串口无输出 |
| **D10 / D11 / D12 / D13** | SPI 总线；D13 同时是板载 LED | 接了无关负载会干扰 SPI 设备；D13 点灯是正常指示 |
| **A4 / A5** | TWI（I2C）总线 | 接反或短路会让所有 I2C 设备掉线 |
| **RESET（PC6）** | 复位输入；板上有上拉和自动复位电容 | 被外部信号反复拉低，板子会一直复位、跑不起来 |
| **AREF** | 外接 ADC 基准时才用 | 不接外部基准时不要乱灌电压，否则内部参考选择会乱 |

### 电源引脚（Uno/Nano 排针）

| 丝印 | 是什么 | 能做什么 | 不能做什么 |
| --- | --- | --- | --- |
| **5V** | 板上稳压出的 5 V | 给 5 V 传感器、逻辑芯片供电，总电流有限 | 舵机、电机、继电器不能从这里取电 |
| **3V3** | 部分板卡板上 LDO 出的 3.3 V（Uno R3 原版不一定引出） | 给 3.3 V 小模块供电 | 电流很小，别带动力设备 |
| **VIN / VCC** | 外部电源输入（经稳压前） | 电池或外接电源接这里 | 输入电压超板卡设计范围会烧 LDO |
| **GND** | 地 | 所有外设必须共地 | 不共地时串口、传感器读数全乱 |

:::danger[5 V 和 3.3 V 绝不能混接]
ATmega328P 本身支持 1.8～5.5 V，但 **Uno/Nano 整板 IO 电平是 5 V**；Pro Mini 的 3.3 V 版本 IO 是 3.3 V。5 V 输出的传感器直连 3.3 V 板的 IO，电流会经保护二极管灌入芯片；反过来 3.3 V 信号进 5 V 板，高电平可能识别不可靠。**跨电平连接必须分压或电平转换芯片**，电平问题的通用讨论见 [电源与电平](../../../hardware/power-levels)（站内硬件栏目）。
:::

### PWM 引脚与定时器对应

本机 AVR core 映射（`digitalPinToTimer_PGM` 表）：

| Arduino 脚 | 定时器通道 | 定时器位数 | 备注 |
| --- | --- | --- | --- |
| D3 | TC2B | 8 位 | Timer2 另被 `tone()` 常用 |
| D5 | TC0B | 8 位 | **Timer0 已被 `millis()`/`delay()` 占用** |
| D6 | TC0A | 8 位 | 同上 |
| D9 | TC1A | 16 位 | Timer1 常被舵机库占用 |
| D10 | TC1B | 16 位 | 同上 |
| D11 | TC2A | 8 位 | |

### 模拟脚也能当数字脚

A0～A5 在 Arduino 里对应数字脚 14～19，可以 `pinMode(A0, OUTPUT)`、`digitalWrite(A0, HIGH)`。反过来，**普通数字脚不能直接当 ADC 用**——ADC 只能选 ADC0～5（SMD 封装另有 6、7）。

完整板卡介绍、开箱验证与排错见：[ATmega328P（Arduino Uno R3） 开发板页](../../../hardware/boards/mcu/atmega328p.mdx)。
