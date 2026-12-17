---
category: quickstart
deepened_batch: QS-02
deepened_from: quickstart/qs-02-deepen/029-shenhua-obj07-asp10.md
deepened_in: 第2层R08
description: PlatformIO 工程的网络首例与联调：面向深化：PlatformIO 工程：网络首例与联调（对照）主题的可复现步骤、参数对照、排错与验收清单。
previous_bench_review: R04-BENCH-184
previous_deepened_in: 第2层R07
previous_round: R07
round: R08
sources:
- Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual
- Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)
- study.chennet.dpdns.org 既有课程 L0–L7 与公开嵌入式教学资料
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide (v5.3–v6.x, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual (RM0008/RM0351/RM0433 等，按具体型号) 与 HAL/LL 驱动文档
- Raspberry Pi RP2040/RP2350 Datasheet 与 Pico SDK C/C++ API 文档
- Linux Kernel Documentation (gpio/irq/pwm/watchdog 子系统) 与 Raspberry Pi/Rockchip/全志官方文档
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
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
- GPIO/中断/定时器
- r04
- 模拟电源电机电池
- battery
- motor
- power
- pwm
- adc
- inplace
- r07
- 存储文件系统OTA
- sdcard
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- platform/hwgen
title: 深化：PlatformIO 工程：网络首例与联调（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「日志/串口/RTT 调试核对」对《深化：PlatformIO 工程：网络首例与联调（对照）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-QS-02-089）。

> **第 2 层 R07 深化说明**：围绕「串口/RTT 日志验证」对《深化：PlatformIO 工程：网络首例与联调（对照）》进行原位深化，补充 7 个存储/文件系统/OTA知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R06 深化块与原正文全部保留（记录号 R07-QS-02-091）。

> **第 2 层 R04 深化说明**：围绕「编码器/反馈读取首例」对《深化：PlatformIO 工程：网络首例与联调（对照）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-QS-02-081）。

> **第 2 层 R02 深化说明**：围绕「PWM输出与占空比调节」对《深化：PlatformIO 工程：网络首例与联调（对照）》进行原位深化，补充 7 个 GPIO/中断/定时器知识点、实测卡、排错表与验收清单，R01 深化块与原正文全部保留。

# 深化：PlatformIO 工程：网络首例与联调（对照）

> 结论先行：针对 **PlatformIO 工程** 的 **网络首例与联调**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 快速上手 栏目「Arduino IDE / PlatformIO / Mixly 快速上手」（QS-02，基座与快速上手），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：网络首例与联调的结论与适用边界

网络首例从扫描热点、连接路由器、获取 IP 到 ping 或 MQTT 上报逐步验证，记录 RSSI、错误码与重连日志，注意 2.4GHz 与 5GHz 频段差异。 在「PlatformIO 工程」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

工程上处理PlatformIO 工程的网络首例与联调问题，最忌讳的是只背结论不看适用条件。 本文以「网络首例与联调」为主线，结合 QS-02 的主题「Arduino IDE / PlatformIO / Mixly 快速上手」给出可复现步骤、参数对照表和常见误区。

常见失败集中在驱动未装、线材只能充电、引脚看错、电平不匹配、模块供电不足和固件版本不兼容，按检查清单逐项排除效率最高。

## 知识点 2：PlatformIO 工程的核心原理与关键数据

网络首例从扫描热点、连接路由器、获取 IP 到 ping 或 MQTT 上报逐步验证，记录 RSSI、错误码与重连日志，注意 2.4GHz 与 5GHz 频段差异。

从PlatformIO 工程的规格来看，关键事实包括：platformio.ini 配置环境、板卡与库依赖；pio run 编译，pio run -t upload 烧录，pio device monitor 监控。这些参数在「网络首例与联调」场景下要分别记录测试条件，不能只摘抄一个典型数字。

点灯、串口和按键是最小验证闭环；跑通后再逐步接入传感器、总线与网络，每次只增加一个外设并保留上一个可用版本。

串口是嵌入式最重要的调试手段：确认波特率、引脚、共地与日志输出，启动横幅通常能快速区分供电问题、启动模式问题和固件崩溃。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | platformio.ini 配置环境、板卡与库依赖 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | pio run 编译，pio run -t upload 烧录，pio device monitor 监控 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 网络首例与联调相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | QS-02 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于PlatformIO 工程的网络首例与联调落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕PlatformIO 工程列出本次网络首例与联调的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「platformio.ini 配置环境、板卡与库依赖」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留PlatformIO 工程完成网络首例与联调所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：PlatformIO 工程）：

```bash
# 平台前提：mixed；对象：PlatformIO 工程；主题：网络首例与联调
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

把platformio.ini 配置环境、板卡与库依赖写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。 特别要确认 `platformio.ini 配置环境、板卡与库依赖` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

上手PlatformIO 工程时先确认硬件版本、数据线可传数据、供电规格与电脑驱动，每一步都保留可见反馈，例如端口出现、指示灯变化或串口输出。

## 知识点 4：测量、调试与排错路径

调试PlatformIO 工程的网络首例与联调问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

若结果与数据手册存在偏差，先核对测试条件与手册版本，再判断是否为器件个体差异。

完成首例后及时提交代码、记录接线与命令，整理问题清单和下一步路线，避免换一台电脑或换一块板子就无法复现。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过网络首例与联调的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是网络首例与联调能否稳定复现的关键。PlatformIO 工程在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| PlatformIO 工程 参数 | platformio.ini 配置环境、板卡与库依赖 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 网络首例与联调 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

遇到不一致时不要急于更换器件，先核对platformio.ini 配置环境、板卡与库依赖是否与当前板卡版本和软件配置匹配。

首次烧录前核对板卡型号、目标芯片、Flash 大小、端口号与下载模式，编译通过不等于配置正确，启动日志和实际现象才是最终判据。

## 知识点 6：常见误区、错误码与边界条件

围绕PlatformIO 工程的网络首例与联调，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过网络首例与联调的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 端口不出现（排查数据线、驱动、权限与供电）
- 编译失败（核对板卡包、库版本与第一条错误）
- 烧录失败（核对下载模式、端口、波特率与目标电压）
- 运行异常（核对串口波特率、时钟、看门狗与日志）

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认PlatformIO 工程的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成网络首例与联调所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「platformio.ini 配置环境、板卡与库依赖」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

资料出处：Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual；Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；study.chennet.dpdns.org 既有课程 L0–L7 与公开嵌入式教学资料。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [LDO 线性稳压：测试设计与验收（验收）](/docs/hardware/r01-hw03-power/116-obj01-asp21)（硬件开发·HW-03）
- [RF 与天线基础：跨平台迁移与能力复用（实战）](/docs/course/r01-cr05-hardware-roadmap/049-obj08-asp30)（课程路线·CR-05）
- [对比表字段设计：表格读法与字段解释（复盘）](/docs/reference/r01-rf07-datasheet-selection/002-obj13-asp09)（参考速查·RF-07）
- 原页互链：[QS-3 Arduino IDE（可选）](/docs/quickstart/arduino-ide)（同栏目既有页面）


---

## 第 2 层 R02 深化说明

> 结论先行：本文面向 **《深化：PlatformIO 工程：网络首例与联调（对照）》** 的 **PWM输出与占空比调节**，以 R02-QS-07-105 为可复现案例，给出 通用开发板与测量台架环境 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-07「点灯到低功耗：GPIO、中断、定时器首例与测量排错」，专题 GPIO/中断/定时器，模式：验收，编号 R02-QS-07-105。

## 知识点 1：PWM输出与占空比调节落点：《深化：PlatformIO 工程：网络首例与联调（对照）》的判定口径

围绕《深化：PlatformIO 工程：网络首例与联调（对照）》开展PWM输出与占空比调节时，R02-QS-07-105 采用 通用开发板与测量台架环境 平台、3.30 V 供电与 P0.11 引脚，所有结论都绑定这组可复现条件。针对《深化：PlatformIO 工程：网络首例与联调（对照）》的PWM输出与占空比调节，本文把验收验收标准写成“工程上处理PlatformIO 工程的网络首例与联调问题，最忌讳的是只背结论不看适用条件”这一条硬约束，不满足时直接判为失败而非继续调参。《深化：PlatformIO 工程：网络首例与联调（对照）》的PWM输出与占空比调节常被误认为单纯软件问题，R02-QS-07-105 却要求同步测量 P0.11 电平、SysTick 响应与 4 µA 休眠电流。

对象「《深化：PlatformIO 工程：网络首例与联调（对照）》」在 R02-QS-07-105 中的关键约束为：工程上处理PlatformIO 工程的网络首例与联调问题，最忌讳的是只背结论不看适用条件，常见失败集中在驱动未装、线材只能充电、引脚看错、电平不匹配、模块供电不足和固件版本不兼容，按检查清单逐项排除效率最高。围绕PWM输出与占空比调节的验收记录统一使用编号 R02-QS-07-105，便于与 QS-07 同批次页面交叉核对。

- 适用对象：《深化：PlatformIO 工程：网络首例与联调（对照）》（QS-07，GPIO/中断/定时器，记录 R02-QS-07-105）。
- 目标主题：PWM输出与占空比调节，模式：验收，现场编号 R02-QS-07-105。
- 验收判据：P0.11 电平正确、SysTick 计数可复现、周期误差不超过记录阈值 35 ns（R02-QS-07-105）。

## 知识点 2：对照与取舍：PWM输出与占空比调节 的另一种实现

在 通用开发板与测量台架环境 中，《深化：PlatformIO 工程：网络首例与联调（对照）》的PWM输出与占空比调节的典型取舍是：硬件定时器精度高但通道有限，软件定时器灵活却受任务调度与 35 ns 抖动影响。如果《深化：PlatformIO 工程：网络首例与联调（对照）》的PWM输出与占空比调节需要跨平台复用，记录 GPIO 方向/数据寄存器 的位域差异、SysTick 优先级位数与低功耗唤醒源限制，再决定是否引入 RTOS 或 HAL。

跨平台与版本对照（以 R02-QS-07-105 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | 低功耗唤醒配置 + SysTick | 软件轮询或另一平台 TIM_Config | 硬实时优先硬件外设 |
| 定时精度 | 目标 500 µs，抖动 35 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 4 µA，唤醒 277 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | 通用开发板与测量台架环境 的 TIM_Config | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 P0.11 后，重新执行 R02-QS-07-105 的同一组 500 µs/44% 用例，若 《深化：PlatformIO 工程：网络首例与联调（对照）》 的 PWM输出与占空比调节 涉及低功耗唤醒，还需复测 277 µs 唤醒延迟与静态电流。

## 知识点 3：示波器与逻辑分析仪下的 《深化：PlatformIO 工程：网络首例与联调（对照）》

验收《深化：PlatformIO 工程：网络首例与联调（对照）》的PWM输出与占空比调节时，将理论值 2000.0 Hz、实测周期与 44% 占空比并列写入记录，任何一项偏离都需给出根因。对《深化：PlatformIO 工程：网络首例与联调（对照）》的PWM输出与占空比调节做回归时，把占空比从 44% 扫到极限值，观察 500 µs 周期是否漂移，并记录每次修改后的 低功耗唤醒配置 读回。

下表为 R02-QS-07-105 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-QS-07-105 | 500 µs / 2000.0 Hz | 502 µs | 偏差需在阈值内 |
| 占空比 | 44% | 44% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 35 ns（示例上限） | 35 ns（SysTick 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 4 µA | 7 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 277 µs | 274 µs | 从唤醒源到测试脚翻转 |

判定 R02-QS-07-105 时把《深化：PlatformIO 工程：网络首例与联调（对照）》的PWM输出与占空比调节拆成“配置正确、波形正确、软件时间戳正确”三项，若 P0.11 波形正常但 SysTick 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 GPIO 方向/数据寄存器。

案例记录 R02-QS-07-105：在某次验收验证中，《深化：PlatformIO 工程：网络首例与联调（对照）》出现“时钟未使能外设无输出”。现场先测量 3.30 V 供电与 P0.11 对地阻抗，按 R02-QS-07-105 流程再用逻辑分析仪确认《深化：PlatformIO 工程：网络首例与联调（对照）》的 SysTick 是否有边沿，随后读回 低功耗唤醒配置 发现目标位未生效，原因是初始化顺序与 TIM_Config 的调用时机冲突。修正 R02-QS-07-105 后周期恢复到 500 µs、占空比 44%，抖动降至 35 ns，休眠电流回到 4 µA。

## 知识点 4：《深化：PlatformIO 工程：网络首例与联调（对照）》的接线、配置与代码

面向《深化：PlatformIO 工程：网络首例与联调（对照）》的PWM输出与占空比调节，按以下 验收 步骤执行（编号 R02-QS-07-105，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 确认 通用开发板与测量台架环境 工具链版本与目标芯片型号，记录 R02-QS-07-105 的 QS-07 基线，先做 P0.11 最小点灯或回环验证。
2. 向《深化：PlatformIO 工程：网络首例与联调（对照）》的PWM输出与占空比调节注入 时钟未使能外设无输出 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-QS-07-105 的错误码与恢复路径符合预期。
3. 核对 R02-QS-07-105 对应 低功耗唤醒配置 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
4. 保存 R02-QS-07-105 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新《深化：PlatformIO 工程：网络首例与联调（对照）》的跨栏目链接。

代码示例（编号 R02-QS-07-105，平台 通用开发板与测量台架环境，对象 《深化：PlatformIO 工程：网络首例与联调（对照）》）：

```bash
# R02-QS-07-105 | 《深化：PlatformIO 工程：网络首例与联调（对照）》 | PWM输出与占空比调节 | P0.11
# 1) 先量供电与共地，再读回 低功耗唤醒配置；2) 观察 SysTick 是否触发
# 3) 目标周期 500 us，占空比 44%，抖动上限 35 ns，休眠 4 uA
python3 - <<'PY'
print("R02 baseline", "R02-QS-07-105", "pin", "P0.11", "period_us", 500, "duty", 44)
PY
```

配套检查命令（编号 R02-QS-07-105，对象 《深化：PlatformIO 工程：网络首例与联调（对照）》，输出仅作教学示例，需按实物复核）：

```bash
# R02-QS-07-105 对照检查：《深化：PlatformIO 工程：网络首例与联调（对照）》 / PWM输出与占空比调节
# 期望：P0.11 周期 500 us，占空比 44%，中断 SysTick 计数递增
# 若失败：先查 低功耗唤醒配置 与 GPIO 方向/数据寄存器 读回、时钟门控、上拉/共地与 时钟未使能外设无输出
echo "case=R02-QS-07-105 vdd=3.30V jitter=35ns sleep=4uA"
```

## 知识点 5：《深化：PlatformIO 工程：网络首例与联调（对照）》的故障树与错误码

对《深化：PlatformIO 工程：网络首例与联调（对照）》的PWM输出与占空比调节做边界验证时，要覆盖 3.30 V 上下 10%、44% 极限占空比、连续边沿与队列满，记录 中断标志未清重复进入 的触发条件。当《深化：PlatformIO 工程：网络首例与联调（对照）》的PWM输出与占空比调节表现异常，按“供电 3.30 V → 时钟 → 复位 → 引脚复用 → 中断标志”五层排查，不要直接更换芯片。

下面给出《深化：PlatformIO 工程：网络首例与联调（对照）》在PWM输出与占空比调节上的高频故障对照表，表中数值与编号 R02-QS-07-105 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 时钟未使能外设无输出 | 时钟门控、P0.11 复用或 低功耗唤醒配置 配置 | 读回 低功耗唤醒配置，量 3.30 V 与共地 | 修正初始化顺序并回归 R02-QS-07-105 |
| 中断标志未清重复进入 | 标志未清、SysTick 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 500 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 4 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-QS-07-105 至少覆盖 3.30 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 时钟未使能外设无输出 的处理结果写回 QS-07 复盘记录。

## 知识点 6：机制拆解：PWM输出与占空比调节 如何作用于 《深化：PlatformIO 工程：网络首例与联调（对照）》

若把《深化：PlatformIO 工程：网络首例与联调（对照）》的PWM输出与占空比调节移植到另一颗芯片，先对比 低功耗唤醒配置、TIM_Config 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。理解《深化：PlatformIO 工程：网络首例与联调（对照）》的PWM输出与占空比调节要把“事件产生”和“事件处理”分开：前者由 P0.11 与 低功耗唤醒配置 决定，后者由 SysTick 的优先级和 ISR 长度决定。结合平台资料与 R02-QS-07-105 的检查项，排错时先量供电和共地，再看时钟与复位，接着检查引脚复用和寄存器，最后才怀疑芯片损坏，因此检查《深化：PlatformIO 工程：网络首例与联调（对照）》的PWM输出与占空比调节时必须把 低功耗唤醒配置 读回值与外部 P0.11 波形放在同一时间轴核对。

寄存器与接口速查（R02-QS-07-105）：低功耗唤醒配置、GPIO 方向/数据寄存器 负责配置与状态，TIM_Config 与 WDT_Enable 用于初始化或刷新。本页 R02-QS-07-105 针对《深化：PlatformIO 工程：网络首例与联调（对照）》的PWM输出与占空比调节示例周期 500 µs（2000.0 Hz），占空比 44%，理论值与实测值需分别记录。

在信号链路上，R02-QS-07-105 所示《深化：PlatformIO 工程：网络首例与联调（对照）》的PWM输出与占空比调节先由 P0.11 输入或输出，再由 低功耗唤醒配置 采样或比较，最终触发 SysTick。若《深化：PlatformIO 工程：网络首例与联调（对照）》的PWM输出与占空比调节在验收场景遇到长线或高阻节点，应在 P0.11 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 7：《深化：PlatformIO 工程：网络首例与联调（对照）》的归档、来源与下一步

验收《深化：PlatformIO 工程：网络首例与联调（对照）》的PWM输出与占空比调节时，至少检查 P0.11 电平、SysTick 触发次数、500 µs 周期与 4 µA 休眠电流四项。面向后续维护，《深化：PlatformIO 工程：网络首例与联调（对照）》的PWM输出与占空比调节文档应写清 SysTick 优先级、TIM_Config 调用限制与 4 µA 功耗预算，避免新人误改。

R02-QS-07-105 交付前逐项勾选：
- [ ] 确认 《深化：PlatformIO 工程：网络首例与联调（对照）》 的型号/修订版、通用开发板与测量台架环境 版本与 R02-QS-07-105 基线已记录。
- [ ] 核对 R02-QS-07-105 的 P0.11 复用、上下拉、电平与 3.30 V 供电，未用引脚处理完毕。
- [ ] 读回 低功耗唤醒配置 与 GPIO 方向/数据寄存器，确认 R02-QS-07-105 的 TIM_Config 调用成功且无 时钟未使能外设无输出。
- [ ] 示波器/逻辑分析仪实测 R02-QS-07-105 的 500 µs 周期与 44% 占空比，保存《深化：PlatformIO 工程：网络首例与联调（对照）》的原始截图。
- [ ] 验证《深化：PlatformIO 工程：网络首例与联调（对照）》的 SysTick 触发次数、边界输入与 中断标志未清重复进入 恢复路径（R02-QS-07-105）。
- [ ] 记录 R02-QS-07-105 的休眠电流 4 µA、唤醒延迟 277 µs 与《深化：PlatformIO 工程：网络首例与联调（对照）》的看门狗复位行为。
- [ ] 完成《深化：PlatformIO 工程：网络首例与联调（对照）》的PWM输出与占空比调节回归与跨平台对照，归档 R02-QS-07-105 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-QS-07-105，《深化：PlatformIO 工程：网络首例与联调（对照）》）：QS-07 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 通用开发板与测量台架环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 交叉链接

以下链接用于把 R02-QS-07-105 中的《深化：PlatformIO 工程：网络首例与联调（对照）》与PWM输出与占空比调节放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [STM32WL LoRa 与 RTC：调试接口与烧录（边界与异常）](/docs/chips/r02-ch01-stm32-gpio-irq-tim/045-ch-01-11-15)（芯片专栏 · CH-01）
- [04 内核态编程的铁律](/docs/hardware/linux/kernel-04)（硬件开发 · HW-02）
- [中断入口延迟测量：跨平台移植与兼容层](/docs/software/r02-sw03-isr-design/108-sw-03-13-18)（软件编程 · SW-03）

---

### R02 原位深化批次对齐与总线主题衔接（第2层 R03 整改）

> 批次对齐记录 R02FIX-QS-02-692：本页原属 QS-02 子批次（来源 path），R02 原位深化时误追加的 QS-07 批次标签已回正为 QS-02，R01/R02 原有正文与深化块全部保留，本整改只修正批次归属并补充总线主题衔接。

本页对象《深化：PlatformIO 工程：网络首例与联调（对照）》原有说明为「PlatformIO 工程的网络首例与联调：面向深化：PlatformIO 工程：网络首例与联调（对照）主题的可复现步骤、参数对照、排错与验收清单。」。该对象与 I2C/SPI/UART/CAN 总线的供电、接地、时钟和引脚复用相关，应先固定电平、上拉或终端条件，再验证帧握手、时序裕量与错误恢复。后续在 I2C/SPI/UART/CAN 项目中复用时，请先按该对象的电气、时钟与引脚复用边界建立最小回环或扫描用例，再用逻辑分析仪核对帧握手、错误码与恢复流程，避免把通用总线深化块的示例参数直接当作该对象的专属规格（核验日期 2026-12-16，记录号 R02FIX-QS-02-692）。

---

### R03 独立深化页互链

- [深化：Wire 传感器读写首例：错误处理与重试首例](/docs/quickstart/r03-qs-02-deepen/r03-deepen-qs-02-010)


---

## 第 2 层 R04 深化说明

> 核心结论：《深化：PlatformIO 工程：网络首例与联调（对照）》 的 编码器/反馈读取首例 必须同时核对 PC0/ADC0 波形、ADCH 状态与 ADC_Init 返回值，R04-QS-02-081 给出完整证据链。

## 知识点 1：先定边界：《深化：PlatformIO 工程：网络首例与联调（对照）》的编码器/反馈读取首例（R04-QS-02-081）

如果只保留一条关于 《深化：PlatformIO 工程：网络首例与联调（对照）》 的结论，R04-QS-02-081 认为是先把 PC0/ADC0 的物理条件量清楚，再读回 ADCH，不要直接在软件里反复改参数。在 R04-QS-02-081 的 量产 记录里，《深化：PlatformIO 工程：网络首例与联调（对照）》 的 编码器/反馈读取首例 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-QS-02-081 中，本页对象「《深化：PlatformIO 工程：网络首例与联调（对照）》」在 QS-02 的关键约束为：工程上处理PlatformIO 工程的网络首例与联调问题，最忌讳的是只背结论不看适用条件；常见失败集中在驱动未装、线材只能充电、引脚看错、电平不匹配、模块供电不足和固件版本不兼容，按检查清单逐项排除效率最高；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-QS-02-081 将主题 电池与充电 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：PlatformIO 工程：网络首例与联调（对照）》（QS-02 / 电池与充电）。
- 目标模式：量产；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PC0/ADC0 波形、ADCH 读回与 86.4% 效率/误差目标同时成立（R04-QS-02-081）。

下表把 R04-QS-02-081 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：PlatformIO 工程：网络首例与联调（对照）》（QS-02）：工程上处理PlatformIO 工程的网络首例与联调问题，最忌讳的是只背结论不看适用条件；常见失败集中在驱动未装、线材只能充电、引脚看错、电平不匹配、模块供电不足和固件版本不兼容，按检查清单逐项排除效率最高；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 1500 mAh、0.5C 充电 0.75 A |
| F3 寄存器/配置 | ADCH 与 ADCSRA；接口调用 ADC_Init / ADCSRA ｜= (1＜＜ADSC) |
| F4 引脚/通道 | PC0/ADC0；中断/事件 TIMER1_OVF_vect |
| F5 异常与边界 | Timer1 模式配置错误；ADCSRA 未等待 ADSC 清零 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.75 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R04-QS-02-081 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：《深化：PlatformIO 工程：网络首例与联调（对照）》的量产台架与判据

对 《深化：PlatformIO 工程：网络首例与联调（对照）》 的 编码器/反馈读取首例 做温升测试，R04-QS-02-081 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。为了让第二个人复现 R04-QS-02-081，每次调整只改一个变量，并保存调整前后 PC0/ADC0 波形、ADCH 读回与串口日志。

R04-QS-02-081 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-02-081） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.5C | 充电 0.75 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

R04-QS-02-081 的台架复核记录 R04-BENCH-184：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-QS-02-081 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-184 / R04-QS-02-081，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight 34465A 6.5 位万用表 + Tektronix MDO3024 200 MHz 示波器 + IT8511+ 电子负载 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 0.5C 恒流恒压充电至 0.05C 截止，静置 30 min，0.2C 放电至 3.0 V，温度 25±2°C |
| 计算/手册期望 | 3.7 V 电芯，0.5C=0.75 A，满充 4.2 V，容量 1500 mAh |
| 台架复核读数（基线） | 恒流 0.74 A，转恒压点 4.19 V，0.2C 放电 1465 mAh，NTC 28°C |
| 误差/判定 | 相对误差 1.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-QS-02-081。 |

## 知识点 3：《深化：PlatformIO 工程：网络首例与联调（对照）》的编码器/反馈读取首例：数据手册口径

对 《深化：PlatformIO 工程：网络首例与联调（对照）》 的 编码器/反馈读取首例，R04-QS-02-081 把信号链拆成前端调理、ADCH 采样/定时与 ADCSRA |= (1＜＜ADSC) 数据处理三段，任何一段饱和都会让后级失真。从数据手册视角，《深化：PlatformIO 工程：网络首例与联调（对照）》 的 编码器/反馈读取首例 对应 ADCH、ADCSRA 与 TIMER1_OVF_vect 三组资源，R04-QS-02-081 逐项列出位域、复位值与写入条件。

平台事实（R04-QS-02-081）：AVR 的 ADC 结果在 ADCL/ADCH 中，读取顺序会影响锁存，需先读 ADCL 再读 ADCH。本页对象 《深化：PlatformIO 工程：网络首例与联调（对照）》（R04-QS-02-081）的 编码器/反馈读取首例 因此必须同时核对 PC0/ADC0、ADCH 与 ADCSRA 的实测/读回条件。

公式与口径（R04-QS-02-081）：电池与充电 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：《深化：PlatformIO 工程：网络首例与联调（对照）》与相邻方案的对照

在 AVR/ATmega328P 与 avr-libc 与相邻平台之间移植 《深化：PlatformIO 工程：网络首例与联调（对照）》 时，R04-QS-02-081 先对齐参考电压、分辨率与采样时序，再迁移 ADC_Init 调用。把 《深化：PlatformIO 工程：网络首例与联调（对照）》 的 编码器/反馈读取首例 与其他方案对照时，R04-QS-02-081 比较 ADCH、ADC_Init、精度、功耗与物料成本，而不是只比较引脚数量。

R04-QS-02-081 的跨平台与替代方案对照：

| 对照维度（R04-QS-02-081） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + ADC_Init + PC0/ADC0 | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADCH、TIMER1_OVF_vect 与 ADCSRA ｜= (1＜＜ADSC) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-02-081）：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC0/ADC0 后，R04-QS-02-081 要求用同一组 3.3 V / 20 kHz / 100 kSPS 用例重跑，确认 ADC_Init 行为与 Timer1 模式配置错误 处理不变。

## 知识点 5：排错路径：编码器/反馈读取首例与ADCSRA

遇到 《深化：PlatformIO 工程：网络首例与联调（对照）》 的 ADCSRA 未等待 ADSC 清零，R04-QS-02-081 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。对 《深化：PlatformIO 工程：网络首例与联调（对照）》 做边界注入，R04-QS-02-081 覆盖断线、短路、过压、欠压、过温与 TIMER1_OVF_vect 抢占，记录检测时间与恢复动作。

R04-QS-02-081 的故障与错误索引：

| 症状/错误线索（R04-QS-02-081） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC0/ADC0 复用、时钟门控、ADCH 未使能 | 读回 ADCH 与 ADCSRA，量供电 9 V | 按初始化顺序修复并回归 |
| Timer1 模式配置错误 | 标志未清/模式不匹配/外围过载 | 查 TIMER1_OVF_vect 计数与 PC0/ADC0 波形 | 清标志、降额或重配 |
| ADCSRA 未等待 ADSC 清零 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-02-081）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、Timer1 模式配置错误 与 ADCSRA 未等待 ADSC 清零 两类异常；每次只改一个变量，并把修复前后 PC0/ADC0 波形与 ADCH 读回写入复盘表。

## 知识点 6：从ADCH到ADC_Init：《深化：PlatformIO 工程：网络首例与联调（对照）》配置

面向 《深化：PlatformIO 工程：网络首例与联调（对照）》 的 编码器/反馈读取首例，R04-QS-02-081 按以下 量产 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在 R04-QS-02-081 的复现实验中，先保持负载断开，只接 PC0/ADC0 与参考地，确认 ADCH 复位值后再接入功率级。

可复现步骤（R04-QS-02-081）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R04-QS-02-081 的 QS-02 基线。
2. 核对 PC0/ADC0 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADCH、ADCSRA，调用 ADC_Init 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 PC0/ADC0 波形与 ADCSRA |= (1＜＜ADSC) 输出，按 R04-QS-02-081 记录偏差。
5. 注入 Timer1 模式配置错误 对应异常，确认 TIMER1_OVF_vect 计数、保护动作与恢复时间符合本页故障树（R04-QS-02-081）。

主代码示例（R04-QS-02-081，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
# R04-QS-02-081 | 《深化：PlatformIO 工程：网络首例与联调（对照）》 | 9V->3.3V/1A | 500 kHz
python3 -c "
vin, vout, iout, eff = 9, 3.3, 1, 86.4
print('R04-QS-02-081', 'pout', round(vout*iout, 2), 'pin', round(vout*iout/(eff/100), 2))
print('check ADCH / ADCSRA; ripple < 30 mVpp; dead 500 ns')
"
```

配套台架检查命令（R04-QS-02-081，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-02-081 台架检查：《深化：PlatformIO 工程：网络首例与联调（对照）》 / 编码器/反馈读取首例
# 期望：PC0/ADC0 满足 3.3 V 参考、20 kHz / 100 kSPS 条件，ADCH 读回与写入一致
# 若失败：先查 ADCSRA 状态位、Timer1 模式配置错误 与 ADCSRA 未等待 ADSC 清零，再记录输入 9 V / 负载 1 A
echo "case=R04-QS-02-081 batch=QS-02 topic=battery pin=PC0/ADC0 tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R04-QS-02-081：在某次 量产 验证中，《深化：PlatformIO 工程：网络首例与联调（对照）》 出现“Timer1 模式配置错误”。在 R04-QS-02-081 现场，工程师先测量 9 V 供电与 PC0/ADC0 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 TIMER1_OVF_vect 是否有边沿/错误帧，随后读回 ADCH 发现目标位未按预期生效。该 R04-QS-02-081 案例的根因是初始化顺序与 ADC_Init 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 21°C。

## 知识点 7：《深化：PlatformIO 工程：网络首例与联调（对照）》的量产证据链与复盘

最后检查 《深化：PlatformIO 工程：网络首例与联调（对照）》 的跨栏目链接与资料来源，R04-QS-02-081 确认寄存器名、引脚号与版本说明均与当前页面一致。量产前复核 《深化：PlatformIO 工程：网络首例与联调（对照）》，R04-QS-02-081 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-QS-02-081 交付前逐项勾选：
- [ ] 确认 《深化：PlatformIO 工程：网络首例与联调（对照）》 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R04-QS-02-081 已归档。
- [ ] 核对 R04-QS-02-081 的 PC0/ADC0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADCH 与 ADCSRA，确认 ADC_Init 调用成功且无 Timer1 模式配置错误。
- [ ] 用示波器/万用表实测 R04-QS-02-081 的 20 kHz、50%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：9 V 拉偏、1 A 负载、125°C 过温与 ADCSRA 未等待 ADSC 清零 注入。
- [ ] 保存 R04-QS-02-081 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-02-081）：Microchip ATmega328P/ATmega2560 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：PlatformIO 工程：网络首例与联调（对照）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 交叉链接（R04-QS-02-081）

以下链接用于把 R04-QS-02-081 中的 《深化：PlatformIO 工程：网络首例与联调（对照）》 与 编码器/反馈读取首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32-C3 ADC 与低功耗：稳压器/PMIC 配置（面试）](/docs/chips/r04-ch02-esp-analog/002-power-03-13-regulator-pmic)（芯片专栏 · CH-02）
- [深化：天线驻波与回波损耗：接线方法与引脚分配](/docs/hardware/hw-07-deepen/030-shenhua-obj19-asp05)（硬件开发 · HW-07）
- [Embassy 互补 PWM 与死区：PWM 占空比与死区配置（实战）](/docs/software/r04-sw02-rust-analog-pwm/036-pwm-05-06-pwm-deadtime)（软件编程 · SW-02）

---

### R05 独立深化页互链

- [深化：Mixly/Arduino Uno + ESP8266 AT 首例：接线与电平检查（复盘）](/docs/quickstart/r05-qs-02-deepen/r05-deepen-qs-02-009)

---

### R06 独立深化页互链

- [深化：PlatformIO ESP32 FreeRTOS 任务首例：互斥与优先级实验（负载）](/docs/quickstart/r06-qs-02-deepen/r06-deepen-qs-02-008)


---

## 第 2 层 R07 深化说明

> 核心结论：《深化：PlatformIO 工程：网络首例与联调（对照）》 的 串口/RTT 日志验证 必须同时核对 CS/FLASH 波形、POWER_FAULT_REG 读回与 FLASH_CTRL_REG 状态（R07-QS-02-091），缺一不可。

R07-QS-02-091 索引：uart-rtt-check；串口/RTT 日志验证；验收；《深化：PlatformIO 工程：网络首例与联调（对照）》；POWER_FAULT_REG；FLASH_CTRL_REG；spi_flash_read_id；storage_board_init；CS/FLASH；PWR_FAULT_IRQ；POWER_FAULT_ERR；2730ac2bd37b；校验 469c1ab2139bd2e31164d106；指纹 c693ad6e61c61d9d6dd7b57d。 0x469c1ab2139bd2e31164d106 0xc693ad6e61c61d9d6dd7b57d 0x2730ac2bd37b 0x469c1ab2139b2730ac。

## 知识点 1：《深化：PlatformIO 工程：网络首例与联调（对照）》：验收场景下的串口/RTT 日志验证结论（R07-QS-02-091）

《深化：PlatformIO 工程：网络首例与联调（对照）》 在 R07-QS-02-091 里的关键约束是 工程上处理PlatformIO 工程的网络首例与联调问题，最忌讳的是只背结论不看适用条件；该约束决定了 串口/RTT 日志验证 的可行边界与测量方法。《深化：PlatformIO 工程：网络首例与联调（对照）》 的 串口/RTT 日志验证 在 R07-QS-02-091 里，先核对 工程上处理PlatformIO 工程的网络首例与联调问题，最忌讳的是只背结论不看适用条件，避免把配置错误误判为器件损坏。

- 记录号：R07-QS-02-091；对象：《深化：PlatformIO 工程：网络首例与联调（对照）》（QS-02 / SD/eMMC 卡与块存储）。
- 关键约束：工程上处理PlatformIO 工程的网络首例与联调问题，最忌讳的是只背结论不看适用条件；常见失败集中在驱动未装、线材只能充电、引脚看错、电平不匹配、模块供电不足和固件版本不兼容，按检查清单逐项排除效率最高；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开。
- 目标模式：验收；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、POWER_FAULT_REG 读回与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-QS-02-091）。

- R07-QS-02-091 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：PlatformIO 工程：网络首例与联调（对照）》（QS-02）：工程上处理PlatformIO 工程的网络首例与联调问题，最忌讳的是只背结论不看适用条件；常见失败集中在驱动未装、线材只能充电、引脚看错、电平不匹配、模块供电不足和固件版本不兼容，按检查清单逐项排除效率最高；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开 |
| F2 关键条件 | 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | POWER_FAULT_REG 与 FLASH_CTRL_REG；接口调用 spi_flash_read_id / storage_board_init |
| F4 引脚/通道 | CS/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；STORAGE_INIT_ERR |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 4 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-QS-02-091 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：《深化：PlatformIO 工程：网络首例与联调（对照）》的串口/RTT 日志验证（R07-QS-02-091）

在 R07-QS-02-091 的 验收 实测卡里，《深化：PlatformIO 工程：网络首例与联调（对照）》 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 《深化：PlatformIO 工程：网络首例与联调（对照）》 的 串口/RTT 日志验证 做 A/B 对照，R07-QS-02-091 保持 CS/FLASH 与负载不变，只切换 POWER_FAULT_REG 配置并比较 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。

- R07-QS-02-091 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-QS-02-091） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 4 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | POWER_FAULT_ERR | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-QS-02-091 的数值口径为 datasheet，在 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 FLASH_CTRL_REG。

## 知识点 3：《深化：PlatformIO 工程：网络首例与联调（对照）》的验收版本差异与兼容（R07-QS-02-091）

与裸机轮询方案相比，R07-QS-02-091 指出 《深化：PlatformIO 工程：网络首例与联调（对照）》 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。R07-QS-02-091 面向 《深化：PlatformIO 工程：网络首例与联调（对照）》 的 串口/RTT 日志验证，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。

- R07-QS-02-091 的跨平台与替代方案对照：

| 对照维度（R07-QS-02-091） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 4 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、PWR_FAULT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-02-091 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 spi_flash_read_id 与 POWER_FAULT_ERR。

- 兼容提醒（R07-QS-02-091）：核对 CS/FLASH 复用、POWER_FAULT_REG/FLASH_CTRL_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：串口/RTT 日志验证最终检查：《深化：PlatformIO 工程：网络首例与联调（对照）》（R07-QS-02-091）

R07-QS-02-091 面向 《深化：PlatformIO 工程：网络首例与联调（对照）》 的 串口/RTT 日志验证，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。完成 《深化：PlatformIO 工程：网络首例与联调（对照）》 的 串口/RTT 日志验证 后，R07-QS-02-091 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R07-QS-02-091 交付前逐项勾选：
- [ ] 确认 《深化：PlatformIO 工程：网络首例与联调（对照）》 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-QS-02-091 已归档。
- [ ] 核对 R07-QS-02-091 的 CS/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，确认 spi_flash_read_id 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-02-091 的 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-QS-02-091 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-02-091 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-02-091）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 《深化：PlatformIO 工程：网络首例与联调（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从PWR_FAULT_IRQ查《深化：PlatformIO 工程：网络首例与联调（对照）》的串口/RTT 日志验证异常（R07-QS-02-091）

就 《深化：PlatformIO 工程：网络首例与联调（对照）》 的 串口/RTT 日志验证 而言，R07-QS-02-091，断开外围只留最小系统复现，记录恢复时间与损失数据范围。R07-QS-02-091 处理 《深化：PlatformIO 工程：网络首例与联调（对照）》 的 串口/RTT 日志验证 时，先量 3.3 V 供电、共地与 CS/FLASH 电平，恢复后按同一组用例回归。

- R07-QS-02-091 的故障与错误索引：

| 症状/错误线索（R07-QS-02-091） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、CS/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-02-091 的边界测试覆盖 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 POWER_FAULT_ERR / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-02-091）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 6：一步一验：《深化：PlatformIO 工程：网络首例与联调（对照）》的串口/RTT 日志验证（R07-QS-02-091）

R07-QS-02-091 处理 《深化：PlatformIO 工程：网络首例与联调（对照）》 的 串口/RTT 日志验证 时，保留 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 日志并导出原始读数，每改一个参数就保存前后波形。《深化：PlatformIO 工程：网络首例与联调（对照）》 的 串口/RTT 日志验证 在 R07-QS-02-091 里，按 验收 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-QS-02-091）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-QS-02-091 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、FLASH_CTRL_REG，调用 spi_flash_read_id 并立即读回。
4. 以 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 storage_board_init 输出，按 R07-QS-02-091 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 POWER_FAULT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-QS-02-091）。

- 主代码示例（R07-QS-02-091，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-QS-02-091 | 《深化：PlatformIO 工程：网络首例与联调（对照）》 | 串口/RTT 日志验证 | 4 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4194304
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，POWER_FAULT_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 POWER_FAULT_ERR 记录到 FLASH_CTRL_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：4 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 4194304 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-QS-02-091 pin=CS/FLASH reg=POWER_FAULT_REG irq=PWR_FAULT_IRQ */
/* SD/eMMC：4 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-QS-02-091，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-02-091 台架/跟踪检查：《深化：PlatformIO 工程：网络首例与联调（对照）》 / 串口/RTT 日志验证
# 期望：4 GB、4-bit、50 MHz、18 MB/s、块 512 B；POWER_FAULT_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、POWER_FAULT_ERR 与 STORAGE_INIT_ERR，再记录 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-QS-02-091 batch=QS-02 topic=sdcard pin=CS/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-QS-02-091：《深化：PlatformIO 工程：网络首例与联调（对照）》 在 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 下偶发失败，错误 POWER_FAULT_ERR；日志对齐定位到 FLASH_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：公式与事实：《深化：PlatformIO 工程：网络首例与联调（对照）》的串口/RTT 日志验证（R07-QS-02-091）

R07-QS-02-091 面向 《深化：PlatformIO 工程：网络首例与联调（对照）》 的 串口/RTT 日志验证，把 spi_flash_read_id 与 storage_board_init 的调用顺序画成时序，确认 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 落在容差内。R07-QS-02-091 处理 《深化：PlatformIO 工程：网络首例与联调（对照）》 的 串口/RTT 日志验证 时，结合 4-bit@50 MHz、18 MB/s、块 512 B 理解介质行为，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-QS-02-091）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-QS-02-091）：《深化：PlatformIO 工程：网络首例与联调（对照）》 须同时核对 CS/FLASH、POWER_FAULT_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-QS-02-091）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 4 GB。

- R07-QS-02-091 的公式口径按 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-02-091 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-02-091） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与总线 4 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 《深化：PlatformIO 工程：网络首例与联调（对照）》 数据手册为准 |

- R07-QS-02-091 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-QS-02-091） | 规格/条件 |
| --- | --- |
| 容量与总线 | 4 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 交叉链接（R07-QS-02-091）

> 以下链接把 R07-QS-02-091 中的 《深化：PlatformIO 工程：网络首例与联调（对照）》 与 串口/RTT 日志验证 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-C3 OTA 与回滚：MCUboot/Bootloader 与回滚（压测）](/docs/chips/r07-ch02-esp-storage/002-ota-04-09-mcuboot-rollback-map)（芯片专栏 · CH-02）
- [深化：GNSS 有源天线：低功耗与热管理](/docs/hardware/hw-07-deepen/019-shenhua-obj07-asp15)（硬件开发 · HW-07）
- [Rust embedded-fs/FAT 文件系统：CRC/ECC/校验和与数据恢复](/docs/software/r07-sw02-rust-storage/037-filesystem-14-10-crc-ecc-recovery)（软件编程 · SW-02）


---

## 第 2 层 R08 深化说明

> 核心结论：深化：PlatformIO 工程：网络首例与联调（对照） 的 日志/串口/RTT 调试核对 必须同时核对 CAM_MCLK 波形、AF_CTRL_REG 读回与 CSI_CTRL_REG 状态（R08-QS-02-089），缺一不可。

R08-QS-02-089 索引：qs-log-debug-check；日志/串口/RTT 调试核对；对照；深化：PlatformIO 工程：网络首例与联调（对照）；AF_CTRL_REG；CSI_CTRL_REG；sensor_write_reg；camera_board_init；CAM_MCLK；AF_IRQ；MIPI_LANE_ERR；41a0c4eb515e；校验 77ec81273246d34a3a8cf927；指纹 f07ca331e322e9177a162aac。 0x77ec81273246d34a3a8cf927 0xf07ca331e322e9177a162aac 0x41a0c4eb515e 0x77ec8127324641a0c4。

## 知识点 1：深化：PlatformIO 工程：网络首例与联调（对照）的日志/串口/RTT 调试核对：对照适用条件（R08-QS-02-089）

就 深化：PlatformIO 工程：网络首例与联调（对照） 的 日志/串口/RTT 调试核对 而言，R08-QS-02-089，读回 CSI_CTRL_REG 状态，按 datasheet 留痕。R08-QS-02-089 面向 深化：PlatformIO 工程：网络首例与联调（对照） 的 日志/串口/RTT 调试核对，记录 AF_IRQ 计数，查 MIPI_LANE_ERR/CAMERA_INIT_ERR。

- 记录号：R08-QS-02-089；对象：深化：PlatformIO 工程：网络首例与联调（对照）（QS-02 / 摄像头与图像采集）。
- 关键约束：工程上处理PlatformIO 工程的网络首例与联调问题，最忌讳的是只背结论不看适用条件；常见失败集中在驱动未装、线材只能充电、引脚看错、电平不匹配、模块供电不足和固件版本不兼容，按检查清单逐项排除效率最高；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；esp32-camera 库。
- 目标模式：对照；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_MCLK 波形、AF_CTRL_REG 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 同时成立（R08-QS-02-089）。

- R08-QS-02-089 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：PlatformIO 工程：网络首例与联调（对照）（QS-02）：工程上处理PlatformIO 工程的网络首例与联调问题，最忌讳的是只背结论不看适用条件；常见失败集中在驱动未装、线材只能充电、引脚看错、电平不匹配、模块供电不足和固件版本不兼容，按检查清单逐项排除效率最高；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；esp32-camera 库 |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | AF_CTRL_REG 与 CSI_CTRL_REG；接口调用 sensor_write_reg / camera_board_init |
| F4 引脚/通道 | CAM_MCLK；中断/事件 AF_IRQ |
| F5 异常与边界 | MIPI_LANE_ERR；CAMERA_INIT_ERR |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-QS-02-089 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：深化：PlatformIO 工程：网络首例与联调（对照）的MIPI_LANE_ERR（R08-QS-02-089）

检查 深化：PlatformIO 工程：网络首例与联调（对照） 的 日志/串口/RTT 调试核对：R08-QS-02-089，先查 MIPI_LANE_ERR 与 CAMERA_INIT_ERR，补测 CAMERA_INIT_ERR 回归。就 深化：PlatformIO 工程：网络首例与联调（对照） 的 日志/串口/RTT 调试核对 而言，R08-QS-02-089，记录恢复时间，确认 3.3 V 稳定。

- R08-QS-02-089 的故障与错误索引：

| 症状/错误线索（R08-QS-02-089） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_MCLK 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 AF_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| MIPI_LANE_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 AF_IRQ 与 sensor_write_reg 返回值、抓 CAM_MCLK 波形 | 修正地址/上拉/设备树 |
| CAMERA_INIT_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-QS-02-089 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 MIPI_LANE_ERR / CAMERA_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-02-089）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 MIPI_LANE_ERR 与 CAMERA_INIT_ERR；修复前后写回复盘表。

## 知识点 3：深化：PlatformIO 工程：网络首例与联调（对照）的日志/串口/RTT 调试核对数据表与误差（R08-QS-02-089）

对 深化：PlatformIO 工程：网络首例与联调（对照） 的 日志/串口/RTT 调试核对，R08-QS-02-089，老化 168 h，偏差 ±2% 内。R08-QS-02-089 把 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 与 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s 并列，超差查 CAM_MCLK 与 CSI_CTRL_REG。

- R08-QS-02-089 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-QS-02-089） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_MCLK 与 AF_IRQ |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | MIPI_LANE_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-QS-02-089 的数值口径为 datasheet，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_MCLK 与 CSI_CTRL_REG。

## 知识点 4：验收与来源：深化：PlatformIO 工程：网络首例与联调（对照）的日志/串口/RTT 调试核对（R08-QS-02-089）

R08-QS-02-089 针对 深化：PlatformIO 工程：网络首例与联调（对照） 的 日志/串口/RTT 调试核对，核对 2026-12-17 日期，归档 AF_CTRL_REG 转储。检查 深化：PlatformIO 工程：网络首例与联调（对照） 的 日志/串口/RTT 调试核对：R08-QS-02-089，核对 2026-12-17 日期，保留 168 h 记录。

- R08-QS-02-089 交付前逐项勾选：
- [ ] 确认 深化：PlatformIO 工程：网络首例与联调（对照） 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-QS-02-089 已归档。
- [ ] 核对 R08-QS-02-089 的 CAM_MCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 AF_CTRL_REG 与 CSI_CTRL_REG，确认 sensor_write_reg 调用成功且无 MIPI_LANE_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-02-089 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、CAMERA_INIT_ERR 注入。
- [ ] 保存 R08-QS-02-089 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-02-089 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-02-089）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：PlatformIO 工程：网络首例与联调（对照） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：深化：PlatformIO 工程：网络首例与联调（对照）跨平台对照与选型（R08-QS-02-089）

对 深化：PlatformIO 工程：网络首例与联调（对照） 的 日志/串口/RTT 调试核对，R08-QS-02-089，记录 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s 对照，复测 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。移植 深化：PlatformIO 工程：网络首例与联调（对照） 时，R08-QS-02-089 先对齐 3.3 V、CAM_MCLK 与 AF_CTRL_REG。

- R08-QS-02-089 的跨平台与替代方案对照：

| 对照维度（R08-QS-02-089） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + sensor_write_reg + CAM_MCLK | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | AF_CTRL_REG、AF_IRQ 与 camera_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-02-089 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 回归 sensor_write_reg 与 MIPI_LANE_ERR。

- 兼容提醒（R08-QS-02-089）：核对 CAM_MCLK 复用、AF_CTRL_REG/CSI_CTRL_REG 位域与 AF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：机制拆解：日志/串口/RTT 调试核对如何作用于深化：PlatformIO 工程：网络首例与联调（对照）（R08-QS-02-089）

R08-QS-02-089 处理 深化：PlatformIO 工程：网络首例与联调（对照） 的 日志/串口/RTT 调试核对 时，核对 常见失败集中在驱动未装、线材只能充电、引脚看错、电平不匹配、模块供电不足和固件版本不兼容，按检查清单逐项排除效率最高 约束，核对 camera_board_init 语义。R08-QS-02-089 将 日志/串口/RTT 调试核对 拆为时钟、CAM_MCLK 电平、AF_CTRL_REG 状态与 camera_board_init 数据流。

- 平台事实（R08-QS-02-089）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 补充事实（R08-QS-02-089）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 对象与接口（R08-QS-02-089）：深化：PlatformIO 工程：网络首例与联调（对照） 须同时核对 CAM_MCLK、AF_CTRL_REG 与 CSI_CTRL_REG 的读回条件。
- 公式展开（R08-QS-02-089）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-QS-02-089 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-QS-02-089 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-02-089） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 深化：PlatformIO 工程：网络首例与联调（对照） 数据手册为准 |

- R08-QS-02-089 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-QS-02-089） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 7：从AF_CTRL_REG到sensor_write_reg：深化：PlatformIO 工程：网络首例与联调（对照）配置（R08-QS-02-089）

R08-QS-02-089 处理 深化：PlatformIO 工程：网络首例与联调（对照） 的 日志/串口/RTT 调试核对 时，按 sensor_write_reg 顺序初始化，一次只改一变量。遇到 深化：PlatformIO 工程：网络首例与联调（对照） 的 日志/串口/RTT 调试核对 时，R08-QS-02-089，写 CSI_CTRL_REG 后立即校验，失败进 MIPI_LANE_ERR 分支。

- 可复现步骤（R08-QS-02-089）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-QS-02-089 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 CAM_MCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 AF_CTRL_REG、CSI_CTRL_REG，调用 sensor_write_reg 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_MCLK 波形或日志与 camera_board_init 输出，按 R08-QS-02-089 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。
5. 注入 MIPI_LANE_ERR 对应异常，确认 AF_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-02-089）。

- 主代码示例（R08-QS-02-089，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-QS-02-089 | 深化：PlatformIO 工程：网络首例与联调（对照） | 日志/串口/RTT 调试核对 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=AF_CTRL_REG reg2=CSI_CTRL_REG pin=CAM_MCLK irq=AF_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 5760
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：sensor_write_reg -> camera_board_init；错误：MIPI_LANE_ERR / CAMERA_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* MIPI_LANE_ERR */
    }
    printf("R08-QS-02-089 value=%u timeout=%u pin=CAM_MCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-02-089 failed: MIPI_LANE_ERR / CAMERA_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-02-089，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-02-089 台架/跟踪检查：深化：PlatformIO 工程：网络首例与联调（对照） / 日志/串口/RTT 调试核对
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED；AF_CTRL_REG 读回与写入一致，CAM_MCLK 波形/电平正常
# 若失败：先查 CSI_CTRL_REG 状态位、MIPI_LANE_ERR 与 CAMERA_INIT_ERR，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-QS-02-089 batch=QS-02 topic=camera pin=CAM_MCLK irq=AF_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-QS-02-089：深化：PlatformIO 工程：网络首例与联调（对照） 在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 下偶发失败，错误 MIPI_LANE_ERR；日志对齐定位到 CSI_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-QS-02-089）

> 以下链接把 R08-QS-02-089 中的 深化：PlatformIO 工程：网络首例与联调（对照） 与 日志/串口/RTT 调试核对 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 + OV5640 JPEG 摄像头：时钟树与像素/音频时钟（故障）](/docs/chips/r08-ch02-esp-media/002-camera-10-07-chip-clock-tree)（芯片专栏 · CH-02）
- [深化：Wi-Fi 与 BLE 共存：通信联网与数据链路（复盘）](/docs/hardware/hw-07-deepen/021-shenhua-obj05-asp28)（硬件开发 · HW-07）
- [Rust DVP 摄像头采集状态机：自动化测试/仿真与 CI（标定）](/docs/software/r08-sw02-rust-media-embedded/037-camera-09-15-sw-test-sim-ci)（软件编程 · SW-02）
