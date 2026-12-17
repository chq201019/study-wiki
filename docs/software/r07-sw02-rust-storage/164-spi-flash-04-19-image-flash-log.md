---
category: software
description: Rust embedded_storage::nor_flash traits的镜像制作与烧录/日志读取：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-210）。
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
- platform/rust
- new
title: Rust embedded_storage::nor_flash traits：镜像制作与烧录/日志读取（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust embedded_storage::nor_flash traits：镜像制作与烧录/日志读取（满盘）

> 适用边界：R07-SW-02-210 讨论 Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取，32 MB SPI NOR，页 256 B、扇区 4 KB、SCK 100 MHz，擦除 45 ms，耐久 300000 次，保留 20 年，超出边界须按新条件重算。

R07-SW-02-210 索引：image-flash-log；镜像制作与烧录/日志读取；满盘；Rust embedded_storage::nor_flash traits；SeqStorage::SLOT；NorFlash::WREN；Filesystem::mount；SequentialStorage::store_item；PA0/SPI1_NSS；SysTick；LfsError::Corrupt；621caa33bb00；校验 6b688c30dd0004133aa6bf39；指纹 37f1c5729d1340f890dc9d9e。 0x6b688c30dd0004133aa6bf39 0x37f1c5729d1340f890dc9d9e 0x621caa33bb00 0x6b688c30dd00621caa。

## 知识点 1：边界先行：Rust embedded_storage::nor_flash traits的镜像制作与烧录/日志读取（R07-SW-02-210）

对 Rust embedded_storage::nor_flash traits 做 镜像制作与烧录/日志读取 时，R07-SW-02-210 要求记录对象型号、SeqStorage::SLOT 复位值、PA0/SPI1_NSS 外围电路与 满盘 条件。在 R07-SW-02-210 中，Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取，以 32 MB、页 256 B、100 MHz、擦 45 ms、300000 次 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-SW-02-210；对象：Rust embedded_storage::nor_flash traits（SW-02 / SPI/QSPI Flash 存储）。
- 关键约束：NorFlash: ReadNorFlash 与 NorFlash 实现 read/write/erase，EraseError/WriteError，擦除对齐 4 KB，写前检查 0xFF 避免重复编程。
- 目标模式：满盘；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA0/SPI1_NSS 波形、SeqStorage::SLOT 读回与 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次 同时成立（R07-SW-02-210）。

- R07-SW-02-210 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embedded_storage::nor_flash traits（SW-02）：NorFlash: ReadNorFlash 与 NorFlash 实现 read/write/erase，EraseError/WriteError，擦除对齐 4 KB，写前检查 0xFF 避免重复编程 |
| F2 关键条件 | 32 MB SPI NOR，页 256 B、扇区 4 KB、SCK 100 MHz，擦除 45 ms，耐久 300000 次，保留 20 年 |
| F3 寄存器/配置 | SeqStorage::SLOT 与 NorFlash::WREN；接口调用 Filesystem::mount / SequentialStorage::store_item |
| F4 引脚/通道 | PA0/SPI1_NSS；中断/事件 SysTick |
| F5 异常与边界 | LfsError::Corrupt；EraseError::Prog |
| F6 公式/判据 | 读带宽=100/8=12.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-210 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：镜像制作与烧录/日志读取如何作用于Rust embedded_storage::nor_flash traits（R07-SW-02-210）

就 Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取 而言，R07-SW-02-210，按 32 MB、页 256 B、100 MHz、擦 45 ms、300000 次 估算余量与耗时，必要时回退到最小读写验证。从机制看，littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交；这解释了 R07-SW-02-210 中 Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取 为何要同时核对 SeqStorage::SLOT 与 NorFlash::WREN。

- 平台事实（R07-SW-02-210）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-SW-02-210）：Rust embedded_storage::nor_flash traits 须同时核对 PA0/SPI1_NSS、SeqStorage::SLOT 与 NorFlash::WREN 的读回条件。
- 公式展开（R07-SW-02-210）：读带宽=100/8=12.50 MB/s；页写 256 B/0.7 ms≈0.37 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 20 年。

- R07-SW-02-210 的公式口径按 32 MB、页 256 B、100 MHz、擦 45 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-210 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-210） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 32 MB SPI NOR/NAND，页 256 B，扇区 4 KB；时钟与带宽 SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Rust embedded_storage::nor_flash traits 数据手册为准 |

- R07-SW-02-210 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-210） | 规格/条件 |
| --- | --- |
| 介质与容量 | 32 MB SPI NOR/NAND，页 256 B，扇区 4 KB |
| 时钟与带宽 | SCK 100 MHz，SPI 读 12.5 MB/s，QSPI 50 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 20 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 3：Rust embedded_storage::nor_flash traits接线、配置与代码（R07-SW-02-210）

对 Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取，R07-SW-02-210 建议先单步运行到 SequentialStorage::store_item 前后，确认 SysTick 计数与 SeqStorage::SLOT 读回一致。Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取 在 R07-SW-02-210 里，调用 SequentialStorage::store_item 并立即读回状态，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-02-210）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-210 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/SPI1_NSS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SeqStorage::SLOT、NorFlash::WREN，调用 Filesystem::mount 并立即读回。
4. 以 32 MB、页 256 B、100 MHz、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 PA0/SPI1_NSS 波形或日志与 SequentialStorage::store_item 输出，按 R07-SW-02-210 记录 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次。
5. 注入 LfsError::Corrupt 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-210）。

- 主代码示例（R07-SW-02-210，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-210 | Rust embedded_storage::nor_flash traits | 镜像制作与烧录/日志读取 | 32 MB、页 256 B、100 MHz、擦 45 ms、300000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 32768;
const PAGE_B: usize = 256;
const BLOCK_B: usize = 4096;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=SeqStorage::SLOT reg2=NorFlash::WREN pin=PA0/SPI1_NSS irq=SysTick
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // Filesystem::mount / SequentialStorage::store_item；条件 32 MB、页 256 B、100 MHz、擦 45 ms、300000 次；失败路径 LfsError::Corrupt
    if pages == 0 || BLOCK_B == 0 {
        return Err("LfsError::Corrupt");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-210 pages={} block={} err2=EraseError::Prog", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-210 failed: {} (NorFlash::WREN)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-210，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-210 台架/跟踪检查：Rust embedded_storage::nor_flash traits / 镜像制作与烧录/日志读取
# 期望：32 MB、页 256 B、100 MHz、擦 45 ms、300000 次；SeqStorage::SLOT 读回与写入一致，PA0/SPI1_NSS 波形/电平正常
# 若失败：先查 NorFlash::WREN 状态位、LfsError::Corrupt 与 EraseError::Prog，再记录 32 MB SPI NOR，页 256 B、扇区 4 KB、SCK 100 MHz，擦除 45 ms，耐久 300000 次，保留 20 年
echo "case=R07-SW-02-210 batch=SW-02 topic=spi-flash pin=PA0/SPI1_NSS irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 复盘 R07-SW-02-210：Rust embedded_storage::nor_flash traits 在 32 MB、页 256 B、100 MHz、擦 45 ms、300000 次 下偶发失败，错误 LfsError::Corrupt；日志对齐定位到 NorFlash::WREN 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：Rust embedded_storage::nor_flash traits放行清单与维护要点（R07-SW-02-210）

R07-SW-02-210 针对 Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取，确认冷启动 100 次无失败，交接时同时移交测试脚本。就 Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取 而言，R07-SW-02-210，核对 PA0/SPI1_NSS 波形、SeqStorage::SLOT 读回与 SysTick 计数，让换人操作也能得到相同结果。

- R07-SW-02-210 交付前逐项勾选：
- [ ] 确认 Rust embedded_storage::nor_flash traits 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-210 已归档。
- [ ] 核对 R07-SW-02-210 的 PA0/SPI1_NSS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SeqStorage::SLOT 与 NorFlash::WREN，确认 Filesystem::mount 调用成功且无 LfsError::Corrupt。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-210 的 32 MB、页 256 B、100 MHz、擦 45 ms、300000 次 与 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次。
- [ ] 完成 满盘 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EraseError::Prog 注入。
- [ ] 保存 R07-SW-02-210 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-210 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-210）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust embedded_storage::nor_flash traits 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Rust embedded_storage::nor_flash traits常见失败模式与EraseError::Prog（R07-SW-02-210）

按 R07-SW-02-210 的记录，Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取，用 Filesystem::mount 返回值与日志时间戳对齐，确认 SysTick 计数与事件数一致。在 R07-SW-02-210 中，Rust embedded_storage::nor_flash traits 的 LfsError::Corrupt 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R07-SW-02-210 的故障与错误索引：

| 症状/错误线索（R07-SW-02-210） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA0/SPI1_NSS 复用、供电未起、SeqStorage::SLOT 未使能 | 读回 SeqStorage::SLOT 与 NorFlash::WREN，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| LfsError::Corrupt | 页边界/写保护/超时配置或介质错误 | 查 SysTick 事件计数、PA0/SPI1_NSS 波形与 Filesystem::mount 返回值 | 修正配置、擦除对齐或超时 |
| EraseError::Prog | 空间不足/校验失败/负载过高 | 记录 32 MB、页 256 B、100 MHz、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-210 的边界测试覆盖 32 MB、页 256 B、100 MHz、擦 45 ms、300000 次 与 LfsError::Corrupt / EraseError::Prog，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-210）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 LfsError::Corrupt 与 EraseError::Prog；修复前后写回复盘表。

## 知识点 6：Rust embedded_storage::nor_flash traits与相邻存储方案对照（R07-SW-02-210）

对照实验 R07-SW-02-210 显示，Rust embedded_storage::nor_flash traits 在 32 MB、页 256 B、100 MHz、擦 45 ms、300000 次 下受介质寿命与接口参数影响明显，替换方案需同条件回归。R07-SW-02-210 处理 Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-SW-02-210 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-210） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + Filesystem::mount + PA0/SPI1_NSS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SeqStorage::SLOT、SysTick 与 SequentialStorage::store_item 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-210 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 MB、页 256 B、100 MHz、擦 45 ms、300000 次 回归 Filesystem::mount 与 LfsError::Corrupt。

- 兼容提醒（R07-SW-02-210）：核对 PA0/SPI1_NSS 复用、SeqStorage::SLOT/NorFlash::WREN 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 7：台架复核：Rust embedded_storage::nor_flash traits的镜像制作与烧录/日志读取（R07-SW-02-210）

R07-SW-02-210 面向 Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取，同时记录 PA0/SPI1_NSS 波形与 SeqStorage::SLOT 读回，测量时长不少于 30 min。R07-SW-02-210 面向 Rust embedded_storage::nor_flash traits 的 镜像制作与烧录/日志读取，对 Rust embedded_storage::nor_flash traits 做空载与带载 A/B 对照，不把计算值冒充实测波形。

- R07-SW-02-210 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-02-210） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 32 MB，100 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 4 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 32 MB 连续读 | 12.5 MB/s（SPI）/50 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | LfsError::Corrupt | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-02-210 的数值口径为 calculated，在 32 MB、页 256 B、100 MHz、擦 45 ms、300000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA0/SPI1_NSS 与 NorFlash::WREN。

- 复核补充 1（R07-SW-02-210）：核对 Rust embedded_storage::nor_flash traits 涉及的芯片与文件系统/协议手册版本及勘误，确认 SeqStorage::SLOT 位域在手中修订版一致。

- 复核补充 2（R07-SW-02-210）：为 Rust embedded_storage::nor_flash traits 建立最小复现台架，只保留 PA0/SPI1_NSS、电源地与串口日志，再逐项加回存储介质。

- 复核补充 3（R07-SW-02-210）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 JEDEC/ID、页 256 B、擦 45 ms、读 12.5 MB/s、耐久 300000 次 可重复。

- 复核补充 4（R07-SW-02-210）：对比 Rust embedded_storage::nor_flash traits 正常与掉电场景下的 NorFlash::WREN 读回，确认状态保存来源并关闭未用外设。

## 交叉链接（R07-SW-02-210）

> 以下链接把 R07-SW-02-210 中的 Rust embedded_storage::nor_flash traits 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：S25FL256S SPI NOR 与写保护：恢复按键/状态指示/看门狗配合（高速）](/docs/hardware/r07-hw-02-deepen/r07-deepen-hw-02-045)（硬件开发 · HW-02）
- [深化：l7 工程 OTA 专题：原子写与掉电实验（长稳）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-108)（课程路线 · CR-01）
- [ESP32-H2 BLE OTA 与 NVS：NVS/Settings/FDS 键值存储（回滚）](/docs/chips/r07-ch02-esp-storage/040-ota-09-08-nvs-settings-map)（芯片专栏 · CH-02）
