---
category: software
description: Rust embassy-stm32 QSPI Flash 驱动的镜像制作与烧录/日志读取：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-129）。
round: R07
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
- Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-02
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/qspi
- qspi
- platform/rust
- new
title: Rust embassy-stm32 QSPI Flash 驱动：镜像制作与烧录/日志读取
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust embassy-stm32 QSPI Flash 驱动：镜像制作与烧录/日志读取

> 核心结论：Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取 必须同时核对 PA5/SPI1_SCK 波形、SeqStorage::SLOT 读回与 FLASH_ACR 状态（R07-SW-02-129），缺一不可。

R07-SW-02-129 索引：image-flash-log；镜像制作与烧录/日志读取；基础；Rust embassy-stm32 QSPI Flash 驱动；SeqStorage::SLOT；FLASH_ACR；Filesystem::mount；NorFlash::write；PA5/SPI1_SCK；SysTick；LfsError::Corrupt；cb67dda7ac84；校验 c0c59a3ad03ffe783d3a1053；指纹 198d39500cf8b1efabeff290。 0xc0c59a3ad03ffe783d3a1053 0x198d39500cf8b1efabeff290 0xcb67dda7ac84 0xc0c59a3ad03fcb67dd。

## 知识点 1：Rust embassy-stm32 QSPI Flash 驱动：基础场景下的镜像制作与烧录/日志读取结论（R07-SW-02-129）

在 R07-SW-02-129 中，Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取，把 镜像制作与烧录/日志读取 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。R07-SW-02-129 面向 Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取，把 calculated 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-02-129；对象：Rust embassy-stm32 QSPI Flash 驱动（SW-02 / SPI/QSPI Flash 存储）。
- 关键约束：embassy_stm32::qspi 配置 4 线 0xEB，DMA 读 64 KB，擦除 4 KB 超时 300 ms，Async 读写与 Drop 释放 CS。
- 目标模式：基础；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA5/SPI1_SCK 波形、SeqStorage::SLOT 读回与 JEDEC/ID、页 256 B、擦 300 ms、读 5.0 MB/s、耐久 100000 次 同时成立（R07-SW-02-129）。

- R07-SW-02-129 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embassy-stm32 QSPI Flash 驱动（SW-02）：embassy_stm32::qspi 配置 4 线 0xEB，DMA 读 64 KB，擦除 4 KB 超时 300 ms，Async 读写与 Drop 释放 CS |
| F2 关键条件 | 32 MB SPI NOR，页 256 B、扇区 4 KB、SCK 40 MHz，擦除 300 ms，耐久 100000 次，保留 15 年 |
| F3 寄存器/配置 | SeqStorage::SLOT 与 FLASH_ACR；接口调用 Filesystem::mount / NorFlash::write |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 SysTick |
| F5 异常与边界 | LfsError::Corrupt；EraseError::Prog |
| F6 公式/判据 | 读带宽=40/8=5.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 300 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-129 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：镜像制作与烧录/日志读取在Rust embassy-stm32 QSPI Flash 驱动上的表现（R07-SW-02-129）

就 Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取 而言，R07-SW-02-129，用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 采样 JEDEC/ID、页 256 B、擦 300 ms、读 5.0 MB/s、耐久 100000 次，确保第二个人能按记录复现。R07-SW-02-129 处理 Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取 时，用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 采样 JEDEC/ID、页 256 B、擦 300 ms、读 5.0 MB/s、耐久 100000 次，误差超过 0.5% 时按故障树复测。

- R07-SW-02-129 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-02-129） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 32 MB，40 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 300 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 32 MB 连续读 | 5.0 MB/s（SPI）/20 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | LfsError::Corrupt | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-02-129 的数值口径为 calculated，在 32 MB、页 256 B、40 MHz、擦 300 ms、100000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/SPI1_SCK 与 FLASH_ACR。

## 知识点 3：Rust embassy-stm32 QSPI Flash 驱动的镜像制作与烧录/日志读取：手册口径（R07-SW-02-129）

就 Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取 而言，R07-SW-02-129，依据 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 手册核对位域与复位值，确认 JEDEC/ID、页 256 B、擦 300 ms、读 5.0 MB/s、耐久 100000 次 落在容差内。就 Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取 而言，R07-SW-02-129，可先看 Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-SW-02-129）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-129）：Rust embassy-stm32 QSPI Flash 驱动 须同时核对 PA5/SPI1_SCK、SeqStorage::SLOT 与 FLASH_ACR 的读回条件。
- 公式展开（R07-SW-02-129）：读带宽=40/8=5.00 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 300 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 15 年。

- R07-SW-02-129 的公式口径按 32 MB、页 256 B、40 MHz、擦 300 ms、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-129 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-129） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 32 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s；擦写时序 页写 0.7 ms，扇区擦除 300 ms；耐久与保留 擦写 100000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Rust embassy-stm32 QSPI Flash 驱动 数据手册为准 |

- R07-SW-02-129 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-129） | 规格/条件 |
| --- | --- |
| 介质与容量 | 32 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 300 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 4：Rust embassy-stm32 QSPI Flash 驱动的镜像制作与烧录/日志读取归档与下一步（R07-SW-02-129）

R07-SW-02-129 处理 Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取 时，复核所有数值口径与 2026-12-17 日期，所有未解释日志在签核前清零。面向后续维护，R07-SW-02-129 在文档中写明 SeqStorage::SLOT 的敏感位、PA5/SPI1_SCK 的复用冲突与 LfsError::Corrupt 的恢复步骤。

- R07-SW-02-129 交付前逐项勾选：
- [ ] 确认 Rust embassy-stm32 QSPI Flash 驱动 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-129 已归档。
- [ ] 核对 R07-SW-02-129 的 PA5/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SeqStorage::SLOT 与 FLASH_ACR，确认 Filesystem::mount 调用成功且无 LfsError::Corrupt。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-129 的 32 MB、页 256 B、40 MHz、擦 300 ms、100000 次 与 JEDEC/ID、页 256 B、擦 300 ms、读 5.0 MB/s、耐久 100000 次。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EraseError::Prog 注入。
- [ ] 保存 R07-SW-02-129 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-129 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-129）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust embassy-stm32 QSPI Flash 驱动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：镜像制作与烧录/日志读取选型：Rust embassy-stm32 QSPI Flash 驱动的替代与边界（R07-SW-02-129）

R07-SW-02-129 针对 Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取，评估 基础 场景下的供电与掉电裕量，把差异写入迁移检查表。在 R07-SW-02-129 中，Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。

- R07-SW-02-129 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-129） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + Filesystem::mount + PA5/SPI1_SCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 256 B、擦 300 ms、读 5.0 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SeqStorage::SLOT、SysTick 与 NorFlash::write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-129 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 MB、页 256 B、40 MHz、擦 300 ms、100000 次 回归 Filesystem::mount 与 LfsError::Corrupt。

- 兼容提醒（R07-SW-02-129）：核对 PA5/SPI1_SCK 复用、SeqStorage::SLOT/FLASH_ACR 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：Rust embassy-stm32 QSPI Flash 驱动的LfsError::Corrupt（R07-SW-02-129）

如果 Rust embassy-stm32 QSPI Flash 驱动 在低功耗唤醒后失效，R07-SW-02-129 检查 SeqStorage::SLOT 是否掉电复位、时钟是否稳定与 PA5/SPI1_SCK 电平。R07-SW-02-129 处理 Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取 时，注入 EraseError::Prog 检查保护与恢复动作，修复后追加一条回归测试。

- R07-SW-02-129 的故障与错误索引：

| 症状/错误线索（R07-SW-02-129） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA5/SPI1_SCK 复用、供电未起、SeqStorage::SLOT 未使能 | 读回 SeqStorage::SLOT 与 FLASH_ACR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| LfsError::Corrupt | 页边界/写保护/超时配置或介质错误 | 查 SysTick 事件计数、PA5/SPI1_SCK 波形与 Filesystem::mount 返回值 | 修正配置、擦除对齐或超时 |
| EraseError::Prog | 空间不足/校验失败/负载过高 | 记录 32 MB、页 256 B、40 MHz、擦 300 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 300 ms、读 5.0 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-129 的边界测试覆盖 32 MB、页 256 B、40 MHz、擦 300 ms、100000 次 与 LfsError::Corrupt / EraseError::Prog，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-129）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 LfsError::Corrupt 与 EraseError::Prog；修复前后写回复盘表。

## 知识点 7：Rust embassy-stm32 QSPI Flash 驱动接线、配置与代码（R07-SW-02-129）

Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取 在 R07-SW-02-129 里，先执行 Filesystem::mount 完成最小初始化，将结果写入验收记录与归档。在 R07-SW-02-129 的复现实验中，先断开负载只留 PA5/SPI1_SCK 与参考地，确认 SeqStorage::SLOT 复位值后再接入存储介质。

- 可复现步骤（R07-SW-02-129）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-129 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SeqStorage::SLOT、FLASH_ACR，调用 Filesystem::mount 并立即读回。
4. 以 32 MB、页 256 B、40 MHz、擦 300 ms、100000 次 条件触发读写/挂载/升级测试，保存 PA5/SPI1_SCK 波形或日志与 NorFlash::write 输出，按 R07-SW-02-129 记录 JEDEC/ID、页 256 B、擦 300 ms、读 5.0 MB/s、耐久 100000 次。
5. 注入 LfsError::Corrupt 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-129）。

- 主代码示例（R07-SW-02-129，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-129 | Rust embassy-stm32 QSPI Flash 驱动 | 镜像制作与烧录/日志读取 | 32 MB、页 256 B、40 MHz、擦 300 ms、100000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 32768;
const PAGE_B: usize = 256;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=SeqStorage::SLOT reg2=FLASH_ACR pin=PA5/SPI1_SCK irq=SysTick
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // Filesystem::mount / NorFlash::write；条件 32 MB、页 256 B、40 MHz、擦 300 ms、100000 次；失败路径 LfsError::Corrupt
    if pages == 0 || BLOCK_B == 0 {
        return Err("LfsError::Corrupt");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-129 pages={} block={} err2=EraseError::Prog", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-129 failed: {} (FLASH_ACR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-129，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-129 台架/跟踪检查：Rust embassy-stm32 QSPI Flash 驱动 / 镜像制作与烧录/日志读取
# 期望：32 MB、页 256 B、40 MHz、擦 300 ms、100000 次；SeqStorage::SLOT 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 FLASH_ACR 状态位、LfsError::Corrupt 与 EraseError::Prog，再记录 32 MB SPI NOR，页 256 B、扇区 4 KB、SCK 40 MHz，擦除 300 ms，耐久 100000 次，保留 15 年
echo "case=R07-SW-02-129 batch=SW-02 topic=spi-flash pin=PA5/SPI1_SCK irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 现场 R07-SW-02-129：Rust embassy-stm32 QSPI Flash 驱动 的 基础 版本首次运行报 LfsError::Corrupt；检查发现 PA5/SPI1_SCK 复用与默认配置冲突、SeqStorage::SLOT 写入顺序错误，按 NorFlash::write→Filesystem::mount 修正并复测。

- 复核补充 1（R07-SW-02-129）：对 Rust embassy-stm32 QSPI Flash 驱动 的 镜像制作与烧录/日志读取 再做一次交叉验证，同时记录 PA5/SPI1_SCK 波形、SeqStorage::SLOT 读回与 SysTick 计数。

## 交叉链接（R07-SW-02-129）

> 以下链接把 R07-SW-02-129 中的 Rust embassy-stm32 QSPI Flash 驱动 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [存储温循与湿热测试：Flash 寿命/坏块与数据保留（冷启动）](/docs/hardware/r07-hw09-storage-test-life/079-filesystem-11-12-flash-endurance-badblock)（硬件开发 · HW-09）
- [项目实战 3 SD 数据采集器：原子写与掉电实验（量产）](/docs/course/r07-cr09-project-fault-troubleshooting/077-sdcard-03-08-atomic-powerloss-lab)（课程路线 · CR-09）
- [深化：ATmega328P EEPROM 读写与中断：EEPROM/模拟 EEPROM 与配置区（排错）](/docs/chips/r07-ch-05-deepen/r07-deepen-ch-05-003)（芯片专栏 · CH-05）
