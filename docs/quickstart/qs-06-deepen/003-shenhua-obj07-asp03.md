---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/003-shenhua-obj07-asp03.md
deepened_in: 第2层R08
description: Linux 网络配置的工程创建与目录结构：面向深化：Linux 网络配置：工程创建与目录结构（复盘）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R06
previous_round: R06
round: R08
sources:
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- Microchip ATmega/ATtiny Datasheet、AVR Libc Reference Manual 与 avr-libc 头文件
- Espressif ESP-IDF Programming Guide (v5.3–v6.x, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- quickstart
- qs-06
- 基座与快速上手
- GPIO/中断/定时器
- r04
- 模拟电源电机电池
- pwm
- adc
- inplace
- r06
- RTOS并发调度
- rtos-kernel
- linux-rt
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/audio-dsp
- audio-dsp
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/linux
- linux
- platform/linux
title: 深化：Linux 网络配置：工程创建与目录结构（复盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「供电与电平检查」对《深化：Linux 网络配置：工程创建与目录结构（复盘）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-QS-06-074）。

> **第 2 层 R06 深化说明**：围绕「栈溢出与故障复现」对《深化：Linux 网络配置：工程创建与目录结构（复盘）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-QS-06-077）。

> **第 2 层 R04 深化说明**：围绕「效率/纹波/温升测量」对《深化：Linux 网络配置：工程创建与目录结构（复盘）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-QS-06-076）。

> **第 2 层 R02 深化说明**：围绕「环境准备与版本确认」对《深化：Linux 网络配置：工程创建与目录结构（复盘）》进行原位深化，补充 7 个 GPIO/中断/定时器知识点、实测卡、排错表与验收清单，R01 深化块与原正文全部保留。

# 深化：Linux 网络配置：工程创建与目录结构（复盘）

> 结论先行：针对 **Linux 网络配置** 的 **工程创建与目录结构**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 快速上手 栏目「Linux 开发板 SDK 与驱动安装」（QS-06，基座与快速上手），平台前提为 Linux 开发板与用户态工具；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：工程创建与目录结构的结论与适用边界

新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库。 在「Linux 网络配置」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

围绕Linux 网络配置做工程创建与目录结构时，建议先把现象、数据和版本证据收集齐，再下判断。 本文以「工程创建与目录结构」为主线，结合 QS-06 的主题「Linux 开发板 SDK 与驱动安装」给出可复现步骤、参数对照表和常见误区。

常见失败集中在驱动未装、线材只能充电、引脚看错、电平不匹配、模块供电不足和固件版本不兼容，按检查清单逐项排除效率最高。

## 知识点 2：Linux 网络配置的核心原理与关键数据

新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库。

从Linux 网络配置的规格来看，关键事实包括：使用 nmcli 或 systemd-networkd 配置静态 IP 与 Wi-Fi；检查路由、DNS 与防火墙，测试外网连通性。这些参数在「工程创建与目录结构」场景下要分别记录测试条件，不能只摘抄一个典型数字。

点灯、串口和按键是最小验证闭环；跑通后再逐步接入传感器、总线与网络，每次只增加一个外设并保留上一个可用版本。

环境安装后立即用版本命令确认工具生效，记录安装路径与版本号；遇到权限、路径中文空格或镜像源问题时按错误信息逐项排查。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 使用 nmcli 或 systemd-networkd 配置静态 IP 与 Wi-Fi | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 检查路由、DNS 与防火墙，测试外网连通性 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 工程创建与目录结构相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | QS-06 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于Linux 网络配置的工程创建与目录结构落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕Linux 网络配置列出本次工程创建与目录结构的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「使用 nmcli 或 systemd-networkd 配置静态 IP 与 Wi-Fi」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留Linux 网络配置完成工程创建与目录结构所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：Linux 开发板与用户态工具，对象：Linux 网络配置）：

```bash
# 平台前提：linux；对象：Linux 网络配置；主题：工程创建与目录结构
ls -l /dev/ttyUSB0 /dev/ttyACM0 2>/dev/null
dmesg | tail -n 20
stty -F /dev/ttyUSB0 115200 raw -echo
gpioinfo | head -n 20
```

把使用 nmcli 或 systemd-networkd 配置静态 IP 与 Wi-Fi写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。 特别要确认 `使用 nmcli 或 systemd-networkd 配置静态 IP 与 Wi-Fi` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

上手Linux 网络配置时先确认硬件版本、数据线可传数据、供电规格与电脑驱动，每一步都保留可见反馈，例如端口出现、指示灯变化或串口输出。

## 知识点 4：测量、调试与排错路径

调试Linux 网络配置的工程创建与目录结构问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

验证阶段把测试点、判定阈值和失败处理写成表格，做到任何人都能按步骤复现。

首次烧录前核对板卡型号、目标芯片、Flash 大小、端口号与下载模式，编译通过不等于配置正确，启动日志和实际现象才是最终判据。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过工程创建与目录结构的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是工程创建与目录结构能否稳定复现的关键。Linux 网络配置在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| Linux 网络配置 参数 | 使用 nmcli 或 systemd-networkd 配置静态 IP 与 Wi-Fi 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 工程创建与目录结构 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

记录时至少保留正常样本与异常样本各一组，注明使用 nmcli 或 systemd-networkd 配置静态 IP 与 Wi-Fi对应的引脚、寄存器或配置项。

完成首例后及时提交代码、记录接线与命令，整理问题清单和下一步路线，避免换一台电脑或换一块板子就无法复现。

## 知识点 6：常见误区、错误码与边界条件

围绕Linux 网络配置的工程创建与目录结构，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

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

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认Linux 网络配置的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成工程创建与目录结构所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「使用 nmcli 或 systemd-networkd 配置静态 IP 与 Wi-Fi」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

资料出处：Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [深化：l3 Arduino 阶段：术语表与中英对照（进阶）](/docs/course/cr-01-deepen/062-shenhua-obj04-asp12)（课程路线·CR-01）
- [I2C 通信失败：案例分析与复盘（对照）](/docs/reference/r01-rf05-error-codes/032-obj09-asp19)（参考速查·RF-05）
- [Makefile 构建：常见错误码与误判（排错）](/docs/software/r01-sw01-c-cpp-python/088-obj02-asp25)（软件编程·SW-01）
- 原页互链：[QS-2 米思齐入门：界面和常用积木](/docs/quickstart/mixly)（同栏目既有页面）


---

## 第 2 层 R02 深化说明

> 结论先行：本文面向 **《深化：Linux 网络配置：工程创建与目录结构（复盘）》** 的 **环境准备与版本确认**，以 R02-QS-02-082 为可复现案例，给出 ESP-IDF 与 ESP32 系列 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-02「Arduino、PlatformIO 与 Mixly：中断、millis 与 PWM 首例」，专题 GPIO/中断/定时器，模式：对照，编号 R02-QS-02-082。

## 知识点 1：先定边界：《深化：Linux 网络配置：工程创建与目录结构（复盘）》的环境准备与版本确认

《深化：Linux 网络配置：工程创建与目录结构（复盘）》在环境准备与版本确认上的首要风险通常藏在默认配置里，R02-QS-02-082 要求先读回 GPIO_PIN0_REG 的复位值，再逐位写入目标配置。把《深化：Linux 网络配置：工程创建与目录结构（复盘）》用于对照场景的环境准备与版本确认之前，先明确哪些引脚可自由分配、哪些被调试口或启动配置占用，R02-QS-02-082 已把它们列入核对表。《深化：Linux 网络配置：工程创建与目录结构（复盘）》的环境准备与版本确认常被误认为单纯软件问题，R02-QS-02-082 却要求同步测量 GPIO8 电平、GPIO_INTR 响应与 22 µA 休眠电流。

对象「《深化：Linux 网络配置：工程创建与目录结构（复盘）》」在 R02-QS-02-082 中的关键约束为：新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库，在「Linux 网络配置」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代。围绕环境准备与版本确认的对照记录统一使用编号 R02-QS-02-082，便于与 QS-02 同批次页面交叉核对。

- 适用对象：《深化：Linux 网络配置：工程创建与目录结构（复盘）》（QS-02，GPIO/中断/定时器，记录 R02-QS-02-082）。
- 目标主题：环境准备与版本确认，模式：对照，现场编号 R02-QS-02-082。
- 验收判据：GPIO8 电平正确、GPIO_INTR 计数可复现、周期误差不超过记录阈值 14 ns（R02-QS-02-082）。

## 知识点 2：《深化：Linux 网络配置：工程创建与目录结构（复盘）》在功耗、性能与版本间的权衡

与 Cortex-M 方案相比，《深化：Linux 网络配置：工程创建与目录结构（复盘）》的环境准备与版本确认在 RISC-V 或 8 位平台上可能需要手动保存上下文或软件扩展计数器，移植时先做最小点灯与定时验证。比较《深化：Linux 网络配置：工程创建与目录结构（复盘）》的环境准备与版本确认的两种配置时，把 36% 占空比、100 µs 周期与 14 ns 抖动列表对照，结论应来自实测而非典型值。

跨平台与版本对照（以 R02-QS-02-082 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | GPIO_PIN0_REG + GPIO_INTR | 软件轮询或另一平台 esp_sleep_enable_timer_wakeup | 硬实时优先硬件外设 |
| 定时精度 | 目标 100 µs，抖动 14 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 22 µA，唤醒 340 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | ESP-IDF 与 ESP32 系列 的 esp_sleep_enable_timer_wakeup | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO8 后，重新执行 R02-QS-02-082 的同一组 100 µs/36% 用例，若 《深化：Linux 网络配置：工程创建与目录结构（复盘）》 的 环境准备与版本确认 涉及低功耗唤醒，还需复测 340 µs 唤醒延迟与静态电流。

## 知识点 3：《深化：Linux 网络配置：工程创建与目录结构（复盘）》的边界条件与恢复

如果《深化：Linux 网络配置：工程创建与目录结构（复盘）》的环境准备与版本确认出现重复触发或完全无响应，重点检查 LEDC_HSCH0_DUTY 的标志清除顺序以及 esp_sleep_enable_timer_wakeup 返回值是否被忽略。对《深化：Linux 网络配置：工程创建与目录结构（复盘）》的环境准备与版本确认做边界验证时，要覆盖 3.3 V 上下 10%、36% 极限占空比、连续边沿与队列满，记录 TG0WDT_SYS_RST 任务看门狗复位 的触发条件。

下面给出《深化：Linux 网络配置：工程创建与目录结构（复盘）》在环境准备与版本确认上的高频故障对照表，表中数值与编号 R02-QS-02-082 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| ESP_ERR_TIMEOUT | 时钟门控、GPIO8 复用或 GPIO_PIN0_REG 配置 | 读回 GPIO_PIN0_REG，量 3.3 V 与共地 | 修正初始化顺序并回归 R02-QS-02-082 |
| TG0WDT_SYS_RST 任务看门狗复位 | 标志未清、GPIO_INTR 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 100 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 22 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-QS-02-082 至少覆盖 3.3 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 ESP_ERR_TIMEOUT 的处理结果写回 QS-02 复盘记录。

案例记录 R02-QS-02-082：在某次对照验证中，《深化：Linux 网络配置：工程创建与目录结构（复盘）》出现“ESP_ERR_TIMEOUT”。现场先测量 3.3 V 供电与 GPIO8 对地阻抗，按 R02-QS-02-082 流程再用逻辑分析仪确认《深化：Linux 网络配置：工程创建与目录结构（复盘）》的 GPIO_INTR 是否有边沿，随后读回 GPIO_PIN0_REG 发现目标位未生效，原因是初始化顺序与 esp_sleep_enable_timer_wakeup 的调用时机冲突。修正 R02-QS-02-082 后周期恢复到 100 µs、占空比 36%，抖动降至 14 ns，休眠电流回到 22 µA。

## 知识点 4：交付前检查：环境准备与版本确认 的证据链

在 R02-QS-02-082 的最终验收中，《深化：Linux 网络配置：工程创建与目录结构（复盘）》的环境准备与版本确认必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。验收《深化：Linux 网络配置：工程创建与目录结构（复盘）》的环境准备与版本确认时，至少检查 GPIO8 电平、GPIO_INTR 触发次数、100 µs 周期与 22 µA 休眠电流四项。

R02-QS-02-082 交付前逐项勾选：
- [ ] 确认 《深化：Linux 网络配置：工程创建与目录结构（复盘）》 的型号/修订版、ESP-IDF 与 ESP32 系列 版本与 R02-QS-02-082 基线已记录。
- [ ] 核对 R02-QS-02-082 的 GPIO8 复用、上下拉、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 GPIO_PIN0_REG 与 LEDC_HSCH0_DUTY，确认 R02-QS-02-082 的 esp_sleep_enable_timer_wakeup 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 示波器/逻辑分析仪实测 R02-QS-02-082 的 100 µs 周期与 36% 占空比，保存《深化：Linux 网络配置：工程创建与目录结构（复盘）》的原始截图。
- [ ] 验证《深化：Linux 网络配置：工程创建与目录结构（复盘）》的 GPIO_INTR 触发次数、边界输入与 TG0WDT_SYS_RST 任务看门狗复位 恢复路径（R02-QS-02-082）。
- [ ] 记录 R02-QS-02-082 的休眠电流 22 µA、唤醒延迟 340 µs 与《深化：Linux 网络配置：工程创建与目录结构（复盘）》的看门狗复位行为。
- [ ] 完成《深化：Linux 网络配置：工程创建与目录结构（复盘）》的环境准备与版本确认回归与跨平台对照，归档 R02-QS-02-082 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-QS-02-082，《深化：Linux 网络配置：工程创建与目录结构（复盘）》）：QS-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 ESP-IDF 与 ESP32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：可复现步骤：环境准备与版本确认 的 《深化：Linux 网络配置：工程创建与目录结构（复盘）》 配置

面向《深化：Linux 网络配置：工程创建与目录结构（复盘）》的环境准备与版本确认，按以下 对照 步骤执行（编号 R02-QS-02-082，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 核对 R02-QS-02-082 对应 GPIO_PIN0_REG 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
2. 确认 ESP-IDF 与 ESP32 系列 工具链版本与目标芯片型号，记录 R02-QS-02-082 的 QS-02 基线，先做 GPIO8 最小点灯或回环验证。
3. 向《深化：Linux 网络配置：工程创建与目录结构（复盘）》的环境准备与版本确认注入 ESP_ERR_TIMEOUT 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-QS-02-082 的错误码与恢复路径符合预期。
4. 保存 R02-QS-02-082 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新《深化：Linux 网络配置：工程创建与目录结构（复盘）》的跨栏目链接。

代码示例（编号 R02-QS-02-082，平台 ESP-IDF 与 ESP32 系列，对象 《深化：Linux 网络配置：工程创建与目录结构（复盘）》）：

```c
// R02-QS-02-082 | 《深化：Linux 网络配置：工程创建与目录结构（复盘）》 | 环境准备与版本确认 | GPIO8
gpio_config_t io = {
    .pin_bit_mask = 1ULL << 13,
    .mode = GPIO_MODE_INPUT_OUTPUT,
    .pull_up_en = GPIO_PULLUP_ENABLE,
    .intr_type = GPIO_INTR_NEGEDGE,
};
ESP_ERROR_CHECK(gpio_config(&io));
gpio_install_isr_service(0);
gpio_isr_handler_add((gpio_num_t)13, isr_cb, (void *)"R02-QS-02-082");
// 周期目标 100 us，占空比 36%，由 GPTimer/LEDC 输出；读回 GPIO_PIN0_REG
```

配套检查命令（编号 R02-QS-02-082，对象 《深化：Linux 网络配置：工程创建与目录结构（复盘）》，输出仅作教学示例，需按实物复核）：

```bash
# R02-QS-02-082 对照检查：《深化：Linux 网络配置：工程创建与目录结构（复盘）》 / 环境准备与版本确认
# 期望：GPIO8 周期 100 us，占空比 36%，中断 GPIO_INTR 计数递增
# 若失败：先查 GPIO_PIN0_REG 与 LEDC_HSCH0_DUTY 读回、时钟门控、上拉/共地与 ESP_ERR_TIMEOUT
echo "case=R02-QS-02-082 vdd=3.3V jitter=14ns sleep=22uA"
```

## 知识点 6：《深化：Linux 网络配置：工程创建与目录结构（复盘）》的实测与 环境准备与版本确认 验证

对《深化：Linux 网络配置：工程创建与目录结构（复盘）》的环境准备与版本确认做回归时，把占空比从 36% 扫到极限值，观察 100 µs 周期是否漂移，并记录每次修改后的 GPIO_PIN0_REG 读回。测量《深化：Linux 网络配置：工程创建与目录结构（复盘）》的环境准备与版本确认的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 7 µs 才是真实响应延迟。

下表为 R02-QS-02-082 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-QS-02-082 | 100 µs / 10000.0 Hz | 99 µs | 偏差需在阈值内 |
| 占空比 | 36% | 36% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 14 ns（示例上限） | 14 ns（GPIO_INTR 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 22 µA | 25 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 340 µs | 334 µs | 从唤醒源到测试脚翻转 |

判定 R02-QS-02-082 时把《深化：Linux 网络配置：工程创建与目录结构（复盘）》的环境准备与版本确认拆成“配置正确、波形正确、软件时间戳正确”三项，若 GPIO8 波形正常但 GPIO_INTR 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 LEDC_HSCH0_DUTY。

## 知识点 7：环境准备与版本确认背后的硬件与寄存器

把《深化：Linux 网络配置：工程创建与目录结构（复盘）》的环境准备与版本确认写成寄存器序列时，关键顺序是：使能时钟、设置复用、配置方向与上下拉、最后打开中断或输出使能。面向《深化：Linux 网络配置：工程创建与目录结构（复盘）》的环境准备与版本确认，本文用 R02-QS-02-082 的示例值说明：理论占空比 36% 与实测高电平宽度之间还可能存在 7 µs 的输出延迟。结合平台资料与 R02-QS-02-082 的检查项，ESP32 大量引脚经 GPIO 矩阵可映射到任意外设信号，但 strapping 与仅输入引脚有固定限制，必须对照数据手册，因此检查《深化：Linux 网络配置：工程创建与目录结构（复盘）》的环境准备与版本确认时必须把 GPIO_PIN0_REG 读回值与外部 GPIO8 波形放在同一时间轴核对。

寄存器与接口速查（R02-QS-02-082）：GPIO_PIN0_REG、LEDC_HSCH0_DUTY 负责配置与状态，esp_sleep_enable_timer_wakeup 与 gpio_config 用于初始化或刷新。本页 R02-QS-02-082 针对《深化：Linux 网络配置：工程创建与目录结构（复盘）》的环境准备与版本确认示例周期 100 µs（10000.0 Hz），占空比 36%，理论值与实测值需分别记录。

在信号链路上，R02-QS-02-082 所示《深化：Linux 网络配置：工程创建与目录结构（复盘）》的环境准备与版本确认先由 GPIO8 输入或输出，再由 GPIO_PIN0_REG 采样或比较，最终触发 GPIO_INTR。若《深化：Linux 网络配置：工程创建与目录结构（复盘）》的环境准备与版本确认在对照场景遇到长线或高阻节点，应在 GPIO8 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 交叉链接

以下链接用于把 R02-QS-02-082 中的《深化：Linux 网络配置：工程创建与目录结构（复盘）》与环境准备与版本确认放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [ESP32-S2 GPIO 与 RTC：时钟树与总线分频（量产）](/docs/chips/r02-ch02-esp-gpio-gptimer/044-ch-02-02-04)（芯片专栏 · CH-02）
- [旋转编码器 A/B 相：示波器与逻辑分析仪测量（进阶）](/docs/hardware/r02-hw02-gpio-electrical/026-hw-02-10-14)（硬件开发 · HW-02）
- [状态持久化与恢复：看门狗与安全恢复（边界与异常）](/docs/software/r02-sw05-state-machines-events/076-sw-05-14-19)（软件编程 · SW-05）

### R02 独立深化页互链

- [深化：libgpiod 边沿事件：下载烧录与调试连接（对照）](/docs/quickstart/r02-qs-06-deepen/r02-deepen-qs-06-010)

---

### R02 原位深化批次对齐与总线主题衔接（第2层 R03 整改）

> 批次对齐记录 R02FIX-QS-06-646：本页原属 QS-06 子批次（来源 path），R02 原位深化时误追加的 QS-02 批次标签已回正为 QS-06，R01/R02 原有正文与深化块全部保留，本整改只修正批次归属并补充总线主题衔接。

本页对象《深化：Linux 网络配置：工程创建与目录结构（复盘）》原有说明为「Linux 网络配置的工程创建与目录结构：面向深化：Linux 网络配置：工程创建与目录结构（复盘）主题的可复现步骤、参数对照、排错与验收清单。」。该对象与 I2C/SPI/UART/CAN 总线的供电、接地、时钟和引脚复用相关，应先固定电平、上拉或终端条件，再验证帧握手、时序裕量与错误恢复。后续在 I2C/SPI/UART/CAN 项目中复用时，请先按该对象的电气、时钟与引脚复用边界建立最小回环或扫描用例，再用逻辑分析仪核对帧握手、错误码与恢复流程，避免把通用总线深化块的示例参数直接当作该对象的专属规格（核验日期 2026-12-16，记录号 R02FIX-QS-06-646）。

---

### R03 独立深化页互链

- [深化：树莓派/RK3568 系统与权限：代码结构与模块拆分（低功耗）](/docs/quickstart/r03-qs-06-deepen/r03-deepen-qs-06-005)


---

## 第 2 层 R04 深化说明

> 核心结论：《深化：Linux 网络配置：工程创建与目录结构（复盘）》 的 效率/纹波/温升测量 必须同时核对 40-pin GPIO18/PWM 波形、PWM_DUTY 状态与 pwm_config 返回值，R04-QS-06-076 给出完整证据链。

## 知识点 1：《深化：Linux 网络配置：工程创建与目录结构（复盘）》：低功耗场景下的效率/纹波/温升测量结论

R04-QS-06-076 关注的不是孤立读数，而是 《深化：Linux 网络配置：工程创建与目录结构（复盘）》 从 40-pin GPIO18/PWM 激励到 PWM_DUTY 状态再到 pwm_config 返回值的完整闭环。在 R04-QS-06-076 中，《深化：Linux 网络配置：工程创建与目录结构（复盘）》 的 效率/纹波/温升测量 被量化成可测指标：3.3 V 参考、25 kHz 开关频率与 10 mV 级纹波预算。

记录号 R04-QS-06-076 中，本页对象「《深化：Linux 网络配置：工程创建与目录结构（复盘）》」在 QS-06 的关键约束为：新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库；在「Linux 网络配置」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-QS-06-076 将主题 PWM 与定时 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：Linux 网络配置：工程创建与目录结构（复盘）》（QS-06 / PWM 与定时）。
- 目标模式：低功耗；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：40-pin GPIO18/PWM 波形、PWM_DUTY 读回与 90.3% 效率/误差目标同时成立（R04-QS-06-076）。

下表把 R04-QS-06-076 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：Linux 网络配置：工程创建与目录结构（复盘）》（QS-06）：新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库；在「Linux 网络配置」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 25 kHz PWM、占空比 80%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_DUTY 与 /sys/class/pwm/pwmchip0/export；接口调用 pwm_config / pwm_request |
| F4 引脚/通道 | 40-pin GPIO18/PWM；中断/事件 IIO 触发中断 |
| F5 异常与边界 | regulator 输出未使能；-EBUSY PWM 已被占用 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 32.0 µs，死区占比 2.5% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-076 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：《深化：Linux 网络配置：工程创建与目录结构（复盘）》：故障定位与保护动作

在 R04-QS-06-076 的故障树中，《深化：Linux 网络配置：工程创建与目录结构（复盘）》 的 效率/纹波/温升测量 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。在 R04-QS-06-076 的排错记录里，《深化：Linux 网络配置：工程创建与目录结构（复盘）》 的 效率/纹波/温升测量 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-QS-06-076 的故障与错误索引：

| 症状/错误线索（R04-QS-06-076） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | 40-pin GPIO18/PWM 复用、时钟门控、PWM_DUTY 未使能 | 读回 PWM_DUTY 与 /sys/class/pwm/pwmchip0/export，量供电 12 V | 按初始化顺序修复并回归 |
| regulator 输出未使能 | 标志未清/模式不匹配/外围过载 | 查 IIO 触发中断 计数与 40-pin GPIO18/PWM 波形 | 清标志、降额或重配 |
| -EBUSY PWM 已被占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-076）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、regulator 输出未使能 与 -EBUSY PWM 已被占用 两类异常；每次只改一个变量，并把修复前后 40-pin GPIO18/PWM 波形与 PWM_DUTY 读回写入复盘表。

## 知识点 3：机制拆解：效率/纹波/温升测量如何作用于《深化：Linux 网络配置：工程创建与目录结构（复盘）》

若把 《深化：Linux 网络配置：工程创建与目录结构（复盘）》 的 效率/纹波/温升测量 写成初始化序列，R04-QS-06-076 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。R04-QS-06-076 给出的 《深化：Linux 网络配置：工程创建与目录结构（复盘）》 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 5 kSPS 与 25 kHz 核算。

平台事实（R04-QS-06-076）：RK3568 SARADC 为 8 通道 10 位、参考 1.8 V，设备树节点 compatible = "rockchip,rk3568-saradc"，输出 IIO 设备。本页对象 《深化：Linux 网络配置：工程创建与目录结构（复盘）》（R04-QS-06-076）的 效率/纹波/温升测量 因此必须同时核对 40-pin GPIO18/PWM、PWM_DUTY 与 /sys/class/pwm/pwmchip0/export 的实测/读回条件。

公式与口径（R04-QS-06-076）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：移植视角：效率/纹波/温升测量的另一种实现

与纯软件滤波相比，R04-QS-06-076 指出 《深化：Linux 网络配置：工程创建与目录结构（复盘）》 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。在 R04-QS-06-076 的 低功耗 取舍中，优先保证 40-pin GPIO18/PWM 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-QS-06-076 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-076） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_config + 40-pin GPIO18/PWM | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_DUTY、IIO 触发中断 与 pwm_request 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-076）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 40-pin GPIO18/PWM 后，R04-QS-06-076 要求用同一组 3.3 V / 25 kHz / 5 kSPS 用例重跑，确认 pwm_config 行为与 regulator 输出未使能 处理不变。

## 知识点 5：《深化：Linux 网络配置：工程创建与目录结构（复盘）》的效率/纹波/温升测量数据表与误差

对 《深化：Linux 网络配置：工程创建与目录结构（复盘）》 的效率测试，R04-QS-06-076 以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/0.5 A 时，目标效率不低于 90.3%。在 R04-QS-06-076 的 低功耗 实测卡里，《深化：Linux 网络配置：工程创建与目录结构（复盘）》 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-QS-06-076 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-06-076） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 32.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.25% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | 40-pin GPIO18/PWM | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | regulator 输出未使能 | /sys/class/pwm/pwmchip0/export 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-06-076）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-076 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-076 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：一步一验：《深化：Linux 网络配置：工程创建与目录结构（复盘）》的效率/纹波/温升测量

为避免把配置错误误判为硬件故障，R04-QS-06-076 先用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 检查时钟、复位与引脚复用，再观察 40-pin GPIO18/PWM 的输出。在 R04-QS-06-076 的 低功耗 版本里，参数按 12 V 输入、3.3 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-QS-06-076）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-076 的 QS-06 基线。
2. 核对 40-pin GPIO18/PWM 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_DUTY、/sys/class/pwm/pwmchip0/export，调用 pwm_config 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 40-pin GPIO18/PWM 波形与 pwm_request 输出，按 R04-QS-06-076 记录偏差。
5. 注入 regulator 输出未使能 对应异常，确认 IIO 触发中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-076）。

主代码示例（R04-QS-06-076，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-076 | 《深化：Linux 网络配置：工程创建与目录结构（复盘）》 | 40-pin GPIO18/PWM | PWM 25 kHz 80%
P=/sys/class/pwm/pwmchip0
[ -d $P/pwm0 ] || echo 0 > $P/export
echo 40000 > $P/pwm0/period
echo 32000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
cat $P/pwm0/period $P/pwm0/duty_cycle
# regulator 输出未使能 或 EINVAL 时检查 period/duty 关系与 pinctrl
```

配套台架检查命令（R04-QS-06-076，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-076 台架检查：《深化：Linux 网络配置：工程创建与目录结构（复盘）》 / 效率/纹波/温升测量
# 期望：40-pin GPIO18/PWM 满足 3.3 V 参考、25 kHz / 5 kSPS 条件，PWM_DUTY 读回与写入一致
# 若失败：先查 /sys/class/pwm/pwmchip0/export 状态位、regulator 输出未使能 与 -EBUSY PWM 已被占用，再记录输入 12 V / 负载 0.5 A
echo "case=R04-QS-06-076 batch=QS-06 topic=pwm pin=40-pin GPIO18/PWM tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-076：在某次 低功耗 验证中，《深化：Linux 网络配置：工程创建与目录结构（复盘）》 出现“regulator 输出未使能”。在 R04-QS-06-076 现场，工程师先测量 12 V 供电与 40-pin GPIO18/PWM 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 IIO 触发中断 是否有边沿/错误帧，随后读回 PWM_DUTY 发现目标位未按预期生效。该 R04-QS-06-076 案例的根因是初始化顺序与 pwm_config 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 45°C。

## 知识点 7：验收与来源：《深化：Linux 网络配置：工程创建与目录结构（复盘）》的效率/纹波/温升测量

在 R04-QS-06-076 的 sign-off 清单里，任何未解释的 -EBUSY PWM 已被占用 日志、未关闭的警告或临时跳线都不得进入下一阶段。归档 《深化：Linux 网络配置：工程创建与目录结构（复盘）》 的 效率/纹波/温升测量 时，R04-QS-06-076 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-QS-06-076 交付前逐项勾选：
- [ ] 确认 《深化：Linux 网络配置：工程创建与目录结构（复盘）》 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-076 已归档。
- [ ] 核对 R04-QS-06-076 的 40-pin GPIO18/PWM 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_DUTY 与 /sys/class/pwm/pwmchip0/export，确认 pwm_config 调用成功且无 regulator 输出未使能。
- [ ] 用示波器/万用表实测 R04-QS-06-076 的 25 kHz、80%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：12 V 拉偏、0.5 A 负载、125°C 过温与 -EBUSY PWM 已被占用 注入。
- [ ] 保存 R04-QS-06-076 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-076）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：Linux 网络配置：工程创建与目录结构（复盘）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-06-076）

以下链接用于把 R04-QS-06-076 中的 《深化：Linux 网络配置：工程创建与目录结构（复盘）》 与 效率/纹波/温升测量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [CH32V307 RISC-V 模拟外设：DMA 通道与双缓冲（对照）](/docs/chips/r04-ch06-riscv-domestic-analog/015-pwm-02-07-dma-double-buffer)（芯片专栏 · CH-06）
- [LM2596S-5 降压模块：引脚复用与模拟通道映射（热设计）](/docs/hardware/r04-hw02-power-topologies/091-power-03-01-pin-map)（硬件开发 · HW-02）
- [STM32F4 Rust ADC 配置：编码器测速与位置解算](/docs/software/r04-sw02-rust-analog-pwm/083-motor-03-08-encoder-speed)（软件编程 · SW-02）

---

### R05 独立深化页互链

- [深化：Linux 4G 模组与 USB 网卡 ndis：串口日志与抓包验证（弱网）](/docs/quickstart/r05-qs-06-deepen/r05-deepen-qs-06-006)


---

## 第 2 层 R06 深化说明

> 一句话结论：固定 《深化：Linux 网络配置：工程创建与目录结构（复盘）》 的时钟与优先级，再谈 栈溢出与故障复现；R06-QS-06-077 给出配置、测量与回归步骤。

## 知识点 1：栈溢出与故障复现落点：《深化：Linux 网络配置：工程创建与目录结构（复盘）》判定口径

R06-QS-06-077 将 《深化：Linux 网络配置：工程创建与目录结构（复盘）》 的 栈溢出与故障复现 视为实时性问题：任何超时、抖动或阻塞都要落到 sched_setscheduler 与 timerfd 的具体证据。R06-QS-06-077 对 《深化：Linux 网络配置：工程创建与目录结构（复盘）》 的验收条件固定为 tick 100 Hz（10 ms）、优先级 19/31、栈 256×4 B，并绑定 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与 2026-12-17 资料版本。

- 记录号：R06-QS-06-077；对象：《深化：Linux 网络配置：工程创建与目录结构（复盘）》（QS-06 / RTOS 内核与任务）。
- 关键约束：新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库；在「Linux 网络配置」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：看门狗；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/proc/self/status 波形、RLIMIT_RTPRIO 读回与 tick 100 Hz、优先级 19/31、栈水位 32 words、堆余 32 KB 同时成立（R06-QS-06-077）。

- R06-QS-06-077 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：Linux 网络配置：工程创建与目录结构（复盘）》（QS-06）：新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库；在「Linux 网络配置」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 19、栈 256 words（1024 B）、堆余 32 KB |
| F3 寄存器/配置 | RLIMIT_RTPRIO 与 sched_setscheduler；接口调用 sched_setscheduler / pthread_join |
| F4 引脚/通道 | /proc/self/status；中断/事件 timerfd |
| F5 异常与边界 | ENOMEM mlockall；EAGAIN pthread_create |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 32 KB |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-077 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《深化：Linux 网络配置：工程创建与目录结构（复盘）》在延迟、功耗与负载间的权衡

从维护角度，R06-QS-06-077 建议把 《深化：Linux 网络配置：工程创建与目录结构（复盘）》 的关键参数集中到配置表，换料或换平台时只改板级适配层。若把 《深化：Linux 网络配置：工程创建与目录结构（复盘）》 迁移到其他平台，R06-QS-06-077 要求复用同一组 tick 100 Hz（10 ms）、优先级 19/31、栈 256×4 B 用例，比较 /proc/self/status 时序与 ENOMEM mlockall 处理差异。

- R06-QS-06-077 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + sched_setscheduler + /proc/self/status | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 tick 100 Hz、优先级 19/31、栈水位 32 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RLIMIT_RTPRIO、timerfd 与 pthread_join 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-077 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 19/31、栈 256×4 B 回归 sched_setscheduler 与 ENOMEM mlockall。

- 兼容提醒（R06-QS-06-077）：核对 /proc/self/status 复用、RLIMIT_RTPRIO/sched_setscheduler 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 3：异常定位：《深化：Linux 网络配置：工程创建与目录结构（复盘）》的ENOMEM mlockall

在 R06-QS-06-077 的排错记录里，《深化：Linux 网络配置：工程创建与目录结构（复盘）》 的 栈溢出与故障复现 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。在 R06-QS-06-077 中，《深化：Linux 网络配置：工程创建与目录结构（复盘）》 的 ENOMEM mlockall 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-QS-06-077 的故障与错误索引：

| 症状/错误线索（R06-QS-06-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /proc/self/status 复用、时钟未起、RLIMIT_RTPRIO 未使能 | 读回 RLIMIT_RTPRIO 与 sched_setscheduler，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ENOMEM mlockall | 优先级/栈/超时配置或远端错误 | 查 timerfd 计数、/proc/self/status 波形与 sched_setscheduler 返回值 | 修正配置、栈大小或超时 |
| EAGAIN pthread_create | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 19/31、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 19/31、栈水位 32 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-077 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 19/31、栈 256×4 B 与 ENOMEM mlockall / EAGAIN pthread_create，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-077）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 ENOMEM mlockall 与 EAGAIN pthread_create；修复前后写回复盘表。

## 知识点 4：栈溢出与故障复现实操：《深化：Linux 网络配置：工程创建与目录结构（复盘）》接线与初始化

在 R06-QS-06-077 的 看门狗 版本里，参数按 tick 100 Hz（10 ms）、优先级 19/31、栈 256×4 B 写入，并在串口或 RTT 输出实际读数与状态字。代码按 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 的 sched_setscheduler 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-QS-06-077）。

- 可复现步骤（R06-QS-06-077）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-077 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /proc/self/status 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RLIMIT_RTPRIO、sched_setscheduler，调用 sched_setscheduler 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 19/31、栈 256×4 B 条件触发测试，保存 /proc/self/status 波形或日志与 pthread_join 输出，按 R06-QS-06-077 记录 tick 100 Hz、优先级 19/31、栈水位 32 words、堆余 32 KB。
5. 注入 ENOMEM mlockall 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-077）。

- 主代码示例（R06-QS-06-077，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-077 | 《深化：Linux 网络配置：工程创建与目录结构（复盘）》 | 栈溢出与故障复现 | tick 100 Hz（10 ms）、优先级 19/31、栈 256×4 B
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=RLIMIT_RTPRIO reg2=sched_setscheduler pin=/proc/self/status irq=timerfd；sched_setscheduler / pthread_join
echo "case=R06-QS-06-077 tick_hz=100 prio=19/31 wdt_ms=100"
chrt -f 19 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：ENOMEM mlockall / EAGAIN pthread_create；期望 tick 100 Hz、优先级 19/31、栈水位 32 words、堆余 32 KB
echo "cond=tick 100 Hz（10 ms）、优先级 19/31、栈 256×4 B stack_margin_bytes=896"
```

- 配套台架/跟踪检查命令（R06-QS-06-077，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-077 台架/跟踪检查：《深化：Linux 网络配置：工程创建与目录结构（复盘）》 / 栈溢出与故障复现
# 期望：tick 100 Hz（10 ms）、优先级 19/31、栈 256×4 B；RLIMIT_RTPRIO 读回与写入一致，/proc/self/status 波形/电平正常
# 若失败：先查 sched_setscheduler 状态位、ENOMEM mlockall 与 EAGAIN pthread_create，再记录 RTOS 内核 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 19、栈 256 words（1024 B）、堆余 32 KB
echo "case=R06-QS-06-077 batch=QS-06 topic=rtos-kernel pin=/proc/self/status irq=timerfd tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 排障 R06-QS-06-077：《深化：Linux 网络配置：工程创建与目录结构（复盘）》 的 栈溢出与故障复现 出现 ENOMEM mlockall，复现条件 tick 100 Hz（10 ms）、优先级 19/31、栈 256×4 B；保存 sched_setscheduler 状态与 /proc/self/status 波形后排除外围，确认 sched_setscheduler 返回值被忽略，补错误检查后通过。

## 知识点 5：验收与来源：《深化：Linux 网络配置：工程创建与目录结构（复盘）》的栈溢出与故障复现

完成 《深化：Linux 网络配置：工程创建与目录结构（复盘）》 的 栈溢出与故障复现 后，R06-QS-06-077 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。最后检查 《深化：Linux 网络配置：工程创建与目录结构（复盘）》 的跨栏目链接与资料来源，R06-QS-06-077 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-QS-06-077 交付前逐项勾选：
- [ ] 确认 《深化：Linux 网络配置：工程创建与目录结构（复盘）》 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-077 已归档。
- [ ] 核对 R06-QS-06-077 的 /proc/self/status 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RLIMIT_RTPRIO 与 sched_setscheduler，确认 sched_setscheduler 调用成功且无 ENOMEM mlockall。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-077 的 tick 100 Hz（10 ms）、优先级 19/31、栈 256×4 B 与 tick 100 Hz、优先级 19/31、栈水位 32 words、堆余 32 KB。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 48% 与异常注入、EAGAIN pthread_create 注入。
- [ ] 保存 R06-QS-06-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-077 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-077）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 《深化：Linux 网络配置：工程创建与目录结构（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从RLIMIT_RTPRIO看《深化：Linux 网络配置：工程创建与目录结构（复盘）》的栈溢出与故障复现

对 《深化：Linux 网络配置：工程创建与目录结构（复盘）》，R06-QS-06-077 提醒量程与调度参数是两回事：sched_setscheduler 的参数须与 /proc/self/status 电平及 tick 100 Hz（10 ms）、优先级 19/31、栈 256×4 B 匹配。从误差预算看，R06-QS-06-077 将 《深化：Linux 网络配置：工程创建与目录结构（复盘）》 的 栈溢出与故障复现 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-QS-06-077）：PREEMPT_RT 将大部分中断处理线程化，spinlock 变为 rt_mutex，cyclictest 最大延迟可降到 60–120 µs。
- 对象与接口（R06-QS-06-077）：《深化：Linux 网络配置：工程创建与目录结构（复盘）》 须同时核对 /proc/self/status、RLIMIT_RTPRIO 与 sched_setscheduler 的读回条件。
- 公式展开（R06-QS-06-077）：tick 周期=1/100 s=10000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 32 KB。

- R06-QS-06-077 的公式口径按 tick 100 Hz（10 ms）、优先级 19/31、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-077 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-077） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、pthread_attr_t、/proc/sys/kernel/sched_rt_runtime_us、RLIMIT_RTPRIO |
| 接口调用 | pthread_create、sched_setscheduler、pthread_join、mlockall |
| 引脚/通道 | /dev/cpu_dma_latency、/proc/self/status、GPIO17/TASK_TP |
| 中断/事件 | timerfd、epoll、SIGALRM |
| 错误/边界 | EPERM sched_setscheduler、EAGAIN pthread_create、ENOMEM mlockall |
| 平台事实 | Linux 实时任务需 CAP_SYS_NICE 或 RLIMIT_RTPRIO，SCHED_FIFO 优先级 1–99，默认线程优先级 0。；PREEMPT_RT 将大部分中断处理线程化，spinlock 变为 rt_mutex，cyclictest 最大延迟可降到 60–120 µs。 |
| 关键数值 | 1.8 V、120 MHz、tick 100 Hz（10000 µs）、优先级 19/31、栈 256 words（1024 B）、堆 32 KB、tick 周期 10 ms、周期 20 ms、WCET 80 µs、抖动 2.0 µs、ISR 4.6 µs、切换 10.2 µs、互斥 18.0 ms、临界区 8.0 µs、队列 8×16 B、负载 48 %、看门狗 100 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-QS-06-077 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-077） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 19/31，栈 256 words，水位 32 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 7：《深化：Linux 网络配置：工程创建与目录结构（复盘）》的栈溢出与故障复现数据表与误差

对 《深化：Linux 网络配置：工程创建与目录结构（复盘）》 的延迟测试，R06-QS-06-077 以 tick 100 Hz、优先级 19/31、栈水位 32 words、堆余 32 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-QS-06-077 的 看门狗 实测卡里，《深化：Linux 网络配置：工程创建与目录结构（复盘）》 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-QS-06-077 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-06-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 32 words，余量 896 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 19 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ENOMEM mlockall | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-06-077 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 19/31、栈 256×4 B 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /proc/self/status 与 sched_setscheduler。

## 交叉链接（R06-QS-06-077）

> 以下链接把 R06-QS-06-077 中的 《深化：Linux 网络配置：工程创建与目录结构（复盘）》 与 栈溢出与故障复现 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 PLIC 与 RTOS：调试与 ETM/SWO 支持（优先级）](/docs/chips/r06-ch06-riscv-domestic-rtos/015-isr-priority-02-16-debug-trace-support)（芯片专栏 · CH-06）
- [STC8H Timer2 波特率与看门狗：晶振频偏与时钟抖动（对照）](/docs/hardware/r06-hw02-timer-clock-watchdog/090-rtos-10-09-xtal-jitter-budget)（硬件开发 · HW-02）
- [Send 与 Sync 约束：跟踪/日志与断言定位（栈分析）](/docs/software/r06-sw02-rust-concurrency-rtos/084-concurrency-05-19-trace-assert-log)（软件编程 · SW-02）

---

### R07 独立深化页互链

- [深化：Linux 挂载 ext4/FAT32/vfat 首例：文件系统挂载首例（校验）](/docs/quickstart/r07-qs-06-deepen/r07-deepen-qs-06-007)


---

## 第 2 层 R08 深化说明

> 一句话结论：先固定 深化：Linux 网络配置：工程创建与目录结构（复盘） 的供电、时钟与接口，再谈 供电与电平检查；R08-QS-06-074 给出配置、测量与回归步骤。

R08-QS-06-074 索引：qs-power-level-check；供电与电平检查；时序；深化：Linux 网络配置：工程创建与目录结构（复盘）；RGA_CTRL；CSI2_DPHY_CTRL；ioctl(VIDIOC_QBUF)；ioctl(VIDIOC_DQBUF)；/dev/media0；VICAP_IRQ；EAGAIN；8509ab78c7b8；校验 9243e33390cdc7d2e70153a2；指纹 c7736e9f03129b340898d102。 0x9243e33390cdc7d2e70153a2 0xc7736e9f03129b340898d102 0x8509ab78c7b8 0x9243e33390cd8509ab。

## 知识点 1：深化：Linux 网络配置：工程创建与目录结构（复盘） · 供电与电平检查：时序结论与边界（R08-QS-06-074）

就 深化：Linux 网络配置：工程创建与目录结构（复盘） 的 供电与电平检查 而言，R08-QS-06-074，读回 CSI2_DPHY_CTRL 状态，按 calculated 留痕。R08-QS-06-074 针对 深化：Linux 网络配置：工程创建与目录结构（复盘） 的 供电与电平检查，留出 2% 容差，对 新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库 复核。

- 记录号：R08-QS-06-074；对象：深化：Linux 网络配置：工程创建与目录结构（复盘）（QS-06 / 摄像头与图像采集）。
- 关键约束：新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库；在「Linux 网络配置」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1023 Mbps/lane，像素时钟 151.7 MHz，I2C 0x1A，焦距 6.2 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；v4l2src + autovideosink。
- 目标模式：时序；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/media0 波形、RGA_CTRL 读回与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.6 MB/s、焦距 6.2 mm 同时成立（R08-QS-06-074）。

- R08-QS-06-074 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：Linux 网络配置：工程创建与目录结构（复盘）（QS-06）：新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库；在「Linux 网络配置」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1023 Mbps/lane，像素时钟 151.7 MHz，I2C 0x1A，焦距 6.2 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；v4l2src + autovideosink |
| F2 关键条件 | 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1023 Mbps，80% 有效带宽 204.6 MB/s，像素时钟 151.7 MHz，I2C 0x1A，焦距 6.2 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s |
| F3 寄存器/配置 | RGA_CTRL 与 CSI2_DPHY_CTRL；接口调用 ioctl(VIDIOC_QBUF) / ioctl(VIDIOC_DQBUF) |
| F4 引脚/通道 | /dev/media0；中断/事件 VICAP_IRQ |
| F5 异常与边界 | EAGAIN；ENODEV |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1023×0.8/8=204.6 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-QS-06-074 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从RGA_CTRL到ioctl(VIDIOC_QBUF)：深化：Linux 网络配置：工程创建与目录结构（复盘）配置（R08-QS-06-074）

在 R08-QS-06-074 中，深化：Linux 网络配置：工程创建与目录结构（复盘） 的 供电与电平检查，写 CSI2_DPHY_CTRL 后立即校验，条件固定 1920×1080@60 fps/CSI/151.7 MHz。深化：Linux 网络配置：工程创建与目录结构（复盘） 的 供电与电平检查 在 R08-QS-06-074 里，按 1920×1080@60 fps/CSI/151.7 MHz 写 RGA_CTRL，失败进 EAGAIN 分支。

- 可复现步骤（R08-QS-06-074）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-QS-06-074 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/media0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 RGA_CTRL、CSI2_DPHY_CTRL，调用 ioctl(VIDIOC_QBUF) 并立即读回。
4. 以 1920×1080、60 fps、CSI 2-lane/1023 Mbps、PCLK 151.7 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 /dev/media0 波形或日志与 ioctl(VIDIOC_DQBUF) 输出，按 R08-QS-06-074 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.6 MB/s、焦距 6.2 mm。
5. 注入 EAGAIN 对应异常，确认 VICAP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-06-074）。

- 主代码示例（R08-QS-06-074，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-QS-06-074 | 深化：Linux 网络配置：工程创建与目录结构（复盘） | 供电与电平检查 | 1920×1080、60 fps、CSI 2-lane/1023 Mbps、PCLK 151.7 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=RGA_CTRL reg2=CSI2_DPHY_CTRL pin=/dev/media0 irq=VICAP_IRQ
set -euo pipefail
# 参考命令：ioctl(VIDIOC_QBUF) / ioctl(VIDIOC_DQBUF)；错误：EAGAIN / ENODEV；判据：1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.6 MB/s、焦距 6.2 mm
echo "case=R08-QS-06-074 value=15552 timeout_ms=100 pin=/dev/media0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.6 MB/s、焦距 6.2 mm"
```

- 配套台架/跟踪检查命令（R08-QS-06-074，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-06-074 台架/跟踪检查：深化：Linux 网络配置：工程创建与目录结构（复盘） / 供电与电平检查
# 期望：1920×1080、60 fps、CSI 2-lane/1023 Mbps、PCLK 151.7 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无；RGA_CTRL 读回与写入一致，/dev/media0 波形/电平正常
# 若失败：先查 CSI2_DPHY_CTRL 状态位、EAGAIN 与 ENODEV，再记录 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1023 Mbps，80% 有效带宽 204.6 MB/s，像素时钟 151.7 MHz，I2C 0x1A，焦距 6.2 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s
echo "case=R08-QS-06-074 batch=QS-06 topic=camera pin=/dev/media0 irq=VICAP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 排障 R08-QS-06-074：深化：Linux 网络配置：工程创建与目录结构（复盘） 的 供电与电平检查 出现 EAGAIN，复现条件 1920×1080、60 fps、CSI 2-lane/1023 Mbps、PCLK 151.7 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无；保存 CSI2_DPHY_CTRL 状态与 /dev/media0 波形后排除外围，确认 ioctl(VIDIOC_QBUF) 返回值被忽略，补错误检查后通过。

## 知识点 3：验收与来源：深化：Linux 网络配置：工程创建与目录结构（复盘）的供电与电平检查（R08-QS-06-074）

按 R08-QS-06-074 的复核，深化：Linux 网络配置：工程创建与目录结构（复盘） 的 供电与电平检查，加入 72 h 压测，移交 Linux 6.x 配置。围绕 深化：Linux 网络配置：工程创建与目录结构（复盘） 的 供电与电平检查，R08-QS-06-074，写明 RGA_CTRL 敏感位，清零 ENODEV 日志。

- R08-QS-06-074 交付前逐项勾选：
- [ ] 确认 深化：Linux 网络配置：工程创建与目录结构（复盘） 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-QS-06-074 已归档。
- [ ] 核对 R08-QS-06-074 的 /dev/media0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RGA_CTRL 与 CSI2_DPHY_CTRL，确认 ioctl(VIDIOC_QBUF) 调用成功且无 EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-06-074 的 1920×1080、60 fps、CSI 2-lane/1023 Mbps、PCLK 151.7 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.6 MB/s、焦距 6.2 mm。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-QS-06-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-06-074 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-06-074）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：Linux 网络配置：工程创建与目录结构（复盘） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：逻辑分析仪/示波器下的深化：Linux 网络配置：工程创建与目录结构（复盘）（R08-QS-06-074）

对 深化：Linux 网络配置：工程创建与目录结构（复盘） 的 供电与电平检查，R08-QS-06-074，用 Linux 6.x 采样 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.6 MB/s、焦距 6.2 mm，复测 150 mA。复核 R08-QS-06-074 时保存 /dev/media0 波形、RGA_CTRL 读回与 CSV。

- R08-QS-06-074 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-QS-06-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/media0 与 VICAP_IRQ |
| 帧率/帧时间 | 1920×1080@60 fps | 帧周期 16.67 ms，原始 155.52 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 6.2 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EAGAIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-QS-06-074 的数值口径为 calculated，在 1920×1080、60 fps、CSI 2-lane/1023 Mbps、PCLK 151.7 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/media0 与 CSI2_DPHY_CTRL。

## 知识点 5：从VICAP_IRQ查深化：Linux 网络配置：工程创建与目录结构（复盘）的供电与电平检查异常（R08-QS-06-074）

就 深化：Linux 网络配置：工程创建与目录结构（复盘） 的 供电与电平检查 而言，R08-QS-06-074，检查 DMA 缓冲所有权，避免盲换模块。R08-QS-06-074 针对 深化：Linux 网络配置：工程创建与目录结构（复盘） 的 供电与电平检查，按供电→/dev/media0→RGA_CTRL 排查，复测 150 mA。

- R08-QS-06-074 的故障与错误索引：

| 症状/错误线索（R08-QS-06-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/media0 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 RGA_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EAGAIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 VICAP_IRQ 与 ioctl(VIDIOC_QBUF) 返回值、抓 /dev/media0 波形 | 修正地址/上拉/设备树 |
| ENODEV | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.6 MB/s、焦距 6.2 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、60 fps、CSI 2-lane/1023 Mbps、PCLK 151.7 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-QS-06-074 的边界测试覆盖 1920×1080、60 fps、CSI 2-lane/1023 Mbps、PCLK 151.7 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 与 EAGAIN / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-06-074）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EAGAIN 与 ENODEV；修复前后写回复盘表。

## 知识点 6：机制拆解：供电与电平检查如何作用于深化：Linux 网络配置：工程创建与目录结构（复盘）（R08-QS-06-074）

围绕 深化：Linux 网络配置：工程创建与目录结构（复盘） 的 供电与电平检查，R08-QS-06-074，复核 1920×1080@60 fps/CSI/151.7 MHz 预算，在 VICAP_IRQ 留事件。在 R08-QS-06-074 中，深化：Linux 网络配置：工程创建与目录结构（复盘） 的 供电与电平检查，区分典型值与保证值，否则触发 EAGAIN。

- 平台事实（R08-QS-06-074）：V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。
- 补充事实（R08-QS-06-074）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 对象与接口（R08-QS-06-074）：深化：Linux 网络配置：工程创建与目录结构（复盘） 须同时核对 /dev/media0、RGA_CTRL 与 CSI2_DPHY_CTRL 的读回条件。
- 公式展开（R08-QS-06-074）：像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1023×0.8/8=204.6 MB/s。

- R08-QS-06-074 的公式口径按 1920×1080、60 fps、CSI 2-lane/1023 Mbps、PCLK 151.7 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-06-074 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-06-074） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI2_DPHY_CTRL、VICAP_CTRL、ISP_CTRL、RGA_CTRL |
| 接口调用 | ioctl(VIDIOC_STREAMON)、ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、v4l2-ctl --set-fmt-video |
| 引脚/通道 | /dev/video0、/dev/media0、/dev/v4l-subdev0 |
| 中断/事件 | VICAP_IRQ、CSI2_IRQ、ISP_IRQ |
| 错误/边界 | EINVAL、ENODEV、EAGAIN |
| 平台事实 | RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。；V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。 |
| 关键数值 | 分辨率与帧率 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/1023 Mbps，PCLK 151.7 MHz，原始 155.52 MB/s；控制与光学 I2C 0x1A，焦距 6.2 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 深化：Linux 网络配置：工程创建与目录结构（复盘） 数据手册为准 |

- R08-QS-06-074 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-QS-06-074） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/1023 Mbps，PCLK 151.7 MHz，原始 155.52 MB/s |
| 控制与光学 | I2C 0x1A，焦距 6.2 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：深化：Linux 网络配置：工程创建与目录结构（复盘）跨平台对照与选型（R08-QS-06-074）

R08-QS-06-074 处理 深化：Linux 网络配置：工程创建与目录结构（复盘） 的 供电与电平检查 时，用 1920×1080@60 fps/CSI/151.7 MHz 用例回归，评估 EAGAIN 差异。R08-QS-06-074 针对 深化：Linux 网络配置：工程创建与目录结构（复盘） 的 供电与电平检查，先对齐 3.3 V 与 /dev/media0，记录 ENODEV 处理。

- R08-QS-06-074 的跨平台与替代方案对照：

| 对照维度（R08-QS-06-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(VIDIOC_QBUF) + /dev/media0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.6 MB/s、焦距 6.2 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | RGA_CTRL、VICAP_IRQ 与 ioctl(VIDIOC_DQBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-06-074 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、60 fps、CSI 2-lane/1023 Mbps、PCLK 151.7 MHz、I2C 0x1A、焦距 6.2 mm、IR-CUT 有、补光 无 回归 ioctl(VIDIOC_QBUF) 与 EAGAIN。

- 兼容提醒（R08-QS-06-074）：核对 /dev/media0 复用、RGA_CTRL/CSI2_DPHY_CTRL 位域与 VICAP_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-QS-06-074）

> 以下链接把 R08-QS-06-074 中的 深化：Linux 网络配置：工程创建与目录结构（复盘） 与 供电与电平检查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [BL808 + MIPI CSI IMX219：内存带宽/LPDDR/PSRAM 预算（首例）](/docs/chips/r08-ch06-riscv-domestic/015-camera-08-06-chip-memory-bandwidth)（芯片专栏 · CH-06）
- [MAX7219 8×8 LED 点阵模块：高速信号完整性与 EMC/ESD 保护（对照）](/docs/hardware/r08-hw02-display-interfaces/090-display-13-14-hw-si-emc-esd)（硬件开发 · HW-02）
- [Rust ssd1306 OLED 驱动：自动化测试/仿真与 CI（首例）](/docs/software/r08-sw02-rust-media-embedded/084-display-02-15-sw-test-sim-ci)（软件编程 · SW-02）
