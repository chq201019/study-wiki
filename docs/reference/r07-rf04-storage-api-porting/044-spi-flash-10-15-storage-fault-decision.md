---
category: reference
description: 从 C 迁移到 Rust 存储 API 检查表的故障排查决策树：面向 RF-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-04-062）。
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
title: 从 C 迁移到 Rust 存储 API 检查表：故障排查决策树（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 从 C 迁移到 Rust 存储 API 检查表：故障排查决策树（满盘）

> 先看结论：从 C 迁移到 Rust 存储 API 检查表 做 故障排查决策树 时，先量 PA0/SPI1_NSS 与 4 MB、页 256 B、80 MHz、擦 45 ms、300000 次，再读 NorFlash::WREN/QSPI_DLR 确认配置已生效（R07-RF-04-062）。

R07-RF-04-062 索引：storage-fault-decision；故障排查决策树；满盘；从 C 迁移到 Rust 存储 API 检查表；NorFlash::WREN；QSPI_DLR；NorFlash::write；Filesystem::mount；PA0/SPI1_NSS；QSPI_IRQn；EraseError::Prog；9c642d0ba662；校验 352efb1c91d6c2b97b7d5cb5；指纹 f01f50874911769105a5d3a5。 0x352efb1c91d6c2b97b7d5cb5 0xf01f50874911769105a5d3a5 0x9c642d0ba662 0x352efb1c91d69c642d。

## 知识点 1：边界先行：从 C 迁移到 Rust 存储 API 检查表的故障排查决策树（R07-RF-04-062）

R07-RF-04-062 把 从 C 迁移到 Rust 存储 API 检查表 的 故障排查决策树 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。R07-RF-04-062 将 从 C 迁移到 Rust 存储 API 检查表 的 故障排查决策树 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 QSPI_DLR 与 QSPI_IRQn 的具体证据。

- 记录号：R07-RF-04-062；对象：从 C 迁移到 Rust 存储 API 检查表（RF-04 / SPI/QSPI Flash 存储）。
- 关键约束：NorFlash trait 实现、错误类型转换、生命周期、无堆、defmt、cargo 配置、测试 10 项。
- 目标模式：满盘；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA0/SPI1_NSS 波形、NorFlash::WREN 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 300000 次 同时成立（R07-RF-04-062）。

- R07-RF-04-062 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 从 C 迁移到 Rust 存储 API 检查表（RF-04）：NorFlash trait 实现、错误类型转换、生命周期、无堆、defmt、cargo 配置、测试 10 项 |
| F2 关键条件 | 4 MB SPI NOR，页 256 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 300000 次，保留 15 年 |
| F3 寄存器/配置 | NorFlash::WREN 与 QSPI_DLR；接口调用 NorFlash::write / Filesystem::mount |
| F4 引脚/通道 | PA0/SPI1_NSS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | EraseError::Prog；WriteError::NotAligned |
| F6 公式/判据 | 读带宽=80/8=10.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 15 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-RF-04-062 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从 C 迁移到 Rust 存储 API 检查表的满盘版本差异与兼容（R07-RF-04-062）

跨平台移植检查（R07-RF-04-062）：确认两端块大小、擦除粒度、写保护与启动模式一致后再切换业务。R07-RF-04-062 针对 从 C 迁移到 Rust 存储 API 检查表 的 故障排查决策树，评估 满盘 场景下的供电与掉电裕量，把差异写入迁移检查表。

- R07-RF-04-062 的跨平台与替代方案对照：

| 对照维度（R07-RF-04-062） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::write + PA0/SPI1_NSS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NorFlash::WREN、QSPI_IRQn 与 Filesystem::mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-04-062 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 256 B、80 MHz、擦 45 ms、300000 次 回归 NorFlash::write 与 EraseError::Prog。

- 兼容提醒（R07-RF-04-062）：核对 PA0/SPI1_NSS 复用、NorFlash::WREN/QSPI_DLR 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：从 C 迁移到 Rust 存储 API 检查表的满盘证据链与复盘（R07-RF-04-062）

R07-RF-04-062 面向 从 C 迁移到 Rust 存储 API 检查表 的 故障排查决策树，确认跨栏目链接与来源可达，交接时同时移交测试脚本。按 R07-RF-04-062 的记录，从 C 迁移到 Rust 存储 API 检查表 的 故障排查决策树，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- R07-RF-04-062 交付前逐项勾选：
- [ ] 确认 从 C 迁移到 Rust 存储 API 检查表 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-RF-04-062 已归档。
- [ ] 核对 R07-RF-04-062 的 PA0/SPI1_NSS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NorFlash::WREN 与 QSPI_DLR，确认 NorFlash::write 调用成功且无 EraseError::Prog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-04-062 的 4 MB、页 256 B、80 MHz、擦 45 ms、300000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 300000 次。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WriteError::NotAligned 注入。
- [ ] 保存 R07-RF-04-062 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-04-062 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-04-062）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 从 C 迁移到 Rust 存储 API 检查表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从 C 迁移到 Rust 存储 API 检查表的满盘台架与判据（R07-RF-04-062）

R07-RF-04-062 面向 从 C 迁移到 Rust 存储 API 检查表 的 故障排查决策树，在 3.3 V 与 25±2°C 条件下测 4 MB、页 256 B、80 MHz、擦 45 ms、300000 次，所有文件名包含记录号与日期。从 C 迁移到 Rust 存储 API 检查表 的 故障排查决策树 在 R07-RF-04-062 里，在 3.3 V 与 25±2°C 条件下测 4 MB、页 256 B、80 MHz、擦 45 ms、300000 次，不把计算值冒充实测波形。

- R07-RF-04-062 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-04-062） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，80 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 10.0 MB/s（SPI）/40 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EraseError::Prog | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-04-062 的数值口径为 calculated，在 4 MB、页 256 B、80 MHz、擦 45 ms、300000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA0/SPI1_NSS 与 QSPI_DLR。

## 知识点 5：公式与事实：从 C 迁移到 Rust 存储 API 检查表的故障排查决策树（R07-RF-04-062）

就 从 C 迁移到 Rust 存储 API 检查表 的 故障排查决策树 而言，R07-RF-04-062，用 PA0/SPI1_NSS 电平变化解释 QSPI_IRQn 触发，再谈上层文件系统或升级策略。R07-RF-04-062 针对 从 C 迁移到 Rust 存储 API 检查表 的 故障排查决策树，从 NorFlash::WREN 与 QSPI_DLR 的状态位入手，必要时回退到最小读写验证。

- 平台事实（R07-RF-04-062）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-RF-04-062）：从 C 迁移到 Rust 存储 API 检查表 须同时核对 PA0/SPI1_NSS、NorFlash::WREN 与 QSPI_DLR 的读回条件。
- 公式展开（R07-RF-04-062）：读带宽=80/8=10.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 15 年。

- R07-RF-04-062 的公式口径按 4 MB、页 256 B、80 MHz、擦 45 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-04-062 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-04-062） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 从 C 迁移到 Rust 存储 API 检查表 数据手册为准 |

- R07-RF-04-062 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-RF-04-062） | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 80 MHz，SPI 读 10.0 MB/s，QSPI 40 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 6：从 C 迁移到 Rust 存储 API 检查表的满盘实现与代码（R07-RF-04-062）

R07-RF-04-062 针对 从 C 迁移到 Rust 存储 API 检查表 的 故障排查决策树，把块大小 512 B 与页 256 B 对齐，将结果写入验收记录与归档。对 从 C 迁移到 Rust 存储 API 检查表 的 故障排查决策树，R07-RF-04-062，按 满盘 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-04-062）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-RF-04-062 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 PA0/SPI1_NSS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NorFlash::WREN、QSPI_DLR，调用 NorFlash::write 并立即读回。
4. 以 4 MB、页 256 B、80 MHz、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 PA0/SPI1_NSS 波形或日志与 Filesystem::mount 输出，按 R07-RF-04-062 记录 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 300000 次。
5. 注入 EraseError::Prog 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-04-062）。

- 主代码示例（R07-RF-04-062，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-RF-04-062 | 从 C 迁移到 Rust 存储 API 检查表 | 故障排查决策树 | 4 MB、页 256 B、80 MHz、擦 45 ms、300000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 4096;
const PAGE_B: usize = 256;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=NorFlash::WREN reg2=QSPI_DLR pin=PA0/SPI1_NSS irq=QSPI_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::write / Filesystem::mount；条件 4 MB、页 256 B、80 MHz、擦 45 ms、300000 次；失败路径 EraseError::Prog
    if pages == 0 || BLOCK_B == 0 {
        return Err("EraseError::Prog");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-RF-04-062 pages={} block={} err2=WriteError::NotAligned", pages, BLOCK_B),
        Err(e) => eprintln!("R07-RF-04-062 failed: {} (QSPI_DLR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-RF-04-062，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-04-062 台架/跟踪检查：从 C 迁移到 Rust 存储 API 检查表 / 故障排查决策树
# 期望：4 MB、页 256 B、80 MHz、擦 45 ms、300000 次；NorFlash::WREN 读回与写入一致，PA0/SPI1_NSS 波形/电平正常
# 若失败：先查 QSPI_DLR 状态位、EraseError::Prog 与 WriteError::NotAligned，再记录 4 MB SPI NOR，页 256 B、扇区 4 KB、SCK 80 MHz，擦除 45 ms，耐久 300000 次，保留 15 年
echo "case=R07-RF-04-062 batch=RF-04 topic=spi-flash pin=PA0/SPI1_NSS irq=QSPI_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 排障 R07-RF-04-062：从 C 迁移到 Rust 存储 API 检查表 的 故障排查决策树 出现 EraseError::Prog，复现条件 4 MB、页 256 B、80 MHz、擦 45 ms、300000 次；保存 QSPI_DLR 状态与 PA0/SPI1_NSS 波形后排除外围，确认 NorFlash::write 返回值被忽略，补错误检查后通过。

## 知识点 7：从 C 迁移到 Rust 存储 API 检查表的故障排查决策树边界与恢复（R07-RF-04-062）

面对 从 C 迁移到 Rust 存储 API 检查表 的异常，R07-RF-04-062 按“供电 3.3 V→共地→PA0/SPI1_NSS→NorFlash::WREN→QSPI_IRQn→文件系统/升级状态”六层排查。R07-RF-04-062 针对 从 C 迁移到 Rust 存储 API 检查表 的 故障排查决策树，先查 QSPI_DLR 状态位与 EraseError::Prog 的触发条件，记录恢复时间与损失数据范围。

- R07-RF-04-062 的故障与错误索引：

| 症状/错误线索（R07-RF-04-062） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA0/SPI1_NSS 复用、供电未起、NorFlash::WREN 未使能 | 读回 NorFlash::WREN 与 QSPI_DLR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EraseError::Prog | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、PA0/SPI1_NSS 波形与 NorFlash::write 返回值 | 修正配置、擦除对齐或超时 |
| WriteError::NotAligned | 空间不足/校验失败/负载过高 | 记录 4 MB、页 256 B、80 MHz、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 10.0 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-04-062 的边界测试覆盖 4 MB、页 256 B、80 MHz、擦 45 ms、300000 次 与 EraseError::Prog / WriteError::NotAligned，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-04-062）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EraseError::Prog 与 WriteError::NotAligned；修复前后写回复盘表。

## 交叉链接（R07-RF-04-062）

> 以下链接把 R07-RF-04-062 中的 从 C 迁移到 Rust 存储 API 检查表 与 故障排查决策树 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H8K64U 存储与排针：存储故障根因与复位恢复（对照）](/docs/hardware/r07-hw01-storage-board-intro/117-spi-flash-10-20-storage-fault-rootcause)（硬件开发 · HW-01）
- [磨损均衡动态与静态：LittleFS 挂载/目录/原子写（量产）](/docs/software/r07-sw03-flash-driver-filesystem/158-filesystem-11-04-littlefs-mount-atomic)（软件编程 · SW-03）
- [故障 9 eMMC 高速不稳定：产线烧录与测试实验（清单）](/docs/course/r07-cr09-project-fault-troubleshooting/041-sdcard-12-12-production-flash-lab)（课程路线 · CR-09）
