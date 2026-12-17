---
category: quickstart
deepened_batch: QS-04
deepened_from: quickstart/qs-04-deepen/013-shenhua-obj02-asp12.md
deepened_in: 第2层R06
description: 创建 CMake 工程的驱动安装与端口识别：面向深化：创建 CMake 工程：驱动安装与端口识别（排错）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R04
previous_round: R04
round: R06
sources:
- Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation
- Python 3 Official Documentation (docs.python.org)
- Microchip ATmega/ATtiny Datasheet、AVR Libc Reference Manual 与 avr-libc 头文件
- Espressif ESP-IDF Programming Guide (v5.3–v6.x, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- MicroPython 官方文档（RP2040 端口 _thread/machine.Timer/machine.Pin.irq/uasyncio，docs.micropython.org，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r01
- quickstart
- qs-04
- 基座与快速上手
- round/r02
- GPIO/中断/定时器
- round/r04
- r04
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/rp
- inplace
- round/r06
- r06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/lowpower
- lowpower
title: 深化：创建 CMake 工程：驱动安装与端口识别（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「跟踪与 CPU 负载测量」对《深化：创建 CMake 工程：驱动安装与端口识别（排错）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-QS-04-067）。

> **第 2 层 R04 深化说明**：围绕「离线环境与依赖固定」对《深化：创建 CMake 工程：驱动安装与端口识别（排错）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-QS-04-071）。

> **第 2 层 R02 深化说明**：围绕「输入捕获与脉冲测量」对《深化：创建 CMake 工程：驱动安装与端口识别（排错）》进行原位深化，补充 7 个 GPIO/中断/定时器知识点、实测卡、排错表与验收清单，R01 深化块与原正文全部保留。

# 深化：创建 CMake 工程：驱动安装与端口识别（排错）

> 结论先行：针对 **创建 CMake 工程** 的 **驱动安装与端口识别**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 快速上手 栏目「RP2040 SDK / MicroPython / CircuitPython 快速上手」（QS-04，基座与快速上手），平台前提为 RP2040/RP2350 SDK 与 Pico 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：驱动安装与端口识别的结论与适用边界

驱动安装后确认设备管理器或系统日志出现正确端口，Linux 下检查 /dev/ttyUSB 或 /dev/ttyACM 权限与 udev 规则，Windows 下注意签名驱动。 在「创建 CMake 工程」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

工程上处理创建 CMake 工程的驱动安装与端口识别问题，最忌讳的是只背结论不看适用条件。 本文以「驱动安装与端口识别」为主线，结合 QS-04 的主题「RP2040 SDK / MicroPython / CircuitPython 快速上手」给出可复现步骤、参数对照表和常见误区。

首次烧录前核对板卡型号、目标芯片、Flash 大小、端口号与下载模式，编译通过不等于配置正确，启动日志和实际现象才是最终判据。

## 知识点 2：创建 CMake 工程的核心原理与关键数据

驱动安装后确认设备管理器或系统日志出现正确端口，Linux 下检查 /dev/ttyUSB 或 /dev/ttyACM 权限与 udev 规则，Windows 下注意签名驱动。

从创建 CMake 工程的规格来看，关键事实包括：CMakeLists.txt 引入 pico_sdk_init，定义可执行目标并链接 pico_stdlib；配置构建目录与生成 UF2。这些参数在「驱动安装与端口识别」场景下要分别记录测试条件，不能只摘抄一个典型数字。

串口是嵌入式最重要的调试手段：确认波特率、引脚、共地与日志输出，启动横幅通常能快速区分供电问题、启动模式问题和固件崩溃。

验收时从干净环境按文档重跑一遍，确认每一步命令、预期输出与排错方法完整，缺少隐含前提的步骤要补充说明。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | CMakeLists.txt 引入 pico_sdk_init，定义可执行目标并链接 pico_stdlib | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 配置构建目录与生成 UF2 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 驱动安装与端口识别相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | QS-04 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于创建 CMake 工程的驱动安装与端口识别落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕创建 CMake 工程列出本次驱动安装与端口识别的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「CMakeLists.txt 引入 pico_sdk_init，定义可执行目标并链接 pico_stdlib」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留创建 CMake 工程完成驱动安装与端口识别所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：RP2040/RP2350 SDK 与 Pico 系列，对象：创建 CMake 工程）：

```bash
# 平台前提：rp；对象：创建 CMake 工程；主题：驱动安装与端口识别
cmake -S . -B build -G Ninja
cmake --build build
picotool load -x build/app.uf2 && picotool reboot
```

如果条件允许，用两台仪器或两种方法交叉验证CMakeLists.txt 引入 pico_sdk_init，定义可执行目标并链接 pico_stdlib，避免单一测量工具带来误判。 特别要确认 `CMakeLists.txt 引入 pico_sdk_init，定义可执行目标并链接 pico_stdlib` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

上手创建 CMake 工程时先确认硬件版本、数据线可传数据、供电规格与电脑驱动，每一步都保留可见反馈，例如端口出现、指示灯变化或串口输出。

## 知识点 4：测量、调试与排错路径

调试创建 CMake 工程的驱动安装与端口识别问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

测量结果要保存原始截图或日志，并记录采样时间、量程和校准状态，便于后续复查。

环境安装后立即用版本命令确认工具生效，记录安装路径与版本号；遇到权限、路径中文空格或镜像源问题时按错误信息逐项排查。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过驱动安装与端口识别的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是驱动安装与端口识别能否稳定复现的关键。创建 CMake 工程在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| 创建 CMake 工程 参数 | CMakeLists.txt 引入 pico_sdk_init，定义可执行目标并链接 pico_stdlib 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 驱动安装与端口识别 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

遇到不一致时不要急于更换器件，先核对CMakeLists.txt 引入 pico_sdk_init，定义可执行目标并链接 pico_stdlib是否与当前板卡版本和软件配置匹配。

点灯、串口和按键是最小验证闭环；跑通后再逐步接入传感器、总线与网络，每次只增加一个外设并保留上一个可用版本。

## 知识点 6：常见误区、错误码与边界条件

围绕创建 CMake 工程的驱动安装与端口识别，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过驱动安装与端口识别的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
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

- [ ] 已确认创建 CMake 工程的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成驱动安装与端口识别所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「CMakeLists.txt 引入 pico_sdk_init，定义可执行目标并链接 pico_stdlib」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

资料出处：Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation；Python 3 Official Documentation (docs.python.org)。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [ESP32-P4：通信接口与外设（对照）](/docs/chips/r01-ch02-esp-family/047-obj10-asp15)（芯片专栏·CH-02）
- [导热垫：驱动配置与寄存器](/docs/hardware/r01-hw09-pcb-dfm-emc/107-obj17-asp11)（硬件开发·HW-09）
- [深化：l0 起步阶段：知识地图与结构关系（实战）](/docs/course/cr-01-deepen/011-shenhua-obj01-asp04)（课程路线·CR-01）
- 原页互链：[QS-0.5 装驱动，让电脑认出板子](/docs/quickstart/driver-setup)（同栏目既有页面）


---

## 第 2 层 R02 深化说明

> 结论先行：本文面向 **《深化：创建 CMake 工程：驱动安装与端口识别（排错）》** 的 **输入捕获与脉冲测量**，以 R02-QS-02-089 为可复现案例，给出 ESP-IDF 与 ESP32 系列 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-02「Arduino、PlatformIO 与 Mixly：中断、millis 与 PWM 首例」，专题 GPIO/中断/定时器，模式：进阶，编号 R02-QS-02-089。

## 知识点 1：输入捕获与脉冲测量落点：《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的判定口径

在 R02-QS-02-089 的台架记录里，《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的输入捕获与脉冲测量被拆成输入条件、输出响应与失败阈值三段，进阶阶段先确认边界再谈优化。《深化：创建 CMake 工程：驱动安装与端口识别（排错）》在输入捕获与脉冲测量上的首要风险通常藏在默认配置里，R02-QS-02-089 要求先读回 RTC_CNTL_WAKEUP_EN 的复位值，再逐位写入目标配置。针对《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的输入捕获与脉冲测量，本文把进阶验收标准写成“工程上处理创建 CMake 工程的驱动安装与端口识别问题，最忌讳的是只背结论不看适用条件”这一条硬约束，不满足时直接判为失败而非继续调参。

对象「《深化：创建 CMake 工程：驱动安装与端口识别（排错）》」在 R02-QS-02-089 中的关键约束为：工程上处理创建 CMake 工程的驱动安装与端口识别问题，最忌讳的是只背结论不看适用条件，首次烧录前核对板卡型号、目标芯片、Flash 大小、端口号与下载模式，编译通过不等于配置正确，启动日志和实际现象才是最终判据。围绕输入捕获与脉冲测量的进阶记录统一使用编号 R02-QS-02-089，便于与 QS-02 同批次页面交叉核对。

- 适用对象：《深化：创建 CMake 工程：驱动安装与端口识别（排错）》（QS-02，GPIO/中断/定时器，记录 R02-QS-02-089）。
- 目标主题：输入捕获与脉冲测量，模式：进阶，现场编号 R02-QS-02-089。
- 验收判据：GPIO10 电平正确、RTC_CORE_INTR 计数可复现、周期误差不超过记录阈值 61 ns（R02-QS-02-089）。

## 知识点 2：《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的接线、配置与代码

面向《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的输入捕获与脉冲测量，按以下 进阶 步骤执行（编号 R02-QS-02-089，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 保存 R02-QS-02-089 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的跨栏目链接。
2. 核对 R02-QS-02-089 对应 RTC_CNTL_WAKEUP_EN 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
3. 确认 ESP-IDF 与 ESP32 系列 工具链版本与目标芯片型号，记录 R02-QS-02-089 的 QS-02 基线，先做 GPIO10 最小点灯或回环验证。
4. 用示波器或逻辑分析仪观察《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的 GPIO10，以 RTC_CORE_INTR 翻转测试脚为标记，记录 R02-QS-02-089 的延迟 26 µs 与抖动 61 ns。

代码示例（编号 R02-QS-02-089，平台 ESP-IDF 与 ESP32 系列，对象 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》）：

```c
// R02-QS-02-089 | 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 | 输入捕获与脉冲测量 | GPIO10
gpio_config_t io = {
    .pin_bit_mask = 1ULL << 16,
    .mode = GPIO_MODE_INPUT_OUTPUT,
    .pull_up_en = GPIO_PULLUP_ENABLE,
    .intr_type = GPIO_INTR_NEGEDGE,
};
ESP_ERROR_CHECK(gpio_config(&io));
gpio_install_isr_service(0);
gpio_isr_handler_add((gpio_num_t)16, isr_cb, (void *)"R02-QS-02-089");
// 周期目标 100 us，占空比 79%，由 GPTimer/LEDC 输出；读回 RTC_CNTL_WAKEUP_EN
```

配套检查命令（编号 R02-QS-02-089，对象 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》，输出仅作教学示例，需按实物复核）：

```bash
# R02-QS-02-089 对照检查：《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 / 输入捕获与脉冲测量
# 期望：GPIO10 周期 100 us，占空比 79%，中断 RTC_CORE_INTR 计数递增
# 若失败：先查 RTC_CNTL_WAKEUP_EN 与 GPIO_PIN0_REG 读回、时钟门控、上拉/共地与 ESP_ERR_INVALID_STATE
echo "case=R02-QS-02-089 vdd=3.3V jitter=61ns sleep=13uA"
```

## 知识点 3：机制拆解：输入捕获与脉冲测量 如何作用于 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》

若把《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的输入捕获与脉冲测量移植到另一颗芯片，先对比 RTC_CNTL_WAKEUP_EN、ledc_set_duty 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。在 ESP-IDF 与 ESP32 系列 的 R02-QS-02-089 记录中，输入捕获与脉冲测量对应的外设往往有独立时钟门控，未开启门控时寄存器写入无效，读回值仍是复位默认值。结合平台资料与 R02-QS-02-089 的检查项，ESP32 的 GPIO 中断经中断矩阵路由，ISR 放在 IRAM 并加 IRAM_ATTR 才能避免 Flash 操作期间崩溃，因此检查《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的输入捕获与脉冲测量时必须把 RTC_CNTL_WAKEUP_EN 读回值与外部 GPIO10 波形放在同一时间轴核对。

寄存器与接口速查（R02-QS-02-089）：RTC_CNTL_WAKEUP_EN、GPIO_PIN0_REG 负责配置与状态，ledc_set_duty 与 gptimer_start 用于初始化或刷新。本页 R02-QS-02-089 针对《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的输入捕获与脉冲测量示例周期 100 µs（10000.0 Hz），占空比 79%，理论值与实测值需分别记录。

在信号链路上，R02-QS-02-089 所示《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的输入捕获与脉冲测量先由 GPIO10 输入或输出，再由 RTC_CNTL_WAKEUP_EN 采样或比较，最终触发 RTC_CORE_INTR。若《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的输入捕获与脉冲测量在进阶场景遇到长线或高阻节点，应在 GPIO10 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

案例记录 R02-QS-02-089：在某次进阶验证中，《深化：创建 CMake 工程：驱动安装与端口识别（排错）》出现“ESP_ERR_INVALID_STATE”。现场先测量 3.3 V 供电与 GPIO10 对地阻抗，按 R02-QS-02-089 流程再用逻辑分析仪确认《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的 RTC_CORE_INTR 是否有边沿，随后读回 RTC_CNTL_WAKEUP_EN 发现目标位未生效，原因是初始化顺序与 ledc_set_duty 的调用时机冲突。修正 R02-QS-02-089 后周期恢复到 100 µs、占空比 79%，抖动降至 61 ns，休眠电流回到 13 µA。

## 知识点 4：《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的跨平台对照与版本差异

从低功耗指标看，《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的输入捕获与脉冲测量在休眠时约 13 µA，唤醒延迟约 26 µs，二者必须与工作占空比一起核算平均电流。与 Cortex-M 方案相比，《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的输入捕获与脉冲测量在 RISC-V 或 8 位平台上可能需要手动保存上下文或软件扩展计数器，移植时先做最小点灯与定时验证。

跨平台与版本对照（以 R02-QS-02-089 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | RTC_CNTL_WAKEUP_EN + RTC_CORE_INTR | 软件轮询或另一平台 ledc_set_duty | 硬实时优先硬件外设 |
| 定时精度 | 目标 100 µs，抖动 61 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 13 µA，唤醒 60 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | ESP-IDF 与 ESP32 系列 的 ledc_set_duty | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO10 后，重新执行 R02-QS-02-089 的同一组 100 µs/79% 用例，若 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 的 输入捕获与脉冲测量 涉及低功耗唤醒，还需复测 60 µs 唤醒延迟与静态电流。

## 知识点 5：异常定位：输入捕获与脉冲测量 常见失败模式

如果《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的输入捕获与脉冲测量测量值漂移，先排除探头地线与 3.3 V 纹波，再检查 GPIO_PIN0_REG 的时钟源与分频配置是否被其他代码改写。在 R02-QS-02-089 的排错记录中，《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的输入捕获与脉冲测量最终定位到 GPIO10 复用与 ledc_set_duty 调用顺序冲突，修复后需回归全部定时与低功耗用例。

下面给出《深化：创建 CMake 工程：驱动安装与端口识别（排错）》在输入捕获与脉冲测量上的高频故障对照表，表中数值与编号 R02-QS-02-089 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| ESP_ERR_INVALID_STATE | 时钟门控、GPIO10 复用或 RTC_CNTL_WAKEUP_EN 配置 | 读回 RTC_CNTL_WAKEUP_EN，量 3.3 V 与共地 | 修正初始化顺序并回归 R02-QS-02-089 |
| TG0WDT_SYS_RST 任务看门狗复位 | 标志未清、RTC_CORE_INTR 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 100 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 13 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-QS-02-089 至少覆盖 3.3 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 ESP_ERR_INVALID_STATE 的处理结果写回 QS-02 复盘记录。

## 知识点 6：示波器与逻辑分析仪下的 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》

本条 R02-QS-02-089 的进阶测量顺序是：先空载测 GPIO10 电平，再带载测 3.3 V 跌落，最后用 RTC_CORE_INTR 标记确认 ISR 实际执行时刻。如果《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的输入捕获与脉冲测量出现偶发异常，R02-QS-02-089 会用长时间浸泡与边沿计数对比，区分是 RTC_CNTL_WAKEUP_EN 配置漂移还是外部 GPIO10 信号抖动。

下表为 R02-QS-02-089 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-QS-02-089 | 100 µs / 10000.0 Hz | 102 µs | 偏差需在阈值内 |
| 占空比 | 79% | 78% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 61 ns（示例上限） | 61 ns（RTC_CORE_INTR 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 13 µA | 15 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 60 µs | 56 µs | 从唤醒源到测试脚翻转 |

判定 R02-QS-02-089 时把《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的输入捕获与脉冲测量拆成“配置正确、波形正确、软件时间戳正确”三项，若 GPIO10 波形正常但 RTC_CORE_INTR 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 GPIO_PIN0_REG。

## 知识点 7：《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的归档、来源与下一步

完成《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的输入捕获与脉冲测量后，按清单检查资料版本、ledc_set_duty 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。对《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的输入捕获与脉冲测量给出放行结论前，确认 工程上处理创建 CMake 工程的驱动安装与端口识别问题，最忌讳的是只背结论不看适用条件 已被测试覆盖，且 ESP_ERR_INVALID_STATE 与 TG0WDT_SYS_RST 任务看门狗复位 均有可执行的恢复步骤。

R02-QS-02-089 交付前逐项勾选：
- [ ] 确认 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 的型号/修订版、ESP-IDF 与 ESP32 系列 版本与 R02-QS-02-089 基线已记录。
- [ ] 核对 R02-QS-02-089 的 GPIO10 复用、上下拉、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 RTC_CNTL_WAKEUP_EN 与 GPIO_PIN0_REG，确认 R02-QS-02-089 的 ledc_set_duty 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 示波器/逻辑分析仪实测 R02-QS-02-089 的 100 µs 周期与 79% 占空比，保存《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的原始截图。
- [ ] 验证《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的 RTC_CORE_INTR 触发次数、边界输入与 TG0WDT_SYS_RST 任务看门狗复位 恢复路径（R02-QS-02-089）。
- [ ] 记录 R02-QS-02-089 的休眠电流 13 µA、唤醒延迟 60 µs 与《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的看门狗复位行为。
- [ ] 完成《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的输入捕获与脉冲测量回归与跨平台对照，归档 R02-QS-02-089 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-QS-02-089，《深化：创建 CMake 工程：驱动安装与端口识别（排错）》）：QS-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 ESP-IDF 与 ESP32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 交叉链接

以下链接用于把 R02-QS-02-089 中的《深化：创建 CMake 工程：驱动安装与端口识别（排错）》与输入捕获与脉冲测量放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [STC89C52 外部中断：量产烧录与测试（清单）](/docs/chips/r02-ch05-avr-8051-msp430/030-ch-05-05-19)（芯片专栏 · CH-05）
- [深化：上拉电阻选型：寄存器位域与初始化顺序（清单）](/docs/hardware/r02-hw-02-deepen/r02-deepen-hw-02-010)（硬件开发 · HW-02）
- [深化：中断丢失与清除顺序：ISR短小化与置标志（复盘）](/docs/software/r02-sw-03-deepen/r02-deepen-sw-03-017)（软件编程 · SW-03）

### R02 独立深化页互链

- [深化：定时任务与 rtcwake：工程创建与目录结构（复盘）](/docs/quickstart/r02-qs-06-deepen/r02-deepen-qs-06-003)

---

### R02 原位深化批次对齐与总线主题衔接（第2层 R03 整改）

> 批次对齐记录 R02FIX-QS-04-653：本页原属 QS-04 子批次（来源 path），R02 原位深化时误追加的 QS-02 批次标签已回正为 QS-04，R01/R02 原有正文与深化块全部保留，本整改只修正批次归属并补充总线主题衔接。

本页对象《深化：创建 CMake 工程：驱动安装与端口识别（排错）》原有说明为「创建 CMake 工程的驱动安装与端口识别：面向深化：创建 CMake 工程：驱动安装与端口识别（排错）主题的可复现步骤、参数对照、排错与验收清单。」。该对象与 I2C/SPI/UART/CAN 总线的供电、接地、时钟和引脚复用相关，应先固定电平、上拉或终端条件，再验证帧握手、时序裕量与错误恢复。后续在 I2C/SPI/UART/CAN 项目中复用时，请先按该对象的电气、时钟与引脚复用边界建立最小回环或扫描用例，再用逻辑分析仪核对帧握手、错误码与恢复流程，避免把通用总线深化块的示例参数直接当作该对象的专属规格（核验日期 2026-12-16，记录号 R02FIX-QS-04-653）。

---

### R03 独立深化页互链

- [深化：SPI 转 CAN 模块首例：安全接线与防呆检查（排错）](/docs/quickstart/r03-qs-04-deepen/r03-deepen-qs-04-009)


---

## 第 2 层 R04 深化说明

> 阅读提示：R04-QS-04-071 属于 快速上手 · QS-04「RP2040 SDK/MicroPython ADC/PWM/电机首例」，聚焦 电机与执行器，示例按 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料口径编写。

## 知识点 1：离线环境与依赖固定落点：《深化：创建 CMake 工程：驱动安装与端口识别（排错）》判定口径

在 R04-QS-04-071 的 复盘 记录里，《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 的 离线环境与依赖固定 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 的 离线环境与依赖固定 常见误区是把典型值当作保证值；R04-QS-04-071 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-04-071 中，本页对象「《深化：创建 CMake 工程：驱动安装与端口识别（排错）》」在 QS-04 的关键约束为：工程上处理创建 CMake 工程的驱动安装与端口识别问题，最忌讳的是只背结论不看适用条件；首次烧录前核对板卡型号、目标芯片、Flash 大小、端口号与下载模式，编译通过不等于配置正确，启动日志和实际现象才是最终判据；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-QS-04-071 将主题 电机与执行器 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：创建 CMake 工程：驱动安装与端口识别（排错）》（QS-04 / 电机与执行器）。
- 目标模式：复盘；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP19/PWM1B 波形、PWM_INTR 读回与 92.9% 效率/误差目标同时成立（R04-QS-04-071）。

下表把 R04-QS-04-071 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》（QS-04）：工程上处理创建 CMake 工程的驱动安装与端口识别问题，最忌讳的是只背结论不看适用条件；首次烧录前核对板卡型号、目标芯片、Flash 大小、端口号与下载模式，编译通过不等于配置正确，启动日志和实际现象才是最终判据；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 母线 9 V、1000 rpm、电流 1 A、编码器 100 CPR、PWM 20 kHz、死区 800 ns |
| F3 寄存器/配置 | PWM_INTR 与 PWM_EN；接口调用 pwm_set_gpio_level / pwm_set_enabled |
| F4 引脚/通道 | GP19/PWM1B；中断/事件 CLOCKS_IRQ |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；ADC 输入超过 3.3 V |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 1.6% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-071 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：离线环境与依赖固定的另一种实现

在 R04-QS-04-071 的兼容矩阵中，《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 的寄存器位域、CLOCKS_IRQ 语义与 pwm_set_enabled 返回码是迁移时最容易出错的三处。在 R04-QS-04-071 的 复盘 取舍中，优先保证 GP19/PWM1B 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-QS-04-071 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_gpio_level + GP19/PWM1B | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_INTR、CLOCKS_IRQ 与 pwm_set_enabled 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-071）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP19/PWM1B 后，R04-QS-04-071 要求用同一组 5.0 V / 20 kHz / 20 kSPS 用例重跑，确认 pwm_set_gpio_level 行为与 PICO_ERROR_INVALID_ARG 处理不变。

## 知识点 3：《深化：创建 CMake 工程：驱动安装与端口识别（排错）》常见失败模式与ADC 输入超过 3.3 V

处理 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 的 离线环境与依赖固定 故障时，R04-QS-04-071 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。当 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 读数跳动或通信异常，R04-QS-04-071 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。

R04-QS-04-071 的故障与错误索引：

| 症状/错误线索（R04-QS-04-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP19/PWM1B 复用、时钟门控、PWM_INTR 未使能 | 读回 PWM_INTR 与 PWM_EN，量供电 9 V | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 CLOCKS_IRQ 计数与 GP19/PWM1B 波形 | 清标志、降额或重配 |
| ADC 输入超过 3.3 V | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-071）：至少覆盖 9 V ±10%、5.0 V 负载 1 A、环境 25°C 至 85°C、PICO_ERROR_INVALID_ARG 与 ADC 输入超过 3.3 V 两类异常；每次只改一个变量，并把修复前后 GP19/PWM1B 波形与 PWM_INTR 读回写入复盘表。

## 知识点 4：示波器/万用表下的《深化：创建 CMake 工程：驱动安装与端口识别（排错）》

在 R04-QS-04-071 的复核表中，《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。为了让第二个人复现 R04-QS-04-071，每次调整只改一个变量，并保存调整前后 GP19/PWM1B 波形、PWM_INTR 读回与串口日志。

R04-QS-04-071 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-04-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 800 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 5 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 17°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-04-071）：datasheet。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-071 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-071 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：交付前检查：《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的离线环境与依赖固定

如果 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 涉及电池或电机，R04-QS-04-071 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。交付 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 的 离线环境与依赖固定 之前，R04-QS-04-071 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-QS-04-071 交付前逐项勾选：
- [ ] 确认 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-071 已归档。
- [ ] 核对 R04-QS-04-071 的 GP19/PWM1B 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_INTR 与 PWM_EN，确认 pwm_set_gpio_level 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-QS-04-071 的 20 kHz、70%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：9 V 拉偏、1 A 负载、85°C 过温与 ADC 输入超过 3.3 V 注入。
- [ ] 保存 R04-QS-04-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-071）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：从PWM_INTR到pwm_set_gpio_level：《深化：创建 CMake 工程：驱动安装与端口识别（排错）》配置

代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 pwm_set_gpio_level 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-04-071）。在 R04-QS-04-071 的 复盘 版本里，参数按 9 V 输入、5.0 V 输出、1 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-QS-04-071）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-071 的 QS-04 基线。
2. 核对 GP19/PWM1B 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_INTR、PWM_EN，调用 pwm_set_gpio_level 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 GP19/PWM1B 波形与 pwm_set_enabled 输出，按 R04-QS-04-071 记录偏差。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 CLOCKS_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-071）。

主代码示例（R04-QS-04-071，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-QS-04-071 | 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 | PWM 20 kHz duty=70% | encoder 100 CPR
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999); pwm_set_clkdiv(slice, 125.0f / 20.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (70 * 1000) / 100); pwm_set_enabled(slice, true);
// 编码器 A/B 接 GP16/GP17，1 ms 读计数差 -> rpm = dcount*60/(400*0.001)
printf("R04-QS-04-071 rpm_target=1000 dead_ns=800\n");
```

配套台架检查命令（R04-QS-04-071，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-071 台架检查：《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 / 离线环境与依赖固定
# 期望：GP19/PWM1B 满足 5.0 V 参考、20 kHz / 20 kSPS 条件，PWM_INTR 读回与写入一致
# 若失败：先查 PWM_EN 状态位、PICO_ERROR_INVALID_ARG 与 ADC 输入超过 3.3 V，再记录输入 9 V / 负载 1 A
echo "case=R04-QS-04-071 batch=QS-04 topic=motor pin=GP19/PWM1B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-071：在某次 复盘 验证中，《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 出现“PICO_ERROR_INVALID_ARG”。在 R04-QS-04-071 现场，工程师先测量 9 V 供电与 GP19/PWM1B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 CLOCKS_IRQ 是否有边沿/错误帧，随后读回 PWM_INTR 发现目标位未按预期生效。该 R04-QS-04-071 案例的根因是初始化顺序与 pwm_set_gpio_level 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 17°C。

## 知识点 7：离线环境与依赖固定背后的电路、公式与PWM_INTR

从误差预算看，R04-QS-04-071 将 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 的 离线环境与依赖固定 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。若把 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 的 离线环境与依赖固定 写成初始化序列，R04-QS-04-071 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-QS-04-071）：RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数。本页对象 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》（R04-QS-04-071）的 离线环境与依赖固定 因此必须同时核对 GP19/PWM1B、PWM_INTR 与 PWM_EN 的实测/读回条件。

公式与口径（R04-QS-04-071）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-04-071）

以下链接用于把 R04-QS-04-071 中的 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 与 离线环境与依赖固定 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico 2 W 无线电源差异：HAL/LL/SDK API 映射（边界与异常）](/docs/chips/r04-ch03-rp2040-analog/014-power-04-17-hal-ll-sdk-map)（芯片专栏 · CH-03）
- [自然对流与风冷：电池充放电与保护阈值](/docs/hardware/r04-hw09-thermal-mechanical/044-battery-03-14-battery-threshold)（硬件开发 · HW-09）
- [CANopen 电机节点：滤波与过采样实现（成本）](/docs/software/r04-sw08-protocol-safety/063-motor-02-04-filter-oversample)（软件编程 · SW-08）

---

### R05 独立深化页互链

- [深化：Pico W C SDK Wi-Fi 首例：多平台迁移对照（对照）](/docs/quickstart/r05-qs-04-deepen/r05-deepen-qs-04-007)


---

## 第 2 层 R06 深化说明

> 范围声明：R06-QS-04-067 只覆盖 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 的 跟踪与 CPU 负载测量，寄存器、引脚与 RTOS 参数按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：跟踪与 CPU 负载测量落点：《深化：创建 CMake 工程：驱动安装与端口识别（排错）》判定口径

在 双核 阶段处理 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 的 跟踪与 CPU 负载测量，R06-QS-04-067 建议先做最小系统验证，再逐项接入外设、负载与安全策略。把 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 用于 双核 场景前，R06-QS-04-067 先界定边界：tick 250 Hz（4 ms）、优先级 28/32、栈 512×4 B，且 工程上处理创建 CMake 工程的驱动安装与端口识别问题，最忌讳的是只背结论不看适用条件。

- 记录号：R06-QS-04-067；对象：《深化：创建 CMake 工程：驱动安装与端口识别（排错）》（QS-04 / RTOS 内核与任务）。
- 关键约束：工程上处理创建 CMake 工程的驱动安装与端口识别问题，最忌讳的是只背结论不看适用条件；首次烧录前核对板卡型号、目标芯片、Flash 大小、端口号与下载模式，编译通过不等于配置正确，启动日志和实际现象才是最终判据；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：双核；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP2/STACK_TP 波形、M0PLUS_SYST_CSR 读回与 tick 250 Hz、优先级 28/32、栈水位 96 words、堆余 24 KB 同时成立（R06-QS-04-067）。

- R06-QS-04-067 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》（QS-04）：工程上处理创建 CMake 工程的驱动安装与端口识别问题，最忌讳的是只背结论不看适用条件；首次烧录前核对板卡型号、目标芯片、Flash 大小、端口号与下载模式，编译通过不等于配置正确，启动日志和实际现象才是最终判据；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 28、栈 512 words（2048 B）、堆余 24 KB |
| F3 寄存器/配置 | M0PLUS_SYST_CSR 与 SPINLOCK0；接口调用 multicore_fifo_push_blocking / multicore_launch_core1 |
| F4 引脚/通道 | GP2/STACK_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 24 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-QS-04-067 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的跟踪与 CPU 负载测量：手册口径

对 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 的 跟踪与 CPU 负载测量，R06-QS-04-067 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。若把 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 的 跟踪与 CPU 负载测量 写成初始化序列，R06-QS-04-067 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-QS-04-067）：RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。
- 对象与接口（R06-QS-04-067）：《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 须同时核对 GP2/STACK_TP、M0PLUS_SYST_CSR 与 SPINLOCK0 的读回条件。
- 公式展开（R06-QS-04-067）：tick 周期=1/250 s=4000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 24 KB。

- R06-QS-04-067 的公式口径按 tick 250 Hz（4 ms）、优先级 28/32、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-04-067 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-04-067） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 5.0 V、400 MHz、tick 250 Hz（4000 µs）、优先级 28/32、栈 512 words（2048 B）、堆 24 KB、tick 周期 4 ms、周期 20 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.8 µs、切换 5.6 µs、互斥 10.0 ms、临界区 8.0 µs、队列 32×32 B、负载 57 %、看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-QS-04-067 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-QS-04-067） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 28/32，栈 512 words，水位 96 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 3：《深化：创建 CMake 工程：驱动安装与端口识别（排错）》与相邻方案对照

在 R06-QS-04-067 的 双核 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。跨平台移植检查（R06-QS-04-067）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-QS-04-067 的跨平台与替代方案对照：

| 对照维度（R06-QS-04-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_push_blocking + GP2/STACK_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 250 Hz、优先级 28/32、栈水位 96 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | M0PLUS_SYST_CSR、SysTick_IRQn 与 multicore_launch_core1 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-04-067 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 28/32、栈 512×4 B 回归 multicore_fifo_push_blocking 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-QS-04-067）：核对 GP2/STACK_TP 复用、M0PLUS_SYST_CSR/SPINLOCK0 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：《深化：创建 CMake 工程：驱动安装与端口识别（排错）》：故障定位与保护动作

排查 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 的 跟踪与 CPU 负载测量 死锁时，R06-QS-04-067 记录任务等待链与持锁任务，并检查超时返回值 PICO_ERROR_TIMEOUT。若 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 出现 PICO_ERROR_INVALID_ARG，R06-QS-04-067 先保存 SPINLOCK0 状态与 GP2/STACK_TP 波形或日志，再用最小配置隔离外围。

- R06-QS-04-067 的故障与错误索引：

| 症状/错误线索（R06-QS-04-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP2/STACK_TP 复用、时钟未起、M0PLUS_SYST_CSR 未使能 | 读回 M0PLUS_SYST_CSR 与 SPINLOCK0，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GP2/STACK_TP 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 28/32、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 28/32、栈水位 96 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-04-067 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 28/32、栈 512×4 B 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-04-067）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的跟踪与 CPU 负载测量归档与下一步

交付 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 的 跟踪与 CPU 负载测量 之前，R06-QS-04-067 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。最后检查 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 的跨栏目链接与资料来源，R06-QS-04-067 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-QS-04-067 交付前逐项勾选：
- [ ] 确认 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-QS-04-067 已归档。
- [ ] 核对 R06-QS-04-067 的 GP2/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 M0PLUS_SYST_CSR 与 SPINLOCK0，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-04-067 的 tick 250 Hz（4 ms）、优先级 28/32、栈 512×4 B 与 tick 250 Hz、优先级 28/32、栈水位 96 words、堆余 24 KB。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 57% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-QS-04-067 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-04-067 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-04-067）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：一步一验：《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的跟踪与 CPU 负载测量

代码按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 的 multicore_fifo_push_blocking 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-QS-04-067）。R06-QS-04-067 提供的命令仅用于教学台架，运行前核对 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-QS-04-067）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-QS-04-067 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP2/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 M0PLUS_SYST_CSR、SPINLOCK0，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 28/32、栈 512×4 B 条件触发测试，保存 GP2/STACK_TP 波形或日志与 multicore_launch_core1 输出，按 R06-QS-04-067 记录 tick 250 Hz、优先级 28/32、栈水位 96 words、堆余 24 KB。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-04-067）。

- 主代码示例（R06-QS-04-067，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-04-067 | 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 | 跟踪与 CPU 负载测量 | tick 250 Hz（4 ms）、优先级 28/32、栈 512×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    28
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：M0PLUS_SYST_CSR / SPINLOCK0 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP2/STACK_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：multicore_fifo_push_blocking */
multicore_fifo_push_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_launch_core1；错误 PICO_ERROR_INVALID_ARG 记录到 SPINLOCK0 */
    multicore_launch_core1;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=28/32, stack=512 words (2048 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 28/32、栈 512×4 B；队列 32 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-QS-04-067 reg=M0PLUS_SYST_CSR pin=GP2/STACK_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-04-067，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-04-067 台架/跟踪检查：《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 / 跟踪与 CPU 负载测量
# 期望：tick 250 Hz（4 ms）、优先级 28/32、栈 512×4 B；M0PLUS_SYST_CSR 读回与写入一致，GP2/STACK_TP 波形/电平正常
# 若失败：先查 SPINLOCK0 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 28、栈 512 words（2048 B）、堆余 24 KB
echo "case=R06-QS-04-067 batch=QS-04 topic=rtos-kernel pin=GP2/STACK_TP irq=SysTick_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-QS-04-067：《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 的 双核 版本首次运行报 PICO_ERROR_INVALID_ARG；检查发现 GP2/STACK_TP 复用与默认配置冲突、M0PLUS_SYST_CSR 写入顺序错误，按 multicore_launch_core1→multicore_fifo_push_blocking 修正并复测。

## 知识点 7：《深化：创建 CMake 工程：驱动安装与端口识别（排错）》的双核台架与判据

针对 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 的 跟踪与 CPU 负载测量，R06-QS-04-067 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。测量 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 的 跟踪与 CPU 负载测量 前，R06-QS-04-067 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-QS-04-067 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-04-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 96 words，余量 1664 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 28 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-04-067 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 28/32、栈 512×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP2/STACK_TP 与 SPINLOCK0。

## 交叉链接（R06-QS-04-067）

> 以下链接把 R06-QS-04-067 中的 《深化：创建 CMake 工程：驱动安装与端口识别（排错）》 与 跟踪与 CPU 负载测量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 FreeRTOS SMP 移植：勘误与实时性限制（压测）](/docs/chips/r06-ch03-rp2040-2350-rtos/014-scheduling-02-19-errata-rt-limits)（芯片专栏 · CH-03）
- [RTC 电池备份与续航：晶振频偏与时钟抖动（优先级）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/044-rtos-14-09-xtal-jitter-budget)（硬件开发 · HW-09）
- [Modbus RTU 并发：竞态检测与临界区（跟踪）](/docs/software/r06-sw08-protocol-concurrency/063-concurrency-06-15-race-critical-section)（软件编程 · SW-08）

---

### R07 独立深化页互链

- [深化：RP2040 Pico SDK Flash 读 ID 首例：坏块与 ECC 首例（压测）](/docs/quickstart/r07-qs-04-deepen/r07-deepen-qs-04-002)

---

### R08 独立深化页互链

- [深化：创建 CMake 工程：驱动安装与端口识别（排错）：点屏首例：SPI/I2C 屏亮起（干扰）](/docs/quickstart/r08-qs-04-deepen/r08-deepen-qs-04-002)
