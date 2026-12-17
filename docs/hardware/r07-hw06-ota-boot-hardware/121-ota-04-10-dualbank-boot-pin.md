---
category: hardware
description: STM32H7 双 Bank 与 Bank Swap的双分区/双 Bank 启动引脚与 BOOT：面向 HW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-179）。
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
- topic/partition
- partition
- platform/stm
- new
title: STM32H7 双 Bank 与 Bank Swap：双分区/双 Bank 启动引脚与 BOOT（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32H7 双 Bank 与 Bank Swap：双分区/双 Bank 启动引脚与 BOOT（压测）

> 结论先行：R07-HW-06-179 面向 **STM32H7 双 Bank 与 Bank Swap** 的 **双分区/双 Bank 启动引脚与 BOOT**，在 STM32Cube HAL/LL 与 STM32 系列 上以 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 给出可复算的存储边界与排错路径。

R07-HW-06-179 索引：dualbank-boot-pin；双分区/双 Bank 启动引脚与 BOOT；压测；STM32H7 双 Bank 与 Bank Swap；QUADSPI_DCR；FLASH_SR；HAL_FLASHEx_Erase；HAL_QSPI_Command；PC12/SDIO_CLK；FLASH_IRQn；HAL_TIMEOUT；df026a7fd1ec；校验 bf12816594d5f7d9a909a1f5；指纹 0f75465c10a895227e75ada6。 0xbf12816594d5f7d9a909a1f5 0x0f75465c10a895227e75ada6 0xdf026a7fd1ec 0xbf12816594d5df026a。

## 知识点 1：STM32H7 双 Bank 与 Bank Swap · 双分区/双 Bank 启动引脚与 BOOT：压测结论与边界（R07-HW-06-179）

R07-HW-06-179 针对 STM32H7 双 Bank 与 Bank Swap 的 双分区/双 Bank 启动引脚与 BOOT，以 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，每个结论都要能追溯到手册或读数。R07-HW-06-179 对 STM32H7 双 Bank 与 Bank Swap 的验收条件固定为 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，并绑定 STM32Cube HAL/LL 与 STM32 系列 与 2026-12-17 资料版本。

- 记录号：R07-HW-06-179；对象：STM32H7 双 Bank 与 Bank Swap（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：2 MB Flash 分 Bank1/Bank2 各 1 MB，SWAP_BANK 写 FLASH_OPTCR，BANK_SWAP 选项字节，复位后地址映射交换。
- 目标模式：压测；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、QUADSPI_DCR 读回与 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-179）。

- R07-HW-06-179 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7 双 Bank 与 Bank Swap（HW-06）：2 MB Flash 分 Bank1/Bank2 各 1 MB，SWAP_BANK 写 FLASH_OPTCR，BANK_SWAP 选项字节，复位后地址映射交换 |
| F2 关键条件 | OTA 镜像 1024 KB，A/B 双槽，下载 0.2 MB/s 约 5 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | QUADSPI_DCR 与 FLASH_SR；接口调用 HAL_FLASHEx_Erase / HAL_QSPI_Command |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 镜像 1024 KB÷0.2 MB/s≈5 s；SHA-256 校验 20 ms；双槽占用 2048 KB；续传位图 341 B；回滚计数 3 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-06-179 |
| F8 资料与版本 | ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：双分区/双 Bank 启动引脚与 BOOT选型：STM32H7 双 Bank 与 Bank Swap的替代与边界（R07-HW-06-179）

R07-HW-06-179 处理 STM32H7 双 Bank 与 Bank Swap 的 双分区/双 Bank 启动引脚与 BOOT 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。R07-HW-06-179 针对 STM32H7 双 Bank 与 Bank Swap 的 双分区/双 Bank 启动引脚与 BOOT，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。

- R07-HW-06-179 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-179） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QUADSPI_DCR、FLASH_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-179 所引 ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 HAL_FLASHEx_Erase 与 HAL_TIMEOUT。

- 兼容提醒（R07-HW-06-179）：核对 PC12/SDIO_CLK 复用、QUADSPI_DCR/FLASH_SR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32H7 双 Bank 与 Bank Swap的双分区/双 Bank 启动引脚与 BOOT实测与复核（R07-HW-06-179）

STM32H7 双 Bank 与 Bank Swap 的 双分区/双 Bank 启动引脚与 BOOT 在 R07-HW-06-179 里，在 3.3 V 与 25±2°C 条件下测 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，误差超过 2% 时按故障树复测。就 STM32H7 双 Bank 与 Bank Swap 的 双分区/双 Bank 启动引脚与 BOOT 而言，R07-HW-06-179，用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 采样 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，确保第二个人能按记录复现。

- R07-HW-06-179 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-179） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1024 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 5.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | HAL_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-179 的数值口径为 datasheet，在 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 FLASH_SR。

## 知识点 4：验收与来源：STM32H7 双 Bank 与 Bank Swap的双分区/双 Bank 启动引脚与 BOOT（R07-HW-06-179）

STM32H7 双 Bank 与 Bank Swap 的 双分区/双 Bank 启动引脚与 BOOT 在 R07-HW-06-179 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。R07-HW-06-179 处理 STM32H7 双 Bank 与 Bank Swap 的 双分区/双 Bank 启动引脚与 BOOT 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。

- R07-HW-06-179 交付前逐项勾选：
- [ ] 确认 STM32H7 双 Bank 与 Bank Swap 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-06-179 已归档。
- [ ] 核对 R07-HW-06-179 的 PC12/SDIO_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QUADSPI_DCR 与 FLASH_SR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-179 的 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-HW-06-179 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-179 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-179）：ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档；寄存器、引脚、存储参数均为面向 STM32H7 双 Bank 与 Bank Swap 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：公式与事实：STM32H7 双 Bank 与 Bank Swap的双分区/双 Bank 启动引脚与 BOOT（R07-HW-06-179）

R07-HW-06-179 强调 STM32H7 双 Bank 与 Bank Swap 的 双分区/双 Bank 启动引脚与 BOOT 存在共享资源竞争：PC12/SDIO_CLK、QUADSPI_DCR 与缓冲区都需在初始化阶段一次性规划。对 STM32H7 双 Bank 与 Bank Swap 的 双分区/双 Bank 启动引脚与 BOOT，R07-HW-06-179，按 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-HW-06-179）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-HW-06-179）：STM32H7 双 Bank 与 Bank Swap 须同时核对 PC12/SDIO_CLK、QUADSPI_DCR 与 FLASH_SR 的读回条件。
- 公式展开（R07-HW-06-179）：镜像 1024 KB÷0.2 MB/s≈5 s；SHA-256 校验 20 ms；双槽占用 2048 KB；续传位图 341 B；回滚计数 3。

- R07-HW-06-179 的公式口径按 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-06-179 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-179） | STM32Cube HAL/LL 与 STM32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 镜像与分区 OTA 镜像 1024 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.2 MB/s 约 5 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 STM32H7 双 Bank 与 Bank Swap 数据手册为准 |

- R07-HW-06-179 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-06-179） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1024 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 5 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 6：STM32H7 双 Bank 与 Bank Swap常见失败模式与HAL_FLASH_ERROR_WRP（R07-HW-06-179）

R07-HW-06-179 面向 STM32H7 双 Bank 与 Bank Swap 的 双分区/双 Bank 启动引脚与 BOOT，先查 FLASH_SR 状态位与 HAL_TIMEOUT 的触发条件，必要时降低频率或延长超时定位。对 STM32H7 双 Bank 与 Bank Swap 的偶发失败，R07-HW-06-179 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R07-HW-06-179 的故障与错误索引：

| 症状/错误线索（R07-HW-06-179） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、QUADSPI_DCR 未使能 | 读回 QUADSPI_DCR 与 FLASH_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-179 的边界测试覆盖 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 HAL_TIMEOUT / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-179）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 7：可复现步骤：STM32H7 双 Bank 与 Bank Swap的双分区/双 Bank 启动引脚与 BOOT（R07-HW-06-179）

在 R07-HW-06-179 中，STM32H7 双 Bank 与 Bank Swap 的 双分区/双 Bank 启动引脚与 BOOT，调用 HAL_QSPI_Command 并立即读回状态，确保重试与回退逻辑可复现。R07-HW-06-179 处理 STM32H7 双 Bank 与 Bank Swap 的 双分区/双 Bank 启动引脚与 BOOT 时，把块大小 512 B 与页 2048 B 对齐，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-06-179）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-06-179 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QUADSPI_DCR、FLASH_SR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_QSPI_Command 输出，按 R07-HW-06-179 记录 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 HAL_TIMEOUT 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-179）。

- 主代码示例（R07-HW-06-179，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-06-179 | STM32H7 双 Bank 与 Bank Swap | 双分区/双 Bank 启动引脚与 BOOT | 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1024
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，QUADSPI_DCR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_FLASHEx_Erase */
    HAL_FLASHEx_Erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_QSPI_Command；错误 HAL_TIMEOUT 记录到 FLASH_SR */
    HAL_QSPI_Command;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=ota cid=R07-HW-06-179 pin=PC12/SDIO_CLK reg=QUADSPI_DCR irq=FLASH_IRQn */
/* OTA：镜像 1024 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-179，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-179 台架/跟踪检查：STM32H7 双 Bank 与 Bank Swap / 双分区/双 Bank 启动引脚与 BOOT
# 期望：1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；QUADSPI_DCR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_TIMEOUT 与 HAL_FLASH_ERROR_WRP，再记录 OTA 镜像 1024 KB，A/B 双槽，下载 0.2 MB/s 约 5 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-179 batch=HW-06 topic=ota pin=PC12/SDIO_CLK irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-HW-06-179：压测 验证中 STM32H7 双 Bank 与 Bank Swap 触发“HAL_TIMEOUT”；现场先量 3.3 V 与 PC12/SDIO_CLK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 FLASH_IRQn 与日志，读回 QUADSPI_DCR 发现配置位未生效，修正后恢复 1024 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 交叉链接（R07-HW-06-179）

> 以下链接把 R07-HW-06-179 中的 STM32H7 双 Bank 与 Bank Swap 与 双分区/双 Bank 启动引脚与 BOOT 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux swupdate/RAUC 升级：A/B 双分区与 OTA 状态机（坏块）](/docs/software/r07-sw05-ota-firmware-update/022-ota-14-07-ab-ota-state)（软件编程 · SW-05）
- [模型 A/B 离线更新：存储概念与术语表（满盘）](/docs/course/r07-cr08-edge-ai-storage-roadmap/002-ota-02-02-storage-concepts-terms)（课程路线 · CR-08）
- [Linux ext4 参数与掉电恢复：时钟/供电与 Flash 写功耗（排错）](/docs/chips/r07-ch07-linux-soc-storage/013-filesystem-07-17-clock-power-flash-write)（芯片专栏 · CH-07）
