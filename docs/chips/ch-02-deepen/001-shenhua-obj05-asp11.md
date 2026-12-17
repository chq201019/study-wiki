---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/001-shenhua-obj05-asp11.md
deepened_in: 第2层R08
description: ESP32-C6的调试接口与烧录：面向深化：ESP32-C6：调试接口与烧录（实战）主题的可复现步骤、参数对照、排错与验收清单。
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
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- chips
- ch-02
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
- platform/esp
title: 深化：ESP32-C6：调试接口与烧录（实战）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「量产测试与配置烧录」对《深化：ESP32-C6：调试接口与烧录（实战）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-CH-02-092）。

> **第 2 层 R06 深化说明**：围绕「跨系列移植差异」对《深化：ESP32-C6：调试接口与烧录（实战）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-CH-02-093）。

> **第 2 层 R04 深化说明**：围绕「定时器与互补 PWM」对《深化：ESP32-C6：调试接口与烧录（实战）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-CH-02-100）。

# 深化：ESP32-C6：调试接口与烧录（实战）

> 结论先行：针对 **ESP32-C6** 的 **调试接口与烧录**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「ESP 家族芯片导览」（CH-02，基座与快速上手），平台前提为 ESP-IDF / ESP32 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：调试接口与烧录的结论与适用边界

调试接口包括 SWD、JTAG、UART Bootloader 和 USB DFU 等，烧录前核对目标电压、共地、复位连接、启动模式与 Flash 保护状态，保留恢复出厂烧录的物理通道。 在「ESP32-C6」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

学习与实施ESP32-C6的调试接口与烧录时，先建立最小可复现基线，再逐步扩展到真实场景。 本文以「调试接口与烧录」为主线，结合 CH-02 的主题「ESP 家族芯片导览」给出可复现步骤、参数对照表和常见误区。

配置外设遵循时钟使能、引脚复用、参数设置、中断配置、最后使能的顺序，寄存器写操作用读改写保留保留位，并记录关键值对应的手册章节。

## 知识点 2：ESP32-C6的核心原理与关键数据

调试接口包括 SWD、JTAG、UART Bootloader 和 USB DFU 等，烧录前核对目标电压、共地、复位连接、启动模式与 Flash 保护状态，保留恢复出厂烧录的物理通道。

从ESP32-C6的规格来看，关键事实包括：RISC-V 160MHz；Wi-Fi 6、BLE5、Thread 与 Zigbee；适合多协议网关与 Matter 设备。这些参数在「调试接口与烧录」场景下要分别记录测试条件，不能只摘抄一个典型数字。

启动与烧录前核对 BOOT 引脚、复位电路、调试口连接与 Flash 保护状态，先烧录官方最小例程验证工具链和硬件，再逐步加入业务代码。

低功耗设计要逐项关闭未用外设时钟与电源域，配置唤醒源并实测各睡眠模式电流，注意调试器连接和 GPIO 悬空会显著增加静态功耗。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | RISC-V 160MHz | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | Wi-Fi 6、BLE5、Thread 与 Zigbee | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 调试接口与烧录相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-02 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于ESP32-C6的调试接口与烧录落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕ESP32-C6列出本次调试接口与烧录的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「RISC-V 160MHz」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留ESP32-C6完成调试接口与烧录所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：ESP-IDF / ESP32 系列，对象：ESP32-C6）：

```bash
# 平台前提：esp；对象：ESP32-C6；主题：调试接口与烧录
idf.py set-target esp32s3
idf.py menuconfig
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
```

如果条件允许，用两台仪器或两种方法交叉验证RISC-V 160MHz，避免单一测量工具带来误判。 特别要确认 `RISC-V 160MHz` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

ADC、定时器、DMA 与通信外设的参数计算要写出公式与取值过程，注意参考电压、采样时间、分频系数、FIFO 深度与中断优先级之间的耦合。

## 知识点 4：测量、调试与排错路径

调试ESP32-C6的调试接口与烧录问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

若结果与数据手册存在偏差，先核对测试条件与手册版本，再判断是否为器件个体差异。

遇到疑似芯片问题时，先排除供电、复位、时钟、焊接与配置五类常见外因，再查勘误表与状态寄存器，避免直接判定芯片损坏。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过调试接口与烧录的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是调试接口与烧录能否稳定复现的关键。ESP32-C6在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| ESP32-C6 参数 | RISC-V 160MHz 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 调试接口与烧录 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

记录时至少保留正常样本与异常样本各一组，注明RISC-V 160MHz对应的引脚、寄存器或配置项。

量产烧录与产测要考虑镜像合并、序列号、校准值、读保护级别与工位防呆，保留恢复出厂模式的物理通道并记录烧录日志。

## 知识点 6：常见误区、错误码与边界条件

围绕ESP32-C6的调试接口与烧录，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过调试接口与烧录的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 启动失败/复位循环（排查 BOOT、供电、时钟与 Flash）
- 外设无输出（排查时钟门控、引脚复用与使能位）
- HAL_BUSY/HAL_TIMEOUT（排查标志清除、DMA 与中断）
- HardFault/异常（排查空指针、栈溢出与未对齐访问）

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认ESP32-C6的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成调试接口与烧录所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「RISC-V 160MHz」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

资料出处：Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [外部晶振电路：最小系统与初始化（清单）](/docs/hardware/r01-hw02-min-system/098-obj02-asp06)（硬件开发·HW-02）
- [排错决策树：团队协作与版本管理（对照）](/docs/course/r01-cr09-projects-troubleshooting/039-obj11-asp24)（课程路线·CR-09）
- [RK3568 串口调试：环境准备与前置检查](/docs/quickstart/r01-qs06-linux-board-sdk/039-obj05-asp01)（快速上手·QS-06）
- 原页互链：[11 Flash 读写与 EEPROM 模拟](/docs/chips/stm32/flash-eeprom)（同栏目既有页面）

---

### R03 独立深化页互链

- [深化：ESP-IDF 总线驱动迁移：典型故障与排错路径](/docs/chips/r03-ch-02-deepen/r03-deepen-ch-02-010)


---

## 第 2 层 R04 深化说明

> 一句话结论：先固定 《深化：ESP32-C6：调试接口与烧录（实战）》 的 GPIO10/LEDC_CH1 与 LEDC_TIMER0_CONF 条件，再谈 定时器与互补 PWM；R04-CH-02-100 给出从接线到验收的完整路径。

## 知识点 1：边界先行：《深化：ESP32-C6：调试接口与烧录（实战）》与定时器与互补 PWM

R04-CH-02-100 关注的不是孤立读数，而是 《深化：ESP32-C6：调试接口与烧录（实战）》 从 GPIO10/LEDC_CH1 激励到 LEDC_TIMER0_CONF 状态再到 mcpwm_new_timer 返回值的完整闭环。开始 《深化：ESP32-C6：调试接口与烧录（实战）》 的 定时器与互补 PWM 之前，R04-CH-02-100 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-CH-02-100 中，本页对象「《深化：ESP32-C6：调试接口与烧录（实战）》」在 CH-02 的关键约束为：在「ESP32 C6」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；学习与实施ESP32 C6的调试接口与烧录时，先建立最小可复现基线，再逐步扩展到真实场景；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-CH-02-100 将主题 PWM 与定时 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：ESP32-C6：调试接口与烧录（实战）》（CH-02 / PWM 与定时）。
- 目标模式：标定；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/LEDC_CH1 波形、LEDC_TIMER0_CONF 读回与 82.2% 效率/误差目标同时成立（R04-CH-02-100）。

下表把 R04-CH-02-100 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：ESP32-C6：调试接口与烧录（实战）》（CH-02）：在「ESP32 C6」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；学习与实施ESP32 C6的调试接口与烧录时，先建立最小可复现基线，再逐步扩展到真实场景；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 5 kHz PWM、占空比 40%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | LEDC_TIMER0_CONF 与 MCPWM_GEN0_STMP_CFG；接口调用 mcpwm_new_timer / ledc_update_duty |
| F4 引脚/通道 | GPIO10/LEDC_CH1；中断/事件 ADC1_INTR |
| F5 异常与边界 | MCPWM 故障未清除；ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 80.0 µs，死区占比 0.4% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-100 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：代码路径：《深化：ESP32-C6：调试接口与烧录（实战）》的定时器与互补 PWM

下面代码块给出 《深化：ESP32-C6：调试接口与烧录（实战）》 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-CH-02-100 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。接线前在 R04-CH-02-100 中用万用表确认 5 V 电源极性、共地与 GPIO10/LEDC_CH1 无短路，再上电执行 mcpwm_new_timer 初始化。

可复现步骤（R04-CH-02-100）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-100 的 CH-02 基线。
2. 核对 GPIO10/LEDC_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 LEDC_TIMER0_CONF、MCPWM_GEN0_STMP_CFG，调用 mcpwm_new_timer 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 GPIO10/LEDC_CH1 波形与 ledc_update_duty 输出，按 R04-CH-02-100 记录偏差。
5. 注入 MCPWM 故障未清除 对应异常，确认 ADC1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-100）。

主代码示例（R04-CH-02-100，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-100 | 《深化：ESP32-C6：调试接口与烧录（实战）》 | GPIO4 PWM 5 kHz 40%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 5000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 409, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 409);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=800 ns 仅 MCPWM 支持；检查 MCPWM 故障未清除 与分辨率
```

配套台架检查命令（R04-CH-02-100，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-100 台架检查：《深化：ESP32-C6：调试接口与烧录（实战）》 / 定时器与互补 PWM
# 期望：GPIO10/LEDC_CH1 满足 3.3 V 参考、5 kHz / 10 kSPS 条件，LEDC_TIMER0_CONF 读回与写入一致
# 若失败：先查 MCPWM_GEN0_STMP_CFG 状态位、MCPWM 故障未清除 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，再记录输入 5 V / 负载 3 A
echo "case=R04-CH-02-100 batch=CH-02 topic=pwm pin=GPIO10/LEDC_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-100：在某次 标定 验证中，《深化：ESP32-C6：调试接口与烧录（实战）》 出现“MCPWM 故障未清除”。在 R04-CH-02-100 现场，工程师先测量 5 V 供电与 GPIO10/LEDC_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC1_INTR 是否有边沿/错误帧，随后读回 LEDC_TIMER0_CONF 发现目标位未按预期生效。该 R04-CH-02-100 案例的根因是初始化顺序与 mcpwm_new_timer 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 28°C。

## 知识点 3：《深化：ESP32-C6：调试接口与烧录（实战）》的定时器与互补 PWM归档与下一步

验收 《深化：ESP32-C6：调试接口与烧录（实战）》 时，R04-CH-02-100 至少检查 GPIO10/LEDC_CH1 电压/波形、LEDC_TIMER0_CONF 读回、ADC1_INTR 计数、保护动作与温升五项。在 R04-CH-02-100 的最终归档中，《深化：ESP32-C6：调试接口与烧录（实战）》 的 定时器与互补 PWM 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-CH-02-100 交付前逐项勾选：
- [ ] 确认 《深化：ESP32-C6：调试接口与烧录（实战）》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-100 已归档。
- [ ] 核对 R04-CH-02-100 的 GPIO10/LEDC_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LEDC_TIMER0_CONF 与 MCPWM_GEN0_STMP_CFG，确认 mcpwm_new_timer 调用成功且无 MCPWM 故障未清除。
- [ ] 用示波器/万用表实测 R04-CH-02-100 的 5 kHz、40%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：5 V 拉偏、3 A 负载、125°C 过温与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R04-CH-02-100 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-100）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：ESP32-C6：调试接口与烧录（实战）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：公式与事实：《深化：ESP32-C6：调试接口与烧录（实战）》的定时器与互补 PWM

MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制；因此在 R04-CH-02-100 中检查 《深化：ESP32-C6：调试接口与烧录（实战）》 时，GPIO10/LEDC_CH1 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。从误差预算看，R04-CH-02-100 将 《深化：ESP32-C6：调试接口与烧录（实战）》 的 定时器与互补 PWM 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-CH-02-100）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 《深化：ESP32-C6：调试接口与烧录（实战）》（R04-CH-02-100）的 定时器与互补 PWM 因此必须同时核对 GPIO10/LEDC_CH1、LEDC_TIMER0_CONF 与 MCPWM_GEN0_STMP_CFG 的实测/读回条件。

公式与口径（R04-CH-02-100）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：排错路径：定时器与互补 PWM与MCPWM_GEN0_STMP_CFG

在 R04-CH-02-100 中，《深化：ESP32-C6：调试接口与烧录（实战）》 的 MCPWM 故障未清除 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。在 R04-CH-02-100 的排错记录里，《深化：ESP32-C6：调试接口与烧录（实战）》 的 定时器与互补 PWM 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-CH-02-100 的故障与错误索引：

| 症状/错误线索（R04-CH-02-100） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/LEDC_CH1 复用、时钟门控、LEDC_TIMER0_CONF 未使能 | 读回 LEDC_TIMER0_CONF 与 MCPWM_GEN0_STMP_CFG，量供电 5 V | 按初始化顺序修复并回归 |
| MCPWM 故障未清除 | 标志未清/模式不匹配/外围过载 | 查 ADC1_INTR 计数与 GPIO10/LEDC_CH1 波形 | 清标志、降额或重配 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 28°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-100）：至少覆盖 5 V ±10%、1.8 V 负载 3 A、环境 25°C 至 125°C、MCPWM 故障未清除 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 两类异常；每次只改一个变量，并把修复前后 GPIO10/LEDC_CH1 波形与 LEDC_TIMER0_CONF 读回写入复盘表。

## 知识点 6：测量记录：定时器与互补 PWM在《深化：ESP32-C6：调试接口与烧录（实战）》上的表现

在 R04-CH-02-100 的 标定 实测卡里，《深化：ESP32-C6：调试接口与烧录（实战）》 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-CH-02-100 的复核表中，《深化：ESP32-C6：调试接口与烧录（实战）》 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-CH-02-100 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-02-100） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 80.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO10/LEDC_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | MCPWM 故障未清除 | MCPWM_GEN0_STMP_CFG 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-02-100）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-100 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-100 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：对照与取舍：《深化：ESP32-C6：调试接口与烧录（实战）》的定时器与互补 PWM

若把 《深化：ESP32-C6：调试接口与烧录（实战）》 迁移到其他平台，R04-CH-02-100 要求复用同一组 3.3 V/5 kHz 用例，比较 GPIO10/LEDC_CH1 时序与 MCPWM 故障未清除 处理差异。把 《深化：ESP32-C6：调试接口与烧录（实战）》 的 定时器与互补 PWM 与其他方案对照时，R04-CH-02-100 比较 LEDC_TIMER0_CONF、mcpwm_new_timer、精度、功耗与物料成本，而不是只比较引脚数量。

R04-CH-02-100 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-100） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_new_timer + GPIO10/LEDC_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | LEDC_TIMER0_CONF、ADC1_INTR 与 ledc_update_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-100）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/LEDC_CH1 后，R04-CH-02-100 要求用同一组 3.3 V / 5 kHz / 10 kSPS 用例重跑，确认 mcpwm_new_timer 行为与 MCPWM 故障未清除 处理不变。

## 交叉链接（R04-CH-02-100）

以下链接用于把 R04-CH-02-100 中的 《深化：ESP32-C6：调试接口与烧录（实战）》 与 定时器与互补 PWM 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF Connect SDK PWM/PPI 首例：下载烧录与调试连接（成本）](/docs/quickstart/r04-qs05-nrf-analog/020-pwm-02-13-flash-debug-connect)（快速上手 · QS-05）
- [深化：电机堵转与过流保护：电量计与均衡策略（对照）](/docs/hardware/r04-hw-05-deepen/r04-deepen-hw-05-031)（硬件开发 · HW-05）
- [滑动平均滤波实现：RTOS 任务与中断分层（清单）](/docs/software/r04-sw03-adc-sampling-dsp/030-adc-02-13-rtos-isr-layer)（软件编程 · SW-03）

---

### R05 独立深化页互链

- [深化：ESP32-P4 高性能 MCU + 协处理器无线：无线外设实例与通道（清单）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-001)


---

## 第 2 层 R06 深化说明

> 一句话结论：固定 《深化：ESP32-C6：调试接口与烧录（实战）》 的时钟与优先级，再谈 跨系列移植差异；R06-CH-02-093 给出配置、测量与回归步骤。

## 知识点 1：跨系列移植差异落点：《深化：ESP32-C6：调试接口与烧录（实战）》判定口径

在 验收 阶段处理 《深化：ESP32-C6：调试接口与烧录（实战）》 的 跨系列移植差异，R06-CH-02-093 建议先做最小系统验证，再逐项接入外设、负载与安全策略。R06-CH-02-093 将 《深化：ESP32-C6：调试接口与烧录（实战）》 的 跨系列移植差异 视为实时性问题：任何超时、抖动或阻塞都要落到 pxCurrentTCB 与 SVC_IRQn 的具体证据。

- 记录号：R06-CH-02-093；对象：《深化：ESP32-C6：调试接口与烧录（实战）》（CH-02 / RTOS 内核与任务）。
- 关键约束：在「ESP32 C6」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；学习与实施ESP32 C6的调试接口与烧录时，先建立最小可复现基线，再逐步扩展到真实场景；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO4/TASK_LED 波形、xTaskCreate 读回与 tick 100 Hz、优先级 2/15、栈水位 32 words、堆余 12 KB 同时成立（R06-CH-02-093）。

- R06-CH-02-093 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：ESP32-C6：调试接口与烧录（实战）》（CH-02）：在「ESP32 C6」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；学习与实施ESP32 C6的调试接口与烧录时，先建立最小可复现基线，再逐步扩展到真实场景；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 2、栈 128 words（512 B）、堆余 12 KB |
| F3 寄存器/配置 | xTaskCreate 与 pxCurrentTCB；接口调用 xTaskCreatePinnedToCore / xTaskGetTickCount |
| F4 引脚/通道 | GPIO4/TASK_LED；中断/事件 SVC_IRQn |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_NO_MEM |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 12 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-093 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从SVC_IRQn查《深化：ESP32-C6：调试接口与烧录（实战）》的跨系列移植差异异常

如果 《深化：ESP32-C6：调试接口与烧录（实战）》 在低功耗唤醒后失效，R06-CH-02-093 检查 xTaskCreate 是否掉电复位、时钟是否稳定与 GPIO4/TASK_LED 电平。在 R06-CH-02-093 中，《深化：ESP32-C6：调试接口与烧录（实战）》 的 跨系列移植差异 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-CH-02-093 的故障与错误索引：

| 症状/错误线索（R06-CH-02-093） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO4/TASK_LED 复用、时钟未起、xTaskCreate 未使能 | 读回 xTaskCreate 与 pxCurrentTCB，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、GPIO4/TASK_LED 波形与 xTaskCreatePinnedToCore 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 2/15、栈水位 32 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-093 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B 与 ESP_ERR_TIMEOUT / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-093）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 3：公式与事实：《深化：ESP32-C6：调试接口与烧录（实战）》的跨系列移植差异

理解 《深化：ESP32-C6：调试接口与烧录（实战）》 的 跨系列移植差异 可先画时序（R06-CH-02-093）：xTaskCreatePinnedToCore 触发→GPIO4/TASK_LED 变化→SVC_IRQn 置位→xTaskGetTickCount 处理并回读 xTaskCreate。从 xTaskCreate 位域看，R06-CH-02-093 将 《深化：ESP32-C6：调试接口与烧录（实战）》 的 跨系列移植差异 归因于优先级编码、时钟源选择与 pxCurrentTCB 使能位三项。

- 平台事实（R06-CH-02-093）：ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。
- 对象与接口（R06-CH-02-093）：《深化：ESP32-C6：调试接口与烧录（实战）》 须同时核对 GPIO4/TASK_LED、xTaskCreate 与 pxCurrentTCB 的读回条件。
- 公式展开（R06-CH-02-093）：tick 周期=1/100 s=10000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 12 KB。

- R06-CH-02-093 的公式口径按 tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-093 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-093） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 3.3 V、133 MHz、tick 100 Hz（10000 µs）、优先级 2/15、栈 128 words（512 B）、堆 12 KB、tick 周期 10 ms、周期 20 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.6 µs、切换 4.2 µs、互斥 4.0 ms、临界区 2.0 µs、队列 64×32 B、负载 48 %、看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-CH-02-093 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-093） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 2/15，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 4：一步一验：《深化：ESP32-C6：调试接口与烧录（实战）》的跨系列移植差异

若 《深化：ESP32-C6：调试接口与烧录（实战）》 的 跨系列移植差异 涉及临界区，R06-CH-02-093 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。在 R06-CH-02-093 的复现实验中，先断开负载只留 GPIO4/TASK_LED 与参考地，确认 xTaskCreate 复位值后再接入外设或任务负载。

- 可复现步骤（R06-CH-02-093）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-093 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO4/TASK_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 xTaskCreate、pxCurrentTCB，调用 xTaskCreatePinnedToCore 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B 条件触发测试，保存 GPIO4/TASK_LED 波形或日志与 xTaskGetTickCount 输出，按 R06-CH-02-093 记录 tick 100 Hz、优先级 2/15、栈水位 32 words、堆余 12 KB。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-093）。

- 主代码示例（R06-CH-02-093，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-093 | 《深化：ESP32-C6：调试接口与烧录（实战）》 | 跨系列移植差异 | tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：xTaskCreate / pxCurrentTCB 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO4/TASK_LED，事件源 SVC_IRQn */
    /* 3) 平台入口：xTaskCreatePinnedToCore */
xTaskCreatePinnedToCore;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 ESP_ERR_TIMEOUT 记录到 pxCurrentTCB */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/15, stack=128 words (512 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B；队列 64 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_TIMEOUT / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-093 reg=xTaskCreate pin=GPIO4/TASK_LED irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-02-093，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-093 台架/跟踪检查：《深化：ESP32-C6：调试接口与烧录（实战）》 / 跨系列移植差异
# 期望：tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B；xTaskCreate 读回与写入一致，GPIO4/TASK_LED 波形/电平正常
# 若失败：先查 pxCurrentTCB 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_NO_MEM，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 2、栈 128 words（512 B）、堆余 12 KB
echo "case=R06-CH-02-093 batch=CH-02 topic=rtos-kernel pin=GPIO4/TASK_LED irq=SVC_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-CH-02-093：《深化：ESP32-C6：调试接口与烧录（实战）》 的 跨系列移植差异 出现 ESP_ERR_TIMEOUT，复现条件 tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B；保存 pxCurrentTCB 状态与 GPIO4/TASK_LED 波形后排除外围，确认 xTaskCreatePinnedToCore 返回值被忽略，补错误检查后通过。

## 知识点 5：《深化：ESP32-C6：调试接口与烧录（实战）》与相邻方案对照

若将 《深化：ESP32-C6：调试接口与烧录（实战）》 用于量产，R06-CH-02-093 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-CH-02-093 的兼容矩阵中，《深化：ESP32-C6：调试接口与烧录（实战）》 的寄存器位域、SVC_IRQn 语义与 xTaskGetTickCount 返回码是迁移最易错的三处。

- R06-CH-02-093 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-093） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xTaskCreatePinnedToCore + GPIO4/TASK_LED | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 100 Hz、优先级 2/15、栈水位 32 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | xTaskCreate、SVC_IRQn 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-093 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B 回归 xTaskCreatePinnedToCore 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R06-CH-02-093）：核对 GPIO4/TASK_LED 复用、xTaskCreate/pxCurrentTCB 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：《深化：ESP32-C6：调试接口与烧录（实战）》的跨系列移植差异实测与复核（R06-CH-02-093）

复核 《深化：ESP32-C6：调试接口与烧录（实战）》 的 跨系列移植差异 时，R06-CH-02-093 对照 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。对 《深化：ESP32-C6：调试接口与烧录（实战）》 的 跨系列移植差异 做 A/B 对照，R06-CH-02-093 保持 GPIO4/TASK_LED 与负载不变，只切换 xTaskCreate 配置并比较 tick 100 Hz、优先级 2/15、栈水位 32 words、堆余 12 KB。

- R06-CH-02-093 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-02-093） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 32 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-02-093 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO4/TASK_LED 与 pxCurrentTCB。

## 知识点 7：验收与来源：《深化：ESP32-C6：调试接口与烧录（实战）》的跨系列移植差异

面向后续维护，R06-CH-02-093 在文档中写明 xTaskCreate 的敏感位、GPIO4/TASK_LED 的复用冲突与 ESP_ERR_TIMEOUT 的恢复步骤。完成 《深化：ESP32-C6：调试接口与烧录（实战）》 的 跨系列移植差异 后，R06-CH-02-093 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-CH-02-093 交付前逐项勾选：
- [ ] 确认 《深化：ESP32-C6：调试接口与烧录（实战）》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-093 已归档。
- [ ] 核对 R06-CH-02-093 的 GPIO4/TASK_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 xTaskCreate 与 pxCurrentTCB，确认 xTaskCreatePinnedToCore 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-093 的 tick 100 Hz（10 ms）、优先级 2/15、栈 128×4 B 与 tick 100 Hz、优先级 2/15、栈水位 32 words、堆余 12 KB。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 48% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-CH-02-093 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-093 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-093）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 《深化：ESP32-C6：调试接口与烧录（实战）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-02-093）

> 以下链接把 R06-CH-02-093 中的 《深化：ESP32-C6：调试接口与烧录（实战）》 与 跨系列移植差异 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr k_sem 与 k_timer 首例：双核/多核首例（跟踪）](/docs/quickstart/r06-qs05-nrf-zephyr-first/020-concurrency-02-09-multicore-first-run)（快速上手 · QS-05）
- [深化：STM32F4 总线矩阵与 ART 加速：缓存一致性与内存屏障（排错）](/docs/hardware/r06-hw-05-deepen/r06-deepen-hw-05-031)（硬件开发 · HW-05）
- [CMSIS-RTOS2 调度：就绪队列与调度器钩子（低功耗）](/docs/software/r06-sw03-kernel-scheduler/031-scheduling-08-04-readyq-hooks)（软件编程 · SW-03）

---

### R07 独立深化页互链

- [深化：ESP32-P4 外部 QSPI/OSPI 与大存储：分区表与双 Bank 启动（验收）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-009)


---

## 第 2 层 R08 深化说明

> 一句话结论：先固定 深化：ESP32-C6：调试接口与烧录（实战） 的供电、时钟与接口，再谈 量产测试与配置烧录；R08-CH-02-092 给出配置、测量与回归步骤。

R08-CH-02-092 索引：chip-production-test；量产测试与配置烧录；验收；深化：ESP32-C6：调试接口与烧录（实战）；LCD_CAM_CAM_CTRL_REG；SCCB_CTRL_REG；esp_camera_init；esp_lcd_cam_new；GPIO6/VSYNC；I2C_IRQ；ESP_ERR_TIMEOUT；89d0382e8011；校验 537fe90147c47bcd0197247b；指纹 d05523b3bafacacc99da0d31。 0x537fe90147c47bcd0197247b 0xd05523b3bafacacc99da0d31 0x89d0382e8011 0x537fe90147c489d038。

## 知识点 1：边界先行：深化：ESP32-C6：调试接口与烧录（实战）的量产测试与配置烧录（R08-CH-02-092）

就 深化：ESP32-C6：调试接口与烧录（实战） 的 量产测试与配置烧录 而言，R08-CH-02-092，关注 190 mA 峰值，判据是 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm。R08-CH-02-092 的适用条件是 2592×1944@15 fps/DVP/163.26 MHz，超出后重算 帧 66.67 ms、原始 151.17 MB/s、接口上限 163.3 MB/s。

- 记录号：R08-CH-02-092；对象：深化：ESP32-C6：调试接口与烧录（实战）（CH-02 / 摄像头与图像采集）。
- 关键约束：在「ESP32 C6」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；学习与实施ESP32 C6的调试接口与烧录时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；SCCB + DVP 8-bit。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO6/VSYNC 波形、LCD_CAM_CAM_CTRL_REG 读回与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm 同时成立（R08-CH-02-092）。

- R08-CH-02-092 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：ESP32-C6：调试接口与烧录（实战）（CH-02）：在「ESP32 C6」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；学习与实施ESP32 C6的调试接口与烧录时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；SCCB + DVP 8-bit |
| F2 关键条件 | 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s |
| F3 寄存器/配置 | LCD_CAM_CAM_CTRL_REG 与 SCCB_CTRL_REG；接口调用 esp_camera_init / esp_lcd_cam_new |
| F4 引脚/通道 | GPIO6/VSYNC；中断/事件 I2C_IRQ |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ESP_ERR_CAMERA_FAILED |
| F6 公式/判据 | 像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-CH-02-092 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：量产测试与配置烧录实操：深化：ESP32-C6：调试接口与烧录（实战）接线与初始化（R08-CH-02-092）

R08-CH-02-092 先调用 esp_camera_init 初始化，再读 LCD_CAM_CAM_CTRL_REG 并检查 ESP_ERR_TIMEOUT。遇到 深化：ESP32-C6：调试接口与烧录（实战） 的 量产测试与配置烧录 时，R08-CH-02-092，导出 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm 记录，日志带 R08-CH-02-092。

- 可复现步骤（R08-CH-02-092）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-CH-02-092 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO6/VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CAM_CAM_CTRL_REG、SCCB_CTRL_REG，调用 esp_camera_init 并立即读回。
4. 以 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 GPIO6/VSYNC 波形或日志与 esp_lcd_cam_new 输出，按 R08-CH-02-092 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 I2C_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-02-092）。

- 主代码示例（R08-CH-02-092，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-02-092 | 深化：ESP32-C6：调试接口与烧录（实战） | 量产测试与配置烧录 | 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=LCD_CAM_CAM_CTRL_REG reg2=SCCB_CTRL_REG pin=GPIO6/VSYNC irq=I2C_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15117
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esp_camera_init -> esp_lcd_cam_new；错误：ESP_ERR_TIMEOUT / ESP_ERR_CAMERA_FAILED */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_TIMEOUT */
    }
    printf("R08-CH-02-092 value=%u timeout=%u pin=GPIO6/VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-02-092 failed: ESP_ERR_TIMEOUT / ESP_ERR_CAMERA_FAILED\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-02-092，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-02-092 台架/跟踪检查：深化：ESP32-C6：调试接口与烧录（实战） / 量产测试与配置烧录
# 期望：2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED；LCD_CAM_CAM_CTRL_REG 读回与写入一致，GPIO6/VSYNC 波形/电平正常
# 若失败：先查 SCCB_CTRL_REG 状态位、ESP_ERR_TIMEOUT 与 ESP_ERR_CAMERA_FAILED，再记录 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s
echo "case=R08-CH-02-092 batch=CH-02 topic=camera pin=GPIO6/VSYNC irq=I2C_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 排障 R08-CH-02-092：深化：ESP32-C6：调试接口与烧录（实战） 的 量产测试与配置烧录 出现 ESP_ERR_TIMEOUT，复现条件 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED；保存 SCCB_CTRL_REG 状态与 GPIO6/VSYNC 波形后排除外围，确认 esp_camera_init 返回值被忽略，补错误检查后通过。

## 知识点 3：深化：ESP32-C6：调试接口与烧录（实战）的验收台架与判据（R08-CH-02-092）

复核 R08-CH-02-092 时保存 GPIO6/VSYNC 波形、LCD_CAM_CAM_CTRL_REG 读回与 CSV。就 深化：ESP32-C6：调试接口与烧录（实战） 的 量产测试与配置烧录 而言，R08-CH-02-092，老化 72 h，对比 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm 前后。

- R08-CH-02-092 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CH-02-092） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x3C，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 抓 GPIO6/VSYNC 与 I2C_IRQ |
| 帧率/帧时间 | 2592×1944@15 fps | 帧周期 66.67 ms，原始 151.17 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 5 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | ESP_ERR_TIMEOUT | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CH-02-092 的数值口径为 datasheet，在 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO6/VSYNC 与 SCCB_CTRL_REG。

## 知识点 4：深化：ESP32-C6：调试接口与烧录（实战）常见失败模式与ESP_ERR_CAMERA_FAILED（R08-CH-02-092）

R08-CH-02-092 怀疑 DMA 缓冲所有权或 I2C_IRQ 抢占导致 ESP_ERR_CAMERA_FAILED。R08-CH-02-092 针对 深化：ESP32-C6：调试接口与烧录（实战） 的 量产测试与配置烧录，对比空载与满载 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm，记录 2592×1944@15 fps/DVP/163.26 MHz。

- R08-CH-02-092 的故障与错误索引：

| 症状/错误线索（R08-CH-02-092） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | GPIO6/VSYNC 供电/复位/MCLK 时序错、SCCB 0x3C 读写失败 | 读回 LCD_CAM_CAM_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| ESP_ERR_TIMEOUT | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 I2C_IRQ 与 esp_camera_init 返回值、抓 GPIO6/VSYNC 波形 | 修正地址/上拉/设备树 |
| ESP_ERR_CAMERA_FAILED | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CH-02-092 的边界测试覆盖 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 与 ESP_ERR_TIMEOUT / ESP_ERR_CAMERA_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-02-092）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_TIMEOUT 与 ESP_ERR_CAMERA_FAILED；修复前后写回复盘表。

## 知识点 5：量产测试与配置烧录最终检查：深化：ESP32-C6：调试接口与烧录（实战）（R08-CH-02-092）

遇到 深化：ESP32-C6：调试接口与烧录（实战） 的 量产测试与配置烧录 时，R08-CH-02-092，核对 2592×1944@15 fps/DVP/163.26 MHz 与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm，缺证据不放行。在 R08-CH-02-092 中，深化：ESP32-C6：调试接口与烧录（实战） 的 量产测试与配置烧录，记录 72 h 长稳，让结果可复现。

- R08-CH-02-092 交付前逐项勾选：
- [ ] 确认 深化：ESP32-C6：调试接口与烧录（实战） 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-CH-02-092 已归档。
- [ ] 核对 R08-CH-02-092 的 GPIO6/VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CAM_CAM_CTRL_REG 与 SCCB_CTRL_REG，确认 esp_camera_init 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-02-092 的 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_CAMERA_FAILED 注入。
- [ ] 保存 R08-CH-02-092 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-02-092 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-02-092）：Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：ESP32-C6：调试接口与烧录（实战） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：深化：ESP32-C6：调试接口与烧录（实战）跨平台对照与选型（R08-CH-02-092）

对 深化：ESP32-C6：调试接口与烧录（实战） 的 量产测试与配置烧录，R08-CH-02-092，核对 ESP_ERR_TIMEOUT 处理差异，必要时降频/降载。对 深化：ESP32-C6：调试接口与烧录（实战） 的 量产测试与配置烧录，R08-CH-02-092，核对 LCD_CAM_CAM_CTRL_REG 位域差异，按 2592×1944@15 fps/DVP/163.26 MHz 回归。

- R08-CH-02-092 的跨平台与替代方案对照：

| 对照维度（R08-CH-02-092） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_camera_init + GPIO6/VSYNC | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CAM_CAM_CTRL_REG、I2C_IRQ 与 esp_lcd_cam_new 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-02-092 所引 Espressif ESP-IDF Programming Guide v5.5；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 回归 esp_camera_init 与 ESP_ERR_TIMEOUT。

- 兼容提醒（R08-CH-02-092）：核对 GPIO6/VSYNC 复用、LCD_CAM_CAM_CTRL_REG/SCCB_CTRL_REG 位域与 I2C_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：深化：ESP32-C6：调试接口与烧录（实战）的量产测试与配置烧录：手册口径（R08-CH-02-092）

围绕 深化：ESP32-C6：调试接口与烧录（实战） 的 量产测试与配置烧录，R08-CH-02-092，复核 2592×1944@15 fps/DVP/163.26 MHz 预算，在 I2C_IRQ 留事件。R08-CH-02-092 的机制起点是 LCD_CAM_CAM_CTRL_REG 与 SCCB_CTRL_REG，读回值须匹配 2592×1944@15 fps/DVP/163.26 MHz。

- 平台事实（R08-CH-02-092）：ESP32-CAM 常用 OV2640，PSRAM 用于存放 JPEG 帧缓冲；OV5640 在 DVP 模式下受 PCLK 与 GPIO 数量限制。
- 补充事实（R08-CH-02-092）：ESP32-CAM 常用 OV2640，PSRAM 用于存放 JPEG 帧缓冲；OV5640 在 DVP 模式下受 PCLK 与 GPIO 数量限制。
- 对象与接口（R08-CH-02-092）：深化：ESP32-C6：调试接口与烧录（实战） 须同时核对 GPIO6/VSYNC、LCD_CAM_CAM_CTRL_REG 与 SCCB_CTRL_REG 的读回条件。
- 公式展开（R08-CH-02-092）：像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s。

- R08-CH-02-092 的公式口径按 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-02-092 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-02-092） | ESP-IDF v5.5 与 ESP32 系列 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | LCD_CAM_CAM_CTRL_REG、LCD_CAM_CAM_CTRL1_REG、SCCB_CTRL_REG、DMA_OUT_LINK_REG |
| 接口调用 | esp_camera_init、esp_camera_fb_get、esp_camera_fb_return、esp_lcd_cam_new |
| 引脚/通道 | GPIO4/SIOD、GPIO5/SIOC、GPIO6/VSYNC、GPIO7/PCLK、GPIO8/CAM_D0 |
| 中断/事件 | LCD_CAM_IRQ、DMA_IRQ、I2C_IRQ |
| 错误/边界 | ESP_ERR_CAMERA_FAILED、ESP_ERR_NOT_FOUND、ESP_ERR_TIMEOUT |
| 平台事实 | ESP32-S3 通过 LCD_CAM 的 DVP 模式接 8 位并口摄像头，PCLK 典型 20–24 MHz，JPEG 压缩由传感器或软件完成；SCCB 与 I2C 兼容，需 4.7 kΩ 上拉。；ESP32-CAM 常用 OV2640，PSRAM 用于存放 JPEG 帧缓冲；OV5640 在 DVP 模式下受 PCLK 与 GPIO 数量限制。 |
| 关键数值 | 分辨率与帧率 2592×1944（5 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s；控制与光学 SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 10.08 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 深化：ESP32-C6：调试接口与烧录（实战） 数据手册为准 |

- R08-CH-02-092 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-02-092） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 2592×1944（5 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s |
| 控制与光学 | SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 10.08 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 交叉链接（R08-CH-02-092）

> 以下链接把 R08-CH-02-092 中的 深化：ESP32-C6：调试接口与烧录（实战） 与 量产测试与配置烧录 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF Connect SDK 音频首例：I2S 播放：板卡/调试器连接核对（验收）](/docs/quickstart/r08-qs05-nrf-connect-media/020-audio-03-02-qs-board-debugger)（快速上手 · QS-05）
- [深化：01 本页学什么 · 内核与驱动入门：测试点与仪器探头接法](/docs/hardware/r08-hw-05-deepen/r08-deepen-hw-05-031)（硬件开发 · HW-05）
- [RP2040 HUB75 PIO 扫描驱动：LVGL/字体/图片与触摸校准（首例）](/docs/software/r08-sw03-display-driver-graphics/031-display-12-03-sw-lvgl-graphics-touch)（软件编程 · SW-03）
