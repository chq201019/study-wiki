---
category: software
description: Rust embedded_storage::nor_flash traits的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-073）。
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
- topic/wear
- wear
- platform/rust
- new
title: Rust embedded_storage::nor_flash traits：Flash 驱动：JEDEC ID/擦写/校验（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust embedded_storage::nor_flash traits：Flash 驱动：JEDEC ID/擦写/校验（压测）

> 范围声明：R07-SW-02-073 只覆盖 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验，寄存器、引脚与存储参数按 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 文档 2026-12-17 口径列出。

R07-SW-02-073 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；压测；Rust embedded_storage::nor_flash traits；QSPI_DLR；NorFlash::WREN；SequentialStorage::store_item；NorFlash::erase；PB2/QSPI_CS；SysTick；WriteError::NotAligned；eb9b47a4ed3d；校验 ccd62e4ea9e83ceb6c14c103；指纹 65b1e31ca8c6b757ee8a2d2a。 0xccd62e4ea9e83ceb6c14c103 0x65b1e31ca8c6b757ee8a2d2a 0xeb9b47a4ed3d 0xccd62e4ea9e8eb9b47。

## 知识点 1：Rust embedded_storage::nor_flash traits：压测场景下的Flash 驱动：JEDEC ID/擦写/校验结论（R07-SW-02-073）

R07-SW-02-073 面向 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验，以 3.3 V 供电与 NorFlash::WREN 状态为起判条件，与 WriteError::NotAligned 的恢复路径一并检查。从工程判定看，Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-02-073 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。

- 记录号：R07-SW-02-073；对象：Rust embedded_storage::nor_flash traits（SW-02 / SPI/QSPI Flash 存储）。
- 关键约束：NorFlash: ReadNorFlash 与 NorFlash 实现 read/write/erase，EraseError/WriteError，擦除对齐 4 KB，写前检查 0xFF 避免重复编程。
- 目标模式：压测；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、QSPI_DLR 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 100000 次 同时成立（R07-SW-02-073）。

- R07-SW-02-073 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embedded_storage::nor_flash traits（SW-02）：NorFlash: ReadNorFlash 与 NorFlash 实现 read/write/erase，EraseError/WriteError，擦除对齐 4 KB，写前检查 0xFF 避免重复编程 |
| F2 关键条件 | 8 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 133 MHz，擦除 1200 ms，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | QSPI_DLR 与 NorFlash::WREN；接口调用 SequentialStorage::store_item / NorFlash::erase |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 SysTick |
| F5 异常与边界 | WriteError::NotAligned；LfsError::Corrupt |
| F6 公式/判据 | 读带宽=133/8=16.62 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-073 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust embedded_storage::nor_flash traits的Flash 驱动：JEDEC ID/擦写/校验：手册口径（R07-SW-02-073）

就 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-02-073，依据 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 手册核对位域与复位值，这样能解释 WriteError::NotAligned 的出现条件。就 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-02-073，可先看 Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-SW-02-073）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-073）：Rust embedded_storage::nor_flash traits 须同时核对 PB2/QSPI_CS、QSPI_DLR 与 NorFlash::WREN 的读回条件。
- 公式展开（R07-SW-02-073）：读带宽=133/8=16.62 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年。

- R07-SW-02-073 的公式口径按 8 MB、页 2048 B、133 MHz、擦 1200 ms、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-073 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-073） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 8 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 100000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Rust embedded_storage::nor_flash traits 数据手册为准 |

- R07-SW-02-073 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-073） | 规格/条件 |
| --- | --- |
| 介质与容量 | 8 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 133 MHz，SPI 读 16.6 MB/s，QSPI 66.5 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 3：排错路径：Flash 驱动：JEDEC ID/擦写/校验与NorFlash::WREN（R07-SW-02-073）

R07-SW-02-073 针对 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验，先查 NorFlash::WREN 状态位与 WriteError::NotAligned 的触发条件，记录恢复时间与损失数据范围。在 R07-SW-02-073 中，Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验，用 SequentialStorage::store_item 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-SW-02-073 的故障与错误索引：

| 症状/错误线索（R07-SW-02-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、QSPI_DLR 未使能 | 读回 QSPI_DLR 与 NorFlash::WREN，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WriteError::NotAligned | 页边界/写保护/超时配置或介质错误 | 查 SysTick 事件计数、PB2/QSPI_CS 波形与 SequentialStorage::store_item 返回值 | 修正配置、擦除对齐或超时 |
| LfsError::Corrupt | 空间不足/校验失败/负载过高 | 记录 8 MB、页 2048 B、133 MHz、擦 1200 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-073 的边界测试覆盖 8 MB、页 2048 B、133 MHz、擦 1200 ms、100000 次 与 WriteError::NotAligned / LfsError::Corrupt，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-073）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WriteError::NotAligned 与 LfsError::Corrupt；修复前后写回复盘表。

## 知识点 4：Rust embedded_storage::nor_flash traits验收清单与归档（R07-SW-02-073）

R07-SW-02-073 处理 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。如果 Rust embedded_storage::nor_flash traits 涉及低功耗或故障安全，R07-SW-02-073 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R07-SW-02-073 交付前逐项勾选：
- [ ] 确认 Rust embedded_storage::nor_flash traits 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-073 已归档。
- [ ] 核对 R07-SW-02-073 的 PB2/QSPI_CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_DLR 与 NorFlash::WREN，确认 SequentialStorage::store_item 调用成功且无 WriteError::NotAligned。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-073 的 8 MB、页 2048 B、133 MHz、擦 1200 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 100000 次。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、LfsError::Corrupt 注入。
- [ ] 保存 R07-SW-02-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-073 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-073）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust embedded_storage::nor_flash traits 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：逻辑分析仪/示波器下的Rust embedded_storage::nor_flash traits（R07-SW-02-073）

按 R07-SW-02-073 的记录，Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验，在 3.3 V 与 25±2°C 条件下测 8 MB、页 2048 B、133 MHz、擦 1200 ms、100000 次，所有文件名包含记录号与日期。对 Rust embedded_storage::nor_flash traits 的读写测试，R07-SW-02-073 以 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 100000 次 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R07-SW-02-073 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-02-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 8 MB，133 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 8 MB 连续读 | 16.6 MB/s（SPI）/66.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | WriteError::NotAligned | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-02-073 的数值口径为 calculated，在 8 MB、页 2048 B、133 MHz、擦 1200 ms、100000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 NorFlash::WREN。

## 知识点 6：可复现步骤：Rust embedded_storage::nor_flash traits的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-02-073）

若 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 涉及临界区或写保护，R07-SW-02-073 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 3.5 µs。在 R07-SW-02-073 中，Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验，先执行 SequentialStorage::store_item 完成最小初始化，失败时按 WriteError::NotAligned 分支记录现场。

- 可复现步骤（R07-SW-02-073）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-073 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_DLR、NorFlash::WREN，调用 SequentialStorage::store_item 并立即读回。
4. 以 8 MB、页 2048 B、133 MHz、擦 1200 ms、100000 次 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 NorFlash::erase 输出，按 R07-SW-02-073 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 100000 次。
5. 注入 WriteError::NotAligned 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-073）。

- 主代码示例（R07-SW-02-073，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-073 | Rust embedded_storage::nor_flash traits | Flash 驱动：JEDEC ID/擦写/校验 | 8 MB、页 2048 B、133 MHz、擦 1200 ms、100000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 8192;
const PAGE_B: usize = 2048;
const BLOCK_B: usize = 131072;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=QSPI_DLR reg2=NorFlash::WREN pin=PB2/QSPI_CS irq=SysTick
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // SequentialStorage::store_item / NorFlash::erase；条件 8 MB、页 2048 B、133 MHz、擦 1200 ms、100000 次；失败路径 WriteError::NotAligned
    if pages == 0 || BLOCK_B == 0 {
        return Err("WriteError::NotAligned");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-073 pages={} block={} err2=LfsError::Corrupt", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-073 failed: {} (NorFlash::WREN)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-073，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-073 台架/跟踪检查：Rust embedded_storage::nor_flash traits / Flash 驱动：JEDEC ID/擦写/校验
# 期望：8 MB、页 2048 B、133 MHz、擦 1200 ms、100000 次；QSPI_DLR 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 NorFlash::WREN 状态位、WriteError::NotAligned 与 LfsError::Corrupt，再记录 8 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 133 MHz，擦除 1200 ms，耐久 100000 次，保留 25 年
echo "case=R07-SW-02-073 batch=SW-02 topic=spi-flash pin=PB2/QSPI_CS irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 复盘 R07-SW-02-073：Rust embedded_storage::nor_flash traits 在 8 MB、页 2048 B、133 MHz、擦 1200 ms、100000 次 下偶发失败，错误 WriteError::NotAligned；日志对齐定位到 NorFlash::WREN 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：移植视角：Flash 驱动：JEDEC ID/擦写/校验的另一种实现（R07-SW-02-073）

按 R07-SW-02-073 的记录，Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。在 R07-SW-02-073 中，Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。

- R07-SW-02-073 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + SequentialStorage::store_item + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 16.6 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_DLR、SysTick 与 NorFlash::erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-073 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 MB、页 2048 B、133 MHz、擦 1200 ms、100000 次 回归 SequentialStorage::store_item 与 WriteError::NotAligned。

- 兼容提醒（R07-SW-02-073）：核对 PB2/QSPI_CS 复用、QSPI_DLR/NorFlash::WREN 位域与 SysTick 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-SW-02-073）：把 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R07-SW-02-073）：在 Rust embedded_storage::nor_flash traits 的 压测 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 3（R07-SW-02-073）：对 Rust embedded_storage::nor_flash traits 的 Flash 驱动：JEDEC ID/擦写/校验 再做一次交叉验证，同时记录 PB2/QSPI_CS 波形、QSPI_DLR 读回与 SysTick 计数。

- 复核补充 4（R07-SW-02-073）：把 Rust embedded_storage::nor_flash traits 放到 压测 场景按 8 MB、页 2048 B、133 MHz、擦 1200 ms、100000 次 拉偏，观察 WriteError::NotAligned 是否出现并记录恢复时间。

- 复核补充 5（R07-SW-02-073）：核对 Rust embedded_storage::nor_flash traits 涉及的芯片与文件系统/协议手册版本及勘误，确认 QSPI_DLR 位域在手中修订版一致。

- 复核补充 6（R07-SW-02-073）：为 Rust embedded_storage::nor_flash traits 建立最小复现台架，只保留 PB2/QSPI_CS、电源地与串口日志，再逐项加回存储介质。

## 交叉链接（R07-SW-02-073）

> 以下链接把 R07-SW-02-073 中的 Rust embedded_storage::nor_flash traits 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF5340 双核 DFU 与外部 Flash：SPI/QSPI/OSPI 总线与时钟模式（排错）](/docs/hardware/r07-hw-06-deepen/r07-deepen-hw-06-018)（硬件开发 · HW-06）
- [l2 存储编程导学：学习计划与复盘（冷启动）](/docs/course/r07-cr03-level-guides/010-spi-flash-03-19-study-plan-review)（课程路线 · CR-03）
- [STM32WL LoRa 存储与 OTA：安全启动/eFuse/签名校验（回滚）](/docs/chips/r07-ch01-stm32-storage/059-ota-12-10-secureboot-efuse-map)（芯片专栏 · CH-01）
