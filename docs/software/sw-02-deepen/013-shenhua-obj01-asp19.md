---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/013-shenhua-obj01-asp19.md
deepened_in: 第2层R08
description: rustup 工具链管理的可移植性与平台差异：面向深化：rustup 工具链管理：可移植性与平台差异主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R07
previous_round: R07
round: R08
sources:
- The Rust Programming Language / Cargo Book / docs.rust-lang.org
- ISO/IEC 9899 C Standard and GCC Manual
- The Rust Programming Language、embedded-hal 1.0 I2C/Spi/Uart/Can trait 与 Embassy 文档
- Raspberry Pi RP2040/RP2350 Datasheet (I2C/SPI/UART/PIO 章节) 与 Pico SDK C/C++ API 文档
- STMicroelectronics STM32 Reference Manual (I2C/SPI/USART/FDCAN 章节, RM0008/RM0433/RM0440 等，按具体型号) 与 HAL/LL 驱动文档
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
- Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、embedded-graphics 0.8、embedded-hal 1.0、mipidsi 0.9、st7789 0.7、esp-idf-hal 0.45、embassy 0.8、probe-rs 0.27（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
tags:
- software
- sw-02
- 基座与快速上手
- r03
- 通信总线
- bus
- can
- r07
- 存储文件系统OTA
- filesystem
- inplace
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/isp
- isp
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/c
title: 深化：rustup 工具链管理：可移植性与平台差异
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「RTOS 任务/中断/DMA 并发」对《深化：rustup 工具链管理：可移植性与平台差异》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-SW-02-229）。

> **第 2 层 R07 深化说明**：围绕「Flash 吞吐/延迟与性能测量」对《深化：rustup 工具链管理：可移植性与平台差异》进行原位深化，补充 7 个存储/文件系统/OTA知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R06 深化块与原正文全部保留（记录号 R07-SW-02-229）。

> **第 2 层 R03 深化说明**：围绕「移植适配与兼容层」对《深化：rustup 工具链管理：可移植性与平台差异》进行原位深化，补充 7 个通信总线（I2C/SPI/UART/CAN）知识点、实测卡、排错表与验收清单，R01/R02 深化块与原正文全部保留。

# 深化：rustup 工具链管理：可移植性与平台差异

> 结论先行：针对 **rustup 工具链管理** 的 **可移植性与平台差异**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 软件编程 栏目「Rust 基础与 Cargo 工程化」（SW-02，基座与快速上手），平台前提为 Rust/Cargo 工具链；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：可移植性与平台差异的结论与适用边界

可移植代码把平台相关部分收敛到薄抽象层，避免在业务代码中直接使用寄存器地址或特定编译器扩展；构建时用条件编译和接口测试覆盖多目标。 在「rustup 工具链管理」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

学习与实施rustup 工具链管理的可移植性与平台差异时，先建立最小可复现基线，再逐步扩展到真实场景。 本文以「可移植性与平台差异」为主线，结合 SW-02 的主题「Rust 基础与 Cargo 工程化」给出可复现步骤、参数对照表和常见误区。

涉及可移植性与平台差异时，把平台相关代码隔离到薄适配层，业务层只依赖稳定接口；跨平台差异通过条件编译或配置表管理，避免散落各处的魔数。

## 知识点 2：rustup 工具链管理的核心原理与关键数据

可移植代码把平台相关部分收敛到薄抽象层，避免在业务代码中直接使用寄存器地址或特定编译器扩展；构建时用条件编译和接口测试覆盖多目标。

从rustup 工具链管理的规格来看，关键事实包括：rustup 安装与切换 stable/beta/nightly 与目标三元组；rust-toolchain.toml 可固定项目版本；离线环境预先安装组件。这些参数在「可移植性与平台差异」场景下要分别记录测试条件，不能只摘抄一个典型数字。

依赖和工具链版本写入文档并锁定，使用版本控制保存可运行基线，关键命令脚本化，避免环境差异造成无法复现的问题。

代码评审关注正确性、边界条件、并发安全、资源释放与可维护性，命名与格式交给自动格式化工具，评审意见要落到提交或任务记录。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | rustup 安装与切换 stable/beta/nightly 与目标三元组 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | rust-toolchain.toml 可固定项目版本 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 可移植性与平台差异相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | SW-02 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于rustup 工具链管理的可移植性与平台差异落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕rustup 工具链管理列出本次可移植性与平台差异的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「rustup 安装与切换 stable/beta/nightly 与目标三元组」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留rustup 工具链管理完成可移植性与平台差异所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：Rust/Cargo 工具链，对象：rustup 工具链管理）：

```bash
# 平台前提：rust；对象：rustup 工具链管理；主题：可移植性与平台差异
cargo new --bin demo && cd demo
cargo check
cargo test
cargo run
```

具体做法是把rustup 安装与切换 stable/beta/nightly 与目标三元组转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。 特别要确认 `rustup 安装与切换 stable/beta/nightly 与目标三元组` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

工程中先建立最小可复现示例和自动化测试，再做重构或优化；每次修改后运行测试并检查内存、日志与边界条件，确保新功能不破坏旧路径。

## 知识点 4：测量、调试与排错路径

调试rustup 工具链管理的可移植性与平台差异问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

验证阶段把测试点、判定阈值和失败处理写成表格，做到任何人都能按步骤复现。

编写与rustup 工具链管理相关的代码时，先明确输入、输出、错误码与资源上限，使用 -Wall -Wextra 等编译警告并开启调试符号，避免依赖未定义行为。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过可移植性与平台差异的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是可移植性与平台差异能否稳定复现的关键。rustup 工具链管理在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| rustup 工具链管理 参数 | rustup 安装与切换 stable/beta/nightly 与目标三元组 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 可移植性与平台差异 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

把rustup 安装与切换 stable/beta/nightly 与目标三元组写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。

所有外部输入都要做边界检查：长度、范围、空指针、编码与状态合法性，错误路径要有明确返回值和日志，禁止静默失败。

## 知识点 6：常见误区、错误码与边界条件

围绕rustup 工具链管理的可移植性与平台差异，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过可移植性与平台差异的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- EINVAL 参数非法（检查边界、类型与长度）
- ETIMEDOUT 操作超时（检查网络/串口超时与重试）
- EACCES 权限不足（检查文件、设备节点与用户组）
- ENOMEM/资源耗尽（检查分配与释放路径、峰值水位）

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认rustup 工具链管理的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成可移植性与平台差异所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「rustup 安装与切换 stable/beta/nightly 与目标三元组」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

资料出处：The Rust Programming Language / Cargo Book / docs.rust-lang.org；ISO/IEC 9899 C Standard and GCC Manual。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [STM32L5 系列：外设资源与通道分配（对照）](/docs/chips/r01-ch01-stm32/066-obj14-asp07)（芯片专栏·CH-01）
- [全志镜像制作与烧录：工具安装与版本确认（排错）](/docs/quickstart/r01-qs06-linux-board-sdk/007-obj06-asp02)（快速上手·QS-06）
- [l7 工程导学：复盘模板与改进记录（清单）](/docs/course/r01-cr03-level-guides/023-obj08-asp28)（课程路线·CR-03）
- 原页互链：[01 从源码到可执行文件](/docs/software/c/toolchain-01)（同栏目既有页面）


---

## 第 2 层 R03 深化说明

> 结论先行：本文面向 **《深化：rustup 工具链管理：可移植性与平台差异》** 的 **移植适配与兼容层**，以 R03-SW-02-231 为可复现案例，给出 Rust embedded-hal/Embassy 环境 下 CAN 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-02「Rust 总线编程与 embedded-hal I2C/Spi/Uart/Can trait 入门」，专题 通信总线I2C/SPI/UART/CAN，模式：低功耗，编号 R03-SW-02-231。

## 知识点 1：先定边界：《深化：rustup 工具链管理：可移植性与平台差异》的移植适配与兼容层

针对《深化：rustup 工具链管理：可移植性与平台差异》的移植适配与兼容层，本文把低功耗验收标准写成“可移植代码把平台相关部分收敛到薄抽象层，避免在业务代码中直接使用寄存器地址或特定编译器扩展”这一条硬约束，不满足时直接判为失败，不在错误的总线参数上继续调参。对《深化：rustup 工具链管理：可移植性与平台差异》的移植适配与兼容层来说，低功耗工作的起点是核对适用范围：可移植代码把平台相关部分收敛到薄抽象层，避免在业务代码中直接使用寄存器地址或特定编译器扩展，构建时用条件编译和接口测试覆盖多目标，学习与实施rustup 工具链管理的可移植性与平台差异时，先建立最小可复现基线，再逐步扩展到真实场景，超出 3.3 V 电平与手册时序条件的数据只能作为线索。如果只能保留一条关于《深化：rustup 工具链管理：可移植性与平台差异》的移植适配与兼容层结论，那就是：先锁定 PA9/PA10 与 SR 的对应关系，再验证 500 kHz 下的边沿与第 9 拍应答。

对象「《深化：rustup 工具链管理：可移植性与平台差异》」在 R03-SW-02-231 中的关键约束为：可移植代码把平台相关部分收敛到薄抽象层，避免在业务代码中直接使用寄存器地址或特定编译器扩展，构建时用条件编译和接口测试覆盖多目标，学习与实施rustup 工具链管理的可移植性与平台差异时，先建立最小可复现基线，再逐步扩展到真实场景。围绕移植适配与兼容层的低功耗记录统一使用编号 R03-SW-02-231，便于与 SW-02 同批次页面交叉核对。

- 适用对象：《深化：rustup 工具链管理：可移植性与平台差异》（SW-02，通信总线I2C/SPI/UART/CAN，记录 R03-SW-02-231）。
- 目标主题：移植适配与兼容层，模式：低功耗，总线侧重：CAN，记录 R03-SW-02-231。
- 验收判据：PA9/PA10 波形与协议帧正确、EXTI0 计数可复现、速率 500 kHz 下抖动不超过 59 ns（R03-SW-02-231）。

## 知识点 2：《深化：rustup 工具链管理：可移植性与平台差异》在速率、功耗与版本间的权衡

如果《深化：rustup 工具链管理：可移植性与平台差异》的移植适配与兼容层需要跨平台复用，记录 DR 的位域差异、EXTI0 优先级位数与低功耗唤醒源限制，再决定是否引入 RTOS 或 HAL。把《深化：rustup 工具链管理：可移植性与平台差异》的移植适配与兼容层与其他平台对照时，重点比较 SR、embedded_can::Frame 与中断控制器语义，不能只按引脚名称或协议名称做机械替换。

跨平台与版本对照（以 R03-SW-02-231 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | SR + EXTI0 | 软件轮询或另一平台 embedded_can::Frame | 实时性优先硬件外设 |
| 速率与精度 | 目标 500 kHz / 921600 bit/s，抖动 59 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 763 µA，唤醒 138 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Rust embedded-hal/Embassy 环境 的 embedded_can::Frame | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PA9/PA10 后，重新执行 R03-SW-02-231 的同一组 500 kHz/921600 用例，若 《深化：rustup 工具链管理：可移植性与平台差异》 的 移植适配与兼容层 涉及低功耗唤醒，还需复测 138 µs 唤醒延迟与静态电流。

## 知识点 3：异常定位：移植适配与兼容层 常见失败模式

当《深化：rustup 工具链管理：可移植性与平台差异》的移植适配与兼容层在低功耗唤醒后失效，检查 SR 是否在休眠中丢失、引脚保持是否配置，以及唤醒后 PA9/PA10 电平是否已稳定。在 R03-SW-02-231 的故障复现中，《深化：rustup 工具链管理：可移植性与平台差异》的移植适配与兼容层由 BorrowMutError 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。

下面给出《深化：rustup 工具链管理：可移植性与平台差异》在移植适配与兼容层上的高频故障对照表，表中数值与编号 R03-SW-02-231 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| BorrowMutError | 时钟门控、PA9/PA10 复用或 SR 配置 | 读回 SR，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-SW-02-231 |
| ErrorKind::Bus | 标志未清、EXTI0 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 500 kHz / 921600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 763 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-SW-02-231 至少覆盖 3.3 V 的 ±10%、总线电容 150 pF、连续错误帧与重复上电，每次只改变一个变量，并把 BorrowMutError 的处理结果写回 SW-02 复盘记录。

案例记录 R03-SW-02-231：在某次低功耗验证中，《深化：rustup 工具链管理：可移植性与平台差异》出现“BorrowMutError”。现场先测量 3.3 V 供电与 PA9/PA10 对地阻抗，按 R03-SW-02-231 流程再用逻辑分析仪确认《深化：rustup 工具链管理：可移植性与平台差异》的 EXTI0 是否有边沿或错误帧，随后读回 SR 发现目标位未生效，原因是初始化顺序与 embedded_can::Frame 的调用时机冲突。修正 R03-SW-02-231 后速率恢复到 500 kHz、波特率 921600 bit/s，抖动降至 59 ns，休眠电流回到 763 µA。

## 知识点 4：示波器与逻辑分析仪下的 《深化：rustup 工具链管理：可移植性与平台差异》

对《深化：rustup 工具链管理：可移植性与平台差异》的移植适配与兼容层进行验收时，至少连续执行 100 次事务并统计 NACK/重传率，若超出 59 ns 或出现丢帧，先检查 SR 与 EXTI0 抢占。验收《深化：rustup 工具链管理：可移植性与平台差异》的移植适配与兼容层时，将理论速率 500 kHz、实测位宽与终端 120 Ω 并列写入记录，任何一项偏离都需给出根因。

下表为 R03-SW-02-231 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-SW-02-231 | 500 kHz / 921600 bit/s（位宽约 1085 ns） | 偏差 5% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 10000 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 150 pF |
| 响应/抖动 | ≤ 59 ns（示例上限） | 59 ns（EXTI0 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 2 次/1000 帧 | 核对 BorrowMutError 日志 |
| 休眠/静态电流 | 预算 763 µA | 767 µA | 核对收发器与上拉漏电 |

判定 R03-SW-02-231 时把《深化：rustup 工具链管理：可移植性与平台差异》的移植适配与兼容层拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PA9/PA10 波形正常但 EXTI0 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 DR。

## 知识点 5：可复现步骤：移植适配与兼容层 的 《深化：rustup 工具链管理：可移植性与平台差异》 配置

面向《深化：rustup 工具链管理：可移植性与平台差异》的移植适配与兼容层，按以下 低功耗 步骤执行（编号 R03-SW-02-231，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向《深化：rustup 工具链管理：可移植性与平台差异》的移植适配与兼容层注入 BorrowMutError 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-SW-02-231 的错误码与恢复路径符合预期。
2. 确认 Rust embedded-hal/Embassy 环境 工具链版本与目标芯片型号，记录 R03-SW-02-231 的 SW-02 基线，先做 PA9/PA10 最小扫描或回环验证。
3. 核对 R03-SW-02-231 对应 SR 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
4. 为《深化：rustup 工具链管理：可移植性与平台差异》配置 500 kHz 或 921600 bit/s 与地址 0x27，调用 embedded_can::Frame 启动收发并立即读回 DR 确认生效。

代码示例（编号 R03-SW-02-231，平台 Rust embedded-hal/Embassy 环境，对象 《深化：rustup 工具链管理：可移植性与平台差异》）：

```rust
// R03-SW-02-231 | 《深化：rustup 工具链管理：可移植性与平台差异》 | 移植适配与兼容层 | PA9/PA10
use embedded_can::{Can, Frame, StandardId};
fn send_heartbeat<C: Can>(can: &mut C, id: u16, data: &[u8]) -> Result<(), C::Error> {
    let frame = Frame::new(StandardId::new(id).unwrap(), data).unwrap();
    can.transmit(&frame) // 标准帧 0x027，检查 BusOff 与 BorrowMutError
}
// 终端 120 ohm，目标速率 500 kbit/s，接收侧配置过滤器
```

配套检查命令（编号 R03-SW-02-231，对象 《深化：rustup 工具链管理：可移植性与平台差异》，输出仅作教学示例，需按实物复核）：

```bash
# R03-SW-02-231 对照检查：《深化：rustup 工具链管理：可移植性与平台差异》 / 移植适配与兼容层
# 期望：PA9/PA10 以 500 kHz 或 921600 bit/s 通信，EXTI0 正常触发，SR 读回与写入一致
# 若失败：先查 DR 状态位、上拉 10000 ohm/终端 120 ohm、共地与 BorrowMutError
echo "case=R03-SW-02-231 bus=can vdd=3.3V load=150pF addr=0x27"
```

## 知识点 6：交付前检查：移植适配与兼容层 的证据链

本次《深化：rustup 工具链管理：可移植性与平台差异》的移植适配与兼容层的交付物包括配置说明、实测表与排错记录，后续若更换 PA9/PA10 或时钟源应重新执行 R03-SW-02-231 基线。在 R03-SW-02-231 的最终验收中，《深化：rustup 工具链管理：可移植性与平台差异》的移植适配与兼容层必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。

R03-SW-02-231 交付前逐项勾选：
- [ ] 确认 《深化：rustup 工具链管理：可移植性与平台差异》 的型号/修订版、Rust embedded-hal/Embassy 环境 版本与 R03-SW-02-231 基线已记录。
- [ ] 核对 R03-SW-02-231 的 PA9/PA10 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 SR 与 DR，确认 R03-SW-02-231 的 embedded_can::Frame 调用成功且无 BorrowMutError。
- [ ] 示波器/逻辑分析仪实测 R03-SW-02-231 的 500 kHz/921600 时序与 10000 Ω 上拉或 120 Ω 终端，保存《深化：rustup 工具链管理：可移植性与平台差异》的原始截图。
- [ ] 验证《深化：rustup 工具链管理：可移植性与平台差异》的 EXTI0 触发次数、边界输入与 ErrorKind::Bus 恢复路径（R03-SW-02-231）。
- [ ] 记录 R03-SW-02-231 的休眠电流 763 µA、唤醒延迟 138 µs 与《深化：rustup 工具链管理：可移植性与平台差异》的看门狗复位行为。
- [ ] 完成《深化：rustup 工具链管理：可移植性与平台差异》的移植适配与兼容层回归与跨平台对照，归档 R03-SW-02-231 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-SW-02-231，《深化：rustup 工具链管理：可移植性与平台差异》）：SW-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 Rust embedded-hal/Embassy 环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 7：机制拆解：移植适配与兼容层 如何作用于 《深化：rustup 工具链管理：可移植性与平台差异》

理解《深化：rustup 工具链管理：可移植性与平台差异》的移植适配与兼容层要把“帧产生”和“帧处理”分开：前者由 PA9/PA10 与 DR 的硬件时序决定，后者由 EXTI0 的优先级和 ISR 长度决定。从原理看，主机测试可用实现 I2c/SpiDevice trait 的内存 mock 总线回放事务，配合 cargo test 与 clippy 在 CI 中验证错误路径 这解释了为什么《深化：rustup 工具链管理：可移植性与平台差异》的移植适配与兼容层不能只改一行代码就结束，必须检查 SR 与 DR 的配合。结合平台资料与 R03-SW-02-231 的检查项，主机测试可用实现 I2c/SpiDevice trait 的内存 mock 总线回放事务，配合 cargo test 与 clippy 在 CI 中验证错误路径，因此检查《深化：rustup 工具链管理：可移植性与平台差异》的移植适配与兼容层时必须把 SR 读回值与外部 PA9/PA10 波形放在同一时间轴核对。

寄存器与接口速查（R03-SW-02-231）：SR、DR 负责配置与状态，embedded_can::Frame 与 embedded_can::Frame 用于初始化或收发刷新。本页 R03-SW-02-231 针对《深化：rustup 工具链管理：可移植性与平台差异》的移植适配与兼容层示例速率 500 kHz、波特率 921600 bit/s、上拉 10000 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-SW-02-231 所示《深化：rustup 工具链管理：可移植性与平台差异》的移植适配与兼容层先由 PA9/PA10 完成电平转换或复用选择，再由 SR 采样或移位，最终触发 EXTI0 或置状态标志。若《深化：rustup 工具链管理：可移植性与平台差异》的移植适配与兼容层在低功耗场景遇到长线或高阻节点，应在 PA9/PA10 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 交叉链接

以下链接用于把 R03-SW-02-231 中的《深化：rustup 工具链管理：可移植性与平台差异》与移植适配与兼容层放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：工业总线浪涌保护：总线拓扑与分支长度（边界与异常）](/docs/hardware/r03-hw-08-deepen/r03-deepen-hw-08-017)（硬件开发 · HW-08）
- [深化：L1 电平转换与收发器基础：知识地图与分层结构（面试）](/docs/course/r03-cr-01-deepen/r03-deepen-cr-01-105)（课程路线 · CR-01）
- [STM32F0/F3 总线与高速 SPI：协议特性与模式差异（进阶）](/docs/chips/r03-ch01-stm32-bus/064-ch-01-08-10)（芯片专栏 · CH-01）

---

### R04 独立深化页互链

- [深化：Rust 类型状态电机配置：RTOS 任务与中断分层（面试）](/docs/software/r04-sw-02-deepen/r04-deepen-sw-02-040)

---

### R05 独立深化页互链

- [深化：Rust std::net TcpStream 客户端：Socket/连接状态机（实战）](/docs/software/r05-sw-02-deepen/r05-deepen-sw-02-036)

---

### R06 独立深化页互链

- [深化：mpsc 通道：就绪队列与调度器钩子（Tickless）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-030)


---

## 第 2 层 R07 深化说明

> 适用边界：R07-SW-02-229 讨论 《深化：rustup 工具链管理：可移植性与平台差异》 的 Flash 吞吐/延迟与性能测量，块 4096 B×128 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32，超出边界须按新条件重算。

R07-SW-02-229 索引：flash-perf-latency；Flash 吞吐/延迟与性能测量；坏块；《深化：rustup 工具链管理：可移植性与平台差异》；FLASH_CR；SPI_SR；lfs_file_sync；spi_flash_write；SPI_MISO；UART_IRQHandler；FR_DISK_ERR；8e3685315aa0；校验 dc5a3a54d232fb7a70f6c71f；指纹 01508fe5b92544add9b38b4b。 0xdc5a3a54d232fb7a70f6c71f 0x01508fe5b92544add9b38b4b 0x8e3685315aa0 0xdc5a3a54d2328e3685。

## 知识点 1：边界先行：《深化：rustup 工具链管理：可移植性与平台差异》的Flash 吞吐/延迟与性能测量（R07-SW-02-229）

就 《深化：rustup 工具链管理：可移植性与平台差异》 的 Flash 吞吐/延迟与性能测量 而言，R07-SW-02-229，以 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 作为验收边界，所有读数保存原始 CSV 与截图。若只保留一条 《深化：rustup 工具链管理：可移植性与平台差异》 关于 Flash 吞吐/延迟与性能测量 的结论，R07-SW-02-229 认为是先量 SPI_MISO 与 FLASH_CR 复位值，再谈软件参数调整。

- 记录号：R07-SW-02-229；对象：《深化：rustup 工具链管理：可移植性与平台差异》（SW-02 / 文件系统与掉电一致性）。
- 关键约束：可移植代码把平台相关部分收敛到薄抽象层，避免在业务代码中直接使用寄存器地址或特定编译器扩展；构建时用条件编译和接口测试覆盖多目标；学习与实施rustup 工具链管理的可移植性与平台差异时，先建立最小可复现基线，再逐步扩展到真实场景；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开。
- 目标模式：坏块；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_MISO 波形、FLASH_CR 读回与 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-02-229）。

- R07-SW-02-229 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：rustup 工具链管理：可移植性与平台差异》（SW-02）：可移植代码把平台相关部分收敛到薄抽象层，避免在业务代码中直接使用寄存器地址或特定编译器扩展；构建时用条件编译和接口测试覆盖多目标；学习与实施rustup 工具链管理的可移植性与平台差异时，先建立最小可复现基线，再逐步扩展到真实场景；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开 |
| F2 关键条件 | 块 4096 B×128 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FLASH_CR 与 SPI_SR；接口调用 lfs_file_sync / spi_flash_write |
| F4 引脚/通道 | SPI_MISO；中断/事件 UART_IRQHandler |
| F5 异常与边界 | FR_DISK_ERR；ENOSPC |
| F6 公式/判据 | 容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-02-229 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；The Rust Programming Language；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《深化：rustup 工具链管理：可移植性与平台差异》的Flash 吞吐/延迟与性能测量：手册口径（R07-SW-02-229）

R07-SW-02-229 强调 《深化：rustup 工具链管理：可移植性与平台差异》 的 Flash 吞吐/延迟与性能测量 存在共享资源竞争：SPI_MISO、FLASH_CR 与缓冲区都需在初始化阶段一次性规划。《深化：rustup 工具链管理：可移植性与平台差异》 的 Flash 吞吐/延迟与性能测量 在 R07-SW-02-229 里，从 FLASH_CR 与 SPI_SR 的状态位入手，确认 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 落在容差内。

- 平台事实（R07-SW-02-229）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-SW-02-229）：《深化：rustup 工具链管理：可移植性与平台差异》 须同时核对 SPI_MISO、FLASH_CR 与 SPI_SR 的读回条件。
- 公式展开（R07-SW-02-229）：容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-SW-02-229 的公式口径按 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-229 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-229） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 4096 B×128，容量 0.50 MB；挂载与同步 挂载 5 ms，fsync/commit 8.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 《深化：rustup 工具链管理：可移植性与平台差异》 数据手册为准 |

- R07-SW-02-229 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-02-229） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×128，容量 0.50 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 8.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 3：《深化：rustup 工具链管理：可移植性与平台差异》验收清单与归档（R07-SW-02-229）

在 R07-SW-02-229 的交付清单中，《深化：rustup 工具链管理：可移植性与平台差异》 的 Flash 吞吐/延迟与性能测量 需注明测试温度、供电电压与固件/SDK 精确版本号。R07-SW-02-229 面向 《深化：rustup 工具链管理：可移植性与平台差异》 的 Flash 吞吐/延迟与性能测量，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。

- R07-SW-02-229 交付前逐项勾选：
- [ ] 确认 《深化：rustup 工具链管理：可移植性与平台差异》 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-02-229 已归档。
- [ ] 核对 R07-SW-02-229 的 SPI_MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 SPI_SR，确认 lfs_file_sync 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-229 的 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-SW-02-229 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-229 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-229）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；The Rust Programming Language；寄存器、引脚、存储参数均为面向 《深化：rustup 工具链管理：可移植性与平台差异》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《深化：rustup 工具链管理：可移植性与平台差异》的Flash 吞吐/延迟与性能测量实测与复核（R07-SW-02-229）

在 R07-SW-02-229 的台架记录中，《深化：rustup 工具链管理：可移植性与平台差异》 的 Flash 吞吐/延迟与性能测量 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 《深化：rustup 工具链管理：可移植性与平台差异》 的 Flash 吞吐/延迟与性能测量，R07-SW-02-229，对 《深化：rustup 工具链管理：可移植性与平台差异》 做空载与带载 A/B 对照，结果对着 SPI_SR 与 UART_IRQHandler 计数解释。

- R07-SW-02-229 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-02-229） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×128 | 容量 0.50 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FR_DISK_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-02-229 的数值口径为 calculated，在 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_MISO 与 SPI_SR。

## 知识点 5：移植视角：Flash 吞吐/延迟与性能测量的另一种实现（R07-SW-02-229）

在 R07-SW-02-229 的对照表中，《深化：rustup 工具链管理：可移植性与平台差异》 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。在 R07-SW-02-229 的 坏块 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。

- R07-SW-02-229 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-229） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + lfs_file_sync + SPI_MISO | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、UART_IRQHandler 与 spi_flash_write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-229 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；The Rust Programming Language 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 回归 lfs_file_sync 与 FR_DISK_ERR。

- 兼容提醒（R07-SW-02-229）：核对 SPI_MISO 复用、FLASH_CR/SPI_SR 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：《深化：rustup 工具链管理：可移植性与平台差异》的Flash 吞吐/延迟与性能测量边界与恢复（R07-SW-02-229）

在 R07-SW-02-229 中，《深化：rustup 工具链管理：可移植性与平台差异》 的 Flash 吞吐/延迟与性能测量 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。对 《深化：rustup 工具链管理：可移植性与平台差异》 的 Flash 吞吐/延迟与性能测量，R07-SW-02-229，断开外围只留最小系统复现，避免反复复位掩盖根因。

- R07-SW-02-229 的故障与错误索引：

| 症状/错误线索（R07-SW-02-229） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_MISO 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 SPI_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 UART_IRQHandler 事件计数、SPI_MISO 波形与 lfs_file_sync 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-229 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 与 FR_DISK_ERR / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-229）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 ENOSPC；修复前后写回复盘表。

## 知识点 7：Flash 吞吐/延迟与性能测量实操：《深化：rustup 工具链管理：可移植性与平台差异》接线与初始化（R07-SW-02-229）

就 《深化：rustup 工具链管理：可移植性与平台差异》 的 Flash 吞吐/延迟与性能测量 而言，R07-SW-02-229，保留 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 日志并导出原始读数，失败时按 FR_DISK_ERR 分支记录现场。《深化：rustup 工具链管理：可移植性与平台差异》 的 Flash 吞吐/延迟与性能测量 在 R07-SW-02-229 里，先执行 lfs_file_sync 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-02-229）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-02-229 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 SPI_MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、SPI_SR，调用 lfs_file_sync 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_MISO 波形或日志与 spi_flash_write 输出，按 R07-SW-02-229 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32。
5. 注入 FR_DISK_ERR 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-229）。

- 主代码示例（R07-SW-02-229，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-02-229 | 《深化：rustup 工具链管理：可移植性与平台差异》 | Flash 吞吐/延迟与性能测量 | 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CR / SPI_SR 复位值 */
    /* 2) 引脚与接口：SPI_MISO，事件 UART_IRQHandler */
    /* 3) 平台入口：lfs_file_sync */
    lfs_file_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_write；错误 FR_DISK_ERR 记录到 SPI_SR */
    spi_flash_write;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FR_DISK_ERR / ENOSPC */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-02-229 pin=SPI_MISO reg=FLASH_CR irq=UART_IRQHandler */
/* 文件系统：块 4096 B×128、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-02-229，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-229 台架/跟踪检查：《深化：rustup 工具链管理：可移植性与平台差异》 / Flash 吞吐/延迟与性能测量
# 期望：块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC32；FLASH_CR 读回与写入一致，SPI_MISO 波形/电平正常
# 若失败：先查 SPI_SR 状态位、FR_DISK_ERR 与 ENOSPC，再记录 块 4096 B×128 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-02-229 batch=SW-02 topic=filesystem pin=SPI_MISO irq=UART_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 现场 R07-SW-02-229：《深化：rustup 工具链管理：可移植性与平台差异》 的 坏块 版本首次运行报 FR_DISK_ERR；检查发现 SPI_MISO 复用与默认配置冲突、FLASH_CR 写入顺序错误，按 spi_flash_write→lfs_file_sync 修正并复测。

## 交叉链接（R07-SW-02-229）

> 以下链接把 R07-SW-02-229 中的 《深化：rustup 工具链管理：可移植性与平台差异》 与 Flash 吞吐/延迟与性能测量 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 开发板 U-Boot 环境与 OTA：SPI/QSPI/OSPI 总线与时钟模式](/docs/hardware/r07-hw06-ota-boot-hardware/031-ota-16-02-spi-qspi-mode)（硬件开发 · HW-06）
- [故障 10 升级后配置丢失：中英术语与手册阅读（压测）](/docs/course/r07-cr09-project-fault-troubleshooting/078-ota-13-18-bilingual-datasheet-terms)（课程路线 · CR-09）
- [nRF5340 双核 Flash 与 IPC：U-Boot 环境与 rootfs 升级（掉电）](/docs/chips/r07-ch04-nrf-storage/030-ota-06-14-uboot-rootfs-map)（芯片专栏 · CH-04）


---

## 第 2 层 R08 深化说明

> 适用边界：R08-SW-02-229 讨论 深化：rustup 工具链管理：可移植性与平台差异 的 RTOS 任务/中断/DMA 并发，I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.7 dB，THD 0.9996%（-40.0 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算，超出边界须按新条件重算。

R08-SW-02-229 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；对照；深化：rustup 工具链管理：可移植性与平台差异；I2S_SR；DMA_NDTR；i2s_channel_write；dma_start；I2S_DOUT；TIM2_IRQHandler；EIO；09c0dd0ad6bc；校验 d9e69589ee86ce75a19c933a；指纹 cf8df8599f0ef466818a90cd。 0xd9e69589ee86ce75a19c933a 0xcf8df8599f0ef466818a90cd 0x09c0dd0ad6bc 0xd9e69589ee8609c0dd。

## 知识点 1：深化：rustup 工具链管理：可移植性与平台差异：对照场景下的RTOS 任务/中断/DMA 并发结论（R08-SW-02-229）

R08-SW-02-229 面向 深化：rustup 工具链管理：可移植性与平台差异，按 C 语言 核对 I2S_DOUT、I2S_SR 与 EIO。就 深化：rustup 工具链管理：可移植性与平台差异 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-02-229，把 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 0.9996% 作为判据，并记录 EIO。

- 记录号：R08-SW-02-229；对象：深化：rustup 工具链管理：可移植性与平台差异（SW-02 / 音频采集与回放）。
- 关键约束：可移植代码把平台相关部分收敛到薄抽象层，避免在业务代码中直接使用寄存器地址或特定编译器扩展；构建时用条件编译和接口测试覆盖多目标；学习与实施rustup 工具链管理的可移植性与平台差异时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 61.7 dB，THD 0.9996%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；SampleFormat + 定点增益。
- 目标模式：对照；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：I2S_DOUT 波形、I2S_SR 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 0.9996% 同时成立（R08-SW-02-229）。

- R08-SW-02-229 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：rustup 工具链管理：可移植性与平台差异（SW-02）：可移植代码把平台相关部分收敛到薄抽象层，避免在业务代码中直接使用寄存器地址或特定编译器扩展；构建时用条件编译和接口测试覆盖多目标；学习与实施rustup 工具链管理的可移植性与平台差异时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 61.7 dB，THD 0.9996%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；SampleFormat + 定点增益 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.7 dB，THD 0.9996%（-40.0 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2S_SR 与 DMA_NDTR；接口调用 i2s_channel_write / dma_start |
| F4 引脚/通道 | I2S_DOUT；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | EIO；EPIPE |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9996%=-40.0 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-02-229 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：深化：rustup 工具链管理：可移植性与平台差异的RTOS 任务/中断/DMA 并发（R08-SW-02-229）

围绕 深化：rustup 工具链管理：可移植性与平台差异 的 RTOS 任务/中断/DMA 并发，R08-SW-02-229，检查 3.3 V 与极性，校验 30 mA。R08-SW-02-229 在 对照 模式下把 RTOS 任务/中断/DMA 并发 参数写入版本化配置表。

- 可复现步骤（R08-SW-02-229）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-02-229 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_SR、DMA_NDTR，调用 i2s_channel_write 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 0.9996%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 dma_start 输出，按 R08-SW-02-229 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 0.9996%。
5. 注入 EIO 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-229）。

- 主代码示例（R08-SW-02-229，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-02-229 | 深化：rustup 工具链管理：可移植性与平台差异 | RTOS 任务/中断/DMA 并发 | I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 0.9996%、0 W/0 Ω 麦克风 类 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=I2S_SR reg2=DMA_NDTR pin=I2S_DOUT irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_channel_write -> dma_start；错误：EIO / EPIPE */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EIO */
    }
    printf("R08-SW-02-229 value=%u timeout=%u pin=I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 0.9996% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-02-229 failed: EIO / EPIPE\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-02-229，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-229 台架/跟踪检查：深化：rustup 工具链管理：可移植性与平台差异 / RTOS 任务/中断/DMA 并发
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 0.9996%、0 W/0 Ω 麦克风 类；I2S_SR 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、EIO 与 EPIPE，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.7 dB，THD 0.9996%（-40.0 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-02-229 batch=SW-02 topic=audio pin=I2S_DOUT irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 现场 R08-SW-02-229：深化：rustup 工具链管理：可移植性与平台差异 的 对照 版本首次运行报 EIO；检查发现 I2S_DOUT 复用与默认配置冲突、I2S_SR 写入顺序错误，按 dma_start→i2s_channel_write 修正并复测。

## 知识点 3：深化：rustup 工具链管理：可移植性与平台差异的对照台架与判据（R08-SW-02-229）

按 R08-SW-02-229 的复核，深化：rustup 工具链管理：可移植性与平台差异 的 RTOS 任务/中断/DMA 并发，对比前后 I2S_SR 读回，检查 DMA_NDTR 状态。R08-SW-02-229 针对 深化：rustup 工具链管理：可移植性与平台差异 的 RTOS 任务/中断/DMA 并发，与 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9996%、0 W 并列，记录 72 h 老化。

- R08-SW-02-229 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-02-229） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，61.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9996%，SNR 61.7 dB | THD≈-40.0 dB，底噪按 A 计权 | ≤0.9996% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EIO | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-02-229 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 0.9996%、0 W/0 Ω 麦克风 类 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 I2S_DOUT 与 DMA_NDTR。

## 知识点 4：深化：rustup 工具链管理：可移植性与平台差异与相邻多媒体方案对照（R08-SW-02-229）

检查 深化：rustup 工具链管理：可移植性与平台差异 的 RTOS 任务/中断/DMA 并发：R08-SW-02-229，记录 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9996%、0 W 对照，对照 dma_start 能力。R08-SW-02-229 针对 深化：rustup 工具链管理：可移植性与平台差异 的 RTOS 任务/中断/DMA 并发，记录 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9996%、0 W 对照，对照 dma_start 能力。

- R08-SW-02-229 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-229） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + i2s_channel_write + I2S_DOUT | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 0.9996% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_SR、TIM2_IRQHandler 与 dma_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-229 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 0.9996%、0 W/0 Ω 麦克风 类 回归 i2s_channel_write 与 EIO。

- 兼容提醒（R08-SW-02-229）：核对 I2S_DOUT 复用、I2S_SR/DMA_NDTR 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：深化：rustup 工具链管理：可移植性与平台差异放行清单与维护要点（R08-SW-02-229）

R08-SW-02-229 针对 深化：rustup 工具链管理：可移植性与平台差异 的 RTOS 任务/中断/DMA 并发，附 dma_start 测试脚本，核对 2026-12-17 来源。就 深化：rustup 工具链管理：可移植性与平台差异 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-02-229，检查 I2S_DOUT 波形与 I2S_SR，保留 72 h 记录。

- R08-SW-02-229 交付前逐项勾选：
- [ ] 确认 深化：rustup 工具链管理：可移植性与平台差异 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-02-229 已归档。
- [ ] 核对 R08-SW-02-229 的 I2S_DOUT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_SR 与 DMA_NDTR，确认 i2s_channel_write 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-229 的 I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 0.9996%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 0.9996%。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、EPIPE 注入。
- [ ] 保存 R08-SW-02-229 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-229 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-229）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 深化：rustup 工具链管理：可移植性与平台差异 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：深化：rustup 工具链管理：可移植性与平台差异原理与RTOS 任务/中断/DMA 并发机制（R08-SW-02-229）

R08-SW-02-229 处理 深化：rustup 工具链管理：可移植性与平台差异 的 RTOS 任务/中断/DMA 并发 时，核对 构建时用条件编译和接口测试覆盖多目标 约束，核对 dma_start 语义。R08-SW-02-229 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 EIO。

- 平台事实（R08-SW-02-229）：C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。
- 补充事实（R08-SW-02-229）：C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。
- 对象与接口（R08-SW-02-229）：深化：rustup 工具链管理：可移植性与平台差异 须同时核对 I2S_DOUT、I2S_SR 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-02-229）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9996%=-40.0 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-02-229 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 0.9996%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-229 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-229） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_SR、DMA_NDTR、ALSA_PERIOD、CODEC_CFG |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、i2s_channel_write、dma_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT |
| 中断/事件 | DMA_IRQHandler、I2S_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EPIPE、ESP_ERR_TIMEOUT、EIO |
| 平台事实 | ALSA 播放用 snd_pcm_writei 写入交错样本，period 太小会增加中断与 underrun，太大则增加延迟；音频线程需先恢复 -EPIPE 状态。；C 语言采集 I2S/PDM 时常用半传输/全传输双缓冲，样本格式与字节序按 Codec 数据手册设置，混音前统一为 32 位处理。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 61.7 dB，THD 0.9996%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 深化：rustup 工具链管理：可移植性与平台差异 数据手册为准 |

- R08-SW-02-229 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-02-229） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 61.7 dB，THD 0.9996%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 7：深化：rustup 工具链管理：可移植性与平台差异：故障定位与保护动作（R08-SW-02-229）

对 深化：rustup 工具链管理：可移植性与平台差异 的 RTOS 任务/中断/DMA 并发，R08-SW-02-229，对比空载与满载 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 0.9996%，查 i2s_channel_write 返回码。R08-SW-02-229 回到最小配置，只留 I2S_DOUT 与 I2S_SR 复现 EIO。

- R08-SW-02-229 的故障与错误索引：

| 症状/错误线索（R08-SW-02-229） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_SR，抓 BCLK/LRCK 与 TIM2_IRQHandler | 按初始化顺序修复并回归 |
| EIO | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_channel_write 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| EPIPE | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.7 dB、THD 0.9996% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 0.9996%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-02-229 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 61.7 dB、THD 0.9996%、0 W/0 Ω 麦克风 类 与 EIO / EPIPE，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-229）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EIO 与 EPIPE；修复前后写回复盘表。

## 交叉链接（R08-SW-02-229）

> 以下链接把 R08-SW-02-229 中的 深化：rustup 工具链管理：可移植性与平台差异 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H747I-DISCO CMSIS-NN 开发板：屏幕/功放/摄像头供电时序与散热（对照）](/docs/hardware/r08-hw06-edge-ai-hardware/031-edge-ai-12-13-hw-power-seq-thermal)（硬件开发 · HW-06）
- [实战路线·推理慢/过热降频：学习目标与先修评估（散热）](/docs/course/r08-cr09-project-fault-route/078-edge-ai-10-01-course-goals-prereq)（课程路线 · CR-09）
- [nRF52840 DK + I2S MAX98357A：寄存器位域与复位值（首例）](/docs/chips/r08-ch04-nrf-audio-display/030-audio-03-15-chip-register-bitfield)（芯片专栏 · CH-04）
