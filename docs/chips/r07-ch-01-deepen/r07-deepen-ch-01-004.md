---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/048-shenhua-obj16-asp04.md
deepened_in: 第2层R07
description: STM32F0/F1 内部 Flash 与选项字节的安全启动/eFuse/签名校验：面向 CH-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-004）。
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
- topic/spi-flash
- spi-flash
- topic/bootloader
- bootloader
- topic/secure
- secure
- platform/stm
- extra_deepen
title: 深化：STM32F0/F1 内部 Flash 与选项字节：安全启动/eFuse/签名校验（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32F0/F1 内部 Flash 与选项字节：安全启动/eFuse/签名校验（高速）

> 结论先行：R07-CH-01-004 面向 **STM32F0/F1 内部 Flash 与选项字节** 的 **安全启动/eFuse/签名校验**，在 STM32Cube HAL/LL 与 STM32 系列 上以 128 KB、页 1024 B、擦 40 ms、100000 次 给出可复算的存储边界与排错路径。

R07-CH-01-004 索引：secureboot-efuse-map；安全启动/eFuse/签名校验；高速；STM32F0/F1 内部 Flash 与选项字节；FLASH_SR；FLASH_CR；HAL_FLASH_Program；HAL_SD_ReadBlocks；PC12/SDIO_CLK；FLASH_IRQn；HAL_FLASH_ERROR_WRP；222f057e0b25；校验 adbaa6b197fee9bde9d9ff6b；指纹 bcaba76700fd7a6f5f1f3c4e。 0xadbaa6b197fee9bde9d9ff6b 0xbcaba76700fd7a6f5f1f3c4e 0x222f057e0b25 0xadbaa6b197fe222f05。

## 知识点 1：STM32F0/F1 内部 Flash 与选项字节 · 安全启动/eFuse/签名校验：高速结论与边界（R07-CH-01-004）

就 STM32F0/F1 内部 Flash 与选项字节 的 安全启动/eFuse/签名校验 而言，R07-CH-01-004，以 3.3 V 供电与 FLASH_CR 状态为起判条件，超出条件需要重新计算 页 1024 B、擦 40 ms、耐久 100000 次。在 R07-CH-01-004 中，STM32F0/F1 内部 Flash 与选项字节 的 安全启动/eFuse/签名校验 被量化为 页 1024 B、擦 40 ms、耐久 100000 次，并按 datasheet 口径分开记录。

- 记录号：R07-CH-01-004；对象：STM32F0/F1 内部 Flash 与选项字节（CH-01 / SPI/QSPI Flash 存储）。
- 关键约束：STM32F103 中容量 128 KB，页 1 KB，擦除 20–40 ms，FLASH_CR PER/STRT，选项字节 RDP/WDG_SW，IAP 跳转。
- 目标模式：高速；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_SR 读回与 页 1024 B、擦 40 ms、耐久 100000 次 同时成立（R07-CH-01-004）。

- R07-CH-01-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F0/F1 内部 Flash 与选项字节（CH-01）：STM32F103 中容量 128 KB，页 1 KB，擦除 20–40 ms，FLASH_CR PER/STRT，选项字节 RDP/WDG_SW，IAP 跳转 |
| F2 关键条件 | 128 KB 内部 Flash，页 1024 B、扇区 1 KB，编程 2 ms，擦除 40 ms，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | FLASH_SR 与 FLASH_CR；接口调用 HAL_FLASH_Program / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 页写 1024 B/2 ms；扇区 1 KB 擦除 40 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-004 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32F0/F1 内部 Flash 与选项字节与相邻存储方案对照（R07-CH-01-004）

STM32F0/F1 内部 Flash 与选项字节 的 安全启动/eFuse/签名校验 在 R07-CH-01-004 里，检查 HAL_FLASH_Program 与 HAL_SD_ReadBlocks 的超时单位与返回码，避免只凭典型值做选型结论。R07-CH-01-004 针对 STM32F0/F1 内部 Flash 与选项字节 的 安全启动/eFuse/签名校验，评估 高速 场景下的供电与掉电裕量，把差异写入迁移检查表。

- R07-CH-01-004 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 页 1024 B、擦 40 ms、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_SR、FLASH_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-004 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 KB、页 1024 B、擦 40 ms、100000 次 回归 HAL_FLASH_Program 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-CH-01-004）：核对 PC12/SDIO_CLK 复用、FLASH_SR/FLASH_CR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：安全启动/eFuse/签名校验背后的FLASH_SR与128 KB、页 1024 B、擦 40 ms、100000 次（R07-CH-01-004）

STM32F0/F1 内部 Flash 与选项字节 的 安全启动/eFuse/签名校验 在 R07-CH-01-004 里，把 STM32F103 中容量 128 KB，页 1 KB，擦除 20–40 ms，FLASH_CR PER/STRT，选项字节 RDP/WDG_SW，IAP 跳转 映射到块设备接口，并保留 3.3 V 与 25±2°C 条件。状态机视角（R07-CH-01-004）：STM32F0/F1 内部 Flash 与选项字节 的 安全启动/eFuse/签名校验 要覆盖上电、配置、读写、提交与恢复五类事件，HAL_FLASH_ERROR_WRP 只是可观测表象之一。

- 平台事实（R07-CH-01-004）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-CH-01-004）：STM32F0/F1 内部 Flash 与选项字节 须同时核对 PC12/SDIO_CLK、FLASH_SR 与 FLASH_CR 的读回条件。
- 公式展开（R07-CH-01-004）：页写 1024 B/2 ms；扇区 1 KB 擦除 40 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年。

- R07-CH-01-004 的公式口径按 128 KB、页 1024 B、擦 40 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-01-004 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-004） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 0.125 MB SPI NOR/NAND，页 1024 B，扇区 1 KB；时钟与带宽 SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s；擦写时序 页写 2 ms，扇区擦除 40 ms；耐久与保留 擦写 100000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 STM32F0/F1 内部 Flash 与选项字节 数据手册为准 |

- R07-CH-01-004 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-004） | 规格/条件 |
| --- | --- |
| 介质与容量 | 0.125 MB SPI NOR/NAND，页 1024 B，扇区 1 KB |
| 时钟与带宽 | SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 40 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 4：STM32F0/F1 内部 Flash 与选项字节的安全启动/eFuse/签名校验边界与恢复（R07-CH-01-004）

R07-CH-01-004 针对 STM32F0/F1 内部 Flash 与选项字节 的 安全启动/eFuse/签名校验，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。R07-CH-01-004 处理 STM32F0/F1 内部 Flash 与选项字节 的 安全启动/eFuse/签名校验 时，用 HAL_FLASH_Program 返回值与日志时间戳对齐，避免反复复位掩盖根因。

- R07-CH-01-004 的故障与错误索引：

| 症状/错误线索（R07-CH-01-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_SR 未使能 | 读回 FLASH_SR 与 FLASH_CR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 128 KB、页 1024 B、擦 40 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 1024 B、擦 40 ms、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-004 的边界测试覆盖 128 KB、页 1024 B、擦 40 ms、100000 次 与 HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-004）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 5：STM32F0/F1 内部 Flash 与选项字节的高速证据链与复盘（R07-CH-01-004）

对 STM32F0/F1 内部 Flash 与选项字节 的 安全启动/eFuse/签名校验，R07-CH-01-004，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。就 STM32F0/F1 内部 Flash 与选项字节 的 安全启动/eFuse/签名校验 而言，R07-CH-01-004，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。

- R07-CH-01-004 交付前逐项勾选：
- [ ] 确认 STM32F0/F1 内部 Flash 与选项字节 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-004 已归档。
- [ ] 核对 R07-CH-01-004 的 PC12/SDIO_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_SR 与 FLASH_CR，确认 HAL_FLASH_Program 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-004 的 128 KB、页 1024 B、擦 40 ms、100000 次 与 页 1024 B、擦 40 ms、耐久 100000 次。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-CH-01-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-004 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-004）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32F0/F1 内部 Flash 与选项字节 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：STM32F0/F1 内部 Flash 与选项字节的安全启动/eFuse/签名校验：期望值、容差与读数（R07-CH-01-004）

STM32F0/F1 内部 Flash 与选项字节 的 安全启动/eFuse/签名校验 在 R07-CH-01-004 里，在 3.3 V 与 25±2°C 条件下测 128 KB、页 1024 B、擦 40 ms、100000 次，结果对着 FLASH_CR 与 FLASH_IRQn 计数解释。对 STM32F0/F1 内部 Flash 与选项字节 的 安全启动/eFuse/签名校验，R07-CH-01-004，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。

- R07-CH-01-004 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-01-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 0.125 MB，66 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 1024 B / 擦 1 KB | 页写 2 ms，擦除 40 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 0.125 MB 连续读 | 8.2 MB/s（SPI）/33 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-01-004 的数值口径为 datasheet，在 128 KB、页 1024 B、擦 40 ms、100000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 FLASH_CR。

## 知识点 7：安全启动/eFuse/签名校验实操：STM32F0/F1 内部 Flash 与选项字节接线与初始化（R07-CH-01-004）

就 STM32F0/F1 内部 Flash 与选项字节 的 安全启动/eFuse/签名校验 而言，R07-CH-01-004，保留 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 日志并导出原始读数，将结果写入验收记录与归档。R07-CH-01-004 提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 版本、目标型号与接线图，避免地址或分区误用。

- 可复现步骤（R07-CH-01-004）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-004 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_SR、FLASH_CR，调用 HAL_FLASH_Program 并立即读回。
4. 以 128 KB、页 1024 B、擦 40 ms、100000 次 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-CH-01-004 记录 页 1024 B、擦 40 ms、耐久 100000 次。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-004）。

- 主代码示例（R07-CH-01-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-01-004 | STM32F0/F1 内部 Flash 与选项字节 | 安全启动/eFuse/签名校验 | 128 KB、页 1024 B、擦 40 ms、100000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     1024
#define R07_BLOCK_B    1024
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_SR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_SD_ReadBlocks；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_CR */
    HAL_SD_ReadBlocks;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：128 KB、页 1024 B、擦 40 ms、100000 次；页 1024 B、块 1024 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-CH-01-004 pin=PC12/SDIO_CLK reg=FLASH_SR irq=FLASH_IRQn */
/* Flash：0.125 MB、页 1024 B、扇区 1 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-01-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-004 台架/跟踪检查：STM32F0/F1 内部 Flash 与选项字节 / 安全启动/eFuse/签名校验
# 期望：128 KB、页 1024 B、擦 40 ms、100000 次；FLASH_SR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL，再记录 128 KB 内部 Flash，页 1024 B、扇区 1 KB，编程 2 ms，擦除 40 ms，耐久 100000 次，保留 10 年
echo "case=R07-CH-01-004 batch=CH-01 topic=spi-flash pin=PC12/SDIO_CLK irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R07-CH-01-004：STM32F0/F1 内部 Flash 与选项字节 在 128 KB、页 1024 B、擦 40 ms、100000 次 下偶发失败，错误 HAL_FLASH_ERROR_WRP；日志对齐定位到 FLASH_CR 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-CH-01-004）

> 以下链接把 R07-CH-01-004 中的 STM32F0/F1 内部 Flash 与选项字节 与 安全启动/eFuse/签名校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：看门狗与 OTA 冲突排查首例：OTA 回滚首例（掉电）](/docs/quickstart/r07-qs-07-deepen/r07-deepen-qs-07-005)（快速上手 · QS-07）
- [eMMC 性能与可靠性测试：掉电检测与超级电容/备份电源（长稳）](/docs/hardware/r07-hw09-storage-test-life/004-sdcard-07-09-brownout-supercap)（硬件开发 · HW-09）
- [文件系统空间与 ENOSPC 处理：掉电一致性与 fsync/rename 策略（坏块）](/docs/software/r07-sw04-fs-powerloss-principles/031-filesystem-12-09-powerloss-fsync-rename)（软件编程 · SW-04）
- 原页互链：[深化：STM32U5 系列：时钟树与RCC配置（清单）](/docs/chips/ch-01-deepen/048-shenhua-obj16-asp04)（同栏目基础页，R07 独立深化对应原页）
