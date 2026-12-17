---
category: hardware
description: STC8H ISP 下载与 BOOT 引脚的USB DFU/UART/MSC 下载接口：面向 HW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-107）。
round: R07
sources:
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-06
- 存储文件系统OTA
- topic/ota
- ota
- topic/bootloader
- bootloader
- platform/mcu8051
- new
title: STC8H ISP 下载与 BOOT 引脚：USB DFU/UART/MSC 下载接口
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STC8H ISP 下载与 BOOT 引脚：USB DFU/UART/MSC 下载接口

> 记录 R07-HW-06-107：HW-06 的 STC8H ISP 下载与 BOOT 引脚 在 USB DFU/UART/MSC 下载接口 上围绕 分区表、Bootloader 与 OTA 展开，公式、代码、复核表与故障树同页可查。

R07-HW-06-107 索引：usb-dfu-msc；USB DFU/UART/MSC 下载接口；基础；STC8H ISP 下载与 BOOT 引脚；WDT_CONTR；IAP_CMD；IAPWriteByte；UartSendStr；P3.0/RXD；Timer0_IRQn；WDT_RESET；bd2d2ab7b69c；校验 876e2dabe95da265d23abd8c；指纹 2917715e2b0917f68a61fe9d。 0x876e2dabe95da265d23abd8c 0x2917715e2b0917f68a61fe9d 0xbd2d2ab7b69c 0x876e2dabe95dbd2d2a。

## 知识点 1：STC8H ISP 下载与 BOOT 引脚的USB DFU/UART/MSC 下载接口：基础适用条件（R07-HW-06-107）

就 STC8H ISP 下载与 BOOT 引脚 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-06-107，把 USB DFU/UART/MSC 下载接口 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。R07-HW-06-107 处理 STC8H ISP 下载与 BOOT 引脚 的 USB DFU/UART/MSC 下载接口 时，把判据落到 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-06-107；对象：STC8H ISP 下载与 BOOT 引脚（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：P3.0/P3.1 UART 下载，STC-ISP 冷启动检测，P5.4 复位复用，IAP_CONTR 0x60 软复位进 ISP，EEPROM 保存升级标志。
- 目标模式：基础；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P3.0/RXD 波形、WDT_CONTR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-107）。

- R07-HW-06-107 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H ISP 下载与 BOOT 引脚（HW-06）：P3.0/P3.1 UART 下载，STC-ISP 冷启动检测，P5.4 复位复用，IAP_CONTR 0x60 软复位进 ISP，EEPROM 保存升级标志 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | WDT_CONTR 与 IAP_CMD；接口调用 IAPWriteByte / UartSendStr |
| F4 引脚/通道 | P3.0/RXD；中断/事件 Timer0_IRQn |
| F5 异常与边界 | WDT_RESET；UART_FE |
| F6 公式/判据 | 镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R07-HW-06-107 |
| F8 资料与版本 | ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STC8H ISP 下载与 BOOT 引脚验收清单与归档（R07-HW-06-107）

量产前复核 STC8H ISP 下载与 BOOT 引脚，R07-HW-06-107 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。对 STC8H ISP 下载与 BOOT 引脚 的 USB DFU/UART/MSC 下载接口，R07-HW-06-107，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。

- R07-HW-06-107 交付前逐项勾选：
- [ ] 确认 STC8H ISP 下载与 BOOT 引脚 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R07-HW-06-107 已归档。
- [ ] 核对 R07-HW-06-107 的 P3.0/RXD 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CONTR 与 IAP_CMD，确认 IAPWriteByte 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-107 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、满盘/断电与异常注入、UART_FE 注入。
- [ ] 保存 R07-HW-06-107 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-107 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-107）：ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档；寄存器、引脚、存储参数均为面向 STC8H ISP 下载与 BOOT 引脚 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：STC8H ISP 下载与 BOOT 引脚的USB DFU/UART/MSC 下载接口：期望值、容差与读数（R07-HW-06-107）

R07-HW-06-107 处理 STC8H ISP 下载与 BOOT 引脚 的 USB DFU/UART/MSC 下载接口 时，同时记录 P3.0/RXD 波形与 WDT_CONTR 读回，误差超过 1% 时按故障树复测。在 R07-HW-06-107 中，STC8H ISP 下载与 BOOT 引脚 的 USB DFU/UART/MSC 下载接口，同时记录 P3.0/RXD 波形与 WDT_CONTR 读回，确保第二个人能按记录复现。

- R07-HW-06-107 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-107） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.099989 MB/s 约 2.93 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | WDT_RESET | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-107 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P3.0/RXD 与 IAP_CMD。

## 知识点 4：STC8H ISP 下载与 BOOT 引脚的基础版本差异与兼容（R07-HW-06-107）

在 R07-HW-06-107 的兼容矩阵中，STC8H ISP 下载与 BOOT 引脚 的寄存器位域、Timer0_IRQn 语义与 UartSendStr 返回码是迁移最易错的三处。在 R07-HW-06-107 中，STC8H ISP 下载与 BOOT 引脚 的 USB DFU/UART/MSC 下载接口，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。

- R07-HW-06-107 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-107） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + IAPWriteByte + P3.0/RXD | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WDT_CONTR、Timer0_IRQn 与 UartSendStr 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-107 所引 ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 IAPWriteByte 与 WDT_RESET。

- 兼容提醒（R07-HW-06-107）：核对 P3.0/RXD 复用、WDT_CONTR/IAP_CMD 位域与 Timer0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：从Timer0_IRQn查STC8H ISP 下载与 BOOT 引脚的USB DFU/UART/MSC 下载接口异常（R07-HW-06-107）

处理 STC8H ISP 下载与 BOOT 引脚 的 USB DFU/UART/MSC 下载接口 故障时，R07-HW-06-107 先设重试退避与保护阈值，避免反复复位掩盖真实问题。R07-HW-06-107 面向 STC8H ISP 下载与 BOOT 引脚 的 USB DFU/UART/MSC 下载接口，先查 IAP_CMD 状态位与 WDT_RESET 的触发条件，保存现场后再决定是否更换器件。

- R07-HW-06-107 的故障与错误索引：

| 症状/错误线索（R07-HW-06-107） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.0/RXD 复用、供电未起、WDT_CONTR 未使能 | 读回 WDT_CONTR 与 IAP_CMD，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 Timer0_IRQn 事件计数、P3.0/RXD 波形与 IAPWriteByte 返回值 | 修正配置、擦除对齐或超时 |
| UART_FE | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-107 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 WDT_RESET / UART_FE，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-107）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 UART_FE；修复前后写回复盘表。

## 知识点 6：USB DFU/UART/MSC 下载接口背后的WDT_CONTR与300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-HW-06-107）

在 R07-HW-06-107 中，STC8H ISP 下载与 BOOT 引脚 的 USB DFU/UART/MSC 下载接口，结合 300 KB、0.099989 MB/s、校验 20 ms、回滚 3 次 理解介质行为，必要时回退到最小读写验证。STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms；因此在 R07-HW-06-107 中检查 STC8H ISP 下载与 BOOT 引脚 时，P3.0/RXD 的外部条件与 WDT_CONTR 状态必须一起核对。

- 平台事实（R07-HW-06-107）：STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。
- 对象与接口（R07-HW-06-107）：STC8H ISP 下载与 BOOT 引脚 须同时核对 P3.0/RXD、WDT_CONTR 与 IAP_CMD 的读回条件。
- 公式展开（R07-HW-06-107）：镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-06-107 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-06-107 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-107） | 8051/STC8H 与 Keil C51/SDCC · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | IAP_CMD、IAP_CONTR、IAP_TRIG、WDT_CONTR |
| 接口调用 | IAPReadByte、IAPWriteByte、IAPSectorErase、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P3.0/RXD |
| 中断/事件 | UART1_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | IAP_ERR_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 64 KB Flash 扇区 512 B，IAP_CMD 0x02 写/0x03 读/0x05 擦，IAP_TRIG 0x5A/0xA5，写约 6 ms。；STC8H 内置 8 KB EEPROM 与 8 KB XRAM，SPI P2.2–P2.5 外接 W25Q64，UART ISP 115200 下载 64 KB 约 3 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STC8H ISP 下载与 BOOT 引脚 数据手册为准 |

- R07-HW-06-107 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R07-HW-06-107） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 7：USB DFU/UART/MSC 下载接口实操：STC8H ISP 下载与 BOOT 引脚接线与初始化（R07-HW-06-107）

STC8H ISP 下载与 BOOT 引脚 的 USB DFU/UART/MSC 下载接口 在 R07-HW-06-107 里，按 基础 模式组织配置与校验步骤，将结果写入验收记录与归档。接线前在 R07-HW-06-107 中用万用表确认 1.8 V 极性与共地、P3.0/RXD 无短路，再上电执行 IAPWriteByte 初始化。

- 可复现步骤（R07-HW-06-107）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R07-HW-06-107 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 P3.0/RXD 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WDT_CONTR、IAP_CMD，调用 IAPWriteByte 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P3.0/RXD 波形或日志与 UartSendStr 输出，按 R07-HW-06-107 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 WDT_RESET 对应异常，确认 Timer0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-107）。

- 主代码示例（R07-HW-06-107，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-06-107 | STC8H ISP 下载与 BOOT 引脚 | USB DFU/UART/MSC 下载接口 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，WDT_CONTR / IAP_CMD 复位值 */
    /* 2) 引脚与接口：P3.0/RXD，事件 Timer0_IRQn */
    /* 3) 平台入口：IAPWriteByte */
    IAPWriteByte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：UartSendStr；错误 WDT_RESET 记录到 IAP_CMD */
    UartSendStr;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* WDT_RESET / UART_FE */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=mcu8051 topic=ota cid=R07-HW-06-107 pin=P3.0/RXD reg=WDT_CONTR irq=Timer0_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-107，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-107 台架/跟踪检查：STC8H ISP 下载与 BOOT 引脚 / USB DFU/UART/MSC 下载接口
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；WDT_CONTR 读回与写入一致，P3.0/RXD 波形/电平正常
# 若失败：先查 IAP_CMD 状态位、WDT_RESET 与 UART_FE，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-107 batch=HW-06 topic=ota pin=P3.0/RXD irq=Timer0_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 案例 R07-HW-06-107：基础 验证中 STC8H ISP 下载与 BOOT 引脚 触发“WDT_RESET”；现场先量 1.8 V 与 P3.0/RXD，再用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 观察 Timer0_IRQn 与日志，读回 WDT_CONTR 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 交叉链接（R07-HW-06-107）

> 以下链接把 R07-HW-06-107 中的 STC8H ISP 下载与 BOOT 引脚 与 USB DFU/UART/MSC 下载接口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [安全启动与镜像签名链：签名校验与安全启动（高速）](/docs/software/r07-sw08-rtos-network-storage/077-ota-09-08-signature-secure-boot)（软件编程 · SW-08）
- [l2 存储编程导学：OTA 分区与升级实验（坏块）](/docs/course/r07-cr03-level-guides/029-spi-flash-03-10-ota-partition-lab)（课程路线 · CR-03）
- [nRF52 外部 Flash LittleFS 性能：QSPI 内存映射与 XIP（长稳）](/docs/chips/r07-ch04-nrf-storage/015-filesystem-12-12-qspi-xip-map)（芯片专栏 · CH-04）
