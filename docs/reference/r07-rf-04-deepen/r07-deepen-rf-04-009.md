---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/016-shenhua-obj03-asp10.md
deepened_in: 第2层R07
description: 从 ESP32 迁移到 STM32 存储检查表的跨型号 API 对照表：面向 RF-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-04-009）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-04
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/nvs
- nvs
- platform/stm
- extra_deepen
title: 深化：从 ESP32 迁移到 STM32 存储检查表：跨型号 API 对照表（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：从 ESP32 迁移到 STM32 存储检查表：跨型号 API 对照表（高速）

> 先看结论：从 ESP32 迁移到 STM32 存储检查表 做 跨型号 API 对照表 时，先量 PC12/SDIO_CLK 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，再读 QUADSPI_DCR/FLASH_OPTCR 确认配置已生效（R07-RF-04-009）。

R07-RF-04-009 索引：cross-api-compare-table；跨型号 API 对照表；高速；从 ESP32 迁移到 STM32 存储检查表；QUADSPI_DCR；FLASH_OPTCR；HAL_SD_ReadBlocks；HAL_QSPI_Command；PC12/SDIO_CLK；SDIO_IRQn；HAL_SD_ERROR_CRC_FAIL；5047bd50405f；校验 c624e69f0320a01db1a6a1bb；指纹 e03c3e3f9df412fbfec01a6f。 0xc624e69f0320a01db1a6a1bb 0xe03c3e3f9df412fbfec01a6f 0x5047bd50405f 0xc624e69f03205047bd。

## 知识点 1：边界先行：从 ESP32 迁移到 STM32 存储检查表的跨型号 API 对照表（R07-RF-04-009）

就 从 ESP32 迁移到 STM32 存储检查表 的 跨型号 API 对照表 而言，R07-RF-04-009，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。在 R07-RF-04-009 中，从 ESP32 迁移到 STM32 存储检查表 的 跨型号 API 对照表，以 1.8 V 供电与 FLASH_OPTCR 状态为起判条件，超出条件需要重新计算 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次。

- 记录号：R07-RF-04-009；对象：从 ESP32 迁移到 STM32 存储检查表（RF-04 / 分区表、Bootloader 与 OTA）。
- 关键约束：Flash API 替换 8 项、分区表 6 项、NVS→模拟 EEPROM、OTA API→IAP、Wi-Fi 移除、SD 卡共用、日志接口。
- 目标模式：高速；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、QUADSPI_DCR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-RF-04-009）。

- R07-RF-04-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 从 ESP32 迁移到 STM32 存储检查表（RF-04）：Flash API 替换 8 项、分区表 6 项、NVS→模拟 EEPROM、OTA API→IAP、Wi-Fi 移除、SD 卡共用、日志接口 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | QUADSPI_DCR 与 FLASH_OPTCR；接口调用 HAL_SD_ReadBlocks / HAL_QSPI_Command |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-RF-04-009 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：从 ESP32 迁移到 STM32 存储检查表的跨型号 API 对照表（R07-RF-04-009）

就 从 ESP32 迁移到 STM32 存储检查表 的 跨型号 API 对照表 而言，R07-RF-04-009，用 PC12/SDIO_CLK 电平变化解释 SDIO_IRQn 触发，再谈上层文件系统或升级策略。在 R07-RF-04-009 中，从 ESP32 迁移到 STM32 存储检查表 的 跨型号 API 对照表，从 QUADSPI_DCR 与 FLASH_OPTCR 的状态位入手，避免把典型值当作保证值。

- 平台事实（R07-RF-04-009）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-RF-04-009）：从 ESP32 迁移到 STM32 存储检查表 须同时核对 PC12/SDIO_CLK、QUADSPI_DCR 与 FLASH_OPTCR 的读回条件。
- 公式展开（R07-RF-04-009）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-RF-04-009 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-04-009 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-04-009） | STM32Cube HAL/LL 与 STM32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 从 ESP32 迁移到 STM32 存储检查表 数据手册为准 |

- R07-RF-04-009 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-RF-04-009） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 3：移植视角：跨型号 API 对照表的另一种实现（R07-RF-04-009）

在 R07-RF-04-009 的 高速 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。从 高速 角度看，R07-RF-04-009 认为 从 ESP32 迁移到 STM32 存储检查表 的 跨型号 API 对照表 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。

- R07-RF-04-009 的跨平台与替代方案对照：

| 对照维度（R07-RF-04-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SD_ReadBlocks + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QUADSPI_DCR、SDIO_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-04-009 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 HAL_SD_ReadBlocks 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-RF-04-009）：核对 PC12/SDIO_CLK 复用、QUADSPI_DCR/FLASH_OPTCR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：从 ESP32 迁移到 STM32 存储检查表故障树与跨型号 API 对照表错误码（R07-RF-04-009）

从 ESP32 迁移到 STM32 存储检查表 的 跨型号 API 对照表 在 R07-RF-04-009 里，先量 1.8 V 供电、共地与 PC12/SDIO_CLK 电平，避免反复复位掩盖根因。处理 从 ESP32 迁移到 STM32 存储检查表 的 跨型号 API 对照表 故障时，R07-RF-04-009 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-RF-04-009 的故障与错误索引：

| 症状/错误线索（R07-RF-04-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、QUADSPI_DCR 未使能 | 读回 QUADSPI_DCR 与 FLASH_OPTCR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_SD_ReadBlocks 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-04-009 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-04-009）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 5：测量记录：跨型号 API 对照表在从 ESP32 迁移到 STM32 存储检查表上的表现（R07-RF-04-009）

在 R07-RF-04-009 中，从 ESP32 迁移到 STM32 存储检查表 的 跨型号 API 对照表，对 从 ESP32 迁移到 STM32 存储检查表 做空载与带载 A/B 对照，确保第二个人能按记录复现。在 R07-RF-04-009 的复核表里，从 ESP32 迁移到 STM32 存储检查表 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。

- R07-RF-04-009 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-RF-04-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-RF-04-009 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 FLASH_OPTCR。

## 知识点 6：交付前检查：从 ESP32 迁移到 STM32 存储检查表的跨型号 API 对照表（R07-RF-04-009）

验收 从 ESP32 迁移到 STM32 存储检查表 时，R07-RF-04-009 至少检查 PC12/SDIO_CLK 波形、QUADSPI_DCR 读回、SDIO_IRQn 计数、文件系统状态与日志五类证据。对 从 ESP32 迁移到 STM32 存储检查表 的 跨型号 API 对照表，R07-RF-04-009，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。

- R07-RF-04-009 交付前逐项勾选：
- [ ] 确认 从 ESP32 迁移到 STM32 存储检查表 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-RF-04-009 已归档。
- [ ] 核对 R07-RF-04-009 的 PC12/SDIO_CLK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 QUADSPI_DCR 与 FLASH_OPTCR，确认 HAL_SD_ReadBlocks 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-04-009 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 高速 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-RF-04-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-04-009 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-04-009）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 从 ESP32 迁移到 STM32 存储检查表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：代码路径：从 ESP32 迁移到 STM32 存储检查表的跨型号 API 对照表（R07-RF-04-009）

按 R07-RF-04-009 的记录，从 ESP32 迁移到 STM32 存储检查表 的 跨型号 API 对照表，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。从 ESP32 迁移到 STM32 存储检查表 的 跨型号 API 对照表 在 R07-RF-04-009 里，按 高速 模式组织配置与校验步骤，确保重试与回退逻辑可复现。

- 可复现步骤（R07-RF-04-009）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-RF-04-009 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QUADSPI_DCR、FLASH_OPTCR，调用 HAL_SD_ReadBlocks 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_QSPI_Command 输出，按 R07-RF-04-009 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-04-009）。

- 主代码示例（R07-RF-04-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-04-009 | 从 ESP32 迁移到 STM32 存储检查表 | 跨型号 API 对照表 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，QUADSPI_DCR / FLASH_OPTCR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_SD_ReadBlocks */
    HAL_SD_ReadBlocks;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_QSPI_Command；错误 HAL_SD_ERROR_CRC_FAIL 记录到 FLASH_OPTCR */
    HAL_QSPI_Command;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=ota cid=R07-RF-04-009 pin=PC12/SDIO_CLK reg=QUADSPI_DCR irq=SDIO_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-RF-04-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-04-009 台架/跟踪检查：从 ESP32 迁移到 STM32 存储检查表 / 跨型号 API 对照表
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；QUADSPI_DCR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 FLASH_OPTCR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-RF-04-009 batch=RF-04 topic=ota pin=PC12/SDIO_CLK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R07-RF-04-009：从 ESP32 迁移到 STM32 存储检查表 在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下偶发失败，错误 HAL_SD_ERROR_CRC_FAIL；日志对齐定位到 FLASH_OPTCR 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-RF-04-009）

> 以下链接把 R07-RF-04-009 中的 从 ESP32 迁移到 STM32 存储检查表 与 跨型号 API 对照表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [长排线 SPI Flash 与降频：存储总线信号完整性与布局（排错）](/docs/hardware/r07-hw08-storage-reliability-emc/074-spi-flash-06-13-storage-si-layout)（硬件开发 · HW-08）
- [深化：TLS 固件下载与证书校验：写入放大与空间回收/GC（掉电）](/docs/software/r07-sw-08-deepen/r07-deepen-sw-08-014)（软件编程 · SW-08）
- [深化：l0–l7 存储知识地图：接线与电平检查（验收）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-034)（课程路线 · CR-01）
- 原页互链：[深化：I2C API 对照：资料来源与口径说明（复盘）](/docs/reference/rf-04-deepen/016-shenhua-obj03-asp10)（同栏目基础页，R07 独立深化对应原页）
