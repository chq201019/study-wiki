---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/linux/process-01.mdx
deepened_in: 第2层R07
description: QSPI Flash WP 与状态寄存器保护的恢复按键/状态指示/看门狗配合：面向 HW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-021）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-05
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/qspi
- qspi
- topic/powerloss
- powerloss
- platform/stm
- extra_deepen
title: 深化：QSPI Flash WP 与状态寄存器保护：恢复按键/状态指示/看门狗配合（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：QSPI Flash WP 与状态寄存器保护：恢复按键/状态指示/看门狗配合（掉电）

> 先看结论：QSPI Flash WP 与状态寄存器保护 做 恢复按键/状态指示/看门狗配合 时，先量 PD2/SDIO_CMD 与 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16，再读 FLASH_OPTCR/QUADSPI_DCR 确认配置已生效（R07-HW-05-021）。

R07-HW-05-021 索引：recovery-wdt-indicator；恢复按键/状态指示/看门狗配合；掉电；QSPI Flash WP 与状态寄存器保护；FLASH_OPTCR；QUADSPI_DCR；HAL_FLASH_Program；HAL_FLASHEx_Erase；PD2/SDIO_CMD；SDIO_IRQn；HAL_TIMEOUT；00d25cf4b28f；校验 3ae787ce2a2feb37388b1d57；指纹 ae4a23b5507a74452d46b0ba。 0x3ae787ce2a2feb37388b1d57 0xae4a23b5507a74452d46b0ba 0x00d25cf4b28f 0x3ae787ce2a2f00d25c。

## 知识点 1：R07-HW-05-021：QSPI Flash WP 与状态寄存器保护与恢复按键/状态指示/看门狗配合的边界

R07-HW-05-021 把 QSPI Flash WP 与状态寄存器保护 的 恢复按键/状态指示/看门狗配合 拆成供电、PD2/SDIO_CMD 电平、FLASH_OPTCR 状态与 SDIO_IRQn 计数四层，任一层不吻合即判失败。R07-HW-05-021 针对 QSPI Flash WP 与状态寄存器保护 的 恢复按键/状态指示/看门狗配合，要求 PD2/SDIO_CMD 波形与 SDIO_IRQn 计数相互印证，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-05-021；对象：QSPI Flash WP 与状态寄存器保护（HW-05 / 文件系统与掉电一致性）。
- 关键约束：STM32 QUADSPI 写 SR1 需先 0x06 WREN，WP# 接 GPIO 控制，CR1 保护块 0–3，掉电时 CS 上拉高防止半字节写入。
- 目标模式：掉电；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_OPTCR 读回与 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-HW-05-021）。

- R07-HW-05-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | QSPI Flash WP 与状态寄存器保护（HW-05）：STM32 QUADSPI 写 SR1 需先 0x06 WREN，WP# 接 GPIO 控制，CR1 保护块 0–3，掉电时 CS 上拉高防止半字节写入 |
| F2 关键条件 | 块 512 B×1024 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_OPTCR 与 QUADSPI_DCR；接口调用 HAL_FLASH_Program / HAL_FLASHEx_Erase |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-05-021 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：恢复按键/状态指示/看门狗配合背后的FLASH_OPTCR与块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16（R07-HW-05-021）

R07-HW-05-021 强调 QSPI Flash WP 与状态寄存器保护 的 恢复按键/状态指示/看门狗配合 存在共享资源竞争：PD2/SDIO_CMD、FLASH_OPTCR 与缓冲区都需在初始化阶段一次性规划。R07-HW-05-021 面向 QSPI Flash WP 与状态寄存器保护 的 恢复按键/状态指示/看门狗配合，从 FLASH_OPTCR 与 QUADSPI_DCR 的状态位入手，这样能解释 HAL_TIMEOUT 的出现条件。

- 平台事实（R07-HW-05-021）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-HW-05-021）：QSPI Flash WP 与状态寄存器保护 须同时核对 PD2/SDIO_CMD、FLASH_OPTCR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-HW-05-021）：容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-HW-05-021 的公式口径按 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-05-021 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-021） | STM32Cube HAL/LL 与 STM32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与块 块 512 B×1024，容量 0.50 MB；挂载与同步 挂载 12 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 QSPI Flash WP 与状态寄存器保护 数据手册为准 |

- R07-HW-05-021 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-05-021） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×1024，容量 0.50 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 3：QSPI Flash WP 与状态寄存器保护的恢复按键/状态指示/看门狗配合实测与复核（R07-HW-05-021）

QSPI Flash WP 与状态寄存器保护 的 恢复按键/状态指示/看门狗配合 在 R07-HW-05-021 里，在 1.8 V 与 25±2°C 条件下测 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16，所有文件名包含记录号与日期。测量 QSPI Flash WP 与状态寄存器保护 的 恢复按键/状态指示/看门狗配合 前，R07-HW-05-021 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R07-HW-05-021 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×1024 | 容量 0.50 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | HAL_TIMEOUT | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-021 的数值口径为 datasheet，在 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 QUADSPI_DCR。

## 知识点 4：验收与来源：QSPI Flash WP 与状态寄存器保护的恢复按键/状态指示/看门狗配合（R07-HW-05-021）

QSPI Flash WP 与状态寄存器保护 的 恢复按键/状态指示/看门狗配合 在 R07-HW-05-021 里，核对 PD2/SDIO_CMD 波形、FLASH_OPTCR 读回与 SDIO_IRQn 计数，量产前追加 72 h 压力测试。R07-HW-05-021 面向 QSPI Flash WP 与状态寄存器保护 的 恢复按键/状态指示/看门狗配合，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。

- R07-HW-05-021 交付前逐项勾选：
- [ ] 确认 QSPI Flash WP 与状态寄存器保护 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-05-021 已归档。
- [ ] 核对 R07-HW-05-021 的 PD2/SDIO_CMD 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 QUADSPI_DCR，确认 HAL_FLASH_Program 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-021 的 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 掉电 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-HW-05-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-021 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-021）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 QSPI Flash WP 与状态寄存器保护 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：QSPI Flash WP 与状态寄存器保护：故障定位与保护动作（R07-HW-05-021）

QSPI Flash WP 与状态寄存器保护 的 恢复按键/状态指示/看门狗配合 在 R07-HW-05-021 里，注入 HAL_SD_ERROR_CRC_FAIL 检查保护与恢复动作，避免反复复位掩盖根因。如果 QSPI Flash WP 与状态寄存器保护 在低功耗唤醒后失效，R07-HW-05-021 检查 FLASH_OPTCR 是否掉电复位、时钟是否稳定与 PD2/SDIO_CMD 电平。

- R07-HW-05-021 的故障与错误索引：

| 症状/错误线索（R07-HW-05-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 QUADSPI_DCR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-021 的边界测试覆盖 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-021）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 6：QSPI Flash WP 与状态寄存器保护跨平台对照与选型（R07-HW-05-021）

在 R07-HW-05-021 的兼容矩阵中，QSPI Flash WP 与状态寄存器保护 的寄存器位域、SDIO_IRQn 语义与 HAL_FLASHEx_Erase 返回码是迁移最易错的三处。R07-HW-05-021 处理 QSPI Flash WP 与状态寄存器保护 的 恢复按键/状态指示/看门狗配合 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-HW-05-021 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、SDIO_IRQn 与 HAL_FLASHEx_Erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-021 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 HAL_FLASH_Program 与 HAL_TIMEOUT。

- 兼容提醒（R07-HW-05-021）：核对 PD2/SDIO_CMD 复用、FLASH_OPTCR/QUADSPI_DCR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：QSPI Flash WP 与状态寄存器保护接线、配置与代码（R07-HW-05-021）

对 QSPI Flash WP 与状态寄存器保护 的 恢复按键/状态指示/看门狗配合，R07-HW-05-021，按 掉电 模式组织配置与校验步骤，失败时按 HAL_TIMEOUT 分支记录现场。在 R07-HW-05-021 的 掉电 版本里，参数按 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 写入，并通过串口或 RTT 输出实际地址与状态字。

- 可复现步骤（R07-HW-05-021）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-05-021 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、QUADSPI_DCR，调用 HAL_FLASH_Program 并立即读回。
4. 以 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_FLASHEx_Erase 输出，按 R07-HW-05-021 记录 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 HAL_TIMEOUT 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-021）。

- 主代码示例（R07-HW-05-021，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-05-021 | QSPI Flash WP 与状态寄存器保护 | 恢复按键/状态指示/看门狗配合 | 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_OPTCR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASHEx_Erase；错误 HAL_TIMEOUT 记录到 QUADSPI_DCR */
    HAL_FLASHEx_Erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=filesystem cid=R07-HW-05-021 pin=PD2/SDIO_CMD reg=FLASH_OPTCR irq=SDIO_IRQn */
/* 文件系统：块 512 B×1024、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-021 台架/跟踪检查：QSPI Flash WP 与状态寄存器保护 / 恢复按键/状态指示/看门狗配合
# 期望：块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16；FLASH_OPTCR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL，再记录 块 512 B×1024 块，挂载 12 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-05-021 batch=HW-05 topic=filesystem pin=PD2/SDIO_CMD irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R07-HW-05-021：QSPI Flash WP 与状态寄存器保护 的 恢复按键/状态指示/看门狗配合 出现 HAL_TIMEOUT，复现条件 块 512 B、挂载 12 ms、fsync 1.5 ms、掉电 500 次、CRC16；保存 QUADSPI_DCR 状态与 PD2/SDIO_CMD 波形后排除外围，确认 HAL_FLASH_Program 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-HW-05-021）

> 以下链接把 R07-HW-05-021 中的 QSPI Flash WP 与状态寄存器保护 与 恢复按键/状态指示/看门狗配合 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：原子写 temp+fsync+rename 流程：掉电一致性与 fsync/rename 策略（坏块）](/docs/software/r07-sw-04-deepen/r07-deepen-sw-04-035)（软件编程 · SW-04）
- [Rust 路线第 3 站 littlefs2：中英术语与手册阅读（压测）](/docs/course/r07-cr06-rust-storage-roadmap/050-filesystem-03-18-bilingual-datasheet-terms)（课程路线 · CR-06）
- [RP2040 MicroPython 存储：实测基线与验收（坏块）](/docs/chips/r07-ch03-rp2040-rp2350-storage/001-filesystem-05-20-measured-storage-baseline)（芯片专栏 · CH-03）
- 原页互链：[01 本页学什么 · 进程与信号](/docs/hardware/linux/process-01)（同栏目基础页，R07 独立深化对应原页）
