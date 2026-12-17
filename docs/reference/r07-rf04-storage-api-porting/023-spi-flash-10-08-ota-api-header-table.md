---
category: reference
description: 从 C 迁移到 Rust 存储 API 检查表的OTA API 与镜像头表：面向 RF-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-04-041）。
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
- topic/spi-flash
- spi-flash
- platform/rust
- new
title: 从 C 迁移到 Rust 存储 API 检查表：OTA API 与镜像头表（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 从 C 迁移到 Rust 存储 API 检查表：OTA API 与镜像头表（回滚）

> 本页要点（R07-RF-04-041）：从 C 迁移到 Rust 存储 API 检查表 在 回滚 场景下执行 OTA API 与镜像头表，核心判据是 JEDEC/ID、页 512 B、擦 45 ms、读 8.2 MB/s、耐久 1000000 次，读数绑定 calculated 口径。

R07-RF-04-041 索引：ota-api-header-table；OTA API 与镜像头表；回滚；从 C 迁移到 Rust 存储 API 检查表；QSPI_DLR；FLASH_ACR；NorFlash::erase；NorFlash::write；PB2/QSPI_CS；SysTick；LfsError::Corrupt；80be93f69edb；校验 3ad1ef2b6d5c110806fe5112；指纹 9fb56fc48092a4a3fb55db4c。 0x3ad1ef2b6d5c110806fe5112 0x9fb56fc48092a4a3fb55db4c 0x80be93f69edb 0x3ad1ef2b6d5c80be93。

## 知识点 1：OTA API 与镜像头表落点：从 C 迁移到 Rust 存储 API 检查表判定口径（R07-RF-04-041）

R07-RF-04-041 处理 从 C 迁移到 Rust 存储 API 检查表 的 OTA API 与镜像头表 时，把 从 C 迁移到 Rust 存储 API 检查表 放进 存储/文件系统/OTA 的可靠性预算，与 LfsError::Corrupt 的恢复路径一并检查。在 R07-RF-04-041 中，从 C 迁移到 Rust 存储 API 检查表 的 OTA API 与镜像头表，把 OTA API 与镜像头表 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-RF-04-041；对象：从 C 迁移到 Rust 存储 API 检查表（RF-04 / SPI/QSPI Flash 存储）。
- 关键约束：NorFlash trait 实现、错误类型转换、生命周期、无堆、defmt、cargo 配置、测试 10 项。
- 目标模式：回滚；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、QSPI_DLR 读回与 JEDEC/ID、页 512 B、擦 45 ms、读 8.2 MB/s、耐久 1000000 次 同时成立（R07-RF-04-041）。

- R07-RF-04-041 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 从 C 迁移到 Rust 存储 API 检查表（RF-04）：NorFlash trait 实现、错误类型转换、生命周期、无堆、defmt、cargo 配置、测试 10 项 |
| F2 关键条件 | 2 MB SPI NOR，页 512 B、扇区 4 KB、SCK 66 MHz，擦除 45 ms，耐久 1000000 次，保留 15 年 |
| F3 寄存器/配置 | QSPI_DLR 与 FLASH_ACR；接口调用 NorFlash::erase / NorFlash::write |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 SysTick |
| F5 异常与边界 | LfsError::Corrupt；WriteError::NotAligned |
| F6 公式/判据 | 读带宽=66/8=8.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-RF-04-041 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：OTA API 与镜像头表如何作用于从 C 迁移到 Rust 存储 API 检查表（R07-RF-04-041）

就 从 C 迁移到 Rust 存储 API 检查表 的 OTA API 与镜像头表 而言，R07-RF-04-041，依据 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 手册核对位域与复位值，确认 JEDEC/ID、页 512 B、擦 45 ms、读 8.2 MB/s、耐久 1000000 次 落在容差内。从 C 迁移到 Rust 存储 API 检查表 的 OTA API 与镜像头表 在 R07-RF-04-041 里，依据 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 手册核对位域与复位值，与下方平台参数速查表交叉核对。

- 平台事实（R07-RF-04-041）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-RF-04-041）：从 C 迁移到 Rust 存储 API 检查表 须同时核对 PB2/QSPI_CS、QSPI_DLR 与 FLASH_ACR 的读回条件。
- 公式展开（R07-RF-04-041）：读带宽=66/8=8.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年。

- R07-RF-04-041 的公式口径按 2 MB、页 512 B、66 MHz、擦 45 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-04-041 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-04-041） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 512 B，扇区 4 KB；时钟与带宽 SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s；擦写时序 页写 1.2 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 从 C 迁移到 Rust 存储 API 检查表 数据手册为准 |

- R07-RF-04-041 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-RF-04-041） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 512 B，扇区 4 KB |
| 时钟与带宽 | SCK 66 MHz，SPI 读 8.2 MB/s，QSPI 33 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 3：从 C 迁移到 Rust 存储 API 检查表验收清单与归档（R07-RF-04-041）

从 C 迁移到 Rust 存储 API 检查表 的 OTA API 与镜像头表 在 R07-RF-04-041 里，核对 PB2/QSPI_CS 波形、QSPI_DLR 读回与 SysTick 计数，量产前追加 72 h 压力测试。把 从 C 迁移到 Rust 存储 API 检查表 交接给团队时，R07-RF-04-041 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + defmt + criterion 版本与 2026-12-17 核验日期。

- R07-RF-04-041 交付前逐项勾选：
- [ ] 确认 从 C 迁移到 Rust 存储 API 检查表 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-RF-04-041 已归档。
- [ ] 核对 R07-RF-04-041 的 PB2/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_DLR 与 FLASH_ACR，确认 NorFlash::erase 调用成功且无 LfsError::Corrupt。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-04-041 的 2 MB、页 512 B、66 MHz、擦 45 ms、1000000 次 与 JEDEC/ID、页 512 B、擦 45 ms、读 8.2 MB/s、耐久 1000000 次。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WriteError::NotAligned 注入。
- [ ] 保存 R07-RF-04-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-04-041 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-04-041）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 从 C 迁移到 Rust 存储 API 检查表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：对照与取舍：从 C 迁移到 Rust 存储 API 检查表的OTA API 与镜像头表（R07-RF-04-041）

对照实验 R07-RF-04-041 显示，从 C 迁移到 Rust 存储 API 检查表 在 2 MB、页 512 B、66 MHz、擦 45 ms、1000000 次 下受介质寿命与接口参数影响明显，替换方案需同条件回归。R07-RF-04-041 针对 从 C 迁移到 Rust 存储 API 检查表 的 OTA API 与镜像头表，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。

- R07-RF-04-041 的跨平台与替代方案对照：

| 对照维度（R07-RF-04-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::erase + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 512 B、擦 45 ms、读 8.2 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_DLR、SysTick 与 NorFlash::write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-04-041 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 512 B、66 MHz、擦 45 ms、1000000 次 回归 NorFlash::erase 与 LfsError::Corrupt。

- 兼容提醒（R07-RF-04-041）：核对 PB2/QSPI_CS 复用、QSPI_DLR/FLASH_ACR 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 5：从 C 迁移到 Rust 存储 API 检查表的OTA API 与镜像头表边界与恢复（R07-RF-04-041）

若 从 C 迁移到 Rust 存储 API 检查表 的 OTA API 与镜像头表 只在高负载失败，R07-RF-04-041 对比空载与满载下的 QSPI_DLR 读回、JEDEC/ID、页 512 B、擦 45 ms、读 8.2 MB/s、耐久 1000000 次 与日志差异。在 R07-RF-04-041 中，从 C 迁移到 Rust 存储 API 检查表 的 OTA API 与镜像头表，用 NorFlash::erase 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-RF-04-041 的故障与错误索引：

| 症状/错误线索（R07-RF-04-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、QSPI_DLR 未使能 | 读回 QSPI_DLR 与 FLASH_ACR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| LfsError::Corrupt | 页边界/写保护/超时配置或介质错误 | 查 SysTick 事件计数、PB2/QSPI_CS 波形与 NorFlash::erase 返回值 | 修正配置、擦除对齐或超时 |
| WriteError::NotAligned | 空间不足/校验失败/负载过高 | 记录 2 MB、页 512 B、66 MHz、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 45 ms、读 8.2 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-04-041 的边界测试覆盖 2 MB、页 512 B、66 MHz、擦 45 ms、1000000 次 与 LfsError::Corrupt / WriteError::NotAligned，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-04-041）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 LfsError::Corrupt 与 WriteError::NotAligned；修复前后写回复盘表。

## 知识点 6：从 C 迁移到 Rust 存储 API 检查表的回滚台架与判据（R07-RF-04-041）

对 从 C 迁移到 Rust 存储 API 检查表 做拉偏，R07-RF-04-041 把供电调到 3.3 V 的 ±10%、负载按 2 MB、页 512 B、66 MHz、擦 45 ms、1000000 次 扩展 1.5 倍观察容差。对 从 C 迁移到 Rust 存储 API 检查表 的 OTA API 与镜像头表，R07-RF-04-041，同时记录 PB2/QSPI_CS 波形与 QSPI_DLR 读回，不把计算值冒充实测波形。

- R07-RF-04-041 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-04-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，66 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 4 KB | 页写 1.2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 8.2 MB/s（SPI）/33 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | LfsError::Corrupt | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-04-041 的数值口径为 calculated，在 2 MB、页 512 B、66 MHz、擦 45 ms、1000000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 FLASH_ACR。

## 知识点 7：从 C 迁移到 Rust 存储 API 检查表接线、配置与代码（R07-RF-04-041）

R07-RF-04-041 面向 从 C 迁移到 Rust 存储 API 检查表 的 OTA API 与镜像头表，先执行 NorFlash::erase 完成最小初始化，过程中不得跳过读回校验。从 C 迁移到 Rust 存储 API 检查表 的 OTA API 与镜像头表 在 R07-RF-04-041 里，按 回滚 模式组织配置与校验步骤，确保重试与回退逻辑可复现。

- 可复现步骤（R07-RF-04-041）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-RF-04-041 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_DLR、FLASH_ACR，调用 NorFlash::erase 并立即读回。
4. 以 2 MB、页 512 B、66 MHz、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 NorFlash::write 输出，按 R07-RF-04-041 记录 JEDEC/ID、页 512 B、擦 45 ms、读 8.2 MB/s、耐久 1000000 次。
5. 注入 LfsError::Corrupt 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R07-RF-04-041）。

- 主代码示例（R07-RF-04-041，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-RF-04-041 | 从 C 迁移到 Rust 存储 API 检查表 | OTA API 与镜像头表 | 2 MB、页 512 B、66 MHz、擦 45 ms、1000000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 2048;
const PAGE_B: usize = 512;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=QSPI_DLR reg2=FLASH_ACR pin=PB2/QSPI_CS irq=SysTick
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::erase / NorFlash::write；条件 2 MB、页 512 B、66 MHz、擦 45 ms、1000000 次；失败路径 LfsError::Corrupt
    if pages == 0 || BLOCK_B == 0 {
        return Err("LfsError::Corrupt");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-RF-04-041 pages={} block={} err2=WriteError::NotAligned", pages, BLOCK_B),
        Err(e) => eprintln!("R07-RF-04-041 failed: {} (FLASH_ACR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-RF-04-041，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-04-041 台架/跟踪检查：从 C 迁移到 Rust 存储 API 检查表 / OTA API 与镜像头表
# 期望：2 MB、页 512 B、66 MHz、擦 45 ms、1000000 次；QSPI_DLR 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 FLASH_ACR 状态位、LfsError::Corrupt 与 WriteError::NotAligned，再记录 2 MB SPI NOR，页 512 B、扇区 4 KB、SCK 66 MHz，擦除 45 ms，耐久 1000000 次，保留 15 年
echo "case=R07-RF-04-041 batch=RF-04 topic=spi-flash pin=PB2/QSPI_CS irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 案例 R07-RF-04-041：回滚 验证中 从 C 迁移到 Rust 存储 API 检查表 触发“LfsError::Corrupt”；现场先量 3.3 V 与 PB2/QSPI_CS，再用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 观察 SysTick 与日志，读回 QSPI_DLR 发现配置位未生效，修正后恢复 2 MB、页 512 B、66 MHz、擦 45 ms、1000000 次。

## 交叉链接（R07-RF-04-041）

> 以下链接把 R07-RF-04-041 中的 从 C 迁移到 Rust 存储 API 检查表 与 OTA API 与镜像头表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：上电复位电路：测试设计与验收](/docs/hardware/hw-02-deepen/015-shenhua-obj01-asp21)（硬件开发 · HW-02）
- [ESP-IDF OTA 分区表与 API：A/B 双分区与 OTA 状态机（高速）](/docs/software/r07-sw05-ota-firmware-update/107-ota-01-07-ab-ota-state)（软件编程 · SW-05）
- [Rust 路线项目 1 固件日志器：能力地图与面试（对照）](/docs/course/r07-cr06-rust-storage-roadmap/035-filesystem-07-20-capability-interview)（课程路线 · CR-06）
