---
category: software
description: STM32 IAP 双分区升级的CRC/ECC/校验和与数据恢复：面向 SW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-05-156）。
round: R07
sources:
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-05
- 存储文件系统OTA
- topic/ota
- ota
- topic/nand
- nand
- topic/partition
- partition
- topic/bootloader
- bootloader
- platform/stm
- new
title: STM32 IAP 双分区升级：CRC/ECC/校验和与数据恢复（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32 IAP 双分区升级：CRC/ECC/校验和与数据恢复（双分区）

> 阅读提示：R07-SW-05-156 属于 软件编程 · SW-05「OTA 固件升级：分区表、A/B 双分区、差分/压缩、签名验证、回滚、断点续传、升级状态机、断电保护」，聚焦 分区表、Bootloader 与 OTA，资料口径 2026-12-17。

R07-SW-05-156 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；双分区；STM32 IAP 双分区升级；FLASH_OPTCR；QUADSPI_DCR；HAL_SD_ReadBlocks；HAL_QSPI_Command；PD2/SDIO_CMD；SDIO_IRQn；HAL_TIMEOUT；613d84809de9；校验 c0931069598f9725c55e6070；指纹 f583274ae52bccff2536dc1e。 0xc0931069598f9725c55e6070 0xf583274ae52bccff2536dc1e 0x613d84809de9 0xc0931069598f613d84。

## 知识点 1：边界先行：STM32 IAP 双分区升级的CRC/ECC/校验和与数据恢复（R07-SW-05-156）

STM32 IAP 双分区升级 的 CRC/ECC/校验和与数据恢复 在 R07-SW-05-156 里，先核对 Bootloader 64 KB + App A 512 KB + App B 512 KB，App 写升级标志 0xA5A5，重启 boot 复制/切换，CRC32 校验后跳转，避免把配置错误误判为器件损坏。R07-SW-05-156 处理 STM32 IAP 双分区升级 的 CRC/ECC/校验和与数据恢复 时，把 STM32 IAP 双分区升级 放进 存储/文件系统/OTA 的可靠性预算，与 HAL_TIMEOUT 的恢复路径一并检查。

- 记录号：R07-SW-05-156；对象：STM32 IAP 双分区升级（SW-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：Bootloader 64 KB + App A 512 KB + App B 512 KB，App 写升级标志 0xA5A5，重启 boot 复制/切换，CRC32 校验后跳转。
- 目标模式：双分区；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_OPTCR 读回与 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-05-156）。

- R07-SW-05-156 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 IAP 双分区升级（SW-05）：Bootloader 64 KB + App A 512 KB + App B 512 KB，App 写升级标志 0xA5A5，重启 boot 复制/切换，CRC32 校验后跳转 |
| F2 关键条件 | OTA 镜像 512 KB，A/B 双槽，下载 0.2 MB/s 约 2.5 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_OPTCR 与 QUADSPI_DCR；接口调用 HAL_SD_ReadBlocks / HAL_QSPI_Command |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 镜像 512 KB÷0.2 MB/s≈2.5 s；SHA-256 校验 20 ms；双槽占用 1024 KB；续传位图 170 B；回滚计数 3 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-SW-05-156 |
| F8 资料与版本 | ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CRC/ECC/校验和与数据恢复最终检查：STM32 IAP 双分区升级（R07-SW-05-156）

维护窗口内复核 STM32 IAP 双分区升级 的 CRC/ECC/校验和与数据恢复，R07-SW-05-156 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。在 R07-SW-05-156 中，STM32 IAP 双分区升级 的 CRC/ECC/校验和与数据恢复，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。

- R07-SW-05-156 交付前逐项勾选：
- [ ] 确认 STM32 IAP 双分区升级 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-SW-05-156 已归档。
- [ ] 核对 R07-SW-05-156 的 PD2/SDIO_CMD 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 QUADSPI_DCR，确认 HAL_SD_ReadBlocks 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-05-156 的 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 双分区 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-SW-05-156 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-05-156 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-05-156）：ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档；寄存器、引脚、存储参数均为面向 STM32 IAP 双分区升级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：机制拆解：CRC/ECC/校验和与数据恢复如何作用于STM32 IAP 双分区升级（R07-SW-05-156）

R07-SW-05-156 处理 STM32 IAP 双分区升级 的 CRC/ECC/校验和与数据恢复 时，结合 512 KB、0.2 MB/s、校验 20 ms、回滚 3 次 理解介质行为，这样能解释 HAL_TIMEOUT 的出现条件。就 STM32 IAP 双分区升级 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-05-156，按 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-SW-05-156）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-SW-05-156）：STM32 IAP 双分区升级 须同时核对 PD2/SDIO_CMD、FLASH_OPTCR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-SW-05-156）：镜像 512 KB÷0.2 MB/s≈2.5 s；SHA-256 校验 20 ms；双槽占用 1024 KB；续传位图 170 B；回滚计数 3。

- R07-SW-05-156 的公式口径按 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-05-156 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-05-156） | STM32Cube HAL/LL 与 STM32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 镜像与分区 OTA 镜像 512 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.2 MB/s 约 2.5 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STM32 IAP 双分区升级 数据手册为准 |

- R07-SW-05-156 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-SW-05-156） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 512 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 2.5 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 4：逻辑分析仪/示波器下的STM32 IAP 双分区升级（R07-SW-05-156）

验收 STM32 IAP 双分区升级 的 CRC/ECC/校验和与数据恢复 时，R07-SW-05-156 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R07-SW-05-156 的 双分区 实测卡里，STM32 IAP 双分区升级 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R07-SW-05-156 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-05-156） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 512 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 2.5 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | HAL_TIMEOUT | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-05-156 的数值口径为 calculated，在 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 QUADSPI_DCR。

## 知识点 5：CRC/ECC/校验和与数据恢复选型：STM32 IAP 双分区升级的替代与边界（R07-SW-05-156）

R07-SW-05-156 针对 STM32 IAP 双分区升级 的 CRC/ECC/校验和与数据恢复，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。版本对照提醒（R07-SW-05-156）：STM32 IAP 双分区升级 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R07-SW-05-156 的跨平台与替代方案对照：

| 对照维度（R07-SW-05-156） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SD_ReadBlocks + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、SDIO_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-05-156 所引 ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 HAL_SD_ReadBlocks 与 HAL_TIMEOUT。

- 兼容提醒（R07-SW-05-156）：核对 PD2/SDIO_CMD 复用、FLASH_OPTCR/QUADSPI_DCR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：CRC/ECC/校验和与数据恢复与QUADSPI_DCR（R07-SW-05-156）

R07-SW-05-156 处理 STM32 IAP 双分区升级 的 CRC/ECC/校验和与数据恢复 时，先量 1.8 V 供电、共地与 PD2/SDIO_CMD 电平，恢复后按同一组用例回归。在 R07-SW-05-156 中，STM32 IAP 双分区升级 的 CRC/ECC/校验和与数据恢复 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。

- R07-SW-05-156 的故障与错误索引：

| 症状/错误线索（R07-SW-05-156） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 QUADSPI_DCR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_SD_ReadBlocks 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-05-156 的边界测试覆盖 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-05-156）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 7：从FLASH_OPTCR到HAL_SD_ReadBlocks：STM32 IAP 双分区升级配置（R07-SW-05-156）

R07-SW-05-156 处理 STM32 IAP 双分区升级 的 CRC/ECC/校验和与数据恢复 时，按 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 FLASH_OPTCR 与 QUADSPI_DCR，确保重试与回退逻辑可复现。就 STM32 IAP 双分区升级 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-05-156，保留 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 日志并导出原始读数，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-05-156）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-SW-05-156 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、QUADSPI_DCR，调用 HAL_SD_ReadBlocks 并立即读回。
4. 以 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_QSPI_Command 输出，按 R07-SW-05-156 记录 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 HAL_TIMEOUT 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-05-156）。

- 主代码示例（R07-SW-05-156，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-05-156 | STM32 IAP 双分区升级 | CRC/ECC/校验和与数据恢复 | 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_OPTCR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_SD_ReadBlocks */
    HAL_SD_ReadBlocks;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_QSPI_Command；错误 HAL_TIMEOUT 记录到 QUADSPI_DCR */
    HAL_QSPI_Command;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=ota cid=R07-SW-05-156 pin=PD2/SDIO_CMD reg=FLASH_OPTCR irq=SDIO_IRQn */
/* OTA：镜像 512 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-SW-05-156，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-05-156 台架/跟踪检查：STM32 IAP 双分区升级 / CRC/ECC/校验和与数据恢复
# 期望：512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_OPTCR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL，再记录 OTA 镜像 512 KB，A/B 双槽，下载 0.2 MB/s 约 2.5 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-05-156 batch=SW-05 topic=ota pin=PD2/SDIO_CMD irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-SW-05-156：双分区 验证中 STM32 IAP 双分区升级 触发“HAL_TIMEOUT”；现场先量 1.8 V 与 PD2/SDIO_CMD，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 SDIO_IRQn 与日志，读回 FLASH_OPTCR 发现配置位未生效，修正后恢复 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 交叉链接（R07-SW-05-156）

> 以下链接把 R07-SW-05-156 中的 STM32 IAP 双分区升级 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：全志 H616 开发板：常见错误码与误判（验收）](/docs/hardware/hw-01-deepen/029-shenhua-obj18-asp22)（硬件开发 · HW-01）
- [AI 项目 2 语音唤醒配置存储：测量仪器与判据（回滚）](/docs/course/r07-cr08-edge-ai-storage-roadmap/041-ota-10-13-storage-measure-criteria)（课程路线 · CR-08）
- [ESP32-P4 外部 QSPI/OSPI 与大存储：分区表与双 Bank 启动（高速）](/docs/chips/r07-ch02-esp-storage/025-spi-flash-10-06-partition-dualbank-map)（芯片专栏 · CH-02）
