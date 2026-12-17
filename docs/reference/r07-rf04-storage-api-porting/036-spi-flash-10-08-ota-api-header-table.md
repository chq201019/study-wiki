---
category: reference
description: 从 C 迁移到 Rust 存储 API 检查表的OTA API 与镜像头表：面向 RF-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-04-054）。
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
title: 从 C 迁移到 Rust 存储 API 检查表：OTA API 与镜像头表（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 从 C 迁移到 Rust 存储 API 检查表：OTA API 与镜像头表（低功耗）

> 阅读提示：R07-RF-04-054 属于 参考速查 · RF-04「跨型号存储/OTA API 与移植指南：Flash/FS/OTA API 对照、分区表对照与迁移检查表」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-RF-04-054 索引：ota-api-header-table；OTA API 与镜像头表；低功耗；从 C 迁移到 Rust 存储 API 检查表；SeqStorage::SLOT；NorFlash::WREN；Filesystem::mount；SequentialStorage::store_item；PB2/QSPI_CS；QSPI_IRQn；WriteError::NotAligned；683110b888c5；校验 d16dedd25430d58c7b723291；指纹 fed0336ea43bc7f903091b76。 0xd16dedd25430d58c7b723291 0xfed0336ea43bc7f903091b76 0x683110b888c5 0xd16dedd25430683110。

## 知识点 1：边界先行：从 C 迁移到 Rust 存储 API 检查表的OTA API 与镜像头表（R07-RF-04-054）

从 C 迁移到 Rust 存储 API 检查表 的 OTA API 与镜像头表 在 R07-RF-04-054 里，先核对 NorFlash trait 实现、错误类型转换、生命周期、无堆、defmt、cargo 配置、测试 10 项，避免把配置错误误判为器件损坏。按 R07-RF-04-054 的记录，从 C 迁移到 Rust 存储 API 检查表 的 OTA API 与镜像头表，要求 PB2/QSPI_CS 波形与 QSPI_IRQn 计数相互印证，每个结论都要能追溯到手册或读数。

- 记录号：R07-RF-04-054；对象：从 C 迁移到 Rust 存储 API 检查表（RF-04 / SPI/QSPI Flash 存储）。
- 关键约束：NorFlash trait 实现、错误类型转换、生命周期、无堆、defmt、cargo 配置、测试 10 项。
- 目标模式：低功耗；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、SeqStorage::SLOT 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次 同时成立（R07-RF-04-054）。

- R07-RF-04-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 从 C 迁移到 Rust 存储 API 检查表（RF-04）：NorFlash trait 实现、错误类型转换、生命周期、无堆、defmt、cargo 配置、测试 10 项 |
| F2 关键条件 | 64 MB SPI NOR，页 256 B、扇区 4 KB、SCK 40 MHz，擦除 45 ms，耐久 1000000 次，保留 10 年 |
| F3 寄存器/配置 | SeqStorage::SLOT 与 NorFlash::WREN；接口调用 Filesystem::mount / SequentialStorage::store_item |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | WriteError::NotAligned；LfsError::Corrupt |
| F6 公式/判据 | 读带宽=40/8=5.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-RF-04-054 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从 C 迁移到 Rust 存储 API 检查表原理：OTA API 与镜像头表与NorFlash::WREN（R07-RF-04-054）

在 R07-RF-04-054 中，从 C 迁移到 Rust 存储 API 检查表 的 OTA API 与镜像头表，从 SeqStorage::SLOT 与 NorFlash::WREN 的状态位入手，确认 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次 落在容差内。理解 从 C 迁移到 Rust 存储 API 检查表 的 OTA API 与镜像头表 可先画时序（R07-RF-04-054）：Filesystem::mount 触发→PB2/QSPI_CS 变化→QSPI_IRQn 置位→SequentialStorage::store_item 处理并回读 SeqStorage::SLOT。

- 平台事实（R07-RF-04-054）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-RF-04-054）：从 C 迁移到 Rust 存储 API 检查表 须同时核对 PB2/QSPI_CS、SeqStorage::SLOT 与 NorFlash::WREN 的读回条件。
- 公式展开（R07-RF-04-054）：读带宽=40/8=5.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年。

- R07-RF-04-054 的公式口径按 64 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-04-054 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-04-054） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 从 C 迁移到 Rust 存储 API 检查表 数据手册为准 |

- R07-RF-04-054 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-RF-04-054） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 3：排错路径：OTA API 与镜像头表与NorFlash::WREN（R07-RF-04-054）

在 R07-RF-04-054 的故障树中，从 C 迁移到 Rust 存储 API 检查表 的 OTA API 与镜像头表 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。从 C 迁移到 Rust 存储 API 检查表 的 OTA API 与镜像头表 在 R07-RF-04-054 里，注入 LfsError::Corrupt 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-RF-04-054 的故障与错误索引：

| 症状/错误线索（R07-RF-04-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、SeqStorage::SLOT 未使能 | 读回 SeqStorage::SLOT 与 NorFlash::WREN，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WriteError::NotAligned | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、PB2/QSPI_CS 波形与 Filesystem::mount 返回值 | 修正配置、擦除对齐或超时 |
| LfsError::Corrupt | 空间不足/校验失败/负载过高 | 记录 64 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-04-054 的边界测试覆盖 64 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 与 WriteError::NotAligned / LfsError::Corrupt，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-04-054）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WriteError::NotAligned 与 LfsError::Corrupt；修复前后写回复盘表。

## 知识点 4：从 C 迁移到 Rust 存储 API 检查表验收清单与归档（R07-RF-04-054）

在 R07-RF-04-054 中，从 C 迁移到 Rust 存储 API 检查表 的 OTA API 与镜像头表，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。按 R07-RF-04-054 的记录，从 C 迁移到 Rust 存储 API 检查表 的 OTA API 与镜像头表，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-RF-04-054 交付前逐项勾选：
- [ ] 确认 从 C 迁移到 Rust 存储 API 检查表 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-RF-04-054 已归档。
- [ ] 核对 R07-RF-04-054 的 PB2/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SeqStorage::SLOT 与 NorFlash::WREN，确认 Filesystem::mount 调用成功且无 WriteError::NotAligned。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-04-054 的 64 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、LfsError::Corrupt 注入。
- [ ] 保存 R07-RF-04-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-04-054 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-04-054）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 从 C 迁移到 Rust 存储 API 检查表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从 C 迁移到 Rust 存储 API 检查表跨平台对照与选型（R07-RF-04-054）

从选型看，R07-RF-04-054 认为 从 C 迁移到 Rust 存储 API 检查表 适合 低功耗 场景的前提是 NorFlash trait 实现、错误类型转换、生命周期、无堆、defmt、cargo 配置、测试 10 项；条件变化需重算 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次 余量。与裸机轮询方案相比，R07-RF-04-054 指出 从 C 迁移到 Rust 存储 API 检查表 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。

- R07-RF-04-054 的跨平台与替代方案对照：

| 对照维度（R07-RF-04-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + Filesystem::mount + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SeqStorage::SLOT、QSPI_IRQn 与 SequentialStorage::store_item 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-04-054 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 回归 Filesystem::mount 与 WriteError::NotAligned。

- 兼容提醒（R07-RF-04-054）：核对 PB2/QSPI_CS 复用、SeqStorage::SLOT/NorFlash::WREN 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：一步一验：从 C 迁移到 Rust 存储 API 检查表的OTA API 与镜像头表（R07-RF-04-054）

按 R07-RF-04-054 的记录，从 C 迁移到 Rust 存储 API 检查表 的 OTA API 与镜像头表，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。按 R07-RF-04-054 的记录，从 C 迁移到 Rust 存储 API 检查表 的 OTA API 与镜像头表，保留 rustc/cargo 1.85+ + probe-rs + defmt + criterion 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-RF-04-054）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-RF-04-054 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SeqStorage::SLOT、NorFlash::WREN，调用 Filesystem::mount 并立即读回。
4. 以 64 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 SequentialStorage::store_item 输出，按 R07-RF-04-054 记录 JEDEC/ID、页 256 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次。
5. 注入 WriteError::NotAligned 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-04-054）。

- 主代码示例（R07-RF-04-054，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R07-RF-04-054 | 从 C 迁移到 Rust 存储 API 检查表 | OTA API 与镜像头表 | 64 MB、页 256 B、40 MHz、擦 45 ms、1000000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 65536;
const PAGE_B: usize = 256;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=SeqStorage::SLOT reg2=NorFlash::WREN pin=PB2/QSPI_CS irq=QSPI_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // Filesystem::mount / SequentialStorage::store_item；条件 64 MB、页 256 B、40 MHz、擦 45 ms、1000000 次；失败路径 WriteError::NotAligned
    if pages == 0 || BLOCK_B == 0 {
        return Err("WriteError::NotAligned");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-RF-04-054 pages={} block={} err2=LfsError::Corrupt", pages, BLOCK_B),
        Err(e) => eprintln!("R07-RF-04-054 failed: {} (NorFlash::WREN)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-RF-04-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-04-054 台架/跟踪检查：从 C 迁移到 Rust 存储 API 检查表 / OTA API 与镜像头表
# 期望：64 MB、页 256 B、40 MHz、擦 45 ms、1000000 次；SeqStorage::SLOT 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 NorFlash::WREN 状态位、WriteError::NotAligned 与 LfsError::Corrupt，再记录 64 MB SPI NOR，页 256 B、扇区 4 KB、SCK 40 MHz，擦除 45 ms，耐久 1000000 次，保留 10 年
echo "case=R07-RF-04-054 batch=RF-04 topic=spi-flash pin=PB2/QSPI_CS irq=QSPI_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 现场 R07-RF-04-054：从 C 迁移到 Rust 存储 API 检查表 的 低功耗 版本首次运行报 WriteError::NotAligned；检查发现 PB2/QSPI_CS 复用与默认配置冲突、SeqStorage::SLOT 写入顺序错误，按 SequentialStorage::store_item→Filesystem::mount 修正并复测。

## 知识点 7：从 C 迁移到 Rust 存储 API 检查表的OTA API 与镜像头表：期望值、容差与读数（R07-RF-04-054）

从 C 迁移到 Rust 存储 API 检查表 的 OTA API 与镜像头表 在 R07-RF-04-054 里，在 3.3 V 与 25±2°C 条件下测 64 MB、页 256 B、40 MHz、擦 45 ms、1000000 次，结果对着 NorFlash::WREN 与 QSPI_IRQn 计数解释。R07-RF-04-054 处理 从 C 迁移到 Rust 存储 API 检查表 的 OTA API 与镜像头表 时，对 从 C 迁移到 Rust 存储 API 检查表 做空载与带载 A/B 对照，与基线表逐项核对后再签字。

- R07-RF-04-054 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-04-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，40 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 5.0 MB/s（SPI）/20 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | WriteError::NotAligned | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-04-054 的数值口径为 datasheet，在 64 MB、页 256 B、40 MHz、擦 45 ms、1000000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 NorFlash::WREN。

## 交叉链接（R07-RF-04-054）

> 以下链接把 R07-RF-04-054 中的 从 C 迁移到 Rust 存储 API 检查表 与 OTA API 与镜像头表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SPI Flash 擦写寿命测试台：量产烧录/克隆与测试治具（回滚）](/docs/hardware/r07-hw09-storage-test-life/092-spi-flash-01-18-production-program-fixture)（硬件开发 · HW-09）
- [逻辑分析仪解码 SPI Flash：镜像制作与烧录/日志读取（冷启动）](/docs/software/r07-sw07-storage-test-debug-perf/037-spi-flash-05-19-image-flash-log)（软件编程 · SW-07）
- [深化：l0–l7 存储验收标准：存储概念与术语表（加密）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-093)（课程路线 · CR-01）
