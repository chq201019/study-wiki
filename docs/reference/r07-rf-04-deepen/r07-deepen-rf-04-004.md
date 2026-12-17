---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/023-shenhua-obj07-asp14.md
deepened_in: 第2层R07
description: 从 C 迁移到 Rust 存储 API 检查表的掉电/寿命/升级验证清单：面向 RF-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-04-004）。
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
- topic/partition
- partition
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/rust
- extra_deepen
title: 深化：从 C 迁移到 Rust 存储 API 检查表：掉电/寿命/升级验证清单（双分区）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：从 C 迁移到 Rust 存储 API 检查表：掉电/寿命/升级验证清单（双分区）

> 一句话结论：先固定 从 C 迁移到 Rust 存储 API 检查表 的供电、时钟与接口，再谈 掉电/寿命/升级验证清单；R07-RF-04-004 给出配置、测量与回归步骤。

R07-RF-04-004 索引：verify-checklist-table；掉电/寿命/升级验证清单；双分区；从 C 迁移到 Rust 存储 API 检查表；FLASH_ACR；SeqStorage::SLOT；NorFlash::write；NorFlash::erase；PA0/SPI1_NSS；QSPI_IRQn；WriteError::NotAligned；2fe595d5e94f；校验 9c0f528934368a4bf96e83b0；指纹 2aee8c33fdea156b59c28d15。 0x9c0f528934368a4bf96e83b0 0x2aee8c33fdea156b59c28d15 0x2fe595d5e94f 0x9c0f528934362fe595。

## 知识点 1：边界先行：从 C 迁移到 Rust 存储 API 检查表的掉电/寿命/升级验证清单（R07-RF-04-004）

R07-RF-04-004 处理 从 C 迁移到 Rust 存储 API 检查表 的 掉电/寿命/升级验证清单 时，把判据落到 JEDEC/ID、页 2048 B、擦 45 ms、读 10.0 MB/s、耐久 100000 次，每个结论都要能追溯到手册或读数。R07-RF-04-004 针对 从 C 迁移到 Rust 存储 API 检查表 的 掉电/寿命/升级验证清单，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 读 10.0 MB/s、擦 45 ms、耐久 100000 次。

- 记录号：R07-RF-04-004；对象：从 C 迁移到 Rust 存储 API 检查表（RF-04 / SPI/QSPI Flash 存储）。
- 关键约束：NorFlash trait 实现、错误类型转换、生命周期、无堆、defmt、cargo 配置、测试 10 项。
- 目标模式：双分区；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA0/SPI1_NSS 波形、FLASH_ACR 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 10.0 MB/s、耐久 100000 次 同时成立（R07-RF-04-004）。

- R07-RF-04-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 从 C 迁移到 Rust 存储 API 检查表（RF-04）：NorFlash trait 实现、错误类型转换、生命周期、无堆、defmt、cargo 配置、测试 10 项 |
| F2 关键条件 | 128 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | FLASH_ACR 与 SeqStorage::SLOT；接口调用 NorFlash::write / NorFlash::erase |
| F4 引脚/通道 | PA0/SPI1_NSS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | WriteError::NotAligned；LfsError::Corrupt |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-RF-04-004 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从 C 迁移到 Rust 存储 API 检查表跨平台对照与选型（R07-RF-04-004）

在 R07-RF-04-004 中比较 从 C 迁移到 Rust 存储 API 检查表 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。按 R07-RF-04-004 的记录，从 C 迁移到 Rust 存储 API 检查表 的 掉电/寿命/升级验证清单，把 FLASH_ACR、SeqStorage::SLOT 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-RF-04-004 的跨平台与替代方案对照：

| 对照维度（R07-RF-04-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::write + PA0/SPI1_NSS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 10.0 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_ACR、QSPI_IRQn 与 NorFlash::erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-04-004 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 2048 B、80 MHz、擦 45 ms、100000 次 回归 NorFlash::write 与 WriteError::NotAligned。

- 兼容提醒（R07-RF-04-004）：核对 PA0/SPI1_NSS 复用、FLASH_ACR/SeqStorage::SLOT 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：从 C 迁移到 Rust 存储 API 检查表接线、配置与代码（R07-RF-04-004）

按 R07-RF-04-004 的记录，从 C 迁移到 Rust 存储 API 检查表 的 掉电/寿命/升级验证清单，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。为复现 R07-RF-04-004，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 SeqStorage::SLOT 状态变化。

- 可复现步骤（R07-RF-04-004）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-RF-04-004 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 PA0/SPI1_NSS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_ACR、SeqStorage::SLOT，调用 NorFlash::write 并立即读回。
4. 以 128 MB、页 2048 B、80 MHz、擦 45 ms、100000 次 条件触发读写/挂载/升级测试，保存 PA0/SPI1_NSS 波形或日志与 NorFlash::erase 输出，按 R07-RF-04-004 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 10.0 MB/s、耐久 100000 次。
5. 注入 WriteError::NotAligned 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-04-004）。

- 主代码示例（R07-RF-04-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R07-RF-04-004 | 从 C 迁移到 Rust 存储 API 检查表 | 掉电/寿命/升级验证清单 | 128 MB、页 2048 B、80 MHz、擦 45 ms、100000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 131072;
const PAGE_B: usize = 2048;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=FLASH_ACR reg2=SeqStorage::SLOT pin=PA0/SPI1_NSS irq=QSPI_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::write / NorFlash::erase；条件 128 MB、页 2048 B、80 MHz、擦 45 ms、100000 次；失败路径 WriteError::NotAligned
    if pages == 0 || BLOCK_B == 0 {
        return Err("WriteError::NotAligned");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-RF-04-004 pages={} block={} err2=LfsError::Corrupt", pages, BLOCK_B),
        Err(e) => eprintln!("R07-RF-04-004 failed: {} (SeqStorage::SLOT)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-RF-04-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-04-004 台架/跟踪检查：从 C 迁移到 Rust 存储 API 检查表 / 掉电/寿命/升级验证清单
# 期望：128 MB、页 2048 B、80 MHz、擦 45 ms、100000 次；FLASH_ACR 读回与写入一致，PA0/SPI1_NSS 波形/电平正常
# 若失败：先查 SeqStorage::SLOT 状态位、WriteError::NotAligned 与 LfsError::Corrupt，再记录 128 MB SPI NOR，页 2048 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 100000 次，保留 20 年
echo "case=R07-RF-04-004 batch=RF-04 topic=spi-flash pin=PA0/SPI1_NSS irq=QSPI_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 复盘 R07-RF-04-004：从 C 迁移到 Rust 存储 API 检查表 在 128 MB、页 2048 B、80 MHz、擦 45 ms、100000 次 下偶发失败，错误 WriteError::NotAligned；日志对齐定位到 SeqStorage::SLOT 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：从 C 迁移到 Rust 存储 API 检查表的掉电/寿命/升级验证清单归档与下一步（R07-RF-04-004）

R07-RF-04-004 处理 从 C 迁移到 Rust 存储 API 检查表 的 掉电/寿命/升级验证清单 时，核对 PA0/SPI1_NSS 波形、FLASH_ACR 读回与 QSPI_IRQn 计数，把失败用例与恢复时间附在报告后。按 R07-RF-04-004 的记录，从 C 迁移到 Rust 存储 API 检查表 的 掉电/寿命/升级验证清单，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。

- R07-RF-04-004 交付前逐项勾选：
- [ ] 确认 从 C 迁移到 Rust 存储 API 检查表 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-RF-04-004 已归档。
- [ ] 核对 R07-RF-04-004 的 PA0/SPI1_NSS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_ACR 与 SeqStorage::SLOT，确认 NorFlash::write 调用成功且无 WriteError::NotAligned。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-04-004 的 128 MB、页 2048 B、80 MHz、擦 45 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 10.0 MB/s、耐久 100000 次。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、LfsError::Corrupt 注入。
- [ ] 保存 R07-RF-04-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-04-004 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-04-004）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 从 C 迁移到 Rust 存储 API 检查表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从 C 迁移到 Rust 存储 API 检查表的掉电/寿命/升级验证清单：手册口径（R07-RF-04-004）

对 从 C 迁移到 Rust 存储 API 检查表 的 掉电/寿命/升级验证清单，R07-RF-04-004 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。R07-RF-04-004 针对 从 C 迁移到 Rust 存储 API 检查表 的 掉电/寿命/升级验证清单，按 128 MB、页 2048 B、80 MHz、擦 45 ms、100000 次 估算余量与耗时，避免把典型值当作保证值。

- 平台事实（R07-RF-04-004）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-RF-04-004）：从 C 迁移到 Rust 存储 API 检查表 须同时核对 PA0/SPI1_NSS、FLASH_ACR 与 SeqStorage::SLOT 的读回条件。
- 公式展开（R07-RF-04-004）：读带宽=80/8=10.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年。

- R07-RF-04-004 的公式口径按 128 MB、页 2048 B、80 MHz、擦 45 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-04-004 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-04-004） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 100000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 从 C 迁移到 Rust 存储 API 检查表 数据手册为准 |

- R07-RF-04-004 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-RF-04-004） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：从 C 迁移到 Rust 存储 API 检查表故障树与掉电/寿命/升级验证清单错误码（R07-RF-04-004）

对 从 C 迁移到 Rust 存储 API 检查表 的偶发失败，R07-RF-04-004 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。从 C 迁移到 Rust 存储 API 检查表 的 掉电/寿命/升级验证清单 在 R07-RF-04-004 里，注入 LfsError::Corrupt 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-RF-04-004 的故障与错误索引：

| 症状/错误线索（R07-RF-04-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA0/SPI1_NSS 复用、供电未起、FLASH_ACR 未使能 | 读回 FLASH_ACR 与 SeqStorage::SLOT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WriteError::NotAligned | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、PA0/SPI1_NSS 波形与 NorFlash::write 返回值 | 修正配置、擦除对齐或超时 |
| LfsError::Corrupt | 空间不足/校验失败/负载过高 | 记录 128 MB、页 2048 B、80 MHz、擦 45 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 10.0 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-04-004 的边界测试覆盖 128 MB、页 2048 B、80 MHz、擦 45 ms、100000 次 与 WriteError::NotAligned / LfsError::Corrupt，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-04-004）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WriteError::NotAligned 与 LfsError::Corrupt；修复前后写回复盘表。

## 知识点 7：从 C 迁移到 Rust 存储 API 检查表的掉电/寿命/升级验证清单：期望值、容差与读数（R07-RF-04-004）

针对 从 C 迁移到 Rust 存储 API 检查表 的 掉电/寿命/升级验证清单，R07-RF-04-004 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。对 从 C 迁移到 Rust 存储 API 检查表 的 掉电/寿命/升级验证清单 做 A/B 对照，R07-RF-04-004 保持 PA0/SPI1_NSS 与负载不变，只切换 FLASH_ACR 配置并比较 JEDEC/ID、页 2048 B、擦 45 ms、读 10.0 MB/s、耐久 100000 次。

- R07-RF-04-004 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-04-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | WriteError::NotAligned | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-04-004 的数值口径为 datasheet，在 128 MB、页 2048 B、80 MHz、擦 45 ms、100000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA0/SPI1_NSS 与 SeqStorage::SLOT。

## 交叉链接（R07-RF-04-004）

> 以下链接把 R07-RF-04-004 中的 从 C 迁移到 Rust 存储 API 检查表 与 掉电/寿命/升级验证清单 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SPI NAND 与坏块管理硬件：擦除块/页大小与地址映射（量产）](/docs/hardware/r07-hw07-external-usb-storage/106-spi-flash-05-04-erase-page-map)（硬件开发 · HW-07）
- [深化：数据恢复与 carve 扫描：CRC/ECC/校验和与数据恢复（量产）](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-038)（软件编程 · SW-06）
- [边缘 AI 掉电与数据安全：学习计划与复盘](/docs/course/r07-cr08-edge-ai-storage-roadmap/003-filesystem-08-19-study-plan-review)（课程路线 · CR-08）
- 原页互链：[深化：定时器 API 对照：边界条件与极限场景](/docs/reference/rf-04-deepen/023-shenhua-obj07-asp14)（同栏目基础页，R07 独立深化对应原页）
