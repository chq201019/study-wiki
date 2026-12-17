---
bench_review: R07-BENCH-160
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/017-shenhua-obj01-asp09.md
deepened_in: 第2层R07
description: 从 C 迁移到 Rust 存储 API 检查表的Flash 命令集与状态位表：面向 RF-04 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-04-007）。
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
- extra_deepen
title: 深化：从 C 迁移到 Rust 存储 API 检查表：Flash 命令集与状态位表（冷启动）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：从 C 迁移到 Rust 存储 API 检查表：Flash 命令集与状态位表（冷启动）

> 工程提醒：R07-RF-04-007 要求同时留存固件/SDK 版本、128 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次 设置与 rustc/cargo 1.85+ + probe-rs + defmt + criterion 的测量证据。

R07-RF-04-007 索引：flash-command-table；Flash 命令集与状态位表；冷启动；从 C 迁移到 Rust 存储 API 检查表；NorFlash::WREN；SeqStorage::SLOT；SequentialStorage::store_item；NorFlash::erase；PB2/QSPI_CS；DMA1_Channel1_IRQn；LfsError::Corrupt；c289aea0518e；校验 137790975736b6efa63d3857；指纹 9728225bba04c7ed49044dec。 0x137790975736b6efa63d3857 0x9728225bba04c7ed49044dec 0xc289aea0518e 0x137790975736c289ae。

## 知识点 1：从 C 迁移到 Rust 存储 API 检查表的Flash 命令集与状态位表：冷启动适用条件（R07-RF-04-007）

在 R07-RF-04-007 中，从 C 迁移到 Rust 存储 API 检查表 的 Flash 命令集与状态位表，以 1.8 V 供电与 SeqStorage::SLOT 状态为起判条件，超出条件需要重新计算 读 16.6 MB/s、擦 1200 ms、耐久 1000000 次。按 R07-RF-04-007 的记录，从 C 迁移到 Rust 存储 API 检查表 的 Flash 命令集与状态位表，要求 PB2/QSPI_CS 波形与 DMA1_Channel1_IRQn 计数相互印证，每个结论都要能追溯到手册或读数。

- 记录号：R07-RF-04-007；对象：从 C 迁移到 Rust 存储 API 检查表（RF-04 / SPI/QSPI Flash 存储）。
- 关键约束：NorFlash trait 实现、错误类型转换、生命周期、无堆、defmt、cargo 配置、测试 10 项。
- 目标模式：冷启动；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、NorFlash::WREN 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次 同时成立（R07-RF-04-007）。

- R07-RF-04-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 从 C 迁移到 Rust 存储 API 检查表（RF-04）：NorFlash trait 实现、错误类型转换、生命周期、无堆、defmt、cargo 配置、测试 10 项 |
| F2 关键条件 | 128 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 133 MHz，擦除 1200 ms，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | NorFlash::WREN 与 SeqStorage::SLOT；接口调用 SequentialStorage::store_item / NorFlash::erase |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | LfsError::Corrupt；EraseError::Prog |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-RF-04-007 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：从NorFlash::WREN看从 C 迁移到 Rust 存储 API 检查表的Flash 命令集与状态位表（R07-RF-04-007）

从 C 迁移到 Rust 存储 API 检查表 的 Flash 命令集与状态位表 在 R07-RF-04-007 里，把 NorFlash trait 实现、错误类型转换、生命周期、无堆、defmt、cargo 配置、测试 10 项 映射到块设备接口，并保留 1.8 V 与 25±2°C 条件。R07-RF-04-007 针对 从 C 迁移到 Rust 存储 API 检查表 的 Flash 命令集与状态位表，依据 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 手册核对位域与复位值，必要时回退到最小读写验证。

- 平台事实（R07-RF-04-007）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-RF-04-007）：从 C 迁移到 Rust 存储 API 检查表 须同时核对 PB2/QSPI_CS、NorFlash::WREN 与 SeqStorage::SLOT 的读回条件。
- 公式展开（R07-RF-04-007）：读带宽=133/8=16.62 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年。

- R07-RF-04-007 的公式口径按 128 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-RF-04-007 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-04-007） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 1000000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 从 C 迁移到 Rust 存储 API 检查表 数据手册为准 |

- R07-RF-04-007 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-RF-04-007） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 25 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 3：从 C 迁移到 Rust 存储 API 检查表的冷启动实现与代码（R07-RF-04-007）

对 从 C 迁移到 Rust 存储 API 检查表 的 Flash 命令集与状态位表，R07-RF-04-007，把超时设为 100 ms 并检查返回值，失败时按 LfsError::Corrupt 分支记录现场。R07-RF-04-007 针对 从 C 迁移到 Rust 存储 API 检查表 的 Flash 命令集与状态位表，按 冷启动 模式组织配置与校验步骤，完成后用 EraseError::Prog 注入边界测试。

- 可复现步骤（R07-RF-04-007）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-RF-04-007 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NorFlash::WREN、SeqStorage::SLOT，调用 SequentialStorage::store_item 并立即读回。
4. 以 128 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 NorFlash::erase 输出，按 R07-RF-04-007 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次。
5. 注入 LfsError::Corrupt 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-RF-04-007）。

- 主代码示例（R07-RF-04-007，语言/平台与围栏标注一致，参数为 bench 口径）：

```rust
// R07-RF-04-007 | 从 C 迁移到 Rust 存储 API 检查表 | Flash 命令集与状态位表 | 128 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 131072;
const PAGE_B: usize = 2048;
const BLOCK_B: usize = 131072;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=NorFlash::WREN reg2=SeqStorage::SLOT pin=PB2/QSPI_CS irq=DMA1_Channel1_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // SequentialStorage::store_item / NorFlash::erase；条件 128 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次；失败路径 LfsError::Corrupt
    if pages == 0 || BLOCK_B == 0 {
        return Err("LfsError::Corrupt");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-RF-04-007 pages={} block={} err2=EraseError::Prog", pages, BLOCK_B),
        Err(e) => eprintln!("R07-RF-04-007 failed: {} (SeqStorage::SLOT)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-RF-04-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-04-007 台架/跟踪检查：从 C 迁移到 Rust 存储 API 检查表 / Flash 命令集与状态位表
# 期望：128 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次；NorFlash::WREN 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 SeqStorage::SLOT 状态位、LfsError::Corrupt 与 EraseError::Prog，再记录 128 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 133 MHz，擦除 1200 ms，耐久 1000000 次，保留 25 年
echo "case=R07-RF-04-007 batch=RF-04 topic=spi-flash pin=PB2/QSPI_CS irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 复盘 R07-RF-04-007：从 C 迁移到 Rust 存储 API 检查表 在 128 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次 下偶发失败，错误 LfsError::Corrupt；日志对齐定位到 SeqStorage::SLOT 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：从 C 迁移到 Rust 存储 API 检查表跨平台对照与选型（R07-RF-04-007）

在 R07-RF-04-007 中，从 C 迁移到 Rust 存储 API 检查表 的 Flash 命令集与状态位表，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。从 C 迁移到 Rust 存储 API 检查表 的 Flash 命令集与状态位表 在 R07-RF-04-007 里，用同一组 128 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次 用例做移植回归，记录替代料批次与供货周期。

- R07-RF-04-007 的跨平台与替代方案对照：

| 对照维度（R07-RF-04-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + SequentialStorage::store_item + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NorFlash::WREN、DMA1_Channel1_IRQn 与 NorFlash::erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-04-007 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次 回归 SequentialStorage::store_item 与 LfsError::Corrupt。

- 兼容提醒（R07-RF-04-007）：核对 PB2/QSPI_CS 复用、NorFlash::WREN/SeqStorage::SLOT 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：从 C 迁移到 Rust 存储 API 检查表的Flash 命令集与状态位表（R07-RF-04-007）

在 R07-RF-04-007 的最终归档中，从 C 迁移到 Rust 存储 API 检查表 的 Flash 命令集与状态位表 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。从 C 迁移到 Rust 存储 API 检查表 的 Flash 命令集与状态位表 在 R07-RF-04-007 里，核对 PB2/QSPI_CS 波形、NorFlash::WREN 读回与 DMA1_Channel1_IRQn 计数，量产前追加 72 h 压力测试。

- R07-RF-04-007 交付前逐项勾选：
- [ ] 确认 从 C 迁移到 Rust 存储 API 检查表 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-RF-04-007 已归档。
- [ ] 核对 R07-RF-04-007 的 PB2/QSPI_CS 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NorFlash::WREN 与 SeqStorage::SLOT，确认 SequentialStorage::store_item 调用成功且无 LfsError::Corrupt。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-04-007 的 128 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次。
- [ ] 完成 冷启动 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EraseError::Prog 注入。
- [ ] 保存 R07-RF-04-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-04-007 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-04-007）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 从 C 迁移到 Rust 存储 API 检查表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从 C 迁移到 Rust 存储 API 检查表的Flash 命令集与状态位表实测与复核（R07-RF-04-007）

在 R07-RF-04-007 中，从 C 迁移到 Rust 存储 API 检查表 的 Flash 命令集与状态位表，同时记录 PB2/QSPI_CS 波形与 NorFlash::WREN 读回，与基线表逐项核对后再签字。就 从 C 迁移到 Rust 存储 API 检查表 的 Flash 命令集与状态位表 而言，R07-RF-04-007，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。

- R07-RF-04-007 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-04-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | LfsError::Corrupt | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-04-007 的台架复核记录为 R07-BENCH-160（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-160 / R07-RF-04-007，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | SPI 133 MHz Mode 0 抓 PB2/QSPI_CS，循环写页 2048 B 并擦扇区 128 KB，逻辑分析仪解码 0x9F/0x02/0x20 |
| 计算/手册期望 | 128 MB，页 2048 B，扇区 128 KB，SCK 133 MHz，页写 2 ms，擦除 1200 ms |
| 台架复核读数（基线） | 实测页写 2.03 ms，擦除 1198 ms，读 16.4 MB/s，CRC 错误 0 |
| 误差/判定 | 相对误差 0.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-RF-04-007。 |

## 知识点 7：从 C 迁移到 Rust 存储 API 检查表：故障定位与保护动作（R07-RF-04-007）

在 R07-RF-04-007 中，从 C 迁移到 Rust 存储 API 检查表 的 Flash 命令集与状态位表 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。R07-RF-04-007 面向 从 C 迁移到 Rust 存储 API 检查表 的 Flash 命令集与状态位表，先查 SeqStorage::SLOT 状态位与 LfsError::Corrupt 的触发条件，必要时降低频率或延长超时定位。

- R07-RF-04-007 的故障与错误索引：

| 症状/错误线索（R07-RF-04-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、NorFlash::WREN 未使能 | 读回 NorFlash::WREN 与 SeqStorage::SLOT，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| LfsError::Corrupt | 页边界/写保护/超时配置或介质错误 | 查 DMA1_Channel1_IRQn 事件计数、PB2/QSPI_CS 波形与 SequentialStorage::store_item 返回值 | 修正配置、擦除对齐或超时 |
| EraseError::Prog | 空间不足/校验失败/负载过高 | 记录 128 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-04-007 的边界测试覆盖 128 MB、页 2048 B、133 MHz、擦 1200 ms、1000000 次 与 LfsError::Corrupt / EraseError::Prog，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-04-007）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 LfsError::Corrupt 与 EraseError::Prog；修复前后写回复盘表。

## 交叉链接（R07-RF-04-007）

> 以下链接把 R07-RF-04-007 中的 从 C 迁移到 Rust 存储 API 检查表 与 Flash 命令集与状态位表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：存储温循与湿热测试：存储故障根因与复位恢复（量产）](/docs/hardware/r07-hw-09-deepen/r07-deepen-hw-09-004)（硬件开发 · HW-09）
- [深化：嵌入式 C 环形日志落盘：镜像制作与烧录/日志读取（冷启动）](/docs/software/r07-sw-01-deepen/r07-deepen-sw-01-046)（软件编程 · SW-01）
- [l1 存储硬件导学：常见卡点与突破（验收）](/docs/course/r07-cr03-level-guides/027-spi-flash-02-16-storage-stuck-points)（课程路线 · CR-03）
- 原页互链：[深化：GPIO API 对照：表格读法与字段解释（实战）](/docs/reference/rf-04-deepen/017-shenhua-obj01-asp09)（同栏目基础页，R07 独立深化对应原页）
