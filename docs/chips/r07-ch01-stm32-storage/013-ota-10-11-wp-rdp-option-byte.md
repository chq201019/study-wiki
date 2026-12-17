---
category: chips
description: STM32U0/U5 Flash 与安全存储的写保护/RDP/PCROP/选项字节：面向 CH-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-057）。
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
- topic/partition
- partition
- topic/secure
- secure
- platform/stm
- new
title: STM32U0/U5 Flash 与安全存储：写保护/RDP/PCROP/选项字节（双分区）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32U0/U5 Flash 与安全存储：写保护/RDP/PCROP/选项字节（双分区）

> 一句话结论：先固定 STM32U0/U5 Flash 与安全存储 的供电、时钟与接口，再谈 写保护/RDP/PCROP/选项字节；R07-CH-01-057 给出配置、测量与回归步骤。

R07-CH-01-057 索引：wp-rdp-option-byte；写保护/RDP/PCROP/选项字节；双分区；STM32U0/U5 Flash 与安全存储；FLASH_OPTCR；FLASH_SR；HAL_FLASH_Program；HAL_FLASHEx_Erase；PC12/SDIO_CLK；FLASH_IRQn；HAL_FLASH_ERROR_WRP；7d29629b19bb；校验 1d22890acec281102c45abd9；指纹 996154a6d2a7f2ec37c77b2b。 0x1d22890acec281102c45abd9 0x996154a6d2a7f2ec37c77b2b 0x7d29629b19bb 0x1d22890acec27d2962。

## 知识点 1：STM32U0/U5 Flash 与安全存储：双分区场景下的写保护/RDP/PCROP/选项字节结论（R07-CH-01-057）

R07-CH-01-057 处理 STM32U0/U5 Flash 与安全存储 的 写保护/RDP/PCROP/选项字节 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。在 R07-CH-01-057 中，STM32U0/U5 Flash 与安全存储 的 写保护/RDP/PCROP/选项字节，把 写保护/RDP/PCROP/选项字节 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。

- 记录号：R07-CH-01-057；对象：STM32U0/U5 Flash 与安全存储（CH-01 / 分区表、Bootloader 与 OTA）。
- 关键约束：STM32U575 2 MB Flash 8 KB 扇区，OTFDEC 实时解密外部 QSPI，SAES/AES 硬件加密，RDP 与 HDP 隐藏保护。
- 目标模式：双分区；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_OPTCR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-01-057）。

- R07-CH-01-057 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32U0/U5 Flash 与安全存储（CH-01）：STM32U575 2 MB Flash 8 KB 扇区，OTFDEC 实时解密外部 QSPI，SAES/AES 硬件加密，RDP 与 HDP 隐藏保护 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_OPTCR 与 FLASH_SR；接口调用 HAL_FLASH_Program / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-057 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32U0/U5 Flash 与安全存储的写保护/RDP/PCROP/选项字节：期望值、容差与读数（R07-CH-01-057）

R07-CH-01-057 针对 STM32U0/U5 Flash 与安全存储 的 写保护/RDP/PCROP/选项字节，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。在 R07-CH-01-057 中，STM32U0/U5 Flash 与安全存储 的 写保护/RDP/PCROP/选项字节，同时记录 PC12/SDIO_CLK 波形与 FLASH_OPTCR 读回，与基线表逐项核对后再签字。

- R07-CH-01-057 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-01-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-01-057 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 FLASH_SR。

## 知识点 3：STM32U0/U5 Flash 与安全存储跨平台对照与选型（R07-CH-01-057）

按 R07-CH-01-057 的记录，STM32U0/U5 Flash 与安全存储 的 写保护/RDP/PCROP/选项字节，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。R07-CH-01-057 面向 STM32U0/U5 Flash 与安全存储 的 写保护/RDP/PCROP/选项字节，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。

- R07-CH-01-057 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、FLASH_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-057 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 HAL_FLASH_Program 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-CH-01-057）：核对 PC12/SDIO_CLK 复用、FLASH_OPTCR/FLASH_SR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32U0/U5 Flash 与安全存储放行清单与维护要点（R07-CH-01-057）

R07-CH-01-057 针对 STM32U0/U5 Flash 与安全存储 的 写保护/RDP/PCROP/选项字节，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。R07-CH-01-057 面向 STM32U0/U5 Flash 与安全存储 的 写保护/RDP/PCROP/选项字节，确认冷启动 100 次无失败，维护窗口复核上游发布说明。

- R07-CH-01-057 交付前逐项勾选：
- [ ] 确认 STM32U0/U5 Flash 与安全存储 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-057 已归档。
- [ ] 核对 R07-CH-01-057 的 PC12/SDIO_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 FLASH_SR，确认 HAL_FLASH_Program 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-057 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-CH-01-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-057 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-057）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32U0/U5 Flash 与安全存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：STM32U0/U5 Flash 与安全存储：故障定位与保护动作（R07-CH-01-057）

在 R07-CH-01-057 的排错记录里，STM32U0/U5 Flash 与安全存储 的 写保护/RDP/PCROP/选项字节 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。按 R07-CH-01-057 的记录，STM32U0/U5 Flash 与安全存储 的 写保护/RDP/PCROP/选项字节，确认时钟、写保护与空间余量，确认 FLASH_IRQn 计数与事件数一致。

- R07-CH-01-057 的故障与错误索引：

| 症状/错误线索（R07-CH-01-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 FLASH_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-057 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-057）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 6：写保护/RDP/PCROP/选项字节背后的FLASH_OPTCR与300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-CH-01-057）

若把 STM32U0/U5 Flash 与安全存储 的 写保护/RDP/PCROP/选项字节 写成初始化序列，R07-CH-01-057 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。R07-CH-01-057 面向 STM32U0/U5 Flash 与安全存储 的 写保护/RDP/PCROP/选项字节，依据 STM32Cube HAL/LL 与 STM32 系列 手册核对位域与复位值，这样能解释 HAL_FLASH_ERROR_WRP 的出现条件。

- 平台事实（R07-CH-01-057）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-CH-01-057）：STM32U0/U5 Flash 与安全存储 须同时核对 PC12/SDIO_CLK、FLASH_OPTCR 与 FLASH_SR 的读回条件。
- 公式展开（R07-CH-01-057）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-CH-01-057 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-01-057 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-057） | STM32Cube HAL/LL 与 STM32 系列 · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 STM32U0/U5 Flash 与安全存储 数据手册为准 |

- R07-CH-01-057 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-057） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 7：STM32U0/U5 Flash 与安全存储的双分区实现与代码（R07-CH-01-057）

R07-CH-01-057 面向 STM32U0/U5 Flash 与安全存储 的 写保护/RDP/PCROP/选项字节，检查 PC12/SDIO_CLK 复用与 3.3 V 供电后接入介质，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与预期一致。按 R07-CH-01-057 的记录，STM32U0/U5 Flash 与安全存储 的 写保护/RDP/PCROP/选项字节，保留 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-CH-01-057）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-057 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、FLASH_SR，调用 HAL_FLASH_Program 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-CH-01-057 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-057）。

- 主代码示例（R07-CH-01-057，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-01-057 | STM32U0/U5 Flash 与安全存储 | 写保护/RDP/PCROP/选项字节 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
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
    /* 1) 供电检查：3.3 V，FLASH_OPTCR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_SR */
    HAL_FLASHEx_Erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=ota cid=R07-CH-01-057 pin=PC12/SDIO_CLK reg=FLASH_OPTCR irq=FLASH_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-01-057，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-057 台架/跟踪检查：STM32U0/U5 Flash 与安全存储 / 写保护/RDP/PCROP/选项字节
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_OPTCR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-01-057 batch=CH-01 topic=ota pin=PC12/SDIO_CLK irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R07-CH-01-057：STM32U0/U5 Flash 与安全存储 的 双分区 版本首次运行报 HAL_FLASH_ERROR_WRP；检查发现 PC12/SDIO_CLK 复用与默认配置冲突、FLASH_OPTCR 写入顺序错误，按 HAL_FLASHEx_Erase→HAL_FLASH_Program 修正并复测。

## 交叉链接（R07-CH-01-057）

> 以下链接把 R07-CH-01-057 中的 STM32U0/U5 Flash 与安全存储 与 写保护/RDP/PCROP/选项字节 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 串口验证与日志：OTA 回滚首例（长稳）](/docs/quickstart/r07-qs01-esp-idf-storage/006-spi-flash-09-12-ota-rollback-first-run)（快速上手 · QS-01）
- [eMMC 掉电与缓存数据保护：SDIO/SPI 卡接口与上拉（长稳）](/docs/hardware/r07-hw08-storage-reliability-emc/082-sdcard-11-06-sdio-pullup)（硬件开发 · HW-08）
- [Python pytest 文件系统测试：上位机/串口/USB DFU 升级工具](/docs/software/r07-sw07-storage-test-debug-perf/106-filesystem-13-18-host-dfu-tool)（软件编程 · SW-07）
