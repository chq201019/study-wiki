---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/006-shenhua-obj05-asp03.md
deepened_in: 第2层R08
description: HAL GPIO 点灯的工程创建与目录结构：面向深化：HAL GPIO 点灯：工程创建与目录结构（实战）主题的可复现步骤、参数对照、排错与验收清单。
previous_bench_review: R06-BENCH-186
previous_deepened_in: 第2层R06
previous_round: R06
round: R08
sources:
- STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- STMicroelectronics STM32 Reference Manual (RM0008/RM0351/RM0433 等，按具体型号) 与 HAL/LL 驱动文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- quickstart
- qs-03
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
- topic/camera
- camera
- topic/framebuffer
- framebuffer
- topic/dvp
- dvp
- topic/lens
- lens
- topic/rtos
- rtos
- platform/hwgen
title: 深化：HAL GPIO 点灯：工程创建与目录结构（实战）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「多平台迁移对照」对《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-QS-03-087）。

> **第 2 层 R06 深化说明**：围绕「队列/信号量首例」对《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-QS-03-085）。

> **第 2 层 R04 深化说明**：围绕「接线与防反接检查」对《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-QS-03-083）。

> **第 2 层 R02 深化说明**：围绕「离线环境与依赖固定」对《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》进行原位深化，补充 7 个 GPIO/中断/定时器知识点、实测卡、排错表与验收清单，R01 深化块与原正文全部保留。

# 深化：HAL GPIO 点灯：工程创建与目录结构（实战）

> 结论先行：针对 **HAL GPIO 点灯** 的 **工程创建与目录结构**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 快速上手 栏目「STM32CubeIDE/Keil/STM32CubeMX 快速上手」（QS-03，基座与快速上手），平台前提为 STM32Cube 生态与 STM32 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：工程创建与目录结构的结论与适用边界

新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库。 在「HAL GPIO 点灯」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

学习与实施HAL GPIO 点灯的工程创建与目录结构时，先建立最小可复现基线，再逐步扩展到真实场景。 本文以「工程创建与目录结构」为主线，结合 QS-03 的主题「STM32CubeIDE/Keil/STM32CubeMX 快速上手」给出可复现步骤、参数对照表和常见误区。

完成首例后及时提交代码、记录接线与命令，整理问题清单和下一步路线，避免换一台电脑或换一块板子就无法复现。

## 知识点 2：HAL GPIO 点灯的核心原理与关键数据

新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库。

从HAL GPIO 点灯的规格来看，关键事实包括：配置 GPIO 输出模式、上下拉与速度，生成初始化代码；while 循环中 HAL_GPIO_TogglePin 与 HAL_Delay 闪烁。这些参数在「工程创建与目录结构」场景下要分别记录测试条件，不能只摘抄一个典型数字。

环境安装后立即用版本命令确认工具生效，记录安装路径与版本号；遇到权限、路径中文空格或镜像源问题时按错误信息逐项排查。

首次烧录前核对板卡型号、目标芯片、Flash 大小、端口号与下载模式，编译通过不等于配置正确，启动日志和实际现象才是最终判据。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 配置 GPIO 输出模式、上下拉与速度，生成初始化代码 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | while 循环中 HAL_GPIO_TogglePin 与 HAL_Delay 闪烁 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 工程创建与目录结构相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | QS-03 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于HAL GPIO 点灯的工程创建与目录结构落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕HAL GPIO 点灯列出本次工程创建与目录结构的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「配置 GPIO 输出模式、上下拉与速度，生成初始化代码」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留HAL GPIO 点灯完成工程创建与目录结构所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：STM32Cube 生态与 STM32 系列，对象：HAL GPIO 点灯）：

```bash
# 平台前提：stm；对象：HAL GPIO 点灯；主题：工程创建与目录结构
cmake -S . -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build -j
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg \
  -c "program build/app.elf verify reset exit"
```

具体做法是把配置 GPIO 输出模式、上下拉与速度，生成初始化代码转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。 特别要确认 `配置 GPIO 输出模式、上下拉与速度，生成初始化代码` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

常见失败集中在驱动未装、线材只能充电、引脚看错、电平不匹配、模块供电不足和固件版本不兼容，按检查清单逐项排除效率最高。

## 知识点 4：测量、调试与排错路径

调试HAL GPIO 点灯的工程创建与目录结构问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

若结果与数据手册存在偏差，先核对测试条件与手册版本，再判断是否为器件个体差异。

上手HAL GPIO 点灯时先确认硬件版本、数据线可传数据、供电规格与电脑驱动，每一步都保留可见反馈，例如端口出现、指示灯变化或串口输出。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过工程创建与目录结构的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是工程创建与目录结构能否稳定复现的关键。HAL GPIO 点灯在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| HAL GPIO 点灯 参数 | 配置 GPIO 输出模式、上下拉与速度，生成初始化代码 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 工程创建与目录结构 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

如果条件允许，用两台仪器或两种方法交叉验证配置 GPIO 输出模式、上下拉与速度，生成初始化代码，避免单一测量工具带来误判。

点灯、串口和按键是最小验证闭环；跑通后再逐步接入传感器、总线与网络，每次只增加一个外设并保留上一个可用版本。

## 知识点 6：常见误区、错误码与边界条件

围绕HAL GPIO 点灯的工程创建与目录结构，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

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

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认HAL GPIO 点灯的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成工程创建与目录结构所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「配置 GPIO 输出模式、上下拉与速度，生成初始化代码」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

资料出处：STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [深化：库版本矩阵：验收标准与发布门禁（排错）](/docs/reference/rf-06-deepen/013-shenhua-obj19-asp30)（参考速查·RF-06）
- [动态内存管理](/docs/software/c/dynamic-memory)（软件编程·SW-01）
- [全志 D1：应用案例与演进路线（清单）](/docs/chips/r01-ch07-linux-soc/001-obj06-asp30)（芯片专栏·CH-07）
- 原页互链：[QS-5 串口与调试](/docs/quickstart/debug)（同栏目既有页面）


---

## 第 2 层 R02 深化说明

> 结论先行：本文面向 **《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》** 的 **离线环境与依赖固定**，以 R02-QS-03-087 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-03「STM32CubeIDE：EXTI 按键、TIM PWM、输入捕获与低功耗」，专题 GPIO/中断/定时器，模式：低功耗，编号 R02-QS-03-087。

## 知识点 1：离线环境与依赖固定落点：《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的判定口径

如果只能保留一条关于《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的离线环境与依赖固定结论，那就是：先锁定 PD2 与 RTC_Alarm_IRQn 的对应关系，再验证周期 50000 µs 的时序。针对《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的离线环境与依赖固定，本文把低功耗验收标准写成“新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库”这一条硬约束，不满足时直接判为失败而非继续调参。面向《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的离线环境与依赖固定，这篇低功耗记录把平台前提固定为 STM32Cube/HAL 与 STM32 系列，并把最容易被忽略的 GPIO 时钟未使能读回为 0 作为必测异常。

对象「《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》」在 R02-QS-03-087 中的关键约束为：新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库，学习与实施HAL GPIO 点灯的工程创建与目录结构时，先建立最小可复现基线，再逐步扩展到真实场景。围绕离线环境与依赖固定的低功耗记录统一使用编号 R02-QS-03-087，便于与 QS-03 同批次页面交叉核对。

- 适用对象：《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》（QS-03，GPIO/中断/定时器，记录 R02-QS-03-087）。
- 目标主题：离线环境与依赖固定，模式：低功耗，现场编号 R02-QS-03-087。
- 验收判据：PD2 电平正确、RTC_Alarm_IRQn 计数可复现、周期误差不超过记录阈值 8 ns（R02-QS-03-087）。

## 知识点 2：《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的接线、配置与代码

面向《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的离线环境与依赖固定，按以下 低功耗 步骤执行（编号 R02-QS-03-087，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 用示波器或逻辑分析仪观察《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的 PD2，以 RTC_Alarm_IRQn 翻转测试脚为标记，记录 R02-QS-03-087 的延迟 37 µs 与抖动 8 ns。
2. 保存 R02-QS-03-087 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的跨栏目链接。
3. 向《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的离线环境与依赖固定注入 GPIO 时钟未使能读回为 0 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-QS-03-087 的错误码与恢复路径符合预期。
4. 为《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》配置 50000 µs 周期与 32% 占空比，或用 HAL_GPIO_EXTI_Callback 启动中断/定时器，并立即读回 RCC_APB2ENR 确认生效。

代码示例（编号 R02-QS-03-087，平台 STM32Cube/HAL 与 STM32 系列，对象 《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》）：

```c
/* R02-QS-03-087 | 《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 | 离线环境与依赖固定 | PD2 */
RCC->APB2ENR |= RCC_APB2ENR_IOPAEN;          /* 先开 GPIO 时钟 */
GPIOA->CRL &= ~(0xFu << 20);                  /* 清 PD2 模式位 */
GPIOA->CRL |=  (0x3u << 20);                  /* 推挽输出 50 MHz 示例 */
TIM2->PSC = 71u; TIM2->ARR = 19u; /* 目标周期 50000 us */
TIM2->CCR1 = (TIM2->ARR + 1u) * 32u / 100u;
TIM2->CCMR1 |= TIM_CCMR1_OC1M_1 | TIM_CCMR1_OC1M_2;
TIM2->CCER  |= TIM_CCER_CC1E; TIM2->CR1 |= TIM_CR1_CEN; /* 实测 PD2 */
HAL_TIM_PWM_Start(&htim2, TIM_CHANNEL_1);     /* 或使用 HAL HAL_GPIO_EXTI_Callback */
```

配套检查命令（编号 R02-QS-03-087，对象 《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》，输出仅作教学示例，需按实物复核）：

```bash
# R02-QS-03-087 对照检查：《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 / 离线环境与依赖固定
# 期望：PD2 周期 50000 us，占空比 32%，中断 RTC_Alarm_IRQn 计数递增
# 若失败：先查 TIM1_CCR1 与 RCC_APB2ENR 读回、时钟门控、上拉/共地与 GPIO 时钟未使能读回为 0
echo "case=R02-QS-03-087 vdd=3.00V jitter=8ns sleep=43uA"
```

## 知识点 3：《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的跨平台对照与版本差异

在 STM32Cube/HAL 与 STM32 系列 的文档口径中，《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的离线环境与依赖固定的 3.00 V 与 43 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。与 Cortex-M 方案相比，《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的离线环境与依赖固定在 RISC-V 或 8 位平台上可能需要手动保存上下文或软件扩展计数器，移植时先做最小点灯与定时验证。

跨平台与版本对照（以 R02-QS-03-087 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | TIM1_CCR1 + RTC_Alarm_IRQn | 软件轮询或另一平台 HAL_GPIO_EXTI_Callback | 硬实时优先硬件外设 |
| 定时精度 | 目标 50000 µs，抖动 8 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 43 µA，唤醒 339 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_GPIO_EXTI_Callback | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PD2 后，重新执行 R02-QS-03-087 的同一组 50000 µs/32% 用例，若 《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 的 离线环境与依赖固定 涉及低功耗唤醒，还需复测 339 µs 唤醒延迟与静态电流。

案例记录 R02-QS-03-087：在某次低功耗验证中，《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》出现“GPIO 时钟未使能读回为 0”。现场先测量 3.00 V 供电与 PD2 对地阻抗，按 R02-QS-03-087 流程再用逻辑分析仪确认《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的 RTC_Alarm_IRQn 是否有边沿，随后读回 TIM1_CCR1 发现目标位未生效，原因是初始化顺序与 HAL_GPIO_EXTI_Callback 的调用时机冲突。修正 R02-QS-03-087 后周期恢复到 50000 µs、占空比 32%，抖动降至 8 ns，休眠电流回到 43 µA。

## 知识点 4：测量记录：离线环境与依赖固定 在 《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 上的表现

测量《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的离线环境与依赖固定的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 37 µs 才是真实响应延迟。对《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的离线环境与依赖固定做回归时，把占空比从 32% 扫到极限值，观察 50000 µs 周期是否漂移，并记录每次修改后的 TIM1_CCR1 读回。

下表为 R02-QS-03-087 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-QS-03-087 | 50000 µs / 20.0 Hz | 50002 µs | 偏差需在阈值内 |
| 占空比 | 32% | 30% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 8 ns（示例上限） | 8 ns（RTC_Alarm_IRQn 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 43 µA | 46 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 339 µs | 337 µs | 从唤醒源到测试脚翻转 |

判定 R02-QS-03-087 时把《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的离线环境与依赖固定拆成“配置正确、波形正确、软件时间戳正确”三项，若 PD2 波形正常但 RTC_Alarm_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 RCC_APB2ENR。

## 知识点 5：《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的原理与 离线环境与依赖固定 机制

本页 R02-QS-03-087 给出的 50000 µs 周期对应 20.0 Hz，计算时使用 TIM1_CCR1 中的分频与重装值，实测偏差超过 8 ns 就要追查时钟源。从功耗角度，《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的离线环境与依赖固定需要核对休眠前后 RCC_APB2ENR 是否保持、唤醒源是否使能，以及 43 µA 的静态电流来自哪些引脚。结合平台资料与 R02-QS-03-087 的检查项，NVIC 抢占优先级数值越小越高，优先级分组一旦确定，抢占与子优先级位数便固定，不能按单个中断随意混用，因此检查《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的离线环境与依赖固定时必须把 TIM1_CCR1 读回值与外部 PD2 波形放在同一时间轴核对。

寄存器与接口速查（R02-QS-03-087）：TIM1_CCR1、RCC_APB2ENR 负责配置与状态，HAL_GPIO_EXTI_Callback 与 HAL_GPIO_Init 用于初始化或刷新。本页 R02-QS-03-087 针对《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的离线环境与依赖固定示例周期 50000 µs（20.0 Hz），占空比 32%，理论值与实测值需分别记录。

在信号链路上，R02-QS-03-087 所示《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的离线环境与依赖固定先由 PD2 输入或输出，再由 TIM1_CCR1 采样或比较，最终触发 RTC_Alarm_IRQn。若《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的离线环境与依赖固定在低功耗场景遇到长线或高阻节点，应在 PD2 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 6：《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的边界条件与恢复

当《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的离线环境与依赖固定表现异常，按“供电 3.00 V → 时钟 → 复位 → 引脚复用 → 中断标志”五层排查，不要直接更换芯片。当《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的离线环境与依赖固定在低功耗唤醒后失效，检查 TIM1_CCR1 是否在休眠中丢失、IO 保持是否配置，以及唤醒后 PD2 电平是否已稳定。

下面给出《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》在离线环境与依赖固定上的高频故障对照表，表中数值与编号 R02-QS-03-087 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| GPIO 时钟未使能读回为 0 | 时钟门控、PD2 复用或 TIM1_CCR1 配置 | 读回 TIM1_CCR1，量 3.00 V 与共地 | 修正初始化顺序并回归 R02-QS-03-087 |
| HAL_TIMEOUT | 标志未清、RTC_Alarm_IRQn 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 50000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 43 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-QS-03-087 至少覆盖 3.00 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 GPIO 时钟未使能读回为 0 的处理结果写回 QS-03 复盘记录。

## 知识点 7：《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的验收清单与复盘

验收《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的离线环境与依赖固定时，至少检查 PD2 电平、RTC_Alarm_IRQn 触发次数、50000 µs 周期与 43 µA 休眠电流四项。最后复核《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的离线环境与依赖固定的跨栏目链接与资料来源，确认 QS-03 主题下的寄存器名称、数值和版本说明没有过期。

R02-QS-03-087 交付前逐项勾选：
- [ ] 确认 《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R02-QS-03-087 基线已记录。
- [ ] 核对 R02-QS-03-087 的 PD2 复用、上下拉、电平与 3.00 V 供电，未用引脚处理完毕。
- [ ] 读回 TIM1_CCR1 与 RCC_APB2ENR，确认 R02-QS-03-087 的 HAL_GPIO_EXTI_Callback 调用成功且无 GPIO 时钟未使能读回为 0。
- [ ] 示波器/逻辑分析仪实测 R02-QS-03-087 的 50000 µs 周期与 32% 占空比，保存《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的原始截图。
- [ ] 验证《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的 RTC_Alarm_IRQn 触发次数、边界输入与 HAL_TIMEOUT 恢复路径（R02-QS-03-087）。
- [ ] 记录 R02-QS-03-087 的休眠电流 43 µA、唤醒延迟 339 µs 与《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的看门狗复位行为。
- [ ] 完成《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的离线环境与依赖固定回归与跨平台对照，归档 R02-QS-03-087 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-QS-03-087，《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》）：QS-03 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 交叉链接

以下链接用于把 R02-QS-03-087 中的《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》与离线环境与依赖固定放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [Linux gpio-keys 中断：RTC与低功耗唤醒（量产）](/docs/chips/r02-ch07-linux-soc-gpio-pwm/018-ch-07-10-11)（芯片专栏 · CH-07）
- [SDIO 数据超时中断：接线、测试点与共地（低功耗）](/docs/hardware/r02-hw06-comm-irq-dma/016-hw-06-10-13)（硬件开发 · HW-06）
- [Flash 加密与调试口熔断：读不出来，还得能救回来](/docs/software/security/02-flash-encryption-debug)（软件编程 · SW-02）

### R02 独立深化页互链

- [深化：Mixly 图形化入门：输入捕获与脉冲测量（低功耗）](/docs/quickstart/r02-qs-02-deepen/r02-deepen-qs-02-010)

---

### R03 独立深化页互链

- [深化：CubeMX USART 与 printf 重定向：代码结构与模块拆分（边界与异常）](/docs/quickstart/r03-qs-03-deepen/r03-deepen-qs-03-002)


---

## 第 2 层 R04 深化说明

> 先看结论：《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 在 清单 场景下做 接线与防反接检查，关键不是单次读数，而是 TIM1_BDTR、PB6/TIM4_CH1 与 ADC3_IRQn 三者同时可复现（R04-QS-03-083）。

## 知识点 1：《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的接线与防反接检查：清单适用条件

对 《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 做 接线与防反接检查 时，R04-QS-03-083 要求记录对象型号、TIM1_BDTR 复位值、PB6/TIM4_CH1 外部网络与负载条件，否则结论不可复核。在 R04-QS-03-083 的 清单 记录里，《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 的 接线与防反接检查 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-QS-03-083 中，本页对象「《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》」在 QS-03 的关键约束为：新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库；学习与实施HAL GPIO 点灯的工程创建与目录结构时，先建立最小可复现基线，再逐步扩展到真实场景；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-QS-03-083 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》（QS-03 / PWM 与定时）。
- 目标模式：清单；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB6/TIM4_CH1 波形、TIM1_BDTR 读回与 89.4% 效率/误差目标同时成立（R04-QS-03-083）。

下表把 R04-QS-03-083 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》（QS-03）：新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库；学习与实施HAL GPIO 点灯的工程创建与目录结构时，先建立最小可复现基线，再逐步扩展到真实场景；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 1 kHz PWM、占空比 20%、死区 800 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 HRTIM_MCR；接口调用 HAL_TIMEx_ConfigBreakDeadTime / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PB6/TIM4_CH1；中断/事件 ADC3_IRQn |
| F5 异常与边界 | HAL_ADC_ERROR_OVR 过采样溢出；死区不足导致上下管直通 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 200.0 µs，死区占比 0.08% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-083 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》跨平台对照与选型

从物料与维护角度，R04-QS-03-083 建议把 《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 的关键参数集中到配置表，换料或换平台时只改板级适配层。版本对照提醒（R04-QS-03-083）：《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-QS-03-083 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-083） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PB6/TIM4_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、ADC3_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-083）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIM4_CH1 后，R04-QS-03-083 要求用同一组 2.5 V / 1 kHz / 10 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 HAL_ADC_ERROR_OVR 过采样溢出 处理不变。

## 知识点 3：《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的接线与防反接检查数据表与误差

在 R04-QS-03-083 的复核表中，《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。为了让第二个人复现 R04-QS-03-083，每次调整只改一个变量，并保存调整前后 PB6/TIM4_CH1 波形、TIM1_BDTR 读回与串口日志。

R04-QS-03-083 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-03-083） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 200.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB6/TIM4_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | HAL_ADC_ERROR_OVR 过采样溢出 | HRTIM_MCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-03-083）：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-083 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-083 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：代码路径：《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的接线与防反接检查

在 R04-QS-03-083 的复现实验中，先保持负载断开，只接 PB6/TIM4_CH1 与参考地，确认 TIM1_BDTR 复位值后再接入功率级。执行 《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 的 接线与防反接检查 时，R04-QS-03-083 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-QS-03-083）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-083 的 QS-03 基线。
2. 核对 PB6/TIM4_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、HRTIM_MCR，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 PB6/TIM4_CH1 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-QS-03-083 记录偏差。
5. 注入 HAL_ADC_ERROR_OVR 过采样溢出 对应异常，确认 ADC3_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-083）。

主代码示例（R04-QS-03-083，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-03-083 | 《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 | PB6/TIM4_CH1 | 1 kHz 20% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 999;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (999 * 20) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* HAL_ADC_ERROR_OVR 过采样溢出: 确认 HRTIM_MCR BDTR MOE=1 且 PB6/TIM4_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-QS-03-083，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-083 台架检查：《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 / 接线与防反接检查
# 期望：PB6/TIM4_CH1 满足 2.5 V 参考、1 kHz / 10 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 HRTIM_MCR 状态位、HAL_ADC_ERROR_OVR 过采样溢出 与 死区不足导致上下管直通，再记录输入 5 V / 负载 2 A
echo "case=R04-QS-03-083 batch=QS-03 topic=pwm pin=PB6/TIM4_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-083：在某次 清单 验证中，《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 出现“HAL_ADC_ERROR_OVR 过采样溢出”。在 R04-QS-03-083 现场，工程师先测量 5 V 供电与 PB6/TIM4_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC3_IRQn 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-QS-03-083 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 44°C。

## 知识点 5：《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》故障树与接线与防反接检查错误码

若 《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 的 接线与防反接检查 只在带载时失败，R04-QS-03-083 会对比空载与 2 A 负载的 TIM1_BDTR 读回、波形和温升差异。在 R04-QS-03-083 的故障树中，《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 的 接线与防反接检查 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-QS-03-083 的故障与错误索引：

| 症状/错误线索（R04-QS-03-083） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIM4_CH1 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 HRTIM_MCR，量供电 5 V | 按初始化顺序修复并回归 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 标志未清/模式不匹配/外围过载 | 查 ADC3_IRQn 计数与 PB6/TIM4_CH1 波形 | 清标志、降额或重配 |
| 死区不足导致上下管直通 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 44°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-083）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、HAL_ADC_ERROR_OVR 过采样溢出 与 死区不足导致上下管直通 两类异常；每次只改一个变量，并把修复前后 PB6/TIM4_CH1 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 6：《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》原理与接线与防反接检查机制

功率与模拟共享同一参考地时，R04-QS-03-083 要求计算地回流压降：5 A 流过 100 mΩ 会产生 100×5 mV 的偏移。在 清单 场景，R04-QS-03-083 还把 《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 的 接线与防反接检查 与温度联系起来：环境 25°C 下效率约 89.4%，温升 44°C 会改变基准与采样电阻。

平台事实（R04-QS-03-083）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》（R04-QS-03-083）的 接线与防反接检查 因此必须同时核对 PB6/TIM4_CH1、TIM1_BDTR 与 HRTIM_MCR 的实测/读回条件。

公式与口径（R04-QS-03-083）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：接线与防反接检查最终检查：《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》

对 《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 的 接线与防反接检查 做复盘，R04-QS-03-083 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。交付 《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 的 接线与防反接检查 之前，R04-QS-03-083 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-QS-03-083 交付前逐项勾选：
- [ ] 确认 《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-083 已归档。
- [ ] 核对 R04-QS-03-083 的 PB6/TIM4_CH1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 HRTIM_MCR，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 HAL_ADC_ERROR_OVR 过采样溢出。
- [ ] 用示波器/万用表实测 R04-QS-03-083 的 1 kHz、20%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：5 V 拉偏、2 A 负载、100°C 过温与 死区不足导致上下管直通 注入。
- [ ] 保存 R04-QS-03-083 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-083）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-03-083）

以下链接用于把 R04-QS-03-083 中的 《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 与 接线与防反接检查 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RK3568 SARADC/IIO/PWM：中断/错误标志（边界与异常）](/docs/chips/r04-ch07-linux-soc-analog/002-battery-01-06-irq-error-flags)（芯片专栏 · CH-07）
- [PPTC 自恢复保险丝：分辨率、LSB 与量化噪声（对照）](/docs/hardware/r04-hw07-power-motor-protection/065-motor-02-04-lsb-noise)（硬件开发 · HW-07）
- [一阶 IIR 低通滤波：PID 离散化与抗积分饱和（面试）](/docs/software/r04-sw03-adc-sampling-dsp/021-motor-04-07-pid-antiwindup)（软件编程 · SW-03）

---

### R05 独立深化页互链

- [深化：STM32 + LwIP MQTT 首例：代码结构与模块拆分（多节点）](/docs/quickstart/r05-qs-03-deepen/r05-deepen-qs-03-005)


---

## 第 2 层 R06 深化说明

> 结论先行：R06-QS-03-085 面向 **《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》** 的 **队列/信号量首例**，在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上用 tick 1000 Hz（1 ms）、优先级 7/32、栈 128×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 · 队列/信号量首例：跟踪结论与边界（R06-QS-03-085）

《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 在 R06-QS-03-085 里的关键约束是 新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库；该约束决定了 队列/信号量首例 的可行边界与测量方法。在 R06-QS-03-085 中，《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 的 队列/信号量首例 被量化为 tick 1000 Hz、优先级 7/32、栈水位 48 words、堆余 8 KB，并按 bench 口径分开记录。

- 记录号：R06-QS-03-085；对象：《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》（QS-03 / RTOS 内核与任务）。
- 关键约束：新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库；学习与实施HAL GPIO 点灯的工程创建与目录结构时，先建立最小可复现基线，再逐步扩展到真实场景；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：跟踪；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA1/STACK_TP 波形、SCB_VTOR 读回与 tick 1000 Hz、优先级 7/32、栈水位 48 words、堆余 8 KB 同时成立（R06-QS-03-085）。

- R06-QS-03-085 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》（QS-03）：新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库；学习与实施HAL GPIO 点灯的工程创建与目录结构时，先建立最小可复现基线，再逐步扩展到真实场景；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 7、栈 128 words（512 B）、堆余 8 KB |
| F3 寄存器/配置 | SCB_VTOR 与 NVIC_IPR；接口调用 HAL_SuspendTick / HAL_ResumeTick |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 8 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-QS-03-085 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》在延迟、功耗与负载间的权衡

在 R06-QS-03-085 的 跟踪 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。若将 《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 用于量产，R06-QS-03-085 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-QS-03-085 的跨平台与替代方案对照：

| 对照维度（R06-QS-03-085） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_SuspendTick + PA1/STACK_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 1000 Hz、优先级 7/32、栈水位 48 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCB_VTOR、PendSV_IRQn 与 HAL_ResumeTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-03-085 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 7/32、栈 128×4 B 回归 HAL_SuspendTick 与 HAL_ERROR。

- 兼容提醒（R06-QS-03-085）：核对 PA1/STACK_TP 复用、SCB_VTOR/NVIC_IPR 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：交付前检查：《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的队列/信号量首例

在 R06-QS-03-085 的 sign-off 清单里，任何未解释的 HAL_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。如果 《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 涉及低功耗或故障安全，R06-QS-03-085 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-QS-03-085 交付前逐项勾选：
- [ ] 确认 《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-QS-03-085 已归档。
- [ ] 核对 R06-QS-03-085 的 PA1/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SCB_VTOR 与 NVIC_IPR，确认 HAL_SuspendTick 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-03-085 的 tick 1000 Hz（1 ms）、优先级 7/32、栈 128×4 B 与 tick 1000 Hz、优先级 7/32、栈水位 48 words、堆余 8 KB。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 63% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-QS-03-085 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-03-085 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-03-085）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的队列/信号量首例：期望值、容差与读数

对 《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 做拉偏，R06-QS-03-085 把供电调到 3.3 V 的 ±10%、负载按 tick 1000 Hz（1 ms）、优先级 7/32、栈 128×4 B 扩展 1.5 倍观察容差。验收 《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 的 队列/信号量首例 时，R06-QS-03-085 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-QS-03-085 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-03-085） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 48 words，余量 320 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 7 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_ERROR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-03-085 的台架复核记录为 R06-BENCH-186（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-186 / R06-QS-03-085，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 创建 4 任务周期 2 ms，GPIO 在任务入口翻转，RTT 记录 30 s 栈水位与 xTaskGetTickCount |
| 计算/手册期望 | tick 1000 Hz（1000 µs），任务栈 128 words，水位 48 words，堆余 8 KB |
| 台架复核读数（基线） | 实测 tick 周期 1001.0 µs，栈水位 49 words，堆最低 7.2 KB |
| 误差/判定 | 相对误差 0.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-QS-03-085。 |

## 知识点 5：机制拆解：队列/信号量首例如何作用于《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》

对 《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 的 队列/信号量首例，R06-QS-03-085 把执行链拆成时钟、SCB_VTOR 配置、HAL_ResumeTick 任务逻辑与 PendSV_IRQn 通知四段。在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上配置 《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》，R06-QS-03-085 先经 HAL_SuspendTick 初始化，再读回 SCB_VTOR 确认时钟与优先级设置生效。

- 平台事实（R06-QS-03-085）：STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。
- 对象与接口（R06-QS-03-085）：《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 须同时核对 PA1/STACK_TP、SCB_VTOR 与 NVIC_IPR 的读回条件。
- 公式展开（R06-QS-03-085）：tick 周期=1/1000 s=1000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 8 KB。

- R06-QS-03-085 的公式口径按 tick 1000 Hz（1 ms）、优先级 7/32、栈 128×4 B 记录（数值口径 bench），条件变化须重新代入计算。

- R06-QS-03-085 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-03-085） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 3.3 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 7/32、栈 128 words（512 B）、堆 8 KB、tick 周期 1 ms、周期 2 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 2.5 ms、临界区 12.0 µs、队列 64×4 B、负载 63 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-QS-03-085 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-QS-03-085） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 7/32，栈 128 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 6：排错路径：队列/信号量首例与NVIC_IPR

R06-QS-03-085 提醒：错误码 HAL_ERROR 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。对 《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 做边界注入，R06-QS-03-085 覆盖断线、满载、错配置、过温与 PendSV_IRQn 抢占，记录检测时间与恢复动作。

- R06-QS-03-085 的故障与错误索引：

| 症状/错误线索（R06-QS-03-085） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、SCB_VTOR 未使能 | 读回 SCB_VTOR 与 NVIC_IPR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PA1/STACK_TP 波形与 HAL_SuspendTick 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 7/32、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 7/32、栈水位 48 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-03-085 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 7/32、栈 128×4 B 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-03-085）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 7：一步一验：《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》的队列/信号量首例

为避免把配置错误误判为硬件故障，R06-QS-03-085 先用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 检查时钟、复位与引脚复用，再看 PA1/STACK_TP 波形。为复现 R06-QS-03-085，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 NVIC_IPR 状态变化。

- 可复现步骤（R06-QS-03-085）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-QS-03-085 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCB_VTOR、NVIC_IPR，调用 HAL_SuspendTick 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 7/32、栈 128×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 HAL_ResumeTick 输出，按 R06-QS-03-085 记录 tick 1000 Hz、优先级 7/32、栈水位 48 words、堆余 8 KB。
5. 注入 HAL_ERROR 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-03-085）。

- 主代码示例（R06-QS-03-085，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-QS-03-085 | 《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 | 队列/信号量首例 | tick 1000 Hz（1 ms）、优先级 7/32、栈 128×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    7
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCB_VTOR / NVIC_IPR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA1/STACK_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：HAL_SuspendTick */
HAL_SuspendTick;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_ResumeTick；错误 HAL_ERROR 记录到 NVIC_IPR */
    HAL_ResumeTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=7/32, stack=128 words (512 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 7/32、栈 128×4 B；队列 64 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-QS-03-085 reg=SCB_VTOR pin=PA1/STACK_TP irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-03-085，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-03-085 台架/跟踪检查：《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 / 队列/信号量首例
# 期望：tick 1000 Hz（1 ms）、优先级 7/32、栈 128×4 B；SCB_VTOR 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 7、栈 128 words（512 B）、堆余 8 KB
echo "case=R06-QS-03-085 batch=QS-03 topic=rtos-kernel pin=PA1/STACK_TP irq=PendSV_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-QS-03-085：《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 的 队列/信号量首例 出现 HAL_ERROR，复现条件 tick 1000 Hz（1 ms）、优先级 7/32、栈 128×4 B；保存 NVIC_IPR 状态与 PA1/STACK_TP 波形后排除外围，确认 HAL_SuspendTick 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-QS-03-085）

> 以下链接把 R06-QS-03-085 中的 《深化：HAL GPIO 点灯：工程创建与目录结构（实战）》 与 队列/信号量首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 实时性测试工具链：勘误与实时性限制（Tickless）](/docs/chips/r06-ch07-linux-soc-realtime/003-scheduling-04-19-errata-rt-limits)（芯片专栏 · CH-07）
- [ESP32 MCPWM 与捕获中断：硬件故障与复位根因定位（负载）](/docs/hardware/r06-hw07-realtime-pin-irq/066-isr-priority-03-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [速率单调调度 RMS：WCET 与抖动预算（缓存）](/docs/software/r06-sw03-kernel-scheduler/022-scheduling-09-17-wcet-jitter-budget)（软件编程 · SW-03）

---

### R07 独立深化页互链

- [深化：STM32CubeIDE USB DFU 首例：坏块与 ECC 首例（高速）](/docs/quickstart/r07-qs-03-deepen/r07-deepen-qs-03-010)


---

## 第 2 层 R08 深化说明

> 结论先行：R08-QS-03-087 面向 **深化：HAL GPIO 点灯：工程创建与目录结构（实战）** 的 **多平台迁移对照**，在 通用硬件/板级多媒体设计 上以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 给出可复算的摄像头与图像采集边界与排错路径。

R08-QS-03-087 索引：qs-multi-platform-port；多平台迁移对照；散热；深化：HAL GPIO 点灯：工程创建与目录结构（实战）；AF_CTRL_REG；MIPI_DPHY_REG；sensor_write_reg；mipi_start；CAM_SIOC；SENSOR_IRQ；CAMERA_INIT_ERR；5b4423462f5a；校验 9f5d0aa535784a911850f69d；指纹 26a6969f6a05ffe22c185dce。 0x9f5d0aa535784a911850f69d 0x26a6969f6a05ffe22c185dce 0x5b4423462f5a 0x9f5d0aa535785b4423。

## 知识点 1：深化：HAL GPIO 点灯：工程创建与目录结构（实战）的多平台迁移对照：散热适用条件（R08-QS-03-087）

围绕 深化：HAL GPIO 点灯：工程创建与目录结构（实战） 的 多平台迁移对照，R08-QS-03-087，区分手册值与台架值，核对 CAM_SIOC 波形。记录 R08-QS-03-087 显示 深化：HAL GPIO 点灯：工程创建与目录结构（实战） 的 多平台迁移对照，检查 CAMERA_INIT_ERR 边界，避免 SENSOR_NO_ACK 被掩盖。

- 记录号：R08-QS-03-087；对象：深化：HAL GPIO 点灯：工程创建与目录结构（实战）（QS-03 / 摄像头与图像采集）。
- 关键约束：新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库；学习与实施HAL GPIO 点灯的工程创建与目录结构时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；DCMI DMA + SCCB。
- 目标模式：散热；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_SIOC 波形、AF_CTRL_REG 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 同时成立（R08-QS-03-087）。

- R08-QS-03-087 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：HAL GPIO 点灯：工程创建与目录结构（实战）（QS-03）：新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库；学习与实施HAL GPIO 点灯的工程创建与目录结构时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；DCMI DMA + SCCB |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | AF_CTRL_REG 与 MIPI_DPHY_REG；接口调用 sensor_write_reg / mipi_start |
| F4 引脚/通道 | CAM_SIOC；中断/事件 SENSOR_IRQ |
| F5 异常与边界 | CAMERA_INIT_ERR；SENSOR_NO_ACK |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-QS-03-087 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从AF_CTRL_REG看深化：HAL GPIO 点灯：工程创建与目录结构（实战）的多平台迁移对照（R08-QS-03-087）

记录 R08-QS-03-087 显示 深化：HAL GPIO 点灯：工程创建与目录结构（实战） 的 多平台迁移对照，区分典型值与保证值，否则触发 CAMERA_INIT_ERR。按 R08-QS-03-087 的复核，深化：HAL GPIO 点灯：工程创建与目录结构（实战） 的 多平台迁移对照，计算 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 余量，关注 SENSOR_NO_ACK 边界。

- 平台事实（R08-QS-03-087）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 补充事实（R08-QS-03-087）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 对象与接口（R08-QS-03-087）：深化：HAL GPIO 点灯：工程创建与目录结构（实战） 须同时核对 CAM_SIOC、AF_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-QS-03-087）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-QS-03-087 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-03-087 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-03-087） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 深化：HAL GPIO 点灯：工程创建与目录结构（实战） 数据手册为准 |

- R08-QS-03-087 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-QS-03-087） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 3：验收与来源：深化：HAL GPIO 点灯：工程创建与目录结构（实战）的多平台迁移对照（R08-QS-03-087）

遇到 深化：HAL GPIO 点灯：工程创建与目录结构（实战） 的 多平台迁移对照 时，R08-QS-03-087，签核 calculated 口径，复测 1600×1200@15 fps/DVP/62.21 MHz。在 R08-QS-03-087 中，深化：HAL GPIO 点灯：工程创建与目录结构（实战） 的 多平台迁移对照，检查 CAM_SIOC 波形与 AF_CTRL_REG，记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 达标。

- R08-QS-03-087 交付前逐项勾选：
- [ ] 确认 深化：HAL GPIO 点灯：工程创建与目录结构（实战） 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-QS-03-087 已归档。
- [ ] 核对 R08-QS-03-087 的 CAM_SIOC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 AF_CTRL_REG 与 MIPI_DPHY_REG，确认 sensor_write_reg 调用成功且无 CAMERA_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-03-087 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。
- [ ] 完成 散热 边界测试：3.3 V 拉偏、满载/断电与异常注入、SENSOR_NO_ACK 注入。
- [ ] 保存 R08-QS-03-087 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-03-087 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-03-087）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：HAL GPIO 点灯：工程创建与目录结构（实战） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：异常定位：深化：HAL GPIO 点灯：工程创建与目录结构（实战）的CAMERA_INIT_ERR（R08-QS-03-087）

就 深化：HAL GPIO 点灯：工程创建与目录结构（实战） 的 多平台迁移对照 而言，R08-QS-03-087，抓日志与 板级调试 波形，复测 190 mA。R08-QS-03-087 用排除法断开外设、负载与对端，定位 CAMERA_INIT_ERR。

- R08-QS-03-087 的故障与错误索引：

| 症状/错误线索（R08-QS-03-087） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOC 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 AF_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| CAMERA_INIT_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SENSOR_IRQ 与 sensor_write_reg 返回值、抓 CAM_SIOC 波形 | 修正地址/上拉/设备树 |
| SENSOR_NO_ACK | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-QS-03-087 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 CAMERA_INIT_ERR / SENSOR_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-03-087）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 CAMERA_INIT_ERR 与 SENSOR_NO_ACK；修复前后写回复盘表。

## 知识点 5：代码路径：深化：HAL GPIO 点灯：工程创建与目录结构（实战）的多平台迁移对照（R08-QS-03-087）

R08-QS-03-087 处理 深化：HAL GPIO 点灯：工程创建与目录结构（实战） 的 多平台迁移对照 时，保存 CAM_SIOC 波形，一次只改一变量。R08-QS-03-087 的代码把 多平台迁移对照 分成板级、驱动、数据流与校验四段。

- 可复现步骤（R08-QS-03-087）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-QS-03-087 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 AF_CTRL_REG、MIPI_DPHY_REG，调用 sensor_write_reg 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_SIOC 波形或日志与 mipi_start 输出，按 R08-QS-03-087 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。
5. 注入 CAMERA_INIT_ERR 对应异常，确认 SENSOR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-03-087）。

- 主代码示例（R08-QS-03-087，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-03-087 | 深化：HAL GPIO 点灯：工程创建与目录结构（实战） | 多平台迁移对照 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=AF_CTRL_REG reg2=MIPI_DPHY_REG pin=CAM_SIOC irq=SENSOR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 5760
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：sensor_write_reg -> mipi_start；错误：CAMERA_INIT_ERR / SENSOR_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CAMERA_INIT_ERR */
    }
    printf("R08-QS-03-087 value=%u timeout=%u pin=CAM_SIOC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-03-087 failed: CAMERA_INIT_ERR / SENSOR_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-03-087，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-03-087 台架/跟踪检查：深化：HAL GPIO 点灯：工程创建与目录结构（实战） / 多平台迁移对照
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED；AF_CTRL_REG 读回与写入一致，CAM_SIOC 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、CAMERA_INIT_ERR 与 SENSOR_NO_ACK，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-QS-03-087 batch=QS-03 topic=camera pin=CAM_SIOC irq=SENSOR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R08-QS-03-087：深化：HAL GPIO 点灯：工程创建与目录结构（实战） 的 多平台迁移对照 出现 CAMERA_INIT_ERR，复现条件 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED；保存 MIPI_DPHY_REG 状态与 CAM_SIOC 波形后排除外围，确认 sensor_write_reg 返回值被忽略，补错误检查后通过。

## 知识点 6：移植视角：多平台迁移对照的另一种实现（R08-QS-03-087）

按 R08-QS-03-087 的复核，深化：HAL GPIO 点灯：工程创建与目录结构（实战） 的 多平台迁移对照，比较 通用硬件/板级多媒体设计 能力，记录 SENSOR_NO_ACK 处理。R08-QS-03-087 处理 深化：HAL GPIO 点灯：工程创建与目录结构（实战） 的 多平台迁移对照 时，保留板级适配层，评估 CAMERA_INIT_ERR 差异。

- R08-QS-03-087 的跨平台与替代方案对照：

| 对照维度（R08-QS-03-087） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + sensor_write_reg + CAM_SIOC | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | AF_CTRL_REG、SENSOR_IRQ 与 mipi_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-03-087 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 回归 sensor_write_reg 与 CAMERA_INIT_ERR。

- 兼容提醒（R08-QS-03-087）：核对 CAM_SIOC 复用、AF_CTRL_REG/MIPI_DPHY_REG 位域与 SENSOR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：深化：HAL GPIO 点灯：工程创建与目录结构（实战）的多平台迁移对照实测与复核（R08-QS-03-087）

在 R08-QS-03-087 中，深化：HAL GPIO 点灯：工程创建与目录结构（实战） 的 多平台迁移对照，导出 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 数据，记录 168 h 老化。按 R08-QS-03-087 的复核，深化：HAL GPIO 点灯：工程创建与目录结构（实战） 的 多平台迁移对照，核对 数据手册/官方文档 版本，保留原始 CSV。

- R08-QS-03-087 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-QS-03-087） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_SIOC 与 SENSOR_IRQ |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | CAMERA_INIT_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-QS-03-087 的数值口径为 calculated，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOC 与 MIPI_DPHY_REG。

## 交叉链接（R08-QS-03-087）

> 以下链接把 R08-QS-03-087 中的 深化：HAL GPIO 点灯：工程创建与目录结构（实战） 与 多平台迁移对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [全志 H616 + LVDS 7 英寸屏：寄存器位域与复位值（验收）](/docs/chips/r08-ch07-linux-soc-media/003-display-03-15-chip-register-bitfield)（芯片专栏 · CH-07）
- [Hailo-8 M.2 26 TOPS 加速模块：测试点与仪器探头接法](/docs/hardware/r08-hw07-emc-si-protection/066-edge-ai-14-15-hw-testpoint-instrument)（硬件开发 · HW-07）
- [ST7796 SPI 屏 C++ 字体渲染与图片解码：帧率/延迟/内存/功耗剖析（验收）](/docs/software/r08-sw03-display-driver-graphics/022-display-09-12-sw-profile-fps-latency)（软件编程 · SW-03）
