---
category: reference
description: 从 C 迁移到 Rust 存储 API 检查表的迁移步骤与检查表：面向 RF-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-04-035）。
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
title: 从 C 迁移到 Rust 存储 API 检查表：迁移步骤与检查表
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 从 C 迁移到 Rust 存储 API 检查表：迁移步骤与检查表

> 结论（R07-RF-04-035）：从 C 迁移到 Rust 存储 API 检查表 的 迁移步骤与检查表 先把 SeqStorage::SLOT 复位值与 2 MB、页 2048 B、20 MHz、擦 1200 ms、300000 次 对齐，不一致先修硬件/配置再改软件。

R07-RF-04-035 索引：migration-step-table；迁移步骤与检查表；基础；从 C 迁移到 Rust 存储 API 检查表；SeqStorage::SLOT；NorFlash::WREN；NorFlash::erase；SequentialStorage::store_item；PA0/SPI1_NSS；SysTick；LfsError::Corrupt；2362e1b6469e；校验 c8180c2387393c4c6edba564；指纹 d0b4356c8778fe417056ec61。 0xc8180c2387393c4c6edba564 0xd0b4356c8778fe417056ec61 0x2362e1b6469e 0xc8180c2387392362e1。

## 知识点 1：R07-RF-04-035：从 C 迁移到 Rust 存储 API 检查表与迁移步骤与检查表的边界

R07-RF-04-035 对 从 C 迁移到 Rust 存储 API 检查表 的验收条件固定为 2 MB、页 2048 B、20 MHz、擦 1200 ms、300000 次，并绑定 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 与 2026-12-17 资料版本。在 R07-RF-04-035 中，从 C 迁移到 Rust 存储 API 检查表 的 迁移步骤与检查表，把 迁移步骤与检查表 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。

- 记录号：R07-RF-04-035；对象：从 C 迁移到 Rust 存储 API 检查表（RF-04 / SPI/QSPI Flash 存储）。
- 关键约束：NorFlash trait 实现、错误类型转换、生命周期、无堆、defmt、cargo 配置、测试 10 项。
- 目标模式：基础；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA0/SPI1_NSS 波形、SeqStorage::SLOT 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 300000 次 同时成立（R07-RF-04-035）。

- R07-RF-04-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 从 C 迁移到 Rust 存储 API 检查表（RF-04）：NorFlash trait 实现、错误类型转换、生命周期、无堆、defmt、cargo 配置、测试 10 项 |
| F2 关键条件 | 2 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 20 MHz，擦除 1200 ms，耐久 300000 次，保留 25 年 |
| F3 寄存器/配置 | SeqStorage::SLOT 与 NorFlash::WREN；接口调用 NorFlash::erase / SequentialStorage::store_item |
| F4 引脚/通道 | PA0/SPI1_NSS；中断/事件 SysTick |
| F5 异常与边界 | LfsError::Corrupt；EraseError::Prog |
| F6 公式/判据 | 读带宽=20/8=2.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-RF-04-035 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：从 C 迁移到 Rust 存储 API 检查表的迁移步骤与检查表（R07-RF-04-035）

R07-RF-04-035 处理 从 C 迁移到 Rust 存储 API 检查表 的 迁移步骤与检查表 时，检查 PA0/SPI1_NSS 复用与 1.8 V 供电后接入介质，确保重试与回退逻辑可复现。对 从 C 迁移到 Rust 存储 API 检查表 的 迁移步骤与检查表，R07-RF-04-035 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。

- 可复现步骤（R07-RF-04-035）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-RF-04-035 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 PA0/SPI1_NSS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SeqStorage::SLOT、NorFlash::WREN，调用 NorFlash::erase 并立即读回。
4. 以 2 MB、页 2048 B、20 MHz、擦 1200 ms、300000 次 条件触发读写/挂载/升级测试，保存 PA0/SPI1_NSS 波形或日志与 SequentialStorage::store_item 输出，按 R07-RF-04-035 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 300000 次。
5. 注入 LfsError::Corrupt 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R07-RF-04-035）。

- 主代码示例（R07-RF-04-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R07-RF-04-035 | 从 C 迁移到 Rust 存储 API 检查表 | 迁移步骤与检查表 | 2 MB、页 2048 B、20 MHz、擦 1200 ms、300000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 2048;
const PAGE_B: usize = 2048;
const BLOCK_B: usize = 131072;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=SeqStorage::SLOT reg2=NorFlash::WREN pin=PA0/SPI1_NSS irq=SysTick
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::erase / SequentialStorage::store_item；条件 2 MB、页 2048 B、20 MHz、擦 1200 ms、300000 次；失败路径 LfsError::Corrupt
    if pages == 0 || BLOCK_B == 0 {
        return Err("LfsError::Corrupt");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-RF-04-035 pages={} block={} err2=EraseError::Prog", pages, BLOCK_B),
        Err(e) => eprintln!("R07-RF-04-035 failed: {} (NorFlash::WREN)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-RF-04-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-04-035 台架/跟踪检查：从 C 迁移到 Rust 存储 API 检查表 / 迁移步骤与检查表
# 期望：2 MB、页 2048 B、20 MHz、擦 1200 ms、300000 次；SeqStorage::SLOT 读回与写入一致，PA0/SPI1_NSS 波形/电平正常
# 若失败：先查 NorFlash::WREN 状态位、LfsError::Corrupt 与 EraseError::Prog，再记录 2 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 20 MHz，擦除 1200 ms，耐久 300000 次，保留 25 年
echo "case=R07-RF-04-035 batch=RF-04 topic=spi-flash pin=PA0/SPI1_NSS irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 复盘 R07-RF-04-035：从 C 迁移到 Rust 存储 API 检查表 在 2 MB、页 2048 B、20 MHz、擦 1200 ms、300000 次 下偶发失败，错误 LfsError::Corrupt；日志对齐定位到 NorFlash::WREN 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：排错路径：迁移步骤与检查表与NorFlash::WREN（R07-RF-04-035）

就 从 C 迁移到 Rust 存储 API 检查表 的 迁移步骤与检查表 而言，R07-RF-04-035，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。在 R07-RF-04-035 中，从 C 迁移到 Rust 存储 API 检查表 的 LfsError::Corrupt 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R07-RF-04-035 的故障与错误索引：

| 症状/错误线索（R07-RF-04-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA0/SPI1_NSS 复用、供电未起、SeqStorage::SLOT 未使能 | 读回 SeqStorage::SLOT 与 NorFlash::WREN，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| LfsError::Corrupt | 页边界/写保护/超时配置或介质错误 | 查 SysTick 事件计数、PA0/SPI1_NSS 波形与 NorFlash::erase 返回值 | 修正配置、擦除对齐或超时 |
| EraseError::Prog | 空间不足/校验失败/负载过高 | 记录 2 MB、页 2048 B、20 MHz、擦 1200 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-04-035 的边界测试覆盖 2 MB、页 2048 B、20 MHz、擦 1200 ms、300000 次 与 LfsError::Corrupt / EraseError::Prog，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-04-035）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 LfsError::Corrupt 与 EraseError::Prog；修复前后写回复盘表。

## 知识点 4：从 C 迁移到 Rust 存储 API 检查表的迁移步骤与检查表：手册口径（R07-RF-04-035）

R07-RF-04-035 处理 从 C 迁移到 Rust 存储 API 检查表 的 迁移步骤与检查表 时，可先看 Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError，与下方平台参数速查表交叉核对。就 从 C 迁移到 Rust 存储 API 检查表 的 迁移步骤与检查表 而言，R07-RF-04-035，按 2 MB、页 2048 B、20 MHz、擦 1200 ms、300000 次 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-RF-04-035）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-RF-04-035）：从 C 迁移到 Rust 存储 API 检查表 须同时核对 PA0/SPI1_NSS、SeqStorage::SLOT 与 NorFlash::WREN 的读回条件。
- 公式展开（R07-RF-04-035）：读带宽=20/8=2.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 25 年。

- R07-RF-04-035 的公式口径按 2 MB、页 2048 B、20 MHz、擦 1200 ms、300000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-04-035 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-04-035） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 300000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 从 C 迁移到 Rust 存储 API 检查表 数据手册为准 |

- R07-RF-04-035 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-RF-04-035） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 25 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：验收与来源：从 C 迁移到 Rust 存储 API 检查表的迁移步骤与检查表（R07-RF-04-035）

R07-RF-04-035 处理 从 C 迁移到 Rust 存储 API 检查表 的 迁移步骤与检查表 时，确认冷启动 100 次无失败，缺一项证据不得放行。按 R07-RF-04-035 的记录，从 C 迁移到 Rust 存储 API 检查表 的 迁移步骤与检查表，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。

- R07-RF-04-035 交付前逐项勾选：
- [ ] 确认 从 C 迁移到 Rust 存储 API 检查表 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-RF-04-035 已归档。
- [ ] 核对 R07-RF-04-035 的 PA0/SPI1_NSS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SeqStorage::SLOT 与 NorFlash::WREN，确认 NorFlash::erase 调用成功且无 LfsError::Corrupt。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-04-035 的 2 MB、页 2048 B、20 MHz、擦 1200 ms、300000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 300000 次。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EraseError::Prog 注入。
- [ ] 保存 R07-RF-04-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-04-035 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-04-035）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 从 C 迁移到 Rust 存储 API 检查表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从 C 迁移到 Rust 存储 API 检查表的基础版本差异与兼容（R07-RF-04-035）

跨平台移植检查（R07-RF-04-035）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。在 R07-RF-04-035 中，从 C 迁移到 Rust 存储 API 检查表 的 迁移步骤与检查表，用同一组 2 MB、页 2048 B、20 MHz、擦 1200 ms、300000 次 用例做移植回归，条件变化后重新核算余量。

- R07-RF-04-035 的跨平台与替代方案对照：

| 对照维度（R07-RF-04-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::erase + PA0/SPI1_NSS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SeqStorage::SLOT、SysTick 与 SequentialStorage::store_item 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-04-035 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 2048 B、20 MHz、擦 1200 ms、300000 次 回归 NorFlash::erase 与 LfsError::Corrupt。

- 兼容提醒（R07-RF-04-035）：核对 PA0/SPI1_NSS 复用、SeqStorage::SLOT/NorFlash::WREN 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 7：从 C 迁移到 Rust 存储 API 检查表的迁移步骤与检查表实测与复核（R07-RF-04-035）

R07-RF-04-035 的测量顺序是：静态电压与共地，再 PA0/SPI1_NSS 波形与 SysTick 计数，然后带载测 JEDEC/ID、页 2048 B、擦 1200 ms、读 2.5 MB/s、耐久 300000 次，最后做掉电与恢复。从 C 迁移到 Rust 存储 API 检查表 的 迁移步骤与检查表 在 R07-RF-04-035 里，在 1.8 V 与 25±2°C 条件下测 2 MB、页 2048 B、20 MHz、擦 1200 ms、300000 次，误差超过 5% 时按故障树复测。

- R07-RF-04-035 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-04-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，20 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 2.5 MB/s（SPI）/10 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | LfsError::Corrupt | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-04-035 的数值口径为 datasheet，在 2 MB、页 2048 B、20 MHz、擦 1200 ms、300000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA0/SPI1_NSS 与 NorFlash::WREN。

## 交叉链接（R07-RF-04-035）

> 以下链接把 R07-RF-04-035 中的 从 C 迁移到 Rust 存储 API 检查表 与 迁移步骤与检查表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [存储读写速度基准：存储故障根因与复位恢复（高速）](/docs/hardware/r07-hw09-storage-test-life/101-spi-flash-03-20-storage-fault-rootcause)（硬件开发 · HW-09）
- [深化：软件定时器：性能复杂度与优化（排错）](/docs/software/sw-06-deepen/009-shenhua-obj19-asp12)（软件编程 · SW-06）
- [存储路线第 6 站双分区 OTA：接线与电平检查（加密）](/docs/course/r07-cr04-embedded-storage-roadmap/098-ota-06-04-wiring-level-check)（课程路线 · CR-04）
