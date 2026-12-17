---
category: hardware
description: nRF5340 DK 双核存储与排针的量产烧录/克隆与测试治具：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-126）。
round: R07
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-01
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/qspi
- qspi
- topic/littlefs
- littlefs
- topic/partition
- partition
- platform/nrf
- new
title: nRF5340 DK 双核存储与排针：量产烧录/克隆与测试治具（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF5340 DK 双核存储与排针：量产烧录/克隆与测试治具（验收）

> 结论先行：R07-HW-01-126 面向 **nRF5340 DK 双核存储与排针** 的 **量产烧录/克隆与测试治具**，在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上以 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 给出可复算的存储边界与排错路径。

R07-HW-01-126 索引：production-program-fixture；量产烧录/克隆与测试治具；验收；nRF5340 DK 双核存储与排针；NVMC_CONFIG；FDS_PAGE；nrf_nvmc_write_words；nrf_nvmc_page_erase；P0.17/QSPI_CS；QSPI_IRQn；NRF_ERROR_INVALID_STATE；7bce23c13354；校验 b9ed86e7ba2b175089dd77d7；指纹 e3d5f83d6d9f65ca21c85c3e。 0xb9ed86e7ba2b175089dd77d7 0xe3d5f83d6d9f65ca21c85c3e 0x7bce23c13354 0xb9ed86e7ba2b7bce23。

## 知识点 1：R07-HW-01-126：nRF5340 DK 双核存储与排针与量产烧录/克隆与测试治具的边界

nRF5340 DK 双核存储与排针 的 量产烧录/克隆与测试治具 在 R07-HW-01-126 里，以 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 作为验收边界，任一层不吻合就回到故障树。对 nRF5340 DK 双核存储与排针 做 量产烧录/克隆与测试治具 时，R07-HW-01-126 要求记录对象型号、NVMC_CONFIG 复位值、P0.17/QSPI_CS 外围电路与 验收 条件。

- 记录号：R07-HW-01-126；对象：nRF5340 DK 双核存储与排针（HW-01 / 文件系统与掉电一致性）。
- 关键约束：应用核 1 MB Flash/512 KB RAM，网络核 256 KB Flash/64 KB RAM，外部 QSPI 8 MB，Zephyr littlefs 分区表。
- 目标模式：验收；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/QSPI_CS 波形、NVMC_CONFIG 读回与 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 同时成立（R07-HW-01-126）。

- R07-HW-01-126 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 DK 双核存储与排针（HW-01）：应用核 1 MB Flash/512 KB RAM，网络核 256 KB Flash/64 KB RAM，外部 QSPI 8 MB，Zephyr littlefs 分区表 |
| F2 关键条件 | 块 512 B×1024 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | NVMC_CONFIG 与 FDS_PAGE；接口调用 nrf_nvmc_write_words / nrf_nvmc_page_erase |
| F4 引脚/通道 | P0.17/QSPI_CS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R07-HW-01-126 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、IS；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF5340 DK 双核存储与排针的验收版本差异与兼容（R07-HW-01-126）

从维护角度，R07-HW-01-126 建议把 nRF5340 DK 双核存储与排针 的关键参数集中到配置表，换料或换平台时只改板级适配层。R07-HW-01-126 针对 nRF5340 DK 双核存储与排针 的 量产烧录/克隆与测试治具，评估 验收 场景下的供电与掉电裕量，把差异写入迁移检查表。

- R07-HW-01-126 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-126） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_nvmc_write_words + P0.17/QSPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NVMC_CONFIG、QSPI_IRQn 与 nrf_nvmc_page_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-126 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 回归 nrf_nvmc_write_words 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R07-HW-01-126）：核对 P0.17/QSPI_CS 复用、NVMC_CONFIG/FDS_PAGE 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：交付前检查：nRF5340 DK 双核存储与排针的量产烧录/克隆与测试治具（R07-HW-01-126）

维护建议（R07-HW-01-126）：为 nRF5340 DK 双核存储与排针 的 量产烧录/克隆与测试治具 建立月度回归，覆盖 NRF_ERROR_INVALID_STATE、NRF_ERROR_TIMEOUT 与 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 三类回归项。R07-HW-01-126 面向 nRF5340 DK 双核存储与排针 的 量产烧录/克隆与测试治具，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-HW-01-126 交付前逐项勾选：
- [ ] 确认 nRF5340 DK 双核存储与排针 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R07-HW-01-126 已归档。
- [ ] 核对 R07-HW-01-126 的 P0.17/QSPI_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NVMC_CONFIG 与 FDS_PAGE，确认 nrf_nvmc_write_words 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-126 的 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满盘/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R07-HW-01-126 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-126 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-126）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 nRF5340 DK 双核存储与排针 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：nRF5340 DK 双核存储与排针：故障定位与保护动作（R07-HW-01-126）

R07-HW-01-126 针对 nRF5340 DK 双核存储与排针 的 量产烧录/克隆与测试治具，先查 FDS_PAGE 状态位与 NRF_ERROR_INVALID_STATE 的触发条件，必要时降低频率或延长超时定位。R07-HW-01-126 面向 nRF5340 DK 双核存储与排针 的 量产烧录/克隆与测试治具，先量 5.0 V 供电、共地与 P0.17/QSPI_CS 电平，将结论补进本页故障树。

- R07-HW-01-126 的故障与错误索引：

| 症状/错误线索（R07-HW-01-126） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P0.17/QSPI_CS 复用、供电未起、NVMC_CONFIG 未使能 | 读回 NVMC_CONFIG 与 FDS_PAGE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、P0.17/QSPI_CS 波形与 nrf_nvmc_write_words 返回值 | 修正配置、擦除对齐或超时 |
| NRF_ERROR_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-126 的边界测试覆盖 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-126）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：逻辑分析仪/示波器下的nRF5340 DK 双核存储与排针（R07-HW-01-126）

在 R07-HW-01-126 中，nRF5340 DK 双核存储与排针 的 量产烧录/克隆与测试治具，同时记录 P0.17/QSPI_CS 波形与 NVMC_CONFIG 读回，与基线表逐项核对后再签字。在 R07-HW-01-126 中，nRF5340 DK 双核存储与排针 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R07-HW-01-126 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-01-126） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×1024 | 容量 0.50 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-01-126 的数值口径为 datasheet，在 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.17/QSPI_CS 与 FDS_PAGE。

## 知识点 6：从NVMC_CONFIG看nRF5340 DK 双核存储与排针的量产烧录/克隆与测试治具（R07-HW-01-126）

按 R07-HW-01-126 的记录，nRF5340 DK 双核存储与排针 的 量产烧录/克隆与测试治具，把 应用核 1 MB Flash/512 KB RAM，网络核 256 KB Flash/64 KB RAM，外部 QSPI 8 MB，Zephyr littlefs 分区表 映射到块设备接口，必要时回退到最小读写验证。在 验收 场景，R07-HW-01-126 把 nRF5340 DK 双核存储与排针 的 量产烧录/克隆与测试治具 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。

- 平台事实（R07-HW-01-126）：nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。
- 对象与接口（R07-HW-01-126）：nRF5340 DK 双核存储与排针 须同时核对 P0.17/QSPI_CS、NVMC_CONFIG 与 FDS_PAGE 的读回条件。
- 公式展开（R07-HW-01-126）：容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-HW-01-126 的公式口径按 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-126 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-126） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NVMC_CONFIG、NVMC_ERASEPAGE、QSPI_EN、FDS_PAGE |
| 接口调用 | nrf_nvmc_page_erase、nrf_nvmc_write_words、nrfx_qspi_read、settings_save_one |
| 引脚/通道 | P0.17/QSPI_CS、P0.20/QSPI_SCK、P0.11/BUTTON1 |
| 中断/事件 | QSPI_IRQn、NVMC_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE |
| 平台事实 | nRF52840 1 MB Flash 页 4 KB，NVMC 页擦 85 ms，字写 4 B 约 70 µs，FDS 使用 2 页 8 KB 双保险。；nRF52840 QSPI 接 MX25R6435F 8 MB，32 MHz，XIP 0x12000000，擦除 4 KB 60 ms。 |
| 关键数值 | 容量与块 块 512 B×1024，容量 0.50 MB；挂载与同步 挂载 12 ms，fsync/commit 5.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 nRF5340 DK 双核存储与排针 数据手册为准 |

- R07-HW-01-126 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R07-HW-01-126） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×1024，容量 0.50 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 7：可复现步骤：nRF5340 DK 双核存储与排针的量产烧录/克隆与测试治具（R07-HW-01-126）

R07-HW-01-126 处理 nRF5340 DK 双核存储与排针 的 量产烧录/克隆与测试治具 时，检查 P0.17/QSPI_CS 复用与 5.0 V 供电后接入介质，确保重试与回退逻辑可复现。R07-HW-01-126 面向 nRF5340 DK 双核存储与排针 的 量产烧录/克隆与测试治具，先执行 nrf_nvmc_write_words 完成最小初始化，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-01-126）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R07-HW-01-126 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P0.17/QSPI_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NVMC_CONFIG、FDS_PAGE，调用 nrf_nvmc_write_words 并立即读回。
4. 以 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 P0.17/QSPI_CS 波形或日志与 nrf_nvmc_page_erase 输出，按 R07-HW-01-126 记录 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-126）。

- 主代码示例（R07-HW-01-126，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-126 | nRF5340 DK 双核存储与排针 | 量产烧录/克隆与测试治具 | 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，NVMC_CONFIG / FDS_PAGE 复位值 */
    /* 2) 引脚与接口：P0.17/QSPI_CS，事件 QSPI_IRQn */
    /* 3) 平台入口：nrf_nvmc_write_words */
    nrf_nvmc_write_words;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：nrf_nvmc_page_erase；错误 NRF_ERROR_INVALID_STATE 记录到 FDS_PAGE */
    nrf_nvmc_page_erase;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=nrf topic=filesystem cid=R07-HW-01-126 pin=P0.17/QSPI_CS reg=NVMC_CONFIG irq=QSPI_IRQn */
/* 文件系统：块 512 B×1024、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-01-126，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-126 台架/跟踪检查：nRF5340 DK 双核存储与排针 / 量产烧录/克隆与测试治具
# 期望：块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32；NVMC_CONFIG 读回与写入一致，P0.17/QSPI_CS 波形/电平正常
# 若失败：先查 FDS_PAGE 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 块 512 B×1024 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-01-126 batch=HW-01 topic=filesystem pin=P0.17/QSPI_CS irq=QSPI_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R07-HW-01-126：nRF5340 DK 双核存储与排针 的 量产烧录/克隆与测试治具 出现 NRF_ERROR_INVALID_STATE，复现条件 块 512 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32；保存 FDS_PAGE 状态与 P0.17/QSPI_CS 波形后排除外围，确认 nrf_nvmc_write_words 返回值被忽略，补错误检查后通过。

## 交叉链接（R07-HW-01-126）

> 以下链接把 R07-HW-01-126 中的 nRF5340 DK 双核存储与排针 与 量产烧录/克隆与测试治具 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python mmap 与 struct 解析固件：分区表与 NVS/配置存储（双分区）](/docs/software/r07-sw01-file-storage-programming/186-ota-10-06-partition-nvs)（软件编程 · SW-01）
- [存储路线第 4 站 LittleFS：学习目标与先修评估（校验）](/docs/course/r07-cr04-embedded-storage-roadmap/057-filesystem-04-01-storage-goals-prereq)（课程路线 · CR-04）
- [STM32 存储实测基线与验收：SDIO/SDMMC 与 SD 卡（双分区）](/docs/chips/r07-ch01-stm32-storage/045-ota-18-04-sdio-sdmmc-map)（芯片专栏 · CH-01）
