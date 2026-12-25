---
title: "树莓派（Raspberry Pi 5 / 4B） 引脚映射"
sidebar_label: "树莓派（Raspberry Pi 5 / 4B）"
description: "树莓派（Raspberry Pi 5 / 4B） 引脚映射速查：引脚定义、电源约束、复用功能与禁区。"
---

# 树莓派（Raspberry Pi 5 / 4B） 引脚映射

> 本页是「树莓派（Raspberry Pi 5 / 4B）」的引脚、电源与接线约束速查，内容同步自[开发板图鉴](../../../hardware/boards/linux/raspberry-pi.mdx)。接线前请以实物丝印、板卡 revision 与芯片数据手册核对。

## 引脚、电源与接线

### 40-pin 排针总览

标准 40-pin 排针从上一代 Pi 1 B+ 起固定下来，Pi 4、Pi 5、Zero 2 W 物理兼容。排针上引出 **28 个用户 GPIO**，外加电源脚和接地脚。引脚编号有两套体系，**代码里一律用 BCM 编号（GPIO 号），不要用排针物理位置号**。

### 电源脚与接地脚位置

| 排针位置 | 信号 | 说明 |
| --- | --- | --- |
| 1 | 3.3 V | 3.3 V 电源输出脚 |
| 2 | 5 V | 5 V 电源输入 / 输出脚 |
| 4 | 5 V | 5 V 电源输入 / 输出脚 |
| 17 | 3.3 V | 另一个 3.3 V 电源脚 |
| 6 / 9 / 14 / 20 / 25 / 30 / 34 / 39 | GND | 接地脚 |

### 绝对不能碰的禁区

:::tip[排针第一安全规则：5 V 绝不能进任何 GPIO]
所有用户 GPIO 都是 **3.3 V 逻辑**：输出高电平典型 3.3 V（VOH 最小 2.9 V），输入高电平门限 **VIH 最小 2.0 V、VIL 最大 0.8 V**，且**只接受最高 3.3 V**，没有 5 V 容忍能力。把 5 V 信号直接接到 GPIO 上，可能烧坏引脚输入保护乃至主控。需要接 5 V 传感器时，必须用电平转换芯片或电阻分压，不能直连。
:::

| 禁区 / 慎用点 | 原因 | 正确做法 |
| --- | --- | --- |
| 5 V 信号进 GPIO | GPIO 无 5 V 容忍，输入保护会被打穿 | 加电平转换 / 分压后再接 |
| 用 GPIO 读模拟电压 | 排针上**没有 ADC**，无法直接读电位器 / 模拟传感器 | 外挂 SPI 或 I2C ADC（如 MCP3008 一类） |
| 多个 LED / 继电器线圈直接挂 GPIO | 单个脚电流与 3.3 V 轨总电流都有限 | 外设走三极管 / 驱动板，信号只给 3.3 V 电平 |
| 带电插拔排线碰相邻脚 | 短路可能拉垮电源轨 | 断电接线，确认无短路再上电 |
| 占用已被系统功能复用的脚 | 部分脚接了电源管理、ID 等内部功能 | 接线前用 `pinout` 命令核对当脚用途 |

### 电气额定值（官方口径）

| 项目 | 数值 / 说明 | 出处 |
| --- | --- | --- |
| GPIO 逻辑电平 | 3.3 V；VIH 最小 2.0 V，VIL 最大 0.8 V；VOH 最小 2.9 V，VOL 最大 0.4 V | 官方硬件文档 Voltage specifications 节；BCM2711 数值见 CM4 Datasheet Table 4 |
| 单脚输出驱动强度 | Pi 4（BCM2711）可设 2/4/8/12/16 mA；Pi 5（RP1）只有 2/4/8/12 mA。驱动强度是「仍满足规格」的电流，不等于可长期顶满的工作电流 | 官方 GPIO pads control；RP1 Peripherals 3.1.3 Pads |
| 全部 GPIO 合计电流 | 官方 FAQ 对老型号（BCM271x 及更早）的口径是全部脚合计约 50 mA；Pi 5 按 RP1 驱动强度与外设预算设计 | 官方 GPIO FAQ；Pi 5 见 RP1 Peripherals 3.1.3 |
| 3.3 V 轨设计平均负载 | 50 mA 摊到全部脚约每脚 3 mA 量级；按每脚 16 mA 全挂会压垮 3.3 V 轨 | 按官方 GPIO FAQ 的 50 mA 估算 |
| ADC | **排针上无模拟输入** | 官方 GPIO 白皮书 |
| 5 V 容忍 | **无** | 官方 Voltage specifications 节 |

### 硬件 PWM 脚

树莓派的硬件 PWM 通道数量有限，不是随便哪个脚都能做 PWM：

| GPIO 编号 | 复用功能 | 备注 |
| --- | --- | --- |
| GPIO12 | PWM0 | 硬件 PWM |
| GPIO13 | PWM1 | 硬件 PWM |
| GPIO18 | PWM0（复用自 PCM_CLK） | 与 PCM 音频复用 |
| GPIO19 | PWM1（复用自 PCM_FS） | 与 PCM 音频复用 |

其余脚做 PWM 属于软件模拟，精度和稳定性都不如硬件通道；舵机、调光这类场景优先选上表四个脚。PWM 与舵机的脉宽换算见站内 [舵机控制 SG90 / MG996R](../../../hardware/servo)。

### GPIO 在 Linux 里长什么样：gpiochip 是什么

Linux 把每个 GPIO 控制器抽象成一个 **gpiochip**（GPIO 芯片设备），在 `/dev/` 下表现为 `gpiochip0`、`gpiochip1` 这类字符设备。每个 chip 下挂若干条 line（线），线号就是 offset。这里有 Pi 5 上最容易写错的一点：

| 型号 | 面向用户的 GPIO 所在 chip | 标签 / 控制器 |
| --- | --- | --- |
| Pi 4B | `gpiochip0` | `pinctrl-bcm2711`（另有一个 8 线扩展芯片在 gpiochip1） |
| Pi 5（早期内核镜像） | `gpiochip4` | `pinctrl-rp1` |
| Pi 5（2024 年 7 月后内核与设备树重排） | `gpiochip0` | `pinctrl-rp1`，SoC 内部芯片挪到 gpiochip10 以上 |

**结论：不要把 chip 号写死在脚本里。** 同一颗 Pi 5，不同系统版本看到的编号可能不同；正确做法是先跑 `gpiodetect` 找到标签是 `pinctrl` 的那个芯片，或用 `gpiofind` 按线名解析。第七、八节的命令都按这个原则写。

完整板卡介绍、开箱验证与排错见：[树莓派（Raspberry Pi 5 / 4B） 开发板页](../../../hardware/boards/linux/raspberry-pi.mdx)。
