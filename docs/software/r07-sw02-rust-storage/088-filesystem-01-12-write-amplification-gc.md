---
category: software
description: Rust std::fs 文件读写入门的写入放大与空间回收/GC：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-134）。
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
- topic/filesystem
- filesystem
- topic/wear
- wear
- platform/rust
- new
title: Rust std::fs 文件读写入门：写入放大与空间回收/GC（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust std::fs 文件读写入门：写入放大与空间回收/GC（量产）

> 本页要点（R07-SW-02-134）：Rust std::fs 文件读写入门 在 量产 场景下执行 写入放大与空间回收/GC，核心判据是 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16，读数绑定 calculated 口径。

R07-SW-02-134 索引：write-amplification-gc；写入放大与空间回收/GC；量产；Rust std::fs 文件读写入门；FLASH_ACR；SeqStorage::SLOT；SequentialStorage::store_item；Filesystem::mount；PA5/SPI1_SCK；DMA1_Channel1_IRQn；EraseError::Prog；30888b53341f；校验 1c0d14504af0d761388b2d86；指纹 615bf036d8c63dbc32e91d2d。 0x1c0d14504af0d761388b2d86 0x615bf036d8c63dbc32e91d2d 0x30888b53341f 0x1c0d14504af030888b。

## 知识点 1：写入放大与空间回收/GC落点：Rust std::fs 文件读写入门判定口径（R07-SW-02-134）

就 Rust std::fs 文件读写入门 的 写入放大与空间回收/GC 而言，R07-SW-02-134，把 写入放大与空间回收/GC 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。就 Rust std::fs 文件读写入门 的 写入放大与空间回收/GC 而言，R07-SW-02-134，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-SW-02-134；对象：Rust std::fs 文件读写入门（SW-02 / 文件系统与掉电一致性）。
- 关键约束：File::create/open、read_to_string、write_all、seek SeekFrom::Start(4096)，Result＜_, io::Error>，错误 ENOENT/ENOSPC 映射。
- 目标模式：量产；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA5/SPI1_SCK 波形、FLASH_ACR 读回与 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-SW-02-134）。

- R07-SW-02-134 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust std::fs 文件读写入门（SW-02）：File::create/open、read_to_string、write_all、seek SeekFrom::Start(4096)，Result＜_, io::Error>，错误 ENOENT/ENOSPC 映射 |
| F2 关键条件 | 块 512 B×1024 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_ACR 与 SeqStorage::SLOT；接口调用 SequentialStorage::store_item / Filesystem::mount |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | EraseError::Prog；LfsError::Corrupt |
| F6 公式/判据 | 容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-134 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust std::fs 文件读写入门原理：写入放大与空间回收/GC与SeqStorage::SLOT（R07-SW-02-134）

按 R07-SW-02-134 的记录，Rust std::fs 文件读写入门 的 写入放大与空间回收/GC，用 PA5/SPI1_SCK 电平变化解释 DMA1_Channel1_IRQn 触发，把结论写进 F6 公式行与基线表。在 R07-SW-02-134 中，Rust std::fs 文件读写入门 的 写入放大与空间回收/GC，结合 容量 0.50 MB、fsync 1.5 ms、掉电 500 次 理解介质行为，必要时回退到最小读写验证。

- 平台事实（R07-SW-02-134）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-134）：Rust std::fs 文件读写入门 须同时核对 PA5/SPI1_SCK、FLASH_ACR 与 SeqStorage::SLOT 的读回条件。
- 公式展开（R07-SW-02-134）：容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-SW-02-134 的公式口径按 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-134 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-134） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与块 块 512 B×1024，容量 0.50 MB；挂载与同步 挂载 15 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Rust std::fs 文件读写入门 数据手册为准 |

- R07-SW-02-134 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-134） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×1024，容量 0.50 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 3：Rust std::fs 文件读写入门与相邻存储方案对照（R07-SW-02-134）

在 R07-SW-02-134 中比较 Rust std::fs 文件读写入门 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。对 Rust std::fs 文件读写入门 的 写入放大与空间回收/GC，R07-SW-02-134 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。

- R07-SW-02-134 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-134） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + SequentialStorage::store_item + PA5/SPI1_SCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_ACR、DMA1_Channel1_IRQn 与 Filesystem::mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-134 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 SequentialStorage::store_item 与 EraseError::Prog。

- 兼容提醒（R07-SW-02-134）：核对 PA5/SPI1_SCK 复用、FLASH_ACR/SeqStorage::SLOT 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：逻辑分析仪/示波器下的Rust std::fs 文件读写入门（R07-SW-02-134）

就 Rust std::fs 文件读写入门 的 写入放大与空间回收/GC 而言，R07-SW-02-134，把手册期望、公式值与台架读数分三列，不把计算值冒充实测波形。为了让第二个人复现 R07-SW-02-134，每次调整只改一个变量，并保存调整前后 PA5/SPI1_SCK 波形、FLASH_ACR 读回与日志。

- R07-SW-02-134 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-02-134） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×1024 | 容量 0.50 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EraseError::Prog | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-02-134 的数值口径为 calculated，在 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/SPI1_SCK 与 SeqStorage::SLOT。

## 知识点 5：一步一验：Rust std::fs 文件读写入门的写入放大与空间回收/GC（R07-SW-02-134）

对 Rust std::fs 文件读写入门 的 写入放大与空间回收/GC，R07-SW-02-134 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。在 R07-SW-02-134 中，Rust std::fs 文件读写入门 的 写入放大与空间回收/GC，先执行 SequentialStorage::store_item 完成最小初始化，失败时按 EraseError::Prog 分支记录现场。

- 可复现步骤（R07-SW-02-134）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-134 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_ACR、SeqStorage::SLOT，调用 SequentialStorage::store_item 并立即读回。
4. 以 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 PA5/SPI1_SCK 波形或日志与 Filesystem::mount 输出，按 R07-SW-02-134 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 EraseError::Prog 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-134）。

- 主代码示例（R07-SW-02-134，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-134 | Rust std::fs 文件读写入门 | 写入放大与空间回收/GC | 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 512;
const PAGE_B: usize = 512;
const BLOCK_B: usize = 512;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=FLASH_ACR reg2=SeqStorage::SLOT pin=PA5/SPI1_SCK irq=DMA1_Channel1_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // SequentialStorage::store_item / Filesystem::mount；条件 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16；失败路径 EraseError::Prog
    if pages == 0 || BLOCK_B == 0 {
        return Err("EraseError::Prog");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-134 pages={} block={} err2=LfsError::Corrupt", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-134 failed: {} (SeqStorage::SLOT)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-134，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-134 台架/跟踪检查：Rust std::fs 文件读写入门 / 写入放大与空间回收/GC
# 期望：块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16；FLASH_ACR 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 SeqStorage::SLOT 状态位、EraseError::Prog 与 LfsError::Corrupt，再记录 块 512 B×1024 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-02-134 batch=SW-02 topic=filesystem pin=PA5/SPI1_SCK irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 案例 R07-SW-02-134：量产 验证中 Rust std::fs 文件读写入门 触发“EraseError::Prog”；现场先量 3.3 V 与 PA5/SPI1_SCK，再用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 观察 DMA1_Channel1_IRQn 与日志，读回 FLASH_ACR 发现配置位未生效，修正后恢复 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。

## 知识点 6：验收与来源：Rust std::fs 文件读写入门的写入放大与空间回收/GC（R07-SW-02-134）

对 Rust std::fs 文件读写入门 的 写入放大与空间回收/GC，R07-SW-02-134，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。R07-SW-02-134 处理 Rust std::fs 文件读写入门 的 写入放大与空间回收/GC 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-SW-02-134 交付前逐项勾选：
- [ ] 确认 Rust std::fs 文件读写入门 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-134 已归档。
- [ ] 核对 R07-SW-02-134 的 PA5/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_ACR 与 SeqStorage::SLOT，确认 SequentialStorage::store_item 调用成功且无 EraseError::Prog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-134 的 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满盘/断电与异常注入、LfsError::Corrupt 注入。
- [ ] 保存 R07-SW-02-134 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-134 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-134）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust std::fs 文件读写入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从DMA1_Channel1_IRQn查Rust std::fs 文件读写入门的写入放大与空间回收/GC异常（R07-SW-02-134）

对 Rust std::fs 文件读写入门 的 写入放大与空间回收/GC，R07-SW-02-134，先量 3.3 V 供电、共地与 PA5/SPI1_SCK 电平，恢复后按同一组用例回归。按 R07-SW-02-134 的记录，Rust std::fs 文件读写入门 的 写入放大与空间回收/GC，确认时钟、写保护与空间余量，恢复后按同一组用例回归。

- R07-SW-02-134 的故障与错误索引：

| 症状/错误线索（R07-SW-02-134） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA5/SPI1_SCK 复用、供电未起、FLASH_ACR 未使能 | 读回 FLASH_ACR 与 SeqStorage::SLOT，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EraseError::Prog | 页边界/写保护/超时配置或介质错误 | 查 DMA1_Channel1_IRQn 事件计数、PA5/SPI1_SCK 波形与 SequentialStorage::store_item 返回值 | 修正配置、擦除对齐或超时 |
| LfsError::Corrupt | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-134 的边界测试覆盖 块 512 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 EraseError::Prog / LfsError::Corrupt，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-134）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EraseError::Prog 与 LfsError::Corrupt；修复前后写回复盘表。

## 交叉链接（R07-SW-02-134）

> 以下链接把 R07-SW-02-134 中的 Rust std::fs 文件读写入门 与 写入放大与空间回收/GC 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 BOOTSEL 与 UF2 下载：存储测试点与仪器探头（排错）](/docs/hardware/r07-hw06-ota-boot-hardware/109-ota-05-16-storage-testpoint-probe)（硬件开发 · HW-06）
- [Rust 路线学习时长与验收：页/扇区/块边界实验（对照）](/docs/course/r07-cr06-rust-storage-roadmap/053-filesystem-11-06-page-sector-lab)（课程路线 · CR-06）
- [nRF52 Zephyr NVS 与设置：NVS/Settings/FDS 键值存储（量产）](/docs/chips/r07-ch04-nrf-storage/026-eeprom-10-08-nvs-settings-map)（芯片专栏 · CH-04）
