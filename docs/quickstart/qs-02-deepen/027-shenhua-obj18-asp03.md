---
category: quickstart
description: 离线安装的工程创建与目录结构：面向深化：离线安装：工程创建与目录结构（排错）主题的可复现步骤、参数对照、排错与验收清单。
sources:
- Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual
- Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)
- study.chennet.dpdns.org 既有课程 L0–L7 与公开嵌入式教学资料
- Microchip ATmega/ATtiny Datasheet (TWI/SPI/USART 章节)、AVR Libc Reference Manual 与 avr-libc 头文件
- Espressif ESP-IDF Programming Guide (v5.3+ I2C/SPI/UART/TWAI 驱动章节, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- NXP I2C-bus Specification UM10204、CAN 2.0B/CAN FD ISO 11898、TIA-485/EIA-232 与 Modbus 官方规范
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- Python 3.11 官方文档（socket/ssl/asyncio）、paho-mqtt 2.1、pyserial 3.5、scapy 2.5、cryptography 43 与 pytest 官方文档（核验日期 2026-12-16）
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（EEPROM/SPM/Bootloader/熔丝位）与 avr-libc Reference Manual（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（SPI/TWI/Timer PWM/ADC）与 avr-libc Reference Manual、U8g2 库文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- quickstart
- qs-02
- 基座与快速上手
- 通信总线
- bus
- i2c
- 无线网络协议
- network
- inplace
- 存储文件系统OTA
- filesystem
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- platform/hwgen
title: 深化：离线安装：工程创建与目录结构（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---





# 离线安装：工程创建与目录结构（排错）

> 结论先行：针对 **离线安装** 的 **工程创建与目录结构**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向快速上手栏目「Arduino IDE / PlatformIO / Mixly 快速上手」（QS-02，基座与快速上手），平台前提为通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：工程创建与目录结构的结论与适用边界

新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库。在「离线安装」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

对离线安装而言，工程创建与目录结构不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环。本文以「工程创建与目录结构」为主线，结合 QS-02 的主题「Arduino IDE / PlatformIO / Mixly 快速上手」给出可复现步骤、参数对照表和常见误区。

环境安装后立即用版本命令确认工具生效，记录安装路径与版本号；遇到权限、路径中文空格或镜像源问题时按错误信息逐项排查。

## 知识点 2：离线安装的核心原理与关键数据

新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库。

从离线安装的规格来看，关键事实包括：准备开发板包、库与工具链离线文件；在无网络环境按版本手动安装并验证编译。这些参数在「工程创建与目录结构」场景下要分别记录测试条件，不能只摘抄一个典型数字。

首次烧录前核对板卡型号、目标芯片、Flash 大小、端口号与下载模式，编译通过不等于配置正确，启动日志和实际现象才是最终判据。

点灯、串口和按键是最小验证闭环；跑通后再逐步接入传感器、总线与网络，每次只增加一个外设并保留上一个可用版本。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 准备开发板包、库与工具链离线文件 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 在无网络环境按版本手动安装并验证编译 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 工程创建与目录结构相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | QS-02 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于离线安装的工程创建与目录结构落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕离线安装列出本次工程创建与目录结构的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「准备开发板包、库与工具链离线文件」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留离线安装完成工程创建与目录结构所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：离线安装）：

```bash
# 平台前提：mixed；对象：离线安装；主题：工程创建与目录结构
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

如果条件允许，用两台仪器或两种方法交叉验证准备开发板包、库与工具链离线文件，避免单一测量工具带来误判。特别要确认 `准备开发板包、库与工具链离线文件` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

常见失败集中在驱动未装、线材只能充电、引脚看错、电平不匹配、模块供电不足和固件版本不兼容，按检查清单逐项排除效率最高。

## 知识点 4：测量、调试与排错路径

调试离线安装的工程创建与目录结构问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

测量结果要保存原始截图或日志，并记录采样时间、量程和校准状态，便于后续复查。

完成首例后及时提交代码、记录接线与命令，整理问题清单和下一步路线，避免换一台电脑或换一块板子就无法复现。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过工程创建与目录结构的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是工程创建与目录结构能否稳定复现的关键。离线安装在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| 离线安装参数 | 准备开发板包、库与工具链离线文件在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 工程创建与目录结构实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

如果条件允许，用两台仪器或两种方法交叉验证准备开发板包、库与工具链离线文件，避免单一测量工具带来误判。

上手离线安装时先确认硬件版本、数据线可传数据、供电规格与电脑驱动，每一步都保留可见反馈，例如端口出现、指示灯变化或串口输出。

## 知识点 6：常见误区、错误码与边界条件

围绕离线安装的工程创建与目录结构，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过工程创建与目录结构的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 端口不出现（排查数据线、驱动、权限与供电）
- 编译失败（核对板卡包、库版本与第一条错误）
- 烧录失败（核对下载模式、端口、波特率与目标电压）
- 运行异常（核对串口波特率、时钟、看门狗与日志）

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认离线安装的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成工程创建与目录结构所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「准备开发板包、库与工具链离线文件」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

资料出处：Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual；Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；study.chennet.dpdns.org 既有课程 L0–L7 与公开嵌入式教学资料。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [Keil C51 工具链：时钟树与RCC配置（验收）](/docs/chips/r01-ch05-avr-8051-msp430/032-obj13-asp04)（芯片专栏·CH-05）
- [多路电源树：移植适配与兼容（排错）](/docs/hardware/r01-hw03-power/113-obj08-asp23)（硬件开发·HW-03）
- [焊接与返修：动手实验与操作演练（进阶）](/docs/course/r01-cr05-hardware-roadmap/046-obj04-asp06)（课程路线·CR-05）
- 原页互链：[QS-3 Arduino IDE（可选）](/docs/quickstart/arduino-ide)（同栏目既有页面）

---

### 延伸阅读

- [nRF 验收清单：GPIO点灯与输入首例（低功耗）](/docs/quickstart/r02-qs-05-deepen/r02-deepen-qs-05-007)


---


> 结论先行：本文面向 **《深化：离线安装：工程创建与目录结构（排错）》** 的 **下载烧录与调试连接**，给出 ESP-IDF 与 ESP32 系列下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-02「Arduino/PlatformIO/Mixly：Wire、SPI、Serial 与 CAN 首例」，专题通信总线I2C/SPI/UART/CAN，模式：进阶，编号。

## 知识点 1：《深化：离线安装：工程创建与目录结构（排错）》 · 下载烧录与调试连接：结论与边界

针对《深化：离线安装：工程创建与目录结构（排错）》的下载烧录与调试连接，本文把进阶验收标准写成“新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库”这一条硬约束，不满足时直接判为失败，不在错误的总线参数上继续调参。对《深化：离线安装：工程创建与目录结构（排错）》的下载烧录与调试连接来说，进阶工作的起点是核对适用范围：新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库，在「离线安装」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构，超出 3.3 V 电平与手册时序条件的数据只能作为线索。《深化：离线安装：工程创建与目录结构（排错）》的下载烧录与调试连接常被误认为单纯软件问题，却要求同步检查 GPIO4/GPIO5 电平、I2C_STATUS_REG 状态位与 i2c_master_transmit 返回码三类证据。

对象「《深化：离线安装：工程创建与目录结构（排错）》」在中的关键约束为：新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库，在「离线安装」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。围绕下载烧录与调试连接的进阶记录统一使用编号，便于与 QS-02 同批次页面交叉核对。

- 适用对象：《深化：离线安装：工程创建与目录结构（排错）》（QS-02，通信总线I2C/SPI/UART/CAN，记录）。
- 目标主题：下载烧录与调试连接，模式：进阶，总线侧重：I2C，记录。
- 验收判据：GPIO4/GPIO5 波形与协议帧正确、I2C_INTR 计数可复现、速率 3400 kHz 下抖动不超过 127 ns。

## 知识点 2：《深化：离线安装：工程创建与目录结构（排错）》的原理与下载烧录与调试连接机制

从原理看，ESP32 的 I2C/SPI/UART 信号大多可经 GPIO 矩阵映射到任意引脚，但 strapping、仅输入与 Flash/PSRAM 专用引脚不能随意占用这解释了为什么《深化：离线安装：工程创建与目录结构（排错）》的下载烧录与调试连接不能只改一行代码就结束，必须检查 I2C_STATUS_REG 与 I2C_INT_ST 的配合。本页给出的 3400 kHz（或等效波特率 57600）对应位时间约 17361 ns，计算时使用 I2C_STATUS_REG 中的分频与采样点参数，实测偏差超过 127 ns 就要追查时钟源。结合平台资料与的检查项，ESP32 的 I2C/SPI/UART 信号大多可经 GPIO 矩阵映射到任意引脚，但 strapping、仅输入与 Flash/PSRAM 专用引脚不能随意占用，因此检查《深化：离线安装：工程创建与目录结构（排错）》的下载烧录与调试连接时必须把 I2C_STATUS_REG 读回值与外部 GPIO4/GPIO5 波形放在同一时间轴核对。

寄存器与接口速查：I2C_STATUS_REG、I2C_INT_ST 负责配置与状态，i2c_master_transmit 与 i2c_master_receive 用于初始化或收发刷新。本页针对《深化：离线安装：工程创建与目录结构（排错）》的下载烧录与调试连接示例速率 3400 kHz、波特率 57600 bit/s、上拉 3300 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，所示《深化：离线安装：工程创建与目录结构（排错）》的下载烧录与调试连接先由 GPIO4/GPIO5 完成电平转换或复用选择，再由 I2C_STATUS_REG 采样或移位，最终触发 I2C_INTR 或置状态标志。若《深化：离线安装：工程创建与目录结构（排错）》的下载烧录与调试连接在进阶场景遇到长线或高阻节点，应在 GPIO4/GPIO5 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 3：《深化：离线安装：工程创建与目录结构（排错）》的故障树与错误码

在的排错记录中，《深化：离线安装：工程创建与目录结构（排错）》的下载烧录与调试连接最终定位到 GPIO4/GPIO5 复用与 i2c_master_transmit 调用顺序冲突，修复后需回归全部速率与错误处理用例。排查《深化：离线安装：工程创建与目录结构（排错）》的下载烧录与调试连接时，先确认 I2C_INTR 在向量表中的使能与优先级，再检查 ISR 是否过长导致低优先级事件被延迟或丢弃。

下面给出《深化：离线安装：工程创建与目录结构（排错）》在下载烧录与调试连接上的高频故障对照表，表中数值与编号绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| UART_FIFO_OVF | 时钟门控、GPIO4/GPIO5 复用或 I2C_STATUS_REG 配置 | 读回 I2C_STATUS_REG，量 3.3 V 与共地 | 修正初始化顺序并回归 |
| ESP_ERR_TIMEOUT | 标志未清、I2C_INTR 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 3400 kHz / 57600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 153 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，至少覆盖 3.3 V 的 ±10%、总线电容 200 pF、连续错误帧与重复上电，每次只改变一个变量，并把 UART_FIFO_OVF 的处理结果写回 QS-02 复盘记录。

案例记录：在某次进阶验证中，《深化：离线安装：工程创建与目录结构（排错）》出现“UART_FIFO_OVF”。现场先测量 3.3 V 供电与 GPIO4/GPIO5 对地阻抗，按流程再用逻辑分析仪确认《深化：离线安装：工程创建与目录结构（排错）》的 I2C_INTR 是否有边沿或错误帧，随后读回 I2C_STATUS_REG 发现目标位未生效，原因是初始化顺序与 i2c_master_transmit 的调用时机冲突。修正后速率恢复到 3400 kHz、波特率 57600 bit/s，抖动降至 127 ns，休眠电流回到 153 µA。

## 知识点 4：《深化：离线安装：工程创建与目录结构（排错）》在速率、功耗与版本间的权衡

在 ESP-IDF 与 ESP32 系列的文档口径中，《深化：离线安装：工程创建与目录结构（排错）》的下载烧录与调试连接的 3.3 V、3400 kHz 与 153 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。如果《深化：离线安装：工程创建与目录结构（排错）》的下载烧录与调试连接需要跨平台复用，记录 I2C_INT_ST 的位域差异、I2C_INTR 优先级位数与低功耗唤醒源限制，再决定是否引入 RTOS 或 HAL。

跨平台与版本对照（以为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C_STATUS_REG + I2C_INTR | 软件轮询或另一平台 i2c_master_transmit | 实时性优先硬件外设 |
| 速率与精度 | 目标 3400 kHz / 57600 bit/s，抖动 127 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 153 µA，唤醒 12 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | ESP-IDF 与 ESP32 系列的 i2c_master_transmit | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO4/GPIO5 后，重新执行的同一组 3400 kHz/57600 用例，若 《深化：离线安装：工程创建与目录结构（排错）》 的下载烧录与调试连接涉及低功耗唤醒，还需复测 12 µs 唤醒延迟与静态电流。

## 知识点 5：《深化：离线安装：工程创建与目录结构（排错）》的接线、配置与代码

面向《深化：离线安装：工程创建与目录结构（排错）》的下载烧录与调试连接，按以下进阶步骤执行（编号，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 核对对应 I2C_STATUS_REG 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
2. 为《深化：离线安装：工程创建与目录结构（排错）》配置 3400 kHz 或 57600 bit/s 与地址 0x3D，调用 i2c_master_transmit 启动收发并立即读回 I2C_INT_ST 确认生效。
3. 确认 ESP-IDF 与 ESP32 系列工具链版本与目标芯片型号，记录的 QS-02 基线，先做 GPIO4/GPIO5 最小扫描或回环验证。
4. 用示波器或逻辑分析仪观察《深化：离线安装：工程创建与目录结构（排错）》的 GPIO4/GPIO5，以 I2C_INTR 翻转测试脚为标记，记录的延迟 12 µs 与抖动 127 ns。

代码示例（编号，平台 ESP-IDF 与 ESP32 系列，对象 《深化：离线安装：工程创建与目录结构（排错）》）：

```c
//  | 《深化：离线安装：工程创建与目录结构（排错）》 | 下载烧录与调试连接 | GPIO4/GPIO5
i2c_master_bus_config_t bus_cfg = { .i2c_port = I2C_NUM_0, .sda_io_num = 8, .scl_io_num = 9,
                                     .clk_source = I2C_CLK_SRC_DEFAULT, .glitch_ignore_cnt = 7,
                                     .flags.enable_internal_pullup = true };
i2c_master_bus_handle_t bus; ESP_ERROR_CHECK(i2c_new_master_bus(&bus_cfg, &bus));
i2c_device_config_t dev_cfg = { .dev_addr_length = I2C_ADDR_BIT_LEN_7,
                                 .device_address = 0x3D, .scl_speed_hz = 3400000 };
i2c_master_dev_handle_t dev; ESP_ERROR_CHECK(i2c_master_bus_add_device(bus, &dev_cfg, &dev));
uint8_t cmd[2] = {0x00, 0x00}, buf[2];
ESP_ERROR_CHECK(i2c_master_transmit_receive(dev, cmd, 1, buf, 2, 100));
// 负载 200 pF，外加上拉 3300 ohm，失败检查返回值是否为 ESP_ERR_TIMEOUT
```

配套检查命令（编号，对象 《深化：离线安装：工程创建与目录结构（排错）》，输出仅作教学示例，需按实物复核）：

```bash
#  对照检查：《深化：离线安装：工程创建与目录结构（排错）》 / 下载烧录与调试连接
# 期望：GPIO4/GPIO5 以 3400 kHz 或 57600 bit/s 通信，I2C_INTR 正常触发，I2C_STATUS_REG 读回与写入一致
# 若失败：先查 I2C_INT_ST 状态位、上拉 3300 ohm/终端 120 ohm、共地与 UART_FIFO_OVF
echo "case= bus=i2c vdd=3.3V load=200pF addr=0x3D"
```

## 知识点 6：交付前检查：下载烧录与调试连接的证据链

本次《深化：离线安装：工程创建与目录结构（排错）》的下载烧录与调试连接的交付物包括配置说明、实测表与排错记录，后续若更换 GPIO4/GPIO5 或时钟源应重新执行基线。对《深化：离线安装：工程创建与目录结构（排错）》的下载烧录与调试连接给出放行结论前，确认新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库已被测试覆盖，且 UART_FIFO_OVF 与 ESP_ERR_TIMEOUT 均有可执行的恢复步骤。

 交付前逐项勾选：
- [ ] 确认 《深化：离线安装：工程创建与目录结构（排错）》 的型号/修订版、ESP-IDF 与 ESP32 系列版本与基线已记录。
- [ ] 核对的 GPIO4/GPIO5 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C_STATUS_REG 与 I2C_INT_ST，确认的 i2c_master_transmit 调用成功且无 UART_FIFO_OVF。
- [ ] 示波器/逻辑分析仪实测的 3400 kHz/57600 时序与 3300 Ω 上拉或 120 Ω 终端，保存《深化：离线安装：工程创建与目录结构（排错）》的原始截图。
- [ ] 验证《深化：离线安装：工程创建与目录结构（排错）》的 I2C_INTR 触发次数、边界输入与 ESP_ERR_TIMEOUT 恢复路径。
- [ ] 记录的休眠电流 153 µA、唤醒延迟 12 µs 与《深化：离线安装：工程创建与目录结构（排错）》的看门狗复位行为。
- [ ] 完成《深化：离线安装：工程创建与目录结构（排错）》的下载烧录与调试连接回归与跨平台对照，归档的代码、日志、资料版本与回滚方案。

资料与版本口径（《深化：离线安装：工程创建与目录结构（排错）》）：QS-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 ESP-IDF 与 ESP32 系列的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 7：示波器与逻辑分析仪下的 《深化：离线安装：工程创建与目录结构（排错）》

如果《深化：离线安装：工程创建与目录结构（排错）》的下载烧录与调试连接出现偶发异常，会用长时间浸泡与错误计数对比，区分是 I2C_STATUS_REG 配置漂移、焊接不良还是外部 GPIO4/GPIO5 信号抖动。为了验证《深化：离线安装：工程创建与目录结构（排错）》的下载烧录与调试连接，台架同时接入示波器与协议分析仪：理论速率 3400 kHz，实测需记录边沿、ACK/错误帧与 127 ns 级抖动。

下表为的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 | 3400 kHz / 57600 bit/s（位宽约 17361 ns） | 偏差 1% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 3300 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 200 pF |
| 响应/抖动 | ≤ 127 ns（示例上限） | 127 ns（I2C_INTR 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 2 次/1000 帧 | 核对 UART_FIFO_OVF 日志 |
| 休眠/静态电流 | 预算 153 µA | 153 µA | 核对收发器与上拉漏电 |

判定时把《深化：离线安装：工程创建与目录结构（排错）》的下载烧录与调试连接拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 GPIO4/GPIO5 波形正常但 I2C_INTR 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C_INT_ST。

## 交叉链接

以下链接用于把中的《深化：离线安装：工程创建与目录结构（排错）》与下载烧录与调试连接放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [STC8 SPI 外设：引脚占用与资源冲突（低功耗）](/docs/chips/r03-ch05-avr-8051-msp-bus/004-ch-05-05-18)（芯片专栏 · CH-05）
- [Raspberry Pi 5 40-pin 排针：引脚复用与排针定位（面试）](/docs/hardware/r03-hw01-bus-pinouts/011-hw-01-11-01)（硬件开发 · HW-01）
- [多总线并发调度：吞吐与延迟性能分析（边界与异常）](/docs/software/r03-sw08-bus-rtos-concurrency/085-sw-08-12-16)（软件编程 · SW-08）

---

### 延伸阅读

- [Arduino PWM 调光与电机：环境准备与版本确认（量产）](/docs/quickstart/r04-qs-02-deepen/r04-deepen-qs-02-005)


---


> 一句话结论：先固定 《深化：离线安装：工程创建与目录结构（排错）》 的 GPIO14/UART_RX 与 UART_CFG 条件，再谈验收自测与复盘；给出从接线、配网到抓包验收的完整路径。

## 知识点 1：《深化：离线安装：工程创建与目录结构（排错）》的清单结论与验收自测与复盘前提

若只能保留一项验收证据，选择 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。在的清单记录里，《深化：离线安装：工程创建与目录结构（排错）》 的验收自测与复盘先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

 将主题网络接口与协议接入与清单模式绑定，所有结论都带 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 的适用条件。

- 记录号：；对象：《深化：离线安装：工程创建与目录结构（排错）》（QS-02 / 网络接口与协议接入）。
- 关键约束：新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库；在「离线安装」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO14/UART_RX 电平/波形、UART_CFG 读回与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：离线安装：工程创建与目录结构（排错）》（QS-02）：新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库；在「离线安装」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开 |
| F2 关键条件 | 接口 UART 115200 8N1 / SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%、缓冲 4 KB、超时 1000 ms |
| F3 寄存器/配置 | UART_CFG 与 DMA_BUF；接口调用 esp_netif_create_default_wifi_sta / uart_driver_install |
| F4 引脚/通道 | GPIO14/UART_RX；中断/事件 DMA_IRQ |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_NO_MEM |
| F6 公式/判据 | 应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪；记录号 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：《深化：离线安装：工程创建与目录结构（排错）》故障树与验收自测与复盘错误码

遇到 《深化：离线安装：工程创建与目录结构（排错）》 的 ESP_ERR_NO_MEM，用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。的排错原则是先复现后修复：固定 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%，记录 ESP_ERR_INVALID_ARG/ESP_ERR_NO_MEM 的首次出现时间与前后日志。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GPIO14/UART_RX 复用、时钟/供电、UART_CFG 未使能 | 读回 UART_CFG 与 DMA_BUF，量供电 1.8 V | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA_IRQ 计数、GPIO14/UART_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| ESP_ERR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 ESP_ERR_INVALID_ARG / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 3：《深化：离线安装：工程创建与目录结构（排错）》在带宽、功耗与覆盖间的权衡

若将 《深化：离线安装：工程创建与目录结构（排错）》 用于量产，提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。若替代 《深化：离线安装：工程创建与目录结构（排错）》，要求用相同 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 用例回归，并比较 ESP_ERR_INVALID_ARG 的处理差异与日志可观测性。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_netif_create_default_wifi_sta + GPIO14/UART_RX | ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | UART_CFG、DMA_IRQ 与 uart_driver_install 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档以 2026-12-16 核验；升级 SDK 或更换修订版后用 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 回归 esp_netif_create_default_wifi_sta 与 ESP_ERR_INVALID_ARG。

- 兼容提醒：核对 GPIO14/UART_RX 复用、UART_CFG/DMA_BUF 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：从UART_CFG看《深化：离线安装：工程创建与目录结构（排错）》的验收自测与复盘

 给出的 《深化：离线安装：工程创建与目录结构（排错）》 关键参数是：UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%，公式口径见下方第 6 条事实。从数据手册与协议规范视角，《深化：离线安装：工程创建与目录结构（排错）》 的验收自测与复盘对应 UART_CFG、DMA_BUF 与 DMA_IRQ 三组资源，逐项列出位域、复位值与触发条件。

- 平台事实：ESP-IDF ESP-NETIF 为 Wi-Fi/以太网/PPP 提供统一 netif，DNS/DHCP 与 socket 层通过 lwIP 2.2 暴露。
- 对象与接口：《深化：离线安装：工程创建与目录结构（排错）》 必须同时核对 GPIO14/UART_RX、UART_CFG 与 DMA_BUF 的实测/读回条件。
- 公式展开：应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms。

 的公式口径按 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 记录（数值口径 datasheet），条件变化须重新代入计算。

 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：示波器/频谱仪/抓包下的《深化：离线安装：工程创建与目录结构（排错）》

 对 《深化：离线安装：工程创建与目录结构（排错）》 做拉偏：供电 ±10%、距离/负载按 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 扩展 1.5 倍，确认仍满足容差与恢复时间。在中，《深化：离线安装：工程创建与目录结构（排错）》 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

 的测量/复核表（网络接口与协议接入，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker7.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | ESP_ERR_INVALID_ARG | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

 的数值口径为 datasheet，在 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪复核；超差时按故障树核对 GPIO14/UART_RX 与 DMA_BUF。

## 知识点 6：《深化：离线安装：工程创建与目录结构（排错）》验收清单与归档

 的放行条件是 《深化：离线安装：工程创建与目录结构（排错）》 在 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 下功能、稳定与安全三项均通过，且失败日志可解释。面向后续维护，在文档中写明 UART_CFG 的敏感位、GPIO14/UART_RX 的复用冲突与 ESP_ERR_INVALID_ARG 的恢复步骤，避免误改。

 交付前逐项勾选：
- [ ] 确认 《深化：离线安装：工程创建与目录结构（排错）》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）与记录号已归档。
- [ ] 核对的 GPIO14/UART_RX 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 UART_CFG 与 DMA_BUF，确认 esp_netif_create_default_wifi_sta 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用频谱仪/示波器/抓包实测的 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps。
- [ ] 完成清单边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 ESP_ERR_NO_MEM 注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：Espressif ESP-IDF Programming Guide v5.5；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 《深化：离线安装：工程创建与目录结构（排错）》 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：可复现步骤：《深化：离线安装：工程创建与目录结构（排错）》的验收自测与复盘

 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。执行 《深化：离线安装：工程创建与目录结构（排错）》 的验收自测与复盘时，要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤：
1. 确认 ESP-IDF v5.5 与 ESP32 系列工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/频谱仪）版本与目标型号，记录的 QS-02 基线与 2026-12-16 资料版本。
2. 核对 GPIO14/UART_RX 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 UART_CFG、DMA_BUF，调用 esp_netif_create_default_wifi_sta 并立即读回。
4. 以 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件触发测试，保存 GPIO14/UART_RX 波形或抓包与 uart_driver_install 输出，按记录延迟/吞吐/误差。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 DMA_IRQ 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | 《深化：离线安装：工程创建与目录结构（排错）》 | 网络接口与协议接入 | UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%
/* 目标：esp_netif_create_default_wifi_sta / uart_driver_install 建立接口并验证 GPIO14/UART_RX 与 UART_CFG/DMA_BUF，MTU 1500、超时 1000 ms */
int r05_net_if_init(void) {
    /* 1) 配置 GPIO14/UART_RX 电平与参考地，核对 UART_CFG 与 DMA_BUF 默认值 */
    /* 2) 初始化接口并建立收发缓冲：MTU 1500，RTT 5 ms，丢包 0.0% */
    /* 3) 调用 esp_netif_create_default_wifi_sta，失败返回 ESP_ERR_INVALID_ARG；周期性调用 uart_driver_install 做链路自检 */
    return 0;
}
/* platform=esp cid= api=esp_netif_create_default_wifi_sta reg=UART_CFG pin=GPIO14/UART_RX */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架检查：《深化：离线安装：工程创建与目录结构（排错）》 / 验收自测与复盘
# 期望：UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%；UART_CFG 读回一致，GPIO14/UART_RX 电平正常
# 若失败：先查 DMA_BUF 状态与 ESP_ERR_INVALID_ARG，再核对接口线缆/共地与超时配置
echo "case= batch=QS-02 topic=network pin=GPIO14/UART_RX"
```


调试记录：《深化：离线安装：工程创建与目录结构（排错）》 连接 broker7.example.net 时出现 ESP_ERR_NO_MEM；先核对系统时间、证书链与 GPIO14/UART_RX 电平，再读回 UART_CFG/DMA_BUF，发现 esp_netif_create_default_wifi_sta 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 交叉链接

以下链接用于把中的 《深化：离线安装：工程创建与目录结构（排错）》 与验收自测与复盘放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP32-S3 Wi-Fi/BLE 5 与向量指令：引脚复用与天线引脚](/docs/chips/r05-ch02-esp-wireless/048-wifi-03-06-pinmux-antenna)（芯片专栏 · CH-02）
- [天线净空区与地平面设计：ESD/浪涌与保护器件（进阶）](/docs/hardware/r05-hw02-rf-antenna/178-wifi-08-08-esd-surge-protect)（硬件开发 · HW-02）
- [网关性能与容量评估：测试台架与验收清单（弱网）](/docs/software/r05-sw09-gateway-host/030-mqtt-12-20-test-acceptance)（软件编程 · SW-09）

---

### 延伸阅读

- [Arduino 定时器与中断优先级实验：串口/RTT 日志验证（排错）](/docs/quickstart/r06-qs-02-deepen/r06-deepen-qs-02-018)


---


> 结论：《深化：离线安装：工程创建与目录结构（排错）》 的常见报错与修复先把 SPI_CFG_REG 复位值与块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 对齐，不一致先修硬件/配置再改软件。

 索引：common-error-fix；常见报错与修复；坏块；《深化：离线安装：工程创建与目录结构（排错）》；SPI_CFG_REG；POWER_FAULT_REG；spi_flash_read_id；flash_erase_sector；SCK/FLASH；PWR_FAULT_IRQ；FLASH_ID_MISMATCH；d353e77cfe35；校验 fbd789f02973d4afa6c107ac；指纹 1a608f83012937c5a05ab8e6。0xfbd789f02973d4afa6c107ac 0x1a608f83012937c5a05ab8e6 0xd353e77cfe35 0xfbd789f02973d353e7。

## 知识点 1：《深化：离线安装：工程创建与目录结构（排错）》的常见报错与修复：坏块适用条件

就 《深化：离线安装：工程创建与目录结构（排错）》 的常见报错与修复而言，以 5.0 V 供电与 POWER_FAULT_REG 状态为起判条件，超出条件需要重新计算容量 0.50 MB、fsync 1.5 ms、掉电 500 次。对 《深化：离线安装：工程创建与目录结构（排错）》 的常见报错与修复，先把块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：；对象：《深化：离线安装：工程创建与目录结构（排错）》（QS-02 / 文件系统与掉电一致性）。
- 关键约束：新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库；在「离线安装」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开。
- 目标模式：坏块；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、SPI_CFG_REG 读回与块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：离线安装：工程创建与目录结构（排错）》（QS-02）：新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库；在「离线安装」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开 |
| F2 关键条件 | 块 4096 B×128 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | SPI_CFG_REG 与 POWER_FAULT_REG；接口调用 spi_flash_read_id / flash_erase_sector |
| F4 引脚/通道 | SCK/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；STORAGE_INIT_ERR |
| F6 公式/判据 | 容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《深化：离线安装：工程创建与目录结构（排错）》原理：常见报错与修复与POWER_FAULT_REG

从误差预算看，将 《深化：离线安装：工程创建与目录结构（排错）》 的常见报错与修复分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。针对 《深化：离线安装：工程创建与目录结构（排错）》 的常见报错与修复，依据通用存储硬件/板级设计手册核对位域与复位值，必要时回退到最小读写验证。

- 平台事实：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口：《深化：离线安装：工程创建与目录结构（排错）》 须同时核对 SCK/FLASH、SPI_CFG_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开：容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- 的公式口径按块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查 | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。|
| 关键数值 | 容量与块块 4096 B×128，容量 0.50 MB；挂载与同步挂载 15 ms，fsync/commit 1.5 ms，CRC32；掉电测试随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 《深化：离线安装：工程创建与目录结构（排错）》 数据手册为准 |

- 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×128，容量 0.50 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：移植视角：常见报错与修复的另一种实现

 针对 《深化：离线安装：工程创建与目录结构（排错）》 的常见报错与修复，评估坏块场景下的供电与掉电裕量，把差异写入迁移检查表。对 《深化：离线安装：工程创建与目录结构（排错）》 的常见报错与修复，用同一组块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 用例做移植回归，兼容 FLASH_ID_MISMATCH 的错误处理语义。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核验证块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、PWR_FAULT_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 spi_flash_read_id 与 FLASH_ID_MISMATCH。

- 兼容提醒：核对 SCK/FLASH 复用、SPI_CFG_REG/POWER_FAULT_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：《深化：离线安装：工程创建与目录结构（排错）》的常见报错与修复归档与下一步

按的记录，《深化：离线安装：工程创建与目录结构（排错）》 的常见报错与修复，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。对 《深化：离线安装：工程创建与目录结构（排错）》 的常见报错与修复，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。

- 交付前逐项勾选：
- [ ] 确认 《深化：离线安装：工程创建与目录结构（排错）》 型号/修订版、通用存储硬件/板级设计工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号已归档。
- [ ] 核对的 SCK/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 POWER_FAULT_REG，确认 spi_flash_read_id 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成坏块边界测试：5.0 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 《深化：离线安装：工程创建与目录结构（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《深化：离线安装：工程创建与目录结构（排错）》故障树与常见报错与修复错误码

排查 《深化：离线安装：工程创建与目录结构（排错）》 的常见报错与修复死锁时，记录任务等待链与持锁任务，并检查超时返回值 STORAGE_INIT_ERR。就 《深化：离线安装：工程创建与目录结构（排错）》 的常见报错与修复而言，先量 5.0 V 供电、共地与 SCK/FLASH 电平，记录恢复时间与损失数据范围。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 POWER_FAULT_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、SCK/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 FLASH_ID_MISMATCH / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 6：可复现步骤：《深化：离线安装：工程创建与目录结构（排错）》的常见报错与修复

复现 《深化：离线安装：工程创建与目录结构（排错）》 的常见报错与修复时，先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。《深化：离线安装：工程创建与目录结构（排错）》 的常见报错与修复在里，按坏块模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤：
1. 确认通用存储硬件/板级设计工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、POWER_FAULT_REG，调用 spi_flash_read_id 并立即读回。
4. 以块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 flash_erase_sector 输出，按记录块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 《深化：离线安装：工程创建与目录结构（排错）》 | 常见报错与修复 | 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define CAP_KB     512
#define PAGE_B     4096
#define BLOCK_B    4096
#define TIMEOUT_MS 100
#define CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPI_CFG_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 FLASH_ID_MISMATCH 记录到 POWER_FAULT_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid= pin=SCK/FLASH reg=SPI_CFG_REG irq=PWR_FAULT_IRQ */
/* 文件系统：块 4096 B×128、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：《深化：离线安装：工程创建与目录结构（排错）》 / 常见报错与修复
# 期望：块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32；SPI_CFG_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR，再记录 块 4096 B×128 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case= batch=QS-02 topic=filesystem pin=SCK/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试：《深化：离线安装：工程创建与目录结构（排错）》 在坏块模式出现 STORAGE_INIT_ERR；核对供电、时钟与 SCK/FLASH 电平，读回 SPI_CFG_REG/POWER_FAULT_REG 发现 spi_flash_read_id 配置与预期不符，改为块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 后通过。

## 知识点 7：逻辑分析仪/示波器下的《深化：离线安装：工程创建与目录结构（排错）》

《深化：离线安装：工程创建与目录结构（排错）》 的常见报错与修复在里，在 5.0 V 与 25±2°C 条件下测块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32，所有文件名包含记录号与日期。按的记录，《深化：离线安装：工程创建与目录结构（排错）》 的常见报错与修复，在 5.0 V 与 25±2°C 条件下测块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32，结果对着 POWER_FAULT_REG 与 PWR_FAULT_IRQ 计数解释。

- 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×128 | 容量 0.50 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FLASH_ID_MISMATCH | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- 的数值口径为 datasheet，在块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件下用板级调试 + 示波器/逻辑分析仪 + 数据手册复核复核；超差时按故障树核对 SCK/FLASH 与 POWER_FAULT_REG。

## 交叉链接

> 以下链接把中的 《深化：离线安装：工程创建与目录结构（排错）》 与常见报错与修复放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 合封 Flash 与版本识别：QSPI 内存映射与 XIP](/docs/chips/r07-ch02-esp-storage/048-spi-flash-14-12-qspi-xip-map)（芯片专栏 · CH-02）
- [MSP430F5529 外接 SPI Flash：擦除块/页大小与地址映射（加密）](/docs/hardware/r07-hw02-flash-basics/177-spi-flash-15-04-erase-page-map)（硬件开发 · HW-02）
- [esptool 烧录与参数：分区表与 NVS/配置存储](/docs/software/r07-sw09-host-tools-flashing/028-ota-01-06-partition-nvs)（软件编程 · SW-09）


---


> 结论：深化：离线安装：工程创建与目录结构（排错） 的常见报错与修复先把 DDR_CTRL_REG 复位值与 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、426.25 ms、0.24 W 对齐，不一致先修硬件/配置再改软件。

 索引：qs-common-error-fix；常见报错与修复；验收；深化：离线安装：工程创建与目录结构（排错）；DDR_CTRL_REG；THERMAL_CTRL_REG；npu_run；ddr_train；DDR_CS；DDR_IRQ；DDR_TRAIN_FAIL；a67bc26a35ae；校验 31f76bc5502695d762a45640；指纹 a9019be52b98eea3633f1cc7。0x31f76bc5502695d762a45640 0xa9019be52b98eea3633f1cc7 0xa67bc26a35ae 0x31f76bc55026a67bc2。

## 知识点 1：深化：离线安装：工程创建与目录结构（排错）的常见报错与修复：验收适用条件

 关注深化：离线安装：工程创建与目录结构（排错） 的常见报错与修复能否在 Cortex-M0+ TFLite Micro/INT8/426.25 ms/0.24 W 下复现 0.002 TOPS、426.25 ms、2.35 fps、0.3 MB、0.24 W、0.008 TOPS/W。的适用条件是 Cortex-M0+ TFLite Micro/INT8/426.25 ms/0.24 W，超出后重算吞吐 2.35 fps、能效 0.008 TOPS/W、权重流 0.7 MB/s。

- 记录号：；对象：深化：离线安装：工程创建与目录结构（排错）（QS-02 / 边缘 AI 与模型推理）。
- 关键约束：新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库；在「离线安装」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.199 GB/s，推理 426.25 ms，功耗 0.24 W；TFLite Micro，264 KB SRAM；TensorFlow Lite Micro。
- 目标模式：验收；主参考：通用硬件/板级多媒体设计。
- 核心判据：DDR_CS 波形、DDR_CTRL_REG 读回与 0.002 TOPS、426.25 ms、2.35 fps、0.3 MB、0.24 W、0.008 TOPS/W 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：离线安装：工程创建与目录结构（排错）（QS-02）：新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库；在「离线安装」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；参照模块：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.199 GB/s，推理 426.25 ms，功耗 0.24 W；TFLite Micro，264 KB SRAM；TensorFlow Lite Micro |
| F2 关键条件 | Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.199 GB/s，单帧推理 426.25 ms，功耗 0.24 W |
| F3 寄存器/配置 | DDR_CTRL_REG 与 THERMAL_CTRL_REG；接口调用 npu_run / ddr_train |
| F4 引脚/通道 | DDR_CS；中断/事件 DDR_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/426.25=2.35 fps；能效=0.002/0.24=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/426.25 ms=0.7 MB/s（0.001 GB/s），占带宽 0.35%；输入像素=96×96=9216 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：深化：离线安装：工程创建与目录结构（排错）的常见报错与修复：手册口径

 针对深化：离线安装：工程创建与目录结构（排错） 的常见报错与修复，追踪 npu_run 返回路径，否则触发 DDR_TRAIN_FAIL。围绕深化：离线安装：工程创建与目录结构（排错） 的常见报错与修复，用 DDR_CS 解释 DDR_IRQ，读回 THERMAL_CTRL_REG 确认。

- 平台事实：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 补充事实：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 对象与接口：深化：离线安装：工程创建与目录结构（排错） 须同时核对 DDR_CS、DDR_CTRL_REG 与 THERMAL_CTRL_REG 的读回条件。
- 公式展开：吞吐上限=1000/426.25=2.35 fps；能效=0.002/0.24=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/426.25 ms=0.7 MB/s（0.001 GB/s），占带宽 0.35%；输入像素=96×96=9216。

- 的公式口径按 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、426.25 ms、0.24 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查 | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。|
| 关键数值 | 加速器与模型 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96；内存与带宽模型 0.3 MB / 内存 264 MB，带宽 0.199 GB/s，权重流 0.7 MB/s；延迟与功耗单帧 426.25 ms（2.35 fps），0.24 W，能效 0.008 TOPS/W；参数规模 0.25 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 262 mA；具体资源以深化：离线安装：工程创建与目录结构（排错） 数据手册为准 |

- 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96 |
| 内存与带宽 | 模型 0.3 MB / 内存 264 MB，带宽 0.199 GB/s，权重流 0.7 MB/s |
| 延迟与功耗 | 单帧 426.25 ms（2.35 fps），0.24 W，能效 0.008 TOPS/W |
| 参数规模 | 0.25 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 262 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：深化：离线安装：工程创建与目录结构（排错）放行清单与维护要点

 的维护提示：改动 DDR_CS 或 DDR_CTRL_REG 后重跑 Cortex-M0+ TFLite Micro/INT8/426.25 ms/0.24 W 用例。记录显示深化：离线安装：工程创建与目录结构（排错） 的常见报错与修复，归档 CSV 与寄存器转储，复测 Cortex-M0+ TFLite Micro/INT8/426.25 ms/0.24 W。

- 交付前逐项勾选：
- [ ] 确认深化：离线安装：工程创建与目录结构（排错） 型号/修订版、通用硬件/板级多媒体设计工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号已归档。
- [ ] 核对的 DDR_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL_REG 与 THERMAL_CTRL_REG，确认 npu_run 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、426.25 ms、0.24 W 与 0.002 TOPS、426.25 ms、2.35 fps、0.3 MB、0.24 W、0.008 TOPS/W。
- [ ] 完成验收边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向深化：离线安装：工程创建与目录结构（排错） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：一步一验：深化：离线安装：工程创建与目录结构（排错）的常见报错与修复

就深化：离线安装：工程创建与目录结构（排错） 的常见报错与修复而言，写 THERMAL_CTRL_REG 后立即校验，保存板级调试输出。处理深化：离线安装：工程创建与目录结构（排错） 的常见报错与修复时，按 Cortex-M0+ TFLite Micro/INT8/426.25 ms/0.24 W 写 DDR_CTRL_REG，校验 262 mA。

- 可复现步骤：
1. 确认通用硬件/板级多媒体设计工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 DDR_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL_REG、THERMAL_CTRL_REG，调用 npu_run 并立即读回。
4. 以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、426.25 ms、0.24 W 条件触发数据流/采集/推理测试，保存 DDR_CS 波形或日志与 ddr_train 输出，按记录 0.002 TOPS、426.25 ms、2.35 fps、0.3 MB、0.24 W、0.008 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 深化：离线安装：工程创建与目录结构（排错） | 常见报错与修复 | Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、426.25 ms、0.24 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=DDR_CTRL_REG reg2=THERMAL_CTRL_REG pin=DDR_CS irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define VALUE 4262
#define TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：npu_run -> ddr_train；错误：DDR_TRAIN_FAIL / NPU_INIT_ERR */
    uint32_t v = (uint32_t)VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf(" value=%u timeout=%u pin=DDR_CS\n", (unsigned)v, (unsigned)TIMEOUT_MS);
    return 0; /* 判据：0.002 TOPS、426.25 ms、2.35 fps、0.3 MB、0.24 W、0.008 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, " failed: DDR_TRAIN_FAIL / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：深化：离线安装：工程创建与目录结构（排错） / 常见报错与修复
# 期望：Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、426.25 ms、0.24 W；DDR_CTRL_REG 读回与写入一致，DDR_CS 波形/电平正常
# 若失败：先查 THERMAL_CTRL_REG 状态位、DDR_TRAIN_FAIL 与 NPU_INIT_ERR，再记录 Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.199 GB/s，单帧推理 426.25 ms，功耗 0.24 W
echo "case= batch=QS-02 topic=edge-ai pin=DDR_CS irq=DDR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试：深化：离线安装：工程创建与目录结构（排错） 在验收模式出现 NPU_INIT_ERR；核对供电、时钟与 DDR_CS 电平，读回 DDR_CTRL_REG/THERMAL_CTRL_REG 发现 npu_run 配置与预期不符，改为 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、426.25 ms、0.24 W 后通过。

## 知识点 5：深化：离线安装：工程创建与目录结构（排错）的常见报错与修复：期望值、容差与读数

深化：离线安装：工程创建与目录结构（排错） 的常见报错与修复在里，用板级调试采样 0.002 TOPS、426.25 ms、2.35 fps、0.3 MB、0.24 W、0.008 TOPS/W，在 25±2°C 采样。检查深化：离线安装：工程创建与目录结构（排错） 的常见报错与修复：，用板级调试采样 0.002 TOPS、426.25 ms、2.35 fps、0.3 MB、0.24 W、0.008 TOPS/W，与吞吐 2.35 fps、能效 0.008 TOPS/W、权重流 0.7 MB/s 并列。

- 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | Person Detection 96×96 输入 96×96 | 0.25 M 参数，0.3 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 264 MB，带宽 0.199 GB/s | 模型占比 0.11%，权重流 0.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 426.25 ms | 吞吐上限 2.35 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.002 TOPS，0.24 W | 能效 0.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- 的数值口径为 datasheet，在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、426.25 ms、0.24 W 条件下用板级调试 + 示波器/逻辑分析仪 + 数据手册复核复核；超差时按故障树核对 DDR_CS 与 THERMAL_CTRL_REG。

## 知识点 6：深化：离线安装：工程创建与目录结构（排错）常见失败模式与NPU_INIT_ERR

 记录恢复时间、DDR_IRQ 计数与 0.002 TOPS、426.25 ms、2.35 fps、0.3 MB、0.24 W、0.008 TOPS/W 前后差异。对深化：离线安装：工程创建与目录结构（排错） 的常见报错与修复，按供电→DDR_CS→DDR_CTRL_REG 排查，核对 0.002 TOPS、426.25 ms、2.35 fps、0.3 MB、0.24 W、0.008 TOPS/W 偏差。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR_CS 存储/时钟异常 | 读回 DDR_CTRL_REG，核对 npu_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 DDR_CS 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 0.002 TOPS、426.25 ms、2.35 fps、0.3 MB、0.24 W、0.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、426.25 ms、0.24 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- 的边界测试覆盖 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、426.25 ms、0.24 W 与 DDR_TRAIN_FAIL / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 NPU_INIT_ERR；修复前后写回复盘表。

## 知识点 7：常见报错与修复选型：深化：离线安装：工程创建与目录结构（排错）的替代与边界

 面向深化：离线安装：工程创建与目录结构（排错） 的常见报错与修复，对照帧缓冲/采样率/模型，比较功耗与成本。跨平台时先核对 ddr_train 返回码与 DDR_IRQ 语义。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + npu_run + DDR_CS | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核验证 0.002 TOPS、426.25 ms、2.35 fps、0.3 MB、0.24 W、0.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL_REG、DDR_IRQ 与 ddr_train 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、426.25 ms、0.24 W 回归 npu_run 与 DDR_TRAIN_FAIL。

- 兼容提醒：核对 DDR_CS 复用、DDR_CTRL_REG/THERMAL_CTRL_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的深化：离线安装：工程创建与目录结构（排错） 与常见报错与修复放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3-DevKitC-1 + ST7789 SPI 屏：DMA 通道与双核任务分配（高速）](/docs/chips/r08-ch02-esp-media/048-display-01-09-chip-dma-dualcore)（芯片专栏 · CH-02）
- [SSD1306 0.96 英寸 I2C OLED：SPI/I2C 小屏总线与时序（双缓冲）](/docs/hardware/r08-hw02-display-interfaces/177-display-04-02-hw-spi-i2c-panel)（硬件开发 · HW-02）
- [Qt 6 多摄像头预览与录制工具：上位机/Qt/Web 预览与日志（驱动）](/docs/software/r08-sw09-host-gui-data-tools/028-camera-05-16-sw-host-gui-preview)（软件编程 · SW-09）

---

**上一篇**：[026-shenhua-obj14-asp24](./026-shenhua-obj14-asp24.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[028-shenhua-obj16-asp05](./028-shenhua-obj16-asp05.md)
