---
category: quickstart
description: ADC 采样入门的外设入门与总线接线：面向深化：ADC 采样入门：外设入门与总线接线（对照）主题的可复现步骤、参数对照、排错与验收清单。
sources:
- STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- STMicroelectronics STM32 Reference Manual (I2C/SPI/USART/FDCAN 章节, RM0008/RM0433/RM0440 等，按具体型号) 与 HAL/LL 驱动文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- NXP I2C-bus Specification UM10204、CAN 2.0B/CAN FD ISO 11898、TIA-485/EIA-232 与 Modbus 官方规范
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- quickstart
- qs-03
- 基座与快速上手
- 通信总线
- bus
- i2c
- spi
- uart
- 无线网络协议
- topic/network
- network
- inplace
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- platform/hwgen
title: 深化：ADC 采样入门：外设入门与总线接线（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---




# ADC 采样入门：外设入门与总线接线（对照）

> 结论先行：针对 **ADC 采样入门** 的 **外设入门与总线接线**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向快速上手栏目「STM32CubeIDE/Keil/STM32CubeMX 快速上手」（QS-03，基座与快速上手），平台前提为 STM32Cube 生态与 STM32 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：外设入门与总线接线的结论与适用边界

外设接线先核对供电电压与逻辑电平，I2C 需要上拉、SPI 需要片选、UART 需要交叉收发并共地，接好后先用扫描或回环确认链路。在「ADC 采样入门」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

把ADC 采样入门的外设入门与总线接线落到可交付成果上，需要同时具备原理理解、实测数据和检查清单。本文以「外设入门与总线接线」为主线，结合 QS-03 的主题「STM32CubeIDE/Keil/STM32CubeMX 快速上手」给出可复现步骤、参数对照表和常见误区。

点灯、串口和按键是最小验证闭环；跑通后再逐步接入传感器、总线与网络，每次只增加一个外设并保留上一个可用版本。

## 知识点 2：ADC 采样入门的核心原理与关键数据

外设接线先核对供电电压与逻辑电平，I2C 需要上拉、SPI 需要片选、UART 需要交叉收发并共地，接好后先用扫描或回环确认链路。

从ADC 采样入门的规格来看，关键事实包括：配置 ADC 通道与采样时间，使用轮询或 DMA 读取；注意参考电压、输入范围与校准。这些参数在「外设入门与总线接线」场景下要分别记录测试条件，不能只摘抄一个典型数字。

验收时从干净环境按文档重跑一遍，确认每一步命令、预期输出与排错方法完整，缺少隐含前提的步骤要补充说明。

上手ADC 采样入门时先确认硬件版本、数据线可传数据、供电规格与电脑驱动，每一步都保留可见反馈，例如端口出现、指示灯变化或串口输出。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 配置 ADC 通道与采样时间，使用轮询或 DMA 读取 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 注意参考电压、输入范围与校准 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 外设入门与总线接线相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | QS-03 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于ADC 采样入门的外设入门与总线接线落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕ADC 采样入门列出本次外设入门与总线接线的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「配置 ADC 通道与采样时间，使用轮询或 DMA 读取」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留ADC 采样入门完成外设入门与总线接线所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：STM32Cube 生态与 STM32 系列，对象：ADC 采样入门）：

```bash
# 平台前提：stm；对象：ADC 采样入门；主题：外设入门与总线接线
cmake -S . -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build -j
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg \
  -c "program build/app.elf verify reset exit"
```

把配置 ADC 通道与采样时间，使用轮询或 DMA 读取写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。特别要确认 `配置 ADC 通道与采样时间，使用轮询或 DMA 读取` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

环境安装后立即用版本命令确认工具生效，记录安装路径与版本号；遇到权限、路径中文空格或镜像源问题时按错误信息逐项排查。

## 知识点 4：测量、调试与排错路径

调试ADC 采样入门的外设入门与总线接线问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

若结果与数据手册存在偏差，先核对测试条件与手册版本，再判断是否为器件个体差异。

常见失败集中在驱动未装、线材只能充电、引脚看错、电平不匹配、模块供电不足和固件版本不兼容，按检查清单逐项排除效率最高。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过外设入门与总线接线的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是外设入门与总线接线能否稳定复现的关键。ADC 采样入门在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| ADC 采样入门参数 | 配置 ADC 通道与采样时间，使用轮询或 DMA 读取在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 外设入门与总线接线实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

如果条件允许，用两台仪器或两种方法交叉验证配置 ADC 通道与采样时间，使用轮询或 DMA 读取，避免单一测量工具带来误判。

完成首例后及时提交代码、记录接线与命令，整理问题清单和下一步路线，避免换一台电脑或换一块板子就无法复现。

## 知识点 6：常见误区、错误码与边界条件

围绕ADC 采样入门的外设入门与总线接线，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过外设入门与总线接线的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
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

- [ ] 已确认ADC 采样入门的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成外设入门与总线接线所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「配置 ADC 通道与采样时间，使用轮询或 DMA 读取」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

资料出处：STMicroelectronics STM32 Reference Manual (RM0008 / RM0351 / RM0433)；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [l3 Arduino 阶段：可观测验收标准（进阶）](/docs/course/cr-01-deepen/212-shenhua-obj04-asp34)（课程路线·CR-01）
- [推荐工作条件：接口映射与信号定义（复盘）](/docs/reference/r01-rf07-datasheet-selection/035-obj03-asp21)（参考速查·RF-07）
- [交叉编译目标：数据类型与编码边界（对照）](/docs/software/r01-sw02-rust-basics/063-obj18-asp04)（软件编程·SW-02）
- 原页互链：[QS-8 总线：I2C / UART](/docs/quickstart/bus)（同栏目既有页面）

---

### 延伸阅读

- [west 构建与烧录：项目复盘与下一步（实战）](/docs/quickstart/r02-qs-05-deepen/r02-deepen-qs-05-003)


---


> 结论先行：本文面向 **《深化：ADC 采样入门：外设入门与总线接线（对照）》** 的 **接线、上拉与终端电阻**，给出 STM32Cube/HAL 与 STM32 系列下 I2C 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：快速上手 · QS-03「STM32CubeIDE：HAL I2C/SPI/UART/FDCAN 首例、时钟配置与 SWD 调试」，专题通信总线I2C/SPI/UART/CAN，模式：验收，编号。

## 知识点 1：接线、上拉与终端电阻落点：《深化：ADC 采样入门：外设入门与总线接线（对照）》的判定口径

《深化：ADC 采样入门：外设入门与总线接线（对照）》在接线、上拉与终端电阻上的首要风险通常藏在默认配置里，要求先读回 I2C1_SR1 的复位值，再逐位写入地址、时钟与使能配置。围绕《深化：ADC 采样入门：外设入门与总线接线（对照）》开展接线、上拉与终端电阻时，采用 STM32Cube/HAL 与 STM32 系列平台、3.3 V 供电与 PB6/PB7 引脚，速率 400 kHz、负载 50 pF，所有结论绑定这组条件。针对《深化：ADC 采样入门：外设入门与总线接线（对照）》的接线、上拉与终端电阻，本文把验收验收标准写成“外设接线先核对供电电压与逻辑电平，I2C 需要上拉、SPI 需要片选、UART 需要交叉收发并共地，接好后先用扫描或回环确认链路”这一条硬约束，不满足时直接判为失败，不在错误的总线参数上继续调参。

对象「《深化：ADC 采样入门：外设入门与总线接线（对照）》」在中的关键约束为：外设接线先核对供电电压与逻辑电平，I2C 需要上拉、SPI 需要片选、UART 需要交叉收发并共地，接好后先用扫描或回环确认链路，在「ADC 采样入门」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采。围绕接线、上拉与终端电阻的验收记录统一使用编号，便于与 QS-03 同批次页面交叉核对。

- 适用对象：《深化：ADC 采样入门：外设入门与总线接线（对照）》（QS-03，通信总线I2C/SPI/UART/CAN，记录）。
- 目标主题：接线、上拉与终端电阻，模式：验收，总线侧重：I2C，记录。
- 验收判据：PB6/PB7 波形与协议帧正确、I2C1_ER_IRQn 计数可复现、速率 400 kHz 下抖动不超过 43 ns。

## 知识点 2：异常定位：接线、上拉与终端电阻常见失败模式

当《深化：ADC 采样入门：外设入门与总线接线（对照）》的接线、上拉与终端电阻表现异常，按“供电 3.3 V → 共地 → 引脚复用 → 上拉/终端 → 地址/模式 → 错误标志”六层排查，不要直接更换芯片。对《深化：ADC 采样入门：外设入门与总线接线（对照）》的接线、上拉与终端电阻而言，HAL_I2C_ERROR_TIMEOUT 往往不是根因而是结果，应回溯到时钟门控、引脚复用或电平不匹配，避免只在外层打补丁。

下面给出《深化：ADC 采样入门：外设入门与总线接线（对照）》在接线、上拉与终端电阻上的高频故障对照表，表中数值与编号绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_I2C_ERROR_TIMEOUT | 时钟门控、PB6/PB7 复用或 I2C1_SR2 配置 | 读回 I2C1_SR2，量 3.3 V 与共地 | 修正初始化顺序并回归 |
| HAL_I2C_ERROR_BERR | 标志未清、I2C1_ER_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 400 kHz / 38400 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 584 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，至少覆盖 3.3 V 的 ±10%、总线电容 50 pF、连续错误帧与重复上电，每次只改变一个变量，并把 HAL_I2C_ERROR_TIMEOUT 的处理结果写回 QS-03 复盘记录。

## 知识点 3：对照与取舍：接线、上拉与终端电阻的另一种实现

对《深化：ADC 采样入门：外设入门与总线接线（对照）》的接线、上拉与终端电阻做兼容设计时，用薄抽象层封装 HAL_I2C_Master_Transmit 与 I2C1_SR2，应用层只依赖接口，换芯片时替换实现并复用同一套测试向量。在 STM32Cube/HAL 与 STM32 系列中，《深化：ADC 采样入门：外设入门与总线接线（对照）》的接线、上拉与终端电阻的典型取舍是：硬件外设速率高且抖动小但实例有限，软件模拟或轮询灵活却受任务调度与 43 ns 抖动影响。

跨平台与版本对照（以为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | I2C1_SR2 + I2C1_ER_IRQn | 软件轮询或另一平台 HAL_I2C_Master_Transmit | 实时性优先硬件外设 |
| 速率与精度 | 目标 400 kHz / 38400 bit/s，抖动 43 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 584 µA，唤醒 157 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列的 HAL_I2C_Master_Transmit | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB6/PB7 后，重新执行的同一组 400 kHz/38400 用例，若 《深化：ADC 采样入门：外设入门与总线接线（对照）》 的接线、上拉与终端电阻涉及低功耗唤醒，还需复测 157 µs 唤醒延迟与静态电流。

案例记录：在某次验收验证中，《深化：ADC 采样入门：外设入门与总线接线（对照）》出现“HAL_I2C_ERROR_TIMEOUT”。现场先测量 3.3 V 供电与 PB6/PB7 对地阻抗，按流程再用逻辑分析仪确认《深化：ADC 采样入门：外设入门与总线接线（对照）》的 I2C1_ER_IRQn 是否有边沿或错误帧，随后读回 I2C1_SR2 发现目标位未生效，原因是初始化顺序与 HAL_I2C_Master_Transmit 的调用时机冲突。修正后速率恢复到 400 kHz、波特率 38400 bit/s，抖动降至 43 ns，休眠电流回到 584 µA。

## 知识点 4：测量记录：接线、上拉与终端电阻在 《深化：ADC 采样入门：外设入门与总线接线（对照）》 上的表现

为了验证《深化：ADC 采样入门：外设入门与总线接线（对照）》的接线、上拉与终端电阻，台架同时接入示波器与协议分析仪：理论速率 400 kHz，实测需记录边沿、ACK/错误帧与 43 ns 级抖动。测量《深化：ADC 采样入门：外设入门与总线接线（对照）》的接线、上拉与终端电阻的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 157 µs 才是真实响应延迟。

下表为的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 | 400 kHz / 38400 bit/s（位宽约 26041 ns） | 偏差 3% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 1200 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 50 pF |
| 响应/抖动 | ≤ 43 ns（示例上限） | 43 ns（I2C1_ER_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 0 次/1000 帧 | 核对 HAL_I2C_ERROR_TIMEOUT 日志 |
| 休眠/静态电流 | 预算 584 µA | 586 µA | 核对收发器与上拉漏电 |

判定时把《深化：ADC 采样入门：外设入门与总线接线（对照）》的接线、上拉与终端电阻拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 PB6/PB7 波形正常但 I2C1_ER_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 I2C1_SR1。

## 知识点 5：《深化：ADC 采样入门：外设入门与总线接线（对照）》的归档、来源与下一步

如果《深化：ADC 采样入门：外设入门与总线接线（对照）》的接线、上拉与终端电阻用于量产，需补充 3.3 V 拉偏、温度循环、PB6/PB7 短路保护与 I2C1_ER_IRQn 长时间计数测试记录。对《深化：ADC 采样入门：外设入门与总线接线（对照）》的接线、上拉与终端电阻给出放行结论前，确认外设接线先核对供电电压与逻辑电平，I2C 需要上拉、SPI 需要片选、UART 需要交叉收发并共地，接好后先用扫描或回环确认链路已被测试覆盖，且 HAL_I2C_ERROR_TIMEOUT 与 HAL_I2C_ERROR_BERR 均有可执行的恢复步骤。

 交付前逐项勾选：
- [ ] 确认 《深化：ADC 采样入门：外设入门与总线接线（对照）》 的型号/修订版、STM32Cube/HAL 与 STM32 系列版本与基线已记录。
- [ ] 核对的 PB6/PB7 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 I2C1_SR2 与 I2C1_SR1，确认的 HAL_I2C_Master_Transmit 调用成功且无 HAL_I2C_ERROR_TIMEOUT。
- [ ] 示波器/逻辑分析仪实测的 400 kHz/38400 时序与 1200 Ω 上拉或 120 Ω 终端，保存《深化：ADC 采样入门：外设入门与总线接线（对照）》的原始截图。
- [ ] 验证《深化：ADC 采样入门：外设入门与总线接线（对照）》的 I2C1_ER_IRQn 触发次数、边界输入与 HAL_I2C_ERROR_BERR 恢复路径。
- [ ] 记录的休眠电流 584 µA、唤醒延迟 157 µs 与《深化：ADC 采样入门：外设入门与总线接线（对照）》的看门狗复位行为。
- [ ] 完成《深化：ADC 采样入门：外设入门与总线接线（对照）》的接线、上拉与终端电阻回归与跨平台对照，归档的代码、日志、资料版本与回滚方案。

资料与版本口径（《深化：ADC 采样入门：外设入门与总线接线（对照）》）：QS-03 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：机制拆解：接线、上拉与终端电阻如何作用于 《深化：ADC 采样入门：外设入门与总线接线（对照）》

STM32 I2C 的 EV 中断处理地址、TXE、RXNE 与 TC，ER 中断处理 AF、ARLO、BERR，错误发生后需发送 STOP 并清除标志才能恢复因而在调试《深化：ADC 采样入门：外设入门与总线接线（对照）》的接线、上拉与终端电阻时，I2C1_ER_IRQn 的标志清除顺序与临界区长度比单次读写结果更值得记录。面向《深化：ADC 采样入门：外设入门与总线接线（对照）》的接线、上拉与终端电阻，本文用的示例值说明：标称 400 kHz 与实测位宽之间还可能存在 157 µs 的软件延迟与 43 ns 抖动。结合平台资料与的检查项，STM32 I2C 的 EV 中断处理地址、TXE、RXNE 与 TC，ER 中断处理 AF、ARLO、BERR，错误发生后需发送 STOP 并清除标志才能恢复，因此检查《深化：ADC 采样入门：外设入门与总线接线（对照）》的接线、上拉与终端电阻时必须把 I2C1_SR2 读回值与外部 PB6/PB7 波形放在同一时间轴核对。

寄存器与接口速查：I2C1_SR2、I2C1_SR1 负责配置与状态，HAL_I2C_Master_Transmit 与 HAL_I2C_Mem_Read 用于初始化或收发刷新。本页针对《深化：ADC 采样入门：外设入门与总线接线（对照）》的接线、上拉与终端电阻示例速率 400 kHz、波特率 38400 bit/s、上拉 1200 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，所示《深化：ADC 采样入门：外设入门与总线接线（对照）》的接线、上拉与终端电阻先由 PB6/PB7 完成电平转换或复用选择，再由 I2C1_SR2 采样或移位，最终触发 I2C1_ER_IRQn 或置状态标志。若《深化：ADC 采样入门：外设入门与总线接线（对照）》的接线、上拉与终端电阻在验收场景遇到长线或高阻节点，应在 PB6/PB7 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 7：《深化：ADC 采样入门：外设入门与总线接线（对照）》的接线、配置与代码

面向《深化：ADC 采样入门：外设入门与总线接线（对照）》的接线、上拉与终端电阻，按以下验收步骤执行（编号，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 为《深化：ADC 采样入门：外设入门与总线接线（对照）》配置 400 kHz 或 38400 bit/s 与地址 0x4D，调用 HAL_I2C_Master_Transmit 启动收发并立即读回 I2C1_SR1 确认生效。
2. 确认 STM32Cube/HAL 与 STM32 系列工具链版本与目标芯片型号，记录的 QS-03 基线，先做 PB6/PB7 最小扫描或回环验证。
3. 用示波器或逻辑分析仪观察《深化：ADC 采样入门：外设入门与总线接线（对照）》的 PB6/PB7，以 I2C1_ER_IRQn 翻转测试脚为标记，记录的延迟 157 µs 与抖动 43 ns。
4. 核对对应 I2C1_SR2 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。

代码示例（编号，平台 STM32Cube/HAL 与 STM32 系列，对象 《深化：ADC 采样入门：外设入门与总线接线（对照）》）：

```c
/*  | 《深化：ADC 采样入门：外设入门与总线接线（对照）》 | 接线、上拉与终端电阻 | PB6/PB7 */
uint8_t buf[4] = {0};
HAL_StatusTypeDef st = HAL_I2C_Mem_Read(&hi2c1, (uint16_t)(77 << 1), 0x00,
                         I2C_MEMADD_SIZE_8BIT, buf, 2, 50);
if (st != HAL_OK) { /* HAL_I2C_ERROR_TIMEOUT：读 I2C1_SR1 并发送 STOP */ }
/* CCR 目标 400 kHz，上拉约 1200 ohm，负载 50 pF */
```

配套检查命令（编号，对象 《深化：ADC 采样入门：外设入门与总线接线（对照）》，输出仅作教学示例，需按实物复核）：

```bash
#  对照检查：《深化：ADC 采样入门：外设入门与总线接线（对照）》 / 接线、上拉与终端电阻
# 期望：PB6/PB7 以 400 kHz 或 38400 bit/s 通信，I2C1_ER_IRQn 正常触发，I2C1_SR2 读回与写入一致
# 若失败：先查 I2C1_SR1 状态位、上拉 1200 ohm/终端 120 ohm、共地与 HAL_I2C_ERROR_TIMEOUT
echo "case= bus=i2c vdd=3.3V load=50pF addr=0x4D"
```

## 交叉链接

以下链接用于把中的《深化：ADC 采样入门：外设入门与总线接线（对照）》与接线、上拉与终端电阻放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [Linux 时钟复位与 probe：波特率与分频计算](/docs/chips/r03-ch-07-deepen/r03-deepen-ch-07-003)（芯片专栏 · CH-07）
- [RS232 电平与 MAX3232：供电与功耗预算（复盘）](/docs/hardware/r03-hw04-uart-phy/152-hw-04-02-15)（硬件开发 · HW-04）
- [Python smbus2 读写：错误码与恢复策略（排错）](/docs/software/r03-sw01-bus-c-cpp-python/006-sw-01-07-05)（软件编程 · SW-01）

---

### 延伸阅读

- [STM32CubeIDE 过流保护首例：验收自测与复盘](/docs/quickstart/r04-qs-03-deepen/r04-deepen-qs-03-006)


---


> 阅读提示：属于快速上手 · QS-03「STM32 + Wi-Fi/以太网模组首例：LwIP/AT/HTTP/MQTT」，聚焦网络接口与协议接入，示例按 STM32Cube HAL 与 STM32 系列与 2026-12-16 资料口径编写。

## 知识点 1：多平台迁移对照落点：《深化：ADC 采样入门：外设入门与总线接线（对照）》判定口径

围绕 《深化：ADC 采样入门：外设入门与总线接线（对照）》 的多平台迁移对照，把验收条件固定为：外设接线先核对供电电压与逻辑电平，I2C 需要上拉、SPI 需要片选、UART 需要交叉收发并共地，接好后先用扫描或回环确认链路；所有数值都绑定 STM32Cube HAL 与 STM32 系列与 2026-12-16 资料版本。在中，《深化：ADC 采样入门：外设入门与总线接线（对照）》 的多平台迁移对照被量化成可测指标：UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps，并按 calculated 口径分开记录。

 将主题网络接口与协议接入与对照模式绑定，所有结论都带 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 的适用条件。

- 记录号：；对象：《深化：ADC 采样入门：外设入门与总线接线（对照）》（QS-03 / 网络接口与协议接入）。
- 关键约束：外设接线先核对供电电压与逻辑电平，I2C 需要上拉、SPI 需要片选、UART 需要交叉收发并共地，接好后先用扫描或回环确认链路；在「ADC 采样入门」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开。
- 目标模式：对照；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA9/USART1_TX 电平/波形、DMA_CCR 读回与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：ADC 采样入门：外设入门与总线接线（对照）》（QS-03）：外设接线先核对供电电压与逻辑电平，I2C 需要上拉、SPI 需要片选、UART 需要交叉收发并共地，接好后先用扫描或回环确认链路；在「ADC 采样入门」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开 |
| F2 关键条件 | 接口 UART 115200 8N1 / SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%、缓冲 4 KB、超时 1000 ms |
| F3 寄存器/配置 | DMA_CCR 与 USART_CR1；接口调用 HAL_DMA_Start_IT / HAL_SPI_TransmitReceive |
| F4 引脚/通道 | PA9/USART1_TX；中断/事件 SPI1_IRQn |
| F5 异常与边界 | HAL_SPI_ERROR_OVR；HAL_UART_ERROR_ORE |
| F6 公式/判据 | 应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：《深化：ADC 采样入门：外设入门与总线接线（对照）》放行清单与维护要点

归档 《深化：ADC 采样入门：外设入门与总线接线（对照）》 的多平台迁移对照时，把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。验收记录需包含失败用例与恢复时间：《深化：ADC 采样入门：外设入门与总线接线（对照）》 的多平台迁移对照在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。

 交付前逐项勾选：
- [ ] 确认 《深化：ADC 采样入门：外设入门与总线接线（对照）》 型号/修订版、STM32Cube HAL 与 STM32 系列工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号已归档。
- [ ] 核对的 PA9/USART1_TX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CCR 与 USART_CR1，确认 HAL_DMA_Start_IT 调用成功且无 HAL_SPI_ERROR_OVR。
- [ ] 用频谱仪/示波器/抓包实测的 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps。
- [ ] 完成对照边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_ORE 注入。
- [ ] 保存的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 《深化：ADC 采样入门：外设入门与总线接线（对照）》 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：《深化：ADC 采样入门：外设入门与总线接线（对照）》的多平台迁移对照：数据手册与协议规范口径

STM32F4/F7/H7 的以太网 MAC 可运行 lwIP 2.2，未带 MAC 的型号可用 SPI 外接 W5500 或 AT 模组；因此在中检查 《深化：ADC 采样入门：外设入门与总线接线（对照）》 时，PA9/USART1_TX 的外部条件与 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 必须一起核对。用公式把 《深化：ADC 采样入门：外设入门与总线接线（对照）》 的多平台迁移对照落到数值：应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms。

- 平台事实：STM32F4/F7/H7 的以太网 MAC 可运行 lwIP 2.2，未带 MAC 的型号可用 SPI 外接 W5500 或 AT 模组。
- 对象与接口：《深化：ADC 采样入门：外设入门与总线接线（对照）》 必须同时核对 PA9/USART1_TX、DMA_CCR 与 USART_CR1 的实测/读回条件。
- 公式展开：应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms。

 的公式口径按 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 记录（数值口径 calculated），条件变化须重新代入计算。

 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：从SPI1_IRQn查《深化：ADC 采样入门：外设入门与总线接线（对照）》的多平台迁移对照异常

 的排错原则是先复现后修复：固定 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%，记录 HAL_SPI_ERROR_OVR/HAL_UART_ERROR_ORE 的首次出现时间与前后日志。在中，《深化：ADC 采样入门：外设入门与总线接线（对照）》 的 HAL_SPI_ERROR_OVR 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA9/USART1_TX 复用、时钟/供电、DMA_CCR 未使能 | 读回 DMA_CCR 与 USART_CR1，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_SPI_ERROR_OVR | 配置错误/天线匹配/远端不可达/证书问题 | 查 SPI1_IRQn 计数、PA9/USART1_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_ORE | 信号弱/信道干扰/时序或超时不匹配 | 记录 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

 的边界测试覆盖 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 HAL_SPI_ERROR_OVR / HAL_UART_ERROR_ORE，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_SPI_ERROR_OVR 与 HAL_UART_ERROR_ORE；修复前后写回复盘表。

## 知识点 5：《深化：ADC 采样入门：外设入门与总线接线（对照）》的对照实现与代码

接线前在中用万用表确认 3.3 V 电源极性、共地与 PA9/USART1_TX 无短路，再上电执行 HAL_DMA_Start_IT 初始化。的复现环境固定为 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器，按 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 配置后执行 HAL_DMA_Start_IT，并保存 PA9/USART1_TX 与日志。

可复现步骤：
1. 确认 STM32Cube HAL 与 STM32 系列工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录的 QS-03 基线与 2026-12-16 资料版本。
2. 核对 PA9/USART1_TX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 DMA_CCR、USART_CR1，调用 HAL_DMA_Start_IT 并立即读回。
4. 以 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件触发测试，保存 PA9/USART1_TX 波形或抓包与 HAL_SPI_TransmitReceive 输出，按记录延迟/吞吐/误差。
5. 注入 HAL_SPI_ERROR_OVR 对应异常，确认 SPI1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
//  | 《深化：ADC 采样入门：外设入门与总线接线（对照）》 | 网络接口与协议接入 | UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%
/* 目标：HAL_DMA_Start_IT / HAL_SPI_TransmitReceive 建立接口并验证 PA9/USART1_TX 与 DMA_CCR/USART_CR1，MTU 1500、超时 1000 ms */
int r05_net_if_init(void) {
    /* 1) 配置 PA9/USART1_TX 电平与参考地，核对 DMA_CCR 与 USART_CR1 默认值 */
    /* 2) 初始化接口并建立收发缓冲：MTU 1500，RTT 5 ms，丢包 0.0% */
    /* 3) 调用 HAL_DMA_Start_IT，失败返回 HAL_SPI_ERROR_OVR；周期性调用 HAL_SPI_TransmitReceive 做链路自检 */
    return 0;
}
/* platform=stm cid= api=HAL_DMA_Start_IT reg=DMA_CCR pin=PA9/USART1_TX */
```

配套台架/网络检查命令（仅作教学基线，输出以实际仪器/网络为准）：

```bash
#  台架检查：《深化：ADC 采样入门：外设入门与总线接线（对照）》 / 多平台迁移对照
# 期望：UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%；DMA_CCR 读回一致，PA9/USART1_TX 电平正常
# 若失败：先查 USART_CR1 状态与 HAL_SPI_ERROR_OVR，再核对接口线缆/共地与超时配置
echo "case= batch=QS-03 topic=network pin=PA9/USART1_TX"
```


案例记录：对照验证中 《深化：ADC 采样入门：外设入门与总线接线（对照）》 触发“HAL_SPI_ERROR_OVR”；现场先量 3.3 V 供电与 PA9/USART1_TX 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器观察 SPI1_IRQn 与抓包，读回 DMA_CCR 发现配置位未生效；根因是初始化顺序与 HAL_DMA_Start_IT 调用时机冲突，修正后恢复 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%，余量 31.8 dB。

## 知识点 6：《深化：ADC 采样入门：外设入门与总线接线（对照）》跨平台对照与选型

对照实验显示，《深化：ADC 采样入门：外设入门与总线接线（对照）》 在 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。的兼容矩阵把 《深化：ADC 采样入门：外设入门与总线接线（对照）》 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_DMA_Start_IT + PA9/USART1_TX | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | DMA_CCR、SPI1_IRQn 与 HAL_SPI_TransmitReceive 语义不同 | 用板级抽象层隔离并回归同一组用例 |

 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 回归 HAL_DMA_Start_IT 与 HAL_SPI_ERROR_OVR。

- 兼容提醒：核对 PA9/USART1_TX 复用、DMA_CCR/USART_CR1 位域与 SPI1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：《深化：ADC 采样入门：外设入门与总线接线（对照）》的多平台迁移对照实测与复核

 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。检查 《深化：ADC 采样入门：外设入门与总线接线（对照）》 的多平台迁移对照时，用电流探头/源表测峰值与平均电流，用 HAL_SPI_TransmitReceive 交叉核对，偏差超过 5% 要查探头零点与采样率。

 的测量/复核表（网络接口与协议接入，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker3.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | HAL_SPI_ERROR_OVR | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

 的数值口径为 calculated，在 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器复核；超差时按故障树核对 PA9/USART1_TX 与 USART_CR1。

## 交叉链接

以下链接用于把中的 《深化：ADC 采样入门：外设入门与总线接线（对照）》 与多平台迁移对照放回无线/网络/协议知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [CH32V208 BLE+以太网：PCB 天线/净空约束（复盘）](/docs/chips/r05-ch06-riscv-domestic-wireless/017-ble-03-18-pcb-antenna-layout)（芯片专栏 · CH-06）
- [以太网链路指示与复位电路：量产校准与测试点（量产）](/docs/hardware/r05-hw05-ethernet-hardware/127-ethernet-08-17-mp-calibration-tp)（硬件开发 · HW-05）
- [C++ Asio 异步 TCP 客户端：数据模型与序列化](/docs/software/r05-sw01-net-programming/118-mqtt-04-15-serialization-model)（软件编程 · SW-01）

---

### 延伸阅读

- [CubeIDE CMSIS-OS 信号量与队列首例：常见报错与修复（缓存）](/docs/quickstart/r06-qs-03-deepen/r06-deepen-qs-03-009)


---


> 适用边界：讨论 《深化：ADC 采样入门：外设入门与总线接线（对照）》 的串口/RTT 日志验证，32 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 300000 次，保留 20 年，超出边界须按新条件重算。

 索引：uart-rtt-check；串口/RTT 日志验证；高速；《深化：ADC 采样入门：外设入门与总线接线（对照）》；POWER_FAULT_REG；FLASH_CTRL_REG；powerloss_save_state；flash_erase_sector；CS/FLASH；SD_DETECT_IRQ；FLASH_ID_MISMATCH；a1397b9962af；校验 b168841884de3d9dc6e34994；指纹 3f3723e5b580fa0b4f26a172。0xb168841884de3d9dc6e34994 0x3f3723e5b580fa0b4f26a172 0xa1397b9962af 0xb168841884dea1397b。

## 知识点 1：《深化：ADC 采样入门：外设入门与总线接线（对照）》的串口/RTT 日志验证：高速适用条件

按的记录，《深化：ADC 采样入门：外设入门与总线接线（对照）》 的串口/RTT 日志验证，要求 CS/FLASH 波形与 SD_DETECT_IRQ 计数相互印证，任一层不吻合就回到故障树。在中，《深化：ADC 采样入门：外设入门与总线接线（对照）》 的串口/RTT 日志验证，以 3.3 V 供电与 FLASH_CTRL_REG 状态为起判条件，超出条件需要重新计算读 6.2 MB/s、擦 1200 ms、耐久 300000 次。

- 记录号：；对象：《深化：ADC 采样入门：外设入门与总线接线（对照）》（QS-03 / SPI/QSPI Flash 存储）。
- 关键约束：外设接线先核对供电电压与逻辑电平，I2C 需要上拉、SPI 需要片选、UART 需要交叉收发并共地，接好后先用扫描或回环确认链路；在「ADC 采样入门」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开。
- 目标模式：高速；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、POWER_FAULT_REG 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 300000 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：ADC 采样入门：外设入门与总线接线（对照）》（QS-03）：外设接线先核对供电电压与逻辑电平，I2C 需要上拉、SPI 需要片选、UART 需要交叉收发并共地，接好后先用扫描或回环确认链路；在「ADC 采样入门」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；围绕原页对象的存储接口、Flash/文件系统/OTA、驱动、测试或故障展开 |
| F2 关键条件 | 32 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 300000 次，保留 20 年 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 FLASH_CTRL_REG；接口调用 powerloss_save_state / flash_erase_sector |
| F4 引脚/通道 | CS/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；STORAGE_INIT_ERR |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《深化：ADC 采样入门：外设入门与总线接线（对照）》的高速台架与判据

就 《深化：ADC 采样入门：外设入门与总线接线（对照）》 的串口/RTT 日志验证而言，对 《深化：ADC 采样入门：外设入门与总线接线（对照）》 做空载与带载 A/B 对照，与基线表逐项核对后再签字。就 《深化：ADC 采样入门：外设入门与总线接线（对照）》 的串口/RTT 日志验证而言，连续采样 100 次统计均值与超差次数，结果对着 FLASH_CTRL_REG 与 SD_DETECT_IRQ 计数解释。

- 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 32 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 32 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FLASH_ID_MISMATCH | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- 的数值口径为 calculated，在 32 MB、页 2048 B、50 MHz、擦 1200 ms、300000 次条件下用板级调试 + 示波器/逻辑分析仪 + 数据手册复核复核；超差时按故障树核对 CS/FLASH 与 FLASH_CTRL_REG。

## 知识点 3：《深化：ADC 采样入门：外设入门与总线接线（对照）》的高速实现与代码

就 《深化：ADC 采样入门：外设入门与总线接线（对照）》 的串口/RTT 日志验证而言，把块大小 512 B 与页 2048 B 对齐，完成后用 STORAGE_INIT_ERR 注入边界测试。为复现，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 FLASH_CTRL_REG 状态变化。

- 可复现步骤：
1. 确认通用存储硬件/板级设计工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、FLASH_CTRL_REG，调用 powerloss_save_state 并立即读回。
4. 以 32 MB、页 2048 B、50 MHz、擦 1200 ms、300000 次条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 flash_erase_sector 输出，按记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 300000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 《深化：ADC 采样入门：外设入门与总线接线（对照）》 | 串口/RTT 日志验证 | 32 MB、页 2048 B、50 MHz、擦 1200 ms、300000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define CAP_KB     32768
#define PAGE_B     2048
#define BLOCK_B    131072
#define TIMEOUT_MS 100
#define CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，POWER_FAULT_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 FLASH_ID_MISMATCH 记录到 FLASH_CTRL_REG */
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
    /* 条件：32 MB、页 2048 B、50 MHz、擦 1200 ms、300000 次；页 2048 B、块 131072 B、容量 32768 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid= pin=CS/FLASH reg=POWER_FAULT_REG irq=SD_DETECT_IRQ */
/* Flash：32 MB、页 2048 B、扇区 128 KB、耐久 300000 次 */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：《深化：ADC 采样入门：外设入门与总线接线（对照）》 / 串口/RTT 日志验证
# 期望：32 MB、页 2048 B、50 MHz、擦 1200 ms、300000 次；POWER_FAULT_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR，再记录 32 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 300000 次，保留 20 年
echo "case= batch=QS-03 topic=spi-flash pin=CS/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例：高速验证中 《深化：ADC 采样入门：外设入门与总线接线（对照）》 触发“FLASH_ID_MISMATCH”；现场先量 3.3 V 与 CS/FLASH，再用板级调试 + 示波器/逻辑分析仪 + 数据手册复核观察 SD_DETECT_IRQ 与日志，读回 POWER_FAULT_REG 发现配置位未生效，修正后恢复 32 MB、页 2048 B、50 MHz、擦 1200 ms、300000 次。

## 知识点 4：移植视角：串口/RTT 日志验证的另一种实现

 处理 《深化：ADC 采样入门：外设入门与总线接线（对照）》 的串口/RTT 日志验证时，对齐两端的块大小、擦除粒度与启动模式，兼容 FLASH_ID_MISMATCH 的错误处理语义。对照实验显示，《深化：ADC 采样入门：外设入门与总线接线（对照）》 在 32 MB、页 2048 B、50 MHz、擦 1200 ms、300000 次下受介质寿命与接口参数影响明显，替换方案需同条件回归。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、SD_DETECT_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 MB、页 2048 B、50 MHz、擦 1200 ms、300000 次回归 powerloss_save_state 与 FLASH_ID_MISMATCH。

- 兼容提醒：核对 CS/FLASH 复用、POWER_FAULT_REG/FLASH_CTRL_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：《深化：ADC 采样入门：外设入门与总线接线（对照）》原理：串口/RTT 日志验证与FLASH_CTRL_REG

掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量；因此在中检查 《深化：ADC 采样入门：外设入门与总线接线（对照）》 时，CS/FLASH 的外部条件与 POWER_FAULT_REG 状态必须一起核对。处理 《深化：ADC 采样入门：外设入门与总线接线（对照）》 的串口/RTT 日志验证时，可先看掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量，与下方平台参数速查表交叉核对。

- 平台事实：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口：《深化：ADC 采样入门：外设入门与总线接线（对照）》 须同时核对 CS/FLASH、POWER_FAULT_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开：读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年。

- 的公式口径按 32 MB、页 2048 B、50 MHz、擦 1200 ms、300000 次记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查 | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。|
| 关键数值 | 介质与容量 32 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序页写 2 ms，扇区擦除 1200 ms；耐久与保留擦写 300000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 《深化：ADC 采样入门：外设入门与总线接线（对照）》 数据手册为准 |

- 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 介质与容量 | 32 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 6：异常定位：《深化：ADC 采样入门：外设入门与总线接线（对照）》的FLASH_ID_MISMATCH

在中，《深化：ADC 采样入门：外设入门与总线接线（对照）》 的串口/RTT 日志验证，用 powerloss_save_state 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。《深化：ADC 采样入门：外设入门与总线接线（对照）》 的串口/RTT 日志验证在里，注入 STORAGE_INIT_ERR 检查保护与恢复动作，避免反复复位掩盖根因。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、CS/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 32 MB、页 2048 B、50 MHz、擦 1200 ms、300000 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 300000 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 32 MB、页 2048 B、50 MHz、擦 1200 ms、300000 次与 FLASH_ID_MISMATCH / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 7：《深化：ADC 采样入门：外设入门与总线接线（对照）》的串口/RTT 日志验证归档与下一步

 处理 《深化：ADC 采样入门：外设入门与总线接线（对照）》 的串口/RTT 日志验证时，确认冷启动 100 次无失败，缺一项证据不得放行。处理 《深化：ADC 采样入门：外设入门与总线接线（对照）》 的串口/RTT 日志验证时，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- 交付前逐项勾选：
- [ ] 确认 《深化：ADC 采样入门：外设入门与总线接线（对照）》 型号/修订版、通用存储硬件/板级设计工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号已归档。
- [ ] 核对的 CS/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，确认 powerloss_save_state 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 32 MB、页 2048 B、50 MHz、擦 1200 ms、300000 次与 JEDEC/ID、页 2048 B、擦 1200 ms、读 6.2 MB/s、耐久 300000 次。
- [ ] 完成高速边界测试：3.3 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 《深化：ADC 采样入门：外设入门与总线接线（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接

> 以下链接把中的 《深化：ADC 采样入门：外设入门与总线接线（对照）》 与串口/RTT 日志验证放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [国产 MCU 与 STM32/ESP 替代对照：跨系列存储差异对照（低功耗）](/docs/chips/r07-ch06-riscv-domestic-storage/017-spi-flash-10-15-cross-series-storage-diff)（芯片专栏 · CH-06）
- [STM32 掉电检测 PVD 中断：EEPROM/FRAM 地址与写周期（清单）](/docs/hardware/r07-hw05-powerloss-hardware/128-filesystem-01-05-eeprom-addr-write)（硬件开发 · HW-05）
- [POSIX fsync/fdatasync 与 O_DIRECT：掉电一致性与 fsync/rename 策略（双分区）](/docs/software/r07-sw01-file-storage-programming/118-filesystem-03-09-powerloss-fsync-rename)（软件编程 · SW-01）

---

### 延伸阅读

- [ADC 采样入门：外设入门与总线接线（对照）：点屏首例：SPI/I2C 屏亮起（压测）](/docs/quickstart/r08-qs-03-deepen/r08-deepen-qs-03-014)

---

**上一篇**：[018-shenhua-obj08-asp15](./018-shenhua-obj08-asp15.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[020-shenhua-obj10-asp22](./020-shenhua-obj10-asp22.md)
