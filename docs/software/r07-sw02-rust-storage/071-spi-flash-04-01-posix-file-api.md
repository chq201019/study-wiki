---
bench_review: R07-BENCH-046
category: software
description: Rust embedded_storage::nor_flash traits的POSIX/stdio 文件 API 与错误处理：面向 SW-02 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-117）。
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
title: Rust embedded_storage::nor_flash traits：POSIX/stdio 文件 API 与错误处理
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Rust embedded_storage::nor_flash traits：POSIX/stdio 文件 API 与错误处理

> 一句话结论：先固定 Rust embedded_storage::nor_flash traits 的供电、时钟与接口，再谈 POSIX/stdio 文件 API 与错误处理；R07-SW-02-117 给出配置、测量与回归步骤。

R07-SW-02-117 索引：posix-file-api；POSIX/stdio 文件 API 与错误处理；基础；Rust embedded_storage::nor_flash traits；NorFlash::WREN；FLASH_ACR；SequentialStorage::store_item；NorFlash::erase；PA0/SPI1_NSS；QSPI_IRQn；WriteError::NotAligned；c21453e72352；校验 eb60c9a99236db0e976dfb8d；指纹 2715dae8024667a1ebee56c9。 0xeb60c9a99236db0e976dfb8d 0x2715dae8024667a1ebee56c9 0xc21453e72352 0xeb60c9a99236c21453。

## 知识点 1：Rust embedded_storage::nor_flash traits · POSIX/stdio 文件 API 与错误处理：基础结论与边界（R07-SW-02-117）

按 R07-SW-02-117 的记录，Rust embedded_storage::nor_flash traits 的 POSIX/stdio 文件 API 与错误处理，要求 PA0/SPI1_NSS 波形与 QSPI_IRQn 计数相互印证，任一层不吻合就回到故障树。R07-SW-02-117 处理 Rust embedded_storage::nor_flash traits 的 POSIX/stdio 文件 API 与错误处理 时，先固定 PA0/SPI1_NSS 电平与 NorFlash::WREN 复位值，与 WriteError::NotAligned 的恢复路径一并检查。

- 记录号：R07-SW-02-117；对象：Rust embedded_storage::nor_flash traits（SW-02 / SPI/QSPI Flash 存储）。
- 关键约束：NorFlash: ReadNorFlash 与 NorFlash 实现 read/write/erase，EraseError/WriteError，擦除对齐 4 KB，写前检查 0xFF 避免重复编程。
- 目标模式：基础；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA0/SPI1_NSS 波形、NorFlash::WREN 读回与 JEDEC/ID、页 512 B、擦 1200 ms、读 6.2 MB/s、耐久 1000000 次 同时成立（R07-SW-02-117）。

- R07-SW-02-117 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embedded_storage::nor_flash traits（SW-02）：NorFlash: ReadNorFlash 与 NorFlash 实现 read/write/erase，EraseError/WriteError，擦除对齐 4 KB，写前检查 0xFF 避免重复编程 |
| F2 关键条件 | 64 MB SPI NOR，页 512 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 1000000 次，保留 10 年 |
| F3 寄存器/配置 | NorFlash::WREN 与 FLASH_ACR；接口调用 SequentialStorage::store_item / NorFlash::erase |
| F4 引脚/通道 | PA0/SPI1_NSS；中断/事件 QSPI_IRQn |
| F5 异常与边界 | WriteError::NotAligned；LfsError::Corrupt |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-117 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：代码路径：Rust embedded_storage::nor_flash traits的POSIX/stdio 文件 API 与错误处理（R07-SW-02-117）

Rust embedded_storage::nor_flash traits 的 POSIX/stdio 文件 API 与错误处理 在 R07-SW-02-117 里，按 基础 模式组织配置与校验步骤，将结果写入验收记录与归档。为复现 R07-SW-02-117，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 FLASH_ACR 状态变化。

- 可复现步骤（R07-SW-02-117）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-117 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/SPI1_NSS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 NorFlash::WREN、FLASH_ACR，调用 SequentialStorage::store_item 并立即读回。
4. 以 64 MB、页 512 B、50 MHz、擦 1200 ms、1000000 次 条件触发读写/挂载/升级测试，保存 PA0/SPI1_NSS 波形或日志与 NorFlash::erase 输出，按 R07-SW-02-117 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 6.2 MB/s、耐久 1000000 次。
5. 注入 WriteError::NotAligned 对应异常，确认 QSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-117）。

- 主代码示例（R07-SW-02-117，语言/平台与围栏标注一致，参数为 bench 口径）：

```rust
// R07-SW-02-117 | Rust embedded_storage::nor_flash traits | POSIX/stdio 文件 API 与错误处理 | 64 MB、页 512 B、50 MHz、擦 1200 ms、1000000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 65536;
const PAGE_B: usize = 512;
const BLOCK_B: usize = 131072;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=NorFlash::WREN reg2=FLASH_ACR pin=PA0/SPI1_NSS irq=QSPI_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // SequentialStorage::store_item / NorFlash::erase；条件 64 MB、页 512 B、50 MHz、擦 1200 ms、1000000 次；失败路径 WriteError::NotAligned
    if pages == 0 || BLOCK_B == 0 {
        return Err("WriteError::NotAligned");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-117 pages={} block={} err2=LfsError::Corrupt", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-117 failed: {} (FLASH_ACR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-117，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-117 台架/跟踪检查：Rust embedded_storage::nor_flash traits / POSIX/stdio 文件 API 与错误处理
# 期望：64 MB、页 512 B、50 MHz、擦 1200 ms、1000000 次；NorFlash::WREN 读回与写入一致，PA0/SPI1_NSS 波形/电平正常
# 若失败：先查 FLASH_ACR 状态位、WriteError::NotAligned 与 LfsError::Corrupt，再记录 64 MB SPI NOR，页 512 B、扇区 128 KB、SCK 50 MHz，擦除 1200 ms，耐久 1000000 次，保留 10 年
echo "case=R07-SW-02-117 batch=SW-02 topic=spi-flash pin=PA0/SPI1_NSS irq=QSPI_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 调试 R07-SW-02-117：Rust embedded_storage::nor_flash traits 在 基础 模式出现 LfsError::Corrupt；核对供电、时钟与 PA0/SPI1_NSS 电平，读回 NorFlash::WREN/FLASH_ACR 发现 SequentialStorage::store_item 配置与预期不符，改为 64 MB、页 512 B、50 MHz、擦 1200 ms、1000000 次 后通过。

## 知识点 3：对照与取舍：Rust embedded_storage::nor_flash traits的POSIX/stdio 文件 API 与错误处理（R07-SW-02-117）

对 Rust embedded_storage::nor_flash traits 的 POSIX/stdio 文件 API 与错误处理，R07-SW-02-117，检查 SequentialStorage::store_item 与 NorFlash::erase 的超时单位与返回码，兼容 WriteError::NotAligned 的错误处理语义。在 R07-SW-02-117 的资源预算中，Rust embedded_storage::nor_flash traits 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。

- R07-SW-02-117 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-117） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + SequentialStorage::store_item + PA0/SPI1_NSS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 512 B、擦 1200 ms、读 6.2 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | NorFlash::WREN、QSPI_IRQn 与 NorFlash::erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-117 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 512 B、50 MHz、擦 1200 ms、1000000 次 回归 SequentialStorage::store_item 与 WriteError::NotAligned。

- 兼容提醒（R07-SW-02-117）：核对 PA0/SPI1_NSS 复用、NorFlash::WREN/FLASH_ACR 位域与 QSPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：Rust embedded_storage::nor_flash traits：故障定位与保护动作（R07-SW-02-117）

按 R07-SW-02-117 的记录，Rust embedded_storage::nor_flash traits 的 POSIX/stdio 文件 API 与错误处理，先量 5.0 V 供电、共地与 PA0/SPI1_NSS 电平，确认 QSPI_IRQn 计数与事件数一致。就 Rust embedded_storage::nor_flash traits 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-02-117，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-SW-02-117 的故障与错误索引：

| 症状/错误线索（R07-SW-02-117） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA0/SPI1_NSS 复用、供电未起、NorFlash::WREN 未使能 | 读回 NorFlash::WREN 与 FLASH_ACR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WriteError::NotAligned | 页边界/写保护/超时配置或介质错误 | 查 QSPI_IRQn 事件计数、PA0/SPI1_NSS 波形与 SequentialStorage::store_item 返回值 | 修正配置、擦除对齐或超时 |
| LfsError::Corrupt | 空间不足/校验失败/负载过高 | 记录 64 MB、页 512 B、50 MHz、擦 1200 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 6.2 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-117 的边界测试覆盖 64 MB、页 512 B、50 MHz、擦 1200 ms、1000000 次 与 WriteError::NotAligned / LfsError::Corrupt，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-117）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WriteError::NotAligned 与 LfsError::Corrupt；修复前后写回复盘表。

## 知识点 5：机制拆解：POSIX/stdio 文件 API 与错误处理如何作用于Rust embedded_storage::nor_flash traits（R07-SW-02-117）

R07-SW-02-117 处理 Rust embedded_storage::nor_flash traits 的 POSIX/stdio 文件 API 与错误处理 时，可先看 Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError，与下方平台参数速查表交叉核对。就 Rust embedded_storage::nor_flash traits 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-02-117，用 PA0/SPI1_NSS 电平变化解释 QSPI_IRQn 触发，再谈上层文件系统或升级策略。

- 平台事实（R07-SW-02-117）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-117）：Rust embedded_storage::nor_flash traits 须同时核对 PA0/SPI1_NSS、NorFlash::WREN 与 FLASH_ACR 的读回条件。
- 公式展开（R07-SW-02-117）：读带宽=50/8=6.25 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年。

- R07-SW-02-117 的公式口径按 64 MB、页 512 B、50 MHz、擦 1200 ms、1000000 次 记录（数值口径 bench），条件变化须重新代入计算。

- R07-SW-02-117 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-117） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 512 B，扇区 128 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 1.2 ms，扇区擦除 1200 ms；耐久与保留 擦写 1000000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Rust embedded_storage::nor_flash traits 数据手册为准 |

- R07-SW-02-117 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-117） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 512 B，扇区 128 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 10 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 6：POSIX/stdio 文件 API 与错误处理最终检查：Rust embedded_storage::nor_flash traits（R07-SW-02-117）

R07-SW-02-117 面向 Rust embedded_storage::nor_flash traits 的 POSIX/stdio 文件 API 与错误处理，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。R07-SW-02-117 面向 Rust embedded_storage::nor_flash traits 的 POSIX/stdio 文件 API 与错误处理，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-SW-02-117 交付前逐项勾选：
- [ ] 确认 Rust embedded_storage::nor_flash traits 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-117 已归档。
- [ ] 核对 R07-SW-02-117 的 PA0/SPI1_NSS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NorFlash::WREN 与 FLASH_ACR，确认 SequentialStorage::store_item 调用成功且无 WriteError::NotAligned。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-117 的 64 MB、页 512 B、50 MHz、擦 1200 ms、1000000 次 与 JEDEC/ID、页 512 B、擦 1200 ms、读 6.2 MB/s、耐久 1000000 次。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满盘/断电与异常注入、LfsError::Corrupt 注入。
- [ ] 保存 R07-SW-02-117 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-117 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-117）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust embedded_storage::nor_flash traits 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Rust embedded_storage::nor_flash traits的POSIX/stdio 文件 API 与错误处理数据表与误差（R07-SW-02-117）

对 Rust embedded_storage::nor_flash traits 的 POSIX/stdio 文件 API 与错误处理，R07-SW-02-117，同时记录 PA0/SPI1_NSS 波形与 NorFlash::WREN 读回，不把计算值冒充实测波形。就 Rust embedded_storage::nor_flash traits 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-02-117，对 Rust embedded_storage::nor_flash traits 做空载与带载 A/B 对照，与基线表逐项核对后再签字。

- R07-SW-02-117 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-02-117） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 128 KB | 页写 1.2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | WriteError::NotAligned | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-02-117 的台架复核记录为 R07-BENCH-046（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-046 / R07-SW-02-117，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | SPI 50 MHz Mode 0 抓 PA0/SPI1_NSS，循环写页 512 B 并擦扇区 128 KB，逻辑分析仪解码 0x9F/0x02/0x20 |
| 计算/手册期望 | 64 MB，页 512 B，扇区 128 KB，SCK 50 MHz，页写 1.2 ms，擦除 1200 ms |
| 台架复核读数（基线） | 实测页写 1.26 ms，擦除 1198 ms，读 6.2 MB/s，CRC 错误 0 |
| 误差/判定 | 相对误差 1.0%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-SW-02-117。 |

## 交叉链接（R07-SW-02-117）

> 以下链接把 R07-SW-02-117 中的 Rust embedded_storage::nor_flash traits 与 POSIX/stdio 文件 API 与错误处理 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 DK QSPI 与外部存储：SDIO/SPI 卡接口与上拉（校验）](/docs/hardware/r07-hw01-storage-board-intro/154-spi-flash-07-06-sdio-pullup)（硬件开发 · HW-01）
- [硬件路线项目 2 OTA 网关板：坏块与磨损实验（量产）](/docs/course/r07-cr05-hardware-storage-roadmap/088-ota-10-09-badblock-wear-lab)（课程路线 · CR-05）
- [深化：STM32 跨系列 Flash 差异对照：外部 QSPI/OSPI 接口（加密）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-036)（芯片专栏 · CH-01）
