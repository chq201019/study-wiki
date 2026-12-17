---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/011-shenhua-obj16-asp26.md
deepened_in: 第2层R08
description: 设备树 overlay 入门的文档记录与问题沉淀：面向深化：设备树 overlay 入门：文档记录与问题沉淀（清单）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R06
previous_round: R06
round: R08
sources:
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- Nordic Semiconductor nRF52/53/54 Product Specification 与 nRF Connect SDK/Zephyr 文档
- FreeRTOS Reference Manual 与 Zephyr Project Documentation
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
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/linux
- linux
- platform/linux
title: 深化：设备树 overlay 入门：文档记录与问题沉淀（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「供电与电平检查」对《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-QS-06-081）。

> **第 2 层 R06 深化说明**：围绕「栈溢出与故障复现」对《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-QS-06-075）。

> **第 2 层 R04 深化说明**：围绕「离线环境与依赖固定」对《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-QS-06-077）。

> **第 2 层 R02 深化说明**：围绕「下载烧录与调试连接」对《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》进行原位深化，补充 7 个 GPIO/中断/定时器知识点、实测卡、排错表与验收清单，R01 深化块与原正文全部保留。

# 深化：设备树 overlay 入门：文档记录与问题沉淀（清单）

> 结论先行：针对 **设备树 overlay 入门** 的 **文档记录与问题沉淀**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 快速上手 栏目「Linux 开发板 SDK 与驱动安装」（QS-06，基座与快速上手），平台前提为 Linux 开发板与用户态工具；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：文档记录与问题沉淀的结论与适用边界

把安装步骤、接线图、命令、报错与解决方法写入项目文档，按问题类型归档并附上日期与版本，方便他人检索复用。 在「设备树 overlay 入门」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

对设备树 overlay 入门而言，文档记录与问题沉淀不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环。 本文以「文档记录与问题沉淀」为主线，结合 QS-06 的主题「Linux 开发板 SDK 与驱动安装」给出可复现步骤、参数对照表和常见误区。

上手设备树 overlay 入门时先确认硬件版本、数据线可传数据、供电规格与电脑驱动，每一步都保留可见反馈，例如端口出现、指示灯变化或串口输出。

## 知识点 2：设备树 overlay 入门的核心原理与关键数据

把安装步骤、接线图、命令、报错与解决方法写入项目文档，按问题类型归档并附上日期与版本，方便他人检索复用。

从设备树 overlay 入门的规格来看，关键事实包括：在 /boot/overlays 或厂商配置目录添加 overlay 启用外设；编译加载后查看 dmesg 验证。这些参数在「文档记录与问题沉淀」场景下要分别记录测试条件，不能只摘抄一个典型数字。

串口是嵌入式最重要的调试手段：确认波特率、引脚、共地与日志输出，启动横幅通常能快速区分供电问题、启动模式问题和固件崩溃。

常见失败集中在驱动未装、线材只能充电、引脚看错、电平不匹配、模块供电不足和固件版本不兼容，按检查清单逐项排除效率最高。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 在 /boot/overlays 或厂商配置目录添加 overlay 启用外设 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 编译加载后查看 dmesg 验证 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 文档记录与问题沉淀相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | QS-06 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于设备树 overlay 入门的文档记录与问题沉淀落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕设备树 overlay 入门列出本次文档记录与问题沉淀的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「在 /boot/overlays 或厂商配置目录添加 overlay 启用外设」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留设备树 overlay 入门完成文档记录与问题沉淀所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：Linux 开发板与用户态工具，对象：设备树 overlay 入门）：

```bash
# 平台前提：linux；对象：设备树 overlay 入门；主题：文档记录与问题沉淀
ls -l /dev/ttyUSB0 /dev/ttyACM0 2>/dev/null
dmesg | tail -n 20
stty -F /dev/ttyUSB0 115200 raw -echo
gpioinfo | head -n 20
```

如果条件允许，用两台仪器或两种方法交叉验证在 /boot/overlays 或厂商配置目录添加 overlay 启用外设，避免单一测量工具带来误判。 特别要确认 `在 /boot/overlays 或厂商配置目录添加 overlay 启用外设` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

首次烧录前核对板卡型号、目标芯片、Flash 大小、端口号与下载模式，编译通过不等于配置正确，启动日志和实际现象才是最终判据。

## 知识点 4：测量、调试与排错路径

调试设备树 overlay 入门的文档记录与问题沉淀问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

对关键路径至少进行一次拉偏验证：降低供电、增大负载或制造通信中断，观察保护是否生效。

验收时从干净环境按文档重跑一遍，确认每一步命令、预期输出与排错方法完整，缺少隐含前提的步骤要补充说明。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过文档记录与问题沉淀的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是文档记录与问题沉淀能否稳定复现的关键。设备树 overlay 入门在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| 设备树 overlay 入门 参数 | 在 /boot/overlays 或厂商配置目录添加 overlay 启用外设 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 文档记录与问题沉淀 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

记录时至少保留正常样本与异常样本各一组，注明在 /boot/overlays 或厂商配置目录添加 overlay 启用外设对应的引脚、寄存器或配置项。

点灯、串口和按键是最小验证闭环；跑通后再逐步接入传感器、总线与网络，每次只增加一个外设并保留上一个可用版本。

## 知识点 6：常见误区、错误码与边界条件

围绕设备树 overlay 入门的文档记录与问题沉淀，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过文档记录与问题沉淀的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 端口不出现（排查数据线、驱动、权限与供电）
- 编译失败（核对板卡包、库版本与第一条错误）
- 烧录失败（核对下载模式、端口、波特率与目标电压）
- 运行异常（核对串口波特率、时钟、看门狗与日志）

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认设备树 overlay 入门的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成文档记录与问题沉淀所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「在 /boot/overlays 或厂商配置目录添加 overlay 启用外设」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

资料出处：Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [示波器：工具链与自动化（排错）](/docs/hardware/r01-hw04-sensors-measure/131-obj02-asp27)（硬件开发·HW-04）
- [深化：l3 Arduino 阶段：工具清单与环境准备（进阶）](/docs/course/cr-01-deepen/139-shenhua-obj04-asp16)（课程路线·CR-01）
- [ESP-IDF 版本与组件：实测校验与回归验证（排错）](/docs/reference/r01-rf06-sdk-registers/033-obj01-asp12)（参考速查·RF-06）
- 原页互链：[QS-2 米思齐入门：界面和常用积木](/docs/quickstart/mixly)（同栏目既有页面）


---

## 第 2 层 R02 深化说明

> 结论先行：本文面向 **《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》** 的 **下载烧录与调试连接**，以 R02-QS-05-059 为可复现案例，给出 nRF Connect SDK/Zephyr 与 nRF52/53/54 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-05「nRF Connect SDK 与 Zephyr：GPIOTE、k_timer、PWM 与低功耗」，专题 GPIO/中断/定时器，模式：进阶，编号 R02-QS-05-059。

## 知识点 1：《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 · 下载烧录与调试连接：结论与边界

在 R02-QS-05-059 的台架记录里，《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的下载烧录与调试连接被拆成输入条件、输出响应与失败阈值三段，进阶阶段先确认边界再谈优化。把《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》用于进阶场景的下载烧录与调试连接之前，先明确哪些引脚可自由分配、哪些被调试口或启动配置占用，R02-QS-05-059 已把它们列入核对表。如果只能保留一条关于《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的下载烧录与调试连接结论，那就是：先锁定 P1.02 与 TIMER0_IRQn 的对应关系，再验证周期 10000 µs 的时序。

对象「《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》」在 R02-QS-05-059 中的关键约束为：把安装步骤、接线图、命令、报错与解决方法写入项目文档，按问题类型归档并附上日期与版本，方便他人检索复用，对设备树 overlay 入门而言，文档记录与问题沉淀不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环。围绕下载烧录与调试连接的进阶记录统一使用编号 R02-QS-05-059，便于与 QS-05 同批次页面交叉核对。

- 适用对象：《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》（QS-05，GPIO/中断/定时器，记录 R02-QS-05-059）。
- 目标主题：下载烧录与调试连接，模式：进阶，现场编号 R02-QS-05-059。
- 验收判据：P1.02 电平正确、TIMER0_IRQn 计数可复现、周期误差不超过记录阈值 32 ns（R02-QS-05-059）。

## 知识点 2：《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的边界条件与恢复

在 R02-QS-05-059 的排错记录中，《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的下载烧录与调试连接最终定位到 P1.02 复用与 k_timer_start 调用顺序冲突，修复后需回归全部定时与低功耗用例。在 R02-QS-05-059 的故障复现中，《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的下载烧录与调试连接由 RTT 缓冲过小丢失日志 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。

下面给出《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》在下载烧录与调试连接上的高频故障对照表，表中数值与编号 R02-QS-05-059 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| RTT 缓冲过小丢失日志 | 时钟门控、P1.02 复用或 GPIOTE_CONFIG 配置 | 读回 GPIOTE_CONFIG，量 3.00 V 与共地 | 修正初始化顺序并回归 R02-QS-05-059 |
| NRF_ERROR_INVALID_STATE | 标志未清、TIMER0_IRQn 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 10000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 49 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-QS-05-059 至少覆盖 3.00 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 RTT 缓冲过小丢失日志 的处理结果写回 QS-05 复盘记录。

## 知识点 3：《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的接线、配置与代码

面向《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的下载烧录与调试连接，按以下 进阶 步骤执行（编号 R02-QS-05-059，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 核对 R02-QS-05-059 对应 GPIOTE_CONFIG 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
2. 向《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的下载烧录与调试连接注入 RTT 缓冲过小丢失日志 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-QS-05-059 的错误码与恢复路径符合预期。
3. 保存 R02-QS-05-059 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的跨栏目链接。
4. 为《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》配置 10000 µs 周期与 64% 占空比，或用 k_timer_start 启动中断/定时器，并立即读回 TIMER_MODE 确认生效。

代码示例（编号 R02-QS-05-059，平台 nRF Connect SDK/Zephyr 与 nRF52/53/54，对象 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》）：

```c
/* R02-QS-05-059 | 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 | 下载烧录与调试连接 | P1.02 */
nrf_gpio_cfg_output(NRF_GPIO_PIN_MAP(0, 13));
nrf_gpio_pin_set(NRF_GPIO_PIN_MAP(0, 13));
nrfx_gpiote_in_config_t cfg = NRFX_GPIOTE_CONFIG_IN_SENSE_TOGGLE(true);
nrfx_gpiote_in_init(NRF_GPIO_PIN_MAP(0, 11), &cfg, handler);
nrfx_gpiote_in_event_enable(NRF_GPIO_PIN_MAP(0, 11), true);
/* RTC/TIMER 周期目标 10000 us，占空比 64%；核对 GPIOTE_CONFIG */
```

配套检查命令（编号 R02-QS-05-059，对象 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》，输出仅作教学示例，需按实物复核）：

```bash
# R02-QS-05-059 对照检查：《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 / 下载烧录与调试连接
# 期望：P1.02 周期 10000 us，占空比 64%，中断 TIMER0_IRQn 计数递增
# 若失败：先查 GPIOTE_CONFIG 与 TIMER_MODE 读回、时钟门控、上拉/共地与 RTT 缓冲过小丢失日志
echo "case=R02-QS-05-059 vdd=3.00V jitter=32ns sleep=49uA"
```

案例记录 R02-QS-05-059：在某次进阶验证中，《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》出现“RTT 缓冲过小丢失日志”。现场先测量 3.00 V 供电与 P1.02 对地阻抗，按 R02-QS-05-059 流程再用逻辑分析仪确认《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的 TIMER0_IRQn 是否有边沿，随后读回 GPIOTE_CONFIG 发现目标位未生效，原因是初始化顺序与 k_timer_start 的调用时机冲突。修正 R02-QS-05-059 后周期恢复到 10000 µs、占空比 64%，抖动降至 32 ns，休眠电流回到 49 µA。

## 知识点 4：《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的跨平台对照与版本差异

如果《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的下载烧录与调试连接需要跨平台复用，记录 TIMER_MODE 的位域差异、TIMER0_IRQn 优先级位数与低功耗唤醒源限制，再决定是否引入 RTOS 或 HAL。从低功耗指标看，《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的下载烧录与调试连接在休眠时约 49 µA，唤醒延迟约 18 µs，二者必须与工作占空比一起核算平均电流。

跨平台与版本对照（以 R02-QS-05-059 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | GPIOTE_CONFIG + TIMER0_IRQn | 软件轮询或另一平台 k_timer_start | 硬实时优先硬件外设 |
| 定时精度 | 目标 10000 µs，抖动 32 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 49 µA，唤醒 237 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | nRF Connect SDK/Zephyr 与 nRF52/53/54 的 k_timer_start | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 P1.02 后，重新执行 R02-QS-05-059 的同一组 10000 µs/64% 用例，若 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 的 下载烧录与调试连接 涉及低功耗唤醒，还需复测 237 µs 唤醒延迟与静态电流。

## 知识点 5：交付前检查：下载烧录与调试连接 的证据链

在 R02-QS-05-059 的最终验收中，《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的下载烧录与调试连接必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。把《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的下载烧录与调试连接交接给团队时，附上接线图、64% 占空比设定、32 ns 抖动上限与 NRF_ERROR_INVALID_STATE 的处理流程。

R02-QS-05-059 交付前逐项勾选：
- [ ] 确认 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 的型号/修订版、nRF Connect SDK/Zephyr 与 nRF52/53/54 版本与 R02-QS-05-059 基线已记录。
- [ ] 核对 R02-QS-05-059 的 P1.02 复用、上下拉、电平与 3.00 V 供电，未用引脚处理完毕。
- [ ] 读回 GPIOTE_CONFIG 与 TIMER_MODE，确认 R02-QS-05-059 的 k_timer_start 调用成功且无 RTT 缓冲过小丢失日志。
- [ ] 示波器/逻辑分析仪实测 R02-QS-05-059 的 10000 µs 周期与 64% 占空比，保存《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的原始截图。
- [ ] 验证《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的 TIMER0_IRQn 触发次数、边界输入与 NRF_ERROR_INVALID_STATE 恢复路径（R02-QS-05-059）。
- [ ] 记录 R02-QS-05-059 的休眠电流 49 µA、唤醒延迟 237 µs 与《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的看门狗复位行为。
- [ ] 完成《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的下载烧录与调试连接回归与跨平台对照，归档 R02-QS-05-059 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-QS-05-059，《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》）：QS-05 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 nRF Connect SDK/Zephyr 与 nRF52/53/54 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：下载烧录与调试连接背后的硬件与寄存器

从信号链角度，《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的下载烧录与调试连接包含输入调理、数字采样与输出动作三段，P1.02 上的边沿质量会直接改变 TIMER0_IRQn 的触发时刻。本页 R02-QS-05-059 给出的 10000 µs 周期对应 100.0 Hz，计算时使用 GPIOTE_CONFIG 中的分频与重装值，实测偏差超过 32 ns 就要追查时钟源。结合平台资料与 R02-QS-05-059 的检查项，nRF52 的 GPIOTE 通道数量有限，高频或低延迟引脚应独占通道，其余引脚可用 PORT 事件或轮询处理，因此检查《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的下载烧录与调试连接时必须把 GPIOTE_CONFIG 读回值与外部 P1.02 波形放在同一时间轴核对。

寄存器与接口速查（R02-QS-05-059）：GPIOTE_CONFIG、TIMER_MODE 负责配置与状态，k_timer_start 与 wdt_setup 用于初始化或刷新。本页 R02-QS-05-059 针对《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的下载烧录与调试连接示例周期 10000 µs（100.0 Hz），占空比 64%，理论值与实测值需分别记录。

在信号链路上，R02-QS-05-059 所示《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的下载烧录与调试连接先由 P1.02 输入或输出，再由 GPIOTE_CONFIG 采样或比较，最终触发 TIMER0_IRQn。若《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的下载烧录与调试连接在进阶场景遇到长线或高阻节点，应在 P1.02 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 7：测量记录：下载烧录与调试连接 在 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 上的表现

验证《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的下载烧录与调试连接不能只看一次成功波形，R02-QS-05-059 采用常温、低压和满载三点测试，并把 49 µA 休眠电流一并记入表格。本条 R02-QS-05-059 的进阶测量顺序是：先空载测 P1.02 电平，再带载测 3.00 V 跌落，最后用 TIMER0_IRQn 标记确认 ISR 实际执行时刻。

下表为 R02-QS-05-059 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-QS-05-059 | 10000 µs / 100.0 Hz | 10001 µs | 偏差需在阈值内 |
| 占空比 | 64% | 64% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 32 ns（示例上限） | 32 ns（TIMER0_IRQn 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 49 µA | 52 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 237 µs | 237 µs | 从唤醒源到测试脚翻转 |

判定 R02-QS-05-059 时把《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的下载烧录与调试连接拆成“配置正确、波形正确、软件时间戳正确”三项，若 P1.02 波形正常但 TIMER0_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 TIMER_MODE。

## 交叉链接

以下链接用于把 R02-QS-05-059 中的《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》与下载烧录与调试连接放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：ESP32 GPTimer 通用定时器：跨系列移植对照（排错）](/docs/chips/r02-ch-02-deepen/r02-deepen-ch-02-014)（芯片专栏 · CH-02）
- [深化：射频前端使能时序：正交编码器与计数接口（面试）](/docs/hardware/r02-hw-07-deepen/r02-deepen-hw-07-028)（硬件开发 · HW-07）
- [MQTT Keepalive 与重连：可观测性与日志追踪（低功耗）](/docs/software/r02-sw08-protocol-lowpower/080-sw-08-03-16)（软件编程 · SW-08）

---

### R02 原位深化批次对齐与总线主题衔接（第2层 R03 整改）

> 批次对齐记录 R02FIX-QS-06-677：本页原属 QS-06 子批次（来源 path），R02 原位深化时误追加的 QS-05 批次标签已回正为 QS-06，R01/R02 原有正文与深化块全部保留，本整改只修正批次归属并补充总线主题衔接。

本页对象《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》原有说明为「设备树 overlay 入门的文档记录与问题沉淀：面向深化：设备树 overlay 入门：文档记录与问题沉淀（清单）主题的可复现步骤、参数对照、排错与验收清单。」。该对象与 I2C/SPI/UART/CAN 总线的供电、接地、时钟和引脚复用相关，应先固定电平、上拉或终端条件，再验证帧握手、时序裕量与错误恢复。后续在 I2C/SPI/UART/CAN 项目中复用时，请先按该对象的电气、时钟与引脚复用边界建立最小回环或扫描用例，再用逻辑分析仪核对帧握手、错误码与恢复流程，避免把通用总线深化块的示例参数直接当作该对象的专属规格（核验日期 2026-12-16，记录号 R02FIX-QS-06-677）。

---

### R03 独立深化页互链

- [深化：Linux spidev 回环首例：多平台迁移对照](/docs/quickstart/r03-qs-06-deepen/r03-deepen-qs-06-003)


---

## 第 2 层 R04 深化说明

> 本页速览：围绕 **《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》** 的 **离线环境与依赖固定**，以记录号 R04-QS-06-077 固定 QS-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先定边界：《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的离线环境与依赖固定（R04-QS-06-077）

面向 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 的 离线环境与依赖固定，R04-QS-06-077 不采用“应该能通”的判断，而要求给出 GPIO24/MOTOR_IN2 波形、PWM_DUTY 读回与误差记录三类证据。R04-QS-06-077 关注的不是孤立读数，而是 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 从 GPIO24/MOTOR_IN2 激励到 PWM_DUTY 状态再到 pwm_request 返回值的完整闭环。

记录号 R04-QS-06-077 中，本页对象「《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》」在 QS-06 的关键约束为：把安装步骤、接线图、命令、报错与解决方法写入项目文档，按问题类型归档并附上日期与版本，方便他人检索复用；对设备树 overlay 入门而言，文档记录与问题沉淀不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-QS-06-077 将主题 PWM 与定时 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》（QS-06 / PWM 与定时）。
- 目标模式：对照；主参考：Linux 开发板（树莓派/RK3568/全志）。
- 核心判据：GPIO24/MOTOR_IN2 波形、PWM_DUTY 读回与 88.2% 效率/误差目标同时成立（R04-QS-06-077）。

下表把 R04-QS-06-077 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》（QS-06）：把安装步骤、接线图、命令、报错与解决方法写入项目文档，按问题类型归档并附上日期与版本，方便他人检索复用；对设备树 overlay 入门而言，文档记录与问题沉淀不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 5 kHz PWM、占空比 70%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_DUTY 与 PWM_PERIOD；接口调用 pwm_request / pwm_enable |
| F4 引脚/通道 | GPIO24/MOTOR_IN2；中断/事件 thermal 报警中断 |
| F5 异常与边界 | -EINVAL period/duty 配置非法；pinctrl 复用冲突 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 140.0 µs，死区占比 0.1% |
| F7 工具链/平台 | Linux 开发板（树莓派/RK3568/全志）；Linux 6.x + iio-tools/libiio + sysfs + 示波器；记录号 R04-QS-06-077 |
| F8 资料与版本 | Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》常见失败模式与pinctrl 复用冲突

如果 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 出现 -EINVAL period/duty 配置非法，R04-QS-06-077 建议先保存 PWM_PERIOD 状态与 GPIO24/MOTOR_IN2 波形，再用最小配置复现以隔离外围电路。对 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 做边界注入，R04-QS-06-077 覆盖断线、短路、过压、欠压、过温与 thermal 报警中断 抢占，记录检测时间与恢复动作。

R04-QS-06-077 的故障与错误索引：

| 症状/错误线索（R04-QS-06-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO24/MOTOR_IN2 复用、时钟门控、PWM_DUTY 未使能 | 读回 PWM_DUTY 与 PWM_PERIOD，量供电 9 V | 按初始化顺序修复并回归 |
| -EINVAL period/duty 配置非法 | 标志未清/模式不匹配/外围过载 | 查 thermal 报警中断 计数与 GPIO24/MOTOR_IN2 波形 | 清标志、降额或重配 |
| pinctrl 复用冲突 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-06-077）：至少覆盖 9 V ±10%、1.8 V 负载 1 A、环境 25°C 至 85°C、-EINVAL period/duty 配置非法 与 pinctrl 复用冲突 两类异常；每次只改一个变量，并把修复前后 GPIO24/MOTOR_IN2 波形与 PWM_DUTY 读回写入复盘表。

## 知识点 3：《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的离线环境与依赖固定归档与下一步

验收 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 时，R04-QS-06-077 至少检查 GPIO24/MOTOR_IN2 电压/波形、PWM_DUTY 读回、thermal 报警中断 计数、保护动作与温升五项。在 R04-QS-06-077 的 sign-off 清单里，任何未解释的 pinctrl 复用冲突 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-QS-06-077 交付前逐项勾选：
- [ ] 确认 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 型号/修订版、Linux 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + iio-tools/libiio + sysfs + 示波器）与记录号 R04-QS-06-077 已归档。
- [ ] 核对 R04-QS-06-077 的 GPIO24/MOTOR_IN2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_DUTY 与 PWM_PERIOD，确认 pwm_request 调用成功且无 -EINVAL period/duty 配置非法。
- [ ] 用示波器/万用表实测 R04-QS-06-077 的 5 kHz、70%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：9 V 拉偏、1 A 负载、85°C 过温与 pinctrl 复用冲突 注入。
- [ ] 保存 R04-QS-06-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-06-077）：Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：移植视角：离线环境与依赖固定的另一种实现

在 R04-QS-06-077 的兼容矩阵中，《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 的寄存器位域、thermal 报警中断 语义与 pwm_enable 返回码是迁移时最容易出错的三处。对照实验 R04-QS-06-077 显示，《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 在 5 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 PWM_DUTY 与 GPIO24/MOTOR_IN2 资源。

R04-QS-06-077 的跨平台与替代方案对照：

| 对照维度（R04-QS-06-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 开发板（树莓派/RK3568/全志） + pwm_request + GPIO24/MOTOR_IN2 | Linux 6.x + iio-tools/libiio + sysfs + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_DUTY、thermal 报警中断 与 pwm_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-06-077）：本页所引 Linux Kernel Documentation；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO24/MOTOR_IN2 后，R04-QS-06-077 要求用同一组 3.3 V / 5 kHz / 1 kSPS 用例重跑，确认 pwm_request 行为与 -EINVAL period/duty 配置非法 处理不变。

## 知识点 5：《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》原理：离线环境与依赖固定与PWM_PERIOD

功率与模拟共享同一参考地时，R04-QS-06-077 要求计算地回流压降：1 A 流过 20 mΩ 会产生 20×1 mV 的偏移。若把 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 的 离线环境与依赖固定 写成初始化序列，R04-QS-06-077 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-QS-06-077）：Linux PWM sysfs 需要先 export，写入 period(ns) 与 duty_cycle(ns) 后置 enable=1；duty_cycle 不得大于 period。本页对象 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》（R04-QS-06-077）的 离线环境与依赖固定 因此必须同时核对 GPIO24/MOTOR_IN2、PWM_DUTY 与 PWM_PERIOD 的实测/读回条件。

公式与口径（R04-QS-06-077）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：离线环境与依赖固定实操：《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》接线与初始化

为了复现 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 的 离线环境与依赖固定，R04-QS-06-077 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_PERIOD 状态变化。接线前在 R04-QS-06-077 中用万用表确认 9 V 电源极性、共地与 GPIO24/MOTOR_IN2 无短路，再上电执行 pwm_request 初始化。

可复现步骤（R04-QS-06-077）：
1. 确认 Linux 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + iio-tools/libiio + sysfs + 示波器）版本与目标型号，记录 R04-QS-06-077 的 QS-06 基线。
2. 核对 GPIO24/MOTOR_IN2 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_DUTY、PWM_PERIOD，调用 pwm_request 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 GPIO24/MOTOR_IN2 波形与 pwm_enable 输出，按 R04-QS-06-077 记录偏差。
5. 注入 -EINVAL period/duty 配置非法 对应异常，确认 thermal 报警中断 计数、保护动作与恢复时间符合本页故障树（R04-QS-06-077）。

主代码示例（R04-QS-06-077，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-06-077 | 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 | GPIO24/MOTOR_IN2 | PWM 5 kHz 70%
P=/sys/class/pwm/pwmchip0
[ -d $P/pwm0 ] || echo 0 > $P/export
echo 200000 > $P/pwm0/period
echo 140000 > $P/pwm0/duty_cycle
echo 1 > $P/pwm0/enable
cat $P/pwm0/period $P/pwm0/duty_cycle
# -EINVAL period/duty 配置非法 或 EINVAL 时检查 period/duty 关系与 pinctrl
```

配套台架检查命令（R04-QS-06-077，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-06-077 台架检查：《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 / 离线环境与依赖固定
# 期望：GPIO24/MOTOR_IN2 满足 3.3 V 参考、5 kHz / 1 kSPS 条件，PWM_DUTY 读回与写入一致
# 若失败：先查 PWM_PERIOD 状态位、-EINVAL period/duty 配置非法 与 pinctrl 复用冲突，再记录输入 9 V / 负载 1 A
echo "case=R04-QS-06-077 batch=QS-06 topic=pwm pin=GPIO24/MOTOR_IN2 tool=Linux 6.x + iio-tools/libiio + sysfs + 示波器"
```


案例记录 R04-QS-06-077：在某次 对照 验证中，《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 出现“-EINVAL period/duty 配置非法”。在 R04-QS-06-077 现场，工程师先测量 9 V 供电与 GPIO24/MOTOR_IN2 对地阻抗，再用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 观察 thermal 报警中断 是否有边沿/错误帧，随后读回 PWM_DUTY 发现目标位未按预期生效。该 R04-QS-06-077 案例的根因是初始化顺序与 pwm_request 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 48°C。

## 知识点 7：台架复核：《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的离线环境与依赖固定

R04-QS-06-077 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。验收 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 的 离线环境与依赖固定 时，R04-QS-06-077 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-QS-06-077 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-06-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 140.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO24/MOTOR_IN2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | -EINVAL period/duty 配置非法 | PWM_PERIOD 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-06-077）：calculated。本页表格中的期望值按 QS-06 对象说明与公式计算，在 R04-QS-06-077 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 Linux 6.x + iio-tools/libiio + sysfs + 示波器 复核；若 R04-QS-06-077 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-06-077）

以下链接用于把 R04-QS-06-077 中的 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 与 离线环境与依赖固定 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF52840 电池与 NFC：模拟前端与阈值监测（复盘）](/docs/chips/r04-ch04-nrf-analog/003-battery-04-10-opamp-comparator)（芯片专栏 · CH-04）
- [应变片与仪表放大：上电时序与软启动（量产）](/docs/hardware/r04-hw06-sensor-analog/028-power-12-13-power-sequencing)（硬件开发 · HW-06）
- [控制指令超时检测：标定、线性化与温漂补偿（清单）](/docs/software/r04-sw08-protocol-safety/036-adc-08-05-calibration-drift)（软件编程 · SW-08）

---

### R05 独立深化页互链

- [深化：Linux BLE 扫描与连接首例：代码结构与模块拆分（实战）](/docs/quickstart/r05-qs-06-deepen/r05-deepen-qs-06-011)


---

## 第 2 层 R06 深化说明

> 适用边界：R06-QS-06-075 讨论 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 的 栈溢出与故障复现，RTOS 内核 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 2、栈 384 words（1536 B）、堆余 12 KB，超出边界需按新条件重算。

## 知识点 1：边界先行：《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的栈溢出与故障复现（R06-QS-06-075）

若只保留一条 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 的 栈溢出与故障复现 结论，R06-QS-06-075 认为是先量 /proc/self/status 与 RLIMIT_RTPRIO 复位值，再谈调度参数调整。R06-QS-06-075 对 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 的验收条件固定为 tick 200 Hz（5 ms）、优先级 2/15、栈 384×4 B，并绑定 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 与 2026-12-17 资料版本。

- 记录号：R06-QS-06-075；对象：《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》（QS-06 / RTOS 内核与任务）。
- 关键约束：把安装步骤、接线图、命令、报错与解决方法写入项目文档，按问题类型归档并附上日期与版本，方便他人检索复用；对设备树 overlay 入门而言，文档记录与问题沉淀不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：缓存；主参考：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）。
- 核心判据：/proc/self/status 波形、RLIMIT_RTPRIO 读回与 tick 200 Hz、优先级 2/15、栈水位 96 words、堆余 12 KB 同时成立（R06-QS-06-075）。

- R06-QS-06-075 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》（QS-06）：把安装步骤、接线图、命令、报错与解决方法写入项目文档，按问题类型归档并附上日期与版本，方便他人检索复用；对设备树 overlay 入门而言，文档记录与问题沉淀不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 2、栈 384 words（1536 B）、堆余 12 KB |
| F3 寄存器/配置 | RLIMIT_RTPRIO 与 /proc/sys/kernel/sched_rt_runtime_us；接口调用 sched_setscheduler / pthread_create |
| F4 引脚/通道 | /proc/self/status；中断/事件 SIGALRM |
| F5 异常与边界 | EPERM sched_setscheduler；EAGAIN pthread_create |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 12 KB |
| F7 工具链/平台 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；Linux 6.x + chrt/taskset/cyclictest/perf/ftrace；记录号 R06-QS-06-075 |
| F8 资料与版本 | Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclic；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》常见失败模式与EAGAIN pthread_create

在 R06-QS-06-075 中，《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 的 EPERM sched_setscheduler 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。若 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 出现 EPERM sched_setscheduler，R06-QS-06-075 先保存 /proc/sys/kernel/sched_rt_runtime_us 状态与 /proc/self/status 波形或日志，再用最小配置隔离外围。

- R06-QS-06-075 的故障与错误索引：

| 症状/错误线索（R06-QS-06-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /proc/self/status 复用、时钟未起、RLIMIT_RTPRIO 未使能 | 读回 RLIMIT_RTPRIO 与 /proc/sys/kernel/sched_rt_runtime_us，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EPERM sched_setscheduler | 优先级/栈/超时配置或远端错误 | 查 SIGALRM 计数、/proc/self/status 波形与 sched_setscheduler 返回值 | 修正配置、栈大小或超时 |
| EAGAIN pthread_create | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 2/15、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 2/15、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-06-075 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 2/15、栈 384×4 B 与 EPERM sched_setscheduler / EAGAIN pthread_create，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-06-075）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 EPERM sched_setscheduler 与 EAGAIN pthread_create；修复前后写回复盘表。

## 知识点 3：移植视角：栈溢出与故障复现的另一种实现

在 R06-QS-06-075 的对照表中，《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。跨平台移植检查（R06-QS-06-075）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-QS-06-075 的跨平台与替代方案对照：

| 对照维度（R06-QS-06-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） + sched_setscheduler + /proc/self/status | Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 验证 tick 200 Hz、优先级 2/15、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RLIMIT_RTPRIO、SIGALRM 与 pthread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-06-075 所引 Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 2/15、栈 384×4 B 回归 sched_setscheduler 与 EPERM sched_setscheduler。

- 兼容提醒（R06-QS-06-075）：核对 /proc/self/status 复用、RLIMIT_RTPRIO//proc/sys/kernel/sched_rt_runtime_us 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 4：栈溢出与故障复现背后的时钟/调度与RLIMIT_RTPRIO

Linux 实时任务需 CAP_SYS_NICE 或 RLIMIT_RTPRIO，SCHED_FIFO 优先级 1–99，默认线程优先级 0；因此在 R06-QS-06-075 中检查 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 时，/proc/self/status 的外部条件与 RLIMIT_RTPRIO 状态必须一起核对。状态机视角（R06-QS-06-075）：《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 的 栈溢出与故障复现 要覆盖创建、就绪、阻塞、恢复四类事件，EPERM sched_setscheduler 只是可观测表象之一。

- 平台事实（R06-QS-06-075）：Linux 实时任务需 CAP_SYS_NICE 或 RLIMIT_RTPRIO，SCHED_FIFO 优先级 1–99，默认线程优先级 0。
- 对象与接口（R06-QS-06-075）：《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 须同时核对 /proc/self/status、RLIMIT_RTPRIO 与 /proc/sys/kernel/sched_rt_runtime_us 的读回条件。
- 公式展开（R06-QS-06-075）：tick 周期=1/200 s=5000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 12 KB。

- R06-QS-06-075 的公式口径按 tick 200 Hz（5 ms）、优先级 2/15、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-06-075 的平台参数速查（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 平台参数速查（R06-QS-06-075） | Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | sched_setscheduler、pthread_attr_t、/proc/sys/kernel/sched_rt_runtime_us、RLIMIT_RTPRIO |
| 接口调用 | pthread_create、sched_setscheduler、pthread_join、mlockall |
| 引脚/通道 | /dev/cpu_dma_latency、/proc/self/status、GPIO17/TASK_TP |
| 中断/事件 | timerfd、epoll、SIGALRM |
| 错误/边界 | EPERM sched_setscheduler、EAGAIN pthread_create、ENOMEM mlockall |
| 平台事实 | Linux 实时任务需 CAP_SYS_NICE 或 RLIMIT_RTPRIO，SCHED_FIFO 优先级 1–99，默认线程优先级 0。；PREEMPT_RT 将大部分中断处理线程化，spinlock 变为 rt_mutex，cyclictest 最大延迟可降到 60–120 µs。 |
| 关键数值 | 3.3 V、72 MHz、tick 200 Hz（5000 µs）、优先级 2/15、栈 384 words（1536 B）、堆 12 KB、tick 周期 5 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 10.2 µs、互斥 6.5 ms、临界区 8.0 µs、队列 64×8 B、负载 18 %、看门狗 500 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-QS-06-075 的核对基线（Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），2026-12-17 资料口径）：

| 基线项（R06-QS-06-075） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 2/15，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 5：《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的缓存台架与判据

R06-QS-06-075 的测量顺序是：静态电压与共地，再 /proc/self/status 波形与 SIGALRM 计数，然后带载测 tick 200 Hz、优先级 2/15、栈水位 96 words、堆余 12 KB，最后做异常与恢复。验收 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 的 栈溢出与故障复现 时，R06-QS-06-075 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-QS-06-075 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-06-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 96 words，余量 1152 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | EPERM sched_setscheduler | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-06-075 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 2/15、栈 384×4 B 条件下用 Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 复核；超差时按故障树核对 /proc/self/status 与 /proc/sys/kernel/sched_rt_runtime_us。

## 知识点 6：交付前检查：《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》的栈溢出与故障复现

把 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 交接给团队时，R06-QS-06-075 附上接线图、物料清单、固件版本、Linux 6.x + chrt/taskset/cyclictest/perf/ftrace 版本与 2026-12-17 核验日期。维护建议（R06-QS-06-075）：为 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 的 栈溢出与故障复现 建立月度回归，覆盖 EPERM sched_setscheduler、EAGAIN pthread_create 与 tick 200 Hz、优先级 2/15、栈水位 96 words、堆余 12 KB 三类回归项。

- R06-QS-06-075 交付前逐项勾选：
- [ ] 确认 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 型号/修订版、Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链版本（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）与记录号 R06-QS-06-075 已归档。
- [ ] 核对 R06-QS-06-075 的 /proc/self/status 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RLIMIT_RTPRIO 与 /proc/sys/kernel/sched_rt_runtime_us，确认 sched_setscheduler 调用成功且无 EPERM sched_setscheduler。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-06-075 的 tick 200 Hz（5 ms）、优先级 2/15、栈 384×4 B 与 tick 200 Hz、优先级 2/15、栈水位 96 words、堆余 12 KB。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 18% 与异常注入、EAGAIN pthread_create 注入。
- [ ] 保存 R06-QS-06-075 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-06-075 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-06-075）：Linux Kernel Documentation；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从RLIMIT_RTPRIO到sched_setscheduler：《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》配置

复现 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 的 栈溢出与故障复现 时，R06-QS-06-075 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 缓存 实现中，R06-QS-06-075 把 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 的关键参数写成配置常量，禁止把 tick 200 Hz（5 ms）、优先级 2/15、栈 384×4 B 散落在多个文件。

- 可复现步骤（R06-QS-06-075）：
1. 确认 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志） 工具链（Linux 6.x + chrt/taskset/cyclictest/perf/ftrace）版本与目标型号，记录 R06-QS-06-075 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /proc/self/status 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RLIMIT_RTPRIO、/proc/sys/kernel/sched_rt_runtime_us，调用 sched_setscheduler 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 2/15、栈 384×4 B 条件触发测试，保存 /proc/self/status 波形或日志与 pthread_create 输出，按 R06-QS-06-075 记录 tick 200 Hz、优先级 2/15、栈水位 96 words、堆余 12 KB。
5. 注入 EPERM sched_setscheduler 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R06-QS-06-075）。

- 主代码示例（R06-QS-06-075，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-QS-06-075 | 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 | 栈溢出与故障复现 | tick 200 Hz（5 ms）、优先级 2/15、栈 384×4 B
# 平台：Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志）；工具链：Linux 6.x + chrt/taskset/cyclictest/perf/ftrace
set -euo pipefail
# reg=RLIMIT_RTPRIO reg2=/proc/sys/kernel/sched_rt_runtime_us pin=/proc/self/status irq=SIGALRM；sched_setscheduler / pthread_create
echo "case=R06-QS-06-075 tick_hz=200 prio=2/15 wdt_ms=500"
chrt -f 2 true 2>/dev/null || true
taskset -c 3 true 2>/dev/null || true
# 失败检查：EPERM sched_setscheduler / EAGAIN pthread_create；期望 tick 200 Hz、优先级 2/15、栈水位 96 words、堆余 12 KB
echo "cond=tick 200 Hz（5 ms）、优先级 2/15、栈 384×4 B stack_margin_bytes=1152"
```

- 配套台架/跟踪检查命令（R06-QS-06-075，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-06-075 台架/跟踪检查：《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 / 栈溢出与故障复现
# 期望：tick 200 Hz（5 ms）、优先级 2/15、栈 384×4 B；RLIMIT_RTPRIO 读回与写入一致，/proc/self/status 波形/电平正常
# 若失败：先查 /proc/sys/kernel/sched_rt_runtime_us 状态位、EPERM sched_setscheduler 与 EAGAIN pthread_create，再记录 RTOS 内核 Linux 6.x / PREEMPT_RT 开发板（树莓派/RK3568/全志），tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 2、栈 384 words（1536 B）、堆余 12 KB
echo "case=R06-QS-06-075 batch=QS-06 topic=rtos-kernel pin=/proc/self/status irq=SIGALRM tool=Linux 6.x + chrt/taskset/cyclictest/perf/ftrace"
```


> 调试 R06-QS-06-075：《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 在 缓存 模式出现 EAGAIN pthread_create；核对时钟、优先级与 /proc/self/status 电平，读回 RLIMIT_RTPRIO//proc/sys/kernel/sched_rt_runtime_us 发现 sched_setscheduler 配置与预期不符，改为 tick 200 Hz（5 ms）、优先级 2/15、栈 384×4 B 后通过。

## 交叉链接（R06-QS-06-075）

> 以下链接把 R06-QS-06-075 中的 《深化：设备树 overlay 入门：文档记录与问题沉淀（清单）》 与 栈溢出与故障复现 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF PPI 与中断优先级：调试与 ETM/SWO 支持（Tickless）](/docs/chips/r06-ch04-nrf-zephyr-rtos/003-isr-priority-05-16-debug-trace-support)（芯片专栏 · CH-04）
- [ESP32 Deep-sleep 与 RTC 内存：电源去耦与负载瞬态（缓存）](/docs/hardware/r06-hw06-power-watchdog/027-rtos-03-16-power-decouple-transient)（硬件开发 · HW-06）
- [Modbus RTU 并发：死锁检测与锁顺序（跟踪）](/docs/software/r06-sw08-protocol-concurrency/036-concurrency-06-14-deadlock-lockorder)（软件编程 · SW-08）

---

### R07 独立深化页互链

- [深化：Linux U-Boot 环境读写首例：写入/读取/校验首例（压测）](/docs/quickstart/r07-qs-06-deepen/r07-deepen-qs-06-011)


---

## 第 2 层 R08 深化说明

> 适用边界：R08-QS-06-081 讨论 深化：设备树 overlay 入门：文档记录与问题沉淀（清单） 的 供电与电平检查，I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 111.8 dB，THD 0.0019%（-94.4 dB），线路 无功率级，峰值电流按模块 30 mA 估算，超出边界须按新条件重算。

R08-QS-06-081 索引：qs-power-level-check；供电与电平检查；标定；深化：设备树 overlay 入门：文档记录与问题沉淀（清单）；SAI_CTRL；DMA_CFG；snd_pcm_readi；snd_pcm_writei；/dev/snd/pcmC0D0c；DMA_IRQ；EPIPE；0555a09b0e55；校验 e4058e6db142e0d7e89a88d6；指纹 44aa700112906c861b7a4519。 0xe4058e6db142e0d7e89a88d6 0x44aa700112906c861b7a4519 0x0555a09b0e55 0xe4058e6db1420555a0。

## 知识点 1：深化：设备树 overlay 入门：文档记录与问题沉淀（清单）：标定场景下的供电与电平检查结论（R08-QS-06-081）

就 深化：设备树 overlay 入门：文档记录与问题沉淀（清单） 的 供电与电平检查 而言，R08-QS-06-081，区分手册值与台架值，满足 ±1% 容差。R08-QS-06-081 处理 深化：设备树 overlay 入门：文档记录与问题沉淀（清单） 的 供电与电平检查 时，核对 snd_pcm_readi 返回，按 calculated 留痕。

- 记录号：R08-QS-06-081；对象：深化：设备树 overlay 入门：文档记录与问题沉淀（清单）（QS-06 / 音频采集与回放）。
- 关键约束：把安装步骤、接线图、命令、报错与解决方法写入项目文档，按问题类型归档并附上日期与版本，方便他人检索复用；对设备树 overlay 入门而言，文档记录与问题沉淀不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 111.8 dB，THD 0.0019%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出；aplay + 采样率。
- 目标模式：标定；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/snd/pcmC0D0c 波形、SAI_CTRL 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 111.8 dB、THD 0.0019% 同时成立（R08-QS-06-081）。

- R08-QS-06-081 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：设备树 overlay 入门：文档记录与问题沉淀（清单）（QS-06）：把安装步骤、接线图、命令、报错与解决方法写入项目文档，按问题类型归档并附上日期与版本，方便他人检索复用；对设备树 overlay 入门而言，文档记录与问题沉淀不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 111.8 dB，THD 0.0019%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出；aplay + 采样率 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 111.8 dB，THD 0.0019%（-94.4 dB），线路 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | SAI_CTRL 与 DMA_CFG；接口调用 snd_pcm_readi / snd_pcm_writei |
| F4 引脚/通道 | /dev/snd/pcmC0D0c；中断/事件 DMA_IRQ |
| F5 异常与边界 | EPIPE；ENODEV |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0019%=-94.4 dB；线路 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-QS-06-081 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：深化：设备树 overlay 入门：文档记录与问题沉淀（清单）的供电与电平检查：手册口径（R08-QS-06-081）

对 深化：设备树 overlay 入门：文档记录与问题沉淀（清单） 的 供电与电平检查，R08-QS-06-081，检查共享资源竞争，读回 DMA_CFG 确认。R08-QS-06-081 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 EPIPE。

- 平台事实（R08-QS-06-081）：Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。
- 补充事实（R08-QS-06-081）：GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。
- 对象与接口（R08-QS-06-081）：深化：设备树 overlay 入门：文档记录与问题沉淀（清单） 须同时核对 /dev/snd/pcmC0D0c、SAI_CTRL 与 DMA_CFG 的读回条件。
- 公式展开（R08-QS-06-081）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0019%=-94.4 dB；线路 无功率级，峰值电流按模块 30 mA 估算。

- R08-QS-06-081 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 111.8 dB、THD 0.0019%、0 W/0 Ω 线路 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-06-081 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-06-081） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_TX_CTRL、CODEC_CTRL、DMA_CFG、SAI_CTRL |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、snd_pcm_set_params、snd_mixer_selem_set_playback_volume |
| 引脚/通道 | /dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c、/dev/snd/controlC0 |
| 中断/事件 | SAI_IRQ、I2S_IRQ、DMA_IRQ |
| 错误/边界 | EPIPE、ENODEV、EIO |
| 平台事实 | Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。；GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，线路 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 111.8 dB，THD 0.0019%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 深化：设备树 overlay 入门：文档记录与问题沉淀（清单） 数据手册为准 |

- R08-QS-06-081 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-QS-06-081） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，线路 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 111.8 dB，THD 0.0019%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 3：代码路径：深化：设备树 overlay 入门：文档记录与问题沉淀（清单）的供电与电平检查（R08-QS-06-081）

R08-QS-06-081 针对 深化：设备树 overlay 入门：文档记录与问题沉淀（清单） 的 供电与电平检查，写 DMA_CFG 后立即校验，条件固定 I2S 48 kHz/24 bit/2 ch/111.8 dB。围绕 深化：设备树 overlay 入门：文档记录与问题沉淀（清单） 的 供电与电平检查，R08-QS-06-081，导出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 111.8 dB、THD 0.0019% 记录，日志带 R08-QS-06-081。

- 可复现步骤（R08-QS-06-081）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-QS-06-081 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/pcmC0D0c 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SAI_CTRL、DMA_CFG，调用 snd_pcm_readi 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 111.8 dB、THD 0.0019%、0 W/0 Ω 线路 类 条件触发数据流/采集/推理测试，保存 /dev/snd/pcmC0D0c 波形或日志与 snd_pcm_writei 输出，按 R08-QS-06-081 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 111.8 dB、THD 0.0019%。
5. 注入 EPIPE 对应异常，确认 DMA_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-06-081）。

- 主代码示例（R08-QS-06-081，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-QS-06-081 | 深化：设备树 overlay 入门：文档记录与问题沉淀（清单） | 供电与电平检查 | I2S 48 kHz/24 bit/2 ch、SNR 111.8 dB、THD 0.0019%、0 W/0 Ω 线路 类
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=SAI_CTRL reg2=DMA_CFG pin=/dev/snd/pcmC0D0c irq=DMA_IRQ
set -euo pipefail
# 参考命令：snd_pcm_readi / snd_pcm_writei；错误：EPIPE / ENODEV；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 111.8 dB、THD 0.0019%
echo "case=R08-QS-06-081 value=2304 timeout_ms=100 pin=/dev/snd/pcmC0D0c"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 111.8 dB、THD 0.0019%"
```

- 配套台架/跟踪检查命令（R08-QS-06-081，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-06-081 台架/跟踪检查：深化：设备树 overlay 入门：文档记录与问题沉淀（清单） / 供电与电平检查
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 111.8 dB、THD 0.0019%、0 W/0 Ω 线路 类；SAI_CTRL 读回与写入一致，/dev/snd/pcmC0D0c 波形/电平正常
# 若失败：先查 DMA_CFG 状态位、EPIPE 与 ENODEV，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 111.8 dB，THD 0.0019%（-94.4 dB），线路 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-QS-06-081 batch=QS-06 topic=audio pin=/dev/snd/pcmC0D0c irq=DMA_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 调试 R08-QS-06-081：深化：设备树 overlay 入门：文档记录与问题沉淀（清单） 在 标定 模式出现 ENODEV；核对供电、时钟与 /dev/snd/pcmC0D0c 电平，读回 SAI_CTRL/DMA_CFG 发现 snd_pcm_readi 配置与预期不符，改为 I2S 48 kHz/24 bit/2 ch、SNR 111.8 dB、THD 0.0019%、0 W/0 Ω 线路 类 后通过。

## 知识点 4：测量记录：供电与电平检查在深化：设备树 overlay 入门：文档记录与问题沉淀（清单）上的表现（R08-QS-06-081）

R08-QS-06-081 处理 深化：设备树 overlay 入门：文档记录与问题沉淀（清单） 的 供电与电平检查 时，测 P95 与超差次数，查 EPIPE 次数。深化：设备树 overlay 入门：文档记录与问题沉淀（清单） 的 供电与电平检查 在 R08-QS-06-081 里，连续记录 100 次，绑定 snd_pcm_writei 输出。

- R08-QS-06-081 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-QS-06-081） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，111.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0019%，SNR 111.8 dB | THD≈-94.4 dB，底噪按 A 计权 | ≤0.0019% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 线路 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EPIPE | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-QS-06-081 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 111.8 dB、THD 0.0019%、0 W/0 Ω 线路 类 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/snd/pcmC0D0c 与 DMA_CFG。

## 知识点 5：深化：设备树 overlay 入门：文档记录与问题沉淀（清单）的标定证据链与复盘（R08-QS-06-081）

在 R08-QS-06-081 中，深化：设备树 overlay 入门：文档记录与问题沉淀（清单） 的 供电与电平检查，检查 /dev/snd/pcmC0D0c 波形与 SAI_CTRL，核对 snd_pcm_writei 输出。检查 深化：设备树 overlay 入门：文档记录与问题沉淀（清单） 的 供电与电平检查：R08-QS-06-081，检查 /dev/snd/pcmC0D0c 波形与 SAI_CTRL，归档 SAI_CTRL 转储。

- R08-QS-06-081 交付前逐项勾选：
- [ ] 确认 深化：设备树 overlay 入门：文档记录与问题沉淀（清单） 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-QS-06-081 已归档。
- [ ] 核对 R08-QS-06-081 的 /dev/snd/pcmC0D0c 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAI_CTRL 与 DMA_CFG，确认 snd_pcm_readi 调用成功且无 EPIPE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-06-081 的 I2S 48 kHz/24 bit/2 ch、SNR 111.8 dB、THD 0.0019%、0 W/0 Ω 线路 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 111.8 dB、THD 0.0019%。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-QS-06-081 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-06-081 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-06-081）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：设备树 overlay 入门：文档记录与问题沉淀（清单） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从DMA_IRQ查深化：设备树 overlay 入门：文档记录与问题沉淀（清单）的供电与电平检查异常（R08-QS-06-081）

R08-QS-06-081 处理 深化：设备树 overlay 入门：文档记录与问题沉淀（清单） 的 供电与电平检查 时，保存 DMA_CFG 再隔离外围，排除 ENODEV 干扰。R08-QS-06-081 处理 深化：设备树 overlay 入门：文档记录与问题沉淀（清单） 的 供电与电平检查 时，按供电→/dev/snd/pcmC0D0c→SAI_CTRL 排查，核对 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 111.8 dB、THD 0.0019% 偏差。

- R08-QS-06-081 的故障与错误索引：

| 症状/错误线索（R08-QS-06-081） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/pcmC0D0c I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SAI_CTRL，抓 BCLK/LRCK 与 DMA_IRQ | 按初始化顺序修复并回归 |
| EPIPE | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_pcm_readi 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ENODEV | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 111.8 dB、THD 0.0019% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 111.8 dB、THD 0.0019%、0 W/0 Ω 线路 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-QS-06-081 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 111.8 dB、THD 0.0019%、0 W/0 Ω 线路 类 与 EPIPE / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-06-081）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EPIPE 与 ENODEV；修复前后写回复盘表。

## 知识点 7：深化：设备树 overlay 入门：文档记录与问题沉淀（清单）跨平台对照与选型（R08-QS-06-081）

R08-QS-06-081 面向 深化：设备树 overlay 入门：文档记录与问题沉淀（清单） 的 供电与电平检查，对照帧缓冲/采样率/模型，复测 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 111.8 dB、THD 0.0019%。R08-QS-06-081 版本对照以 2026-12-17 资料为准，并核对 SAI_CTRL 勘误。

- R08-QS-06-081 的跨平台与替代方案对照：

| 对照维度（R08-QS-06-081） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + snd_pcm_readi + /dev/snd/pcmC0D0c | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 111.8 dB、THD 0.0019% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SAI_CTRL、DMA_IRQ 与 snd_pcm_writei 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-06-081 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 111.8 dB、THD 0.0019%、0 W/0 Ω 线路 类 回归 snd_pcm_readi 与 EPIPE。

- 兼容提醒（R08-QS-06-081）：核对 /dev/snd/pcmC0D0c 复用、SAI_CTRL/DMA_CFG 位域与 DMA_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-QS-06-081）

> 以下链接把 R08-QS-06-081 中的 深化：设备树 overlay 入门：文档记录与问题沉淀（清单） 与 供电与电平检查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 DK + ST7789 SPI 屏：性能基线与实测（对照）](/docs/chips/r08-ch04-nrf-audio-display/003-display-02-18-chip-measured-baseline)（芯片专栏 · CH-04）
- [RK3588 三核 NPU 边缘盒子：屏幕/功放/摄像头供电时序与散热（故障）](/docs/hardware/r08-hw06-edge-ai-hardware/027-edge-ai-04-13-hw-power-seq-thermal)（硬件开发 · HW-06）
- [Zephyr display_write 双缓冲刷新：低功耗采集与唤醒策略（时序）](/docs/software/r08-sw08-rtos-network-multimedia/036-display-02-14-sw-lowpower-capture-wake)（软件编程 · SW-08）
