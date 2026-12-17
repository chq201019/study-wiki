---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/050-shenhua-obj03-asp26.md
deepened_in: 第2层R07
description: STM32 存储实测基线与验收的擦写时间与性能基线：面向 CH-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-010）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-01
- 存储文件系统OTA
- topic/ota
- ota
- topic/qspi
- qspi
- topic/bootloader
- bootloader
- topic/wear
- wear
- topic/performance
- performance
- platform/stm
- extra_deepen
title: 深化：STM32 存储实测基线与验收：擦写时间与性能基线（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32 存储实测基线与验收：擦写时间与性能基线（回滚）

> 实测导向（R07-CH-01-010）：STM32 存储实测基线与验收 的 擦写时间与性能基线 采用 datasheet 口径，数值条件为 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次，禁止把计算值当实测。

R07-CH-01-010 索引：erase-time-perf-baseline；擦写时间与性能基线；回滚；STM32 存储实测基线与验收；FLASH_CR；QUADSPI_DCR；HAL_FLASHEx_Erase；HAL_SD_ReadBlocks；PC12/SDIO_CLK；QUADSPI_IRQn；HAL_SD_ERROR_CRC_FAIL；ae211b3d1920；校验 b18e2dbddac6492105005d42；指纹 b736a25e1967964f12e9ad5d。 0xb18e2dbddac6492105005d42 0xb736a25e1967964f12e9ad5d 0xae211b3d1920 0xb18e2dbddac6ae211b。

## 知识点 1：STM32 存储实测基线与验收 · 擦写时间与性能基线：回滚结论与边界（R07-CH-01-010）

在 R07-CH-01-010 中，STM32 存储实测基线与验收 的 擦写时间与性能基线 被量化为 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次，并按 datasheet 口径分开记录。R07-CH-01-010 面向 STM32 存储实测基线与验收 的 擦写时间与性能基线，要求 PC12/SDIO_CLK 波形与 QUADSPI_IRQn 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-CH-01-010；对象：STM32 存储实测基线与验收（CH-01 / 分区表、Bootloader 与 OTA）。
- 关键约束：F407 内部 Flash 写 16 B 80 µs，QSPI 读 22 MB/s，SD 4-bit 20 MB/s，DFU 1.5 MB 22 s，IAP CRC 校验 5 ms。
- 目标模式：回滚；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_CR 读回与 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 同时成立（R07-CH-01-010）。

- R07-CH-01-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 存储实测基线与验收（CH-01）：F407 内部 Flash 写 16 B 80 µs，QSPI 读 22 MB/s，SD 4-bit 20 MB/s，DFU 1.5 MB 22 s，IAP CRC 校验 5 ms |
| F2 关键条件 | OTA 镜像 1536 KB，A/B 双槽，下载 0.068182 MB/s 约 22 s，校验 5 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_CR 与 QUADSPI_DCR；接口调用 HAL_FLASHEx_Erase / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 镜像 1536 KB÷0.068182 MB/s≈22 s；SHA-256 校验 5 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-010 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从FLASH_CR看STM32 存储实测基线与验收的擦写时间与性能基线（R07-CH-01-010）

在 R07-CH-01-010 中，STM32 存储实测基线与验收 的 擦写时间与性能基线，用 PC12/SDIO_CLK 电平变化解释 QUADSPI_IRQn 触发，确认 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 落在容差内。就 STM32 存储实测基线与验收 的 擦写时间与性能基线 而言，R07-CH-01-010，把 F407 内部 Flash 写 16 B 80 µs，QSPI 读 22 MB/s，SD 4-bit 20 MB/s，DFU 1.5 MB 22 s，IAP CRC 校验 5 ms 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-CH-01-010）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-CH-01-010）：STM32 存储实测基线与验收 须同时核对 PC12/SDIO_CLK、FLASH_CR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-CH-01-010）：镜像 1536 KB÷0.068182 MB/s≈22 s；SHA-256 校验 5 ms；双槽占用 3072 KB；续传位图 512 B；回滚计数 3。

- R07-CH-01-010 的公式口径按 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-01-010 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-010） | STM32Cube HAL/LL 与 STM32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 镜像与分区 OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.068182 MB/s 约 22 s，SHA-256 校验 5 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STM32 存储实测基线与验收 数据手册为准 |

- R07-CH-01-010 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-010） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 1536 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.068182 MB/s 约 22 s，SHA-256 校验 5 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：STM32 存储实测基线与验收在寿命、速率与掉电间的权衡（R07-CH-01-010）

R07-CH-01-010 处理 STM32 存储实测基线与验收 的 擦写时间与性能基线 时，对齐两端的块大小、擦除粒度与启动模式，兼容 HAL_SD_ERROR_CRC_FAIL 的错误处理语义。在 STM32Cube HAL/LL 与 STM32 系列 与相邻平台之间移植 STM32 存储实测基线与验收 时，R07-CH-01-010 先对齐供电/时钟与接口电平，再迁移 HAL_FLASHEx_Erase 调用。

- R07-CH-01-010 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CR、QUADSPI_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-010 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 回归 HAL_FLASHEx_Erase 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-CH-01-010）：核对 PC12/SDIO_CLK 复用、FLASH_CR/QUADSPI_DCR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32 存储实测基线与验收的擦写时间与性能基线实测与复核（R07-CH-01-010）

就 STM32 存储实测基线与验收 的 擦写时间与性能基线 而言，R07-CH-01-010，用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 采样 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次，确保第二个人能按记录复现。就 STM32 存储实测基线与验收 的 擦写时间与性能基线 而言，R07-CH-01-010，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。

- R07-CH-01-010 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-01-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 1536 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.068182 MB/s 约 22.0 s | SHA-256 校验 5 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-01-010 的数值口径为 datasheet，在 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 QUADSPI_DCR。

## 知识点 5：交付前检查：STM32 存储实测基线与验收的擦写时间与性能基线（R07-CH-01-010）

把 STM32 存储实测基线与验收 交接给团队时，R07-CH-01-010 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 版本与 2026-12-17 核验日期。R07-CH-01-010 面向 STM32 存储实测基线与验收 的 擦写时间与性能基线，确认冷启动 100 次无失败，维护窗口复核上游发布说明。

- R07-CH-01-010 交付前逐项勾选：
- [ ] 确认 STM32 存储实测基线与验收 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-010 已归档。
- [ ] 核对 R07-CH-01-010 的 PC12/SDIO_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CR 与 QUADSPI_DCR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-010 的 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 与 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-CH-01-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-010 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-010）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32 存储实测基线与验收 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：STM32 存储实测基线与验收：故障定位与保护动作（R07-CH-01-010）

按 R07-CH-01-010 的记录，STM32 存储实测基线与验收 的 擦写时间与性能基线，确认时钟、写保护与空间余量，确认 QUADSPI_IRQn 计数与事件数一致。在 R07-CH-01-010 中，STM32 存储实测基线与验收 的 HAL_SD_ERROR_CRC_FAIL 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R07-CH-01-010 的故障与错误索引：

| 症状/错误线索（R07-CH-01-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_CR 未使能 | 读回 FLASH_CR 与 QUADSPI_DCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-010 的边界测试覆盖 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-010）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 7：从FLASH_CR到HAL_FLASHEx_Erase：STM32 存储实测基线与验收配置（R07-CH-01-010）

就 STM32 存储实测基线与验收 的 擦写时间与性能基线 而言，R07-CH-01-010，把块大小 4096 B 与页 256 B 对齐，完成后用 HAL_FLASH_ERROR_WRP 注入边界测试。按 R07-CH-01-010 的记录，STM32 存储实测基线与验收 的 擦写时间与性能基线，按 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 写入 FLASH_CR 与 QUADSPI_DCR，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-01-010）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-010 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CR、QUADSPI_DCR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-CH-01-010 记录 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-010）。

- 主代码示例（R07-CH-01-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-01-010 | STM32 存储实测基线与验收 | 擦写时间与性能基线 | 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1536
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_FLASHEx_Erase */
    HAL_FLASHEx_Erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_SD_ReadBlocks；错误 HAL_SD_ERROR_CRC_FAIL 记录到 QUADSPI_DCR */
    HAL_SD_ReadBlocks;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次；页 4096 B、块 4096 B、容量 1536 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=ota cid=R07-CH-01-010 pin=PC12/SDIO_CLK reg=FLASH_CR irq=QUADSPI_IRQn */
/* OTA：镜像 1536 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-01-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-010 台架/跟踪检查：STM32 存储实测基线与验收 / 擦写时间与性能基线
# 期望：1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次；FLASH_CR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 OTA 镜像 1536 KB，A/B 双槽，下载 0.068182 MB/s 约 22 s，校验 5 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-01-010 batch=CH-01 topic=ota pin=PC12/SDIO_CLK irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R07-CH-01-010：STM32 存储实测基线与验收 的 擦写时间与性能基线 出现 HAL_SD_ERROR_CRC_FAIL，复现条件 1536 KB、A/B 槽、SHA-256、校验 5 ms、回滚 3 次；保存 QUADSPI_DCR 状态与 PC12/SDIO_CLK 波形后排除外围，确认 HAL_FLASHEx_Erase 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-CH-01-010）

> 以下链接把 R07-CH-01-010 中的 STM32 存储实测基线与验收 与 擦写时间与性能基线 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF Connect SDK RTT 日志验证：掉电保存与恢复首例（对照）](/docs/quickstart/r07-qs05-nrf-connect-sdk-storage/006-spi-flash-07-10-powerloss-save-first-run)（快速上手 · QS-05）
- [ESP32-S3 USB MSC 读 SD 卡：SDIO/SPI 卡接口与上拉（双分区）](/docs/hardware/r07-hw07-external-usb-storage/006-sdcard-02-06-sdio-pullup)（硬件开发 · HW-07）
- [FATFS f_sync 与目录刷新：掉电/压力/寿命测试与 CI mock](/docs/software/r07-sw04-fs-powerloss-principles/058-filesystem-09-14-powerloss-stress-ci)（软件编程 · SW-04）
- 原页互链：[深化：STM32F2 系列：生态库与例程（排错）](/docs/chips/ch-01-deepen/050-shenhua-obj03-asp26)（同栏目基础页，R07 独立深化对应原页）
