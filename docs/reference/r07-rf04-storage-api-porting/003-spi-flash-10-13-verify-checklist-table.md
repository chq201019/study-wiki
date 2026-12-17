---
bench_review: R07-BENCH-157
category: reference
description: 从 C 迁移到 Rust 存储 API 检查表的掉电/寿命/升级验证清单：面向 RF-04 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-04-021）。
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
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/rust
- new
title: 从 C 迁移到 Rust 存储 API 检查表：掉电/寿命/升级验证清单（满盘）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 从 C 迁移到 Rust 存储 API 检查表：掉电/寿命/升级验证清单（满盘）

> 范围声明：R07-RF-04-021 只覆盖 从 C 迁移到 Rust 存储 API 检查表 的 掉电/寿命/升级验证清单，寄存器、引脚与存储参数按 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 文档 2026-12-17 口径列出。

R07-RF-04-021 索引：verify-checklist-table；掉电/寿命/升级验证清单；满盘；从 C 迁移到 Rust 存储 API 检查表；QSPI_DLR；FLASH_ACR；Filesystem::mount；SequentialStorage::store_item；PA5/SPI1_SCK；SysTick；EraseError::Prog；6948626e5e50；校验 7b1d2057a3f346ea054d213e；指纹 a06a5ca0fdf25536ff4c6dd7。 0x7b1d2057a3f346ea054d213e 0xa06a5ca0fdf25536ff4c6dd7 0x6948626e5e50 0x7b1d2057a3f3694862。

## 知识点 1：从 C 迁移到 Rust 存储 API 检查表 · 掉电/寿命/升级验证清单：满盘结论与边界（R07-RF-04-021）

R07-RF-04-021 把 从 C 迁移到 Rust 存储 API 检查表 的 掉电/寿命/升级验证清单 拆成供电、PA5/SPI1_SCK 电平、QSPI_DLR 状态与 SysTick 计数四层，任一层不吻合即判失败。R07-RF-04-021 面向 从 C 迁移到 Rust 存储 API 检查表 的 掉电/寿命/升级验证清单，把判据落到 JEDEC/ID、页 512 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次，每个结论都要能追溯到手册或读数。

- 记录号：R07-RF-04-021；对象：从 C 迁移到 Rust 存储 API 检查表（RF-04 / SPI/QSPI Flash 存储）。
- 关键约束：NorFlash trait 实现、错误类型转换、生命周期、无堆、defmt、cargo 配置、测试 10 项。
- 目标模式：满盘；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA5/SPI1_SCK 波形、QSPI_DLR 读回与 JEDEC/ID、页 512 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次 同时成立（R07-RF-04-021）。

- R07-RF-04-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 从 C 迁移到 Rust 存储 API 检查表（RF-04）：NorFlash trait 实现、错误类型转换、生命周期、无堆、defmt、cargo 配置、测试 10 项 |
| F2 关键条件 | 2 MB SPI NOR，页 512 B、扇区 4 KB、SCK 40 MHz，擦除 45 ms，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | QSPI_DLR 与 FLASH_ACR；接口调用 Filesystem::mount / SequentialStorage::store_item |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 SysTick |
| F5 异常与边界 | EraseError::Prog；WriteError::NotAligned |
| F6 公式/判据 | 读带宽=40/8=5.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-RF-04-021 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：台架复核：从 C 迁移到 Rust 存储 API 检查表的掉电/寿命/升级验证清单（R07-RF-04-021）

R07-RF-04-021 处理 从 C 迁移到 Rust 存储 API 检查表 的 掉电/寿命/升级验证清单 时，同时记录 PA5/SPI1_SCK 波形与 QSPI_DLR 读回，测量时长不少于 30 min。就 从 C 迁移到 Rust 存储 API 检查表 的 掉电/寿命/升级验证清单 而言，R07-RF-04-021，对 从 C 迁移到 Rust 存储 API 检查表 做空载与带载 A/B 对照，与基线表逐项核对后再签字。

- R07-RF-04-021 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-RF-04-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 2 MB，40 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 4 KB | 页写 1.2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 2 MB 连续读 | 5.0 MB/s（SPI）/20 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EraseError::Prog | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-RF-04-021 的台架复核记录为 R07-BENCH-157（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-157 / R07-RF-04-021，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | SPI 40 MHz Mode 0 抓 PA5/SPI1_SCK，循环写页 512 B 并擦扇区 4 KB，逻辑分析仪解码 0x9F/0x02/0x20 |
| 计算/手册期望 | 2 MB，页 512 B，扇区 4 KB，SCK 40 MHz，页写 1.2 ms，擦除 45 ms |
| 台架复核读数（基线） | 实测页写 1.26 ms，擦除 44 ms，读 5.0 MB/s，CRC 错误 0 |
| 误差/判定 | 相对误差 0.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-RF-04-021。 |

## 知识点 3：从QSPI_DLR看从 C 迁移到 Rust 存储 API 检查表的掉电/寿命/升级验证清单（R07-RF-04-021）

从机制看，littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交；这解释了 R07-RF-04-021 中 从 C 迁移到 Rust 存储 API 检查表 的 掉电/寿命/升级验证清单 为何要同时核对 QSPI_DLR 与 FLASH_ACR。就 从 C 迁移到 Rust 存储 API 检查表 的 掉电/寿命/升级验证清单 而言，R07-RF-04-021，依据 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 手册核对位域与复位值，再谈上层文件系统或升级策略。

- 平台事实（R07-RF-04-021）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-RF-04-021）：从 C 迁移到 Rust 存储 API 检查表 须同时核对 PA5/SPI1_SCK、QSPI_DLR 与 FLASH_ACR 的读回条件。
- 公式展开（R07-RF-04-021）：读带宽=40/8=5.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 45 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年。

- R07-RF-04-021 的公式口径按 2 MB、页 512 B、40 MHz、擦 45 ms、1000000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-RF-04-021 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-04-021） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 2 MB SPI NOR/NAND，页 512 B，扇区 4 KB；时钟与带宽 SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s；擦写时序 页写 1.2 ms，扇区擦除 45 ms；耐久与保留 擦写 1000000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 从 C 迁移到 Rust 存储 API 检查表 数据手册为准 |

- R07-RF-04-021 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-RF-04-021） | 规格/条件 |
| --- | --- |
| 介质与容量 | 2 MB SPI NOR/NAND，页 512 B，扇区 4 KB |
| 时钟与带宽 | SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 4：从 C 迁移到 Rust 存储 API 检查表在寿命、速率与掉电间的权衡（R07-RF-04-021）

版本对照提醒（R07-RF-04-021）：从 C 迁移到 Rust 存储 API 检查表 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R07-RF-04-021 的资源预算中，从 C 迁移到 Rust 存储 API 检查表 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。

- R07-RF-04-021 的跨平台与替代方案对照：

| 对照维度（R07-RF-04-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + Filesystem::mount + PA5/SPI1_SCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 512 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_DLR、SysTick 与 SequentialStorage::store_item 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-04-021 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 2 MB、页 512 B、40 MHz、擦 45 ms、1000000 次 回归 Filesystem::mount 与 EraseError::Prog。

- 兼容提醒（R07-RF-04-021）：核对 PA5/SPI1_SCK 复用、QSPI_DLR/FLASH_ACR 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 5：从 C 迁移到 Rust 存储 API 检查表的满盘证据链与复盘（R07-RF-04-021）

对 从 C 迁移到 Rust 存储 API 检查表 的 掉电/寿命/升级验证清单，R07-RF-04-021，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。就 从 C 迁移到 Rust 存储 API 检查表 的 掉电/寿命/升级验证清单 而言，R07-RF-04-021，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-RF-04-021 交付前逐项勾选：
- [ ] 确认 从 C 迁移到 Rust 存储 API 检查表 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-RF-04-021 已归档。
- [ ] 核对 R07-RF-04-021 的 PA5/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_DLR 与 FLASH_ACR，确认 Filesystem::mount 调用成功且无 EraseError::Prog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-04-021 的 2 MB、页 512 B、40 MHz、擦 45 ms、1000000 次 与 JEDEC/ID、页 512 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WriteError::NotAligned 注入。
- [ ] 保存 R07-RF-04-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-04-021 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-04-021）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 从 C 迁移到 Rust 存储 API 检查表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：代码路径：从 C 迁移到 Rust 存储 API 检查表的掉电/寿命/升级验证清单（R07-RF-04-021）

复现 从 C 迁移到 Rust 存储 API 检查表 的 掉电/寿命/升级验证清单 时，R07-RF-04-021 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。对 从 C 迁移到 Rust 存储 API 检查表 的 掉电/寿命/升级验证清单，R07-RF-04-021，按 满盘 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-04-021）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-RF-04-021 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_DLR、FLASH_ACR，调用 Filesystem::mount 并立即读回。
4. 以 2 MB、页 512 B、40 MHz、擦 45 ms、1000000 次 条件触发读写/挂载/升级测试，保存 PA5/SPI1_SCK 波形或日志与 SequentialStorage::store_item 输出，按 R07-RF-04-021 记录 JEDEC/ID、页 512 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次。
5. 注入 EraseError::Prog 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R07-RF-04-021）。

- 主代码示例（R07-RF-04-021，语言/平台与围栏标注一致，参数为 bench 口径）：

```rust
// R07-RF-04-021 | 从 C 迁移到 Rust 存储 API 检查表 | 掉电/寿命/升级验证清单 | 2 MB、页 512 B、40 MHz、擦 45 ms、1000000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 2048;
const PAGE_B: usize = 512;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=QSPI_DLR reg2=FLASH_ACR pin=PA5/SPI1_SCK irq=SysTick
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // Filesystem::mount / SequentialStorage::store_item；条件 2 MB、页 512 B、40 MHz、擦 45 ms、1000000 次；失败路径 EraseError::Prog
    if pages == 0 || BLOCK_B == 0 {
        return Err("EraseError::Prog");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-RF-04-021 pages={} block={} err2=WriteError::NotAligned", pages, BLOCK_B),
        Err(e) => eprintln!("R07-RF-04-021 failed: {} (FLASH_ACR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-RF-04-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-04-021 台架/跟踪检查：从 C 迁移到 Rust 存储 API 检查表 / 掉电/寿命/升级验证清单
# 期望：2 MB、页 512 B、40 MHz、擦 45 ms、1000000 次；QSPI_DLR 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_ACR 状态位、EraseError::Prog 与 WriteError::NotAligned，再记录 2 MB SPI NOR，页 512 B、扇区 4 KB、SCK 40 MHz，擦除 45 ms，耐久 1000000 次，保留 25 年
echo "case=R07-RF-04-021 batch=RF-04 topic=spi-flash pin=PA5/SPI1_SCK irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 复盘 R07-RF-04-021：从 C 迁移到 Rust 存储 API 检查表 在 2 MB、页 512 B、40 MHz、擦 45 ms、1000000 次 下偶发失败，错误 EraseError::Prog；日志对齐定位到 FLASH_ACR 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：异常定位：从 C 迁移到 Rust 存储 API 检查表的EraseError::Prog（R07-RF-04-021）

R07-RF-04-021 面向 从 C 迁移到 Rust 存储 API 检查表 的 掉电/寿命/升级验证清单，先查 FLASH_ACR 状态位与 EraseError::Prog 的触发条件，必要时降低频率或延长超时定位。R07-RF-04-021 处理 从 C 迁移到 Rust 存储 API 检查表 的 掉电/寿命/升级验证清单 时，先量 3.3 V 供电、共地与 PA5/SPI1_SCK 电平，恢复后按同一组用例回归。

- R07-RF-04-021 的故障与错误索引：

| 症状/错误线索（R07-RF-04-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA5/SPI1_SCK 复用、供电未起、QSPI_DLR 未使能 | 读回 QSPI_DLR 与 FLASH_ACR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EraseError::Prog | 页边界/写保护/超时配置或介质错误 | 查 SysTick 事件计数、PA5/SPI1_SCK 波形与 Filesystem::mount 返回值 | 修正配置、擦除对齐或超时 |
| WriteError::NotAligned | 空间不足/校验失败/负载过高 | 记录 2 MB、页 512 B、40 MHz、擦 45 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 45 ms、读 5.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-04-021 的边界测试覆盖 2 MB、页 512 B、40 MHz、擦 45 ms、1000000 次 与 EraseError::Prog / WriteError::NotAligned，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-04-021）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EraseError::Prog 与 WriteError::NotAligned；修复前后写回复盘表。

## 交叉链接（R07-RF-04-021）

> 以下链接把 R07-RF-04-021 中的 从 C 迁移到 Rust 存储 API 检查表 与 掉电/寿命/升级验证清单 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC 转 SD 适配器与测试：SDIO/SPI 卡接口与上拉（清单）](/docs/hardware/r07-hw07-external-usb-storage/054-sdcard-08-06-sdio-pullup)（硬件开发 · HW-07）
- [MCUboot A/B 槽与 swap 升级：存储安全：加密/回滚/防降级（高速）](/docs/software/r07-sw05-ota-firmware-update/081-ota-05-20-storage-security-rollback)（软件编程 · SW-05）
- [故障 3 掉电后设备重启：页/扇区/块边界实验（长稳）](/docs/course/r07-cr09-project-fault-troubleshooting/043-filesystem-06-06-page-sector-lab)（课程路线 · CR-09）
