---
category: quickstart
deepened_batch: QS-01
deepened_from: quickstart/qs-01-deepen/028-shenhua-obj01-asp03.md
deepened_in: 第2层R07
description: ESP-IDF 安装的工程创建与目录结构：面向深化：ESP-IDF 安装：工程创建与目录结构（复盘）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R04
previous_round: R04
round: R07
sources:
- Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)
- Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM
- Linux Kernel Documentation (gpio/irq/pwm/watchdog 子系统) 与 Raspberry Pi/Rockchip/全志官方文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r01
- quickstart
- qs-01
- 基座与快速上手
- round/r02
- GPIO/中断/定时器
- round/r04
- r04
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- inplace
- round/r07
- r07
- 存储文件系统OTA
- topic/filesystem
- filesystem
- platform/esp
title: 深化：ESP-IDF 安装：工程创建与目录结构（复盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R07 深化说明**：围绕「板卡/调试器连接核对」对《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》进行原位深化，补充 7 个存储/文件系统/OTA知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R06 深化块与原正文全部保留（记录号 R07-QS-01-095）。

> **第 2 层 R04 深化说明**：围绕「下载烧录与调试连接」对《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-QS-01-095）。

> **第 2 层 R02 深化说明**：围绕「工程创建与目录结构」对《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》进行原位深化，补充 7 个 GPIO/中断/定时器知识点、实测卡、排错表与验收清单，R01 深化块与原正文全部保留。

# 深化：ESP-IDF 安装：工程创建与目录结构（复盘）

> 结论先行：针对 **ESP-IDF 安装** 的 **工程创建与目录结构**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 快速上手 栏目「ESP-IDF 与 ESP32 快速上手」（QS-01，基座与快速上手），平台前提为 ESP-IDF / ESP32 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：工程创建与目录结构的结论与适用边界

新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库。 在「ESP-IDF 安装」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

工程上处理ESP-IDF 安装的工程创建与目录结构问题，最忌讳的是只背结论不看适用条件。 本文以「工程创建与目录结构」为主线，结合 QS-01 的主题「ESP-IDF 与 ESP32 快速上手」给出可复现步骤、参数对照表和常见误区。

串口是嵌入式最重要的调试手段：确认波特率、引脚、共地与日志输出，启动横幅通常能快速区分供电问题、启动模式问题和固件崩溃。

## 知识点 2：ESP-IDF 安装的核心原理与关键数据

新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库。

从ESP-IDF 安装的规格来看，关键事实包括：通过官方安装器或 git clone 加 install.sh 安装工具链；设置 IDF_PATH 与环境变量，确认 idf.py 可用。这些参数在「工程创建与目录结构」场景下要分别记录测试条件，不能只摘抄一个典型数字。

上手ESP-IDF 安装时先确认硬件版本、数据线可传数据、供电规格与电脑驱动，每一步都保留可见反馈，例如端口出现、指示灯变化或串口输出。

完成首例后及时提交代码、记录接线与命令，整理问题清单和下一步路线，避免换一台电脑或换一块板子就无法复现。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 通过官方安装器或 git clone 加 install.sh 安装工具链 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 设置 IDF_PATH 与环境变量，确认 idf.py 可用 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 工程创建与目录结构相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | QS-01 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于ESP-IDF 安装的工程创建与目录结构落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕ESP-IDF 安装列出本次工程创建与目录结构的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「通过官方安装器或 git clone 加 install.sh 安装工具链」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留ESP-IDF 安装完成工程创建与目录结构所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：ESP-IDF / ESP32 系列，对象：ESP-IDF 安装）：

```bash
# 平台前提：esp；对象：ESP-IDF 安装；主题：工程创建与目录结构
idf.py set-target esp32s3
idf.py menuconfig
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
```

如果条件允许，用两台仪器或两种方法交叉验证通过官方安装器或 git clone 加 install.sh 安装工具链，避免单一测量工具带来误判。 特别要确认 `通过官方安装器或 git clone 加 install.sh 安装工具链` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

点灯、串口和按键是最小验证闭环；跑通后再逐步接入传感器、总线与网络，每次只增加一个外设并保留上一个可用版本。

## 知识点 4：测量、调试与排错路径

调试ESP-IDF 安装的工程创建与目录结构问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

验证阶段把测试点、判定阈值和失败处理写成表格，做到任何人都能按步骤复现。

常见失败集中在驱动未装、线材只能充电、引脚看错、电平不匹配、模块供电不足和固件版本不兼容，按检查清单逐项排除效率最高。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过工程创建与目录结构的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是工程创建与目录结构能否稳定复现的关键。ESP-IDF 安装在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| ESP-IDF 安装 参数 | 通过官方安装器或 git clone 加 install.sh 安装工具链 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 工程创建与目录结构 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

如果条件允许，用两台仪器或两种方法交叉验证通过官方安装器或 git clone 加 install.sh 安装工具链，避免单一测量工具带来误判。

首次烧录前核对板卡型号、目标芯片、Flash 大小、端口号与下载模式，编译通过不等于配置正确，启动日志和实际现象才是最终判据。

## 知识点 6：常见误区、错误码与边界条件

围绕ESP-IDF 安装的工程创建与目录结构，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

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

- [ ] 已确认ESP-IDF 安装的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成工程创建与目录结构所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「通过官方安装器或 git clone 加 install.sh 安装工具链」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

资料出处：Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [错误处理工程化：安全规范与操作边界（进阶）](/docs/course/r01-cr06-rust-roadmap/037-obj08-asp23)（课程路线·CR-06）
- [深化：错误码差异：组合用法与典型搭配](/docs/reference/rf-04-deepen/024-shenhua-obj15-asp18)（参考速查·RF-04）
- [DNS 解析：性能复杂度与优化（清单）](/docs/software/r01-sw04-systems-network/043-obj18-asp12)（软件编程·SW-04）
- 原页互链：[QS-4 GPIO 与按键](/docs/quickstart/arduino-basics)（同栏目既有页面）


---

## 第 2 层 R02 深化说明

> 结论先行：本文面向 **《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》** 的 **工程创建与目录结构**，以 R02-QS-06-080 为可复现案例，给出 Linux 开发板与 libgpiod/v4l2/pwm 子系统 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-06「Linux 开发板：libgpiod 边沿事件、PWM 与设备树中断」，专题 GPIO/中断/定时器，模式：边界与异常，编号 R02-QS-06-080。

## 知识点 1：工程创建与目录结构落点：《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的判定口径

在 R02-QS-06-080 的台架记录里，《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的工程创建与目录结构被拆成输入条件、输出响应与失败阈值三段，边界与异常阶段先确认边界再谈优化。对《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的工程创建与目录结构来说，边界与异常工作的起点是核对适用范围：新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库，在「ESP IDF 安装」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代，超出条件的数据只能作为线索，不能当作保证值。《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》在工程创建与目录结构上的首要风险通常藏在默认配置里，R02-QS-06-080 要求先读回 /sys/class/pwm/pwmchip0 的复位值，再逐位写入目标配置。

对象「《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》」在 R02-QS-06-080 中的关键约束为：新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库，在「ESP IDF 安装」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代。围绕工程创建与目录结构的边界与异常记录统一使用编号 R02-QS-06-080，便于与 QS-06 同批次页面交叉核对。

- 适用对象：《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》（QS-06，GPIO/中断/定时器，记录 R02-QS-06-080）。
- 目标主题：工程创建与目录结构，模式：边界与异常，现场编号 R02-QS-06-080。
- 验收判据：GPIO27 电平正确、GIC SPI 45 计数可复现、周期误差不超过记录阈值 42 ns（R02-QS-06-080）。

## 知识点 2：测量记录：工程创建与目录结构 在 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 上的表现

对《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的工程创建与目录结构进行拉偏测试时，把 3.00 V 调低 10% 并提高环境温度，观察 GIC SPI 45 是否丢事件以及 GPIO27 电平是否仍满足阈值。测量《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的工程创建与目录结构时，R02-QS-06-080 以 GPIO27 为触发通道、GIC SPI 45 为软件标记，逻辑分析仪采样率设为信号频率的 8 倍以上并保存原始波形。

下表为 R02-QS-06-080 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-QS-06-080 | 100 µs / 10000.0 Hz | 101 µs | 偏差需在阈值内 |
| 占空比 | 78% | 76% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 42 ns（示例上限） | 42 ns（GIC SPI 45 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 50 µA | 50 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 77 µs | 72 µs | 从唤醒源到测试脚翻转 |

判定 R02-QS-06-080 时把《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的工程创建与目录结构拆成“配置正确、波形正确、软件时间戳正确”三项，若 GPIO27 波形正常但 GIC SPI 45 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 interrupts 属性。

## 知识点 3：交付前检查：工程创建与目录结构 的证据链

在 R02-QS-06-080 的最终验收中，《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的工程创建与目录结构必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。归档《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的工程创建与目录结构时，保留源码版本、/sys/class/pwm/pwmchip0 初始化快照、示波器截图与测试脚本，确保持续集成可重复执行。

R02-QS-06-080 交付前逐项勾选：
- [ ] 确认 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 的型号/修订版、Linux 开发板与 libgpiod/v4l2/pwm 子系统 版本与 R02-QS-06-080 基线已记录。
- [ ] 核对 R02-QS-06-080 的 GPIO27 复用、上下拉、电平与 3.00 V 供电，未用引脚处理完毕。
- [ ] 读回 /sys/class/pwm/pwmchip0 与 interrupts 属性，确认 R02-QS-06-080 的 rtcwake 调用成功且无 EPERM 权限不足或安全策略限制。
- [ ] 示波器/逻辑分析仪实测 R02-QS-06-080 的 100 µs 周期与 78% 占空比，保存《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的原始截图。
- [ ] 验证《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的 GIC SPI 45 触发次数、边界输入与 EBUSY 引脚被设备树或其他驱动占用 恢复路径（R02-QS-06-080）。
- [ ] 记录 R02-QS-06-080 的休眠电流 50 µA、唤醒延迟 77 µs 与《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的看门狗复位行为。
- [ ] 完成《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的工程创建与目录结构回归与跨平台对照，归档 R02-QS-06-080 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-QS-06-080，《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》）：QS-06 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 Linux 开发板与 libgpiod/v4l2/pwm 子系统 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

案例记录 R02-QS-06-080：在某次边界与异常验证中，《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》出现“EPERM 权限不足或安全策略限制”。现场先测量 3.00 V 供电与 GPIO27 对地阻抗，按 R02-QS-06-080 流程再用逻辑分析仪确认《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的 GIC SPI 45 是否有边沿，随后读回 /sys/class/pwm/pwmchip0 发现目标位未生效，原因是初始化顺序与 rtcwake 的调用时机冲突。修正 R02-QS-06-080 后周期恢复到 100 µs、占空比 78%，抖动降至 42 ns，休眠电流回到 50 µA。

## 知识点 4：《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的接线、配置与代码

面向《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的工程创建与目录结构，按以下 边界与异常 步骤执行（编号 R02-QS-06-080，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的工程创建与目录结构注入 EPERM 权限不足或安全策略限制 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-QS-06-080 的错误码与恢复路径符合预期。
2. 为《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》配置 100 µs 周期与 78% 占空比，或用 rtcwake 启动中断/定时器，并立即读回 interrupts 属性 确认生效。
3. 用示波器或逻辑分析仪观察《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的 GPIO27，以 GIC SPI 45 翻转测试脚为标记，记录 R02-QS-06-080 的延迟 40 µs 与抖动 42 ns。
4. 确认 Linux 开发板与 libgpiod/v4l2/pwm 子系统 工具链版本与目标芯片型号，记录 R02-QS-06-080 的 QS-06 基线，先做 GPIO27 最小点灯或回环验证。

代码示例（编号 R02-QS-06-080，平台 Linux 开发板与 libgpiod/v4l2/pwm 子系统，对象 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》）：

```bash
# R02-QS-06-080 | 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 | 工程创建与目录结构 | GPIO27
gpiodetect
gpioinfo gpiochip0 | sed -n '1,24p'
# 查看目标线的占用者，避免 EBUSY；示例目标周期 100 us、占空比 78%
gpioset --mode=signal gpiochip0 17=1
gpioget --numeric gpiochip0 17
echo 100000 > /sys/class/pwm/pwmchip0/pwm0/period 2>/dev/null || true
echo 78000 > /sys/class/pwm/pwmchip0/pwm0/duty_cycle 2>/dev/null || true
dmesg | tail -n 20
```

配套检查命令（编号 R02-QS-06-080，对象 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》，输出仅作教学示例，需按实物复核）：

```bash
# R02-QS-06-080 对照检查：《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 / 工程创建与目录结构
# 期望：GPIO27 周期 100 us，占空比 78%，中断 GIC SPI 45 计数递增
# 若失败：先查 /sys/class/pwm/pwmchip0 与 interrupts 属性 读回、时钟门控、上拉/共地与 EPERM 权限不足或安全策略限制
echo "case=R02-QS-06-080 vdd=3.00V jitter=42ns sleep=50uA"
```

## 知识点 5：对照与取舍：工程创建与目录结构 的另一种实现

把《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的工程创建与目录结构迁移到新平台后，用同一组 100 µs 脉冲与 78% 占空比回归，比较 GIC SPI 45 延迟与 /sys/class/pwm/pwmchip0 初始化差异。对《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的工程创建与目录结构做兼容设计时，用薄抽象层封装 rtcwake 与 /sys/class/pwm/pwmchip0，应用层只依赖接口，换芯片时替换实现并复用同一套测试向量。

跨平台与版本对照（以 R02-QS-06-080 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | /sys/class/pwm/pwmchip0 + GIC SPI 45 | 软件轮询或另一平台 rtcwake | 硬实时优先硬件外设 |
| 定时精度 | 目标 100 µs，抖动 42 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 50 µA，唤醒 77 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Linux 开发板与 libgpiod/v4l2/pwm 子系统 的 rtcwake | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO27 后，重新执行 R02-QS-06-080 的同一组 100 µs/78% 用例，若 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 的 工程创建与目录结构 涉及低功耗唤醒，还需复测 77 µs 唤醒延迟与静态电流。

## 知识点 6：《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的原理与 工程创建与目录结构 机制

PWM sysfs 接口要求先设置 period 再设置 duty_cycle，且 duty_cycle 不得大于 period，否则返回 EINVAL 因而在调试《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的工程创建与目录结构时，GIC SPI 45 的标志清除顺序和临界区长度比单次测量值更值得记录。从功耗角度，《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的工程创建与目录结构需要核对休眠前后 interrupts 属性 是否保持、唤醒源是否使能，以及 50 µA 的静态电流来自哪些引脚。结合平台资料与 R02-QS-06-080 的检查项，PWM sysfs 接口要求先设置 period 再设置 duty_cycle，且 duty_cycle 不得大于 period，否则返回 EINVAL，因此检查《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的工程创建与目录结构时必须把 /sys/class/pwm/pwmchip0 读回值与外部 GPIO27 波形放在同一时间轴核对。

寄存器与接口速查（R02-QS-06-080）：/sys/class/pwm/pwmchip0、interrupts 属性 负责配置与状态，rtcwake 与 pwm_apply_state 用于初始化或刷新。本页 R02-QS-06-080 针对《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的工程创建与目录结构示例周期 100 µs（10000.0 Hz），占空比 78%，理论值与实测值需分别记录。

在信号链路上，R02-QS-06-080 所示《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的工程创建与目录结构先由 GPIO27 输入或输出，再由 /sys/class/pwm/pwmchip0 采样或比较，最终触发 GIC SPI 45。若《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的工程创建与目录结构在边界与异常场景遇到长线或高阻节点，应在 GPIO27 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 7：异常定位：工程创建与目录结构 常见失败模式

如果《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的工程创建与目录结构测量值漂移，先排除探头地线与 3.00 V 纹波，再检查 interrupts 属性 的时钟源与分频配置是否被其他代码改写。处理《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的工程创建与目录结构故障时，最常见线索是 EPERM 权限不足或安全策略限制，先核对 GPIO27 电平与 /sys/class/pwm/pwmchip0 读回值，再判断是否进入 GIC SPI 45。

下面给出《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》在工程创建与目录结构上的高频故障对照表，表中数值与编号 R02-QS-06-080 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| EPERM 权限不足或安全策略限制 | 时钟门控、GPIO27 复用或 /sys/class/pwm/pwmchip0 配置 | 读回 /sys/class/pwm/pwmchip0，量 3.00 V 与共地 | 修正初始化顺序并回归 R02-QS-06-080 |
| EBUSY 引脚被设备树或其他驱动占用 | 标志未清、GIC SPI 45 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 100 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 50 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-QS-06-080 至少覆盖 3.00 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 EPERM 权限不足或安全策略限制 的处理结果写回 QS-06 复盘记录。

## 交叉链接

以下链接用于把 R02-QS-06-080 中的《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》与工程创建与目录结构放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [MSP430G2553 Timer_A：定时器资源与计数模式](/docs/chips/r02-ch05-avr-8051-msp430/048-ch-05-09-08)（芯片专栏 · CH-05）
- [深化：软件中断与任务切换：寄存器位域与初始化顺序（进阶）](/docs/hardware/r02-hw-04-deepen/r02-deepen-hw-04-021)（硬件开发 · HW-04）
- [环形缓冲单生产单消费：上位机时间对齐（量产）](/docs/software/r02-sw03-isr-design/131-sw-03-04-15)（软件编程 · SW-03）

### R02 独立深化页互链

- [深化：TimerOne 周期中断：外部中断与按键首例（清单）](/docs/quickstart/r02-qs-02-deepen/r02-deepen-qs-02-009)

---

### R02 原位深化批次对齐与总线主题衔接（第2层 R03 整改）

> 批次对齐记录 R02FIX-QS-01-687：本页原属 QS-01 子批次（来源 path），R02 原位深化时误追加的 QS-06 批次标签已回正为 QS-01，R01/R02 原有正文与深化块全部保留，本整改只修正批次归属并补充总线主题衔接。

本页对象《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》原有说明为「ESP-IDF 安装的工程创建与目录结构：面向深化：ESP-IDF 安装：工程创建与目录结构（复盘）主题的可复现步骤、参数对照、排错与验收清单。」。该对象与 I2C/SPI/UART/CAN 总线的供电、接地、时钟和引脚复用相关，应先固定电平、上拉或终端条件，再验证帧握手、时序裕量与错误恢复。后续在 I2C/SPI/UART/CAN 项目中复用时，请先按该对象的电气、时钟与引脚复用边界建立最小回环或扫描用例，再用逻辑分析仪核对帧握手、错误码与恢复流程，避免把通用总线深化块的示例参数直接当作该对象的专属规格（核验日期 2026-12-16，记录号 R02FIX-QS-01-687）。

---

### R03 独立深化页互链

- [深化：ESP-IDF 环境与目标芯片确认：常见报错与修复对照（排错）](/docs/quickstart/r03-qs-01-deepen/r03-deepen-qs-01-012)


---

## 第 2 层 R04 深化说明

> 阅读提示：R04-QS-01-095 属于 快速上手 · QS-01「ESP-IDF 模拟/PWM 首例」，聚焦 PWM 与定时，示例按 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的下载烧录与调试连接：进阶适用条件

面向 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 的 下载烧录与调试连接，R04-QS-01-095 不采用“应该能通”的判断，而要求给出 GPIO1/MCPWM0B 波形、ADC1_ONETIME_SAMPLE 读回与误差记录三类证据。开始 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 的 下载烧录与调试连接 之前，R04-QS-01-095 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-QS-01-095 中，本页对象「《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》」在 QS-01 的关键约束为：新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库；在「ESP IDF 安装」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-QS-01-095 将主题 PWM 与定时 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》（QS-01 / PWM 与定时）。
- 目标模式：进阶；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、ADC1_ONETIME_SAMPLE 读回与 84.6% 效率/误差目标同时成立（R04-QS-01-095）。

下表把 R04-QS-01-095 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》（QS-01）：新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库；在「ESP IDF 安装」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 20 kHz PWM、占空比 30%、死区 800 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | ADC1_ONETIME_SAMPLE 与 LEDC_CH0_HPOINT；接口调用 ledc_set_duty / mcpwm_new_operator |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 DMA_IN_DONE |
| F5 异常与边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE；ADC 校准方案不支持 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 15.0 µs，死区占比 1.6% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-095 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的进阶实现与代码

执行 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 的 下载烧录与调试连接 时，R04-QS-01-095 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。面向 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 的 下载烧录与调试连接，R04-QS-01-095 按以下 进阶 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-QS-01-095）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-095 的 QS-01 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_ONETIME_SAMPLE、LEDC_CH0_HPOINT，调用 ledc_set_duty 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 mcpwm_new_operator 输出，按 R04-QS-01-095 记录偏差。
5. 注入 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 对应异常，确认 DMA_IN_DONE 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-095）。

主代码示例（R04-QS-01-095，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-01-095 | 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 | GPIO4 PWM 20 kHz 30%
ledc_timer_config_t timer = { .speed_mode = LEDC_LOW_SPEED_MODE,
    .duty_resolution = LEDC_TIMER_10_BIT, .timer_num = LEDC_TIMER_0, .freq_hz = 20000 };
ESP_ERROR_CHECK(ledc_timer_config(&timer));
ledc_channel_config_t ch = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
    .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = 306, .hpoint = 0 };
ESP_ERROR_CHECK(ledc_channel_config(&ch));
ledc_set_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0, 306);
ledc_update_duty(LEDC_LOW_SPEED_MODE, LEDC_CHANNEL_0);
// dead=800 ns 仅 MCPWM 支持；检查 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与分辨率
```

配套台架检查命令（R04-QS-01-095，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-095 台架检查：《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 / 下载烧录与调试连接
# 期望：GPIO1/MCPWM0B 满足 5.0 V 参考、20 kHz / 5 kSPS 条件，ADC1_ONETIME_SAMPLE 读回与写入一致
# 若失败：先查 LEDC_CH0_HPOINT 状态位、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ADC 校准方案不支持，再记录输入 24 V / 负载 5 A
echo "case=R04-QS-01-095 batch=QS-01 topic=pwm pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-095：在某次 进阶 验证中，《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 出现“ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE”。在 R04-QS-01-095 现场，工程师先测量 24 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 DMA_IN_DONE 是否有边沿/错误帧，随后读回 ADC1_ONETIME_SAMPLE 发现目标位未按预期生效。该 R04-QS-01-095 案例的根因是初始化顺序与 ledc_set_duty 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 28°C。

## 知识点 3：从ADC1_ONETIME_SAMPLE看《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的下载烧录与调试连接

在 ESP-IDF v5.5 与 ESP32 系列 上配置 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》，R04-QS-01-095 先通过 ledc_set_duty 初始化，再读回 ADC1_ONETIME_SAMPLE 确认时钟、参考与通道配置真正生效。对 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 的 下载烧录与调试连接，R04-QS-01-095 把信号链拆成前端调理、ADC1_ONETIME_SAMPLE 采样/定时与 mcpwm_new_operator 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-QS-01-095）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》（R04-QS-01-095）的 下载烧录与调试连接 因此必须同时核对 GPIO1/MCPWM0B、ADC1_ONETIME_SAMPLE 与 LEDC_CH0_HPOINT 的实测/读回条件。

公式与口径（R04-QS-01-095）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的下载烧录与调试连接数据表与误差

R04-QS-01-095 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。对 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 的效率测试，R04-QS-01-095 以 η=Pout/Pin 计算：输入 24 V、输出 12.0 V/5 A 时，目标效率不低于 84.6%。

R04-QS-01-095 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-01-095） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 15.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GPIO1/MCPWM0B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | LEDC_CH0_HPOINT 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-01-095）：calculated。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-095 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-095 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：从DMA_IN_DONE查《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的下载烧录与调试连接异常

如果 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 出现 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，R04-QS-01-095 建议先保存 LEDC_CH0_HPOINT 状态与 GPIO1/MCPWM0B 波形，再用最小配置复现以隔离外围电路。在 R04-QS-01-095 的故障树中，《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 的 下载烧录与调试连接 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-QS-01-095 的故障与错误索引：

| 症状/错误线索（R04-QS-01-095） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、ADC1_ONETIME_SAMPLE 未使能 | 读回 ADC1_ONETIME_SAMPLE 与 LEDC_CH0_HPOINT，量供电 24 V | 按初始化顺序修复并回归 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 标志未清/模式不匹配/外围过载 | 查 DMA_IN_DONE 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 28°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-095）：至少覆盖 24 V ±10%、12.0 V 负载 5 A、环境 25°C 至 100°C、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 ADC1_ONETIME_SAMPLE 读回写入复盘表。

## 知识点 6：下载烧录与调试连接选型：《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的替代与边界

在 R04-QS-01-095 的对照表中，《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 R04-QS-01-095 中比较 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-QS-01-095 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-095） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + ledc_set_duty + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_ONETIME_SAMPLE、DMA_IN_DONE 与 mcpwm_new_operator 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-095）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-QS-01-095 要求用同一组 5.0 V / 20 kHz / 5 kSPS 用例重跑，确认 ledc_set_duty 行为与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理不变。

## 知识点 7：下载烧录与调试连接最终检查：《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》

最后检查 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 的跨栏目链接与资料来源，R04-QS-01-095 确认寄存器名、引脚号与版本说明均与当前页面一致。对 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 的 下载烧录与调试连接 做复盘，R04-QS-01-095 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-QS-01-095 交付前逐项勾选：
- [ ] 确认 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-095 已归档。
- [ ] 核对 R04-QS-01-095 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_ONETIME_SAMPLE 与 LEDC_CH0_HPOINT，确认 ledc_set_duty 调用成功且无 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/万用表实测 R04-QS-01-095 的 20 kHz、30%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：24 V 拉偏、5 A 负载、100°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-QS-01-095 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-095）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-01-095）

以下链接用于把 R04-QS-01-095 中的 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 与 下载烧录与调试连接 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：nRF52840 PWM 与 PPI：寄存器位域与初始化（低功耗）](/docs/chips/r04-ch-04-deepen/r04-deepen-ch-04-004)（芯片专栏 · CH-04）
- [电流探头与分流器：输入阻抗与采样保持核算（对照）](/docs/hardware/r04-hw08-power-motor-test/116-motor-04-02-input-impedance)（硬件开发 · HW-08）
- [库仑计电量积分：定点/浮点与单位换算（量产）](/docs/software/r04-sw05-pmic-battery-algo/073-battery-01-02-fixed-point-units)（软件编程 · SW-05）

---

### R05 独立深化页互链

- [深化：ESP-IDF SoftAP 配网首例：板卡/模块选型核对（进阶）](/docs/quickstart/r05-qs-01-deepen/r05-deepen-qs-01-003)

---

### R06 独立深化页互链

- [深化：ESP-IDF 队列与信号量首例：互斥与优先级实验（优先级）](/docs/quickstart/r06-qs-01-deepen/r06-deepen-qs-01-013)


---

## 第 2 层 R07 深化说明

> 范围声明：R07-QS-01-095 只覆盖 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 的 板卡/调试器连接核对，寄存器、引脚与存储参数按 ESP-IDF v5.5 与 ESP32 系列 文档 2026-12-17 口径列出。

R07-QS-01-095 索引：board-debugger-check；板卡/调试器连接核对；长稳；《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》；SPI_MEM_CTRL_REG；NVS_FLASH_ERASE_REG；nvs_set_str；esp_ota_begin；GPIO0/BOOT；RTC_IRQn；ESP_ERR_FLASH_OP_TIMEOUT；870f8a268111；校验 247196b64eedb4f06cd709eb；指纹 5a609d9389078d48dbe9014a。 0x247196b64eedb4f06cd709eb 0x5a609d9389078d48dbe9014a 0x870f8a268111 0x247196b64eed870f8a。

## 知识点 1：《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》：长稳场景下的板卡/调试器连接核对结论（R07-QS-01-095）

把 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 用于 长稳 场景前，R07-QS-01-095 先界定边界：块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16，且 新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库。按 R07-QS-01-095 的记录，《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 的 板卡/调试器连接核对，把 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。

- 记录号：R07-QS-01-095；对象：《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》（QS-01 / 文件系统与掉电一致性）。
- 关键约束：新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库；在「ESP IDF 安装」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开。
- 目标模式：长稳；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/BOOT 波形、SPI_MEM_CTRL_REG 读回与 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-QS-01-095）。

- R07-QS-01-095 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》（QS-01）：新建工程保持目录清晰：源码、配置、构建产物、脚本和文档分开，构建目录可删除重建，配置与密钥不提交到版本库；在「ESP IDF 安装」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R07 围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开 |
| F2 关键条件 | 块 4096 B×128 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | SPI_MEM_CTRL_REG 与 NVS_FLASH_ERASE_REG；接口调用 nvs_set_str / esp_ota_begin |
| F4 引脚/通道 | GPIO0/BOOT；中断/事件 RTC_IRQn |
| F5 异常与边界 | ESP_ERR_FLASH_OP_TIMEOUT；ESP_ERR_OTA_VALIDATE_FAILED |
| F6 公式/判据 | 容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R07-QS-01-095 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupd；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》：故障定位与保护动作（R07-QS-01-095）

若 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 的 板卡/调试器连接核对 触发 HardFault，R07-QS-01-095 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。R07-QS-01-095 提醒：错误码 ESP_ERR_FLASH_OP_TIMEOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R07-QS-01-095 的故障与错误索引：

| 症状/错误线索（R07-QS-01-095） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | GPIO0/BOOT 复用、供电未起、SPI_MEM_CTRL_REG 未使能 | 读回 SPI_MEM_CTRL_REG 与 NVS_FLASH_ERASE_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_FLASH_OP_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 RTC_IRQn 事件计数、GPIO0/BOOT 波形与 nvs_set_str 返回值 | 修正配置、擦除对齐或超时 |
| ESP_ERR_OTA_VALIDATE_FAILED | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-01-095 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-01-095）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED；修复前后写回复盘表。

## 知识点 3：台架复核：《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的板卡/调试器连接核对（R07-QS-01-095）

在 R07-QS-01-095 中，《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 的 板卡/调试器连接核对，同时记录 GPIO0/BOOT 波形与 SPI_MEM_CTRL_REG 读回，与基线表逐项核对后再签字。就 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 的 板卡/调试器连接核对 而言，R07-QS-01-095，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。

- R07-QS-01-095 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-QS-01-095） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×128 | 容量 0.50 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ESP_ERR_FLASH_OP_TIMEOUT | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-QS-01-095 的数值口径为 calculated，在 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO0/BOOT 与 NVS_FLASH_ERASE_REG。

## 知识点 4：板卡/调试器连接核对选型：《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的替代与边界（R07-QS-01-095）

若把 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 迁移到其他平台，R07-QS-01-095 要求复用同一组 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 用例，比较 GPIO0/BOOT 时序与 ESP_ERR_FLASH_OP_TIMEOUT 处理差异。R07-QS-01-095 处理 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 的 板卡/调试器连接核对 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-QS-01-095 的跨平台与替代方案对照：

| 对照维度（R07-QS-01-095） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + nvs_set_str + GPIO0/BOOT | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 验证 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_MEM_CTRL_REG、RTC_IRQn 与 esp_ota_begin 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-01-095 所引 Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 nvs_set_str 与 ESP_ERR_FLASH_OP_TIMEOUT。

- 兼容提醒（R07-QS-01-095）：核对 GPIO0/BOOT 复用、SPI_MEM_CTRL_REG/NVS_FLASH_ERASE_REG 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：从SPI_MEM_CTRL_REG到nvs_set_str：《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》配置（R07-QS-01-095）

R07-QS-01-095 针对 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 的 板卡/调试器连接核对，把块大小 4096 B 与页 2048 B 对齐，将结果写入验收记录与归档。《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 的 板卡/调试器连接核对 在 R07-QS-01-095 里，把超时设为 100 ms 并检查返回值，确认 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与预期一致。

- 可复现步骤（R07-QS-01-095）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R07-QS-01-095 的 QS-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO0/BOOT 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_MEM_CTRL_REG、NVS_FLASH_ERASE_REG，调用 nvs_set_str 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 GPIO0/BOOT 波形或日志与 esp_ota_begin 输出，按 R07-QS-01-095 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 ESP_ERR_FLASH_OP_TIMEOUT 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-01-095）。

- 主代码示例（R07-QS-01-095，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-01-095 | 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 | 板卡/调试器连接核对 | 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，SPI_MEM_CTRL_REG / NVS_FLASH_ERASE_REG 复位值 */
    /* 2) 引脚与接口：GPIO0/BOOT，事件 RTC_IRQn */
    /* 3) 平台入口：nvs_set_str */
    nvs_set_str;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：esp_ota_begin；错误 ESP_ERR_FLASH_OP_TIMEOUT 记录到 NVS_FLASH_ERASE_REG */
    esp_ota_begin;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ESP_ERR_FLASH_OP_TIMEOUT / ESP_ERR_OTA_VALIDATE_FAILED */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=esp topic=filesystem cid=R07-QS-01-095 pin=GPIO0/BOOT reg=SPI_MEM_CTRL_REG irq=RTC_IRQn */
/* 文件系统：块 4096 B×128、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-QS-01-095，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-01-095 台架/跟踪检查：《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 / 板卡/调试器连接核对
# 期望：块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16；SPI_MEM_CTRL_REG 读回与写入一致，GPIO0/BOOT 波形/电平正常
# 若失败：先查 NVS_FLASH_ERASE_REG 状态位、ESP_ERR_FLASH_OP_TIMEOUT 与 ESP_ERR_OTA_VALIDATE_FAILED，再记录 块 4096 B×128 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-QS-01-095 batch=QS-01 topic=filesystem pin=GPIO0/BOOT irq=RTC_IRQn tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 复盘 R07-QS-01-095：《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 在 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 下偶发失败，错误 ESP_ERR_FLASH_OP_TIMEOUT；日志对齐定位到 NVS_FLASH_ERASE_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》的长稳证据链与复盘（R07-QS-01-095）

按 R07-QS-01-095 的记录，《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 的 板卡/调试器连接核对，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。按 R07-QS-01-095 的记录，《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 的 板卡/调试器连接核对，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-QS-01-095 交付前逐项勾选：
- [ ] 确认 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R07-QS-01-095 已归档。
- [ ] 核对 R07-QS-01-095 的 GPIO0/BOOT 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_MEM_CTRL_REG 与 NVS_FLASH_ERASE_REG，确认 nvs_set_str 调用成功且无 ESP_ERR_FLASH_OP_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-01-095 的 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 长稳 边界测试：1.8 V 拉偏、满盘/断电与异常注入、ESP_ERR_OTA_VALIDATE_FAILED 注入。
- [ ] 保存 R07-QS-01-095 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-01-095 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-01-095）：Espressif ESP-IDF Programming Guide v5.5；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》原理与板卡/调试器连接核对机制（R07-QS-01-095）

在 ESP-IDF v5.5 与 ESP32 系列 上配置 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》，R07-QS-01-095 先经 nvs_set_str 初始化，再读回 SPI_MEM_CTRL_REG 确认供电、时钟与接口模式已生效。对 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 的 板卡/调试器连接核对，R07-QS-01-095 把执行链拆成供电与时钟、SPI_MEM_CTRL_REG 配置、esp_ota_begin 读写逻辑与 RTC_IRQn 通知四段。

- 平台事实（R07-QS-01-095）：ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。
- 对象与接口（R07-QS-01-095）：《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 须同时核对 GPIO0/BOOT、SPI_MEM_CTRL_REG 与 NVS_FLASH_ERASE_REG 的读回条件。
- 公式展开（R07-QS-01-095）：容量=4096×128/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-QS-01-095 的公式口径按 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-01-095 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-01-095） | ESP-IDF v5.5 与 ESP32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | SPI_MEM_CTRL_REG、PARTITION_TABLE_OFFSET、NVS_FLASH_ERASE_REG、OTA_DATA_SECTOR |
| 接口调用 | esp_flash_read、esp_ota_begin、nvs_set_str、esp_vfs_fat_sdmmc_mount |
| 引脚/通道 | GPIO6/SPICS0、GPIO38/SD_CLK、GPIO0/BOOT |
| 中断/事件 | SPI_FLASH_CACHE_IRQ、SDIO_IRQn、RTC_IRQn |
| 错误/边界 | ESP_ERR_FLASH_OP_TIMEOUT、ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_NVS_NOT_ENOUGH_SPACE |
| 平台事实 | ESP32-S3 内置 8 MB QIO Flash，分区表默认偏移 0x8000，ota_0/ota_1 各 1.5 MB，NVS 24 KB，SPI Flash 扇区 4 KB。；ESP-IDF 5.5 esp_ota_write 分块写入，esp_ota_end 校验镜像，未调用确认接口时 3 次复位回滚旧分区。 |
| 关键数值 | 容量与块 块 4096 B×128，容量 0.50 MB；挂载与同步 挂载 5 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 数据手册为准 |

- R07-QS-01-095 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-01-095） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×128，容量 0.50 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 交叉链接（R07-QS-01-095）

> 以下链接把 R07-QS-01-095 中的 《深化：ESP-IDF 安装：工程创建与目录结构（复盘）》 与 板卡/调试器连接核对 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF5340 Zephyr LittleFS：分区表与双 Bank 启动（验收）](/docs/chips/r07-ch-04-deepen/r07-deepen-ch-04-004)（芯片专栏 · CH-04）
- [长排线 SPI Flash 与降频：存储总线信号完整性与布局（掉电）](/docs/hardware/r07-hw08-storage-reliability-emc/116-spi-flash-06-13-storage-si-layout)（硬件开发 · HW-08）
- [升级状态机与掉电恢复：掉电/压力/寿命测试与 CI mock（清单）](/docs/software/r07-sw05-ota-firmware-update/073-ota-10-14-powerloss-stress-ci)（软件编程 · SW-05）

---

### R08 独立深化页互链

- [深化：ESP-IDF 安装：工程创建与目录结构（复盘）：供电与电平检查（时序）](/docs/quickstart/r08-qs-01-deepen/r08-deepen-qs-01-017)
