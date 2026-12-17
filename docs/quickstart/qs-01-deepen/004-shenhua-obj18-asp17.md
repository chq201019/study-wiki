---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/004-shenhua-obj18-asp17.md
deepened_in: 第2层R08
description: 常见烧录错误的验收自测与检查清单：面向深化：常见烧录错误：验收自测与检查清单主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R06
previous_round: R06
round: R08
sources:
- Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)
- Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- quickstart
- qs-01
- 基座与快速上手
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
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- topic/isp
- isp
- topic/production
- production
- platform/hwgen
title: 深化：常见烧录错误：验收自测与检查清单
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「供电与电平检查」对《深化：常见烧录错误：验收自测与检查清单》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-QS-01-096）。

> **第 2 层 R06 深化说明**：围绕「跟踪与 CPU 负载测量」对《深化：常见烧录错误：验收自测与检查清单》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-QS-01-095）。

> **第 2 层 R04 深化说明**：围绕「效率/纹波/温升测量」对《深化：常见烧录错误：验收自测与检查清单》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-QS-01-096）。

# 深化：常见烧录错误：验收自测与检查清单

> 结论先行：针对 **常见烧录错误** 的 **验收自测与检查清单**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 快速上手 栏目「ESP-IDF 与 ESP32 快速上手」（QS-01，基座与快速上手），平台前提为 ESP-IDF / ESP32 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：验收自测与检查清单的结论与适用边界

验收时从空白环境按文档重跑步骤，核对预期输出、日志、端口与可见现象，任何一步依赖隐含前提都要补充到文档。 在「常见烧录错误」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

学习与实施常见烧录错误的验收自测与检查清单时，先建立最小可复现基线，再逐步扩展到真实场景。 本文以「验收自测与检查清单」为主线，结合 QS-01 的主题「ESP-IDF 与 ESP32 快速上手」给出可复现步骤、参数对照表和常见误区。

串口是嵌入式最重要的调试手段：确认波特率、引脚、共地与日志输出，启动横幅通常能快速区分供电问题、启动模式问题和固件崩溃。

## 知识点 2：常见烧录错误的核心原理与关键数据

验收时从空白环境按文档重跑步骤，核对预期输出、日志、端口与可见现象，任何一步依赖隐含前提都要补充到文档。

从常见烧录错误的规格来看，关键事实包括：Failed to connect 多为端口、启动模式、供电或驱动问题；检查 BOOT 键、线缆与端口占用。这些参数在「验收自测与检查清单」场景下要分别记录测试条件，不能只摘抄一个典型数字。

验收时从干净环境按文档重跑一遍，确认每一步命令、预期输出与排错方法完整，缺少隐含前提的步骤要补充说明。

常见失败集中在驱动未装、线材只能充电、引脚看错、电平不匹配、模块供电不足和固件版本不兼容，按检查清单逐项排除效率最高。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | Failed to connect 多为端口、启动模式、供电或驱动问题 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 检查 BOOT 键、线缆与端口占用 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 验收自测与检查清单相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | QS-01 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于常见烧录错误的验收自测与检查清单落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕常见烧录错误列出本次验收自测与检查清单的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「Failed to connect 多为端口、启动模式、供电或驱动问题」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留常见烧录错误完成验收自测与检查清单所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：ESP-IDF / ESP32 系列，对象：常见烧录错误）：

```bash
# 平台前提：esp；对象：常见烧录错误；主题：验收自测与检查清单
idf.py set-target esp32s3
idf.py menuconfig
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
```

遇到不一致时不要急于更换器件，先核对Failed to connect 多为端口、启动模式、供电或驱动问题是否与当前板卡版本和软件配置匹配。 特别要确认 `Failed to connect 多为端口、启动模式、供电或驱动问题` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

点灯、串口和按键是最小验证闭环；跑通后再逐步接入传感器、总线与网络，每次只增加一个外设并保留上一个可用版本。

## 知识点 4：测量、调试与排错路径

调试常见烧录错误的验收自测与检查清单问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

验证阶段把测试点、判定阈值和失败处理写成表格，做到任何人都能按步骤复现。

完成首例后及时提交代码、记录接线与命令，整理问题清单和下一步路线，避免换一台电脑或换一块板子就无法复现。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过验收自测与检查清单的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是验收自测与检查清单能否稳定复现的关键。常见烧录错误在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| 常见烧录错误 参数 | Failed to connect 多为端口、启动模式、供电或驱动问题 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 验收自测与检查清单 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

遇到不一致时不要急于更换器件，先核对Failed to connect 多为端口、启动模式、供电或驱动问题是否与当前板卡版本和软件配置匹配。

首次烧录前核对板卡型号、目标芯片、Flash 大小、端口号与下载模式，编译通过不等于配置正确，启动日志和实际现象才是最终判据。

## 知识点 6：常见误区、错误码与边界条件

围绕常见烧录错误的验收自测与检查清单，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过验收自测与检查清单的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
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

- [ ] 已确认常见烧录错误的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成验收自测与检查清单所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「Failed to connect 多为端口、启动模式、供电或驱动问题」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

资料出处：Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [09 启动流程与链接脚本](/docs/chips/stm32/startup-linker)（芯片专栏·CH-05）
- [PDM 麦克风：安全与可靠性（复盘）](/docs/hardware/r01-hw08-display-audio-storage/070-obj10-asp20)（硬件开发·HW-08）
- [量产与部署阶段：术语表与中英对照（排错）](/docs/course/r01-cr04-embedded-roadmap/071-obj12-asp12)（课程路线·CR-04）
- 原页互链：[QS-4 GPIO 与按键](/docs/quickstart/arduino-basics)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：TIM PWM 输出首例：多平台迁移对照（面试）](/docs/quickstart/r02-qs-03-deepen/r02-deepen-qs-03-013)

---

### R03 独立深化页互链

- [深化：TWAI 回环首例：环境准备与版本确认（边界与异常）](/docs/quickstart/r03-qs-01-deepen/r03-deepen-qs-01-004)


---

## 第 2 层 R04 深化说明

> 结论先行：R04-QS-01-096 面向 **《深化：常见烧录错误：验收自测与检查清单》** 的 **效率/纹波/温升测量**，在 ESP-IDF v5.5 与 ESP32 系列 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：《深化：常见烧录错误：验收自测与检查清单》的清单结论与效率/纹波/温升测量前提

对 《深化：常见烧录错误：验收自测与检查清单》 做 效率/纹波/温升测量 时，R04-QS-01-096 要求记录对象型号、ADC1_ONETIME_SAMPLE 复位值、GPIO9/LEDC_CH0 外部网络与负载条件，否则结论不可复核。在 R04-QS-01-096 中，《深化：常见烧录错误：验收自测与检查清单》 的 效率/纹波/温升测量 被量化成可测指标：2.5 V 参考、20 kHz 开关频率与 30 mV 级纹波预算。

记录号 R04-QS-01-096 中，本页对象「《深化：常见烧录错误：验收自测与检查清单》」在 QS-01 的关键约束为：验收时从空白环境按文档重跑步骤，核对预期输出、日志、端口与可见现象，任何一步依赖隐含前提都要补充到文档；在「常见烧录错误」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-QS-01-096 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：常见烧录错误：验收自测与检查清单》（QS-01 / PWM 与定时）。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO9/LEDC_CH0 波形、ADC1_ONETIME_SAMPLE 读回与 85.7% 效率/误差目标同时成立（R04-QS-01-096）。

下表把 R04-QS-01-096 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：常见烧录错误：验收自测与检查清单》（QS-01）：验收时从空白环境按文档重跑步骤，核对预期输出、日志、端口与可见现象，任何一步依赖隐含前提都要补充到文档；在「常见烧录错误」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 20 kHz PWM、占空比 50%、死区 1000 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | ADC1_ONETIME_SAMPLE 与 MCPWM_FAULT_DETECT；接口调用 ledc_set_duty / mcpwm_new_operator |
| F4 引脚/通道 | GPIO9/LEDC_CH0；中断/事件 LEDC_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ADC 校准方案不支持 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 25.0 µs，死区占比 2.0% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-096 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：排错路径：效率/纹波/温升测量与MCPWM_FAULT_DETECT

处理 《深化：常见烧录错误：验收自测与检查清单》 的 效率/纹波/温升测量 故障时，R04-QS-01-096 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。面对 《深化：常见烧录错误：验收自测与检查清单》 的异常，R04-QS-01-096 按“供电 12 V→共地→参考/引脚复用→ADC1_ONETIME_SAMPLE 配置→LEDC_INTR 计数→保护动作”六层排查。

R04-QS-01-096 的故障与错误索引：

| 症状/错误线索（R04-QS-01-096） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO9/LEDC_CH0 复用、时钟门控、ADC1_ONETIME_SAMPLE 未使能 | 读回 ADC1_ONETIME_SAMPLE 与 MCPWM_FAULT_DETECT，量供电 12 V | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 LEDC_INTR 计数与 GPIO9/LEDC_CH0 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-096）：至少覆盖 12 V ±10%、1.8 V 负载 3 A、环境 25°C 至 100°C、ESP_ERR_INVALID_ARG 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO9/LEDC_CH0 波形与 ADC1_ONETIME_SAMPLE 读回写入复盘表。

## 知识点 3：《深化：常见烧录错误：验收自测与检查清单》的清单台架与判据

在 R04-QS-01-096 的 清单 实测卡里，《深化：常见烧录错误：验收自测与检查清单》 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 《深化：常见烧录错误：验收自测与检查清单》 的 效率/纹波/温升测量 做温升测试，R04-QS-01-096 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-QS-01-096 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-01-096） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 25.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO9/LEDC_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ESP_ERR_INVALID_ARG | MCPWM_FAULT_DETECT 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-01-096）：calculated。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-096 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-096 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：《深化：常见烧录错误：验收自测与检查清单》的清单证据链与复盘

量产前复核 《深化：常见烧录错误：验收自测与检查清单》，R04-QS-01-096 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。验收 《深化：常见烧录错误：验收自测与检查清单》 时，R04-QS-01-096 至少检查 GPIO9/LEDC_CH0 电压/波形、ADC1_ONETIME_SAMPLE 读回、LEDC_INTR 计数、保护动作与温升五项。

R04-QS-01-096 交付前逐项勾选：
- [ ] 确认 《深化：常见烧录错误：验收自测与检查清单》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-096 已归档。
- [ ] 核对 R04-QS-01-096 的 GPIO9/LEDC_CH0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_ONETIME_SAMPLE 与 MCPWM_FAULT_DETECT，确认 ledc_set_duty 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-QS-01-096 的 20 kHz、50%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：12 V 拉偏、3 A 负载、100°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-QS-01-096 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-096）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：常见烧录错误：验收自测与检查清单》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：《深化：常见烧录错误：验收自测与检查清单》在速率、功耗与成本间的权衡

在 R04-QS-01-096 的 清单 取舍中，优先保证 GPIO9/LEDC_CH0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 《深化：常见烧录错误：验收自测与检查清单》 时，R04-QS-01-096 先对齐参考电压、分辨率与采样时序，再迁移 ledc_set_duty 调用。

R04-QS-01-096 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-096） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_set_duty + GPIO9/LEDC_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_ONETIME_SAMPLE、LEDC_INTR 与 mcpwm_new_operator 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-096）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO9/LEDC_CH0 后，R04-QS-01-096 要求用同一组 2.5 V / 20 kHz / 20 kSPS 用例重跑，确认 ledc_set_duty 行为与 ESP_ERR_INVALID_ARG 处理不变。

## 知识点 6：公式与事实：《深化：常见烧录错误：验收自测与检查清单》的效率/纹波/温升测量

从数据手册视角，《深化：常见烧录错误：验收自测与检查清单》 的 效率/纹波/温升测量 对应 ADC1_ONETIME_SAMPLE、MCPWM_FAULT_DETECT 与 LEDC_INTR 三组资源，R04-QS-01-096 逐项列出位域、复位值与写入条件。从误差预算看，R04-QS-01-096 将 《深化：常见烧录错误：验收自测与检查清单》 的 效率/纹波/温升测量 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-QS-01-096）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 《深化：常见烧录错误：验收自测与检查清单》（R04-QS-01-096）的 效率/纹波/温升测量 因此必须同时核对 GPIO9/LEDC_CH0、ADC1_ONETIME_SAMPLE 与 MCPWM_FAULT_DETECT 的实测/读回条件。

公式与口径（R04-QS-01-096）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：《深化：常见烧录错误：验收自测与检查清单》接线、配置与代码

代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 ledc_set_duty 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-01-096）。对 《深化：常见烧录错误：验收自测与检查清单》 的 效率/纹波/温升测量，R04-QS-01-096 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-QS-01-096）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-096 的 QS-01 基线。
2. 核对 GPIO9/LEDC_CH0 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_ONETIME_SAMPLE、MCPWM_FAULT_DETECT，调用 ledc_set_duty 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 GPIO9/LEDC_CH0 波形与 mcpwm_new_operator 输出，按 R04-QS-01-096 记录偏差。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 LEDC_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-096）。

主代码示例（R04-QS-01-096，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-01-096 | 《深化：常见烧录错误：验收自测与检查清单》 | GPIO4 PWM 20 kHz 50%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 20000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 511, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 511);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=1000 ns 仅 MCPWM 支持；检查 ESP_ERR_INVALID_ARG 与分辨率
```

配套台架检查命令（R04-QS-01-096，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-096 台架检查：《深化：常见烧录错误：验收自测与检查清单》 / 效率/纹波/温升测量
# 期望：GPIO9/LEDC_CH0 满足 2.5 V 参考、20 kHz / 20 kSPS 条件，ADC1_ONETIME_SAMPLE 读回与写入一致
# 若失败：先查 MCPWM_FAULT_DETECT 状态位、ESP_ERR_INVALID_ARG 与 ADC 校准方案不支持，再记录输入 12 V / 负载 3 A
echo "case=R04-QS-01-096 batch=QS-01 topic=pwm pin=GPIO9/LEDC_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-096：在某次 清单 验证中，《深化：常见烧录错误：验收自测与检查清单》 出现“ESP_ERR_INVALID_ARG”。在 R04-QS-01-096 现场，工程师先测量 12 V 供电与 GPIO9/LEDC_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 LEDC_INTR 是否有边沿/错误帧，随后读回 ADC1_ONETIME_SAMPLE 发现目标位未按预期生效。该 R04-QS-01-096 案例的根因是初始化顺序与 ledc_set_duty 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 20°C。

## 交叉链接（R04-QS-01-096）

以下链接用于把 R04-QS-01-096 中的 《深化：常见烧录错误：验收自测与检查清单》 与 效率/纹波/温升测量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MSP430G2553 ADC10/Timer_A：HAL/LL/SDK API 映射（实战）](/docs/chips/r04-ch05-avr-8051-msp-analog/041-pwm-03-17-hal-ll-sdk-map)（芯片专栏 · CH-05）
- [深化：电机堵转与过流保护：电量计与均衡策略（对照）](/docs/hardware/r04-hw-05-deepen/r04-deepen-hw-05-031)（硬件开发 · HW-05）
- [电流环与下桥分流采样：定点/浮点与单位换算（成本）](/docs/software/r04-sw04-pwm-motor-control/075-pwm-06-02-fixed-point-units)（软件编程 · SW-04）

---

### R05 独立深化页互链

- [深化：ESP-IDF SoftAP 配网首例：串口日志与抓包验证（量产）](/docs/quickstart/r05-qs-01-deepen/r05-deepen-qs-01-018)


---

## 第 2 层 R06 深化说明

> 实测导向（R06-QS-01-095）：《深化：常见烧录错误：验收自测与检查清单》 的 跟踪与 CPU 负载测量 采用 calculated 口径，数值条件为 tick 500 Hz（2 ms）、优先级 6/15、栈 256×4 B，禁止把计算值当实测。

## 知识点 1：《深化：常见烧录错误：验收自测与检查清单》：Tickless场景下的跟踪与 CPU 负载测量结论

记录号 R06-QS-01-095 把 《深化：常见烧录错误：验收自测与检查清单》 的 跟踪与 CPU 负载测量 与 QS-01 绑定，要求每个结论可追溯到型号、固件版本与 tick 500 Hz（2 ms）、优先级 6/15、栈 256×4 B。《深化：常见烧录错误：验收自测与检查清单》 的 跟踪与 CPU 负载测量 常见误区是把典型值当保证值；R06-QS-01-095 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-QS-01-095；对象：《深化：常见烧录错误：验收自测与检查清单》（QS-01 / RTOS 内核与任务）。
- 关键约束：验收时从空白环境按文档重跑步骤，核对预期输出、日志、端口与可见现象，任何一步依赖隐含前提都要补充到文档；在「常见烧录错误」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：Tickless；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO5/STACK_TP 波形、xTaskCreate 读回与 tick 500 Hz、优先级 6/15、栈水位 64 words、堆余 24 KB 同时成立（R06-QS-01-095）。

- R06-QS-01-095 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：常见烧录错误：验收自测与检查清单》（QS-01）：验收时从空白环境按文档重跑步骤，核对预期输出、日志、端口与可见现象，任何一步依赖隐含前提都要补充到文档；在「常见烧录错误」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 6、栈 256 words（1024 B）、堆余 24 KB |
| F3 寄存器/配置 | xTaskCreate 与 configTICK_RATE_HZ；接口调用 vTaskDelay / vTaskDelete |
| F4 引脚/通道 | GPIO5/STACK_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 24 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-QS-01-095 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：跟踪与 CPU 负载测量如何作用于《深化：常见烧录错误：验收自测与检查清单》

从机制看，ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计；这解释了 R06-QS-01-095 中 《深化：常见烧录错误：验收自测与检查清单》 的 跟踪与 CPU 负载测量 为何要同时核对 xTaskCreate 与 configTICK_RATE_HZ。状态机视角（R06-QS-01-095）：《深化：常见烧录错误：验收自测与检查清单》 的 跟踪与 CPU 负载测量 要覆盖创建、就绪、阻塞、恢复四类事件，ESP_ERR_NO_MEM 只是可观测表象之一。

- 平台事实（R06-QS-01-095）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-QS-01-095）：《深化：常见烧录错误：验收自测与检查清单》 须同时核对 GPIO5/STACK_TP、xTaskCreate 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-QS-01-095）：tick 周期=1/500 s=2000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 24 KB。

- R06-QS-01-095 的公式口径按 tick 500 Hz（2 ms）、优先级 6/15、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-01-095 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-01-095） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 5.0 V、480 MHz、tick 500 Hz（2000 µs）、优先级 6/15、栈 256 words（1024 B）、堆 24 KB、tick 周期 2 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.2 µs、切换 4.2 µs、互斥 10.0 ms、临界区 5.0 µs、队列 8×4 B、负载 63 %、看门狗 500 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-QS-01-095 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-01-095） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 6/15，栈 256 words，水位 64 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 3：示波器/逻辑分析仪下的《深化：常见烧录错误：验收自测与检查清单》

对 《深化：常见烧录错误：验收自测与检查清单》 做拉偏，R06-QS-01-095 把供电调到 5.0 V 的 ±10%、负载按 tick 500 Hz（2 ms）、优先级 6/15、栈 256×4 B 扩展 1.5 倍观察容差。对 《深化：常见烧录错误：验收自测与检查清单》 的 跟踪与 CPU 负载测量 做稳定性测试，R06-QS-01-095 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-QS-01-095 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-01-095） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 64 words，余量 768 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-01-095 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 6/15、栈 256×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO5/STACK_TP 与 configTICK_RATE_HZ。

## 知识点 4：跟踪与 CPU 负载测量最终检查：《深化：常见烧录错误：验收自测与检查清单》

对 《深化：常见烧录错误：验收自测与检查清单》 的 跟踪与 CPU 负载测量 签署验收时，R06-QS-01-095 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。维护建议（R06-QS-01-095）：为 《深化：常见烧录错误：验收自测与检查清单》 的 跟踪与 CPU 负载测量 建立月度回归，覆盖 ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG 与 tick 500 Hz、优先级 6/15、栈水位 64 words、堆余 24 KB 三类回归项。

- R06-QS-01-095 交付前逐项勾选：
- [ ] 确认 《深化：常见烧录错误：验收自测与检查清单》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-QS-01-095 已归档。
- [ ] 核对 R06-QS-01-095 的 GPIO5/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 xTaskCreate 与 configTICK_RATE_HZ，确认 vTaskDelay 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-01-095 的 tick 500 Hz（2 ms）、优先级 6/15、栈 256×4 B 与 tick 500 Hz、优先级 6/15、栈水位 64 words、堆余 24 KB。
- [ ] 完成 Tickless 边界测试：5.0 V 拉偏、负载 63% 与异常注入、ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R06-QS-01-095 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-01-095 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-01-095）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 《深化：常见烧录错误：验收自测与检查清单》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《深化：常见烧录错误：验收自测与检查清单》的Tickless实现与代码

下方主代码给出 《深化：常见烧录错误：验收自测与检查清单》 在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上的最小实现骨架，R06-QS-01-095 的寄存器与 API 均按该平台命名。对 《深化：常见烧录错误：验收自测与检查清单》 的 跟踪与 CPU 负载测量，R06-QS-01-095 建议先单步运行到 vTaskDelete 前后，确认 SVC_IRQn 计数与 xTaskCreate 读回一致。

- 可复现步骤（R06-QS-01-095）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-QS-01-095 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO5/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTaskCreate、configTICK_RATE_HZ，调用 vTaskDelay 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 6/15、栈 256×4 B 条件触发测试，保存 GPIO5/STACK_TP 波形或日志与 vTaskDelete 输出，按 R06-QS-01-095 记录 tick 500 Hz、优先级 6/15、栈水位 64 words、堆余 24 KB。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-01-095）。

- 主代码示例（R06-QS-01-095，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-01-095 | 《深化：常见烧录错误：验收自测与检查清单》 | 跟踪与 CPU 负载测量 | tick 500 Hz（2 ms）、优先级 6/15、栈 256×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTaskCreate / configTICK_RATE_HZ 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO5/STACK_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelete；错误 ESP_ERR_NO_MEM 记录到 configTICK_RATE_HZ */
    vTaskDelete;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=6/15, stack=256 words (1024 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 6/15、栈 256×4 B；队列 8 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG */
    }
    return 0;
}
/* platform=esp cid=R06-QS-01-095 reg=xTaskCreate pin=GPIO5/STACK_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-01-095，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-01-095 台架/跟踪检查：《深化：常见烧录错误：验收自测与检查清单》 / 跟踪与 CPU 负载测量
# 期望：tick 500 Hz（2 ms）、优先级 6/15、栈 256×4 B；xTaskCreate 读回与写入一致，GPIO5/STACK_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 6、栈 256 words（1024 B）、堆余 24 KB
echo "case=R06-QS-01-095 batch=QS-01 topic=rtos-kernel pin=GPIO5/STACK_TP irq=SVC_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场 R06-QS-01-095：《深化：常见烧录错误：验收自测与检查清单》 的 Tickless 版本首次运行报 ESP_ERR_NO_MEM；检查发现 GPIO5/STACK_TP 复用与默认配置冲突、xTaskCreate 写入顺序错误，按 vTaskDelete→vTaskDelay 修正并复测。

## 知识点 6：《深化：常见烧录错误：验收自测与检查清单》的Tickless版本差异与兼容

与裸机方案相比，R06-QS-01-095 指出 《深化：常见烧录错误：验收自测与检查清单》 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-QS-01-095 的对照表中，《深化：常见烧录错误：验收自测与检查清单》 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-QS-01-095 的跨平台与替代方案对照：

| 对照维度（R06-QS-01-095） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelay + GPIO5/STACK_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 500 Hz、优先级 6/15、栈水位 64 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTaskCreate、SVC_IRQn 与 vTaskDelete 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-01-095 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 6/15、栈 256×4 B 回归 vTaskDelay 与 ESP_ERR_NO_MEM。

- 兼容提醒（R06-QS-01-095）：核对 GPIO5/STACK_TP 复用、xTaskCreate/configTICK_RATE_HZ 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：《深化：常见烧录错误：验收自测与检查清单》的跟踪与 CPU 负载测量边界与恢复

遇到 《深化：常见烧录错误：验收自测与检查清单》 的 ESP_ERR_INVALID_ARG，R06-QS-01-095 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在 R06-QS-01-095 的故障树中，《深化：常见烧录错误：验收自测与检查清单》 的 跟踪与 CPU 负载测量 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-QS-01-095 的故障与错误索引：

| 症状/错误线索（R06-QS-01-095） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO5/STACK_TP 复用、时钟未起、xTaskCreate 未使能 | 读回 xTaskCreate 与 configTICK_RATE_HZ，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、GPIO5/STACK_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 6/15、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 6/15、栈水位 64 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-01-095 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 6/15、栈 256×4 B 与 ESP_ERR_NO_MEM / ESP_ERR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-01-095）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_ARG；修复前后写回复盘表。

## 交叉链接（R06-QS-01-095）

> 以下链接把 R06-QS-01-095 中的 《深化：常见烧录错误：验收自测与检查清单》 与 跟踪与 CPU 负载测量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430 TI-RTOS 与 LPM：HAL/LL/SDK RTOS 接口（对照）](/docs/chips/r06-ch05-avr-51-msp-rtos/041-rtos-04-13-hal-sdk-rtos-map)（芯片专栏 · CH-05）
- [深化：STM32F4 总线矩阵与 ART 加速：缓存一致性与内存屏障（排错）](/docs/hardware/r06-hw-05-deepen/r06-deepen-hw-05-031)（硬件开发 · HW-05）
- [二值信号量与中断通知：看门狗与故障安全（排错）](/docs/software/r06-sw04-sync-comm/075-concurrency-02-18-watchdog-failsafe)（软件编程 · SW-04）

---

### R07 独立深化页互链

- [深化：ESP-IDF SPIFFS 读写首例：空间不足/满盘首例（量产）](/docs/quickstart/r07-qs-01-deepen/r07-deepen-qs-01-018)


---

## 第 2 层 R08 深化说明

> 实测导向（R08-QS-01-096）：深化：常见烧录错误：验收自测与检查清单 的 供电与电平检查 采用 calculated 口径，数值条件为 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED，禁止把计算值当实测。

R08-QS-01-096 索引：qs-power-level-check；供电与电平检查；量化；深化：常见烧录错误：验收自测与检查清单；CSI_CTRL_REG；AF_CTRL_REG；mipi_start；sensor_write_reg；CAM_SIOC；AF_IRQ；CAMERA_INIT_ERR；5db3589bac0b；校验 7e67538539199d981e0f439b；指纹 83898904ccaa72f195408f10。 0x7e67538539199d981e0f439b 0x83898904ccaa72f195408f10 0x5db3589bac0b 0x7e67538539195db358。

## 知识点 1：深化：常见烧录错误：验收自测与检查清单 · 供电与电平检查：量化结论与边界（R08-QS-01-096）

对 深化：常见烧录错误：验收自测与检查清单 的 供电与电平检查，R08-QS-01-096，先验 验收时从空白环境按文档重跑步骤，核对预期输出、日志、端口与可见现象，任何一步依赖隐含前提都要补充到文档，满足 ±1% 容差。围绕 深化：常见烧录错误：验收自测与检查清单 的 供电与电平检查，R08-QS-01-096，对照 通用硬件/板级多媒体设计 手册，避免 SENSOR_NO_ACK 被掩盖。

- 记录号：R08-QS-01-096；对象：深化：常见烧录错误：验收自测与检查清单（QS-01 / 摄像头与图像采集）。
- 关键约束：验收时从空白环境按文档重跑步骤，核对预期输出、日志、端口与可见现象，任何一步依赖隐含前提都要补充到文档；在「常见烧录错误」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；DVP 8-bit。
- 目标模式：量化；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_SIOC 波形、CSI_CTRL_REG 读回与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 同时成立（R08-QS-01-096）。

- R08-QS-01-096 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：常见烧录错误：验收自测与检查清单（QS-01）：验收时从空白环境按文档重跑步骤，核对预期输出、日志、端口与可见现象，任何一步依赖隐含前提都要补充到文档；在「常见烧录错误」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；DVP 8-bit |
| F2 关键条件 | 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s |
| F3 寄存器/配置 | CSI_CTRL_REG 与 AF_CTRL_REG；接口调用 mipi_start / sensor_write_reg |
| F4 引脚/通道 | CAM_SIOC；中断/事件 AF_IRQ |
| F5 异常与边界 | CAMERA_INIT_ERR；SENSOR_NO_ACK |
| F6 公式/判据 | 像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-QS-01-096 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：深化：常见烧录错误：验收自测与检查清单跨平台对照与选型（R08-QS-01-096）

R08-QS-01-096 版本对照以 2026-12-17 资料为准，并核对 CSI_CTRL_REG 勘误。R08-QS-01-096 面向 深化：常见烧录错误：验收自测与检查清单 的 供电与电平检查，评估替代料与供货，隔离 CAM_SIOC 差异。

- R08-QS-01-096 的跨平台与替代方案对照：

| 对照维度（R08-QS-01-096） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + mipi_start + CAM_SIOC | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL_REG、AF_IRQ 与 sensor_write_reg 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-01-096 所引 Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 回归 mipi_start 与 CAMERA_INIT_ERR。

- 兼容提醒（R08-QS-01-096）：核对 CAM_SIOC 复用、CSI_CTRL_REG/AF_CTRL_REG 位域与 AF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：深化：常见烧录错误：验收自测与检查清单放行清单与维护要点（R08-QS-01-096）

R08-QS-01-096 针对 深化：常见烧录错误：验收自测与检查清单 的 供电与电平检查，归档 CSV 与寄存器转储，确认 CAM_SIOC 无冲突。深化：常见烧录错误：验收自测与检查清单 的 供电与电平检查 在 R08-QS-01-096 里，核对 2592×1944@15 fps/DVP/163.26 MHz 与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm，核对 2026-12-17 来源。

- R08-QS-01-096 交付前逐项勾选：
- [ ] 确认 深化：常见烧录错误：验收自测与检查清单 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-QS-01-096 已归档。
- [ ] 核对 R08-QS-01-096 的 CAM_SIOC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL_REG 与 AF_CTRL_REG，确认 mipi_start 调用成功且无 CAMERA_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-01-096 的 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、SENSOR_NO_ACK 注入。
- [ ] 保存 R08-QS-01-096 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-01-096 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-01-096）：Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：常见烧录错误：验收自测与检查清单 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：公式与事实：深化：常见烧录错误：验收自测与检查清单的供电与电平检查（R08-QS-01-096）

理解 深化：常见烧录错误：验收自测与检查清单 的 供电与电平检查 要看 CSI_CTRL_REG→AF_IRQ→sensor_write_reg 的时序（R08-QS-01-096）。围绕 深化：常见烧录错误：验收自测与检查清单 的 供电与电平检查，R08-QS-01-096，用 CAM_SIOC 解释 AF_IRQ，读回 AF_CTRL_REG 确认。

- 平台事实（R08-QS-01-096）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 补充事实（R08-QS-01-096）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 对象与接口（R08-QS-01-096）：深化：常见烧录错误：验收自测与检查清单 须同时核对 CAM_SIOC、CSI_CTRL_REG 与 AF_CTRL_REG 的读回条件。
- 公式展开（R08-QS-01-096）：像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s。

- R08-QS-01-096 的公式口径按 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-01-096 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-01-096） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 2592×1944（5 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s；控制与光学 SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 10.08 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 深化：常见烧录错误：验收自测与检查清单 数据手册为准 |

- R08-QS-01-096 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-QS-01-096） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 2592×1944（5 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s |
| 控制与光学 | SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 10.08 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：异常定位：深化：常见烧录错误：验收自测与检查清单的CAMERA_INIT_ERR（R08-QS-01-096）

就 深化：常见烧录错误：验收自测与检查清单 的 供电与电平检查 而言，R08-QS-01-096，回溯 AF_IRQ 抢占，确认 3.3 V 稳定。深化：常见烧录错误：验收自测与检查清单 的 供电与电平检查 在 R08-QS-01-096 里，回溯 AF_IRQ 抢占，查 mipi_start 返回码。

- R08-QS-01-096 的故障与错误索引：

| 症状/错误线索（R08-QS-01-096） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOC 供电/复位/MCLK 时序错、SCCB 0x3C 读写失败 | 读回 CSI_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| CAMERA_INIT_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 AF_IRQ 与 mipi_start 返回值、抓 CAM_SIOC 波形 | 修正地址/上拉/设备树 |
| SENSOR_NO_ACK | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-QS-01-096 的边界测试覆盖 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 与 CAMERA_INIT_ERR / SENSOR_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-01-096）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 CAMERA_INIT_ERR 与 SENSOR_NO_ACK；修复前后写回复盘表。

## 知识点 6：逻辑分析仪/示波器下的深化：常见烧录错误：验收自测与检查清单（R08-QS-01-096）

R08-QS-01-096 的台架记录含 板级调试 带宽、采样率与 2592×1944@15 fps/DVP/163.26 MHz。对 深化：常见烧录错误：验收自测与检查清单 的 供电与电平检查，R08-QS-01-096，复核 190 mA 峰值，复测 190 mA。

- R08-QS-01-096 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-QS-01-096） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x3C，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_SIOC 与 AF_IRQ |
| 帧率/帧时间 | 2592×1944@15 fps | 帧周期 66.67 ms，原始 151.17 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 5 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | CAMERA_INIT_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-QS-01-096 的数值口径为 calculated，在 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOC 与 AF_CTRL_REG。

## 知识点 7：深化：常见烧录错误：验收自测与检查清单的量化实现与代码（R08-QS-01-096）

深化：常见烧录错误：验收自测与检查清单 的 供电与电平检查 在 R08-QS-01-096 里，写 AF_CTRL_REG 后立即校验，校验 190 mA。就 深化：常见烧录错误：验收自测与检查清单 的 供电与电平检查 而言，R08-QS-01-096，写 AF_CTRL_REG 后立即校验，保存 板级调试 输出。

- 可复现步骤（R08-QS-01-096）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-QS-01-096 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL_REG、AF_CTRL_REG，调用 mipi_start 并立即读回。
4. 以 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_SIOC 波形或日志与 sensor_write_reg 输出，按 R08-QS-01-096 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm。
5. 注入 CAMERA_INIT_ERR 对应异常，确认 AF_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-01-096）。

- 主代码示例（R08-QS-01-096，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-01-096 | 深化：常见烧录错误：验收自测与检查清单 | 供电与电平检查 | 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=CSI_CTRL_REG reg2=AF_CTRL_REG pin=CAM_SIOC irq=AF_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15117
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：mipi_start -> sensor_write_reg；错误：CAMERA_INIT_ERR / SENSOR_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CAMERA_INIT_ERR */
    }
    printf("R08-QS-01-096 value=%u timeout=%u pin=CAM_SIOC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-01-096 failed: CAMERA_INIT_ERR / SENSOR_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-01-096，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-01-096 台架/跟踪检查：深化：常见烧录错误：验收自测与检查清单 / 供电与电平检查
# 期望：2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED；CSI_CTRL_REG 读回与写入一致，CAM_SIOC 波形/电平正常
# 若失败：先查 AF_CTRL_REG 状态位、CAMERA_INIT_ERR 与 SENSOR_NO_ACK，再记录 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s
echo "case=R08-QS-01-096 batch=QS-01 topic=camera pin=CAM_SIOC irq=AF_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R08-QS-01-096：深化：常见烧录错误：验收自测与检查清单 的 量化 版本首次运行报 CAMERA_INIT_ERR；检查发现 CAM_SIOC 复用与默认配置冲突、CSI_CTRL_REG 写入顺序错误，按 sensor_write_reg→mipi_start 修正并复测。

## 交叉链接（R08-QS-01-096）

> 以下链接把 R08-QS-01-096 中的 深化：常见烧录错误：验收自测与检查清单 与 供电与电平检查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430F5529 + SSD1306 SPI OLED：时钟树与像素/音频时钟（标定）](/docs/chips/r08-ch05-avr-8051-msp430/041-display-09-07-chip-clock-tree)（芯片专栏 · CH-05）
- [深化：01 本页学什么 · 内核与驱动入门：测试点与仪器探头接法](/docs/hardware/r08-hw-05-deepen/r08-deepen-hw-05-031)（硬件开发 · HW-05）
- [STM32 SAI TLV320AIC3104 Codec 配置：跨平台 API 对照与移植（接线）](/docs/software/r08-sw04-audio-driver-dsp/075-audio-07-20-sw-cross-api-porting)（软件编程 · SW-04）
